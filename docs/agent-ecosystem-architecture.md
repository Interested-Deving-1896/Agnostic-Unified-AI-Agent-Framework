# Agnostic Unified AI Agent Framework — Ecosystem Architecture

## Purpose

Define a provider-neutral agent ecosystem that incorporates the eleven companion projects without coupling the framework to one coding harness, model provider or Git platform. This is an architecture proposal; no upstream project is installed or executed.

## Layered architecture

1. Contract core: canonical versioned IDs and schemas for agents, roles, specialists, skills, teams, tools, tasks, runs, councils, reviews, evidence and artifacts.
2. Composition and policy: team selection, role assignment, specialist routing, delegation budgets, context boundaries, conflict handling and human approval points.
3. Runtime adapters: Claude Code, Codex, DeepSeek Harness, Pi and other local/hosted harnesses. Adapters translate contracts rather than redefine them.
4. Coordination: cross-harness orchestration, work queues, parallel worktrees, run journals, handoffs, council sessions and decision records.
5. Verification: independent-context review, multi-axis probes, cross-model second opinions, structured findings and exact-head evidence.
6. UAAPI: provider-neutral discovery/execution APIs, credential boundary, Git/CI adapters, evidence retrieval and audit events.
7. FSA: repository lifecycle, engine registration, authorization, CI gates and PR/MR delivery. Framework verdicts are advisory until FSA validates evidence and policy.

## Source project assimilation map

