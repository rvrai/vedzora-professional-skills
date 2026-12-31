# Evaluation fixtures

Use synthetic records or an approved test environment. Record versions, inputs, state before and after, observations, and evidence location.

- Case 1: Positive: sequential updates valid. **Status: Not Run.**
- Case 2: negative: simultaneous conflicting transactions cannot overbook. **Status: Not Run.**
- Case 3: retry does not resend external notification. **Status: Not Run.**

Independent reviewer compares actual observed state with expected outcome and confirms no unauthorized or duplicate effects.
