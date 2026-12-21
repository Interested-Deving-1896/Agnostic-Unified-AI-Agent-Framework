# FSA agent capability integration

This directory is the framework's FSA-specific integration boundary. It records the FSA AI-agent engines, provider profiles, orchestration capabilities, workflows, and shared contracts that the framework is intended to consume.

## Direction and ownership

- **BDFS** remains the permanent foundational namespace for framework-managed agent workspaces, artifacts, context, and run evidence.
- **Agnostic-Unified-AI-Agent-Framework** owns reusable agent identity/discovery, interoperability, runtime abstractions, orchestration, policy integration, context, evaluation, and observability.
- **FSA** remains the source of truth for its engine registry, FSA-specific workflow bindings, Git-platform adapters, runner lifecycle, repository operations, and Global Authorization Gate (#1011).
- The framework consumes FSA capabilities through explicit, versioned contracts and adapters. It does not fork or silently copy FSA engine implementations.
- FSA-AI (#1590) is a downstream FSA-specific layer consuming this framework; it is not the upstream source of the framework's generic capabilities.

## Inventory

Use [loader.py](loader.py) for the validated, read-only local catalog API; it loads no remote sources and cannot execute capabilities. See [catalog.json](catalog.json) for the catalog of 53 relevant FSA source pull requests (41 open/unmerged proposals and 12 merged foundations). It includes agent chainloading/delegation, mock runtime, agent/provider profiles, harnesses and runners, skills interoperability, agent/tool adapters, Devin, prompt/context services, workspaces, inference, host/device discovery, loop detection, access tiers, recommendations, identity/security, and workflow binding/inventory work.

The catalog also normalizes 11 provider/agent profiles across Codex, Claude Code, GitHub Copilot, Cursor, Gemini CLI, Cohere, ChatGPT Remote, Devin, and Devin Bots. The catalog preserves each PR's provenance. Open/unmerged work is unpinned and reference-only; selected merged foundations are pinned to their immutable merge commits but remain reference-only until contract compatibility and integration tests are completed. Some proposals overlap (notably #717/#718 and #699/#768/#834); they are deliberately not collapsed into a guessed canonical implementation.

## ARTEX integration

The separate [ARTEX adapter boundary](../artex/README.md) describes ARTEX as an optional external assessment producer. The framework's first supported surface is static capability metadata and offline evidence import. ARTEX's active worker/tool execution is not implicitly exposed through this FSA integration. Source lineage, evidence digests, AGPL-3.0 provenance, and independent ARTEX/FSA authorization are required.

## Integration stages

1. **Discover** — reconcile this catalog with FSA's canonical engine registry (#1168), workflow bindings (#1175/#1570), and workflow inventory (#1494/#1499).
2. **Pin** — select reviewed immutable FSA commit revisions only after source PRs are merged or otherwise explicitly accepted.
3. **Map** — map FSA engine/capability contracts to framework interfaces without duplicating registries, identity, authorization, dispatch, or evidence authorities.
4. **Adapt** — implement read-only discovery and contract adapters first; preserve BDFS logical resource identity for workspace and artifact references.
5. **Conform** — add fixture-backed tests for provenance, capability negotiation, version skew, authorization denial, unavailable sources, and workflow binding resolution.
6. **Qualify execution** — mock-only execution first; real provider/runtime adapters require explicit per-provider qualification and separate authorization.
7. **Maintain** — update the catalog from FSA's canonical registry and reviewed pins; never follow a moving branch silently.

## Safety boundary

The current catalog is documentation/data only. It does not import or execute FSA code, call providers, dispatch workflows, write repositories, alter credentials, request tokens, merge PRs, activate production, release, deploy, or propagate mirrors. FSA #1011 remains authoritative for FSA mutations. BDFS unavailability must fail closed for authoritative namespace operations.

## Validation

Run:

```sh
python3 -m unittest discover -s tests/integration -v
```

The tests validate catalog structure and guardrails only. They do not prove that any referenced FSA PR is merged, that a workflow is active, or that a provider/runtime is available.
