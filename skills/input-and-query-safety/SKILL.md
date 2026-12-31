---
name: input-and-query-safety
description: "Use when implementing or reviewing untrusted input validation, contextual encoding, sanitization, database query safety, parameterized queries or mass assignment prevention."
---

# Input And Query Safety

## Purpose and inputs
Validation, output encoding and authorization solve different problems. Never trust frontend validation or interpolate untrusted input into executable syntax.

## Execution
1. Enumerate data inputs (body, query, path, form, headers, imported data, file metadata, callbacks) and destination sinks (database, HTML, attributes, URL, templates, logs).
2. Define server-side schema, allowed types/ranges, lengths, enum choices, business constraints and writable fields. Normalize only documented unambiguous forms; reject conflicting keys and unsupported formats.
3. Use parameterized driver operations for values. For non-bindable identifiers/order choices map to fixed trusted options rather than concatenating free text; ensure database privilege is minimal.
4. Use context-appropriate output encoding via framework defaults; for deliberately allowed rich text apply maintained allowlist sanitizer and verify safe render. Avoid reusing HTML escaping for SQL or URL contexts.
5. Test benign edge cases, wrong types, overlong fields, unknown properties, special characters, encoding round trips and safe rejection with synthetic records. Assert rejected input cannot alter query scope or stored state.
6. Review data flow at each sink and errors. Preserve legitimate punctuation and international names; avoid logging raw secrets/input in diagnostics.

## Responsibilities
- Junior: enumerate schemas and edge fixtures.
- Mid: implement validation, bindings and contextual output.
- Senior: trace multi-stage transformations and privilege boundaries.
- Lead: set shared input contracts and safe logging decisions.
- Reviewer: independently confirm negative fixtures and parameterized implementation at actual sinks.

## Standards and limits
ASVS 5.0.0 https://asvs.owasp.org/downloads/ for validation/encoding and injection requirements. OWASP SQL Injection Prevention https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html; Input Validation https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html (practitioner guidance, not blanket certification).
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
Synthetic search for a business called O'Connor returns the intended result using a bound parameter; invalid sort choice is rejected or mapped to a documented default; rendering a text note preserves punctuation without interpreting markup.

## Failure cases
Client limits price but backend accepts any amount; database table name built directly from request; escaping applied for wrong rendering context; extra write field changes role despite normal form not showing it.

## Review and completion gate
Input/sink inventory, schemas and query binding evidence, correct authorization for writes, positive edge and denied tests with returned/persisted checks and correct context encoding.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).
