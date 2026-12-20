# ARTEX integration architecture

## Decision

Expose ARTEX as an optional external security-assessment capability through a versioned adapter contract. ARTEX is not the framework's agent runtime, namespace provider, default tool executor, or an automatically enabled capability.

Source projects:
- Canonical upstream: https://github.com/BaaRai/ARTEX
- User-maintained fork: https://github.com/Interested-Deving-1896/ARTEX

The ARTEX project describes a self-hosted LLM-driven penetration-testing platform. It has planner/worker loops, real tool execution, asset and exploration graphs, traffic capture, findings and retests, scope/deny controls, human approvals, and budgets. These features make it a high-impact external executor. Framework integration therefore separates capability description and evidence ingestion from active assessment execution.

## Observed source lineage (2026-12-19)

The GitHub repository metadata and default-branch commits were inspected for both repositories. At this snapshot:

- `BaaRai/ARTEX` is the canonical upstream.
- `Interested-Deving-1896/ARTEX` is a GitHub fork whose parent is `BaaRai/ARTEX`.
- Both `main` branches resolve to commit `2da648a86574281a769bf7016abb595cc202842f` and tree `7dfafd772cd221c0dcc991843029228b34f3b924`.
- Both expose AGPL-3.0; the inspected LICENSE blob identifier is `be3f7b28e564e7dd05eaf59d64adba1a4065ac0e`.
- The fork has no source divergence at the observed commit. It remains a separate provenance record, not a second independent implementation.

The machine-readable point-in-time record is [source-lineage.json](source-lineage.json). These are immutable observed identifiers, but **not approved runtime pins**. The snapshot does not promise ongoing synchronization or future equality. Recheck upstream/fork divergence before consuming newer revisions.

## Ownership and dependency direction

- ARTEX owns its assessment engine, task model, worker/tool execution, target scope enforcement, traffic capture, and findings lifecycle.
- This framework owns provider-neutral agent contracts, adapter interfaces, policy/evidence normalization, and BDFS-backed artifact references.
- BDFS remains the permanent foundational namespace for framework-managed workspaces, imported reports, evidence, and run records.
- FSA owns FSA-specific registry/workflow/runner bindings and #1011 authorization. FSA-AI is the downstream FSA specialization; it does not become a dependency of this generic framework.
- ARTEX identifiers and graph relationships are retained as external provenance. They do not replace BDFS logical namespace identities.

## Adapter surfaces and implementation status

1. **Descriptor adapter (implemented, offline):** static capability metadata, observed source revision, export formats, and declared security posture. It performs no live connection.
2. **Evidence import validator (implemented, offline):** validates user-supplied JSON envelopes, source revisions, field allowlists, timestamps, BDFS logical URIs, and SHA-256 evidence bytes. It does not write to BDFS; the caller must separately stage bytes through an authorized namespace writer.
2a. **BDFS staging planner (implemented, offline):** `staging.py` validates an already-supplied evidence envelope and emits a deterministic, authorization-ready staging plan. It preserves source/task/finding provenance and quarantine metadata, declares the required namespace capabilities and execution-time preconditions, and performs no BDFS write, filesystem access, network request, provider call, or authorization grant. A future writer must revalidate authorization and BDFS URI ownership at execution time; a plan is not permission to execute.

3. **Read-only API adapter (not implemented):** only after API authentication, least-privilege, threat-model, and conformance review; read-only access to approved task/finding metadata. No task creation or control-plane changes.
2b. **Staging-plan schema parity (implemented, offline):** `schemas/evidence-staging-plan-v1.schema.json` describes the exact deterministic plan envelope; tests validate generated plans against the closed Draft 2020-12 schema and reject execution/traversal mutations.

3. **BDFS provider conformance test double (implemented, offline):** `integrations/bdfs/conformance.py` is an in-memory reference harness, not a production gateway or live BDFS adapter. Its tests exercise canonical URI validation, capability separation, quarantine enforcement, create-only and expected-version semantics, audit correlation, and fail-closed provider unavailability. It performs no filesystem, network, mount, subprocess, or external provider I/O.

4. **Active assessment adapter (not enabled):** any task creation, target interaction, browser/proxy use, worker/tool invocation, replay, or retest requires a separate explicit security-operation authorization and target-specific scope. FSA #1011 is additionally required for FSA-mediated operations.

Normalized records preserve ARTEX source repository and immutable revision, task ID, asset/intent/finding IDs, declared target scope, status, timestamps, evidence digest, evidence origin, and trust/validation state. Never convert a reported finding into a verified finding solely because ARTEX labels it verified; validate supplied evidence and preserve the original claim separately.

## Safety invariants

- Adapter discovery and evidence parsing are offline and deterministic by default.
- No automatic scans, target discovery, task creation, worker execution, shell/Kali tools, Docker socket, worker containers, browser, MITM proxy, HTTP replay, retest, or egress traffic.
- No automatic LLM/provider calls, credential retrieval, or network access during import.
- Imported content is untrusted; enforce bounded parsing, path traversal protections, decompression limits, schema validation, and quarantine. The current validator accepts already-extracted bounded evidence bytes; archive extraction and BDFS writes remain outside its scope.
- Evidence BDFS URIs use canonical unencoded path segments; literal dot segments and percent-encoded traversal are rejected. Evidence timestamps must carry an explicit UTC marker or numeric offset.
- Scope metadata is evidence, not authorization. A target appearing in an ARTEX export grants no permission to test it.
- ARTEX approvals and FSA #1011 approvals are independent; neither bypasses the other.
- BDFS unavailability fails closed for authoritative namespace writes; remote/gateway adapters must state their actual capabilities.

## Licensing and provenance

Both repositories expose AGPL-3.0 license files, and their inspected LICENSE blob identifiers match. This does not remove AGPL obligations or approve code combination. This integration does not copy, vendor, link, modify, or redistribute ARTEX code. Any future code-level integration, packaging, or hosted deployment requires a file/dependency-level AGPL-3.0 compatibility and corresponding-source review, preserving required notices and source obligations. Obtain legal review where the nature of combination or distribution is uncertain.

## Versioned offline contracts and validation

The wire contracts are versioned JSON Schemas under `schemas/`:

- `capability-descriptor-v1.schema.json` — static capability and execution-posture declaration.
- `evidence-import-v1.schema.json` — provenance-preserving assessment/finding/evidence envelope.

Fixtures are under `fixtures/`; the offline loader is `loader.py`. Install the pinned test validator with `python3 -m pip install jsonschema==4.25.1`, then run `python3 -m unittest discover -s tests/integration -v` from the repository root. Tests validate the ARTEX descriptor, evidence-import, and staging-plan Draft 2020-12 schemas and fixtures; exercise adversarial execution/trust/path-traversal cases; verify source lineage, descriptor posture, evidence digest integrity, BDFS URI ownership, quarantine state, and rejection of unapproved source revisions; and run the in-memory BDFS provider conformance suite. All checks are offline and do not interact with targets or a live BDFS mount.

## Qualification

Current status: **offline adapter validated; runtime integration remains reference-only**. The observed source revisions are recorded but not approved for runtime execution or redistribution. No ARTEX runtime adapter is operational. Do not mark ARTEX connected, safe for a target, or qualified for active execution based on repository presence or metadata alone.
