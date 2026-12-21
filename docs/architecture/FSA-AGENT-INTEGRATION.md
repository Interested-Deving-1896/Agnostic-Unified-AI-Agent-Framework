# FSA AI-agent capability integration architecture

## Decision

Integrate FSA's evolving AI-agent ecosystem into the framework through a dedicated, optional FSA adapter and a provenance-preserving capability catalog. Keep the framework's generic core independent of FSA-specific execution and mutation authorities.

## Source domains to consume

The current search-derived inventory in `integrations/fsa/catalog.json` contains 53 source PR records: 41 open/unmerged proposals and 12 selected merged foundations. It groups FSA work into:

- agent/provider profiles and harness/runner profiles;
- chainloading, delegation planning, and mock-only runtime;
- agent skills and agent/tool interoperability;
- provider-specific adapters (including Devin);
- prompt, context-continuity, inference, and host/device discovery;
- workspaces, preflight, loop detection, focus, and agent accountability;
- access-tier and recommendation contracts;
- runner lifecycle, workflow bindings, workflow inventory, and pipeline evidence;
- identity, credential, and provider-transport security.

This is a search-derived inventory, not a claim that every relevant FSA issue, commit, workflow, or PR has been enumerated. Merged source PRs have immutable merge-commit references; open proposals remain unpinned. All entries are reference-only until the FSA canonical registry and workflow bindings are reconciled. FSA's canonical registry and workflow-binding contract must become the authoritative discovery sources when their reviewed implementations are available.

## Dependency direction

```text
BDFS Blended Namespace
          |
          v
Agnostic-Unified-AI-Agent-Framework
          |
          +---- optional FSA discovery / contract adapter
          |             |
          |             v
          |      FSA engine registry + workflow bindings
          |             |
          |             v
          |      FSA runners / platform adapters / #1011
          |
          v
FSA-AI downstream specialization
```

FSA-AI is a downstream consumer of the framework. The framework's FSA adapter reads FSA capability descriptions; it must not import FSA-AI back into the generic framework core or create a circular package dependency.

## Contract mapping

| FSA-owned capability | Framework integration |
|---|---|
| Engine registry (#1168; contract candidate #1250) | Read-only capability discovery and source provenance |
| Workflow binding (#1175; candidate #1570) | Workflow metadata and event-to-capability mapping; no dispatch |
| Agent/harness/runner profiles (#1170/#1172) | Normalized agent and execution-environment descriptors |
| Chainloader and mock runtime (#1387/#1393) | Framework delegation plan and mock conformance adapter |
| Agent skills (#1525) | Skill descriptor, compatibility, provenance, and plan mapping |
| Agent/tool integration (#1485/#1486) | Provider adapter qualification and normalized invocation/result contracts |
| Identity/access/security (#1378/#1431/#1521/#1529) | External principal and policy evidence; no second authorization authority |
| Loop/context/prompt (#1041/#1468/#1385/#1105) | Framework context and observability adapters, preserving source ownership |
| Runner/workflow lifecycle (#1454/#1421/#1439/#1494/#1499) | Read-only runner/workflow inventory and lifecycle observations |

## Rules

1. Preserve FSA source PR, commit SHA, contract version, owner, and freshness on every imported capability.
2. Never treat an open PR as an available implementation. Unmerged sources stay `reference-only`.
3. Resolve overlapping proposals against the FSA registry and maintainers; do not infer that similarly named PRs are identical.
4. The framework may normalize and expose metadata but may not override FSA's registry, runner, workflow, platform, or authorization ownership.
5. Any FSA operation that can mutate a repository, branch, PR/MR, workflow, credential, provider, or mirror must be delegated to FSA and re-authorized by #1011 at execution time.
6. Mock-only execution and offline contract tests are the first integration target. No real provider invocation is implied by catalog presence.
7. All framework-managed workspaces and artifacts remain addressed through BDFS logical namespace URIs. An FSA identifier is provenance/metadata, not a replacement namespace.
8. BDFS unavailable or untrusted must fail closed for authoritative namespace operations.

## Open dependencies and limits

- Framework BDFS foundation PR #1 remains open and draft; its current offline contract and integration CI is passing. Live BDFS adapter/gateway qualification remains outstanding.
- FSA-AI downstream PR #1590 remains open and draft and explicitly awaits a reviewed immutable upstream framework pin.
- FSA agent/runtime PRs referenced in the catalog remain open/unmerged as observed during inventory.
- No immutable FSA revision has yet been approved for consumption.
- No live FSA workflow dispatch, provider call, runner execution, repository mutation, or mirror operation is implemented here.


## Live-source reconciliation snapshot (2026-12-18)

The [live workflow reconciliation audit](FSA-LIVE-WORKFLOW-RECONCILIATION.md) supplements the search-derived PR catalog with a direct read of FSA `main`. It observed 195 files in `.github/workflows/`, compared with FSA README narrative/table counts of 147/192. The discrepancy is unresolved and the directory listing is not itself proof that all files are enabled or dispatchable.

The audit also records the current FSA Agent Skills provider declarations (Open Agent Skills, Codex, Claude Code, GitHub Copilot, Gemini CLI, Ona), the budget/cost workflow boundaries, and the completion router's Actions-write dispatch behavior.

FSA PR #1570 was observed open/unmerged and stacked on `feat/versioned-engine-capability-contract`; it is a candidate workflow-binding contract, not an accepted canonical registry. Its PR CI status does not authorize framework-side dispatch or mark any engine operational. The framework catalog remains reference-only pending FSA ownership acceptance and stable source contracts.
