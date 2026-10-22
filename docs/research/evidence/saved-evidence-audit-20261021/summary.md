# Saved recovery evidence analysis

Generated from preserved artifacts; no new model calls. Positive deltas mean selective used more work/time/cost or earned more reward.

Attempts: 404; graded: 152; ungraded: 252; eligible pairs: 10; incomplete/ambiguous pairs: 60.

These are coverage counts across the listed groups, not pooled strategy scores.

## Comparison group 1

Protocol hash: `35e9cb0079c2050e59594c217312be416a11e733c0372b837f50613197f695e3`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 3 | 1 | 2 | 2 | 0 / 1 |
| restart | 1 | 1 | 0 | 1 | 1 / 1 |
| visible_retry | 1 | 1 | 0 | 1 | 1 / 1 |
| checkpoint | 1 | 1 | 0 | 1 | 0 / 1 |
| source_rollback | 1 | 1 | 0 | 1 | 1 / 1 |
| selective | 2 | 2 | 0 | 2 | 0 / 2 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | 6.00; 1 | 9.00; 1 | unrecorded; 0 |
| restart | 10.00; 1 | 9.00; 1 | unrecorded; 0 |
| visible_retry | 7.00; 1 | 25.00; 1 | unrecorded; 0 |
| checkpoint | 6.00; 1 | 9.00; 1 | unrecorded; 0 |
| source_rollback | 8.00; 1 | 25.00; 1 | unrecorded; 0 |
| selective | 6.50; 2 | 17.00; 2 | unrecorded; 0 |

Task 0, fault none, seed 301: **missing_or_ambiguous_pair**.


Task 0, fault empty_read, seed 301: **missing_or_ambiguous_pair**.


## Comparison group 2

Protocol hash: `35e9cb0079c2050e59594c217312be416a11e733c0372b837f50613197f695e3`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 3 | 3 | 0 | 2 | 2 / 2 |
| visible_retry | 1 | 1 | 0 | 1 | 1 / 1 |
| checkpoint | 1 | 1 | 0 | 1 | 1 / 1 |
| source_rollback | 1 | 1 | 0 | 1 | 1 / 1 |
| selective | 2 | 1 | 1 | 2 | 1 / 1 |
| restart | 1 | 0 | 1 | 1 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | 7.50; 2 | 9.00; 2 | unrecorded; 0 |
| visible_retry | 7.00; 1 | 29.00; 1 | unrecorded; 0 |
| checkpoint | 8.00; 1 | 25.00; 1 | unrecorded; 0 |
| source_rollback | 8.00; 1 | 9.00; 1 | unrecorded; 0 |
| selective | 8.00; 1 | 9.00; 1 | unrecorded; 0 |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault none, seed 302: **missing_or_ambiguous_pair**.


Task 0, fault empty_read, seed 302: **missing_or_ambiguous_pair**.


## Comparison group 3

Protocol hash: `35e9cb0079c2050e59594c217312be416a11e733c0372b837f50613197f695e3`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 3 | 3 | 0 | 2 | 1 / 2 |
| selective | 1 | 1 | 0 | 1 | 1 / 1 |
| restart | 3 | 2 | 1 | 2 | 1 / 2 |
| visible_retry | 3 | 2 | 1 | 1 | 0 / 1 |
| checkpoint | 3 | 2 | 1 | 2 | 2 / 2 |
| source_rollback | 2 | 2 | 0 | 1 | 1 / 1 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | 6.50; 2 | 9.00; 2 | unrecorded; 0 |
| selective | 7.00; 1 | 9.00; 1 | unrecorded; 0 |
| restart | 11.00; 2 | 19.00; 2 | unrecorded; 0 |
| visible_retry | 5.00; 1 | 9.00; 1 | unrecorded; 0 |
| checkpoint | 9.00; 2 | 46.50; 2 | unrecorded; 0 |
| source_rollback | 7.00; 1 | 9.00; 1 | unrecorded; 0 |

Task 0, fault empty_read, seed 300: **eligible**.

- reward: +0
- total_attempt_steps: +0
- model_calls: +0
- tool_executions: +0
- validation_tool_calls: +0
- cached_reads_reused: +0
- duration: -0.198933
- estimated_attempt_cost_usd: +0.00118385

Task 0, fault none, seed 300: **missing_or_ambiguous_pair**.


Task 0, fault wrong_user_id, seed 300: **missing_or_ambiguous_pair**.


## Comparison group 4

Protocol hash: `35e9cb0079c2050e59594c217312be416a11e733c0372b837f50613197f695e3`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| source_rollback | 3 | 0 | 3 | 0 | 0 / 0 |
| no_recovery | 2 | 0 | 2 | 0 | 0 / 0 |
| restart | 2 | 0 | 2 | 0 | 0 / 0 |
| visible_retry | 2 | 0 | 2 | 0 | 0 / 0 |
| checkpoint | 2 | 0 | 2 | 0 | 0 / 0 |
| selective | 2 | 0 | 2 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| source_rollback | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| no_recovery | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| checkpoint | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| selective | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault wrong_user_id, seed 300: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 300: **ungraded_or_fault_not_exercised**.


## Comparison group 5

Protocol hash: `35e9cb0079c2050e59594c217312be416a11e733c0372b837f50613197f695e3`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| restart | 1 | 0 | 1 | 0 | 0 / 0 |
| visible_retry | 1 | 0 | 1 | 0 | 0 / 0 |
| checkpoint | 1 | 0 | 1 | 0 | 0 / 0 |
| source_rollback | 1 | 0 | 1 | 0 | 0 / 0 |
| selective | 1 | 0 | 1 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| checkpoint | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| source_rollback | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| selective | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault wrong_user_id, seed 301: **missing_or_ambiguous_pair**.


## Comparison group 6

Protocol hash: `6d6dc1a9b82c8425b1cc41efb2750775dec8592bd6ecaf8c2e8765bb13e45952`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 2 | 2 | 0 | 0 | 0 / 0 |
| restart | 2 | 2 | 0 | 1 | 1 / 1 |
| visible_retry | 2 | 2 | 0 | 2 | 1 / 2 |
| checkpoint | 2 | 2 | 0 | 2 | 1 / 2 |
| source_rollback | 2 | 2 | 0 | 2 | 1 / 2 |
| selective | 2 | 2 | 0 | 2 | 2 / 2 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| restart | 9.00; 1 | 9.00; 1 | 18.00; 1 |
| visible_retry | 6.50; 2 | 17.00; 2 | 23.50; 2 |
| checkpoint | 7.50; 2 | 17.00; 2 | 24.50; 2 |
| source_rollback | 7.50; 2 | 9.00; 2 | 16.50; 2 |
| selective | 7.00; 2 | 29.00; 2 | 36.00; 2 |

Task 0, fault wrong_user_id, seed 300: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 300: **ungraded_or_fault_not_exercised**.


## Comparison group 7

Protocol hash: `8f2dcab2a5ce9db2e0a497a8994ee115a82c3867312457ccd390c1b04a71ca7d`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| restart | 2 | 2 | 0 | 2 | 2 / 2 |
| visible_retry | 2 | 1 | 1 | 2 | 1 / 1 |
| checkpoint | 2 | 2 | 0 | 2 | 2 / 2 |
| source_rollback | 2 | 2 | 0 | 2 | 2 / 2 |
| selective | 2 | 2 | 0 | 2 | 1 / 2 |
| no_recovery | 2 | 2 | 0 | 2 | 2 / 2 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| restart | 10.00; 2 | 17.00; 2 | 27.00; 2 |
| visible_retry | 7.00; 1 | 9.00; 1 | 16.00; 1 |
| checkpoint | 8.50; 2 | 9.00; 2 | 17.50; 2 |
| source_rollback | 7.50; 2 | 9.00; 2 | 16.50; 2 |
| selective | 9.00; 2 | 8.00; 2 | 17.00; 2 |
| no_recovery | 7.00; 2 | 9.00; 2 | 16.00; 2 |

Task 0, fault wrong_user_id, seed 301: **eligible**.

- reward: +0
- total_attempt_steps: +2
- model_calls: +1
- tool_executions: +1
- validation_tool_calls: +2
- total_tool_invocations: +3
- cached_reads_reused: +0
- duration: +9.48313
- estimated_attempt_cost_usd: +0.00073039

Task 0, fault tool_error, seed 301: **eligible**.

- reward: -1
- total_attempt_steps: +6
- model_calls: +3
- tool_executions: +3
- validation_tool_calls: -4
- total_tool_invocations: -1
- cached_reads_reused: +0
- duration: +26.1355
- estimated_attempt_cost_usd: +0.00594979

## Comparison group 8

Protocol hash: `8f2dcab2a5ce9db2e0a497a8994ee115a82c3867312457ccd390c1b04a71ca7d`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| visible_retry | 2 | 2 | 0 | 2 | 2 / 2 |
| checkpoint | 2 | 1 | 1 | 2 | 0 / 1 |
| source_rollback | 2 | 1 | 1 | 1 | 1 / 1 |
| selective | 2 | 1 | 1 | 1 | 1 / 1 |
| no_recovery | 2 | 1 | 1 | 1 | 1 / 1 |
| restart | 2 | 1 | 1 | 1 | 0 / 1 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| visible_retry | 9.00; 2 | 9.00; 2 | 18.00; 2 |
| checkpoint | 5.00; 1 | 13.00; 1 | 18.00; 1 |
| source_rollback | 8.00; 1 | 9.00; 1 | 17.00; 1 |
| selective | 7.00; 1 | 11.00; 1 | 18.00; 1 |
| no_recovery | 7.00; 1 | 9.00; 1 | 16.00; 1 |
| restart | 12.00; 1 | 25.00; 1 | 37.00; 1 |

Task 0, fault wrong_user_id, seed 302: **eligible**.

- reward: +0
- total_attempt_steps: +0
- model_calls: +0
- tool_executions: +0
- validation_tool_calls: +2
- total_tool_invocations: +2
- cached_reads_reused: +0
- duration: +2.15415
- estimated_attempt_cost_usd: +0.0014727

Task 0, fault tool_error, seed 302: **ungraded_or_fault_not_exercised**.


## Comparison group 9

Protocol hash: `8f2dcab2a5ce9db2e0a497a8994ee115a82c3867312457ccd390c1b04a71ca7d`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 4 | 0 | 4 | 0 | 0 / 0 |
| checkpoint | 3 | 0 | 3 | 0 | 0 / 0 |
| source_rollback | 3 | 0 | 3 | 0 | 0 / 0 |
| selective | 3 | 0 | 3 | 0 | 0 / 0 |
| restart | 3 | 0 | 3 | 0 | 0 / 0 |
| visible_retry | 3 | 0 | 3 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| checkpoint | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| source_rollback | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| selective | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault none, seed 303: **missing_or_ambiguous_pair**.


