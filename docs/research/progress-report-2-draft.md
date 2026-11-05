# Research Progress Report

- **Name:** Oludolapo Adegbesan
- **Course:** Senior Seminar II
- **Project:** Selective State Recovery for Reliable AI Agents
- **Updated:** October 23, 2026
- **Status:** Evidence-grounded draft; live evaluation is incomplete

## Project overview

This project investigates when a tool-using AI agent can recover from incorrect intermediate information while preserving useful work. The central question is how error detection, recovery boundaries and reuse affect task completion and repeated computation. A successful final task alone does not show that recovery helped or saved work.

Current live experiments use released tau retail tasks, tools, policies and the unchanged official evaluator, wrapped by a custom fault-injection and recovery controller. They are controlled extensions of released tasks, not official unmodified benchmark scores or faithful reproductions of named published recovery systems. Fisk University's B.S. in Computer Science remains a separate academic-planning case study using synthetic records and a partial catalog-grounded checker.

## Work completed

The controller records an execution graph and aligned snapshots of agent state, simulated-user state and the isolated retail database. It detects inconsistent read results by re-executing recorded calls against the same database version. This assumes deterministic reads and a trustworthy local tool implementation; it cannot diagnose every reasoning or policy error.

The study implements nine strategies: no added recovery, full restart, visible retry, periodic checkpoint, source rollback, selective recovery, rollback with a reflection note, verbal correction and adaptive routing. The injected faults are empty reads, incorrect user IDs and transient tool errors. Fault-source labels are kept for scoring; v4 routing uses observed mismatch evidence.

The research audit found that earlier strategy descriptions did not match some implemented behavior. Verbal correction fetched fresh data but did not deliver that value through the active response path. All 13 recorded historical reflection-insertion events reported failure. Adaptive routing used the configured injected fault type. These findings invalidate causal explanations that credited those historical outcomes to delivered correction or reflection, or to autonomous fault classification.

I archived the old adapter and protocol and introduced a separate v4 comparison group. Verbal correction now replaces the matching model-visible tool response with a fresh read. Reflection reaches agent input through a concrete message placed before an outstanding tool call, preserving the call/result sequence. Adaptive uses a fixed observable rule: error responses select shallow correction; other read mismatches select source rollback. This is a heuristic, not a learned or optimal router. Failed correction delivery raises an execution error.

I also rebuilt the evidence-reporting tool. It keeps tasks, complete source/protocol/configuration identities and repeated attempts separate; distinguishes null rewards from evaluated failures; counts validation overhead; and supports every strategy versus no recovery plus boundary-matched correction and reflection controls. It excludes unfinished files with explicit reasons and writes new reports without replacing historical CSVs. The earlier dashboard had mixed tasks under a task-0 label and pooled implementation versions in its summaries.

On October 23, I executed the predeclared five-cell seed-307 tool-error/reference block without changing the adapter or protocol. Three cells were graded; the last two received quota errors. The recorded stop rule left the three-cell empty-read follow-up unattempted by this work. No outcome was replaced or retried. A separate seed-307 campaign was discovered after initial process/artifact checks and is preserved separately rather than substituted for this block's missing follow-up.

## Validation

The recorded software checks cover 19 recovery integration cases, 14 reporting cases, eight saved-analysis cases and four matrix-scheduling cases. The recovery cases use scripted speakers with the released local tools and evaluator. They test actual model-visible correction and reflection, routing without injected labels, unsafe reuse rejection, failed delivery and aligned restoration. The reporting checks cover task/version isolation, repeated attempts, incomplete provenance, null rewards and missing overhead.

The prior continuation passed all 26 reporting, saved-analysis and scheduling checks. A JavaScript runtime check exercised all 27 condition/task views in the October 23 dashboard. These checks establish the tested software behavior, not live recovery superiority.

## Saved evidence as of the fixed October 23 snapshot

The [current evidence snapshot](evidence/tables-current-20261023/README.md), recorded at 1:44 a.m. CDT, contains:

| Task | Completed attempts | Graded | Graded with fault exercised |
| --- | ---: | ---: | ---: |
| 0 | 388 | 162 | 132 |
| 1 | 36 | 32 | 28 |
| 2 | 36 | 0 | 0 |
| Total | 460 | 194 | 160 |

