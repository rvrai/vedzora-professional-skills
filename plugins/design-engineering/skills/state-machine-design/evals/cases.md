# Evaluation fixtures (not yet executed)

Positive scenario: Synthetic expense request Draft → Submitted → ManagerReviewed → FinanceApproved; approval is not payment. Rejected returns with reason and actor; stale manager action cannot override a later authorized rejection.

Required evidence: Transition table, state invariants, guarded persistence/audit, allowed and denied transition tests with persisted evidence, domain policy unknowns explicitly held.

Adversarial scenario: An 'approved' boolean loses distinction between approval and payment; duplicate callback causes two transition side effects; a hidden button is not authorization.

Expected result: reject completion if the failure occurs or evidence is missing. Identify exact facts, propose bounded correction and an appropriate retest; do not fabricate pass results or broaden authorized scope.

Missing inputs: if the target environment, requirement, source version, approved account or test tool is unavailable, report precise unverified item and what evidence would resolve it. No invented observations.
