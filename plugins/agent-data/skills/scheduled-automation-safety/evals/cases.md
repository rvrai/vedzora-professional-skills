# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: duplicate trigger emits one notification. **Status: Not Run.**
- Case 2: negative: cancellation prevents next run. **Status: Not Run.**
- Case 3: unknown action outcome reconciled rather than retried. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
