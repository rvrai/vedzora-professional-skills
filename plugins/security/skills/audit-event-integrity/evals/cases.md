# Evaluation fixtures (not yet executed)

Positive scenario: Synthetic manager changes approval status with reason; persisted event contains verified actor, old/new status and correlation, but no credentials. A denied role mutation yields a security event according to policy and no business change.

Required evidence: Event matrix, redaction and access rules, stored correlated action/event evidence, failed action and retry checks, documented retention/access owner and integrity limitations.

Adversarial scenario: Logging only UI action omits direct API changes; raw bearer token in log; mutable audit row editable by normal administrator; logging failure silently drops required privileged record.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.
