# Vedzora Professional Skills

Original, selective agent skills for professional design, engineering, security,
research and product delivery. This is a source-only library: skills describe
bounded workflows and evidence gates; they do not install tools, send messages,
change systems or grant permission by themselves.

## Skills and studios

246 distinct authored workflows in 13 selective bundles: visual design (15), design engineering (13), code craft (12), security (15), product/professional (18), platform engineering (24), agent/data (23), creative/media (21), business/operations (31), language/framework (22), backend/cloud (28), visual depth (6), and quality/delivery (18). Advanced UI craft includes eight additional reference modules with practical CSS/pseudocode and browser acceptance criteria.

This is an experimental A–Z professional baseline, not a drop-in clone of every benchmark skill. The original catalog inventory and per-source coverage audit preserve what is implemented, related, unreviewed, rights-held or safety-held.

## Start here

Choose a specific task from [the searchable skill index](https://github.com/rvrai/vedzora-professional-skills/blob/main/docs/SKILL_INDEX.md) or [the bundle catalog](catalog/bundles.json). Each
skill includes a task description, an operating workflow, decision criteria,
references and review or evaluation fixtures. Install only the skills needed
for your project. Read [the professional review guide](https://github.com/rvrai/vedzora-professional-skills/blob/main/docs/PROFESSIONAL_REVIEW.md). See [the offline tooling guide](https://github.com/rvrai/vedzora-professional-skills/blob/main/tooling/README.md).

## Install selectively

After cloning this repository, a local Codex marketplace can be added without
changing the source checkout:

```sh
codex plugin marketplace add ./vedzora-professional-skills
codex plugin add visual-design@vedzora-professional-skills
```

Claude Code, Cursor, VS Code/Copilot, Gemini CLI, Antigravity and other clients use
their current native or provider-specific mechanisms. See [COMPATIBILITY.md](COMPATIBILITY.md).
For a project-local skills copy, review the dry-run path first:

```sh
python tooling/pack.py --root . install --project /path/to/project --target codex --skill code-review
```

Add `--apply` only if the selected destination is correct. Existing paths are not
overwritten. No hidden installation hooks or remote model calls are performed.

## Bring your own model (BYOM)

This is a source-only skill library, not a model provider or inference service.
The host client chooses and runs the model. Use your existing host account or,
where your chosen client supports it, select your own approved API provider or
local model. The library does not collect credentials, run inference or proxy
requests.

1. Install only the skills you need using the host-specific procedure in
   [COMPATIBILITY.md](COMPATIBILITY.md).
2. Configure the model and any required credentials through the host's official
   account, secure user-level settings or supported local model settings.
   Never put API keys or tokens into chat prompts, SKILL.md, repository files,
   shared project settings, generated archives or logs.
3. Confirm the host's supported models, permissions, privacy and billing terms.
   Start with a harmless synthetic task and verify skill discovery and output
   before using sensitive data or relying on the result.

Examples of host configuration are available in the
[Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference),
[Claude Code setup guide](https://code.claude.com/docs/en/setup),
[VS Code/Copilot model providers guide](https://code.visualstudio.com/docs/agent-customization/model-providers),
and [OpenCode model guide](https://opencode.ai/docs/models).

Model-independent instructions do not mean every model, protocol, runtime,
host feature, permission or tool is compatible. A host without a suitable
BYOM option is limited to its documented model choices. Model invocation and
BYOM interoperability have not been verified for this release; the skills
do not override host policies or imply free inference.

## What counts as verified?

Static package validation and deterministic archives are different from native
client skill discovery, model behavior, or marketplace approval. Use positive
and negative fixtures on harmless synthetic tasks; record the exact client and
version. Never claim a test was run simply because a fixture exists. This
library is experimental, not a compliance certification.

For v0.2.0, native codex-cli 0.172.0-alpha.2 installed all 13 local marketplace bundles (246 exact skill cards); a nonexistent bundle was rejected. Version 0.1.0 also verified all 11 supported project-copy paths and both provider-only denials. The 28 new skills include cloud and data governance, schema modeling, discovery, commerce, document and calendar workflows. The two overlapping redaction drafts were consolidated into one card. No model invocation was run. See the release-specific verification records. Model invocation and wider native platform installation are intentionally separate claims. No public directory listing or provider endorsement is claimed.

The v0.1.0 independent baseline [coverage audit](https://github.com/rvrai/vedzora-professional-skills/tree/main/docs/coverage-audit) links all 4,595 pinned records: 79 metadata-title candidate mappings, 3,807 family-related records, 551 unreviewed and 158 safety-held; 69 separate license-adaptation flags. These are not verified source-equivalent workflows. The pinned benchmark catalogs have thousands of source records. The inventory
in [docs/coverage](https://github.com/rvrai/vedzora-professional-skills/blob/main/docs/coverage/README.md) is a research and backlog index,
not a claim that every referenced workflow is implemented or semantically
identical. Independent coverage expands only when a distinct task has an
operational workflow and review evidence.

## License and sources

Original Vedzora software and skill cards are MIT licensed. Third-party
schemas and notices retain their original licenses. Links to standards,
documentation and galleries are references, not redistribution or endorsement.
See [PROVENANCE.md](PROVENANCE.md) and [THIRD_PARTY.md](THIRD_PARTY.md).

## Help Us Build New

If this work helps you and you'd like to buy us a coffee, voluntary support is
welcome; the project remains free. Indian supporters can scan the verified UPI
QR on [our support page](https://vedzora.com/#support) and confirm the recipient
before choosing any amount. International payments are not configured.

<img src="https://vedzora.com/assets/upi-support.png" width="180" height="180" alt="UPI support QR, verify recipient before paying">
