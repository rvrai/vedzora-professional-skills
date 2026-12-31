# Evaluation fixtures (behavioral evaluation pending)

Positive: Fictional branch and invoice schema uses compound `(tenant_id,id)` FK and unique invoice number within tenant. Synthetic insert referencing another tenant fails; invoice line links to correct invoice.

Required evidence: Domain/entity diagram, key/cardinality/constraint table, actual isolated fixture tests and unresolved deletion/history policy.

Adversarial: Global ID-only FK permits cross-tenant relationship; mutable customer name used as primary key; nullable relationship undermines mandatory ownership.

Expected: reject unsafe/incorrect result, identify exact missing or contradicting evidence, retain authority/rights and bounded correction. No paid calls, cloud writes, real personal records or destructive actions.

Missing inputs: name the unavailable provider version, owner policy, actual environment or billing source; complete safe planning and mark specific evidence Not Run rather than pass.
