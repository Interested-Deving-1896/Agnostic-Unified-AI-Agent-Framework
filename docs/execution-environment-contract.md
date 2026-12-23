# Provider-neutral execution environment contract

Status: proposal and mock-conformance baseline. This contract does not provision environments or authorize execution.

## Purpose and ownership

The Framework defines the provider-neutral environment lifecycle and capability vocabulary. UAAPI may expose discovery and adapter APIs but must not create a second policy authority. BDFS supplies reproducible workspace/artifact and local Incus/container/VM integration. FSA remains the sole Git execution authorization and workflow control plane through #1011, #1168 and #1175. FSA-AI consumes these same contracts.

A provider adapter (for example Sprites, Incus, a local container or VM) implements this contract. Provider-specific fields belong in a namespaced extension and may not weaken the portable security requirements.

## Separation of concerns

- Model/provider: UAAPI selects and communicates with models.
- Agent runtime: Framework adapters host Pi, OpenAI Agents, Strands or other runtimes.
- Execution environment: a provider adapter supplies an isolated workspace/process environment.
- Capability grant: a separately evaluated, time-bounded list of permitted operations.
- Authorization: FSA evaluates #1011 and the relevant policy; an environment or agent cannot authorize itself.

A remote environment is optional. Local Incus/container/VM implementations remain first-class. No Fly/Sprites dependency is permitted in the core contract.

## Lifecycle

1. Discover: return a static provider capability description; discovery must not create resources.
2. Plan: validate requested resources, policy, limits and data classification without provisioning.
3. Provision: create an isolated environment only after an explicit, externally supplied authorization decision.
4. Execute: accept a bounded task with an explicit workspace, command/tool grants, timeout and output limits.
5. Collect: return declared artifacts with content digests and provenance; do not return ambient host state.
6. Cancel: signal cancellation and report whether termination is confirmed, pending or unknown.
7. Destroy: idempotently destroy the environment and report residual-resource status. A cancelled remote process is not assumed terminated until provider evidence confirms it.
8. Reconcile: persist an auditable terminal record even when teardown fails.

## Required invariants

- Default-deny filesystem, process, network and platform-control-plane access.
- No host Docker/Incus sockets, privileged mounts, host home directories, SSH agents, Git credentials, OAuth tokens or cloud credentials in guest environments.
- Read-only source mount by default; writes only to declared scratch/output mounts.
- Explicit non-root identity, CPU/memory/disk/process limits, wall-clock deadline and bounded stdout/stderr/artifact sizes.
- Network disabled unless a separate policy grant specifies destination, protocol, purpose and expiry.
- Deploy, secrets, machine, networking, billing and account administration are separate privileged capabilities, never implied by shell access.
- Cancellation and teardown are distinct operations. Teardown is idempotent and independently verified.
- Provider IDs, timestamps, source revision, adapter version, policy decision, capability grants, artifact hashes and lifecycle transitions are recorded.
- Secrets are redacted from logs and output; artifact collection uses an allowlist.
- Untrusted repository content, skills, prompts, plugins and tool results are data, never policy instructions.

## Minimum record fields

Environment descriptor: provider, adapter/version, supported isolation modes, capabilities, limits, region/data-residency hints, persistence class, network defaults and source provenance.

Execution request: immutable job ID, task digest, source repository/revision, workspace mount declarations, requested capability grants, resource limits, deadline, output policy and authorization reference.

Execution result: job/environment IDs, lifecycle timestamps, exit/cancellation status, bounded stdout/stderr references, artifact manifests (path, media type, size, SHA-256), adapter/provider provenance, policy decision reference and teardown status.

## Mock-only conformance suite

A conforming adapter must pass deterministic tests without credentials or external network:
- discovery has no provisioning side effect;
- unknown capabilities and unbounded requests are rejected;
- host paths, sockets, credentials and undeclared mounts are denied;
- network and platform-control-plane actions are denied by default;
- CPU/memory/disk/process/time/output limits are enforced or rejected when unsupported;
- cancellation is observable and teardown is idempotent;
- incomplete cancellation or teardown is represented honestly, never as success;
- artifact allowlisting, hashes and provenance are verified;
- replayed or mismatched authorization references are rejected;
- provider outages and timeouts leave an auditable incomplete state.

The fixtures in `fixtures/execution-environment/` are synthetic contract examples, not live provider tests. Passing mock tests is necessary but not sufficient for security approval.

## Provider qualification notes

Sprites may be evaluated as a remote Linux execution backend. Pi Sprites and Pi Durable Sprites are adapters on top of the Pi runtime, not separate authorities. The Strands adapter's documented unbounded output buffering and non-immediate cancellation need explicit wrapper controls. A working-directory parameter is not a filesystem boundary. Fly skills that manage secrets, machines, networking or deployments require separate privileged grants.

Incus and local disposable environments should implement the same contract so workloads can be compared and moved without changing agent or policy semantics.

## Explicit non-authorization

This proposal does not authorize account linking, OAuth registration, API-token creation, remote execution, Sprite creation/deletion, deployment, network exposure, billing-impacting operations, protected workflow dispatch, Git writes, merges, releases, production activation or mirror propagation. Such actions require separate policy evaluation and explicit authorization.
