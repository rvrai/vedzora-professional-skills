---
name: export-redaction-verification
description: "Use when creating or independently checking a sanitized derivative of authorized PDFs, office files, spreadsheets, CSV/JSON or other structured exports; verify scoped nonrecoverability of removed content without claiming universal anonymity or legal privilege."
---

# Export Redaction Verification

## Purpose and inputs
Inputs: exact authorized source/version, intended recipient and purpose, owner-approved removal categories and allowed content, target format and accessibility/fidelity requirements. Work locally with a versioned derivative; keep the original restricted and unchanged. Use synthetic sentinel values for engineering tests. Never copy sensitive source values into logs, test reports or example files.

## Execution
1. Create an allow/deny field or region map, including data not visible in the ordinary viewer. Confirm whether masking, permanent removal, aggregation or withholding is required; hiding is not redaction. Do not infer legal privilege, retention rules or permission to share.
2. Inventory format-specific disclosure channels. PDFs: text/OCR layers, annotations/forms, image pixels, hyperlinks, metadata, embedded files, object streams and previous incremental revisions. Office files: hidden sheets/rows/columns, shared strings, formulas/cached results, named ranges, pivots/charts, comments/revisions, custom properties and embedded/linked objects. Structured exports: nested fields, identifiers, filenames/headers, sidecars and combinations that can re-identify a person or reveal removed values.
3. Build a new derivative with actual removal or reconstruct from an approved content allowlist. Apply PDF redaction rather than covering text; if rasterizing an authorized region, remove the source text/objects/metadata as well and disclose accessibility loss. For spreadsheets, prefer a clean workbook or limited values-only export when formula dependencies/caches cannot be reliably sanitized; verify allowed calculation semantics. Disable untrusted macros/links and do not send private data to unapproved converters.
4. Test the exact closed-and-reopened derivative in the intended viewer AND an independent format-aware extraction/inspection path. For PDF inspect extractable text, image regions/OCR where applicable, annotations/form fields, attachments, metadata and retained objects/previous versions. For Office formats examine hidden content, formulas/caches/links and package members using safe readers (no macro execution). For structured exports validate schema allowlist and nested records; reconcile approved rows/fields and assess linkage or small-cell inference risks. Raw byte search alone cannot inspect encoded/compressed content; visual absence alone cannot prove removal.
5. Compare retained authorized facts, key counts/totals, legibility, page/row order and required accessible content against independent expected values; document any intentional loss. Test both positive preservation and negative recovery with fictional sentinels. If a required recovery channel cannot be tested with available tools/permissions, mark Not Run and HOLD delivery rather than claiming irreversible removal or anonymity.
6. Produce a sanitized verification receipt: original unchanged hash/reference, exact derivative hash, format/tool/version, checked channels, expected/observed result, coverage and exceptions, recipient scope and release status. Keep sensitive values out of the receipt. Confirm intended recipient sees only the derivative; authorization to actually send/publish is separate.

## Responsibilities
- Junior: inventory visible/hidden channels, fixture sentinels, source and derivative identities.
- Mid: construct bounded derivative and run format-specific visual/extraction/structure checks.
- Senior: evaluate unsupported channels, recovery/linked-data risks and integrity/accessibility tradeoffs; withhold when evidence is insufficient.
- Lead/data owner: approve scope, allowed content, recipient and qualified privacy/legal review if needed; separate release approval.
- Independent reviewer: reproduce extraction and retention checks on exact derivative bytes, confirm original unchanged and challenge residual recovery paths.

## Standards and limits
Adobe Acrobat PDF redaction guidance (product-specific): https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redact.html ; Microsoft Office Document Inspector guidance (product-specific and incomplete for some embedded/cached elements): https://support.microsoft.com/en-us/office/collab-files/remove-hidden-data-and-personal-information-by-inspecting-documents-presentations-or-workbooks ; ECMA-376 Office Open XML format specification: https://ecma-international.org/publications-and-standards/standards/ecma-376/ ; NIST SP 800-188 (government dataset de-identification risk guidance, not a universal anonymity guarantee): https://csrc.nist.gov/pubs/sp/800/188/final ; NIST Privacy Framework: https://www.nist.gov/privacy-framework . Recheck actual installed tool, format and policy. None establishes legal privilege, recipient authorization, permanent media sanitization, complete nonrecoverability or compliance by itself.

## Example
A fictional PDF contains `SYNTH-PDF-HIDDEN-27`; a black overlay makes it visually absent but an authorized text reader still extracts it. A separate reconstructed derivative contains only approved content and sanitized metadata; independent inspection must still check all applicable channels before sharing. A workbook with a hidden sheet or cached formula containing a different synthetic marker fails even if ordinary cell view is clean.

## Failure cases
Reject masking/cropping/hidden rows alone, PDF incremental revisions retaining removed objects, cached/shared-string or embedded data, nested export IDs and contextual re-identification, wrong derivative hash or recipient, and unsupported inspection passed as verified. Never expose real sensitive values when reporting a failing check.

## Review and completion gate
Return a versioned derivative or explicit HOLD, original/derivative identifiers, format-specific channel matrix, evidence of preservation and nonrecoverability within tested scope, unavoidable limitations, independent review and release authority. Use [evaluation fixtures](evals/cases.md). Fixture examples are not execution evidence; distinguish actual checks from Not Run. No paid tool acquisition, external transfer, destructive original edits, or legal claim is authorized by this skill.
