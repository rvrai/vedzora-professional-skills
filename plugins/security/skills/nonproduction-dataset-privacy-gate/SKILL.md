---
name: nonproduction-dataset-privacy-gate
description: "Use when reviewing whether an authorized dataset may enter a nonproduction environment, evaluating residual personal data, pseudonymization, anonymization limits and controlled test access; not generating synthetic fixtures."
---

# Nonproduction Dataset Privacy Gate

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Confirm dataset owner, purpose, provenance, allowed environment/audience and applicable classification/retention policy. Default to invented synthetic fixtures where possible; do not inspect actual personal records unless necessary and explicitly authorized.
2. Review schema/metadata and approved data map for direct identifiers, quasi-identifiers, free text, images, metadata and joinability with other sources. Distinguish pseudonymization from anonymity.
3. Compare alternatives: synthetic generation, minimal subset, aggregation, approved transformation or restricted enclave. Select minimum fields and test fidelity needed; do not claim a transformation guarantees anonymization.
4. Define preflight checks for identifier fields, linkability/rare combinations and hidden payloads using synthetic samples and minimal authorized aggregate evidence. No copying real data, re-identification attempts or external analysis without scope.
5. Verify environment access, no real notifications/payments, purpose-bound retention, deletion and logging safeguards. If owner policy or risk assessment unclear, hold import and route to qualified privacy/security review.
6. Deliver go/hold recommendation, inventory/justification and evidence limitations; actual data transfer or processing requires separate authority.

## Responsibilities
- Junior: inventory schema/classification and fictional checks.
- Mid: compare minimization options and preflight.
- Senior: assess linkage/residual risk and test fidelity.
- Lead: own approved data transfer and privacy decision.
- Reviewer: independently challenge residual identifier/hidden-field and environment scope.

## Standards and limits
NIST SP 800-188 De-Identifying Government Datasets https://csrc.nist.gov/pubs/sp/800/188/final (context-specific techniques, not legal guarantee); NIST Privacy Framework https://www.nist.gov/privacy-framework.
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Fictional clinic test needs age band and appointment status only. Replace direct IDs with generated fixtures, omit exact date, address, notes and phone. Proposed hashed production IDs still potentially linkable, hold pending owner decision.

## Failure cases
Copy masked production backup to development and call anonymous; rare condition plus ZIP and date identifies person; synthetic fixture sends real SMS.

### Reference scope clarification
NIST SP 800-188 is government dataset de-identification guidance and residual risk context, not universal anonymization/legal-compliance certification.

## Review and completion gate
Dataset/source/purpose/field map, synthetic preflight and residual-risk reasoning, environment controls, explicit transfer decision and unresolved policy.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).
