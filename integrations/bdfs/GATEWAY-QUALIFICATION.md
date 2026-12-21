# BDFS gateway qualification gates

## Current status

The framework defines a pure, offline gateway contract in `gateway_contract.py`. It validates request envelopes, trusted principal context, operation capabilities, URI ownership, mutation semantics, request/content bounds, deadlines, response correlation, and mandatory audit identifiers.

This is **not** a production gateway. There is no transport implementation, BDFS daemon client, filesystem access, mount, network access, policy service, authentication service, durable audit sink, or live provider connection. The `ProviderAdapter` and `BDFSGateway` protocols define seams for future implementations only.

## Required request path

A qualified implementation must execute the following sequence for every request:

1. Authenticate the workload and derive a stable principal identity from trusted credentials or verified peer identity.
2. Obtain a fresh policy decision scoped to principal, operation, namespace URI, trust state, and resource limits.
3. Validate the closed request envelope, canonical URI, namespace ownership, operation allowlist, capability set, deadline, and content bounds.
4. For mutations, enforce create-only semantics or compare the exact expected version atomically with the write. Never implement a read-then-write race as a substitute for provider-side compare-and-swap.
5. Enforce quarantine as an independent policy dimension; caller metadata alone must not confer or remove quarantine.
6. Persist an audit-intent record before mutation and a result record after it, using a stable correlation ID and recording principal, policy decision, operation, URI, version, result, and timestamp. Do not log secret content.
7. Exchange the request through a narrowly scoped provider adapter with bounded timeout and cancellation.
8. Validate the response schema, request ID, status/error relationship, version and mandatory audit correlation before returning it.
9. Fail closed if authentication, policy, audit, provider, or response validation is unavailable or ambiguous.

## Contract guarantees currently testable offline

- Caller-supplied identity is not part of the provider request envelope; trusted principal context is passed separately.
- Every supported operation requires its mapped capability.
- URI ownership is checked at a path-segment boundary, not by a loose string prefix.
- Encoded paths, traversal, query, fragment, userinfo, and ports are rejected.
- `create` is create-only; `write` requires an expected version.
- Quarantined writes require both `namespace.write` and `namespace.quarantine`.
- Content and envelope sizes and request deadlines are bounded.
- Responses must correlate to the request and include an audit correlation ID.
- The interface has no default transport and cannot perform I/O by itself.

## Qualification gates before any live connection

- Threat model and independent security review of authentication, policy, URI ownership, privilege separation, protocol framing, and audit integrity.
- Provider-side atomic compare-and-swap and create-only conformance tests against a dedicated non-production BDFS instance.
- Identity spoofing, cross-tenant access, replay, request smuggling, oversized input, denial-of-service, cancellation, timeout, and provider-unavailability tests.
- Durable audit sink with tamper-evidence, retention, redaction, and failure-injection coverage.
- Operational runbook, rollback/recovery procedure, service-account restrictions, quotas, metrics, and alerting.
- Explicit authorization for the exact non-production environment and operations before any live integration test.

Until these gates pass, all framework BDFS integration remains offline and unqualified for production.
