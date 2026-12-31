# Evaluation fixtures (behavioral evaluation pending)

Positive: Synthetic support ticket embeds a bounded status history summary, references separately queryable long comment collection and checks tenant ownership; no promise of cross-document atomicity.

Required evidence: Access-pattern and aggregate decision table, sample shape/validator, bounded-growth and denied fixture evidence, consistency and engine limits.

Adversarial: Embed unbounded messages in single aggregate; reference without tenant check; copy mutable customer profile into many docs without update policy.

Expected: reject unsafe/incorrect result, identify exact missing or contradicting evidence, retain authority/rights and bounded correction. No paid calls, cloud writes, real personal records or destructive actions.

Missing inputs: name the unavailable provider version, owner policy, actual environment or billing source; complete safe planning and mark specific evidence Not Run rather than pass.
