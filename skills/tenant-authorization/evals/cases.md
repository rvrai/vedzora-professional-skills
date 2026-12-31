# Evaluation fixtures (not yet executed)

Positive scenario: Two synthetic organizations have invoices with the same visible label. User A can retrieve A's invoice; requesting B's identifier or attempting a forbidden property update is denied with no data or mutation. Admin list permission is tested independently.

Required evidence: Actor/action/object/property matrix; scoped server implementation and DB role evidence; allowed and denied tests, actual stored/returned checks, explicit policy exceptions and untested paths.

Adversarial scenario: Hiding admin navigation is not enforcement; client-supplied organization ID overrides trusted membership; privileged table owner bypasses RLS. Test direct API and actual DB application role instead of only screen behavior.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.
