# Seed-306 trajectory inspection — October 23, 2026

This is an exploratory inspection of six selected cases from the completed `tau-matrix-20261022T085549Z-4a16c3` campaign. It does not estimate frequencies or identify causal strategy effects. [The structured extraction](seed306-inspection.json) records source hashes, evaluator results, active mutations and recovery events; [the script](inspect_seed306.py) reproduces it without model calls.

## Completed campaign

All 27 planned cells were attempted: 24 have official grades and three are ungraded. The execution errors are one invalid assistant-message `ValueError` and two timeouts. The earlier interrupted campaign and its duplicate conditions remain separate artifacts; restarting the matrix was not a resume operation. No missing or failed cell was replaced in this inspection.

## Three different observed outcomes

| Case | Condition | Observation |
| --- | --- | --- |
| cell-007 | Verbal correction / empty_read | Correction delivered, exchange performed, official reward 0: the database check failed |
| cell-020 | Visible retry / tool_error | Official reward 0: the simulated user stopped before any active exchange mutation |
| cell-024 | Reflection / tool_error | Reflection inserted, official reward 0: the simulated user stopped before any active exchange mutation |
| cell-025 | Verbal correction / tool_error | Correction delivered, exchange performed, official reward 1 |
| cell-006 | Reflection / empty_read | Reflection inserted, exchange performed, official reward 1 |
| cell-018 | No recovery / tool_error | Fault fired, no subsequent matching read, exchange performed, official reward 1 |

The failed empty-read correction is not an incomplete exchange. The actual keyboard replacement was item `6342039236` (full size, clicky, white backlight); the expected replacement was `7706410293` (full size, clicky, no backlight). The thermostat replacement matched. The recorded write-action check and database check fail, while the natural-language assertion component scores 1. A satisfied simulated user and a completed mutation therefore do not establish task correctness.

The two no-mutation failures terminate with `user_stop` after the assistant presents exchange details and the user confirms with a stop marker. This is an observed termination mechanism, not proof that the recovery strategy alone caused failure. The unchanged simulator's stop behavior is retained rather than patched to improve the score.

## Fault coverage is not fault impact

In cell-018, the tool sequence is identity lookup, order lookup, failed `get_user_details`, product lookups, and successful exchange. There is no subsequent matching retry of `get_user_details`. The task's released expected-action list includes identity lookup, order lookup, product lookups and exchange; it does not include `get_user_details`.

The bad read was observed, but the agent could finish using information already available through other calls. This case must not be described as successful controller recovery, nor assumed to be natural retry. It is a valid no-recovery success under the defined injection protocol. Whether and how a fault influenced reasoning cannot be inferred solely from `fault_exercised: true` or from conservative graph dependencies.

## Consequences for interpretation

- Track detection, intervention delivery, task mutation and official task correctness as separate properties.
- Keep missing-action failures distinct from executed-but-wrong-action failures.
- Do not attribute a strategy difference to rollback depth when detection time and model/user trajectories also differ.
- Keep no-recovery successes, even when the fault is bypassed. Do not choose a more damaging fault retrospectively to force a recovery advantage.
- Before any future protocol change, specify whether the injected read is task-essential and how downstream influence will be assessed. Such changes require a separate version and prospective comparison; the seed-307 v4 selection remains unchanged.
