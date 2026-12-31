# Evaluation fixtures (not yet executed)

Positive scenario: A synthetic invoice attachment resides in private container; viewer A receives short-lived GET grant for A's object after authorization. B cannot obtain grant, anonymous fetch fails, and protected response cannot be served from shared public cache.

Required evidence: Sensitivity/access inventory, effective policy and identity evidence, anonymous/role/tenant/expiry/cache negative tests, lifecycle and limits recorded.

Adversarial scenario: Storage path includes tenant name but policy allows anyone to list; issuing signed URL before checking owner; leaked URL used beyond expected access because expiry was misunderstood.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.
