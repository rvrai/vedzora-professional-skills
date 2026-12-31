---
name: object-retention-and-lifecycle
description: "Use when defining object-storage lifecycle, versioning, retention, legal holds, tiering, deletion risk and restoration; not basic private-bucket access setup."
---

# Object Retention And Lifecycle

## Purpose and inputs
Inputs: object classification, authorized retention policy, version history, recovery objectives, region and storage cost constraints.

## Execution
1. Inventory object classes, owners, lifecycle state, data rights and required retention. Confirm legal/contract policy with owner; never invent retention or toggle holds.
2. Design transition and deletion rules separately for current versions, noncurrent versions, delete markers and incomplete multipart uploads where supported. Review version/lock semantics.
3. Assess retrieval delay/charges, restoration workflow, replication and encryption/key availability. Use cost estimates without paid resources or automatic migration.
4. Preview rules and synthetic test bucket/object fixtures, including held objects and old/new versions. Treat deletion as consequential: require exact scoped approval before applying rules.
5. Document monitoring, rollback limitations and sampled restore evidence. Expiry is not backup.

## Responsibilities and review
Storage owner approves policy and affected objects; senior checks lifecycle rules; compliance reviewer verifies hold and restore constraints.

## Example
A sample export may transition storage class after approved age but immutable hold prevents deletion. Noncurrent versions follow separately approved rule.

## Failure cases
Positive: eligible sample transitions; negative: held object not deleted; restore success checked with digest rather than object existence.

## Official references and constraints
https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.
