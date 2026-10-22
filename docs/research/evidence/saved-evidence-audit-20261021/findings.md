# Saved-evidence and mechanism audit — October 21, 2026

This audit reads the local matrix cell files and runs scripted-speaker mechanism probes. It makes no new live model calls and does not alter experimental adapters, protocols, or historical results. Counts include the currently untracked `tau-matrix-20261021T045425Z-6d51a8` directory. They describe this filesystem snapshot, not necessarily published evidence.

## Research interpretation

The study asks when an agent can recover from corrupted tool information while preserving valid work. Its present empirical contribution is a comparison of recovery interventions on controlled extensions of released retail tasks. Academic-planning correctness, faithful reproduction of published recovery systems, safe reasoning reuse, and net work savings remain separate unestablished claims.

Fault- and task-dependent performance is a useful hypothesis. The current data cannot establish an optimal recovery scope or attribute outcome differences to rollback depth alone. Detection timing, different model/user trajectories, incomplete coverage, implementation differences, and repeated attempts remain confounders.

## Evidence inventory

The existing provenance-aware analyzer processed all 404 `results` entries in local `tau-matrix-*/cell-*.json` files:

| Task | Attempts | Graded | Graded with fault exercised |
| --- | ---: | ---: | ---: |
| 0 | 332 | 120 | 96 |
| 1 | 36 | 32 | 28 |
| 2 | 36 | 0 | 0 |
| Total | 404 | 152 | 124 |

There are 252 ungraded attempts. Recorded error classes are 229 RateLimitError, 15 ServiceUnavailableError, 3 ValueError, 2 BadRequestError, and one each APIConnectionError, InternalServerError, and AuthenticationError. These are artifact labels, not independent diagnoses of the service failures.

The older `results_table.csv` contains 288 attempts: 120 graded and 168 ungraded. Its task counts are 216 / 36 / 36 for tasks 0 / 1 / 2. The progress report's description of “288 graded cells” and its task coverage table disagree with that file. Task 2 has attempts but no graded result in the full local snapshot.

The October 21 first run contains 35 saved result entries, 32 graded. The later purported resume contains 81 ungraded entries (80 RateLimitError, one BadRequestError). This is not successful completion of the remaining comparison.

## Comparisons that survive existing provenance checks

[summary.json](summary.json) and [summary.md](summary.md) are generated using `Backend/research/analyze_recovery.py`. Its grouping separates protocol, adapter, inputs, upstream and complete recorded configuration, including seed. Five distinct adapter hashes occur; the analyzer produces 19 condition groups. It does not arbitrarily choose among repeated attempts.

Ten no-recovery/selective pairs satisfy the existing rules: one graded, fault-exercised attempt per strategy in the same recorded conditions. Across those pairs, selective has higher reward in three, equal reward in six, and lower reward in one. These counts describe the included pairs; they are not an unbiased estimate or a significance test. Sixty candidate task/fault/seed groups are incomplete, ambiguous, ungraded or unexercised under the pairing rules.

All ten eligible pairs record zero selective cache reuse. Across all saved attempts, recorded cache hits sum to zero for every strategy. Missing measurements in ungraded attempts are not proof of zero activity. There is no demonstrated cached-read reuse or net work-saving advantage in this inventory.

## Mechanism discrepancies

### Verbal correction does not deliver its prefetched correction through the cache

The current adapter's `response()` reads the cache only when `strategy == "selective"`. `recover()` for `verbal_correction` saves a fresh response and marks it verified, but subsequent responses for that strategy cannot enter the cache path. Additionally, the cached entry retains the detected source node ID, which the cache safety predicate excludes. Merely broadening the strategy condition would therefore be insufficient.

Ten historical events report successful verbal-correction prefetch, with no recorded cache hits. The offline probe also reports prefetch success and zero reuse. The result is evidence of a shallow rollback intervention with an extra fresh read; it does not support the stated mechanism that the corrected prefetched value is supplied to the agent. A successful run could instead reflect ordinary subsequent tool execution and trajectory variation.

