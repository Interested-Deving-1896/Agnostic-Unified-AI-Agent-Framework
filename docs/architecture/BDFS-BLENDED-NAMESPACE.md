# Architecture Decision: BDFS Blended Namespace as the Permanent Core

- **Status:** Proposed for review (binding architectural direction)
- **Decision owner:** Agnostic-Unified-AI-Agent-Framework maintainers
- **Foundational project:** [Interested-Deving-1896/btrfs-dwarfs-framework](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework)
- **Decision scope:** Namespace architecture for all framework-managed AI-agent resources

## 1. Decision

The framework adopts the **BDFS Blended Namespace** as its permanent foundational namespace architecture.

This is a core architectural dependency and invariant. It is not merely an optional storage backend, an interchangeable plugin, or a feature that can be disabled in favor of an unrelated namespace implementation.

All framework-managed agent workspaces, agent-visible resources, shared artifacts, context references, tool outputs, run records, and collaboration resources MUST be addressable through a BDFS-backed logical namespace contract.

The framework does not reimplement or fork BDFS blend semantics. It integrates with BDFS through versioned interfaces and adapters, preserving BDFS as the source of truth for the underlying blend-layer behavior.

## 2. Responsibility boundary

### BDFS owns the foundational blend semantics

BDFS provides the filesystem-level namespace foundation. Its current blend-layer source describes:

- A writable BTRFS upper layer.
- One or more ordered, read-only DwarFS lower layers.
- Upper-layer precedence when a path exists in multiple layers.
- Writes routed to the BTRFS upper layer.
- Promotion/copy-up when a lower-layer resource is modified.
- Whiteout behavior for hiding lower-layer entries without mutating immutable lower layers.
- Promotion and demotion workflows between BTRFS subvolumes and DwarFS images.

The authoritative implementation and supported behavior remain in BDFS. The framework must verify exact capabilities against the BDFS version it integrates; this document does not claim every listed behavior is already production-ready on every kernel or host.

### The AI framework owns agent-level services

The AI framework builds on top of the BDFS namespace and owns:

- Agent identity, registration, discovery, and lifecycle.
- Unified APIs and provider/agent adapters.
- Agent runtimes, execution sandboxes, and orchestration.
- Namespace-level resource metadata and logical identifiers.
- Memory and context services, subject to explicit retention and access policies.
- Tool invocation, workflow state, collaboration, and artifact provenance.
- Authentication, authorization, capability grants, policy enforcement, audit, evaluation, and observability.

BDFS is not itself the agent registry, model router, policy engine, or orchestration engine.

## 3. Mandatory namespace contract

The framework MUST define a versioned Namespace Provider Contract. Its initial logical operations should include:

| Operation | Required intent |
|---|---|
| Resolve | Resolve a stable logical namespace URI to an authorized resource |
| Lookup / Stat | Inspect existence, type, metadata, and effective layer where permitted |
| List | Enumerate children with policy filtering and stable pagination |
| Read | Read authorized content or metadata |
| Create / Write | Create or update in the writable BDFS upper layer |
| Promote | Copy up an eligible lower-layer object before mutation |
| Delete / Whiteout | Hide a lower-layer object without modifying its immutable source |
| Snapshot | Request a BDFS-backed consistent snapshot where supported |
| Promote / Demote | Invoke BDFS lifecycle operations only through authorized workflows |
| Provenance | Report source layer, origin, version, and relevant transformation history |
| Audit | Emit attributable records for namespace operations |

The contract MUST specify error handling, atomicity expectations, concurrency behavior, consistency boundaries, cancellation, timeouts, maximum object sizes, and version negotiation. Unsupported operations must fail explicitly; adapters must not silently emulate unsafe semantics.

### Stable logical identifiers

Agent-facing references MUST NOT expose physical device paths or depend on a particular mount point. Use a versioned URI scheme, for example:

`bdfs://<namespace-id>/<resource-path>`

The URI is a logical reference, not an authorization token. Access is always checked against the authenticated principal, requested operation, resource classification, and scoped capability.

### Resource classes