Task 0, fault empty_read, seed 303: **ungraded_or_fault_not_exercised**.


Task 0, fault wrong_user_id, seed 303: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 303: **ungraded_or_fault_not_exercised**.


## Comparison group 10

Protocol hash: `8f2dcab2a5ce9db2e0a497a8994ee115a82c3867312457ccd390c1b04a71ca7d`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 4 | 0 | 4 | 0 | 0 / 0 |
| source_rollback | 3 | 0 | 3 | 0 | 0 / 0 |
| selective | 3 | 0 | 3 | 0 | 0 / 0 |
| restart | 3 | 0 | 3 | 0 | 0 / 0 |
| visible_retry | 3 | 0 | 3 | 0 | 0 / 0 |
| checkpoint | 3 | 0 | 3 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| source_rollback | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| selective | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| checkpoint | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault none, seed 304: **missing_or_ambiguous_pair**.


Task 0, fault empty_read, seed 304: **ungraded_or_fault_not_exercised**.


Task 0, fault wrong_user_id, seed 304: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 304: **ungraded_or_fault_not_exercised**.


## Comparison group 11

Protocol hash: `8f2dcab2a5ce9db2e0a497a8994ee115a82c3867312457ccd390c1b04a71ca7d`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 4 | 0 | 4 | 0 | 0 / 0 |
| selective | 3 | 0 | 3 | 0 | 0 / 0 |
| restart | 3 | 0 | 3 | 0 | 0 / 0 |
| visible_retry | 3 | 0 | 3 | 0 | 0 / 0 |
| checkpoint | 3 | 0 | 3 | 0 | 0 / 0 |
| source_rollback | 3 | 0 | 3 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| selective | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| checkpoint | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| source_rollback | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault none, seed 305: **missing_or_ambiguous_pair**.


Task 0, fault empty_read, seed 305: **ungraded_or_fault_not_exercised**.


Task 0, fault wrong_user_id, seed 305: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 305: **ungraded_or_fault_not_exercised**.


## Comparison group 12

Protocol hash: `8f2dcab2a5ce9db2e0a497a8994ee115a82c3867312457ccd390c1b04a71ca7d`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 3 | 0 | 3 | 0 | 0 / 0 |
| restart | 2 | 0 | 2 | 0 | 0 / 0 |
| visible_retry | 2 | 0 | 2 | 0 | 0 / 0 |
| selective | 2 | 0 | 2 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| selective | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault none, seed 301: **missing_or_ambiguous_pair**.


Task 0, fault empty_read, seed 301: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 301: **ungraded_or_fault_not_exercised**.


## Comparison group 13

Protocol hash: `8f2dcab2a5ce9db2e0a497a8994ee115a82c3867312457ccd390c1b04a71ca7d`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| no_recovery | 3 | 0 | 3 | 0 | 0 / 0 |
| visible_retry | 2 | 0 | 2 | 0 | 0 / 0 |
| selective | 2 | 0 | 2 | 0 | 0 / 0 |
| restart | 2 | 0 | 2 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| no_recovery | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| selective | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault none, seed 302: **missing_or_ambiguous_pair**.


Task 0, fault empty_read, seed 302: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 302: **ungraded_or_fault_not_exercised**.


## Comparison group 14

Protocol hash: `294860552800540031a1f8eba93297b5caef7f97d07aa598cc95dd46c29f0b6c`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| rollback_with_reflection | 6 | 4 | 2 | 4 | 4 / 4 |
| verbal_correction | 6 | 3 | 3 | 3 | 2 / 3 |
| adaptive | 6 | 2 | 4 | 3 | 2 / 2 |
| no_recovery | 6 | 3 | 3 | 4 | 1 / 3 |
| restart | 6 | 3 | 3 | 4 | 1 / 3 |
| source_rollback | 6 | 3 | 3 | 2 | 1 / 2 |
| selective | 6 | 3 | 3 | 2 | 2 / 2 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| rollback_with_reflection | 7.75; 4 | 17.00; 4 | 24.75; 4 |
| verbal_correction | 8.33; 3 | 15.00; 3 | 23.33; 3 |
| adaptive | 9.00; 2 | 10.00; 2 | 19.00; 2 |
| no_recovery | 6.33; 3 | 9.00; 3 | 15.33; 3 |
| restart | 9.67; 3 | 9.00; 3 | 18.67; 3 |
| source_rollback | 7.00; 2 | 9.00; 2 | 16.00; 2 |
| selective | 7.00; 2 | 11.00; 2 | 18.00; 2 |

Task 0, fault empty_read, seed 300: **missing_or_ambiguous_pair**.


Task 0, fault wrong_user_id, seed 300: **missing_or_ambiguous_pair**.


Task 0, fault tool_error, seed 300: **missing_or_ambiguous_pair**.


Task 1, fault empty_read, seed 300: **eligible**.

- reward: +1
- total_attempt_steps: +0
- model_calls: -1
- tool_executions: +1
- validation_tool_calls: +2
- total_tool_invocations: +3
- cached_reads_reused: +0
- duration: +4.04893
- estimated_attempt_cost_usd: -0.00016126

Task 1, fault wrong_user_id, seed 300: **eligible**.

- reward: +1
- total_attempt_steps: +4
- model_calls: +2
- tool_executions: +2
- validation_tool_calls: +2
- total_tool_invocations: +4
- cached_reads_reused: +0
- duration: +6.76553
- estimated_attempt_cost_usd: +0.00145559

Task 1, fault tool_error, seed 300: **ungraded_or_fault_not_exercised**.


Task 2, fault empty_read, seed 300: **ungraded_or_fault_not_exercised**.


Task 2, fault wrong_user_id, seed 300: **ungraded_or_fault_not_exercised**.


Task 2, fault tool_error, seed 300: **ungraded_or_fault_not_exercised**.


## Comparison group 15

Protocol hash: `294860552800540031a1f8eba93297b5caef7f97d07aa598cc95dd46c29f0b6c`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| rollback_with_reflection | 6 | 3 | 3 | 3 | 1 / 3 |
| verbal_correction | 6 | 4 | 2 | 1 | 1 / 1 |
| adaptive | 6 | 4 | 2 | 2 | 0 / 2 |
| restart | 6 | 2 | 4 | 2 | 0 / 1 |
| source_rollback | 6 | 3 | 3 | 3 | 2 / 3 |
| selective | 6 | 2 | 4 | 2 | 1 / 1 |
| no_recovery | 6 | 3 | 3 | 3 | 2 / 3 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| rollback_with_reflection | 7.00; 3 | 14.33; 3 | 21.33; 3 |
| verbal_correction | 9.00; 1 | 25.00; 1 | 34.00; 1 |
| adaptive | 8.50; 2 | 10.00; 2 | 18.50; 2 |
| restart | 10.00; 1 | 29.00; 1 | 39.00; 1 |
| source_rollback | 7.00; 3 | 9.00; 3 | 16.00; 3 |
| selective | 8.00; 1 | 11.00; 1 | 19.00; 1 |
| no_recovery | 7.33; 3 | 7.33; 3 | 14.67; 3 |

Task 0, fault empty_read, seed 301: **missing_or_ambiguous_pair**.


Task 0, fault wrong_user_id, seed 301: **missing_or_ambiguous_pair**.


Task 0, fault tool_error, seed 301: **missing_or_ambiguous_pair**.


Task 1, fault empty_read, seed 301: **ungraded_or_fault_not_exercised**.


Task 1, fault wrong_user_id, seed 301: **eligible**.

- reward: +1
- total_attempt_steps: +10
- model_calls: +7
- tool_executions: +3
- validation_tool_calls: +2
- total_tool_invocations: +5
- cached_reads_reused: +0
- duration: +55.253
- estimated_attempt_cost_usd: +0.00805458

Task 1, fault tool_error, seed 301: **ungraded_or_fault_not_exercised**.


Task 2, fault empty_read, seed 301: **ungraded_or_fault_not_exercised**.


Task 2, fault wrong_user_id, seed 301: **ungraded_or_fault_not_exercised**.


Task 2, fault tool_error, seed 301: **ungraded_or_fault_not_exercised**.


## Comparison group 16

Protocol hash: `294860552800540031a1f8eba93297b5caef7f97d07aa598cc95dd46c29f0b6c`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| rollback_with_reflection | 6 | 5 | 1 | 4 | 3 / 4 |
| verbal_correction | 6 | 4 | 2 | 4 | 3 / 4 |
| adaptive | 6 | 3 | 3 | 4 | 1 / 1 |
| source_rollback | 6 | 3 | 3 | 3 | 0 / 3 |
| selective | 6 | 3 | 3 | 3 | 3 / 3 |
| no_recovery | 6 | 3 | 3 | 3 | 3 / 3 |
| restart | 6 | 1 | 5 | 3 | 1 / 1 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| rollback_with_reflection | 7.25; 4 | 9.00; 4 | 16.25; 4 |
| verbal_correction | 8.00; 4 | 13.00; 4 | 21.00; 4 |
| adaptive | 8.00; 1 | 9.00; 1 | 17.00; 1 |
| source_rollback | 6.00; 3 | 9.00; 3 | 15.00; 3 |
| selective | 7.33; 3 | 21.00; 3 | 28.33; 3 |
| no_recovery | 7.33; 3 | 7.33; 3 | 14.67; 3 |
| restart | 9.00; 1 | 9.00; 1 | 18.00; 1 |

Task 0, fault empty_read, seed 302: **missing_or_ambiguous_pair**.


Task 0, fault wrong_user_id, seed 302: **missing_or_ambiguous_pair**.


Task 0, fault tool_error, seed 302: **missing_or_ambiguous_pair**.


Task 1, fault empty_read, seed 302: **eligible**.

- reward: +0
- total_attempt_steps: +2
- model_calls: +1
- tool_executions: +1
- validation_tool_calls: +2
- total_tool_invocations: +3
- cached_reads_reused: +0
- duration: +9.38086
- estimated_attempt_cost_usd: +0.00235746

Task 1, fault wrong_user_id, seed 302: **eligible**.

- reward: +0
- total_attempt_steps: -6
- model_calls: -4
- tool_executions: -2
- validation_tool_calls: +37
- total_tool_invocations: +35
- cached_reads_reused: +0
- duration: -28.4746
- estimated_attempt_cost_usd: -0.00209532

Task 1, fault tool_error, seed 302: **eligible**.