### Reflection injection fails in the observed events

All 13 saved reflection recovery events report `reflection_injected: false`. The offline probe reproduces that status, and its agent-input inspection sees no reflection note. The code attempts to instantiate upstream `Message`, which is a union type rather than a concrete message class, and suppresses exceptions around construction and insertion.

Even a successfully constructed note appended only to `orchestrator.trajectory` would not establish delivery: the pinned orchestrator passes the pending message and `agent_state` to the agent, whose prompt uses `state.messages`. Those paths must be updated coherently and tested. Current reflection outcomes cannot establish a benefit from a reflection note.

### Adaptive uses experiment-provided fault identity

Adaptive chooses its effective method using `self.fault`, the configured injection type. The mismatch detector itself avoids injection source labels, but adaptive routing receives experiment-provided fault identity. This should be described as fault-type-informed routing, not autonomous fault classification. Its selective route validates the cache but is also excluded from cache consumption by the strategy condition.

### Selective and source rollback restore the same runtime snapshot

Both restore the pre-source snapshot. Their invalidated-node labels differ, and selective separately validates saved read values for possible reuse. With zero observed cache hits, fewer invalidated DAG labels alone do not show that more runtime work was retained. Outcome differences cannot be causally credited to the smaller invalidation set without an intervention that isolates actual reused state.

## Other reproducibility problems

- `build_results_table.py` retains adapter/protocol prefixes in its flat CSV but pools them in the strategy summary. Its dashboard payload omits task identity, so the grid labeled task 0 can include other tasks. Use provenance-aware outputs for research comparisons.
- The live row schema records `duration` and `termination_reason`; the table builder reads `wall_seconds` and `exit_reason`. Blank table fields do not establish missing source measurements.
- The current protocol lists 3 tasks × 6 seeds × 3 faults × 9 strategies = 486 controlled cells, plus 18 references. Its declared controlled count is 243. The runner's full-total label is consequently inconsistent with its generated Cartesian plan.
- `tau_recovery_matrix.py` always allocates a fresh output directory. It contains no existing-cell skip/resume implementation. Repeating its command creates another attempt set rather than resuming missing cells. The log's resume description needs correction.
- No-recovery includes normal agent retry and alternative information paths. Its success is a valid comparison outcome. A fired fault need not materially contaminate a downstream action.

## Recommended next stage

1. Correct evidence counts and soften causal explanations in the report. Keep historical outcomes and the already archived table intact.
2. Version a new protocol/adapter before changing behavior. Specify actual correction delivery, reflection delivery, and whether adaptive receives or infers fault type. Avoid silently repairing archived methods and reinterpreting old rewards.
3. Add targeted offline checks for model-visible correction/reflection, cache eligibility, routing information access, task-specific aggregation, and matrix cardinality. Existing strategy smoke tests only establish that execution completes.
4. Repair evidence aggregation and resume semantics before launching more cells. Use recorded configurations and a declared repeat-attempt rule.
5. Run a bounded, frozen comparison only after mechanism checks pass and provider capacity is available. Evaluate success, fault coverage/impact, total tool invocations including validation, and actual reuse separately.

The immediate priority is mechanism validity and interpretable evidence, before increasing sample size.

## Reproduction

Run `mechanism_probe.py` in this directory from the repository root using `.research-upstream/tau-bench/.venv/Scripts/python.exe`. It reuses the existing scripted-speaker fixtures with real local tools/evaluator and records agent-visible reflection, prefetch events and cache reuse in [mechanism-probe.json](mechanism-probe.json). These are software inspections, not research task-performance trials.

The summary inputs and their SHA-256 hashes are recorded in `summary.json`. Its paths refer to this local workspace. The summary includes every discovered matrix cell artifact and preserves null rewards and ambiguous attempts.