The initial namespace model should support distinct, policy-governed areas for:

- Agent definitions and manifests.
- Agent workspaces and execution state.
- Shared tools and tool metadata.
- Memory and context records.
- Inputs, outputs, datasets, and generated artifacts.
- Workflow definitions, runs, and checkpoints.
- Evaluation fixtures, benchmark results, and conformance evidence.
- Audit and provenance records.

These classes are logical namespaces; their placement in BTRFS upper or DwarFS lower layers is determined by lifecycle, mutability, retention, and policy—not by an agent's ability to choose a physical layer.

## 4. Native, remote, and cross-platform access

BDFS is a Linux filesystem framework. The AI framework must not assume that remote agents, browser clients, cloud model providers, or non-Linux hosts can mount the BDFS kernel filesystem.

Provide three explicit access modes:

1. **Native BDFS host adapter:** Uses a supported BDFS mount and local, least-privilege interfaces. This is the preferred path on compatible Linux hosts.
2. **BDFS Namespace Gateway:** Exposes authenticated, audited, policy-filtered operations over a documented API for remote agents and clients. The gateway delegates to BDFS; it does not become an independent namespace authority.
3. **Conformance client adapters:** Provide client libraries for supported languages/platforms. They call the gateway or native host adapter and preserve the same logical identifiers, authorization checks, and observable semantics.

Remote access must never expose raw mount paths, unrestricted host filesystem access, kernel control interfaces, or BDFS administrative operations to ordinary agents.

If a host cannot reach a BDFS-backed namespace, it is disconnected or degraded—not silently switched to a different permanent namespace. Explicitly configured local scratch space may be used only as a bounded, non-authoritative cache or staging area with documented synchronization and expiry rules.

## 5. Security and trust boundaries

- Namespace membership and path knowledge confer no access rights.
- Enforce authentication and per-operation authorization at the gateway and native adapter boundary.
- Use least-privilege, short-lived, resource-scoped capabilities.
- Separate agent identity from model-provider identity and human identity.
- Treat lower layers and imported archives as untrusted input until validated.
- Validate paths and reject traversal, symlink escape, mount escape, and ambiguous normalization.
- Enforce quotas, size limits, rate limits, timeouts, and resource isolation.
- Protect memory and context resources with explicit tenant/agent scopes, retention, deletion, and export policies.
- Keep immutable lower-layer sources unchanged; promote to a writable upper-layer copy before mutation.
- Record actor, operation, logical resource, effective layer, result, and correlation ID in audit events. Do not log secrets or raw sensitive content by default.
- BDFS administration, mount lifecycle, promotion/demotion, and destructive storage operations require privileged policy and separate authorization.

## 6. Failure, consistency, and lifecycle

The implementation must explicitly handle:

- BDFS module unavailable, unsupported, or not mounted.
- DwarFS lower-layer unavailable or corrupt.
- Upper-layer full, read-only, degraded, or out of space.
- Interrupted copy-up, snapshot, promotion, and demotion.
- Concurrent agent writes and conflicting updates.
- Stale namespace references and deleted resources.
- Gateway disconnects and partial network failures.
- Crash recovery and audit-log durability.

Operations must be idempotent where feasible and expose operation IDs for retry/reconciliation. No success response may be returned until the relevant durability/consistency guarantee is met. A partially completed lifecycle operation must be recoverable or reported as an explicit uncertain state.

## 7. Architecture layers

```text
AI agents / human operators / tools / model providers
                         |
              Agent SDKs and adapters
                         |
           Unified Agent API and Gateway
                         |
       Identity + Policy + Capability Enforcement
                         |
         Agent Runtime / Orchestration / Memory
                         |
           BDFS Namespace Provider Contract
                         |
              Native BDFS Host Adapter
                         |
              BDFS Blended Namespace
               /                 \
    BTRFS writable upper     DwarFS read-only lowers
       copy-up / writes        immutable archives
```

The gateway, runtime, and orchestration services are consumers of the namespace contract. They must not introduce a parallel authoritative namespace.

## 8. Conformance and acceptance criteria

