---
name: event-schema-evolution
description: "Use when evolving versioned event/stream schemas across independent producers and consumers, including schema registry and replay compatibility."
---

# Event Schema Evolution

## Purpose and inputs
Inputs: existing contracts and consumers, compatibility direction, serialization format, evolution policy and retention/replay horizon.

## Execution
1. Inventory active and historical producers/consumers and stored payload versions. Decide backward/forward/full compatibility requirements given rollout order.
2. Prefer additive optional/defaulted fields with preserved meanings; never casually rename, reuse removed field identifiers, narrow enums or change units.
3. Validate candidate writer/reader combinations including old data and new consumers; enforce registry or CI compatibility with correct schema-format rules.
4. Plan staged consumer upgrade, producer rollout, monitoring and deprecation deadline; keep prior readers until retained events no longer require them.
5. Maintain event contract examples, migration and rollback tests. Hold breaking changes until ownership and version migration approved.

## Responsibilities and review
Senior integration owner chooses format policy; independent consumer reviewer tests old/new payload matrix.

## Example
Sample event adds optional currency; older reader continues to parse existing fields while new reader handles absent currency as documented unknown.

## Failure cases
Positive: old/new writer-reader combinations succeed as required; negative: removed required field or reused tag rejected; historical replay retained.

## Official references and constraints
https://protobuf.dev/programming-guides/proto3/#updating
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.
