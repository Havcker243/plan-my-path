"""Offline tests for the fault-scope routing table.

These tests only touch the module-level routing rule, not the RecoveryController,
so they do not need tau2 or a live orchestrator.
"""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from research.tau_recovery import (
    ADAPTIVE_ROUTING_DEFAULT,
    ADAPTIVE_ROUTING_RULE,
    METHOD_VERSION,
    STRATEGIES,
)


class AdaptiveRouterTests(unittest.TestCase):
    def test_rule_covers_three_fault_scope_classes(self):
        self.assertEqual(set(ADAPTIVE_ROUTING_RULE), {"tool_error", "empty_read", "wrong_user_id"})

    def test_tool_error_routes_to_shallow_correction(self):
        self.assertEqual(ADAPTIVE_ROUTING_RULE["tool_error"], "verbal_correction")

    def test_empty_read_routes_to_snapshot_restoration(self):
        self.assertEqual(ADAPTIVE_ROUTING_RULE["empty_read"], "source_rollback")

    def test_wrong_user_id_routes_to_source_bounded_set(self):
        self.assertEqual(ADAPTIVE_ROUTING_RULE["wrong_user_id"], "selective")

    def test_default_falls_back_to_a_known_strategy(self):
        self.assertIn(ADAPTIVE_ROUTING_DEFAULT, STRATEGIES)
        self.assertNotEqual(ADAPTIVE_ROUTING_DEFAULT, "adaptive")

    def test_unknown_observation_uses_default(self):
        self.assertEqual(
            ADAPTIVE_ROUTING_RULE.get("inconsistent_read", ADAPTIVE_ROUTING_DEFAULT),
            ADAPTIVE_ROUTING_DEFAULT,
        )

    def test_every_rule_target_is_a_registered_strategy(self):
        for target in ADAPTIVE_ROUTING_RULE.values():
            self.assertIn(target, STRATEGIES)

    def test_method_version_signals_fault_scope_routing(self):
        self.assertIn("fault-scope", METHOD_VERSION)


if __name__ == "__main__":
    unittest.main()
