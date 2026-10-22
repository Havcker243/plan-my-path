"""Evidence-report checks; no provider or benchmark execution."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from research.build_results_table import build_report, load_snapshot, write_report


class RecoveryTableTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.doc = {"action": "tau-recovery", "ended_at": "2026-10-22T00:00:00Z",
                    "protocol_sha256": "protocol", "adapter_sha256": "adapter",
                    "input_sha256": {"db": "data"}, "configuration": {"model": "mock", "seed": 307},
                    "upstream": {"commit": "pinned"}, "results": []}

    def row(self, strategy="no_recovery", reward=1, **extra):
        return dict(strategy=strategy, task_id="0", seed=307, fault="tool_error",
                    reward=reward, fault_exercised=True, **extra)

    def save(self, name, rows, **changes):
        doc = copy.deepcopy(self.doc)
        doc.update(results=rows, **changes)
        path = self.root / name
        path.write_text(json.dumps(doc), encoding="utf-8")
        return path

    def report(self, *paths):
        return build_report(load_snapshot(paths))

    def test_tasks_never_share_summary_or_pairs(self):
        a = self.row()
        b = dict(self.row("selective", 0), task_id="1")
        report = self.report(self.save("tasks.json", [a, b]))
        self.assertEqual({s["task"] for s in report["summary"]}, {"0", "1"})
        self.assertEqual(len(report["summary"]), 2)
        self.assertFalse(any(p["status"] == "eligible" for p in report["comparisons"]))

    def test_each_provenance_dimension_separates_comparisons(self):
        dimensions = {"adapter_sha256": "other", "protocol_sha256": "other",
                      "input_sha256": {"db": "changed"}, "upstream": {"commit": "different"},
                      "configuration": {"model": "other", "seed": 307}}
        reference = self.save("reference.json", [self.row()])
        for key, value in dimensions.items():
            with self.subTest(dimension=key):
                candidate = self.save("candidate.json", [self.row("selective")], **{key: value})
                report = self.report(reference, candidate)
                self.assertEqual(len(report["groups"]), 2)
                self.assertFalse(any(p["status"] == "eligible" for p in report["comparisons"]))

    def test_every_candidate_gets_a_valid_reference_contrast(self):
        methods = ["restart", "visible_retry", "checkpoint", "source_rollback", "selective",
                   "rollback_with_reflection", "verbal_correction", "adaptive"]
        rows = [self.row(reward=0)] + [self.row(method) for method in methods]
        report = self.report(self.save("all.json", rows))
        contrasts = [p for p in report["comparisons"] if p["reference"] == "no_recovery"]
        self.assertEqual({p["candidate"] for p in contrasts}, set(methods))
        self.assertTrue(all(p["status"] == "eligible" and p["deltas"]["reward"] == 1 for p in contrasts))

    def test_boundary_matched_controls_have_independent_eligibility(self):
        rows = [self.row("visible_retry", 0), self.row("verbal_correction"),
                self.row("source_rollback"), self.row("rollback_with_reflection")]
        report = self.report(self.save("controls.json", rows))
        controls = [p for p in report["comparisons"] if p["reference"] != "no_recovery"]
        self.assertEqual(len(controls), 2)
        self.assertTrue(all(p["status"] == "eligible" for p in controls))

    def test_repeated_null_reference_still_prevents_favorable_pair_selection(self):
        rows = [self.row(reward=None), self.row(reward=0), self.row("verbal_correction")]
        report = self.report(self.save("repeated.json", rows))
        contrast = next(p for p in report["comparisons"] if p["reference"] == "no_recovery")
        self.assertEqual(contrast["status"], "missing_or_ambiguous_pair")
        self.assertEqual(contrast["deltas"], {})
        summary = next(s for s in report["summary"] if s["strategy"] == "no_recovery")
        self.assertEqual(summary["extra_attempts_at_repeated_conditions"], 1)
        self.assertEqual(summary["ungraded"], 1)

    def test_missing_measurements_and_unexercised_outcomes_do_not_become_zero(self):
        rows = [self.row(total_tool_invocations=12), self.row(), self.row(reward=None, total_tool_invocations=90),
                dict(self.row(total_tool_invocations=1), fault_exercised=False)]
        report = self.report(self.save("missing.json", rows))
        summary = report["summary"][0]
        self.assertEqual((summary["attempts"], summary["graded"], summary["graded_with_coverage"]), (4, 3, 2))
        self.assertEqual((summary["total_tool_invocations_mean"], summary["total_tool_invocations_n"]), (12, 1))
        self.assertIsNone(summary["cached_reads_reused_mean"])
        self.assertEqual(summary["cached_reads_reused_n"], 0)

    def test_incomplete_provenance_cannot_pair_even_within_one_file(self):
        report = self.report(self.save("incomplete.json", [self.row(), self.row("selective")], input_sha256={}))
        self.assertEqual(report["comparisons"][0]["status"], "incomplete_or_inconsistent_provenance")

    def test_malformed_configuration_is_isolated_instead_of_paired(self):
        report = self.report(self.save("malformed-config.json", [self.row(), self.row("selective")], configuration="bad"))
        self.assertEqual(report["comparisons"][0]["status"], "incomplete_or_inconsistent_provenance")

    def test_malformed_result_rows_are_excluded_with_source_hash(self):
        report = self.report(self.save("malformed-row.json", ["bad"]))
        self.assertEqual(report["totals"]["attempts"], 0)
        self.assertEqual(report["excluded_sources"][0]["reason"], "invalid_result_schema")
        self.assertEqual(len(report["excluded_sources"][0]["sha256"]), 64)

    def test_mismatched_recorded_seed_invalidates_pair(self):
        rows = [dict(self.row(), seed=308), dict(self.row("selective"), seed=308)]
        report = self.report(self.save("seed.json", rows))
        self.assertEqual(report["comparisons"][0]["status"], "incomplete_or_inconsistent_provenance")

    def test_unfinished_and_truncated_files_are_explicitly_excluded(self):
        unfinished = self.save("running.json", [self.row()], ended_at=None)
        invalid = self.root / "truncated.json"
        invalid.write_text('{"action":', encoding="utf-8")
        report = self.report(unfinished, invalid)
        self.assertEqual(report["totals"]["attempts"], 0)
        self.assertEqual({r["reason"] for r in report["excluded_sources"]},
                         {"unfinished_artifact", "invalid_json_at_snapshot"})

    def test_real_schema_duration_and_termination_are_retained(self):
        report = self.report(self.save("schema.json", [self.row(duration=9.5, termination_reason="user_stop")]))
        self.assertEqual(report["rows"][0]["duration"], 9.5)
        self.assertEqual(report["rows"][0]["termination_reason"], "user_stop")

    def test_unverified_costs_are_excluded_from_means_and_deltas(self):
        a = self.row(estimated_attempt_cost_usd=.1, cost_usage_complete=True)
        b = self.row("selective", estimated_attempt_cost_usd=.2, cost_usage_complete=False)
        report = self.report(self.save("cost.json", [a, b]))
        self.assertNotIn("estimated_attempt_cost_usd", report["comparisons"][0]["deltas"])
        summary = next(s for s in report["summary"] if s["strategy"] == "selective")
        self.assertIsNone(summary["estimated_attempt_cost_usd_mean"])

    def test_snapshot_output_cannot_overwrite_and_embedded_data_is_escaped(self):
        path = self.save("output.json", [self.row()],
                         configuration={"seed": 307, "model": "</script><script>unsafe</script>"})
        report = self.report(path)
        output = self.root / "report"
        write_report(report, output)
        with self.assertRaises(FileExistsError):
            write_report(report, output)
        html = (output / "results_dashboard.html").read_text(encoding="utf-8")
        self.assertNotIn("</script><script>", html)
        self.assertEqual(json.loads((output / "report.json").read_text())["totals"]["attempts"], 1)


if __name__ == "__main__":
    unittest.main()
