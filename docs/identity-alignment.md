# AI Agent Framework identity-alignment adapter

Status: **initial domain contract; offline/read-only**. Coordinated by [FSA #1660](https://github.com/Interested-Deving-1896/fork-sync-all/issues/1660).

## Purpose

Define how agent-framework entities participate in cross-project identity alignment without treating display names, model aliases or runtime labels as immutable identifiers. The framework remains the domain owner for its own agent and skill semantics; the shared alignment envelope is an interchange format, not a replacement registry.

## Identity domains

| Domain | Preferred identity evidence | Keep distinct from |
|---|---|---|
| Agent | Framework-issued stable ID, exact source revision and manifest digest | Agent name or persona |
| Runtime | Runtime authority, immutable runtime/build ID and versioned contract | Runtime label or deployment URL |
| Skill | Skill contract ID, content digest, declared inputs/outputs and provenance | Folder name or prompt title |
| Model | Provider-native model ID, provider namespace and snapshot/revision when exposed | Model alias or marketing name |
| Tool | Tool contract ID, schema digest, implementation revision and authority | Tool display name |
| Resource/memory | Resource authority and opaque stable ID, subject to privacy policy | User-identifying content or secret values |
| Execution artifact | Artifact digest, format, producing agent/runtime revisions and input manifest digest | Job label or output filename |

## Alignment rules

- Preserve the authority that issues each native ID; do not mint a replacement global ID where a source authority exists.
- Use explicit typed mappings for framework agent/skill IDs to UAAPI capability IDs.
- Treat prompts, memory content, user data and secrets as payloads, not identity evidence; never copy sensitive payloads into alignment reports.
- Bind execution artifacts to exact agent, runtime, tool and model revisions when available.
- A model alias, runtime tag or tool name is a locator unless its authority explicitly guarantees immutability.
- Missing or contradictory evidence produces needs-review or conflicting, never a guessed alignment.

## Offline acceptance fixtures

Cover agent rename with stable ID, duplicated agent names, skill content revision, model alias retargeting, tool schema drift, runtime tag movement, missing native model ID, resource privacy redaction and artifact provenance gaps.

No agents are launched, tools invoked, memory is read, models are called, or runtime resources are changed by this contract.
