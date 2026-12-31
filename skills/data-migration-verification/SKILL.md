---
name: data-migration-verification
description: "Use when independently testing any schema or data migration's preservation, integrity, version compatibility, failure recovery and rollback, rather than authoring a specific database migration."
---

# Data Migration Verification

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Identify source/target versions/schema, approved transformation, invariant, backup/rollback plan and authoritative records. Use exact synthetic representative dataset and never mutate real production for tests.
2. Build fixture matrix for supported starting versions, empty state, long/edge values, foreign keys, duplicates and historical data variants. Establish counts/checksums and independent expected transform.
3. Run actual migration in isolated local equivalent engine/version; inspect table/index/constraint metadata and transformed rows, not only success exit code.
4. Test interrupted migration, replay/idempotence when required, invalid input, cross-version application behavior and rollback/recovery (including no automatic down migration if unsafe).
5. Compare counts, relational integrity, key/value and preserved fields; distinguish intended transform from loss and verify access/privacy controls remain.
6. Report tested source/target paths, engine/build, exact fixtures, unresolved compatibility and owner decision; authorize actual migration separately.

## Responsibilities
- Junior: create versioned fixtures and comparison queries.
- Mid: run actual migration and invariant checks.
- Senior: assess interruption/concurrency and version interoperability.
- Lead: own production migration/rollback approval.
- Reviewer: independently compare source/target rows and negative failure case.

## Standards and limits
SQLite ALTER TABLE https://www.sqlite.org/lang_altertable.html and PRAGMA integrity_check https://www.sqlite.org/pragma.html#pragma_integrity_check for local fixture; PostgreSQL migration applicable docs https://www.postgresql.org/docs/current/ddl-alter.html (match engine version).
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
In-memory synthetic SQLite table has explicit IDs and nullable note; add status default and verify existing note intact, count/IDs unchanged, integrity check ok; invalid migration rolls back scoped test transaction.

## Failure cases
Assert schema version only while data lost; destructive fallback marked pass; run migration on production sample; rollback plan untested.

## Review and completion gate
Version-path matrix, exact actual engine run, independent row comparisons, constraints and failure/rollback results, no real source data.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

A dependency-free local synthetic demo is at [reviewable Python example](examples/test_demo.py.txt). The exact optional standalone demo is available in the full source checkout: run `python tooling/examples/data-migration-verification.py` explicitly after review. The packaged skill contains source text only and does not execute it. It demonstrates this particular invariant only, not a complete compliance test or behavioral evaluation of the skill.
