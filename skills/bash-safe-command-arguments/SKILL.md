---
name: bash-safe-command-arguments
description: "Write Bash automation with safe quoting, explicit exit semantics and bounded destructive actions."
---

# bash safe command arguments

## Workflow
1. Check shell dialect, target tooling and working directory.
2. Use arrays for argument lists and quote expansions, `--` where utility supports it; never build command strings with eval from raw values.
3. Set appropriate error policy, understand set -e conditional exceptions and pipeline status, check important exits explicitly; use pipefail where intended.
4. Use mktemp/trap for authorized temp data and verify path before deletion; avoid globbing arbitrary paths and cat secrets.
5. Provide dry-run or non-mutating preview for risky actions.
6. Tests include spaces, glob characters, empty/missing args and deliberate command failure.

## Decision rules
| Condition | Decision |
|---|---|
| User-supplied arg | Quote as distinct element |
| Pipeline | Check each necessary status |
| Destructive path | Resolve scope and authorization |
| Shell portability required | Use compatible POSIX syntax or specify Bash |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`args=("a b" "*.txt"); printf '<%s>\n' "${args[@]}"` prints two literal args.

Test space and glob literals, pipefail returns failure for false|true. Reject eval and unquoted $path in rm.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Shell: GNU Bash Reference Manual: https://www.gnu.org/software/bash/manual/bash.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.
