"""Offline mechanism inspection using existing scripted-speaker test fixtures.

Run from the repo root with the pinned tau interpreter. No provider calls.
This records current behavior; it does not repair or evaluate the strategies.
"""
import importlib.util
import json
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "Backend"))
spec = importlib.util.spec_from_file_location(
    "recovery_test_fixture", ROOT / "Backend/tests/test_tau_recovery.py"
)
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)

from tau2.agent.llm_agent import LLMAgent


def inspect_strategy(strategy):
    observed = []
    original = LLMAgent._generate_next_message

    def inspect(agent, message, state):
        messages = list(state.messages) + [message]
        observed.append(any(
            "[System note: a tool call earlier" in (getattr(m, "content", None) or "")
            for m in messages
        ))
        return original(agent, message, state)

    with patch.object(LLMAgent, "_generate_next_message", inspect):
        row = fixture.TauRecoveryTests().execute(strategy)
    return {
        "strategy": strategy,
        "fault_exercised": row["fault_exercised"],
        "events": [{k: e[k] for k in (
            "reflection_injected", "verbal_correction_prefetched", "effective_strategy"
        ) if k in e} for e in row["events"]],
        "reflection_note_in_final_trajectory": any(
            "[System note: a tool call earlier" in (m.get("content") or "")
            for m in row["simulation"]["messages"]
        ),
        "reflection_note_visible_to_agent": any(observed),
        "cached_reads_reused": row["cached_reads_reused"],
        "tool_executions": row["tool_executions"],
        "validation_tool_calls": row["validation_tool_calls"],
    }


if __name__ == "__main__":
    result = {
        "scope": "Scripted-speaker software inspection; not live performance evidence",
        "strategies": [inspect_strategy(s) for s in (
            "source_rollback", "rollback_with_reflection", "verbal_correction", "adaptive"
        )],
    }
    output = Path(__file__).with_name("mechanism-probe.json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
