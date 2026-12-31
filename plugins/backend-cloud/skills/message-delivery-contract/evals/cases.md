# Evaluation fixtures

Use synthetic records or an approved test environment. Record versions, inputs, state before and after, observations, and evidence location.

- Case 1: Positive: valid event acknowledged after write. **Status: Not Run.**
- Case 2: negative: crash before ack redelivers without duplicate effect. **Status: Not Run.**
- Case 3: out-of-order version handled per policy. **Status: Not Run.**

Independent reviewer compares actual observed state with expected outcome and confirms no unauthorized or duplicate effects.
