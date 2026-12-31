# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: every known-answer mark and tooltip match. **Status: Not Run.**
- Case 2: negative: missing bucket remains missing. **Status: Not Run.**
- Case 3: stale filter response cannot overwrite current chart. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
