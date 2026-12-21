# BDFS integration boundary

## Status

This directory currently contains an **offline, in-memory provider-conformance test double**. It is not a production BDFS adapter, daemon client, mount implementation, remote gateway, or authorization service.

The permanent namespace architecture is defined in [the BDFS blended-namespace decision](../../docs/architecture/BDFS-BLENDED-NAMESPACE.md). The provider wire envelope is defined by [the v1 JSON Schema](../../schemas/bdfs-namespace-provider-v1.schema.json). The implementation in `conformance.py` exists to exercise the contract without contacting a live provider.

## Offline gateway contract

The framework now also defines a pure gateway boundary in [`gateway_contract.py`](gateway_contract.py), with qualification gates in [`GATEWAY-QUALIFICATION.md`](GATEWAY-QUALIFICATION.md). This adds request/response validation, trusted principal context, operation capabilities, path-boundary URI ownership, create-only and expected-version mutation rules, quarantine capability separation, content/envelope bounds, deadlines, request correlation, and mandatory audit correlation IDs. It exposes protocols only: no transport or production gateway implementation is included. The offline gateway tests are part of the integration suite.

## Current conformance surface

The in-memory harness intentionally supports only:

- `create`
- `write`
- `read`
- `stat`

It exercises the following invariants:

- Canonical BDFS logical URI validation; encoded paths, traversal segments, query strings, fragments, user information, and ports are rejected.
- Explicit capability checks: `namespace.write` for create/write and `namespace.read` for read.
- A separate `namespace.quarantine` capability for writes explicitly marked `untrusted-quarantined`.
- Create-only behavior: an existing object cannot be silently replaced by create.
- Optimistic concurrency for writes: updating an existing object requires its exact `expected_version`; an absent object rejects a supplied expected version.
- SHA-256 content version identifiers and audit correlation identifiers.
- Fail-closed behavior when the provider is unavailable; no alternate filesystem, network, or provider fallback is attempted.
- Successful and denied responses are checked against the v1 provider-response schema by the integration tests.

These are contract tests, not proof that a live BDFS provider implements or enforces the same behavior. The in-memory store is not durable and does not provide production identity, isolation, quotas, scheduling, or audit persistence.

## Trust and authorization

A logical URI, imported evidence record, ARTEX task scope, or generated staging plan is not an authorization grant. A future production writer must independently revalidate the caller, policy decision, namespace ownership, requested operation, trust state, and expected object version at the time of each operation.

Untrusted imported evidence must remain quarantined until a separate, auditable verification process changes its trust state. Quarantine writes require both the ordinary namespace write capability and the distinct quarantine capability. A provider response or upstream producer's self-reported status must not upgrade evidence trust.

FSA-mediated repository and workflow operations remain governed by FSA and its #1011 Global Authorization Gate. This provider contract does not grant FSA permissions, authorize workflow dispatch, or bypass any repository-specific approval.

## Production gateway requirements (not implemented)

Do not connect an agent, remote client, or untrusted plugin directly to a privileged BDFS daemon socket. A production gateway would require a separately reviewed implementation and at least:

1. **Peer identity and authentication:** authenticated workload identity, verified peer credentials where applicable, and protection against identity spoofing.
2. **Per-agent authorization:** operation- and namespace-scoped policy checks on every request; no ambient privileged daemon authority.
3. **Ownership enforcement:** canonical URI parsing, tenant/agent ownership checks, and protection against cross-namespace access.
4. **Protocol hardening:** bounded framing and request sizes, strict typed parsing, closed operation/field allowlists, and rejection of malformed or ambiguous input.
5. **Privilege separation:** narrow service account, explicit privileged-operation boundary, no arbitrary command dispatch, and no direct socket exposure.
6. **Mutation safety:** create-only semantics or mandatory expected-version checks for every mutation, idempotency rules, and explicit conflict handling.
7. **Quarantine enforcement:** separate capability and storage/policy controls that cannot be bypassed by caller-supplied trust labels.
8. **Resource controls:** quotas, back-pressure, deadlines, cancellation, bounded concurrency, and protection against oversized or pathological requests.
9. **Durable audit:** append-only or tamper-evident records of principal, policy decision, operation, URI, version, correlation ID, result, and timestamp, without leaking secret content.
10. **Failure semantics:** fail closed on unavailable policy, identity, audit, or namespace services; no silent fallback to a different storage backend.
11. **Operational qualification:** threat model, security review, provider conformance suite, integration tests against a dedicated non-production BDFS instance, and documented recovery behavior.

The existing harness covers only a subset of these protocol-level invariants. It does not implement the production requirements above.

## Validation

From the repository root, install the pinned schema validator and run:

```sh
python3 -m pip install jsonschema==4.25.1
python3 -m unittest discover -s tests/contract -v
python3 -m unittest discover -s tests/integration -v
```

The tests are offline. They do not mount BDFS, access a daemon socket, spawn subprocesses, perform network requests, or mutate external provider state.

## Qualification statement

Current qualification: **offline contract/test-double only**. Production BDFS connectivity, gateway security, daemon integration, and live namespace behavior remain unimplemented and unqualified. Do not describe this module as a connected or operational BDFS runtime.
