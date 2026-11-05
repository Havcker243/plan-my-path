# Research Progress Report

- **Name:** Oludolapo Adegbesan
- **Course:** Senior Seminar II
- **Project:** Selective State Recovery for Reliable AI Agents
- **Updated:** October 22, 2026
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

## Validation

The recorded software checks cover 19 recovery integration cases, 14 reporting cases, eight saved-analysis cases and four matrix-scheduling cases. The recovery cases use scripted speakers with the released local tools and evaluator. They test actual model-visible correction and reflection, routing without injected labels, unsafe reuse rejection, failed delivery and aligned restoration. The reporting checks cover task/version isolation, repeated attempts, incomplete provenance, null rewards and missing overhead.

This continuation passed all 26 reporting, saved-analysis and scheduling checks. A JavaScript runtime check also exercised all 26 condition/task views in the generated dashboard, verifying the rendered outcome and contrast tables. These checks establish the tested software behavior, not live recovery superiority.

## Saved evidence as of the fixed October 22 snapshot

The [current evidence snapshot](evidence/tables-current-20261022/README.md), recorded at 4:17 a.m. CDT, contains:

| Task | Completed attempts | Graded | Graded with fault exercised |
| --- | ---: | ---: | ---: |
| 0 | 356 | 140 | 115 |
| 1 | 36 | 32 | 28 |
| 2 | 36 | 0 | 0 |
| Total | 428 | 172 | 143 |

There are 256 ungraded attempts and 20 recorded condition groups. Three unfinished files are listed separately. These inventory totals span different versions and repeated conditions; they are not a pooled accuracy estimate. Task 2 has attempts but no graded outcome in this snapshot.

The older 288-row table contained 120 graded and 168 ungraded attempts, rather than 288 graded cells. The [previous draft](progress-report-2-before-evidence-revision-20261022.md) is retained for history; its outcome counts and mechanism-based explanations are superseded by this report and the audit.

### Preliminary v4 observations

The snapshot includes 24 completed v4 attempts: 20 graded and four ungraded, all from task 0 / seed 306 across an interrupted campaign and its restart. The active campaign may later produce additional artifacts; those are outside this fixed snapshot.

Two v4 reflection events report successful insertion and two verbal-correction events report successful delivery. Verbal correction nevertheless has both a successful and an unsuccessful empty-read task outcome across the repeated condition. Delivery is therefore a checked mechanism property, not a guarantee of task completion. Recorded cache reuse remains zero throughout the completed v4 attempts.

The two no-recovery / empty-read / seed-306 attempts have different outcomes, reward 0 and reward 1, despite matching recorded conditions. Both remain in the evidence. The reporting tool consequently refuses to choose one as the reference. At this snapshot, no v4 contrast meets the exactly-one-attempt-per-method pairing rule; the relevant conditions are repeated, incomplete or ungraded.

Earlier task-1 results suggest that selective recovery can succeed where some other strategies fail, but the samples are small and do not establish the mechanism or generalization. Selective and source rollback restore the same runtime snapshot. Different invalidation labels alone do not show that more computation was preserved, especially when no cached-read reuse occurred.

## Challenges and limitations

Provider failures leave substantial missing outcome data. They are retained as ungraded attempts and are not converted to reward zero or silently replaced. Repeating a seed does not reproduce the same model or simulated-user trajectory. A fault can fire without influencing a downstream action, and no-recovery includes the model's normal ability to retry or use alternative information.

The matrix runner creates a new campaign when its command is repeated; it does not resume by skipping completed cells. An interrupted run followed by a fresh run therefore creates repetitions that must be analyzed explicitly. Source/configuration separation and duplicate handling prevent favorable reference selection but cannot remove unrecorded provider or execution-order differences.

The catalog checker is partial and does not certify graduation eligibility. One public-sample AgentRx pipeline run is documented separately; it is not full diagnosis accuracy or published recovery-method reproduction.

## Next evaluation

The [bounded seed-307 plan](v4-mechanism-validation-20261022.md) selects eight cells: a five-cell tool-error/reference block comparing no recovery, visible retry, verbal correction and adaptive routing, and a three-cell empty-read block comparing no recovery, source rollback and reflection. This isolates the intended boundary-matched controls descriptively; one seed is insufficient for a general performance conclusion.

Before executing it, reconcile existing live campaigns, confirm seed 307 has not already been attempted and verify source/protocol hashes and provider capacity. Execute serially, retain all selected outcomes and declare any continuation before replacement outcomes are observed. Report task reward, fault coverage, actual delivery, total tool invocations including validation, model calls, elapsed time and reuse separately. The current evidence supports continued evaluation of recovery scope; it does not yet establish an optimal scope or a work-saving advantage.
