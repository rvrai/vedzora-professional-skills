---
name: solid-and-composition
description: "Apply SOLID and composition to a concrete object-oriented design concern; not automatic interface proliferation or a full architecture review."
---

# solid and composition

## Workflow
1. Identify responsibilities and reasons for change; SRP means one coherent responsibility, not one method.
2. OCP means extension along demonstrated variation points, not freezing code.
3. LSP is behavioral substitutability: subtype must honor preconditions, postconditions, invariants and failure contract.
4. ISP means clients consume only needed operations.
5. DIP means high-level policy depends on stable abstractions it controls, details implement or are injected; not simply use of a DI framework.
6. Choose composition/delegation when behavior varies independently; prefer concrete implementation for stable single-policy code.
7. Verify contract against all implementations and remove unnecessary inheritance.

## Decision rules
| Situation | Decision |
|---|---|
| One stable behavior | Concrete class/function |
| Independent variation | Compose a policy object or function |
| Subclass violates contract | Avoid subtype; separate capabilities |
| Clients forced to implement irrelevant members | Split focused interfaces |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
Java: `interface PriceRule { int apply(int cents); }` then `record Quote(PriceRule rule) { int total(int cents) { return rule.apply(cents); } }` demonstrates injected behavior, not a universal rule.

Synthetic identity rule preserves nonnegative cents; discount rule must honor documented output range; reject a subclass that throws for valid inputs accepted by base.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Java SE 21 JLS classes/overriding: https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html ; definitions above are original design guidance, not language requirements.

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.