A provider or adapter is BDFS-conformant only when automated tests demonstrate:

1. Upper-layer precedence for duplicate paths.
2. Read-through of eligible lower-layer resources.
3. All framework writes target the BDFS writable upper layer.
4. Lower-layer modification triggers correct copy-up before mutation.
5. Deleting a lower-layer entry hides it without altering the lower source.
6. Layer ordering and provenance are stable and inspectable where authorized.
7. Unauthorized reads, writes, listings, and administrative operations are denied.
8. Path traversal and mount/symlink escape attempts are rejected.
9. Concurrent writes and retry behavior meet the declared consistency contract.
10. Failure and recovery behavior is deterministic and auditable.
11. Native and gateway clients produce equivalent logical results for supported operations.
12. A missing BDFS backend fails closed for authoritative operations; it does not silently substitute an unrelated namespace.

BDFS's own build and integration suite remains authoritative for BDFS implementation behavior. This framework adds adapter, gateway, policy, and end-to-end conformance tests.

## 9. Implementation sequence

1. **BDFS capability audit:** Pin the supported BDFS interface/version, inspect its userspace API, mount lifecycle, daemon/CLI operations, and test prerequisites. Record capability gaps instead of guessing.
2. **Contract and schema:** Define versioned namespace URI, resource metadata, operation schemas, errors, capabilities, and provenance.
3. **Native adapter:** Implement a least-privilege adapter for supported Linux/BDFS environments.
4. **Gateway:** Implement authenticated remote access with policy enforcement, quotas, audit, and request correlation.
5. **Agent integration:** Route agent workspaces, tools, memory/context, artifacts, and workflow state through the namespace contract.
6. **Conformance suite:** Build fixture-backed unit, integration, security, recovery, and cross-client tests.
7. **Runtime and provider integration:** Connect agent runtimes and model/provider adapters without allowing providers to bypass namespace policy.
8. **Operational readiness:** Document supported kernels, BDFS versions, deployment profiles, backup/recovery, observability, and failure modes.

Do not mark the framework production-ready until the BDFS capability audit, adapter conformance, security tests, and recovery tests pass on declared supported environments.

## 10. Non-goals and safeguards

- Do not copy BDFS kernel implementation into this repository.
- Do not make DwarFS or BTRFS a requirement for every remote client to install locally; remote clients use the gateway.
- Do not treat an agent's logical URI as a bearer credential.
- Do not expose arbitrary host paths or unrestricted shell access as a namespace API.
- Do not silently fall back to another authoritative filesystem or object store.
- Do not automatically promote, demote, delete, or rewrite storage layers without policy authorization.
- Do not bundle model-provider credentials into namespace resources.
- Do not merge this architecture change, activate production services, mutate live external providers, rotate credentials, publish releases, or deploy without their separate approvals.

## 11. Source references

- [BDFS repository](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework)
- [BDFS blend-layer implementation](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/kernel/btrfs_dwarfs/bdfs_blend.c)
- [BDFS blend-layer integration tests](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/tests/integration/test_blend_layer.sh)


## 12. Initial implementation evidence

The first source-level audit and contract baseline are tracked alongside this decision:

- [Initial BDFS capability audit](BDFS-CAPABILITY-AUDIT.md)
- [Version 1 provider contract schema](../../schemas/bdfs-namespace-provider-v1.schema.json)
- [Conformance fixture scenarios](../../tests/contract/fixtures/conformance-cases.json)
- [Contract fixture test instructions](../../tests/contract/README.md)

The audit confirms the blend CLI's kernel ioctl path and userspace `fuse-overlayfs` path. It also records that the current daemon socket is local privileged infrastructure with protocol-hardening questions; it must not be exposed directly to agents or remote clients. The similarly named eggs-gui TypeScript daemon client and eggs-ai HTTP sidecar are not BDFS namespace APIs.

The current automated tests validate contract and fixture structure only. They are not evidence of a mounted BDFS provider, runtime adapter, remote gateway, or production readiness. Those remain gated on a complete BDFS interface/security audit and a disposable, pinned integration environment.
