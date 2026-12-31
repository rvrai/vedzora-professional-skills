# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: output traces to exact dataset and code. **Status: Not Run.**
- Case 2: negative: input digest mismatch or missing lineage -> label unverified. **Status: Not Run.**
- Case 3: cross-tenant lineage query denied. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
