# Vedzora Professional Skills: offline release tooling

Status: synthetic fixtures and static packaging validated; actual native Codex installation is recorded separately per release. Model invocation and public directory listing are not verified.

## Run

Requires Python 3.12, preinstalled jsonschema 4.26.0 and PyYAML 6.0.3 (see requirements.txt). Runtime is offline; no model calls, no plugin installation, no dependency installation.
From repository root, substitute the actual source and an unused sibling destination:

```sh
python -B tooling/pack.py --root . validate
python -B tooling/pack.py --root "$PWD" build --out "$(dirname "$PWD")/vedzora-release-0.2.0"
python -B -m unittest discover -s tooling -p 'test_*.py' -v
```

Required input structure:
- LICENSE (author-approved project license)
- skills/<id>/SKILL.md (native Agent Skills frontmatter)
- catalog/bundles.json, schema example below

```json
{
  "name": "vedzora-professional-skills",
  "version": "0.1.0",
  "description": "Original professional agent workflows",
  "author": "Vedzora",
  "license": "MIT",
  "repository": "https://github.com/OWNER/REPO",
  "bundles": [
    {"id":"engineering","description":"Engineering workflows","skills":["code-review"]}
  ]
}
```

Each card must match its directory, use lower kebab-case, and have nonempty name, description and body. Optional license, compatibility, and string metadata are supported. Baseline supports markdown, plaintext, JSON, YAML, CSV and selected raster images in references/examples/assets/evals; executable scripts, HTML/SVG, archives, binary executables, keys, symlinks, hardlinks, hidden paths, and hooks are refused. Review skill content manually for sensitive data, attribution and prompt injection; regex checks catch only selected secret signatures.

## Release output

The fresh output contains tree/ with canonical skills, the generated bundles and catalogs, and archives/ containing a full source-only ZIP and individual bundle ZIPs, plus SHA256SUMS. GitHub catalog paths are relative to the generated tree root. Publish that tree as the repository root (or copy generated paths into canonical checkout after independent diff review); do not publish tooling caches or test directories.

Agent Plugins 1.0.0 root manifests are validated against the pinned official schema. Legacy manifest and catalog shapes follow linked official docs; they are not a substitute for native client validation. Package content and all checksum-listed files remain exact; ZIP uses stored compression with sorted paths, fixed timestamps and normalized modes. SHA256 verifies bytes, not author identity. No GPG/Sigstore signing or public directory submission has occurred.

## Selective installation

Dry-run is the default, and exactly selected skill IDs are required:

```sh
python -B tooling/pack.py --root . install --project /path/to/existing/project --target codex --skill code-review
```

Add --apply only after reviewing the printed paths. Installation uses explicit existing project folders, not home/system directories, refuses overwrite, symlink/path escapes, and unknown targets. Source and target must be separate. It will not run any skill, scripts, network requests or provider commands. Assumes an owner-controlled project without simultaneous hostile file changes. No uninstall command is supplied: remove only the exact files you selected after comparing SHA256 and confirming there are no owner edits. Native clients and their user settings have not been modified.

## Native installation guide (documentation-verified, not runtime-tested)

- Claude Code: register the repository with `claude plugin marketplace add OWNER/REPO`; then `claude plugin install BUNDLE@MARKET`. Native validation: `claude plugin validate ./plugins/BUNDLE`. Public Anthropic directory submission is separate from GitHub marketplace.
- Codex: `codex plugin marketplace add OWNER/REPO --ref vVERSION`; select custom source and install selected bundle in supported client. Universal public directory requires owner verification/review.
- Cursor: import repository marketplace or selected plugin via supported plugin UI; legacy adapter is provided. Confirm current client version and installed skill discovery. Curated marketplace admission is separate.
- Gemini CLI: `gemini extensions link ./plugins/BUNDLE` for selected local bundle. Full repository extension can be installed explicitly but is not the recommended default. Gemini CLI migration/transition and account access may limit native testing.
- GitHub Copilot CLI: `copilot plugin marketplace add OWNER/REPO`; `copilot plugin install BUNDLE@MARKET`. GitHub-based marketplace is not a listing approval.
- VS Code with Copilot: use Chat customization plugin/marketplace UI or native project skills. Not a VSIX extension.
- Antigravity: `agy plugin validate --strict` then select/install the explicit bundle using the supported plugin UI/CLI. Public partner directory review is separate.
- Kiro, OpenCode, Autohand: use selected project skill-path copy or native importer, not fictitious plugins.
- Orca: use its underlying provider or native Agent Skills import UI; T3 Code: use the underlying provider.
- Capy: Settings > plugins > add GitHub plugin bundle, or project skill folders.

Per-platform official documentation and claim boundaries are generated in COMPATIBILITY.md. Native install evidence requires actual version/client, benign selected-skill invocation, unmatched-task negative and permission-gate test; never mark a marketplace listed without independent listing evidence.

Schema source and licensing: see THIRD_PARTY.md. 

Optional original `tooling/examples/` scripts are source-only, independently reviewed synthetic demonstrations, not installed skills. Scripts using reportlab, pypdf, openpyxl, PyMuPDF, python-docx or jsonschema require the corresponding already-authorized local dependencies; their licenses apply separately, no dependency code bundled or installed automatically.
