import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "Backend"))
from research.tau_recovery_matrix import build_cells, validate_counts


class MatrixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.protocol = json.loads((ROOT / "docs/research/tau-recovery-protocol.json").read_text())

    def full(self):
        p = self.protocol
        return build_cells(p, p["task_ids"], p["seeds"], p["faults"], p["strategies"])

    def test_full_matrix_matches_declared_counts(self):
        cells = self.full()
        p = self.protocol
        expected = len(p["task_ids"]) * len(p["seeds"]) * len(p["faults"]) * len(p["strategies"])
        references = len(p["task_ids"]) * len(p["seeds"])
        self.assertEqual(p["controlled_runs_planned"], expected)
        self.assertEqual(p["unfaulted_reference_runs_planned"], references)
        self.assertEqual(len(cells), expected + references)
        self.assertEqual(len({tuple(c.values()) for c in cells}), len(cells))
        self.assertEqual(sum(c["fault"] == "none" for c in cells), references)
        self.assertEqual(validate_counts(p), len(cells))

    def test_inconsistent_protocol_counts_are_rejected(self):
        p = dict(self.protocol, controlled_runs_planned=1)
        with self.assertRaisesRegex(ValueError, "Declared protocol counts disagree"):
            validate_counts(p)

    def test_subset_preserves_full_protocol_order(self):
        subset = build_cells(self.protocol, ["0"], [306, 307], ["empty_read"], ["no_recovery", "selective"], False)
        expected = [c for c in self.full() if c["task"] == "0" and c["seed"] in (306, 307)
                    and c["fault"] == "empty_read" and c["strategy"] in ("no_recovery", "selective")]
        self.assertEqual(subset, expected)
        self.assertEqual(len(subset), 4)

    def test_duplicate_selection_does_not_create_extra_trials(self):
        cells = build_cells(self.protocol, ["0", "0"], [306, 306], ["empty_read", "empty_read"], ["selective", "selective"], False)
        self.assertEqual(len(cells), 1)


if __name__ == "__main__":
    unittest.main()
