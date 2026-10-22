# Interpretation of the October 22 evidence snapshot

This fixed report was generated at 2026-10-22T09:17:34 UTC (4:17 a.m. CDT) from individually hashed completed cell artifacts. Ongoing campaigns may later add files. [report.json](report.json) records the exact sources, exclusions, condition identities and analyzer hash; [analysis-source.py](analysis-source.py) preserves the analyzer used.

## Inventory

There are 428 completed attempts: 172 graded and 256 ungraded, across 20 condition groups. Task 0 has 356 attempts / 140 graded; task 1 has 36 / 32; task 2 has 36 / zero. Three unfinished cell files are explicitly excluded, including the active campaign's pending cell at the time of scanning. This is a coverage inventory, not an overall benchmark accuracy.

## Current v4 interpretation

There are 24 completed v4 attempts, 20 graded and four ungraded. Thirteen come from the interrupted first seed-306 campaign and 11 from the later campaign. All concern task 0 / seed 306 and share one recorded condition group.

- Reflection insertion is reported successful in two events. Correction delivery is reported successful in two events. These are consistent with the prior offline checks that inspect actual agent input.
- Verbal correction on empty_read has rewards 1 and 0 across its two delivered interventions. Correct data delivery does not ensure task success.
- The repeated no-recovery / empty_read condition has rewards 0 and 1. Selecting the failed reference would exaggerate an advantage for recovery.
- Recorded v4 cache-hit counts are zero. Final success and fewer invalidated graph labels are not evidence of cached-read savings.

The report computes all candidate/no-recovery contrasts and two additional boundary-matched controls: visible retry versus verbal correction, and source rollback versus reflection. It permits no v4 matched contrast in this snapshot: relevant reference/candidate attempts are repeated, incomplete or ungraded. This is an intended refusal to cherry-pick, not evidence that all strategies are equivalent. Contrasts from earlier method versions remain separate and do not establish repaired-method performance.

## Reporting changes and validation

The former builder is archived at `docs/research/protocol-archive/build-results-table-before-provenance-fix-20261022.py`. Historical summary CSVs were not regenerated or overwritten.

The replacement records full protocol/adapter/input/configuration/upstream identity, source hashes, task and seed. It retains provider errors, missing work measurements and duplicate identities. It reads the actual `duration` and `termination_reason` schema. New reports go to a fresh directory by default and cannot overwrite an existing output directory.

All 26 reporting, saved-analysis and matrix checks passed, including 14 new reporting checks. A Node runtime check verified all 26 rendered condition/task views from this report. The dashboard reads no external assets or services.

All 53 selective/no-recovery contrasts present in the new snapshot were cross-checked against the prior strict analyzer: pair statuses and metric deltas agree. The archived analyzer's SHA-256 also matches the report metadata.

## Next comparison

Keep the existing seed-307 eight-cell plans as feasibility comparisons, subject to checking that another operator has not attempted them. Do not launch alongside the active seed-306 campaign. Use exactly-one-attempt matching for the declared contrasts and report all failed or unexercised cells. Changes to duplicate handling or repeat policies require a prospective declaration rather than outcome-dependent selection.
