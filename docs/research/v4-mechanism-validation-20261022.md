# Recovery v4: mechanism validation and bounded comparison

October 22 continuation: the [all-strategy evidence snapshot](evidence/tables-current-20261022/README.md) supersedes the older analyzer limitation for new reporting. It supports every method against no recovery and the visible-retry/correction and source-rollback/reflection controls. The 14-attempt snapshot below remains historical. The seed-306 campaign was confirmed active during the continuation; no overlapping live run was launched. See the [revised progress report](progress-report-2-draft.md) for the fixed newer inventory and interpretation.

Recorded October 22, 2026. This is a new method/protocol group. Historical live outcomes do not evaluate the repaired mechanisms.

October 23 execution update: the [bounded-comparison record](evidence/v4-comparison-20261023/README.md) documents five attempted seed-307 cells and three unattempted follow-up cells after quota exhaustion. The canonical [selection transcription](evidence/v4-comparison-20261023/bounded-plan.json) preserves the conditions below; the original planned-only directories are no longer present in the shared workspace. A separate seed-307 campaign was discovered and is retained rather than silently adopted as this plan's results.

## Changes and checked behavior

- Verbal correction now re-reads the suspected call against the restored database and replaces its matching tool response in pending input and restored histories. Matching uses call ID, requestor and original canonical value. Unrelated batch results and call/timestamp metadata are preserved. Delivery is recorded separately from cache reuse; it is not a memoization hit. A failed read or absent model-visible target raises an execution error rather than reporting successful correction.
- Reflection now constructs the upstream concrete `UserMessage` and inserts it into both agent state and trajectory before the outstanding assistant tool call. The model sees the note, and the assistant-call/tool-result sequence remains intact. This is a controller-authored note, not generated self-reflection.
- Adaptive now classifies the observed mismatching result and its deterministic revalidation. An observed error flag selects verbal correction; other inconsistencies select source rollback. The heuristic never reads configured fault identity for routing and is not claimed to be optimal.
- Matrix creation rejects declared counts inconsistent with its dimensions. The v4 protocol defines three tasks, three seeds (306–308), three faults and nine strategies: 243 controlled cells plus nine references. This is a possible full plan, not completed coverage or authorization to launch it automatically.

Selective and source rollback still restore the same pre-source snapshot. Selective separately validates saved reads; fewer invalidated graph labels alone do not demonstrate preserved runtime work. Direct correction does not prove that previously derived reasoning is clean.

The pre-change [adapter](protocol-archive/tau-recovery-v3-before-delivery-fix-20261022.py) and [protocol](protocol-archive/tau-recovery-v3-before-delivery-fix-20261022.json) are archived. Historical result artifacts and summary CSVs were not rewritten. New artifacts record `method_version: v4-observed-routing-and-delivery` alongside source and protocol hashes.

## Software validation

Four new regression checks first reproduced the old defects (three failures and one missing-method error). After implementation:

| Check group | Passed | Evidence scope |
| --- | ---: | --- |
| Recovery integration | 19 | Original 12 plus seven delivery/routing checks, using scripted speakers and released tools/evaluator |
| Matrix scheduling | 4 | Unique cells, ordering, deduplication and declared-count rejection |
| Saved-evidence analysis | 8 | Null outcomes, provenance separation, ambiguous pairs and tool overhead |

The 16-test integration suite passed, followed by three additional correction-safety tests; all 19 distinct checks passed. The 12 scheduling/analysis checks passed together. These are software checks, not live performance trials.

Commands from the repository root:

```powershell
$env:LITELLM_LOCAL_MODEL_COST_MAP='True'
.research-upstream/tau-bench/.venv/Scripts/python.exe Backend/tests/test_tau_recovery.py
Backend/.venv/Scripts/python.exe -m unittest discover -s Backend/tests -p test_recovery_*.py
```

The local cost-map setting avoids an unnecessary library metadata download. Analysis tests need permission to create their normal temporary fixture files.

## Existing live v4 artifacts discovered during this work

Two additional campaign directories appeared in the shared workspace; neither was launched by this validation work. Their manifests say `running`; that status alone does not prove a process remains alive. The [saved snapshot](evidence/v4-validation-20261022/summary.json) includes only completed cell artifacts matching the checked current adapter hash, with recorded input hashes:

- `tau-matrix-20261022T053348Z-ffed13`: 13 completed attempts included.
- `tau-matrix-20261022T085549Z-4a16c3`: one completed attempt included.

At snapshot time there were 14 completed attempts, 12 graded and two ungraded service errors, in one provenance/configuration group. All 12 graded attempts reached the injected fault. The snapshot remains fixed even if the campaign directories later gain files.

The first campaign's empty-read condition records reward 1 for reflection and verbal correction, with `reflection_injected: true` and `correction_delivered: true` respectively. These live event records are consistent with the offline delivery checks; they do not isolate a performance benefit from those interventions. Selective has zero cache hits and 37 total tool invocations in this condition; verbal correction also has zero cache hits and 33 total invocations. Successful completion still does not demonstrate saved work.

Importantly, no-recovery / empty_read / seed 306 appears twice under matching recorded conditions: reward 0 in the first campaign and reward 1 in the second. Both are retained. The analyzer reports zero eligible no-recovery/selective pairs because the empty-read reference is repeated and the wrong-user-id comparison is incomplete. Do not select the failing reference to manufacture an improvement.

## Next bounded comparison: seed 307

The initial planned-only seed-306 subsets created here were marked `superseded_before_execution` once the other attempts were discovered. Replacement plans use seed 307 and were materialized without model calls, before inspecting the seed-306 outcome values:

| Saved plan | Conditions | Selected cells |
| --- | --- | ---: |
| [Tool-error selection](evidence/v4-comparison-20261023/bounded-plan.json) | Task 0, seed 307; no-recovery, visible retry, verbal correction, adaptive; one unfaulted reference | 5 |
| [Empty-read selection](evidence/v4-comparison-20261023/bounded-plan.json) | Task 0, seed 307; no-recovery, source rollback, reflection; no extra unfaulted reference | 3 |

These are feasibility comparisons with one seed, not enough to establish a best method. Their aim is to compare delivered shallow correction with the same shallow boundary without correction, and delivered reflection with the same source rollback without reflection.

Before execution, confirm that no other campaign is running or has already attempted seed 307, that adapter/protocol hashes still match, and that provider capacity is available. Run serially. A repeated CLI command creates a fresh campaign; the current runner has no resume/skip-existing implementation. Do not silently repeat unsuccessful or ungraded attempts. Any capacity-driven continuation must declare its remaining cells before observing replacement outcomes.

For each selected cell, retain reward or execution error, fault coverage, detected source/boundary, actual correction/reflection delivery, total tool invocations including validation, model calls, elapsed time and cache hits. Report every selected cell, including unexercised faults and provider failures. The existing analyzer computes matched deltas only for no-recovery/selective; other strategy contrasts require explicit task/fault/seed and provenance checking before interpretation.

## Consequences for the paper

Use “strategy performance varies across observed task/fault conditions” as a descriptive result. Treat fault-dependent optimal recovery scope as a hypothesis. Remove causal claims that old verbal-correction wins were due to delivered prefetch, that old reflection wins demonstrate reflection, or that fewer invalidated graph nodes establish more preserved work. The older 288-row table contains 120 graded and 168 ungraded attempts; task 2 had no graded outcome in that audit. The progress report needs these corrections before submission.
