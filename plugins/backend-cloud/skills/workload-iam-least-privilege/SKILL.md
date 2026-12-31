---
name: workload-iam-least-privilege
description: "Use when reviewing service identities, cloud workload roles, resource permissions, trust relationships or least-privilege policies; not end-user authorization or secret rotation."
---

# Workload Iam Least Privilege

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Identify exact environment, workload principal, operation, resource ownership and required trust hops. Separate human administration, service execution and deployment identities.
2. Build action/resource/condition matrix from observed app operations and official provider permission definitions; distinguish runtime from provisioning. Prefer managed short-lived workload identity/federation instead of embedded long-lived secrets.
3. Review identity policy, resource policy, trust and permission boundaries; account-level constraints and explicit denies may change effective access. Reject broad wildcard roles unless required and tightly justified with owner/expiry.
4. Model legitimate access and nearby denied resources/actions, environment crossovers, identity impersonation and privilege delegation. Use offline policy review or explicitly authorized sandbox simulator; do not probe live resources or transmit credentials.
5. Propose smallest reviewed scope change and migration/rollback, validate actual execution identity in authorized environment only. Avoid assuming an access analyzer or simulator captures every service context.
6. Record approved matrix, versioned policy diff, allowed/denied evidence and unresolved paths. Real IAM modification requires separately authorized scope.

## Responsibilities
- Junior: map principal/action/resource tuples.
- Mid: implement least-privilege policy draft and denied cases.
- Senior: assess trust, boundaries and delegation.
- Lead: own workload owner, cross-account exception and approval.
- Reviewer: verify actual identity and permission evidence independently.

## Standards and limits
AWS IAM Security best practices https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html ; AWS policy evaluation logic https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html (AWS-specific). NIST SP 800-53 Rev.5 AC-6 https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final where applicable.
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
A synthetic test report worker may GET objects only from its test report prefix, never write or delete, nor assume production writer. Offline policy matrix distinguishes intended and denied operations; provider execution unverified until authorized test.

## Failure cases
Service has administrator role because its UI hides admin controls; trust permits any account; policy simulation not tied to correct actual deployment role.

## Review and completion gate
Principal/action/resource/condition and trust matrix, exact draft policy evidence and denied fixtures, approved deployment/rollback status, no false effective access claim.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).
