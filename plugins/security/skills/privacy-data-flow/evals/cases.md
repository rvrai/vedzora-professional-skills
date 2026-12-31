# Evaluation fixtures (not yet executed)

Positive scenario: A fictional support ticket uses contact details only for response. Analytics receives aggregate queue counts, not customer email; synthetic export limited to permitted role and scoped request. Retention duration remains pending policy approval.

Required evidence: Data-flow map, category/purpose/owner and approved policy evidence, access and synthetic lifecycle tests, redaction outcome, open legal/policy risks.

Adversarial scenario: Debug logs store customer emails and tokens; claiming masked identifiers are anonymous; test deletes real tickets; legal compliance inferred from privacy notice.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.
