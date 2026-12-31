---
name: cloud-network-path-review
description: "Use when designing or debugging cloud application network reachability, segmentation, DNS, routing, private services, egress and TLS boundaries."
---

# Cloud Network Path Review

## Purpose and inputs
Inputs: exact environment/account/region, source and destination services, allowed protocols, traffic direction, name resolution and owner policy.

## Execution
1. Draw expected path: client, DNS, load balancer, subnet/routes, firewall/security policy and backend. Distinguish public edge from private service and administration.
2. Trace expected allowed traffic and return path, TLS hostname/certificate trust and private DNS resolution. Do not broaden security rules or expose internal services just to fix connectivity.
3. Use read-only configuration inspection and authorized synthetic probes limited to intended endpoints. Treat timeout, refused connection, DNS and certificate mismatch as different failure classes.
4. Verify least privilege ingress/egress and tenant/environment separation; plan approved narrow fix with rollback and cost review.
5. Test allowed path and denied unrelated path from actual permitted environment; report incomplete evidence explicitly.

## Responsibilities and review
Senior network engineer reviews routing and exposure; security reviewer checks denied paths; owner approves live configuration changes.

## Example
Public test frontend reaches API through approved gateway while direct database port remains private; DNS failure does not justify opening inbound internet access.

## Failure cases
Positive: authorized frontend path and TLS verify; negative: direct database access denied; wrong environment DNS detects misrouting.

## Official references and constraints
https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.
