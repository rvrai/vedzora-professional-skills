# Evaluation fixtures (behavioral evaluation pending)

Positive: Fictional test and production accounts share centrally owned DNS but no implicit application-data access; private DNS change requires shared owner approval, security log account read access separated.

Required evidence: Environment/owner/trust/budget diagram, change and escalation matrix, synthetic boundary table, migration/rollback and actual provisioning status.

Adversarial: Shared prod/test root credentials; team claims shared VPC means all accounts can query production; account guardrail mistaken for granted permission.

Expected: reject unsafe/incorrect result, identify exact missing or contradicting evidence, retain authority/rights and bounded correction. No paid calls, cloud writes, real personal records or destructive actions.

Missing inputs: name the unavailable provider version, owner policy, actual environment or billing source; complete safe planning and mark specific evidence Not Run rather than pass.
