# Vendor-neutral agent manifest contract

The v1 manifest schema defines a provenance-preserving descriptor for agent identity, provider type, BDFS namespace root, declared capabilities, runtime posture, policy posture, and source revision.

## Security model

- A manifest is descriptive metadata, not an identity credential, capability grant, policy decision, or execution request.
- Agent IDs are stable framework identifiers; provider-specific IDs remain adapter metadata.
- Every managed agent namespace is a BDFS logical URI. Namespace ownership and access are rechecked by the gateway for each operation.
- The manifest's runtime activation is statically disabled in this bootstrap contract. Default policy is deny; provider calls, workflow dispatch, repository mutations, and active external assessment are explicitly disabled.
- Capability declarations describe potential effects and required namespace capabilities. They do not enable those effects.
- Credential material, API keys, inline tokens, and arbitrary runtime endpoints are rejected as unknown fields. Future credential references must be opaque identifiers resolved by a separately authorized secret service.
- Provenance records source kind, source URI, immutable revision identifier, observation timestamp, and optional license metadata.

## Availability states

- `descriptor_only`: metadata is known; no runtime is implied.
- `mock_only`: only a deterministic mock adapter may be used in a separately controlled test.
- `qualified`: a reviewed adapter has passed its declared conformance and security gates. This label alone does not activate execution.

## Validation

The offline fixture and adversarial schema tests are in `tests/integration/test_agent_manifest_contract.py`. They use the pinned Draft 2020-12 validator from the repository's BDFS contract workflow. No provider, runtime, network, credentials, workflow, or repository mutation is contacted.

This schema is an initial registration contract, not a complete agent runtime API. Runtime activation, policy decision, secret resolution, scheduling, and execution remain separate services and authorization boundaries.
