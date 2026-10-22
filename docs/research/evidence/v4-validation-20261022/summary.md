# Saved recovery evidence analysis

Generated from preserved artifacts; no new model calls. Positive deltas mean selective used more work/time/cost or earned more reward.

Attempts: 14; graded: 12; ungraded: 2; eligible pairs: 0; incomplete/ambiguous pairs: 2.

These are coverage counts across the listed groups, not pooled strategy scores.

## Comparison group 1

Protocol hash: `cbb93242e6ef797d5792d384e0b984f3dfb9e4d95fbfeaa373cd20b7c0fc9593`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 3 | 3 | 0 | 3 | 2 / 3 |
| restart | 2 | 2 | 0 | 2 | 1 / 2 |
| visible_retry | 2 | 1 | 1 | 1 | 0 / 1 |
| checkpoint | 2 | 1 | 1 | 1 | 0 / 1 |
| source_rollback | 1 | 1 | 0 | 1 | 1 / 1 |
| selective | 1 | 1 | 0 | 1 | 1 / 1 |
| rollback_with_reflection | 1 | 1 | 0 | 1 | 1 / 1 |
| verbal_correction | 1 | 1 | 0 | 1 | 1 / 1 |
| adaptive | 1 | 1 | 0 | 1 | 1 / 1 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | 6.33; 3 | 19.33; 3 | 25.67; 3 |
| restart | 8.00; 2 | 9.00; 2 | 17.00; 2 |
| visible_retry | 5.00; 1 | 9.00; 1 | 14.00; 1 |
| checkpoint | 7.00; 1 | 9.00; 1 | 16.00; 1 |
| source_rollback | 10.00; 1 | 9.00; 1 | 19.00; 1 |
| selective | 8.00; 1 | 29.00; 1 | 37.00; 1 |
| rollback_with_reflection | 7.00; 1 | 9.00; 1 | 16.00; 1 |
| verbal_correction | 8.00; 1 | 25.00; 1 | 33.00; 1 |
| adaptive | 8.00; 1 | 29.00; 1 | 37.00; 1 |

Task 0, fault empty_read, seed 306: **missing_or_ambiguous_pair**.


Task 0, fault wrong_user_id, seed 306: **missing_or_ambiguous_pair**.


## Limits

- Different protocol, adapter, input, upstream or configuration records are never pooled.
- Null rewards remain ungraded; reward zero is a graded failure.
- Repeated attempts within one task/fault/seed are retained but not arbitrarily paired.
- Pairs require recorded faults to be exercised and both rewards to be graded.
- Seeds do not guarantee identical provider outputs; these are descriptive comparisons, not causal or significance claims.
- No-recovery success may include ordinary model self-recovery; it is not controller recovery success.

## Input evidence

- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-000.json` — SHA-256 `22f74c048febf17e74abf875ce34502ee1d8e7c64ce09855c36d567cc8e899f9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-001.json` — SHA-256 `4c89b06946e4c41be366801eedbcb3f415f2963693b0598ab9d1dd6bd93809c1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-002.json` — SHA-256 `980bf60b97bcacef755a1f88c0f4cf6af3639b37a29277ad0ce0c63fddee1e7d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-003.json` — SHA-256 `adaf4b1a8e553b950feb291f1f52e3242557191366446f19016cc386d34cdc4b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-004.json` — SHA-256 `e4a501623064c603fcc247d795f8e76a4b0d4a9c5c2b61be29131e6c8ca750cc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-005.json` — SHA-256 `3e9662ec71a2a66c88436d9dca4258faeeaf2d07619d5b1f0d22869491746ddb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-006.json` — SHA-256 `d20f7f9dd3c5c6ebc8efbcc0696c0b1db80136d345096206a2ff112cf77ebc8b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-007.json` — SHA-256 `838974477e8fc574bccddc75449b07186cedfb2b8c36a9f903c7d8eb2e2a4379`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-008.json` — SHA-256 `371733357648923b64555c59beeaf7f4130980b309047d698f0770135e18c927`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-009.json` — SHA-256 `52fd0a56954b50551c21b8c03a0154d5732f953e5c1fbc2d3940671b19c6e89e`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-010.json` — SHA-256 `5999e46e83dd13f377c543fbd771738000d1123c2bac386d6df6c787cfb4d4b9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-011.json` — SHA-256 `a1ed8f17441a3ed2bc702f16a8fc30eababadf7f860826fc9a8b8178f2720a50`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T053348Z-ffed13\cell-012.json` — SHA-256 `17cecf33ea60194293b270e149ee11845193a406a3e8856b26de5d1322fa5367`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261022T085549Z-4a16c3\cell-000.json` — SHA-256 `d738ee66f9e3d3535c9b6a924bdcac6af1f153cd002ff9c1acc01ad008dc1186`
