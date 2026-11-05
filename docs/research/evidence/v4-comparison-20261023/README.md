# Seed-307 bounded recovery comparison — October 23, 2026

## Execution and preserved scope

The October 22 plan selected eight cells. This continuation executed its five-cell tool-error/reference block as `tau-matrix-20261023T063612Z-3cb753`, after a read-only check found no matching `python.exe` tau recovery process and the saved-artifact check found no prior seed-307 attempt. These checks were point-in-time observations, not a cross-session lock. Adapter and protocol hashes matched the declared v4 versions. No algorithm or protocol changes were made.

The block completed with three graded outcomes and two quota errors. The recorded block-boundary stop rule therefore prevented this work from launching the three-cell empty-read follow-up. There were no replacement attempts or retries. The five attempted cells and three unattempted cells are distinct in [execution-summary.json](execution-summary.json). [bounded-plan.json](bounded-plan.json) transcribes the earlier selection and explicitly records that this transcription was written after the first block started; it is not represented as a new pre-run registration.

## Five-cell results

| Fault | Strategy | Official reward | Fault fired | Intervention / execution |
| --- | --- | ---: | --- | --- |
| None | No recovery | 0 | Not applicable | User stopped before exchange mutation |
| tool_error | Visible retry | 1 | Yes | Source correctly detected; task completed |
| tool_error | Verbal correction | 0 | Yes | Source correctly detected and correction delivered; user stopped before mutation |
| tool_error | Adaptive | Ungraded | No | Provider `RateLimitError` |
| tool_error | No recovery | Ungraded | No | Provider `RateLimitError` |

The provider reported exhaustion of its configured free-tier request quota, with a limit of 500 in the recorded error. This is an execution failure, not an evaluated task failure. No paid-provider switch, model change or quota-failure replacement was made. The unfaulted reference is one instrumented task attempt, not an unchanged published benchmark accuracy estimate.

## Boundary-matched observation

Both graded faulted methods detected the source at attempt step 8 and restored boundary step 7. Visible retry succeeded; verbal correction delivered the fresh value but failed. The latter used six fewer attempt steps, four fewer recorded model calls and one fewer total tool invocation, and terminated about 32.5 seconds earlier. Those reductions accompany an unsuccessful task and must not be presented as an efficiency win.

For comparison, the completed seed-306 tool-error cases have the opposite observed ordering:

| Seed | Visible retry reward | Verbal correction reward | Correction delivered |
| --- | ---: | ---: | --- |
| 306 | 0 | 1 | Yes |
| 307 | 1 | 0 | Yes |

The two seed-307 outcomes have matching detection/boundary counters, but not guaranteed-identical model/user histories. Two opposite observations do not establish equality, superiority, a probability of success or a causal intervention effect. They undermine the previous claim that verbal correction is already established as the best response to tool errors. Fault type alone does not reliably rank these methods in the observed tiny sample.

The missing faulted no-recovery grade prevents a recovery-versus-no-recovery comparison for this seed. The unfaulted reward-zero case also ends before mutation, so this termination mechanism can occur without an injected fault in the observed task.

## Other campaign and combined evidence

A separate seed-307 campaign, `tau-matrix-20261023T063045Z-1c99a5`, was discovered in the shared workspace after the initial checks. It is not this bounded block. Its saved attempts are retained in the full-history snapshot and are not substituted for this work's three unattempted follow-up cells. Initial process/artifact checks cannot establish serialization throughout execution across independent sessions; shared capacity and timing remain confounders.

The fixed [October 23 full-history snapshot](../tables-current-20261023/README.md) contains 460 completed attempts: 194 graded and 266 ungraded, across 21 condition groups, with three unfinished source files excluded explicitly. It includes 56 v4 attempts, 42 graded. At that snapshot, the visible-retry/verbal-correction tool-error contrast on seed 307 passes the exactly-one-attempt pairing rule. Any later duplicate attempts must remain visible and may change combined-history eligibility; do not select a favorable campaign after observing results.

The dashboard runtime check passed all 27 available condition/task views. Every source and the analyzer are hashed in the snapshot. Older snapshots remain unchanged.

## Trajectory findings and next work

[The seed-306 inspection](seed306-findings.md) distinguishes missing mutations from executed-but-wrong mutations and documents a no-recovery success without retrying the failed read. Detection, delivery, action execution and official correctness are separate outcomes.

Before further live execution, reconcile all seed-307 attempts and active processes, confirm provider capacity and declare the continuation policy prospectively. A fresh seed-308 repetition of the bounded controls would be a separate experiment; silently rerunning the seed-307 quota failures would create ambiguous repeated conditions. The empty-read/reflection follow-up has not been executed by this work and remains incomplete. No broad recovery advantage or saved-work result is established.
