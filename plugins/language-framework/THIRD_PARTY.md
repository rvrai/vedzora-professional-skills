# Third-party notices

Offline packaging uses the Agent Plugins 1.0.0 schema distributed under Apache
2.0. See the tooling provenance and full permission text in the source repository:
https://github.com/rvrai/vedzora-professional-skills/tree/main/tooling .
The schema is a build-time dependency; plugin distributions do not vendor it. No other upstream skill
text or executables are included as licensed adaptations. Independent
references are listed in individual cards and PROVENANCE.md.

## Scope of the original source and distribution

| Material | License / distribution boundary |
| --- | --- |
| Original Vedzora source and skill cards | MIT; preserve the copyright and permission notice in [LICENSE](LICENSE). |
| Unmodified Agent Plugins 1.0.0 JSON schema | Apache-2.0; vendored in [tooling/plugin.schema.json](tooling/plugin.schema.json) for build-time validation only; not vendored in plugin distributions. Exact provenance and hash: [tooling/THIRD_PARTY.md](tooling/THIRD_PARTY.md); full license: [tooling/LICENSE-AGENT-PLUGINS-SCHEMA.txt](tooling/LICENSE-AGENT-PLUGINS-SCHEMA.txt). |
| Python tooling dependencies | Installed separately; see [tooling/requirements.txt](tooling/requirements.txt). Their own license terms apply; their code is not bundled. |
| Benchmark metadata / references | See [PROVENANCE.md](PROVENANCE.md) and [coverage inventory](docs/coverage/README.md). No license grant for referenced material is made here. The 69 separate license-adaptation flags are not included as licensed adaptations; the metadata flags are retained for audit. |

The original MIT license and third-party permission texts are unchanged. Release-artifact content review, history/secret scanning, native runtime invocation and marketplace approval are separate checks; this notice is not a rights, security, compatibility or behavior certification.
