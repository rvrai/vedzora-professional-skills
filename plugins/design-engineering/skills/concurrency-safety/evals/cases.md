# Evaluation fixtures (not yet executed)

Positive scenario: Two synthetic patients request same slot concurrently; enforce unique slot occupancy in authoritative storage and return conflict if occupied. Use synchronized competing requests and check actual stored count equals one.

Required evidence: Invariant and race trace; exact isolation mechanism; deterministic contention, duplicate/retry, cancellation and failure tests; stored end-state and explicit environment scope.

Adversarial scenario: Read availability then insert without uniqueness/atomic guard allows both to succeed. A mutex in one app instance does not protect competing instances. A stale UI result from another tenant must not update current screen.

Expected result: reject completion if the failure occurs or evidence is missing. Identify exact facts, propose bounded correction and an appropriate retest; do not fabricate pass results or broaden authorized scope.

Missing inputs: if the target environment, requirement, source version, approved account or test tool is unavailable, report precise unverified item and what evidence would resolve it. No invented observations.
