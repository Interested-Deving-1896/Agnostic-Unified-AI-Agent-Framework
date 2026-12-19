# ARTEX integration architecture

## Decision

Expose ARTEX as an optional external security-assessment capability through a versioned adapter contract. ARTEX is not the framework's agent runtime, namespace provider, default tool executor, or an automatically enabled capability.

Source projects:
- Upstream: https://github.com/BaaRai/ARTEX
- User-maintained fork: https://github.com/Interested-Deving-1896/ARTEX

The ARTEX project describes a self-hosted LLM-driven penetration-testing platform. It has planner/worker loops, real tool execution, asset and exploration graphs, traffic capture, findings and retests, scope/deny controls, human approvals, and budgets. These features make it a high-impact external executor. Framework integration must therefore separate capability description and evidence ingestion from active assessment execution.

## Ownership and dependency direction

- ARTEX owns its assessment engine, task model, worker/tool execution, target scope enforcement, traffic capture, and findings lifecycle.
- This framework owns provider-neutral agent contracts, adapter interfaces, policy/evidence normalization, and BDFS-backed artifact references.
- BDFS remains the permanent foundational namespace for framework-managed workspaces, imported reports, evidence, and run records.
- FSA owns FSA-specific registry/workflow/runner bindings and #1011 authorization. FSA-AI is the downstream FSA specialization; it does not become a dependency of this generic framework.
- ARTEX identifiers and graph relationships are retained as external provenance. They do not replace BDFS logical namespace identities.

## Adapter surfaces

1. **Descriptor adapter (first):** static capability metadata, version compatibility, supported export formats, and declared security requirements. No live connection.
2. **Evidence import adapter (first):** offline ingestion of user-supplied ARTEX exports. Validate schemas, size limits, media types, digests, timestamps, source IDs, and evidence references. Quarantine invalid or ambiguous records.
3. **Read-only API adapter (later):** only after API authentication, least-privilege, threat-model, and conformance review; read-only access to approved task/finding metadata. No task creation or control-plane changes.
4. **Active assessment adapter (not enabled):** any task creation, target interaction, browser/proxy use, worker/tool invocation, replay, or retest requires a separate explicit security-operation authorization and target-specific scope. FSA #1011 is additionally required for FSA-mediated operations.

Normalized records should preserve ARTEX source repository and immutable revision, task ID, asset/intent/finding IDs, declared target scope, status, timestamps, evidence digest, evidence origin, and trust/validation state. Never convert a reported finding into a verified finding solely because ARTEX labels it verified; validate the supplied evidence and preserve the original claim separately.

## Safety invariants

- Adapter discovery and evidence parsing are offline and deterministic by default.
- No automatic scans, target discovery, task creation, worker execution, shell/Kali tools, Docker socket, worker containers, browser, MITM proxy, HTTP replay, retest, or egress traffic.
- No automatic LLM/provider calls, credential retrieval, or network access during import.
- Imported content is untrusted; enforce bounded parsing, path traversal protections, decompression limits, schema validation, and quarantine.
- Scope metadata is evidence, not authorization. A target appearing in an ARTEX export grants no permission to test it.
- ARTEX approvals and FSA #1011 approvals are independent; neither bypasses the other.
- BDFS unavailability fails closed for authoritative namespace writes; remote/gateway adapters must state their actual capabilities.

## Repository lineage and licensing

Both BaaRai/ARTEX and Interested-Deving-1896/ARTEX expose AGPL-3.0 license files. Their inspected license blobs matched, but this does not establish source-tree identity or current branch-head equivalence. Keep upstream and fork as separate provenance records until commit histories, divergence, maintainership intent, and the desired canonical source are reviewed.

This proposal does not copy, vendor, link, modify, or redistribute ARTEX code. Any future code-level integration, packaging, or hosted deployment requires a file/dependency-level AGPL-3.0 compatibility and corresponding-source review, preserving required notices and source obligations. Obtain legal review where the nature of combination or distribution is uncertain.

## Versioned offline contracts

The initial wire contracts are versioned JSON Schemas under `schemas/`:

- `capability-descriptor-v1.schema.json` — static capability and execution-posture declaration.
- `evidence-import-v1.schema.json` — provenance-preserving assessment/finding/evidence envelope.

Fixture-only examples and evidence bytes are under `fixtures/`. The conformance tests run with `python3 -m unittest discover -s tests/integration -v`; they verify BDFS URI ownership, quarantined trust state, and fixture SHA-256 integrity without network access or target interaction. The example revisions are synthetic fixture identifiers and are not approved upstream pins. JSON Schema consumers must validate with a Draft 2020-12 implementation; the Python tests additionally enforce the critical invariants using the standard library.

## Qualification

Current status: reference-only / offline-contract-design. No immutable ARTEX revision is approved or pinned. No runtime adapter is operational. Do not mark ARTEX available, connected, safe for a target, or qualified for active execution based on repository presence or metadata alone.
