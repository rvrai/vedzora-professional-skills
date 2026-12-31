# Evaluation fixtures (not yet executed)

Positive scenario: A synthetic account can access profile and logout. A protected report endpoint denies missing or expired token, wrong audience and invalid session after logout according to session policy. A health endpoint returns only minimal non-sensitive status when intentionally public.

Required evidence: Complete route registry and classifications, trusted auth config with secrets redacted, positive and negative route matrix, actual session/identity evidence, explicit exceptions.

Adversarial scenario: UI redirects unauthenticated visitors but API handler returns protected data directly; middleware omitted on newly added method; accepting token algorithm from untrusted input without allowed policy.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.
