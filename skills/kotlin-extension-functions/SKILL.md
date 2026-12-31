---
name: kotlin-extension-functions
description: "Design or review Kotlin extensions for localized reusable behavior, safe receiver dispatch and call-site readability; not subclass polymorphism."
---

# kotlin extension functions

## Workflow
1. Check standard library and existing project extensions before adding one.
2. Use extension for receiver-oriented behavior available through public contract; use member or injected collaborator for private state or polymorphism.
3. Extensions resolve from compile-time receiver type, not runtime subtype; an applicable member with same signature wins.
4. Avoid broad Any receivers, unclear names, hidden resource/IO effects and import conflicts.
5. Nullable receiver extensions must define null behavior without unsafe casts.
6. Keep visibility narrow initially; verify Java interop and signature clashes if exposed on JVM.

## Decision rules
| Situation | Decision |
|---|---|
| Small receiver-oriented pure operation | Extension may fit |
| Requires polymorphic override | Use member/interface |
| Public member name collision | Rename or use member intentionally |
| Nullable receiver | Specify null result and test |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
Kotlin synthetic: `open class A; class B : A(); fun A.label() = "a"; fun B.label() = "b"; fun labelAsA(v: A) = v.label()`; `labelAsA(B())` returns `a`.

Test direct B().label() returns b; typed A reference returns a. Reject expecting runtime extension dispatch or claiming an extension accesses private class state.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Kotlin extensions (living): https://kotlinlang.org/docs/extensions.html

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.
