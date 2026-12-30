# Open-source patches · 30 December 2026

Each patch contains a single commit and regression tests. The linked base is the revision used to check that the patch reproduces the reviewed source tree.

| Project | Change | Tested base | Files |
| --- | --- | --- | --- |
| [Lancet](https://github.com/duke-git/lancet) | Reject numeric JSON keys outside the destination type's range before they overwrite a different key. | [`rc` · b4a70ea](https://github.com/duke-git/lancet/commit/b4a70eaceaa98b541965c91bf56a083939879f44) | [Patch](lancet/fix.patch) · [PR text](lancet/pr.md) |
| [MCP Go](https://github.com/mark3labs/mcp-go) | Drop stale error data when decoding consecutive JSON-RPC responses into one value. | [`main` · 34f979a](https://github.com/mark3labs/mcp-go/commit/34f979a6387b73f784eea78f6263657f987b44c6) | [Patch](mcp-go/fix.patch) · [PR text](mcp-go/pr.md) |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent/issues/179486) | Avoid a repeated profile scan during plugin updates while preserving the activation prompt. | [`main` · 8cac28c](https://github.com/NousResearch/hermes-agent/commit/8cac28c5fa986b58b5e363ead4d3191d8eb16c9a) | [Patch](hermes-agent/fix.patch) · [PR text](hermes-agent/pr.md) |

## Proposed PR titles

- **Lancet** — `fix(package): [maputil] reject overflowing OrderedMap JSON keys`
- **MCP Go** — `fix(mcp): clear stale data when decoding a new JSON-RPC error`
- **Hermes Agent** — `perf(plugins): avoid a second staged selection scan during updates`

## Review a change

[Compare the Lancet branch against rc](https://github.com/duke-git/lancet/compare/rc...lee3Q:lancet:fix/ordered-map-json-key-overflow). For a local review of any patch, start a new branch at the linked base in the corresponding upstream checkout and use `git am /path/to/fix.patch`. The PR text records the observed behavior and checks.

Each directory includes the upstream license. These are proposed changes. Check current upstream activity before submitting.
