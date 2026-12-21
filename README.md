# Agnostic-Unified-AI-Agent-Framework

**Blended Namespace AI Agent Unification**

An AI-agent-agnostic framework for discovering, connecting, orchestrating, evaluating, and governing heterogeneous AI agents through one coherent namespace and interoperability model.

## Foundational architecture: BDFS Blended Namespace

The framework permanently adopts the **BTRFS-DwarFS Framework (BDFS) Blended Namespace** as its foundational namespace architecture. This is a core architectural dependency and design invariant—not an optional storage plugin, a replaceable default, or a late-stage integration.

- **BDFS** supplies the blended-filesystem namespace foundation and its layer semantics.
- **This framework** supplies AI-agent identity, discovery, API interoperability, execution, orchestration, policy, memory/context services, evaluation, and observability.
- **Namespace adapters and gateways** expose the same logical namespace contract to local agents, remote agents, provider APIs, and non-Linux clients without pretending that every host can mount a Linux kernel filesystem directly.

The BDFS blend model uses a writable BTRFS upper layer and ordered read-only DwarFS lower layers. Upper-layer entries take precedence; writes are directed to the upper layer; lower-layer content is promoted/copy-upped before modification; and deletions are represented without mutating immutable lower layers. BDFS promotion/demotion and archive operations are managed through BDFS capabilities.

See [the BDFS Blended Namespace architecture decision](docs/architecture/BDFS-BLENDED-NAMESPACE.md) for the binding contract, integration boundaries, security rules, conformance requirements, and implementation roadmap. The initial [BDFS capability audit](docs/architecture/BDFS-CAPABILITY-AUDIT.md), [provider contract schema](schemas/bdfs-namespace-provider-v1.schema.json), and [contract fixture tests](tests/contract/README.md) document the first implementation baseline.

## Architectural principles

1. **BDFS namespace is foundational and permanent.** All framework-managed agent workspaces, artifacts, context references, tool outputs, run records, and shared resources resolve through the framework's BDFS-backed namespace contract.
2. **Agent/provider agnosticism.** Agents and model providers connect through adapters; no single vendor or model is the namespace authority.
3. **Stable logical identities.** Agent-facing namespace identifiers are independent of physical mount paths, storage devices, and provider-specific identifiers.
4. **Policy before access.** Namespace visibility does not grant permission. Authentication, authorization, scoped capabilities, audit, and data classification are enforced separately.
5. **Preserve source-project identity.** Integrated projects retain their own licenses, provenance, ownership, and implementation boundaries behind explicit contracts.
6. **Portable access, honest capabilities.** Linux hosts may use native BDFS mounts where supported; other hosts and remote agents use authenticated namespace services/adapters. No adapter may silently claim native BDFS semantics it cannot preserve.
7. **Testable conformance.** Every backend and adapter must pass shared namespace behavior, security, failure, and consistency tests before being considered conformant.

## FSA AI-agent engine and workflow integration

The framework also defines a dedicated FSA integration boundary. It consumes FSA's evolving AI-agent engines, provider/harness/runner profiles, skills, orchestration capabilities, workflow bindings, and supporting governance contracts through versioned adapters—not by copying FSA's unfinished implementations into the generic framework core.

- [FSA integration catalog](integrations/fsa/README.md) — provenance-preserving inventory of relevant FSA work.
- [FSA capability catalog](integrations/fsa/catalog.json) — source PRs, integration state, and explicit authorization limits.
- [FSA integration architecture](docs/architecture/FSA-AGENT-INTEGRATION.md) — ownership, dependency direction, contract mapping, and staged integration.

FSA remains authoritative for its engine registry, workflow bindings, platform adapters, runner lifecycle, repository operations, and Global Authorization Gate (#1011). FSA-AI is a downstream FSA-specific specialization; it is not imported as an upstream dependency by the framework. Open/unmerged FSA PRs are reference-only until reviewed, merged or otherwise explicitly accepted, and pinned to immutable revisions. Provider execution, workflow dispatch, repository mutations, credentials, merge, release, deployment, and mirror propagation remain disabled in this integration foundation.

## ARTEX security-assessment integration

ARTEX is modeled as an optional external assessment system behind a versioned adapter boundary. The initial scope is offline capability metadata and evidence-import contracts; active scans, target interaction, worker/tool execution, browser/proxy use, replay, and retests are not enabled. ARTEX source identifiers remain provenance and do not replace BDFS namespace identity. See [ARTEX integration architecture](integrations/artex/README.md) for ownership, adapter stages, safety invariants, upstream/fork lineage, and AGPL-3.0 review requirements. Versioned offline descriptor/evidence schemas, synthetic fixtures, and digest-integrity tests are provided under `integrations/artex/` and `tests/integration/`. ARTEX's own target controls and any FSA #1011 authorization remain independent and cumulative.

## Neutral agent identity and capability manifests

The initial vendor-neutral registration contract is defined in [the agent manifest schema](schemas/agent-capability-manifest-v1.schema.json) and [offline validator](integrations/agents/manifest.py). It separates stable framework agent identity from provider identity, binds agent namespace roots to BDFS logical URIs, records declared capability effects and provenance, and keeps runtime activation and external side effects disabled by default. See [the agent integration contract](integrations/agents/README.md) and its synthetic fixture/tests. A manifest is descriptive metadata—not a credential, permission grant, or execution request. The [agent task envelope schema](schemas/agent-task-envelope-v1.schema.json) and offline [task validator](integrations/agents/task_envelope.py) define proposed work as non-executable, tenant-scoped BDFS references with deadlines, explicit trust labels, no evaluated authorization, and dispatch disabled. The [audit event schema](schemas/agent-audit-event-v1.schema.json) provides closed event types with actor, policy-decision, correlation, and provenance fields; it does not itself provide durable or tamper-resistant storage. Offline adversarial tests cover both contracts.

## Core framework domains

- BDFS Namespace Core and Namespace Gateway
- Agent Identity, Registry, and Discovery
- Unified Agent API and Provider Adapters
- Agent Runtime and Execution Sandboxes
- Orchestration, Scheduling, and Workflow
- Memory, Context, and Artifact Services
- Security, Capabilities, and Policy Enforcement
- Benchmarking, Conformance, and Evaluation
- Observability, Audit, and Provenance

## Repository status

This repository is at its architectural bootstrap stage. The BDFS-first decision and integration contract are being established before runtime implementation. Native BDFS availability, supported kernel/userspace combinations, and end-to-end behavior must be verified through BDFS's own build and integration tests plus this framework's adapter conformance suite.

## Foundational upstream

- [BTRFS-DwarFS Framework (BDFS)](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework)
- [BDFS blend-layer implementation](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/kernel/btrfs_dwarfs/bdfs_blend.c)
- [BDFS blend integration tests](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/tests/integration/test_blend_layer.sh)

## Governance

Changes are developed through reviewed branches and pull requests. The BDFS namespace invariant may be extended through versioned contracts and compatible adapters; it must not be bypassed by introducing an unrelated namespace as an equivalent core. Merges, production activation, external provider mutations, credentials, releases, and deployments remain subject to their separate authorization gates.