- reward: +0
- total_attempt_steps: +4
- model_calls: +3
- tool_executions: +1
- validation_tool_calls: +2
- total_tool_invocations: +3
- cached_reads_reused: +0
- duration: +24.2285
- estimated_attempt_cost_usd: +0.00336428

Task 2, fault empty_read, seed 302: **ungraded_or_fault_not_exercised**.


Task 2, fault wrong_user_id, seed 302: **ungraded_or_fault_not_exercised**.


Task 2, fault tool_error, seed 302: **ungraded_or_fault_not_exercised**.


## Comparison group 17

Protocol hash: `294860552800540031a1f8eba93297b5caef7f97d07aa598cc95dd46c29f0b6c`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| checkpoint | 6 | 3 | 3 | 2 | 2 / 2 |
| source_rollback | 6 | 3 | 3 | 2 | 2 / 2 |
| selective | 6 | 3 | 3 | 2 | 1 / 2 |
| rollback_with_reflection | 6 | 2 | 4 | 1 | 1 / 1 |
| verbal_correction | 6 | 2 | 4 | 1 | 1 / 1 |
| adaptive | 6 | 3 | 3 | 3 | 3 / 3 |
| no_recovery | 6 | 3 | 3 | 3 | 2 / 3 |
| restart | 6 | 3 | 3 | 1 | 1 / 1 |
| visible_retry | 6 | 2 | 4 | 1 | 0 / 1 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| checkpoint | 7.50; 2 | 9.00; 2 | 16.50; 2 |
| source_rollback | 7.00; 2 | 9.00; 2 | 16.00; 2 |
| selective | 7.00; 2 | 28.00; 2 | 35.00; 2 |
| rollback_with_reflection | 8.00; 1 | 9.00; 1 | 17.00; 1 |
| verbal_correction | 7.00; 1 | 9.00; 1 | 16.00; 1 |
| adaptive | 7.33; 3 | 9.67; 3 | 17.00; 3 |
| no_recovery | 6.67; 3 | 9.00; 3 | 15.67; 3 |
| restart | 12.00; 1 | 25.00; 1 | 37.00; 1 |
| visible_retry | 7.00; 1 | 9.00; 1 | 16.00; 1 |

Task 0, fault empty_read, seed 303: **missing_or_ambiguous_pair**.


Task 0, fault wrong_user_id, seed 303: **missing_or_ambiguous_pair**.


Task 0, fault tool_error, seed 303: **missing_or_ambiguous_pair**.


## Comparison group 18

Protocol hash: `294860552800540031a1f8eba93297b5caef7f97d07aa598cc95dd46c29f0b6c`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| source_rollback | 4 | 1 | 3 | 1 | 0 / 1 |
| selective | 4 | 1 | 3 | 1 | 1 / 1 |
| rollback_with_reflection | 4 | 1 | 3 | 1 | 1 / 1 |
| verbal_correction | 4 | 1 | 3 | 1 | 0 / 1 |
| adaptive | 4 | 1 | 3 | 1 | 1 / 1 |
| no_recovery | 4 | 1 | 3 | 1 | 0 / 1 |
| restart | 4 | 1 | 3 | 1 | 0 / 1 |
| visible_retry | 4 | 1 | 3 | 0 | 0 / 0 |
| checkpoint | 3 | 0 | 3 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| source_rollback | 7.00; 1 | 9.00; 1 | 16.00; 1 |
| selective | 8.00; 1 | 33.00; 1 | 41.00; 1 |
| rollback_with_reflection | 8.00; 1 | 9.00; 1 | 17.00; 1 |
| verbal_correction | 6.00; 1 | 9.00; 1 | 15.00; 1 |
| adaptive | 8.00; 1 | 9.00; 1 | 17.00; 1 |
| no_recovery | 5.00; 1 | 9.00; 1 | 14.00; 1 |
| restart | 8.00; 1 | 9.00; 1 | 17.00; 1 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| checkpoint | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault empty_read, seed 304: **missing_or_ambiguous_pair**.


Task 0, fault wrong_user_id, seed 304: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 304: **ungraded_or_fault_not_exercised**.


## Comparison group 19

Protocol hash: `294860552800540031a1f8eba93297b5caef7f97d07aa598cc95dd46c29f0b6c`

| Strategy | Attempts | Graded | Ungraded | Fault reached | Successful / graded with fault |
| --- | ---: | ---: | ---: | ---: | ---: |
| selective | 3 | 0 | 3 | 0 | 0 / 0 |
| rollback_with_reflection | 3 | 0 | 3 | 0 | 0 / 0 |
| verbal_correction | 3 | 0 | 3 | 0 | 0 / 0 |
| adaptive | 3 | 0 | 3 | 0 | 0 / 0 |
| no_recovery | 3 | 0 | 3 | 0 | 0 / 0 |
| restart | 3 | 0 | 3 | 0 | 0 / 0 |
| visible_retry | 3 | 0 | 3 | 0 | 0 / 0 |
| checkpoint | 3 | 0 | 3 | 0 | 0 / 0 |
| source_rollback | 3 | 0 | 3 | 0 | 0 / 0 |

Tool work below includes only graded attempts with exercised faults; n is the number with that metric recorded. Missing values are not zero.

| Strategy | Executions (mean; n) | Validations (mean; n) | Total invocations (mean; n) |
| --- | ---: | ---: | ---: |
| selective | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| rollback_with_reflection | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| verbal_correction | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| adaptive | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| no_recovery | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| restart | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| visible_retry | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| checkpoint | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |
| source_rollback | unrecorded; 0 | unrecorded; 0 | unrecorded; 0 |

Task 0, fault empty_read, seed 305: **ungraded_or_fault_not_exercised**.


Task 0, fault wrong_user_id, seed 305: **ungraded_or_fault_not_exercised**.


Task 0, fault tool_error, seed 305: **ungraded_or_fault_not_exercised**.


## Limits

- Different protocol, adapter, input, upstream or configuration records are never pooled.
- Null rewards remain ungraded; reward zero is a graded failure.
- Repeated attempts within one task/fault/seed are retained but not arbitrarily paired.
- Pairs require recorded faults to be exercised and both rewards to be graded.
- Seeds do not guarantee identical provider outputs; these are descriptive comparisons, not causal or significance claims.
- No-recovery success may include ordinary model self-recovery; it is not controller recovery success.

## Input evidence

- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-000.json` — SHA-256 `05f71e52096cb5e37668610cec3ca39606c0bb541244e88b5405073d4a564e7c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-001.json` — SHA-256 `98094dea77590982cf84a03bce7c982463b22db6c0f38a9041e44b8686f68e7a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-002.json` — SHA-256 `4984ec3a274134ab7e9210e466bb5d9b5cc0c467084ac93dc6ef9619d9a9666f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-003.json` — SHA-256 `33e1105100748e080f9548990acf48b7526d73854c76e8450db8a310b3ca647c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-004.json` — SHA-256 `8acb08d3ec359d372181d5c5ee610cf955c36a51502d8e79704355eac257c13c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-005.json` — SHA-256 `821466775b7a9e67ef695747580dcdf099bd5908fc706907075031d4c2ae9bcc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-006.json` — SHA-256 `329d1f89a754c76074f509074f751638dbc759a21afcd220f8b2dcd4fd20af65`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-007.json` — SHA-256 `171a65ef84fa2dd52085067b627d39bc71c89dc404427200ca458762a236099d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-008.json` — SHA-256 `59094ec7bf229bf0cce551f3abefc3380a85d8bdebd1403067f8775196379776`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-009.json` — SHA-256 `a5e39e973629da283f5490ccbe9b2156d477bfcfbfa09f6d437bc85f7d2351fe`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-010.json` — SHA-256 `c9fc9fbaf9f83bc9b7408fd3d6d8c88933438a013b2e53bc3e006d048f003c08`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-011.json` — SHA-256 `cf20e5455ce64632542956ab5a94829b06135359c5ffa9e18e9f33e4fd20f2e9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-012.json` — SHA-256 `0acaa9a12e4696a21686a6f134c97da0a866afd2a6181b745aabe0a0713256f6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044029Z-9f8be5\cell-013.json` — SHA-256 `1b41dda516edea2e7eef4f69409149b5aa5089106f149af22bd300c8daf81e2d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044036Z-e96b6c\cell-000.json` — SHA-256 `59b1ba3c80c649fdfd8e9d05962c7304f60bf6106441083a7dccd04b40134452`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044036Z-e96b6c\cell-001.json` — SHA-256 `b2c979c32059d99252d87917fe7499b9cf9463f505338d52d1eb16a326e42411`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044036Z-e96b6c\cell-002.json` — SHA-256 `33806bf4f825c91fe70364c84ad8c33298f3d5470c277760afc2b8966c1745f7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T044036Z-e96b6c\cell-003.json` — SHA-256 `ad45403e902d3b2305d63f79b959e2574ace331fb6a7d3d7ef64f599251911ee`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T045409Z-eb491d\cell-000.json` — SHA-256 `aadb44fb7acbd5aefd5a19bcaa9e706fa4245de7e19bdab7e285e89000e4e8dc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T045409Z-eb491d\cell-001.json` — SHA-256 `7a74a11dfb6d444d22ab4c5e137b416fa876b219201501df0377815be7b76e23`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050612Z-2fe24d\cell-000.json` — SHA-256 `8ddacd04d5480925d592265ca874b5a8319073aa0f95fe39eb144c87a873ba99`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050612Z-2fe24d\cell-001.json` — SHA-256 `8c7c94dd12cc264dc6a0c238ed4a65bcd945af7a2ae9ed9e26187fc804192fb0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050612Z-2fe24d\cell-002.json` — SHA-256 `6d0cba036522044d9cc87da002278db22a97aee5a6ebe9ab3cd2d6aff03bc44e`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050612Z-2fe24d\cell-003.json` — SHA-256 `64016e3551c3e20e7cf3e719e873f86a2abe7c9a32cf16061e70e11f7713c125`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050946Z-4932e2\cell-000.json` — SHA-256 `f7e2a8923480d1dcd1fcaf82e11f053644288340230ea6a5eecb9c2bf73396bb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050946Z-4932e2\cell-001.json` — SHA-256 `534c848753eb6e19c70237d231939fbaf426eb929be4ee8625102d489501e2d1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050946Z-4932e2\cell-002.json` — SHA-256 `ada43277f314a71406e1dbf812dc3f2be3124fd15aa8a45bd268fba91906da39`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050946Z-4932e2\cell-003.json` — SHA-256 `6c91384f77c176ab4c6ee62fa081a7d8dc91aa4b82de3a41db99cb8d9fdc85c6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T050946Z-4932e2\cell-004.json` — SHA-256 `27da0f68f2df8576441cbb63c2923d4431d025ffbc36a07c9aeada5e55753532`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052049Z-54abd7\cell-000.json` — SHA-256 `46aeaa8eedaa68de23c19e81eb03f1e82708b122b21ce1796dfcaed40d93ccc4`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052049Z-54abd7\cell-001.json` — SHA-256 `8139d3393f0fffec0d8dc0b2b5d72ad1fa5e419c9e21967ee82b3f5d210beeaa`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052049Z-54abd7\cell-002.json` — SHA-256 `5f7c2d12e6ba7c8e5e546902238df71ab34f67941fe9dcf0eb3b9287fb6c7d88`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052049Z-54abd7\cell-003.json` — SHA-256 `4e55cc254a53bd715ec7c5e655b7b919167b7b8b41c1daf12bd8c21ac19bbed6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052049Z-54abd7\cell-004.json` — SHA-256 `1dedd31581ca6b23e3e6003280e09b034567a3a19cc5e1166529e835ddabe6df`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-000.json` — SHA-256 `417a77f78f1c51fdb6b7d7952e50a61e14893cffa10ec4e6f31021485795b5a6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-001.json` — SHA-256 `f4c612d398d9c1702206f80a7c423f15bc44d5f668734e4ae64d329316b00cd7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-002.json` — SHA-256 `db6b35460d68efbf4163ea9ff4ec89414c43682389264fd3c31853cfa7c3da55`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-003.json` — SHA-256 `ec2aa305a5905f816a4b784a68acc7380c8f1d0f4444d1c8c5fbc23fe4682133`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-004.json` — SHA-256 `adb93e8727f9d1f67d8dc2684853cbc26fbd2d6c5e673b5d7a122c9a7cc4e156`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-005.json` — SHA-256 `aa1f4224fc35d879fc4bc5f86fb31f0e94f73e9b4868f4021578b862546c7558`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-006.json` — SHA-256 `0d7532a8085e1c7c01394ac4104181bf9a9ccde40a8a6146e57d02697d70ab19`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-007.json` — SHA-256 `aeefdb3779066bb5d325df0cbe13d06c7ba9a3fb5a3274fdc4bbe8144a131c0c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-008.json` — SHA-256 `619801525176e236c9351e75032c93fe0f744fcec64d9cf8826ea9dbd76ec127`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-009.json` — SHA-256 `8cd4eb7c6cba49a4f338d54330f780669d3bec3daa4f20d2e76de29a8d25144f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-010.json` — SHA-256 `50d23eaf7630b28b7415616855cfe35fb5c0aae2c4f1394cb215021a0a86bca3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-011.json` — SHA-256 `c3f01aee4dee50cdc9b619c8b7f9ea876baa14ab765ad8029d8c3ad21595c281`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-012.json` — SHA-256 `d5d38553c6686d138299bf8f99d2c828bc7f10b28fc69a511131f8117e19b131`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-013.json` — SHA-256 `f562f9f7abe1ddcc6fea36cb98462fdbeb545b3702b8e709fd94268d2f6102c8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-014.json` — SHA-256 `139cd5217e936a98725e3f4fe284fe80d1b77c9d27c247f91a27a37631a25f92`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-015.json` — SHA-256 `628caba8f29a63af698d2393905fced8f5ca356bc3a02605f01cf3e8a0cc5e29`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261009T052554Z-9f8741\cell-016.json` — SHA-256 `f8dad581debf973ed33ca57183b568e9c2eda0c7250b79773c7607f3153ef6ca`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-000.json` — SHA-256 `af631df7e431a4e26763b3ecc5b747e649a63294f66283103133ee0046736390`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-001.json` — SHA-256 `871b1e11655ad7669efe0e21402b591eea9baf058f7e7d73726a9e81413d343b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-002.json` — SHA-256 `a7cbbcf464eadd4438523b6e56ac32131938a478a3e1c762ba5bcbb2124217fd`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-003.json` — SHA-256 `fc263f7070e4e25614e393674878d173bebfef96d13b97442a10e793c96c5978`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-004.json` — SHA-256 `9d903449608023662a1f00ed4a357e9a8c9e53719f0fce7d794ff380bab9e0aa`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-005.json` — SHA-256 `0d1cf72ff94a68b26cb947652a712b98ecc58cf0eb05e6937a8a37c30249c0cb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-006.json` — SHA-256 `17668174ececf80c2815fbfee4402faf3f84f5f8297d3698201ff505b07261cb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-007.json` — SHA-256 `3afd0a3ddb1e1ca362936f77c62bfb5058f201d23dbacc0f91858023f6fc01f2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-008.json` — SHA-256 `5e645c0e16131a38aae2ddf28b9a32a268b53660cd9b6f6a169a301b52f787f6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-009.json` — SHA-256 `2f9f2f3ea442e9aa43964ea7aafb048d30d2ce131ebd80952c7889a9ef100cbd`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-010.json` — SHA-256 `4cd17e93bf54ce1a0ca5e432f714f21adc42fe98d7a732d43160a19e485d94b9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T015101Z-f78fdd\cell-011.json` — SHA-256 `b8d73e35c25cc323fc633619e16cb78664a0eb1d6e14608de90795194918c9eb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-000.json` — SHA-256 `e23ae57e3db4116481a4f6c6d24258504d47474c1b2c48b0c370f6e0bc4debbe`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-001.json` — SHA-256 `5788498b636a558de64ded6aeb809e84292ddf72e5b803f41769419e7dcff555`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-002.json` — SHA-256 `ebb3029d6451b6b876490e4e28b789b89658e37cd1c4a47dc0b1075f96ee9b2a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-003.json` — SHA-256 `e4b1e2de1bd4482c5ec39c69e594008821607b2d996c54e5270309f9aef8b79b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-004.json` — SHA-256 `289a06fb39279fc60f517c03db539ae173478204ea3cf2852a41ea2b9f1f7b16`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-005.json` — SHA-256 `66e97051366b96c9dda20744104a671beab45948a78422390ac0116fdba15904`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-006.json` — SHA-256 `858773096b54e5b5d9fbb1635e4778764ce658509b9a55afb5d1eac634dbf29a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-007.json` — SHA-256 `24e8a7bb84ed5ad8e43b3bae93db703575871b8078173c338ba92f3f227bc11b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-008.json` — SHA-256 `bcdf153f0db8846739379a52aabf67fc04fa037c3f50c175611efee026b711c7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-009.json` — SHA-256 `f4f9e6cbab168b28c56cca3bdb3d6e9668b3e2f599361bcad3e6a05deff80a13`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-010.json` — SHA-256 `925290db833ec8939ddff96d4f4791f449e19df3dd0b03138b51a193b8a5aaf0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-011.json` — SHA-256 `9bcf0f740656a7922be5dc66e6d94240afa6a03b1547668dfb33c6c854abf9a7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-012.json` — SHA-256 `bcd2d056000e709e2c307918653614f317f4c8e99db0c8adabbc0f60a4de41ae`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-013.json` — SHA-256 `2098132f208b95bd3c393e6b347f8d25448f73a5aa63d7125aa9a837447969d8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-014.json` — SHA-256 `9eddaaa05a2956c7228b62b75d29ae827d68b71334fdcffdadd422223f5ea4b3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-015.json` — SHA-256 `2368162153df26ed804a17fd9c09ffdece6da690124f58b60a9728e9b10adbaf`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-016.json` — SHA-256 `8655da9e6ea4edfb38c391342c6cc23469108a026eea14957d574f2a16d1c398`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-017.json` — SHA-256 `a471eb2018931bbd7210ebce392048cbd0e46f55e9498b604b5eef01c4137b9a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-018.json` — SHA-256 `d01c3d1d3b6dfc8e3a6eb22f3093f9919847de27a73f27884c2bf65531742309`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-019.json` — SHA-256 `e841b2081e4bc753ac293cd921088a1f563ffad80a23abcce1b5210886a78c3a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-020.json` — SHA-256 `a722d3f19bbd217dcd9c5361962b0402824180ca4dbdc3c7206b09e8f4c208de`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-021.json` — SHA-256 `18e4babb32de26bc15968b6640d6bd6c1aad5820cd3d1fbdb3beee8b51133d3e`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-022.json` — SHA-256 `3a76aed1ecccaaee2fe3998d0af5f85d05b55c4845bbc05e7af5026694e48fba`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T023830Z-63a4ec\cell-023.json` — SHA-256 `6ca2bc50a725e6a9a7c996d24281577d0edd39b4b8408b2e320383afc183d350`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-000.json` — SHA-256 `2a71c998b396f5081a38f8292d3e8ac426c6645af83e0d7511bf2284eb69f223`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-001.json` — SHA-256 `4f1cb64bf7be918613894914098ce22cb3d78997dea8f14b0a21096af5be2a06`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-002.json` — SHA-256 `928515fe60ad38e982d71ff690e2c2cea672c6ddb8147bd8c246f99be6dd3d03`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-003.json` — SHA-256 `eff06e1c077bfef4c40e0e50e39716c2d624c08e5df6985329e19b2b8321d60c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-004.json` — SHA-256 `84a860667f909c47bcb8f40817567d9fcdeb3ace588a4aee04cca2c282169ec2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-005.json` — SHA-256 `c495db5d8104ada7224b4c1df5f83736f4308ec8af834124a9c150f1520fd288`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-006.json` — SHA-256 `cb517ac4711913424896123c8d6259c7bf97da6946890753ca8a68c69626d5b3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-007.json` — SHA-256 `10f463545203e0522b7bf0e7f3e24139306f8a83a70c6c137357606a1d251bf3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-008.json` — SHA-256 `b55331e6d862c67616a086aa8372d2aeb12f0b26a9f411b45c284783cf83fcc5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-009.json` — SHA-256 `0eb9582340c04756423aff60e12cceb76e0d0fb123c924dc47f767dab672d438`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-010.json` — SHA-256 `625b7800964c06f387f1b1a05999f0640eb6c9841b49efdba06a5737524dbcc7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-011.json` — SHA-256 `825cef91c5e5c68b2e8282095122df78914a516e2f701d4528b3059072323056`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-012.json` — SHA-256 `db7a85ff4ef4b74705ec8a33efc177a5731faabe8b4447a0d7fdb593bdedf93b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-013.json` — SHA-256 `6ed2e529a0df99c6def0de2e91bf617744fff544c2e2abf829764bfd30d0f366`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-014.json` — SHA-256 `686aa86fc052d205c3495be58b6f7c8837df015f220636fa6f9068eff4299d62`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-015.json` — SHA-256 `b2459a38beb93136a62e98e7683c6e8548d01fa4ebf5c6ba477e37ccb6fe82cb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-016.json` — SHA-256 `dc175c04cd4f52b8d89e6d77254a6421cd567c56e80bcb99f8001a3d1d4fb7fd`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-017.json` — SHA-256 `5f80e95c0d95de2f2234594b0a9d1249321dc847c2c6257b77ded592b927f5e4`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-018.json` — SHA-256 `25def2e1b46ae0472716180aa832f56cfcde56f4c4340e589c3bb8271cf28edb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-019.json` — SHA-256 `78dbe02fc8beff02531ce6fba668227607c045a76ab8904a89465cf865a6253a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-020.json` — SHA-256 `c3925b47208b938f4be4b8efa110c3772b23a743b4c55be8d9dbf964a5b3df7c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-021.json` — SHA-256 `f4c627eec9261bdf84a4d1d2abadce84ebb87b30437330bb6929e1ade8a95333`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-022.json` — SHA-256 `bf6126c1bae6d3e32013631628227bb8f40675fac66844f86ec4abd421cd7bbf`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-023.json` — SHA-256 `6715894e774e12bf11cd2ff1eecc5637dff3f8594cfe23026869cdee2ce5424a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-024.json` — SHA-256 `045f436becd7659248313fe08e502f8d7b3709a52ac9275262c1fdcfce04501a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-025.json` — SHA-256 `bf7387b4b893638859fb0129529e96a8e09d00a0f34f76f3339049945bad6e4b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-026.json` — SHA-256 `cc82f3de63dd794f7b4fe898cb619b9d12bf7c572e3c2355c683fef4a39c54e5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-027.json` — SHA-256 `50fd1e9dcd6ff3486a5e06a9d938fe4ee513f3ec56e5c29b41d4f2c5c6ec33ea`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-028.json` — SHA-256 `56c1b4b874d14f742072dd6e1b4fe2144aeb477dd8a06d0e90a31f778a7f6154`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-029.json` — SHA-256 `25e386905a0bbc7d6bf6930b4d572062591ce334d36a95bc9606342433475a97`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-030.json` — SHA-256 `4390b302f81d2c6af581bda4857b020978ce71cf5f61c4d40dd11c986c8c0e46`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-031.json` — SHA-256 `28d991446c3c1cd8978034e06ca1b83bcfe8e33fe4b1c39fed1194cc37c13683`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-032.json` — SHA-256 `f4d98948178e4f0d243595baa177b6dda7b11d79aaf4edca041dd247e50cbf43`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-033.json` — SHA-256 `2676b727e70efdcd7d8e8a1aa4dc159c4aed38aaba70443800eb787f1d7b8cd3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-034.json` — SHA-256 `da2ff835e7d885a27743a1f4c07f97bcf6fb50dea9d54d454250fc34912e4852`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-035.json` — SHA-256 `ba83c2f1a93674ec0e01883703675feb214f5618cd2466236865e394b6bc4af0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-036.json` — SHA-256 `dbde101ff576d2c65b3900882a89f4b655605199cea09eb7dce1aec5749c503f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-037.json` — SHA-256 `280e248b570fbd0775c19c979c8573d9811b230217b92e6c901cda2a655bc708`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-038.json` — SHA-256 `56f13b48d8d346f2603cb717c56846bd4d614fb8494c961fd9fdbb555d212812`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-039.json` — SHA-256 `72f1d31fa128385227f5f5897c64d858609980671e380c6de54810ea81437188`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-040.json` — SHA-256 `dac73f745ce7c794dc0b4e146c487b4a0cb025d22cb7954b13243873beceb0f9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-041.json` — SHA-256 `45fa79840b5199768bbb27f2dce91c019f370fa7b12f5f08066caee4c023f0a2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-042.json` — SHA-256 `a441e42930f66ee3e7682b6a07d658c822c4aff2c4717008d9473cc8b41c7f72`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-043.json` — SHA-256 `80c789a3f136285cf5976e68b3382fda5471e58b351151a056e88b0695d9c4dc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-044.json` — SHA-256 `1ceea4e005afd8179d8876a1f3d41cb2d3ffb84b3930135a9a1b6bcdeb96cec4`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-045.json` — SHA-256 `78a678619ab5bcdb9b74e2f4c3a71649781ac1b08796eadee0c03086f9351a7b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-046.json` — SHA-256 `e7ecf288849284453dfdbbaa484ef8102162210e7dcebf3c58284a30b02260bb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-047.json` — SHA-256 `8dbcbbcfa9aa47161b01552dab91ce5e57f15763baa2a051acaf28cabe153a24`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-048.json` — SHA-256 `de8ead364d79f4ba4b0dfa1ec52d8016da3c500049632b430a12d06381638f42`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-049.json` — SHA-256 `58fc0e0cc30a1070143341d3ff308f8377244e197adb732418581660c993660f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-050.json` — SHA-256 `b70fc3d7235073808ec48f658bc5b2ad4c32554bd965dbdcdf2bcae018103141`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-051.json` — SHA-256 `1e74f06a3703d3b39051665fc40e6141bf24be88ae255f19700cd84a8a0c2810`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-052.json` — SHA-256 `208c4c81ad63e04a65a37cc94ae7576ed7cc6ed52007eb2cc038e8065e3be53f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-053.json` — SHA-256 `472dc5170dde9d9613e210e885e1f9e58ff6b47cd2d65b0fcfc84395e3d36dd9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-054.json` — SHA-256 `f8634334a37ad6e4b4bc638db63307407703f0b7664a79100731ca164a7316e8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-055.json` — SHA-256 `6620b4d11c9cbf74fc8322d74ce18de9c7ccca302efe1cf67d31b2a28d659da9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T042041Z-f7cb95\cell-056.json` — SHA-256 `0da99af494c6034c5eee4c50366f2a1aa2f64cb5eb7e01fd0bf69329f32ca117`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-000.json` — SHA-256 `e978a354f7c25e3291aa03b40e8e3a4c583a7f53541250e383e9a153cf66007b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-001.json` — SHA-256 `4fbe9cdb51db52ab01dbec9f3f8b428f3a03923f705d1a234df3318a4d61f123`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-002.json` — SHA-256 `6e38a2a57b55807949af2ad053309c3b6bf5770961731e47fc11d9b2a8c30490`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-003.json` — SHA-256 `ee0a4b55a18607c7185c171cddc48173a91c8940f283e909fbe985e450523373`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-004.json` — SHA-256 `7678e03be100cdae0b24d2e688599353c2a6bbe5d9310fe821ee63a03d58c0f6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-005.json` — SHA-256 `921e627b3ed0c44e20a008ddd721ed3f633c216f83259fd3a851c50cdbff1c52`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-006.json` — SHA-256 `cd9f0c609bd1b3d74f750cea6ac8e1ddf6a22d6dcf82b701353690bc5b6676e6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-007.json` — SHA-256 `d48415b87189cb4336a813718934ed3d6be23c4800b5870e90a0ebda4fad13a0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-008.json` — SHA-256 `975adb5b151f00cfa0267cb06537654799a7dd56c541fd2183fffd71484a9953`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-009.json` — SHA-256 `99bcc5e3ee2c29c757cf4356a0472670ea65db94e3683d94b940a334428449d9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-010.json` — SHA-256 `34132377d2e994ef453b16d220c4a62767e8977eee4bb3412eb9807a0b657359`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-011.json` — SHA-256 `c552fd8ed709b4b028a2793905d290edaba259eaf9f714088546b9ee9c09cfd9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-012.json` — SHA-256 `d971d17e57e1c1e8e55c4aa45c3533cfa511eb5ddac073ad3ecc0381f25d3668`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-013.json` — SHA-256 `ff4fff19279c8d3a1d0e40fd3c8fefeedf622b8fa7bb4ba662961736f37b442b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-014.json` — SHA-256 `f1a128b7c505e395fd9e3400159370e5b91650fa3d38ee77e4f37bcefa8a93b3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-015.json` — SHA-256 `08645c74f4519774981d98dbd14d9378e9a7ffb3b5321cb973e867b7f30671a7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-016.json` — SHA-256 `bc6ee68302cfd20656cc83e9fcefee04c0a0c50917696fdb5308786ef423ae24`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261012T050034Z-f4d5ea\cell-017.json` — SHA-256 `12b216c2a55c3e4b451a78e8882caf3d9be9d912ba2e5cde1b195edcc7fb21d2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-000.json` — SHA-256 `089a7ab8091f1f5b0e7689cfd89a75875da99a41359e823aab3d532c5154ed33`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-001.json` — SHA-256 `cfa80c81f1d1225918543e159f47e15ad28eefd75776dcf1af490b7f3ecee030`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-002.json` — SHA-256 `c4d93ea85b762a482bd29a48e11f0f5d4fc2a82b0df0d11a2d337c0b7ae692b6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-003.json` — SHA-256 `61d8e36bb4dcc03b89a5e4167643fe7c55a24de19a66119b968930437a69733d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-004.json` — SHA-256 `cd6134f5f855039cb232b5ca20bbee0ec562ff9edba51eb34704f5fb7d860f4c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-005.json` — SHA-256 `777b0b6dab8b9500e958cc6e9b0946fa8db31303d52fe23fe2cd61456e37d92f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-006.json` — SHA-256 `2961c4fac588470b6da6f0766b75efc5b663cb0bedcaa63b616dbd3d7b0ab978`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-007.json` — SHA-256 `755ccd05759b221e8f919fc9b47fc4bbee1cc68b4a4374487839c9d6c82bfe2d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-008.json` — SHA-256 `cd643f447bcfe7bf66b4d272cc230f3b8e8131472e8d061b20e5df8b748a7299`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-009.json` — SHA-256 `3346f5dd07eefc303d1cc70f3d04602ada007d420ae0a6d2c0243416668c65e8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-010.json` — SHA-256 `83311baa09a69bd504edfc787df3db9b30546043baae942f7a1584a64324020a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-011.json` — SHA-256 `bf1f5f3725b2b8ab6e587b48a8a75e8f057ce01806d423f6af47e300273ca2dd`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-012.json` — SHA-256 `e888518a0ac9827a3557ac6067bbccfcbcc88836222cca2e430380ea5d9f9ce9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-013.json` — SHA-256 `34a6e601c039374c4b2b58aab773d02e7229e88051624797e3bdd9bb21b578c5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-014.json` — SHA-256 `6551160181d610f3c625be0263f0b404e7ef38bd71f8d8fb14c9c4993e0d502b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-015.json` — SHA-256 `5cfc1af2c338f74c126b94355bea0002cf256ede3bb79afbd83a5019423c3b6c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-016.json` — SHA-256 `e0c568cce7927df9839e3bdcb502db3103a08eb0dc41a70722dd27f1ec964d08`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-017.json` — SHA-256 `1a712577fdc1c5a6e6b98543b1877621d7adaff3fe39aed8abf9ce26f8753b67`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-018.json` — SHA-256 `d341ab13ed8496a1c9fa802556a7bec02952293d43cf57ddc6d2d82bc035040d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-019.json` — SHA-256 `4e0e18323c6d5c1ab6f560a6abd8269394fe79ec4aa4ba1245152073b11ad43e`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-020.json` — SHA-256 `749f0e0c04276508a8ad8d9691aade38acee17d2e8acded5d3e093607f808391`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-021.json` — SHA-256 `1ced4988cdd38e8774a9f3fee0232b1c110dd45b873eed342c6697e4d8a850a1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-022.json` — SHA-256 `014e76fb209d36426fb40d1e503e31983ef8bdaefed6e41fa86046771c45f5a3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-023.json` — SHA-256 `b7a95ec04ef360c1bee95ccd2f77635e75faa069093879a8ddcf21a592873dbd`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-024.json` — SHA-256 `4311875702fb46469c9ed0bb283840246a02f6fb5b53f2bb967f4d166a3c8f05`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-025.json` — SHA-256 `eb315be63d82dec62f404377eff33d68583b5556a6e48f382882d1f85e14e4f0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261014T204529Z-81c4b6\cell-026.json` — SHA-256 `2485c7e0717cb4d9084c383424cda79653d9a96dd4ef11cae0047afb86cee37c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-000.json` — SHA-256 `e525322c7a89c44351fec26c13009cbcd87d7ea28cbf4145cdaf66e19682a473`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-001.json` — SHA-256 `6828056330eb5d094a2148215449eca672f28e496751bef3df5222719ae2d5fa`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-002.json` — SHA-256 `48cee6635d471b00bd607cc2cc38e9eef1c9b314b2ea44099bb39fbf0731e3f0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-003.json` — SHA-256 `ab1f8f08964a56bcdf6fdfd8cc54c1071a1fd5b6db2e1637974c53b744184e53`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-004.json` — SHA-256 `b40accf0583c967a7e482c093c819430819e01d6b455873edc6dc5411f4519e1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-005.json` — SHA-256 `83e907056ce326c3696e806a53d33f4be89c773035f646998480828696cde3a9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-006.json` — SHA-256 `cd8d913dd4d1ff6e790a90101579f20532f57cbffe50d98412fab63603a9fcb1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-007.json` — SHA-256 `cc625e3a10afef9b4d8ac0176e320df870243153830d538c6d7c868a4c5dade8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-008.json` — SHA-256 `df250928f43778fdbffbe2707d45b469dbd7b36818cc7a46aebe314cb2c20296`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-009.json` — SHA-256 `0d8617d90cf0aaaf6a1104ab9160ccd8ba7e97820b11e6ef6a16feca186b29b3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-010.json` — SHA-256 `56c789f7802b5dbdcea1be1e6d3c44bf7afffe2288511999af154e4696d838ef`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-011.json` — SHA-256 `c8379e29fdd4af0a34656fe7b4fb52bda986a632322ddc251007e92df9403129`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-012.json` — SHA-256 `993a0506a143f7995aa0902924b31ede59204a4f97ae05ed5af847190638c653`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-013.json` — SHA-256 `fd2dba1a933ed7f1857d8850eb7f5da4d73a00fec066213606a4c61c7cf40ad3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-014.json` — SHA-256 `bf68edf5e1a40bd742bb7b59890ce3af0dbfe459abffeba2662e9602f5026c37`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-015.json` — SHA-256 `d3f8f7db13676218415f64395e7fe62006b65d906c2b6f99bda3f587ede91692`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-016.json` — SHA-256 `f38bd3cfc1edd62518defc5188e2c48dbbf21b0ffe94448e4ee0efb1980be3d8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-017.json` — SHA-256 `f13c44effa0382073d9dd2b231f6204a1e5726f17638ce7e37159945945bb25a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-018.json` — SHA-256 `0f0a42c5d6d6bdcaf9fd0290a2cac9d02b6bcfe7455495088b7fb5e8101ce1f0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-019.json` — SHA-256 `1706a28c314e37eeaf2973c3c69b9aec1332623c556d1857ebce804e25b16119`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-020.json` — SHA-256 `f964130776fa82c2c1db07ef7b3c09cf59f7c398b779e083f707a65c702ead5c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-021.json` — SHA-256 `107f37d2b135e215f99fcc0e15d91f72f95021c9515ea373bc9d639a17dc7fe0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-022.json` — SHA-256 `551bbc5baba8da892a9d812fc2b05886b8425c0c3cf9e5aaa4b1e6f021b6c69c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-023.json` — SHA-256 `6adefbb0d52cf8598b0571f3b61d8d1b42b1a5afbd272ae3f7dd214bfe5a5090`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-024.json` — SHA-256 `80d45ae0af0fea6175af62639a4379bdc81b54e16ae1933a50b8149f690b2167`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-025.json` — SHA-256 `8ae7dfcc4c916f7046ceb6188c386c636a78fe46545f5bd37e8d82446534793c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-026.json` — SHA-256 `b41d97e9c02920146a23bb0745cecb5decc4b24205d59dc944c9738c90a82876`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-027.json` — SHA-256 `6fb4a05055ee79646aeb269de343d3d3f7fa9566bd68867b96f4b90bb2d665b8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-028.json` — SHA-256 `181c55555b002a6af559356cb4ec304ec088ffdd474e2154320fa9b5390f0ff0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-029.json` — SHA-256 `58b09143a941dc0672e62910e680d2c08c7f2a167df3be45bd2f41804b1e2b9b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-030.json` — SHA-256 `52698efa9875c00e28a5d081dbbc0a7ce5c0cba034e2d2ef9a036565e5c66238`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-031.json` — SHA-256 `1c5662411382aec2a3160c9d393161f7ff080c3d3ae1fbbc1f04cb0429f2eb3e`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-032.json` — SHA-256 `f8a4512c5b065e7d697be9d0efb5b4f121e7299b4437ba1d257b8aa7b96651f3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-033.json` — SHA-256 `780124229813770b7b6382e5d30253bef0b8e2d0750898c14725c26e15141f07`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-034.json` — SHA-256 `34c4884728a729ec548cca77f9843dd88a5d3ec63a4d8d625915c758666251b6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-035.json` — SHA-256 `ea9fb9dc962c5150e1939da66aa31b0f95318f87a46bddaa7e8724e08016dd41`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-036.json` — SHA-256 `f88b9e8641f186d14715645c87ccb734c0167db51ca1a5ccc1d1de1dba3b912f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-037.json` — SHA-256 `f8e32fb52307e2c6f87b3689110a137e6ed255ed507945f69542e49b11a0258d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-038.json` — SHA-256 `99d69a4e40734afbecd30e313a8a486bd142bcc721c7e43066780baf25f95eb7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-039.json` — SHA-256 `7ce30d711b3d387a964199f5d93fb153727a4f2f05082cd971ccfec1586b73ed`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-040.json` — SHA-256 `0d9464f65b8524b682c5ffd8bf6c3892ba20d8dc963af3cafeaf0a714d3b6a40`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-041.json` — SHA-256 `4c74b6d55a94a41d330c4593a498825dce0759cb62dc44a7380e25e62415cd13`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-042.json` — SHA-256 `40be510dfa9ecdec54621b7770aa8aaf3c2ccf36c2305a3de25c6d85cf5f47d3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-043.json` — SHA-256 `4a513d794514b164fa49ef1cdbfff5c921c81b422f8b719a94470edcb6dcefc3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-044.json` — SHA-256 `c01901106c0b6a627f0c178cc1b6de93f4302377b7ff6bbf4b403e63311d6b1c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-045.json` — SHA-256 `68d5d214ce37dfdef18db563700a2ecdf968e205682acd59d8eafd23f795a61c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-046.json` — SHA-256 `58fdc316751d48119d4be1b2bd5df9fc9c34afd55af63d3a5d4d51d730d6407d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-047.json` — SHA-256 `06f71eead2f107ae54b9ece84ad3eafdcddcb33f1f9b32801bf124b3a76f6237`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-048.json` — SHA-256 `b5ffb9b611eda85b760889fe6e68fe2f6a355102d57e5ecae97f9883652d3237`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-049.json` — SHA-256 `d52623444803dfc609ec6abf4a34eb7e271733bc0b5e2ba525a1da260bfb2d71`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-050.json` — SHA-256 `a621d3deb80f718361840d13da3377c75e672c9a03fd74cc567e18fd6892bd92`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-051.json` — SHA-256 `3631a733ec44d33cb4d762ec7f52726f5204329eb440282588180fcef1044588`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-052.json` — SHA-256 `9ab6fbbbdedbaccfd529c7ce4a45893a34867fb2b149a5c9ee16a901e920c36d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-053.json` — SHA-256 `561534e8736e2c12b57651adbc584e89444eb048f0e2f3024159aec63a3a2bf1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-054.json` — SHA-256 `146669813a48f5a37fed0303eee2fecd5dbe7b3d1508ea87e8b9bfbb428f7bc3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-055.json` — SHA-256 `38e0344f49e38d27d170dce425dcdbdee778fdaa0313aa410ba8714c18e90ebc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-056.json` — SHA-256 `dcaa66090c8de45fbc6fbf8bc04505ff509520e6f3c66b874b96b82ed906be5c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-057.json` — SHA-256 `fc906ca9cc25f18655f2d60f6ae62efaafafe055b485952968f4bfbf5445c41b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-058.json` — SHA-256 `b800880c0d38273df8d5ceb11863966d8db02f4720e460ae8d488f86bf5bc0fc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-059.json` — SHA-256 `868acd1b951215a3f0e150530a42949f1da6e715a26e7bb05d3496503a2d2731`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-060.json` — SHA-256 `ad1726d42d4786f1a4ba279aa5d73281300ab416641b11966ac566b806e3d887`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-061.json` — SHA-256 `ae0c8a62f587c488b4317bfc59ab5427c6dbdb4d4570b5900b2b3c3f77f73cb3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-062.json` — SHA-256 `0a3d72297eb17178663ecab42dfbf367183c05df7134704ad842946df322391c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-063.json` — SHA-256 `fbb09fbe215abbced3c3dd2661c523cfc0acab0085ba863e9569cb5135b4d738`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-064.json` — SHA-256 `3ddd8bffd93f0330f6422a1c7b061c030b70ed76a3999e05e5ef0a27c4d5792a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-065.json` — SHA-256 `578069d745e4f5663adb6af1bc8e50bed61f1bac607dda8f616a723136879c69`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-066.json` — SHA-256 `94031de469a9ce557e47be66c8abfe83708e66977e59ef3c8c9a5030f4c9fe6f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-067.json` — SHA-256 `8eeed56e34dc4593143835769361c64d54f38924f0ee2613dad678bf6290335d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-068.json` — SHA-256 `c9847cbdb81998c6fc9fd3fc6b46b871ee7b09bee2a07ad386731f35152cb2da`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-069.json` — SHA-256 `becd12724b124e4e7321ced73bb920464d8dd7c419cc3f34207dcfed0122c0ad`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-070.json` — SHA-256 `916bd57b16655739305657717f260cb353a405a9bf7832785b35037334dc84a2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T061903Z-7bb033\cell-071.json` — SHA-256 `fd83bdc62c816d424e01c4e138ee23ef9c71298df2b46783b9ca72315f4b2e9e`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-000.json` — SHA-256 `b37905e4ea82e01f259b480935f41bd3bc45430fd8a5d8b034268a0843752a1d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-001.json` — SHA-256 `7c3f121be6d52c295464d7bdc5a834aca3f0c57d39cd389b8c260af72906870b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-002.json` — SHA-256 `3fc385d125926c3a088fa1ff2a3aa72260ce5f4b2ab11aaadb66619d1f9db582`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-003.json` — SHA-256 `86849200c178af1bef48f29124208d91faa001374d584d761762c326c6d966f8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-004.json` — SHA-256 `1969305885f8fc45270cb16cf9ec305aa297fae010bf7caf59fe6d12a0663d1b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-005.json` — SHA-256 `9df7f0ac120bbda8b03a4da3b49e7ab7e579b4d98b2567cf68c1ef11ca58a245`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-006.json` — SHA-256 `52aee5e80c7b1f4f58bb089b090b80b6e09790e8f68c5d0753ec33fa807dd863`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-007.json` — SHA-256 `51f11eb1b7f611b3894b97dbd2afd67ce1b5d9fcdba2b1a2760e27424dcb6d55`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-008.json` — SHA-256 `7e6c3af83860b241255b3821cd02824d1c4feef317c26dc5d9ef1fa04287ce6e`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-009.json` — SHA-256 `5a8e84e9dfec5e20d22c030be09ea94712aaa074c9ee17b501f9049ac31bebe7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-010.json` — SHA-256 `ad22764dee70da1f65c302333ef4f630992f39beb90dfe12936eede427b57ae2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-011.json` — SHA-256 `bc566cd14008e7afd30a00c4e6bf35ee1e2bfbbf5f3db9dcf470432560b295d5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-012.json` — SHA-256 `a3b27cc8403a294e45315575ca960bf027397782a491336b57069884cbced9a7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-013.json` — SHA-256 `f96f5b037be98ec35218079647d08eec9a421e35faf5eb2fdb2fef8f06ab92f1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-014.json` — SHA-256 `957f29badca13ecc5eddc56cfe3ffd4779281eabddfd279ed45205b242dfbe71`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-015.json` — SHA-256 `53a31effa44b891f69a0f11544cdc90b9106f78517593c651123ab72614c712b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-016.json` — SHA-256 `9f447fafd404a06b2ffa3dcf38a153e96ac71da567cc5c157704f158cf3bf1b9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-017.json` — SHA-256 `d77d27f5a2c1e852241e150c42549ae735be813b07d247e51779119c5e0ba3c8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-018.json` — SHA-256 `40126fc679d3759edeed032465c6f26dc369ec594ccff1bc18d406d8a4141acc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-019.json` — SHA-256 `e0b07a146a97fc3550be15c3a7f5e0327cba067a6e7d0ad2eaa4a66f544ccf7a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-020.json` — SHA-256 `c3201b29e6ee30c18a879037cde3123caddef9edc2a218220025d91bf1757bb0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-021.json` — SHA-256 `f1fc9b3aedd820e837000ff97baefd8ce69da8fa638a7c7d86ce11fbe994b2e4`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-022.json` — SHA-256 `b5cc551b478305a141be0fed8e67bc4626fe338fc606ef6c2eb18b37ee13ab6d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-023.json` — SHA-256 `ab04381236207cbddbc68d99748a9b0923fac22292a3ea0fd9248de5845e4df1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-024.json` — SHA-256 `bf970bb534c16ef76f75ef64288c1168c682bb1f0cb9ba1e069c7baee402802c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-025.json` — SHA-256 `0992241f91f117f57e7dde6b4ea0c08e6c18753d286910bd3dd14fbe7845d808`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261019T063614Z-e8413b\cell-026.json` — SHA-256 `df3ff485926856986ae9fd63f993109f71899224f7abfb06ec8799e33f5c1597`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-000.json` — SHA-256 `107b2a6f88e6b36f8a0356aab49223475ccdfbf10b7949a2e05bdd93f79c5a0d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-001.json` — SHA-256 `fdd4e07acd851b0e56180ebe15d0a56b168180a0e7d64717d2437939189d0ea7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-002.json` — SHA-256 `8268dc7df8b937713410284a3a817381e64beedc701f2949d6301d78aa8e2a8b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-003.json` — SHA-256 `17a9640b036f98ffe29b82e8b3f311a8d74c10accddaae3e9c77b6c12c20d4ca`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-004.json` — SHA-256 `951241a9b3541bd950202501cda626d3d4fd2bcc1dbc0ff21d27cc4f35676ae5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-005.json` — SHA-256 `57962eb1e66c309bd28cc45a81afb1cd98db5d3bb771eb420f1372ef6e26dfca`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-006.json` — SHA-256 `4b67c8e5a3fb3584a03de517c953576648273eb79efc4edad66321f04c5fc014`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-007.json` — SHA-256 `cef2a2b076b85baea1a0948aa9ae0d8d2b96edee0e4e3ad6ea7443ac6343e91c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-008.json` — SHA-256 `e4ad9dcb4f3393d45afb061329e3c0a58c8d0d99d6a0507c0d241fa5cd5a953d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-009.json` — SHA-256 `27d57366e4f027f61e18d32ef541f193ce7687364cce30ebf88dfa4dd09cbc5c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-010.json` — SHA-256 `e8fb52dc5e6f80a51e5248b31d7ae73a51d9b49cd975a9f203996c6a269aed69`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-011.json` — SHA-256 `45698a67a3b33b3443d0823327d50fdc8868dac8541db7bc2ba1517fac56b23f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-012.json` — SHA-256 `46785d50e6345336faa57ed6de8229914bce8c0705aa2ba18bb92b957cf5c30f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-013.json` — SHA-256 `c4a784b876801918153349484584d397d1b986f85c9e120f90e0b8f6e532fa51`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-014.json` — SHA-256 `d2e53d85d1e24560db16ec6c8369946d413f506f1c4b0a13a28b100facbc34aa`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-015.json` — SHA-256 `794c122f738b1f3cd1bed22e952fe4c14cd5ace217e8cdf90c1bc3cf54a135ab`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-016.json` — SHA-256 `fd058226d8765ed89b19a2092ed5d4515f8ed0c13af75c1f97d1f45fff6583d2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-017.json` — SHA-256 `aa9ec926a35e46591c32335e45053c0f424d87e3c8d659a1145fe273eba0f256`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-018.json` — SHA-256 `276e2367e936a11e197afa92b2a7d147ecedeacc869de28b8cbf088df2eaf4c5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-019.json` — SHA-256 `941bb4778837e0518461b9e40d1327a601e4fe25628dc2a313a159411da36324`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-020.json` — SHA-256 `5ea63323d2d1be4791e77232c8bce2daefe237e9bcda7f577a1770c346ca7263`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-021.json` — SHA-256 `b43fd72c9243c05c532002f6ae51397ea208c7d71ad9349bf509bbca41ee9c0a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-022.json` — SHA-256 `d6963a470398394539df320657148a2ec62e3597eed1c20d720030cf09d6aa02`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-023.json` — SHA-256 `faaea4dfac54a620eb115fafbfa4e70dfd0076f379b45bce7b58eca370319e00`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-024.json` — SHA-256 `7a4087c00879a2e43ff740306a4e18f6e40373f6d8fc671c50e69785d3c8dd0d`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-025.json` — SHA-256 `83e0204dc9f48910fae1f5932363f4264c5220947602e7c3c05994e4350a6f27`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-026.json` — SHA-256 `1f7301fb4ed2515d984d5782d4141b85bf97f075382a28dd87c0cb716e92f0db`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-027.json` — SHA-256 `cca76364cecf622a0263726333a579463913d95684b9f332089deb0a2247ad9a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-028.json` — SHA-256 `0b334fcbd92e05a899fdef1f30fd2546728511d499a72b0c4ade495547efb171`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-029.json` — SHA-256 `310e5cd68f29c6360cb18351f05dea06cc8c2d817499bb9036dd35ebb43c470c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-030.json` — SHA-256 `bdc9d84156619218241392757529d8e324475d491ba8d4cad42045cb0936c83a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-031.json` — SHA-256 `121548fe790c057f23553b05e72e8acb4707008a12fecb40454cc957c2214e78`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-032.json` — SHA-256 `895dffd9da869293601ad3f95251d388ebd3b486310165395c312775ebb7a0f8`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-033.json` — SHA-256 `46aba9243801b0a479fb5321677667f2bdd5e3d4c92a7ec6ae43f429b9735e40`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-034.json` — SHA-256 `abc35e36ff49e329c4417a1dee35a16a91163b9d7a237b0391dadaf055ebfb55`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T034127Z-1a0699\cell-035.json` — SHA-256 `0e9973c99b8544d8026ebc6ec94fd6c022bfd7b72a611044d238b9aff6afa804`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-000.json` — SHA-256 `74bc8adbd09ffcbb2a3763964b44ddb3c1cd0a4626c8ba51764e00db19a469e2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-001.json` — SHA-256 `c39c9cfcb335e6f239cd4ff128501d04f35b24a172afba075e145d8282523859`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-002.json` — SHA-256 `87c3ce2073552a6599cef6182f6442f4aff8608b83d472e6f57018d185650a44`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-003.json` — SHA-256 `ef18d646168488b923de176712663477ee08eb31e9f3142f41c36c5aaa0184d9`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-004.json` — SHA-256 `e51f71332b69a0c5cda34f496461033ae10be296307063f7887e2afc0c5de5af`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-005.json` — SHA-256 `1101589cad4e25520f2bb2ac5509e3001037b0ef73f63cbf529be59854c8a9d1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-006.json` — SHA-256 `a53b58109c38ba3088ef3f2690554ad22da582b8ed88f5c8bce357c7b8b0649b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-007.json` — SHA-256 `b3e8138966836caba178cba8d2c032a0c58b055c1ede00e0dc2df6a8ee4a4675`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-008.json` — SHA-256 `a90d1af7483993cc1ced238ad344bfccc17cb855959ca20160f4bf8ae90a4f66`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-009.json` — SHA-256 `e6b54786b485f20920c9e0f7230353941c3a365855418a7b698dbf9277ef1747`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-010.json` — SHA-256 `68a983631a41f2734cf2e7a19a474859916093dfff1b121d6c7205b831938bb2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-011.json` — SHA-256 `a4e798332bc733bb5863e3d19b56234e4c3fdb8d1059a575af4312d1dbf18de6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-012.json` — SHA-256 `164bbc365a8437ec325ed9fddac815fd10d774934ce65a14b4ed2a44e208d123`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-013.json` — SHA-256 `a5bcb8e4c1970416e83fae5a6accbfab3be38304b6300654ae7b24958d34a487`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-014.json` — SHA-256 `d003ecf70c758128afdbd038e541be7dbb7dc75452025920d63f5db1ee2d1ccf`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-015.json` — SHA-256 `f3261e7b9e1f020a54f66b6251b58a35ef7f09ecd0f1279f4c8f50e2c2100720`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-016.json` — SHA-256 `7b06d269074f0da98b3e465f7dd1cb7713549ca3e3186dab34253a1e89a388f6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-017.json` — SHA-256 `b2e638ed552e0139d5e917271683de8e5d80cdbc16e4ef4e15d0809bc2a87240`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-018.json` — SHA-256 `f102426b1cfdfa462c9a53e803e093b49a44004cd8f83d0c007eb1634e4927d3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-019.json` — SHA-256 `d0ec7174f4d1997d2c41b8f86d06dcea3f33e9751833f1f327c267a402305e05`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-020.json` — SHA-256 `51c280fc978628a703b77b0f7aa7add80320b8a67e3aa2fd423636a8fb35d0f5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-021.json` — SHA-256 `b79c16e158309d3a7f425284ccf0b21abf323b100d8dcfe2692966e1fc603037`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-022.json` — SHA-256 `99b0e1564256e9a5d4c1f9474426978f6e26a1393be531fe154b59d0afb3de96`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-023.json` — SHA-256 `24736e5c7998994928e9d7be9940e5777c0fcdd9f9edfc65d23a3ab6bf578378`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-024.json` — SHA-256 `1f469be00c8ca9782e5862946e2c3655fc8ecbb0680f854e7c17c37ddcfb9dcc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-025.json` — SHA-256 `6baf70d0a0787cb4455fcd03761a66277ecae61e5de68f4f93622b62919d9a06`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-026.json` — SHA-256 `c47d22fcbd63c1addf7a50a68b6b0408192aeab16751f1de1f24c3ef1e02dc26`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-027.json` — SHA-256 `ebe8212a9e40bd8df85c5f21e89441d8596d8329f89c51986b83538fc5541909`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-028.json` — SHA-256 `c0e9afa7ea8cf1aaaf66547fd89a55fa27b6e4787e85c7c40d59fd9ace1e70a1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-029.json` — SHA-256 `e5689bf88f48897c5a6016f59edd34a8ec4f9082c94f8badc94c3742e5d0d4d1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-030.json` — SHA-256 `a6f782c4a92edf1f21502e93a07646a362b14545599560ad418727e04dc0f5a4`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-031.json` — SHA-256 `2b2cdb5c996a39a67a1adfcc4edc9b0af1ccf1b6b686aa57b95b58ef3ab4ea7c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-032.json` — SHA-256 `cec36c7fdb01288e9cfe28d23ea0b4587777003b4f0565954db430fd89ee57cd`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-033.json` — SHA-256 `ae0eb1f21d29241ad85596caeffd28bd53b341521175a4930ecf33b57289b856`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-034.json` — SHA-256 `9f9e4a03877f495905fcdcf495e6abdbb60fbb60b94d05cc09594e7e6749cd95`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-035.json` — SHA-256 `61883f102d84f23983341a6a17052bbe22aa8693fe7ce74533be554596993e7e`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-036.json` — SHA-256 `3734b9acc450c094f03b95f1672553115640993c7e542fc564121ffe1d548d19`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-037.json` — SHA-256 `db65312dbc1e4db85e485a3f23c0a3660f82eb302d717d687beb67c7a8b56cee`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-038.json` — SHA-256 `7894ba9e3003c1e0b787afbdf3f5ef019f37c4bb0797c5fff33001c9f89da5c1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-039.json` — SHA-256 `d4339c6e38a54cb1bd512aed1ded3720df2dc2812192270e1db7c9dc6b7dbb43`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-040.json` — SHA-256 `8585c6869f3d5e1ddbbb61a5d7969e0e90778c07bff28fe45a070349d80e1359`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-041.json` — SHA-256 `9c36989efd8d265e128ddc29043a0cc146eb50c66c804829b8d72c25a1d640cb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-042.json` — SHA-256 `7e405647425109dec47dc4aaa29b705efbc97afd2e9318ee2a86dfe92107eca3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-043.json` — SHA-256 `79c11c93236bb9cfeac981cf8967818bc7e7256208331d16cd0cb97ee169ec5f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-044.json` — SHA-256 `7ebeb488930de7c3f4af04d52ad585bb2ca0c4c9d3321974e664b704c4bf756a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-045.json` — SHA-256 `03024ee901483c348de7b44c3e6728a80dce5eb4e7da723a9f2acd9acdf3a515`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-046.json` — SHA-256 `9629c36d44d61a3be86214b2fa852fa1972fa53ca58277d2f4a5e387ee89741c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-047.json` — SHA-256 `ffe5860fb5d1c5b4cecbc91708d3a470964ba92167c7d9ac9d068ad5d5e38677`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-048.json` — SHA-256 `eeede135544ec1e6c6041be9acbe0f3f8d73ce075a2497cac120c58246a79429`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-049.json` — SHA-256 `8a772b76338159f1322cec0af052d6394e9b8b5dd51c058cb0923008b0d97559`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-050.json` — SHA-256 `a753a929a83fd4d59b07a07e18c3a19fa9edf14105712531d82b3e1e4cd0c391`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-051.json` — SHA-256 `3a23a89c98f514dfe1142302ea93b04702bb9af8295d5ed9060ebca112a67943`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-052.json` — SHA-256 `beb21abeaff52eec57737229bfc541ce9e25769cc359cd2dd12c65e4809b6298`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-053.json` — SHA-256 `c4d8562413adb05508184483d46cb9b4d38a7075668dac6b0c47f7de57f7aad3`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-054.json` — SHA-256 `40c3fe92f4643b3486ab0e5f4999da80fe0abdd3bdac76b2b374ae5fce43d135`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-055.json` — SHA-256 `0039125d7e88dbe2c2beec3c2fea39d6c9a21709bf86bb28c92ee65b8705c12b`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-056.json` — SHA-256 `ceb9677ca967181e3880a234afc2f13f06ae99ddfbf72bae8dfbb9c0e411f0b7`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-057.json` — SHA-256 `a0206688915083e635bd82804555c863357420dc2292dd192e149b40720ebfca`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-058.json` — SHA-256 `bf1d2eec1a4297976e8254c282f797cf0fd21eaa444aa2408b4d9b5887424106`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-059.json` — SHA-256 `08f8ea94ce79fc9a0b4bb0289304ae5f6014d06c099ecc318bfbcd7f08cd62f5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-060.json` — SHA-256 `94c79e3648ebdf1ff2a1f8ab8a12e0ed0de75cd59a54bd09a55e705bb810d393`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-061.json` — SHA-256 `fd9d24fb64489f06f0ccc4e13fb86ae9c3a466f638418640720341b66490d3e4`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-062.json` — SHA-256 `b928c2f957b00c65f96d9498dc103838d009f4797f35ae2140b3794bf9d80ca0`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-063.json` — SHA-256 `39dca8f5c83f2f955b228da0370f7bd029d1f56410b3873408b4f983b67ee808`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-064.json` — SHA-256 `587f456b2e7a7c80d592637f7542a976c5b918278e1591e28004ad613551e601`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-065.json` — SHA-256 `be10fc1a3046acbfca7e0f6d56bf8cdf287dc4297ae933795602f29aae13d5b5`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-066.json` — SHA-256 `b805cbebb900ca0ef59c520f38774f68608b651456837dd92a9b0217ef7b607a`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-067.json` — SHA-256 `888d5ff07b1cc8dc79cd541c9bfc029bad65670bfa9d634197fec86d334d16d6`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-068.json` — SHA-256 `93553a89b002e92bca025f36bb55986250599968c94eee44dd0640a0e8cd5f9c`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-069.json` — SHA-256 `9f7141b06af582da84957e0a9c7a6f99d42f164c21df64ce5066bb107a08f4c2`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-070.json` — SHA-256 `a96b3c93eec64bdb4f38ec83fd5d1fc14f8a5a0f5341cd7c9f38d88f0e3cbf19`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-071.json` — SHA-256 `8b36d1c8cebc2f07c5509a5e5cde27e2e4a75b6e2a83fc887fc104b1b4e8a762`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-072.json` — SHA-256 `328f36d4baa0725919799dc9f4d4935312805e3d8c9320060081d7a1b647e300`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-073.json` — SHA-256 `7e1b6fa9c7f906aee65f076a803938b0f91dcf6a09af9f51b462ef9c65f5ebbb`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-074.json` — SHA-256 `ab7a43722c232c5d679c2204ddf7edc998c1c3ae19c20b7d29698063e3f8b6bc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-075.json` — SHA-256 `1a93582e5cad0ffa2a727450b532eb56a73d1e82398a05243b6972de709888cc`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-076.json` — SHA-256 `8fdac2220e03c51e6b6ba2c1fc64951ba76c1de6a8ddf5c4832dd721e06ed43f`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-077.json` — SHA-256 `a1ee23dc99bac4b65a153382f2745ed72f6d33e68e2947057d9bd531adc114e1`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-078.json` — SHA-256 `e8782d9bbbda3517c6edc715a7af9723733c424c00e479f28c8111bb6c9a4d01`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-079.json` — SHA-256 `c83c2ecd57e6fb45d3e952e4bd74678177d6b1b163e93a5140e463c6fbaeddba`
- `C:\Users\dolap\Desktop\Projects\plan-my-path\docs\research\baselines\results\tau-matrix-20261021T045425Z-6d51a8\cell-080.json` — SHA-256 `65ed7ca07d60c61c882da8694eca1b974ef53033981b495dde1b08ab30f9796b`
