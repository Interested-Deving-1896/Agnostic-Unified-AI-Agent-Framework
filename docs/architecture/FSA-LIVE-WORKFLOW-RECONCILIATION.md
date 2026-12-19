# FSA Live Workflow and Agent-Contract Reconciliation

**Audit date:** 2026-12-18  
**Source repository:** `Interested-Deving-1896/fork-sync-all`  
**Source ref:** `main`  
**Framework integration state:** read-only inventory; no FSA capability is activated by this document.

## Executive finding

The initial FSA catalog in this framework is a proposal/provenance catalog, not a complete live workflow inventory. A fresh read of the FSA repository's `.github/workflows/` directory returned **195 workflow files**. The FSA README currently describes 147 workflows in its narrative and 192 in its generated count table. Those repository-maintained counts therefore do not match the directory listing observed during this audit. This discrepancy must be reconciled by FSA's own workflow inventory/trigger documentation before the framework treats any count as authoritative.

The framework must not infer that every workflow file is enabled, dispatchable, safe for agents, or part of the Full Pipeline. File presence is only inventory evidence.

## Live-source findings

### 1. Workflow inventory

- Observed directory: `https://github.com/Interested-Deving-1896/fork-sync-all/tree/main/.github/workflows`
- Observed file count: **195**.
- The directory includes workflows for repository synchronization, CI, deployment, quota and queue management, BDFS development, runner management, workflow routing, agent cost/budget management, and other operations.
- A filename-based scan surfaced these 16 candidates for closer AI/agent/workflow review (not a semantic classification and not a complete capability list):

| Workflow file | Initial relevance signal |
|---|---|
| `agent-budget-governor.yml` | AI-agent compute budget observation/admission |
| `track-agent-costs.yml` | AI-agent session cost recording |
| `workflow-completion-router.yml` | completed-workflow routing |
| `upstream-workflow-proposal.yml` | workflow proposal lifecycle |
| `update-workflow-triggers-doc.yml` | workflow inventory/documentation |
| `runner-status.yml` | runner status |
| `full-chain-flush.yml` | pipeline orchestration |
| `fsa-api.yml` | FSA API workflow |
| `fsa-api-containment.yml` | FSA API containment |
| `sync-agent-prices.yml` | agent pricing data |
| `devcontainer-sdk.yml` | development environment |
| `mirror-chain-dispatch.yml` | mirror-chain dispatch |
| `pin-workflows.yml` | workflow pinning |
| `resolve-failures.yml` | CI failure resolution |
| `org-storage-maintenance.yml` | organization storage maintenance |
| `provision-maintenance.yml` | provisioning maintenance |

The names above are candidates only. Their workflow YAML, called scripts, permissions, secrets, environments, triggers, and authorization gates must be reviewed individually before any adapter advertises capabilities beyond read-only metadata.

### 2. Agent Skills provider contract

The live FSA `config/agent-skills.yml` declares the open Agent Skills directory format and these providers:

- Open Agent Skills (`.agents/skills`)
- Codex (`.agents/skills`, `.codex/skills`)
- Claude Code (`.agents/skills`, `.claude/skills`)
- GitHub Copilot (`.agents/skills`, `.github/skills`, `.claude/skills`)
- Gemini CLI (`.agents/skills`, `.gemini/skills`)
- Ona (`.ona/skills`, legacy Markdown format)

The declared policy disallows symlinks and caps each skill at 100 files and 10 MiB. This is a concrete provider-interoperability source and should be consumed as versioned, validated metadata rather than reimplemented as provider-specific conditionals.

### 3. Agent budget and cost workflows

The live `agent-budget-governor.yml` describes scheduled and explicitly dispatched budget observation/admission/status operations. Its workflow uses a quota preflight and reads provider configuration from `config/agent-budget.yml`. The presence of a `workflow_dispatch` input does not grant this framework permission to dispatch it.

The live `track-agent-costs.yml` is a write-capable workflow: it records session cost data to `data/agent-cost-log.json` and declares `contents: write`. It is therefore not a read-only integration target. The framework may consume approved exported cost data later, but must not invoke this workflow or write FSA cost records under the current authorization boundary.

### 4. Workflow completion router

The live `workflow-completion-router.yml` has `actions: write` and routes completed workflow runs by issuing targeted dispatches. It maintains cursor/routing state and performs Actions API writes. Treat it as FSA-owned orchestration, never as a framework-owned scheduler or an agent-callable tool.

### 5. Operational engine/workflow binding contract remains proposed

FSA PR [#1570](https://github.com/Interested-Deving-1896/fork-sync-all/pull/1570), **feat(registry): enforce operational engine workflow bindings**, was observed open and unmerged on 2026-12-18. Its head is `ce82fa296b0c119707405b5627aa7a34b814c753`, based on `feat/versioned-engine-capability-contract`. The PR body says it extends provisional engine-manifest and engine-to-workflow contracts, requires provenance and independent verification before operational status, and keeps management actions as capability metadata subject to FSA #1011.

Because it is open/unmerged and stacked on another feature branch, it is not a canonical operational registry contract. The framework's catalog must preserve this distinction and must not mark candidates operational based on PR presence or passing PR CI.

## Framework integration rules

1. **FSA remains authoritative** for its engine registry, workflow bindings, runner lifecycle, Git-platform operations, provider integrations, and FSA #1011 authorization.
2. **BDFS remains the framework's permanent namespace substrate.** FSA is an upstream capability source, not an alternative namespace authority.
3. Consume only versioned, provenance-bearing, read-only metadata until the owning FSA contracts are merged, accepted, and independently verified.
4. Preserve lifecycle state exactly: proposed, pending, registered, verified, operational, and deprecated must not be collapsed into a generic enabled state.
5. Never infer Full Pipeline membership, dispatchability, or management actions from workflow filename, YAML presence, a workflow group, or an open PR.
6. Do not import code from open/unmerged FSA PRs as if it were production code. Pin merged source revisions immutably when compatibility review is complete.
7. Keep execution, workflow dispatch, provider writes, repository mutations, mirror propagation, merge/release/deploy, and credential changes disabled unless separately authorized under FSA #1011.
8. Do not expose privileged FSA daemon sockets, tokens, secrets, or workflow-dispatch surfaces to agents.

## Remaining reconciliation work

- Compare all 195 live workflow files against FSA's generated workflow inventory and trigger documentation; resolve the README 147/192 versus directory 195 discrepancy at the FSA source.
- Read and reconcile the canonical engine registry and workflow-binding implementation once the relevant FSA contracts are accepted and merged.
- Audit candidate workflow YAML and called scripts one by one, including effective permissions, event triggers, environments, secrets, side effects, and #1011 gates.
- Add a read-only FSA adapter only after the source contract has a stable version and conformance fixtures.
- Add BDFS-backed provenance and immutable revision records for every consumed FSA capability.

## Validation and limitations

This document records repository metadata and source-file inspection only. It does not claim that all 195 workflow files are enabled or active, that the 16 filename candidates are AI engines, or that the FSA engine registry is complete. No FSA workflow was dispatched, no provider or repository was mutated, and no merge, release, deployment, credential operation, or mirror propagation was performed.
