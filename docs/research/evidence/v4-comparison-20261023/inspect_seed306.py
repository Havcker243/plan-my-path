"""Read-only inspection of selected completed seed-306 trajectories.

Labels describe recorded actions and evaluator results, not causal attribution.
Run with Backend/.venv/Scripts/python.exe from any directory.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CAMPAIGN = ROOT / "docs/research/baselines/results/tau-matrix-20261022T085549Z-4a16c3"
CASES = ("cell-006.json", "cell-007.json", "cell-018.json", "cell-020.json", "cell-024.json", "cell-025.json")


def inspect(path):
    raw = path.read_bytes()
    row = json.loads(raw)["results"][0]
    grading = row["simulation"]["reward_info"]
    writes = [n for n in row["trace"] if n["kind"] == "write" and n["status"] == "active"]
    source_id = (row.get("source_scoring_only") or {}).get("source_node")
    source = next((n for n in row["trace"] if n["id"] == source_id), None)
    retries = []
    if source:
        retries = [n for n in row["trace"] if n["kind"] == "read"
                   and int(n["id"]) > int(source_id) and n["status"] == "active"
                   and n["tool"]["name"] == source["tool"]["name"]
                   and n["tool"]["arguments"] == source["tool"]["arguments"]]
    db_match = (grading.get("db_check") or {}).get("db_match")
    if row["reward"] == 1:
        outcome = "official_success"
    elif not writes:
        outcome = "no_active_mutation_before_termination"
    elif db_match is False:
        outcome = "mutation_performed_but_official_db_check_failed"
    else:
        outcome = "other_graded_failure"
    return {
        "source": str(path.relative_to(ROOT)), "source_sha256": hashlib.sha256(raw).hexdigest(),
        "strategy": row["strategy"], "fault": row["fault"], "seed": row["seed"],
        "reward": row["reward"], "fault_exercised": row["fault_exercised"],
        "observed_outcome": outcome, "termination_reason": row["termination_reason"],
        "reward_basis": grading["reward_basis"], "reward_breakdown": grading["reward_breakdown"],
        "db_match": db_match,
        "write_checks": [{"tool": check["action"]["name"], "action_match": check["action_match"],
                          "expected_new_item_ids": check["action"]["arguments"].get("new_item_ids")}
                         for check in grading.get("action_checks", []) if check.get("tool_type") == "write"],
        "active_writes": [{"tool": n["tool"]["name"], "step": n["attempt_step"],
                           "actual_new_item_ids": n["tool"]["arguments"].get("new_item_ids")} for n in writes],
        "events": [{key: event[key] for key in ("detected_at_attempt_step", "boundary_attempt_step",
                    "correction_delivered", "reflection_injected", "correction_delivery_locations") if key in event}
                   for event in row.get("events", [])],
        "subsequent_matching_reads": len(retries),
        "subsequent_matching_reads_without_error": sum(not n["output"]["error"] for n in retries),
        "total_tool_invocations": row["total_tool_invocations"], "cached_reads_reused": row["cached_reads_reused"],
    }


if __name__ == "__main__":
    result = {"scope": "Selected-case trajectory inspection; not representative statistics or causal evidence",
              "cases": [inspect(CAMPAIGN / name) for name in CASES]}
    Path(__file__).with_name("seed306-inspection.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps([{key: row[key] for key in ("strategy", "fault", "reward", "observed_outcome")}
                      for row in result["cases"]], indent=2))
