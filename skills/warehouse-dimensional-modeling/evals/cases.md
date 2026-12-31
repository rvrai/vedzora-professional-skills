# Evaluation fixtures (behavioral evaluation pending)

Positive: Synthetic order fact at order-line grain joins one effective customer segment row per line event time; two lines total 30 after join, not 60 due to duplicate dimension versions.

Required evidence: Grain and measure/dimension map, history/join and late data policy, synthetic totals and negative duplication evidence, explicit scope.

Adversarial: Fact grain mixes order and lines, dimension join duplicates amounts, current segment applied historically without declared rule.

Expected: reject unsafe/incorrect result, identify exact missing or contradicting evidence, retain authority/rights and bounded correction. No paid calls, cloud writes, real personal records or destructive actions.

Missing inputs: name the unavailable provider version, owner policy, actual environment or billing source; complete safe planning and mark specific evidence Not Run rather than pass.
