# FiskGrad Agent Research

This directory is the living record for the Senior Seminar II project.

Latest: [October 23 live bounded comparison](evidence/v4-comparison-20261023/README.md), [trajectory inspection](evidence/v4-comparison-20261023/seed306-findings.md), and [fixed full-history snapshot](evidence/tables-current-20261023/README.md). Five selected cells were attempted; the three-cell follow-up was not launched after quota exhaustion. The observed correction/retry ordering reverses across seeds, so earlier superiority claims remain unsupported.

The [October 22 current evidence snapshot](evidence/tables-current-20261022/README.md) and [revised progress report](progress-report-2-draft.md) provide provenance-separated tables, all-strategy contrasts and corrected claims. The snapshot is fixed while live campaigns continue; its directory name does not imply it updates automatically.

Start with the [October 22 v4 validation and next comparison](v4-mechanism-validation-20261022.md) and [October 21 saved-evidence audit](evidence/saved-evidence-audit-20261021/findings.md). They correct older outcome counts and mechanism claims. Historical results remain archived; repaired strategies require a separate comparison group.

[October 9 research direction review](research-direction-review-20261009.md) explains current source grounding, implementation limits and the next evaluation priorities.

The research asks whether an agent can recover from an error while preserving valid work. FiskGrad is the test interface; the research implementation lives in [Backend/research](../../Backend/research/).

Start with the [latest evaluation plan](next-evaluation.md), [recorded methods](recovery-method.md), and [six-strategy results](evidence/recovery-six-strategies-20261009/findings.md). These are preliminary controlled-fault experiments, not a completed benchmark study or a proven improvement. The [source audit](method-data-audit.md) distinguishes official data, published methods and our custom implementation.

- `literature-notes.md` records sources, findings, uncertainties, and the novelty audit.
- `project-draft.md` is the current research proposal and paper draft.
- `research-log.md` records dated decisions, searches, experiments, and next actions.
- `demo-plan.md` defines the staged demonstration, benchmark outputs, and evidence boundaries.
- `assumptions.md` records decisions, evidence, uncertainty, and revisit conditions.
- `baselines/README.md` tracks official method/benchmark reproduction, pinned sources, commands, and access requirements.

As of October 7, the primary evaluation direction is reproduction on released benchmarks before custom recovery development. Earlier custom-scenario plans are superseded as the primary evaluation; synthetic demos remain engineering evidence. See the dated research-log entry for completed checks, live successes/failures, and the reproduction transition.

Claims in the draft must be traceable to either a cited source, a reproducible experiment, or a clearly marked hypothesis. Synthetic prototype results are engineering checks, not research findings.

# Site experiments

New: [official-task recovery method and commands](recovery-method.md), [fixed comparison protocol](tau-recovery-protocol.json), and [source-grounded Fisk case study](fisk-case-study.md). Full matrix execution and published-method reproduction remain distinct from the completed pilot.

See [Research Lab setup and evidence scope](research-lab.md) for the new `/research` page, operator access, runnable controls, tests and remaining official-task comparison work.
