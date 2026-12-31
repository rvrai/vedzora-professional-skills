# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: matching authorized section top-k. **Status: Not Run.**
- Case 2: negative: exact unauthorized phrase -> no candidate. **Status: Not Run.**
- Case 3: deleted doc stops returning after defined SLA. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
