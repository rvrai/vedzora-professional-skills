# Evaluation fixtures (not yet executed)

Positive scenario: A synthetic project locks package A at version 1.2 with transitive B. Authoritative advisory says B 2.0 is affected; verify actual resolved B version and reachable code, decide upgrade/mitigation and retain original license. No package install performed without authorization.

Required evidence: Resolved inventory, advisory/affected-version and applicability evidence, source/notice table, exact update and tests or explicit no-run/exception, release artifact verification.

Adversarial scenario: Using top-level manifest only misses vulnerable transitive dependency; updating every package with no regression test; removing an original MIT notice during rebranding; claiming zero vulnerabilities because offline scanner returned no data.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.
