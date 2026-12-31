---
name: react-controlled-form-implementation
description: "Implement robust React form fields and submission boundaries with accessible labels, validation, pending/error handling; not generic visual form design."
---

# react controlled form implementation

## Workflow
1. Read existing form library and React version.
2. Choose controlled or uncontrolled fields and preserve that model throughout lifecycle; for controlled inputs provide corresponding onChange, consistent string/boolean initial values, and stable identifiers.
3. Associate labels and error messages, retain keyboard submission and native form semantics; use field-level and form-level errors as appropriate.
4. Validate on client for feedback and server for trust, don't duplicate incompatible rules.
5. Prevent duplicate intent while pending but preserve cancellation/retry; avoid clearing entered data until success.
6. Test typing, keyboard, invalid response, error recovery and duplicate click using synthetic fixtures; no production submit.

## Decision rules
| Condition | Decision |
|---|---|
| Controlled text | Value and onChange with non-null string |
| Server rejects | Show error and preserve input |
| Pending | Disable duplicate or idempotent submit per contract |
| Missing accessible name | Add semantic label |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`<label htmlFor="title">Title</label><input id="title" value={title} onChange={e=>setTitle(e.target.value)} />` requires title state initialized to ''.

Test keyboard input remains editable, error linked, retry preserves data; reject controlled input with no onChange or inaccessible placeholder-only label.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
React: React input reference: https://react.dev/reference/react-dom/components/input

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.
