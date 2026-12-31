---
name: bounded-parser-fuzz-testing
description: "Use when assessing parser resilience with bounded randomly varied benign synthetic inputs in an isolated local test process; never for real target probing or exploit development."
---

# Bounded Parser Fuzz Testing

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Define parser, trusted documented format and safe resource limits: max input bytes, count, time and memory. Use only authorized local code, no network or live service.
2. Generate benign structured cases and small malformed variations that exercise type/length/encoding/terminator boundaries without malicious execution or sensitive content.
3. Assert documented valid parse, safe rejection and no unintended mutation or uncaught unexpected error. Bound recursion/iteration and capture reproducible seed and failing sample safely.
4. Distinguish expected parser exceptions from crash, hang or resource violation. Minimize synthetic failing input, stop if test environment shows unsafe behavior.
5. Fix validation or error handling based on root cause; re-run exact corpus, add regression case and valid-format controls.
6. Report actual seed/corpus, bounds, outcomes, limits and no exploitation claim. Never publish exploit payloads or probe external systems.

## Responsibilities
- Junior: construct bounded synthetic corpus and expected exceptions.
- Mid: implement repeatable isolated harness and regression.
- Senior: assess resource bounds and parser behavior.
- Lead: authorize target/scope and stop conditions.
- Reviewer: verify benign inputs, isolation and reproduced failure.

## Standards and limits
Python standard library Unicode/JSON docs https://docs.python.org/3/library/json.html and https://docs.python.org/3/library/codecs.html for example parser; LLVM libFuzzer docs https://llvm.org/docs/LibFuzzer.html for authorized local code only, not necessary for basic fixture.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic CSV numeric field parser accepts bounded decimal integers and rejects empty/extra-delimiter/non-ASCII/oversize inputs with controlled error; 200 seeded harmless inputs use strict 24-byte cap.

## Failure cases
Harness sends randomized requests to public API; interprets expected ValueError as vulnerability; unbounded random allocation freezes shared system.

## Review and completion gate
Local synthetic-only target, explicit input/time bounds, seed/count, valid and invalid controls, exact regression evidence, no unsafe target access.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

A dependency-free local synthetic demo is at [reviewable Python example](examples/test_demo.py.txt). The exact optional standalone demo is available in the full source checkout: run `python tooling/examples/bounded-parser-fuzz-testing.py` explicitly after review. The packaged skill contains source text only and does not execute it. It demonstrates this particular invariant only, not a complete compliance test or behavioral evaluation of the skill.
