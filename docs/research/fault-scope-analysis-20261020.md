# Fault Type Determines Optimal Recovery Scope
*Analysis note — October 20, 2026*

## Finding

Task-0 tool_error (seed 301) shows a clean contrast between selective and verbal_correction:

| Metric | selective (FAILED) | verbal_correction (SUCCEEDED) |
|---|---|---|
| reward | 0.0 | 1.0 |
| detected_at | step 8 | step 14 |
| boundary_step | step 6 | step 13 |
| invalidated_nodes | [9, 10] (2 nodes) | [19] (1 node) |
| prefetched | — | True |
| total_steps | 29 | 24 |
| tool_executions | 11 | 9 |
| termination | user_stop | user_stop |

Selective locates the fault correctly (exact_source_accuracy: True, predicted node 9 = ground truth node 9) and performs a valid rollback. But its dependency closure extends back to step 6 and invalidates two nodes, forcing re-execution of both. The agent consumes 29 steps and still fails.

Verbal_correction rolls back only one step (to the most recent snapshot, step 13) and immediately pre-fetches a fresh, correct result for the failing call. The agent continues from near the point of failure, needs only 24 steps, and succeeds.

## Why this matters

**For tool_error specifically:** the fault is a transient bad return value at a single node. Its downstream contamination is typically shallow — at most one or two dependent reads. A 1-step rollback + targeted prefetch resolves it with minimal re-execution and no deep state reset. Selective's dependency closure provides no advantage here because the "safe reuse" window is the same whether you look back 1 step or 2.

**For empty_read and wrong_user_id:** the story is different. empty_read injects a corrupt data value that propagates through multiple dependent nodes. wrong_user_id uses an incorrect identity throughout the interaction. These faults benefit from source_rollback/selective (which reset to a clean boundary) or rollback_with_reflection.

## Implication for adaptive routing

The `adaptive` strategy (arXiv 2608.11977 implementation) routes tool_error → selective based on Phase 1-3 data. The full dataset contradicts this:

| fault | adaptive routes to | empirically best |
|---|---|---|
| empty_read | source_rollback | source_rollback / rollback_with_reflection (both 1.00) |
| wrong_user_id | restart | selective / visible_retry / source_rollback (all 1.00 on task 0) |
| tool_error | selective | **verbal_correction (1.00 vs selective 0.50)** |

The adaptive strategy itself scores 0.50–1.00 depending on the fault. Its routing table was calibrated on a small prior sample and does not reflect the best available evidence.

## Research framing (RQ3/RQ4)

This result supports a specific claim: **optimal recovery scope is fault-type dependent, and a strategy that reuses prior work aggressively can fail when the rollback boundary is wider than the actual contamination extent.**

- RQ3 (reuse): verbal_correction preserves more valid work for tool_error than selective, because it barely discards anything.
- RQ4 (efficiency): verbal_correction uses fewer steps and tool calls for this fault type.
- RQ5 (safety): selective achieves exact source localization but still fails — correctness of localization does not guarantee recovery success.

## Connection to literature

- **verbal_correction** implements the shallow-correction idea from Reflexion/CRITIC (arXiv 2605.06737): do not roll back more than necessary; instead, patch the specific bad value and continue.
- **selective** implements dependency-closure from Dependency-Guided Rollback Repair (arXiv 2608.10502): invalidate all transitively affected nodes, preserve the rest. This is the right tool for deep structural contamination (task 1 results confirm this).
- Neither existing paper empirically maps fault type to optimal rollback scope on a standardized benchmark.

## What to do with this

1. Add to the paper's Results section as: "verbal_correction outperforms selective on tool_error because the fault does not require deep rollback; a targeted 1-step prefetch is sufficient."
2. Describe the adaptive routing miscalibration as: "adaptive performance is bounded by its routing table, which was calibrated on a small prior sample; re-routing to verbal_correction for tool_error would improve its score."
3. In the Evaluation section, separate fault types explicitly rather than averaging across them — the optimal strategy is fault-type-specific.
4. Phase 4a data (seeds 303-305, all 9 strategies) will confirm or complicate this: if verbal_correction wins consistently on tool_error across the new seeds, this is a robust finding.
