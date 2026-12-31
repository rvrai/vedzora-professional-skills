---
name: cloud-account-and-network-ownership
description: "Use when planning cloud account/project/subscription separation, environment ownership, shared network governance, delegated administration and cross-account trust; not packet-level troubleshooting."
---

# Cloud Account And Network Ownership

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Inventory actual organization/account boundaries and environment purposes, resource owners, identities, network/shared service dependencies and billing responsibility. Use approved diagrams/exports, not paid connectors or secrets.
2. Define segregation needs (production, test, security/log archive, shared network), data classification and trust matrix. Compare minimal viable accounts with separation benefits and operational overhead.
3. Assign ownership for network routes/DNS, identity, security guardrails, shared infrastructure and budget; document who can change and how approval/audit works. Control cross-account roles and shared network attachments explicitly.
4. Define default constraints, access review, incident escalation, backup/log ownership, new environment bootstrap and retirement; avoid policy broadening across environments. Note that organization guardrails may limit but not grant access.
5. Tabletop synthetic governance scenarios: test workload requesting prod network path, incident role temporary access, shared service outage, account retirement with retention. Validate decision routing and intended denied states.
6. Document target topology, responsibilities and phased migration with rollback, not actual provisioning. State unverified runtime paths and independent approvals.

## Responsibilities
- Junior: inventory accounts/owners/dependencies.
- Mid: draft segregation and ownership matrix.
- Senior: assess trust and failure blast radius, shared networking.
- Lead: approve account model/guardrail authority and budget.
- Reviewer: independently trace cross-account scenarios and escalation.

## Standards and limits
AWS Well-Architected security pillar multi-account guidance https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_securely_operate_multi_accounts.html ; AWS Organizations SCPs https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html (specific to AWS; use equivalent provider docs).
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Fictional test and production accounts share centrally owned DNS but no implicit application-data access; private DNS change requires shared owner approval, security log account read access separated.

## Failure cases
Shared prod/test root credentials; team claims shared VPC means all accounts can query production; account guardrail mistaken for granted permission.

## Review and completion gate
Environment/owner/trust/budget diagram, change and escalation matrix, synthetic boundary table, migration/rollback and actual provisioning status.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).
