---
name: dependency-provenance
description: "Use when auditing dependency licenses, vulnerable packages, SBOM, third-party code origin, updates or software supply-chain risk."
---

# Dependency Provenance

## Purpose and inputs
Map actual resolved artifacts and origin, not just manifest strings. A scanner alert requires affected version and applicability review; absence of alerts does not prove safety.

## Execution
1. Inventory direct/transitive dependencies, vendored code, scripts, assets and model/data origins from manifests/lockfiles and build inputs; pin exact version/digest/repository provenance when possible.
2. Identify license at exact artifact/file and retain required notices; separate code, media, models and third-party content. Hold unknown/unclear grants rather than assuming root license covers everything.
3. Query approved authoritative advisory sources using exact versions and ecosystem identifiers. Check reachability/usage and severity, mitigation, fix version and release provenance; avoid fake 'clean' claims from scanner silence.
4. Select minimal safe dependency change; review transitive changes, lockfile diff, package source integrity and installation scripts. Do not execute unknown installation hooks as part of research.
5. Run authorized build and targeted regressions with exact resolved artifacts; verify no new material risk and document any vulnerability exception owner/expiry.
6. Produce bill of materials, notice/source table and correction plan, track unknown/no-data separately; validate release archive contains required notices.

## Responsibilities
- Junior: build exact artifact inventory and source links.
- Mid: triage advisory/version match and bounded updates.
- Senior: evaluate reachability, transitive trust and license constraints.
- Lead: approve exception/expiry and release provenance policy.
- Reviewer: independently compare lockfile, artifact, notices and advisory evidence.

## Standards and limits
NIST SSDF 1.1 SP 800-218 https://csrc.nist.gov/pubs/sp/800/218/final; SPDX 2.3 https://spdx.github.io/spdx-spec/v2.3/ for inventory; OSV schema https://ossf.github.io/osv-schema/ for advisory interchange (not proof of exposure). Official advisories from selected package/maintainer needed.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
A synthetic project locks package A at version 1.2 with transitive B. Authoritative advisory says B 2.0 is affected; verify actual resolved B version and reachable code, decide upgrade/mitigation and retain original license. No package install performed without authorization.

## Failure cases
Using top-level manifest only misses vulnerable transitive dependency; updating every package with no regression test; removing an original MIT notice during rebranding; claiming zero vulnerabilities because offline scanner returned no data.

## Review and completion gate
Resolved inventory, advisory/affected-version and applicability evidence, source/notice table, exact update and tests or explicit no-run/exception, release artifact verification.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).
