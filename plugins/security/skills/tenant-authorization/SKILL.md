---
name: tenant-authorization
description: "Use when enforcing tenant and object-level access, row-level controls, role permissions, admin routes, or resolving IDOR/BOLA and property authorization."
---

# Tenant Authorization

## Purpose and inputs
Define actor, tenant, object, action, trusted identity and policy at the authoritative boundary. Tenant selection is not authentication.

## Execution
1. Enumerate all object access paths, including reads, writes, bulk operations, export, search, nested objects, background jobs and storage references.
2. Map principal's verified membership and allowed action to each object and property; deny by default where policy is missing. Never derive permission solely from request IDs or UI role checks.
3. Enforce owner-side scoped queries and access predicates; use database row-level policies where supported as defense in depth, and test the actual deployed application role including bypass privileges and pooled connection context.
4. Scope admin functions explicitly; separate role from tenant context and require policy for cross-tenant support. For privileged support, bound duration and audit actor, reason and affected scope.
5. Validate both list and direct object lookups, owner mismatch, different-tenant object, prohibited field write, guessed ID, stale membership, and scoped administrative action with synthetic accounts.
6. Inspect actual persisted state and returned fields after forbidden actions; reject completion if data appears or illicit mutation occurs.

## Responsibilities
- Junior: build fixture users/objects and permission matrix.
- Mid: implement scoped queries and server guards.
- Senior: check pooled DB isolation, elevated roles and alternate access paths.
- Lead: own authorization policy/exception and review tenant migration.
- Reviewer: run independent cross-tenant negative matrix using real authorized test role.

## Standards and limits
OWASP API Security Top 10 2023 API1 BOLA/API3 property-level/API5 function-level https://api-security.owasp.org/editions/2023/en/0x11-t10/ (awareness). PostgreSQL row security https://www.postgresql.org/docs/current/ddl-rowsecurity.html (verify exact engine version and table owner/bypass semantics). ASVS 5.0.0 https://asvs.owasp.org/downloads/.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
Two synthetic organizations have invoices with the same visible label. User A can retrieve A's invoice; requesting B's identifier or attempting a forbidden property update is denied with no data or mutation. Admin list permission is tested independently.

## Failure cases
Hiding admin navigation is not enforcement; client-supplied organization ID overrides trusted membership; privileged table owner bypasses RLS. Test direct API and actual DB application role instead of only screen behavior.

## Review and completion gate
Actor/action/object/property matrix; scoped server implementation and DB role evidence; allowed and denied tests, actual stored/returned checks, explicit policy exceptions and untested paths.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).
