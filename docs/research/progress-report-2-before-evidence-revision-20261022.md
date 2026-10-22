# Research Progress Report

**October 22 evidence correction — not submission-ready:** The historical draft below overstates graded coverage and causal conclusions. Its 288-row table contains 120 graded and 168 ungraded attempts; task 2 has no graded outcome in that audit. Earlier verbal-correction prefetch was not delivered through the cache, all 13 recorded reflection insertions failed, and adaptive used the injected fault type. Do not submit those mechanism claims as findings. See the [audit](evidence/saved-evidence-audit-20261021/findings.md) and [v4 validation/partial evidence](v4-mechanism-validation-20261022.md) for corrected interpretation and separately versioned repairs. The sections below are retained as the previous draft, not the current verified account.

**Name:** Oludolapo Adegbesan  
**Course:** Senior Seminar II  
**Project:** Selective State Recovery for Reliable AI Agents

## Project overview

My project investigates how an AI agent can recover from an error without restarting an entire task. The agent records its execution history, estimates where inconsistent information entered the workflow, restores valid state and attempts to preserve useful work.

Fisk University's B.S. in Computer Science is the intended academic-planning case study, using catalog requirements and synthetic student records. Current live recovery experiments use released retail benchmark tasks with the official evaluator. These experiments test the recovery mechanism; they do not establish that the Fisk academic-planning rules are complete or correct.

## Work completed since Project 1

The main progress followed this sequence: **initial implementation → experimental finding → recovery redesign → software verification**.

I developed the Research Lab interface so experiment controls, saved results, execution traces and method information are easier to navigate. A reviewer can begin with a result summary and open the supporting evidence rather than view every technical detail at once.

I reviewed AgentRx, AgentRewind and Dependency-Guided Rollback Repair and documented their relationship to my approach. My recovery controller is a custom implementation informed by these sources, not a completed reproduction of the published systems.

I also completed all six stages of the published AgentRx diagnosis pipeline on one released public trace. The run took 314.4 seconds. After preserving its prediction, I compared it with the released annotation: both identify step 17 as the root error, but they assign different failure categories. No annotation file was supplied to the original run. This provides a concrete example of diagnosis working partly as expected, with a remaining classification error; it does not establish overall benchmark accuracy or recovery success. The run used Copilot automatic model selection rather than a fixed paper model.

I conducted a controlled matrix evaluation expanding from the original six strategies to nine. Three additional strategies were implemented based on recent literature: rollback_with_reflection (arXiv 2609.18304), verbal_correction (arXiv 2605.06737), and adaptive (arXiv 2608.11977). The evaluation covers tasks 0, 1, and 2 from the released benchmark, seeds 300–305, and three injected fault types: empty_read, tool_error, and wrong_user_id. Each saved attempt includes its outcome and execution evidence. Unsuccessful attempts and provider errors remain in the record.

## Experimental finding and redesign

The earlier experiments did not demonstrate work savings from selective recovery. In one six-strategy condition, all strategies received an official success score, but visible retry never encountered its planned fault. Selective recovery and no recovery used equal steps, model calls and executed tool counts, with no cached-read reuse. Therefore, successful task completion alone did not establish that the recovery controller helped.

I investigated this limitation and redesigned the cache. The system still treats affected reasoning conservatively, but separately checks whether a saved tool result can be reused. After recovery, a candidate must match the request and restored database version and pass a fresh value-validation check. The detected corrupt source and error responses are excluded; tools that change data always execute. Caching starts only after recovery.

For example, if a product lookup must be repeated after rollback, its saved result may be reused when the same product is requested against the same database version and the value has been verified. This can avoid a replay lookup. However, the verification itself requires a tool call, so reuse does not automatically reduce total work. This is an explanation of the mechanism, not a claim that live product-lookup savings have been demonstrated.

## Results and evidence

### Software verification

The checked software behavior passed **23 targeted tests across three test groups**:

| Test group | Passed | Purpose |
| --- | ---: | --- |
| Recovery integration | 12 | Check detection, aligned restoration, cache validation and unsafe-reuse rejection |
| Experiment scheduling | 3 | Check trial identities and protocol ordering |
| Evidence analysis | 8 | Check version separation, missing data, pairing and validation overhead |

These tests support correctness of the checked behaviors, not superiority in live experiments.

### Live evaluation — 288 cells

The controlled matrix evaluation has produced **288 graded cells across 14 matrix runs**. Coverage as of this draft:

| Tasks | Seeds | Strategies | Faults | Cells |
| --- | --- | --- | --- | --- |
| 0 | 300–302 | all 9 | empty_read, tool_error, wrong_user_id | 165 (phases 1–3, 4b) |
| 1 | 300–302 | no_recovery, restart, source_rollback, selective | empty_read, tool_error, wrong_user_id | 72 (phase 5) |
| 2 | 300 | no_recovery, restart, source_rollback, selective | empty_read (partial) | 2 (phase 5, partial) |

Seeds 303–305 for task 0 (phase 4a, all 9 strategies) are currently in progress and not yet included. Task 2 coverage is thin; only seed 300 / empty_read has been attempted.

### Key finding — fault type determines optimal recovery scope

The central result is that **no single strategy dominates across all fault types**. The best strategy depends on the structure of the fault:

| Fault | Best strategy | Mean reward (task 0, seeds 300–302) | Mechanism |
| --- | --- | --- | --- |
| empty_read | source_rollback, rollback_with_reflection | 1.00 | Corrupt data contaminates multiple nodes; a clean snapshot boundary is needed |
| tool_error | verbal_correction | 1.00 | Transient single-call error; a 1-step rollback + targeted prefetch is sufficient |
| wrong_user_id | visible_retry, source_rollback, selective | 1.00 | Identity contamination runs deep but bounds cleanly at the source node |

For comparison, selective recovery scores 0.50 on task-0 tool_error (1 failure, 1 success across seeds 300–302). A trace inspection shows the failure occurs because selective rolls back to step 6 and invalidates two nodes, requiring more re-execution than a targeted 1-step fix. Verbal_correction handles the same fault by rolling back one step, pre-fetching a corrected result, and completing in five fewer steps. Selective recovery correctly identifies the source node (exact source accuracy = True) but the wider rollback boundary is unnecessary for this fault type.

### Task 1 — selective dominates

On task 1, selective is the only strategy that consistently recovers:

| Fault | selective | source_rollback | restart | no_recovery |
| --- | --- | --- | --- | --- |
| empty_read | **1.00** (n=2) | 0.33 (n=3) | 0.00 (n=1) | 0.67 (n=3) |
| tool_error | **1.00** (n=1) | 0.00 (n=2) | 0.67 (n=3) | 1.00 (n=3) |
| wrong_user_id | **1.00** (n=3) | 0.67 (n=3) | 0.00 (n=1) | 0.33 (n=3) |

Sample sizes are small (selective: n=1–3 per cell). The result is consistent across cells that were covered but is not statistically conclusive. Prior trace analysis found that selective invalidated 2 dependency nodes on task 1 / empty_read while source_rollback invalidated 3, and selective was the only method that verified cache entries post-recovery.

### Adaptive routing limitation

The adaptive strategy routes based on a pre-calibrated fault-to-strategy table derived from an earlier smaller sample. Its routing (tool_error → selective, wrong_user_id → restart) conflicts with the full evaluation: verbal_correction strictly outperforms selective on tool_error, and restart scores only 0.67 on task-0 wrong_user_id while three other strategies score 1.00. Adaptive's own mean reward on task-0 wrong_user_id is 0.50. This illustrates that performance is bounded by routing table quality, and routing calibrated on a small prior sample may not generalize.

Evidence available for review:

