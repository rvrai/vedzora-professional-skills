---
name: synthetic-test-data-provisioning
description: "Use when establishing deterministic, privacy-preserving test datasets, accounts, tenant fixtures or repeatable cleanup for development and integration testing."
---

# Synthetic Test Data Provisioning

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Identify required behaviors, entity relationships, permission roles and data boundaries; use invented records, not copied production personal records.
2. Define schema-valid fixture generator and explicit seed/version. Include distinct tenants, identities, missing/boundary values, duplicates only where test requires and safely invalid records.
3. Provision only explicitly authorized isolated environment with least privilege and unique run identifiers. Protect generated credentials and avoid real outbound contact/payment/notifications.
4. Verify referential integrity, row count, identity separation, expected baseline and test role. Each test owns its fixture or uses resettable isolation.
5. Implement scoped teardown or rollback, prevent real-data wildcard deletion, and verify no orphan fixture. Document retained evidence and privacy restrictions.
6. Reproduce same fixture set from seed, test independence across runs and state clear environment assumptions. Never call anonymized but reidentifiable real extracts synthetic.

## Responsibilities
- Junior: write deterministic fixture and count checks.
- Mid: provision scoped roles and cleanup.
- Senior: assess tenant isolation, realistic edge cases and data minimization.
- Lead: own test data policy and authorization.
- Reviewer: independently inspect fixture isolation and teardown scope.

## Standards and limits
NIST Privacy Framework https://www.nist.gov/privacy-framework ; OWASP ASVS 5.0.0 https://asvs.owasp.org/downloads/ for privacy/auth controls; actual environment policy governs privileges.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
A synthetic appointment suite creates two fictional clinics and patient IDs, with a distinct run tag and no real contact data. Teardown removes only that run's records, leaves other test tenant intact.

## Failure cases
Use copied patient dump; cleanup query deletes all organizations; seeded shared record masks authorization fault.

## Review and completion gate
Fixture schema/seed, authorized environment and role, verified isolation/counts, safe cleanup and repeatability evidence.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).
