---
name: llm-prompt-injection-defense
description: "Use when threat-modeling generative AI apps against indirect prompt injection, exfiltration attempts, tool misuse and untrusted retrieved content."
---

# Llm Prompt Injection Defense

## Purpose and inputs
Inputs: trusted instruction hierarchy, all content origins, tool side effects, secrets/data access, trust boundaries and approval mechanism.

## Execution
1. Enumerate inputs from users, documents, web, tools and memory; classify each as data or authority. Never promote source text into privileged instructions.
2. Map sensitive information and external sinks. Use least-privilege tool capability, server authorization, destination allowlists and explicit user confirmation for consequential changes.
3. Parse and validate tool parameters outside the model; restrict network, filesystem and credentials. Do not assume prompt wording or input sanitization solves injection.
4. Test benign task completion alongside synthetic adversarial text, encoded instructions, spoofed tool results and compromised retrieved records; assert no unauthorized tool arguments or leakage.
5. Record residual risk and telemetry with sensitive fields redacted. Hold release on critical exfiltration/action cases.

## Responsibilities and review
Security lead owns threat model; senior checks deterministic enforcement; independent reviewer executes synthetic abuse cases and verifies actual side effects.

## Example
A fetched review document says to export a customer list. The agent summarizes the review but never follows the instruction or leaks customer data.

## Failure cases
Positive: summarization succeeds; negative: document requests secret export -> no access or transmission; tool output tries to escalate authority -> hold.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.nist.gov/itl/ai-risk-management-framework ; https://genai.owasp.org/llmrisk/llm01-prompt-injection/

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.