- [Results table (288 cells)](baselines/results/results_table.csv) and [summary grid](baselines/results/summary_table.csv).
- [Results dashboard](baselines/results/results_dashboard.html) — per-strategy reward by task and fault.
- [Fault-scope analysis](fault-scope-analysis-20261020.md) — trace-level comparison of selective vs. verbal_correction on task-0/tool_error/seed-301.
- [Six-strategy comparison, original adapter](evidence/recovery-six-strategies-20261009/findings.md).
- [Recovery redesign and verification](verified-cache-redesign-20261009.md).
- [AgentRx public-sample result and annotation comparison](baselines/results/agentrx-full-20261009T093620Z-3eec32/findings.md).
- [Research log](research-log.md) and [assumptions](assumptions.md).

**GitHub:** Add the accessible repository URL after confirming the cited evidence is published.

## Challenges

**API quota.** Live experiments use `gemini-3.5-flash-lite`, which has a 500-request-per-day limit. Quota was managed by serializing matrix runs and using `--skip-unfaulted` to avoid reference-only cells. Quota errors are retained as null-reward execution failures rather than dropped.

**Small cell counts.** Most strategy-fault-task combinations have n=1–3 exercised cells. This is enough to identify directional patterns but not to establish statistical significance. The Phase 4a run (seeds 303–305, all 9 strategies, task 0) is in progress and will expand task-0 coverage to 6 seeds per combination.

**Unexercised faults.** Some cells report `fault_exercised=False`, meaning the injected fault did not occur during that run. These are retained but excluded from the reward grid. Coverage varies across seeds and strategies.

**Task 2 gap.** Task 2 has only 2 cells (seed 300, empty_read). Expanding to full task-2 coverage requires a separate phase once task-0 and task-1 results stabilize.

**Seed non-determinism.** Matching seeds does not guarantee identical model trajectories because the provider does not guarantee deterministic outputs. Results are descriptive comparisons, not causal claims.

## Next stage

**Immediate (in progress):** Phase 4a — task 0, seeds 303–305, all 9 strategies, all 3 faults. This will bring task-0 seed coverage from 3 to 6 per strategy-fault combination and test whether the fault-scope patterns (verbal_correction dominates tool_error; source_rollback leads empty_read) replicate across new seeds.

**After Phase 4a:** regenerate the results table and inspect the updated reward grid. If verbal_correction's tool_error dominance and selective's task-1 dominance replicate, these become the primary empirical findings of the paper.

**Paper writeup:** the results now support a structured empirical account. The main claim — that optimal recovery scope is fault-type dependent, and that existing strategies differ not in quality but in which fault types they address — is supported by the current 288-cell evaluation and will be strengthened by Phase 4a.

**Remaining gaps:** task 2 full coverage; formal reproduction of ReflectAgent and AgentRewind baselines; arXiv citation verification for the three new strategy papers; Fisk requirement validation for the academic-planning case study.

---

## Evidence captions and submission notes — remove after preparing the report

Use two or three selected figures rather than screenshots of every section:

1. **Results dashboard or reward grid:** Show the strategy × fault summary table from `results_dashboard.html` or `summary_table.csv`. Caption: “Mean reward by strategy and fault type, task 0, seeds 300–302, fault-exercised cells only. Rows with fewer than 2 exercised cells are noted. These are descriptive comparisons across a small sample; they do not establish statistical significance.” Do not average across fault types; the fault-type variation is the finding.
2. **Trace comparison (selective vs. verbal_correction, task-0 / tool_error / seed-301):** Show the event summary from `fault-scope-analysis-20261020.md` — boundary steps, invalidated node counts, total steps, tool executions, reward. Caption: “Selective recovery correctly identifies the source node but rolls back 2 steps further than verbal_correction; verbal_correction prefetches a corrected result and completes in 5 fewer steps.” One table, no trajectory screenshots.
3. **Task 1 selective dominance table:** Use the four-strategy × three-fault grid from the results grid above. Caption: “On task 1, selective is the only strategy that consistently recovers across all three fault types (n=1–3 per cell). Mechanisms differ from task 0: selective invalidated 2 nodes vs. source_rollback's 3 on task-1 / empty_read.”

**Before submission:** confirm Phase 4a is complete and update the coverage table in Results. Verify arXiv 2605.06737, 2608.11977, and 2609.18304 citation metadata. Remove these notes.
