---
name: backup-restore-drill
description: "Use when designing and testing backups, restoration, disaster recovery, recovery point/time objectives and data consistency."
---

# Backup Restore Drill

## Purpose and inputs
Inputs: approved assets, dependency graph, RPO/RTO, recovery location, encryption/key ownership, backup retention and test authorization.

## Execution
1. Define recovery point/time objectives per service and identify required DB, objects, configuration, secrets references and metadata. Distinguish snapshot, replica and immutable backup.
2. Verify backup integrity, encryption and access, offsite/region and retention requirements. Never treat backup job success alone as recoverability.
3. Plan restore to isolated authorized target with synthetic or redacted dataset. Confirm target identity and cost; do not overwrite production or expose restored private data.
4. Restore dependencies in order, check schema/version, consistency and expected record/object checksums; test application workflows and measure observed recovery latency/gap.
5. Document drill evidence, gaps and rollback/cleanup after owner approval. Rehearse key unavailability and corrupted backup scenarios.

## Responsibilities and review
Disaster recovery owner defines objectives; senior verifies application consistency; independent reviewer checks digest and observed metrics.

## Example
A synthetic database snapshot restored into test environment produces same row/hash counts and functional read/write; missing encryption key fails visibly.

## Failure cases
Positive: isolated restore verified with checksums and workflow; negative: corrupted backup refused; restore target production never selected.

## Official references and constraints
https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.