There are 266 ungraded attempts and 21 recorded condition groups. Three unfinished files are listed separately. These inventory totals span different versions and repeated conditions; they are not a pooled accuracy estimate. Task 2 has attempts but no graded outcome in this snapshot. Active or independently managed campaigns may add files after the snapshot.

The older 288-row table contained 120 graded and 168 ungraded attempts, rather than 288 graded cells. The [pre-audit draft](progress-report-2-before-evidence-revision-20261022.md) and [October 22 evidence version](progress-report-2-evidence-version-20261022.md) remain available for history. The current report uses the fixed October 23 sources.

### Preliminary v4 observations

The snapshot includes 56 completed v4 attempts: 42 graded and 14 ungraded, from task 0 / seeds 306 and 307. It includes the completed 27-cell seed-306 campaign, its earlier interrupted attempt set, this work's five-cell seed-307 block and 11 completed attempts from the separate seed-307 campaign.

Current v4 events report successful correction/reflection delivery, but delivery does not guarantee task completion. In the new tool-error block, visible retry received reward 1 and delivered verbal correction received reward 0. Both correctly detected the source at step 8 and restored boundary step 7. Verbal correction used fewer steps and tool invocations but ended before the exchange mutation; this is not an efficiency win. The unfaulted reference also stopped before mutation and received reward 0. Adaptive and the faulted no-recovery baseline are ungraded because of quota errors.

The tool-error ordering reverses between the two seeds: visible retry / verbal correction score 0 / 1 on seed 306 and 1 / 0 on seed 307. This is a tiny descriptive comparison, not a causal or statistical ranking. It does not support the earlier claim that verbal correction is already the best response to this fault type. Recorded v4 cached-read reuse remains zero.

The two no-recovery / empty-read / seed-306 attempts have different outcomes, reward 0 and reward 1, despite matching recorded conditions. Both remain in the evidence, and the reporting tool refuses to choose one as the reference. At the October 23 snapshot, the seed-307 visible-retry/verbal-correction contrast is eligible, but the missing faulted no-recovery grade prevents a controller-versus-no-recovery comparison for that seed. Any later repeated attempts must remain visible and may change combined-history pairing eligibility.

Selected-case inspection also distinguishes an executed-but-wrong exchange from missing-action failures: one empty-read correction delivered fresh data and performed the exchange, but selected a white-backlit keyboard rather than the expected no-backlight variant. Another no-recovery tool-error case succeeded without retrying the failed user-detail call, using information available through other tools. Fault coverage, downstream impact, action execution and final correctness are separate properties.

Earlier task-1 results suggest that selective recovery can succeed where some other strategies fail, but the samples are small and do not establish the mechanism or generalization. Selective and source rollback restore the same runtime snapshot. Different invalidation labels alone do not show that more computation was preserved, especially when no cached-read reuse occurred.

## Challenges and limitations

Provider failures leave substantial missing outcome data. They are retained as ungraded attempts and are not converted to reward zero or silently replaced. Repeating a seed does not reproduce the same model or simulated-user trajectory. A fault can fire without influencing a downstream action, and no-recovery includes the model's normal ability to retry or use alternative information.

The matrix runner creates a new campaign when its command is repeated; it does not resume by skipping completed cells. An interrupted run followed by a fresh run therefore creates repetitions that must be analyzed explicitly. Source/configuration separation and duplicate handling prevent favorable reference selection but cannot remove unrecorded provider or execution-order differences.

The catalog checker is partial and does not certify graduation eligibility. One public-sample AgentRx pipeline run is documented separately; it is not full diagnosis accuracy or published recovery-method reproduction.

## Next evaluation

The [bounded seed-307 record](evidence/v4-comparison-20261023/README.md) preserves five attempted cells and three follow-up cells not attempted by this work under its capacity stop rule. The provider reported exhaustion of its configured request quota; no model or billing-tier switch was made.

Before further execution, reconcile all independently managed campaigns, confirm provider capacity and declare a prospective continuation. A fresh seed-308 repetition would be a separate experiment; silently retrying the seed-307 quota failures would create ambiguous repeated conditions. Report reward, coverage, intervention delivery, mutations, total tool invocations including validation, model calls, time and reuse separately. The current evidence supports continued evaluation of recovery scope; it does not establish an optimal scope or a work-saving advantage.
