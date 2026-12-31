# Third-party material

Only the unmodified Agent Plugins v1.0.0 JSON schema is vendored here.
Source: https://agent-plugins.org/schemas/1.0.0/plugin.schema.json
Canonical repository: https://github.com/agentplugins/agent-plugins-spec/blob/main/schemas/1.0.0/plugin.schema.json
License: Apache-2.0, per https://github.com/agentplugins/agent-plugins-spec/blob/main/LICENSE.md.
SHA-256: 0a4aad95ce337878ad38802ebf0daa3fde76abe3f65400c86bcbb1ec0b3ab883
The full Apache License 2.0 is supplied in LICENSE-AGENT-PLUGINS-SCHEMA.txt. This schema is not covered by the project's own license.

Python package dependencies are not vendored: jsonschema 4.26.0 and PyYAML 6.0.3. The tooling uses them for offline standards-schema validation and safe YAML frontmatter parsing; it performs no dependency installation and no network requests.