| Project | Framework capability | Integration approach |
|---|---|---|
| [AGI-Super-Team](https://github.com/Interested-Deving-1896/AGI-Super-Team) | Versioned roles, specialist rosters, outcome teams, skills and client adapters | Candidate canonical team catalog; normalize manifests before adoption |
| [codex-orchestrator](https://github.com/Interested-Deving-1896/codex-orchestrator) | Claude/Codex delegation, monitoring, event streams and handoffs | Runtime adapter with bounded prompts and independent verification |
| [dsh-council](https://github.com/Interested-Deving-1896/dsh-council) | Independent model answers, anonymous peer review and arbitration | Council backend retaining identity provenance and disagreements |
| [moai-adk](https://github.com/Interested-Deving-1896/moai-adk) | Plan/implement/verify/audit lifecycle, cards, worktrees and scoped writes | Workflow and task-ledger adapter |
| [ai-software-factory](https://github.com/Interested-Deving-1896/ai-software-factory) | PRD decomposition, dependency graph, parallel execution and staging feedback | Reusable factory workflow; FSA owns Git delivery gates |
| [claude-pr-review](https://github.com/Interested-Deving-1896/claude-pr-review) | Multi-axis review and cross-verification | Review strategy plugin with structured findings |
| [code-review-gate-skill](https://github.com/Interested-Deving-1896/code-review-gate-skill) | Static-first probes, evidence-backed findings and JSON gate | Reusable skill/evidence adapter; same-model probes are not independent human adjudication |
| [ai-hotbox](https://github.com/Interested-Deving-1896/ai-hotbox) | Experimental peer-review and reproducibility research | Isolated research adapter only; no production runtime pending safety review |
| [rejudge](https://github.com/Interested-Deving-1896/rejudge) | Multi-model panel, constrained reviewers and judge synthesis | Council/review adapter preserving per-reviewer reports |
| [pullboard](https://github.com/Interested-Deving-1896/pullboard) | Work queue, decision ledger, builder/verifier and proof-based acceptance | Workboard adapter; board state cannot grant authorization |
| [council](https://github.com/Interested-Deving-1896/council) | Cross-family second opinions, dialogue, handoff and cold-check | Cross-family council adapter with evidence-based arbitration |

## Canonical workflow

Outcome/PRD/issue → coordinator scopes task and acceptance criteria → team resolver selects the smallest sufficient team → planner creates plan and dependency graph → human approves consequential scope → bounded builders work in isolated sessions/worktrees → independent-context verification and multi-axis review → UAAPI normalizes evidence → FSA evaluates exact-head evidence and authorization → human-controlled merge/release/deployment decision.

Councils advise; they do not settle decisions by majority vote. The coordinator checks claims against repository evidence and records unresolved disagreement.

## Separation of duties

- Planner, builder, verifier and final decision authority are distinct roles.
- Builders cannot approve their own output.
- A fresh session reduces context contamination but does not prove a distinct person or model family.
- Multi-model agreement is corroboration, not proof.
- FSA evaluates provider-verified identity, contributor relationships, exact-head CI, policy and human authorization.
- Framework review results remain advisory until independently validated by FSA.

## Canonical runtime interfaces

Define versioned AgentManifest, SkillManifest, TeamManifest, RunContext, Handoff, CouncilSession, ReviewRecord and EvidenceRecord interfaces. Include stable IDs, version, source/license, integrity digest, tool grants, exact source revision, timestamps, provenance, coverage and limitations. Canonical schemas should live in UAAPI or a shared schema package; avoid divergent copies.


## Current cross-project contract and qualification state

The initial shared contract implementation is being developed in [UAAPI PR #58](https://github.com/Interested-Deving-1896/unified-agnostic-api/pull/58), with versioned schemas for:

- `agent-manifest.schema.json` — agent identity, runtime, capabilities, source provenance and trust state.
- `run-record.schema.json` — run lifecycle, bounded scope, repository revisions and provenance.
- `review-evidence.schema.json` — reviewer identity state, author/contributor relationship, exact-head coverage, findings, disposition and evidence provenance.

UAAPI also now carries synthetic positive/negative fixtures and a CI schema-validation job. The Framework should consume these canonical contracts rather than create competing schema definitions. The FSA control-plane mapping and source inventory are tracked in [FSA PR #1614](https://github.com/Interested-Deving-1896/fork-sync-all/pull/1614); FSA's independent-review evidence evaluator is proposed separately in [FSA PR #1613](https://github.com/Interested-Deving-1896/fork-sync-all/pull/1613).

All eleven companion forks have had a first-pass root-license and repository-surface scan. This is not a security audit or permission to vendor. A tracked `.admin_credentials` path was found in AI Hotbox; keep that project quarantined and research-only. Do not retrieve or execute that file. Missing security-policy files and workflow/dependency surfaces remain explicit source qualification tasks. Exact fork/upstream SHAs, content digests, full dependency review and local divergence analysis are still required before adapters can move beyond inventory.


## Pi runtime qualification

[Interested-Deving-1896/pi](https://github.com/Interested-Deving-1896/pi) is an upstream-derived Pi monorepo fork. Its inspected package manifests identify the upstream repository as [earendil-works/pi](https://github.com/earendil-works/pi), use MIT licensing, and currently declare package version 1.11.0 for the core packages. The root runtime requirement is Node.js >=22.19.0. These are an initial repository snapshot, not an approved dependency pin; re-check the exact commit, package versions, notices and fork delta before consumption.

| Pi package family | Candidate framework responsibility | Qualification boundary |
|---|---|---|
| pi-ai | Provider/model transport adapter | Map to UAAPI canonical model/request/response/stream/tool/usage contracts; do not duplicate provider registries |
| pi-agent-core | Agent execution runtime | Framework runtime adapter; tool grants and process boundary are external responsibilities |
| pi-durable and Chord | Durable sessions, tasks, documents and runtime coordination | Evaluate against framework-owned persistence, lifecycle, tenancy and BDFS namespace contracts |
| pi-telemetry | Telemetry and observability adapter | Normalize events to framework/UAAPI evidence and audit contracts; telemetry is not authorization |
| pi-coding-agent | Coding-agent CLI and RPC backend | Optional FSA execution provider, only inside an ephemeral isolated runner |
| pi-mcp, pi-codemode, pi-schema, pi-tui, pi-env | Optional tool, schema, UI and environment capabilities | Qualify independently; do not install or activate as an inseparable bundle |

### Cross-project ownership

- Framework owns the agent/runtime abstraction, capability negotiation and shared composition model.
- UAAPI owns canonical provider-neutral request/response, streaming, model/provider discovery and agent/run/evidence API contracts. Pi is one adapter implementation.
- BDFS owns reproducible package/build artifacts, blended-namespace workspace staging, provenance manifests and disposable environment integration. It does not grant an agent access to host filesystems or protected roots.
- FSA owns engine registration, workflow bindings, authorization, runner containment, repository policy, CI evidence and Git delivery. Pi is an optional runner backend, not an authority.

### Mandatory execution containment

Pi's own README states that it does not include a built-in permission system for restricting filesystem, process, network or credential access and runs with the permissions of the launching process. Prompt instructions are not a security boundary. Before executing Pi tools or coding-agent tasks, require an ephemeral container/VM or equivalent enforced sandbox, non-root identity, read-only source mounts by default, explicit scratch/output mounts, no GitHub/GitLab credentials in the Pi process, restricted network egress, resource/time/output limits, cancellation and teardown, and integrity-checked artifact collection.

Provider login and OAuth are separate provider-owned concerns. Do not reuse Pi's Google AI Ultra OAuth client in forks or downstream applications; the Pi README says forks and other apps must register their own approved OAuth client. No OAuth registration, provider login, API-key changes or live provider calls are part of this proposal.

### Qualification sequence

1. Pin and audit the Pi fork's upstream ancestry, exact commit, local divergence, MIT license/notices, dependencies, install scripts, workflows, package graph and security advisories.
2. Select packages individually; compare overlapping functionality with existing framework, UAAPI and FSA components before adopting anything.
3. Define versioned framework/UAAPI adapter schemas and synthetic fixtures; keep Pi-specific fields in adapter extensions.
4. Implement offline/mock adapter tests and BDFS reproducible packaging metadata.
5. Prove sandbox denial tests for host paths, sockets, credentials, network, privilege escalation, excessive output, timeouts and cancellation.
6. Register the qualified capability in FSA's canonical registry and workflow bindings; keep it report-only until independent review and #1011 authorization.
7. Run end-to-end dry-runs with no privileged tokens, live provider writes or protected repository mutations.

The detailed cross-repository work is tracked in [Framework issue #3](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/issues/3), [BDFS issue #303](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/issues/303), [UAAPI issue #59](https://github.com/Interested-Deving-1896/unified-agnostic-api/issues/59), and [FSA issue #1638](https://github.com/Interested-Deving-1896/fork-sync-all/issues/1638). These are coordinated proposals; implementation and activation remain subject to the existing governance gates.

## Safety model

- Discovery never triggers execution or installation.
- Skills, prompts, agent manifests and repository contents are untrusted.
- Runtime adapters receive only task-required tools and paths.
- Writes are confined to dedicated worktrees/branches and explicit file scopes.
- Network, secrets, shell and browser automation are separate grants.
- Human approval is required for credentials, protected workflows, merges, releases, deployments and irreversible operations.
- Cancellation records incomplete child runs; intermediate evidence and decisions remain auditable.
- AI Hotbox remains isolated pending separate research/privacy/reproducibility review.

## Adoption stages

1. Inventory exact upstream revisions, licenses, security policies, dependencies, workflows, install scripts and local changes.
2. Normalize canonical schemas and compatibility tests before importing manifests.
3. Build offline fixture adapters with no live credentials or writes.
4. Qualify read-only discovery, event capture, identity provenance and review retrieval.
5. Qualify isolated scoped execution only after containment and cancellation tests.
6. Register approved capabilities and workflow bindings in FSA; keep delivery actions separately gated.
7. Promote adapters individually after independent review, end-to-end dry-runs, audit and human acceptance.

Non-goals: monolithic copying of all projects; one prompt that erases harness-specific behavior; model voting as correctness oracle; automatic approval/merge; exposing FSA credentials to agent context; production use of AI Hotbox research.

Status: architecture proposal only. No upstream code has been imported or executed; integrations remain unqualified pending provenance, compatibility, security and conformance tests.

## Superfly / Fly.io agent execution ecosystem qualification

The [superfly GitHub organization](https://github.com/superfly) contains an agent-computing ecosystem that should be evaluated as an execution-environment and integration layer, not treated as another model provider. The initial high-priority source set is:
- [pi-sprites](https://github.com/superfly/pi-sprites): Pi extension routing filesystem and shell tools into persistent Sprites, with checkpointing, services, policy, bootstrap, retained CI, worker pools and RPC hosting.
- [pi-durable-sprites](https://github.com/superfly/pi-durable-sprites): Pi Durable environment adapter using a Sprite per conversation.
- [sprites-js](https://github.com/superfly/sprites-js) and [sprites-py](https://github.com/superfly/sprites-py): JavaScript/TypeScript and Python SDKs.
- [sprites-openai-agents](https://github.com/superfly/sprites-openai-agents) and [strands-sprites](https://github.com/superfly/strands-sprites): framework-specific sandbox adapters.
- [skills](https://github.com/superfly/skills) and [sprites-codex-plugin](https://github.com/superfly/sprites-codex-plugin): cross-agent skills, plugins, MCP integration and operational guidance.

### Framework capability mapping

| Capability | Candidate role | Framework boundary |
|---|---|---|
| Remote execution environment | Sprites SDKs and lifecycle APIs | Implement behind a framework-owned, provider-neutral ExecutionEnvironment contract; retain local Incus/container/VM backends |
| Pi environment bridge | pi-sprites / pi-durable-sprites | Candidate downstream adapter for the Pi runtime qualification; do not duplicate Pi or make Fly mandatory |
| Agent-framework bridge | OpenAI Agents / Strands adapters | Optional framework adapters; preserve each framework's own identity and version constraints |
| Skills and tool catalogs | Fly skills and Codex plugins | Parse and qualify manifests as untrusted inputs; normalize into existing FSA-AI/Agent Skills contracts |
| Checkpointing and durable work | Sprite checkpoints, Pi Durable | Map to framework-owned session/task/checkpoint semantics with explicit retention and teardown |
| Remote platform operations | Fly MCP / flyctl | Separate privileged control-plane capability, default-deny and outside agent execution |

### Shared ownership

- Framework owns canonical runtime/environment contracts, capability negotiation, session and durable-task abstractions, and agent composition.
- UAAPI owns provider-neutral model/provider and agent API contracts. A Sprite is not a model provider.
- BDFS evaluates Sprites beside Incus and local disposable environments and remains the blended-namespace foundation.
- FSA owns engine registration, workflow binding, authorization, execution containment, evidence, and Git delivery.
- FSA-AI consumes the same agent, skill, capability, and evidence contracts; it does not establish an alternate policy or execution authority.

### Qualification status and hard gates

The initial README-level review confirms the repositories are active public projects with different licenses and runtimes: pi-sprites (MIT; Node.js 24+), pi-durable-sprites (license metadata requires confirmation from its actual LICENSE/NOTICE files), sprites-js (MIT; Node.js 24+), sprites-py (MIT), sprites-openai-agents (MIT), strands-sprites (Apache-2.0), skills (MIT), and sprites-codex-plugin (MIT). This is inventory evidence only, not full provenance, dependency, security, or license clearance.

Notable boundaries found in the source documentation:
- pi-sprites keeps the Sprites token in the local Pi process and supports remote shell/filesystem operations; configuration trust and policy must be evaluated before adoption.
- pi-durable-sprites creates a persistent Linux VM per conversation and documents that the agent's files/processes run inside that environment; its persistence and lifecycle semantics need explicit review.
- The Strands adapter explicitly states that working_dir is not a filesystem restriction, command output is buffered without a size limit, and cancellation does not guarantee immediate remote process termination. These are important adapter-level risks, not details to omit.
- The Fly skills package includes deploy, secrets, machine, networking, storage and MCP operations; privileged operations must remain separate from agent coding permissions.
- Codex plugin documentation describes distinct Fly.io and Sprites plugins and distinct OAuth grants. Do not assume authorization is interchangeable or reuse existing OAuth grants.

Before any executable integration: pin exact commits and dependency locks; inspect install scripts, workflows, advisories and licenses; define resource/time/output/cost limits; keep credentials outside guest environments; deny network and platform control-plane operations by default; prove cancellation and teardown; collect immutable provenance and artifact hashes; and pass independent review. All initial CI should be mock-only and credential-free. No Fly account linking, OAuth, API token, Sprite creation, remote command, deployment, billing-impacting operation or production activation is part of this proposal.


### Initial immutable source snapshot (2026-12-23)

The following are exact upstream main-branch commit snapshots retrieved during this qualification pass. They are audit starting points, not approved dependency pins; re-check before consumption.

| Repository | Commit | License evidence from repository metadata / source |
|---|---|---|
| superfly/pi-sprites | 10dc7fa23194bebe722d06c40b6bbd6eb214a9a1 | MIT |
| superfly/pi-durable-sprites | 1f49eb705aaef82bae8e09c8333f407771e9f7b8 | MIT; LICENSE attributes src/connection.ts to derived pi-env code under MIT |
| superfly/sprites-js | 1128985d1f30c1d4f8afe1812e9a301f12157918 | MIT |
| superfly/sprites-py | 6b59b9929dc1e1c94fac604e14dea5358b67d764 | MIT |
| superfly/sprites-openai-agents | 70214d278706b4cd63365e91f31467d2c2955bd7 | MIT |
| superfly/strands-sprites | 55e3fcbf1ecb129289d2c5435b8e105dc8ab41eb | Apache-2.0 |
| superfly/skills | db0f50b492772ed4cafa011199a088d518262269 | MIT |
| superfly/sprites-codex-plugin | 26eca37b4cdea649867e912014e622651aa3fca6 | MIT |

These SHAs pin the inspected repository snapshots only. Package releases, transitive dependency versions, security advisories, workflow permissions, install scripts, and source provenance still require separate qualification.
