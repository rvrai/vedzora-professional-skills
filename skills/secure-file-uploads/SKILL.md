---
name: secure-file-uploads
description: "Use when validating upload content, MIME or extension checks, file size, archive processing, image/document transformation, quarantine and safe publication."
---

# Secure File Uploads

## Purpose and inputs
Treat every upload and metadata as untrusted; choose allowed content from concrete business use. Prevent storage/publication before validation and authorization.

## Execution
1. Identify allowed file types, size/count/dimension caps and intended rendering/viewing. Reject unnecessary active content and archive types.
2. Validate server-side extension allowlist, declared type, actual bytes/parser and file structure; no single magic byte check proves safety. Generate storage key independently; normalize displayed name safely.
3. Bound processing time, decompression/decoded dimensions and nesting; use maintained parser/transformer with isolation, quarantine or malware scan according to risk. Never execute uploaded content.
4. Store privately pending authorized release; use safe download type/disposition and rendering isolation. Remove metadata only when approved, preserve integrity and lifecycle where required.
5. Test safe synthetic fixtures: valid files, mismatched type/extension, malformed structure, oversized dimensions, rejected category, duplicate/collision name and unauthorized file association; no real harmful payload or exploit.
6. Inspect final storage and visibility; processing failures/quarantine remain inaccessible. Record cleanup and error messaging, and verify exact parser/dependency version.

## Responsibilities
- Junior: build type/size fixtures and capture results.
- Mid: implement validation, generated keys and private quarantine.
- Senior: evaluate parser/resource isolation, polyglot ambiguity and safe rendering.
- Lead: set allowed types, retention and release policy.
- Reviewer: independently verify rejected content not stored publicly or executable.

## Standards and limits
OWASP File Upload Cheat Sheet https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html; ASVS 5.0.0 https://asvs.owasp.org/downloads/. Guidance is risk-based; no detector guarantees malware-free content.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
A fictional profile permits PNG/JPEG. A valid PNG is decoded with limits and saved under generated key; simple text renamed .png is rejected; enormous declared dimensions fail before expensive allocation; pending file cannot be publicly downloaded.

## Failure cases
Extension-only check; trusting browser MIME; transformed file automatically public before validation; unbounded image decode; same display filename overwrites another tenant's object.

## Review and completion gate
Allowed type/cap table, valid and rejected fixture matrix, processor version/limits, authorized/private final visibility and failure quarantine evidence.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).
