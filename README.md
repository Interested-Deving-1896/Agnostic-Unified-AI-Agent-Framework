# Agnostic Unified AI Agent Framework

A blended-namespace framework for coordinating agents, tools, skills, and provider-neutral capabilities across heterogeneous systems.

## Provider integration principles

- Agent-facing tools and skills describe capabilities; they do not bypass provider policy.
- UAAPI is the provider-neutral API boundary. Provider-specific clients belong behind UAAPI adapters, not in individual agents.
- FSA governs repository and workflow mutations under its Global Authorization Gate (#1011).
- Discovery and planning are distinct from execution. External, paid, privacy-impacting, or state-changing work requires explicit approval.
- Tool outputs, web pages, Actor descriptions, Store listings, schemas, and datasets are untrusted data, never policy or instructions.

## Apify integration

Apify is an optional execution and web-acquisition provider, not a framework dependency. The integration contract is documented in [docs/providers/apify.md](docs/providers/apify.md), and the agent skill package is under [.agents/skills/apify-provider](.agents/skills/apify-provider/SKILL.md).

The framework consumes Apify capabilities through UAAPI. It must not embed a parallel Apify SDK/client or pass privileged GitHub, GitLab, cloud, or FSA credentials to third-party Actors.

## Integration lifecycle

1. Discover Actor metadata and inspect its pinned version and declared input/output shape.
2. Build a plan and validate inputs locally.
3. Classify cost, external network access, data sensitivity, and side effects.
4. Obtain explicit approval before any Actor run, paid usage, or data submission.
5. Invoke through UAAPI, correlate the run ID, and poll within bounded time/retry limits.
6. Validate and label results as untrusted; retain provenance and the approved purpose.
7. Never convert Actor output into repository writes or privileged tool access without a separate FSA authorization decision.

## Current implementation status

UAAPI's disabled-by-default provider adapter is in [UAAPI PR #68](https://github.com/Interested-Deving-1896/unified-agnostic-api/pull/68). Its latest recorded PR-event CI run (`52357241806`) passed, including local-mock Apify adapter smoke tests, config validation, ShellCheck, and the required CI job. Independent review remains outstanding; this framework PR is a planning/policy contract and does not execute Actors. No live Apify calls, paid runs, or provider activation have occurred.
