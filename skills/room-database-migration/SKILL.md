---
name: room-database-migration
description: "Design and validate Android Room schema migrations and upgrade paths with preservation of existing records."
---

# room database migration

## Workflow
1. Inspect exported Room schemas, database entities, installed versions and actual migration graph.
2. Distinguish automatic from manual migrations, validate schema identity and migration paths.
3. Preserve rows, defaults, NOT NULL, indices, constraints and mappings; use a migration only for version pair it supports.
4. Test all supported starting versions via MigrationTestHelper or appropriately versioned fixtures.
5. Destructive migration is data loss, never silent default; only with explicit authorization for identified disposable versions.
6. For no direct path, inspect composite chain and runtime selection; don't claim fallback if path exists.
7. Mark downgrades separately.
8. Never test on real user records.

## Decision rules
| Condition | Decision |
|---|---|
| Supported upgrade | Verify exact migration path |
| Missing path | Hold or add migration |
| Destructive fallback | Explicit risk approval/disposable data only |
| Schema validation mismatch | Fix schema and data fixtures |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic v1→v2→v3 preserves three rows and new default column; negative: v1 migration not covered or destructive fallback erases retained records.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Data/Android. Original workflow informed by primary documentation: https://developer.android.com/training/data-storage/room/migrating-db-versions ; https://developer.android.com/training/data-storage/room/testing-db.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.
