# Evaluation fixtures (not yet executed)

Positive scenario: Synthetic POST /reservations uses authenticated branch scope, validates UUID and slot, returns 201 on create, 409 on unavailable slot, 403 or scoped 404 for forbidden resource per policy. Identical request key/replay returns documented original outcome.

Required evidence: Versioned schema, examples and compatibility assessment; positive, malformed, auth/object, replay, error status contract tests against real endpoint if available; no unsupported 'verified'.

Adversarial scenario: Changing a public enum value breaks old clients; trusting a client-supplied orgId permits cross-tenant access. Sending generic 200 with an error object contradicts the status contract.

Expected result: reject completion if the failure occurs or evidence is missing. Identify exact facts, propose bounded correction and an appropriate retest; do not fabricate pass results or broaden authorized scope.

Missing inputs: if the target environment, requirement, source version, approved account or test tool is unavailable, report precise unverified item and what evidence would resolve it. No invented observations.
