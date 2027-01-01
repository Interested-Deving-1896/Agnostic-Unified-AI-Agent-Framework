# Topic 000005: Sylvanite PQ-VOPRF — initial static risk triage

**Disposition: high-risk research-only / link-only.** This is an initial static triage of the pinned README, soundness summary, requirements and workspace manifests. It is deliberately not a complete qualification of the paper, 22 formal claims, 26,870 lines of Lean definitions, Rust implementation, host code, parameter evidence or application integrations. No deployment, packaging or production use is approved.

## Immutable source identity

- Repository: https://github.com/Interested-Deving-1896/crypto-notes
- Pinned commit: `a9d52cd52f439085d5bcb306a8c318cd258878e9`
- Topic: `notes/000005-pq-voprf/`
- Topic tree: `690f1fbc7422889b3e8449b5fd3fe1b621f21b9d`
- README blob: `1a968aa7cad135cb16fdfa03f88890cc8ee883d7`
- SOUNDNESS.md blob: `ff6a10fb1fc924498bb9a88d43d138bd8d65f314`
- REQUIREMENTS.md blob: `c1f1203aac5dab894e680481c8d747a96d2a8b49`
- Workspace Cargo.toml blob: `e29babe6262d0b23eff06124dc57410ae9fdbff6`
- Workspace Cargo.lock blob: `c3158da70a9e1d8a8a9ce0c130e08b378d2757be`
- Rust toolchain blob: `8eb7e7cf914456f72a57444ad361604190bd08f2`
- Python requirements blob: `55e7de27a277b81a876a56fb80ed78dde2396840`
- Paper PDF blob: `2ee36a3a524d40ff6a00559923780279834cdde8` (not independently reviewed in this triage)

## Protocol and claim overview

The README describes Sylvanite as a two-message post-quantum OPRF using a power-residue PRF and additively homomorphic Module-LWE encryption. It reports a large public key, substantial request/response communication and tens-of-milliseconds evaluation costs. The protocol has a different construction and threat model from RFC 9497; it should not be represented as an RFC 9497 implementation or as a drop-in equivalent without a separate protocol/composition proof.

The soundness summary describes 22 Lean theorem claims (C1–C22), including source-level correctness, listed source-level constant-time calls, a fault-response property, security-game bounds and application-specific client/token/password properties. The source says the Lean kernel checks claims from three standard axioms, while five other checkers replay them. This is not equivalent to a complete proof of the running system: the trusted base includes Rust-to-Lean translation, compilers, untranslated coin/storage/lock/clock code, primitive implementations, leakage/cost models and host assumptions.

## High-priority limitations and risk signals stated by the source

### Cryptographic assumptions and concrete security

- The power-residue PRF with the public prime is described as having no known reduction to a standard problem and having seen relatively little cryptanalysis. The source presents attack estimates, not a standard-assumption security reduction.
- Module-LWE parameter estimates are based on a set of lattice-estimator cost models, but the source explicitly says they omit attacks exploiting the size/splitting of the modulus and most uses of module structure.
- The source identifies two attacks estimated at NIST category 3, while expressly warning that the proved bounds alone do not establish that category for every claimed property.
- Some QROM bounds for pseudorandomness and password security become vacuous well within the stated key lifetime when the estimated costs are inserted. The source says no matching attack is known; a vacuous bound is nevertheless not positive assurance.
- The source says the protocol has no threshold mode, key update or private metadata. Its OPAQUE composition requires a further argument.

### Verifiability and global operational accounting

- The verifiable variants use 39 hidden check slots; the source gives a per-attempt incorrect-acceptance probability of (2^{-39}). This is a probabilistic check, not a zero-knowledge proof or third-party-verifiable proof.
- A client/device default limit of eight rejected responses per server per day does not enforce a global count across clients. The README estimates that with one million clients at the default, the annual aggregate probability of at least one incorrect acceptance is bounded only at roughly (2^{-7.5}).
- The source's security games assume a total rejected-response count across all clients and require the application to stop clients after R rejections in total. The library does not maintain that global counter.
- Suite P192T has no check slots and does not bind the server's answers.
- A deployment therefore needs a durable, globally coordinated, non-rollbackable rejected-response budget and key lifecycle enforcement; the source does not supply this as a complete multi-client service.

### Application and host assumptions

The soundness document enumerates assumptions A1–A12. They include random-oracle/quantum-random-oracle, Module-LWE and PRF assumptions; uniform independent secret coins; key validation and lifetime management; collision resistance; and application/host assumptions for tokens and passwords.

Especially important:
- All clients must receive the same validated key; short keys may be loaded only under validated references. The API leaves some of this condition to callers.
- The application must count rejected responses globally, retire keys after suite-dependent request limits, and constrain adversarially chosen evaluations/verifications.
- Token security assumes consistent key lists, bounded clocks, shared settings, durable spent-token storage with one writer, intact secret records and non-rollbackable failure counts.
- Password security assumes a single victim and specific host properties, authentic references/channels, stores and failure counters that do not roll back, and a fixed/random-function model for Argon2id. The source acknowledges the implementation's Argon2id leakage through addresses, branches and divisions.
- Host games omit or idealize transport, timing, addresses, fetching/caching and several concurrent/rollback behaviors. The repository's own hosts are not identical to all idealized assumptions.
- The source explicitly says there is no general composition theorem.

### Fault tolerance is narrower than a general fault-resistance claim

The source's C4 claim concerns a persistent single-number change in selected loaded-key/table data or an error in one of two response computations. It does not cover many other state changes, multiple/cancelling changes, code/constants, pre-load faults, client faults, all transient faults, pointer/length/scratch-memory faults, or all generation/load/export paths. The source notes that a single persistent fault can reveal keys in code paths outside the protected server path. Do not summarize this as general fault resistance.

### Constant-time scope

The source's C3 is source-level and limited to listed calls/declassified values, with caller-provided stores, generator and host assumed constant-time under the same definition. It does not establish address/speculation/power/other-thread/browser-engine/drop/box behavior generally. The soundness document lists substantial declassification, including request bodies, attempts, challenge matrices, nonces, rejected words, verdicts and application-specific token/password metadata. These must be reviewed against each threat model.

## Toolchain and resource requirements

The workspace manifest declares Rust edition 2024, minimum Rust 1.95, a nightly toolchain pinned to `nightly-2026-08-15`, and multiple local crates (core, tokens, password, reduction, bridge, ct and main library). Requirements describe Linux/Debian, C linking, Rust, Python scientific packages, Nix, Lean 4.34.1 and 4.35.0, Mathlib, Aeneas/Charon, QEMU, Valgrind, cross-compilers, browsers and TypeScript. The full checks are described as requiring around 100 GB memory/disk and roughly a day and a half; one stage is about 20 GB. These are source-declared requirements, not reproduced measurements.

This triage did not enumerate every crate manifest, resolve dependencies, inspect every pinned tool source, review the PDF, run the proof suite, build the project, execute code, install packages or reproduce parameter/attack estimates.

## Handling and integration decision

| Area | Disposition |
|---|---|
| Paper, protocol description and parameter claims | Research-only; full paper/parameter review outstanding |
| Lean claims and security games | Link-only; require full theorem/definition/trusted-base review |
| Rust, browser/WASM, token and password code | Do not execute, package or deploy pending independent review and approved isolation |
| Verifiability | Not adequate as a multi-client service guarantee without external global accounting; suite P192T has no check slots |
| PRF/Module-LWE assumptions and QROM bounds | Specialist review required; some bounds are explicitly vacuous within key lifetime |
| Application composition (including OPAQUE) | No production integration; separate composition proof required |
| Legal/dependency/vector provenance | Not assessed in this triage; separate per-artifact review required |

## Required next review gates

1. Independent cryptographic review of the power-residue PRF, Module-LWE parameter choices, attack estimates, QROM reductions, key proofs, smoothing/noise arguments and suite-specific bounds.
2. Independent protocol review of the verifiability mechanism, aggregate rejection accounting, key retirement, key consistency and malicious-server/client games.
3. Formal-methods review of all 22 theorem statements, their 26,870 lines of definitions, A1–A12, T1–T7, all reductions, leakage declarations, host games and departures from referenced standards/functionality.
4. Implementation review of Rust-to-Lean translation, compiler macros/dispatch, untranslated code, randomness, storage, locking, clocks, fault handling, browser/WASM and application wrappers.
5. Threat-model and composition review for any use with OPAQUE, tokens, passwords, Privacy Pass or other applications.
6. Legal/provenance review of the paper, figures, parameter evidence, references, vectors and all direct/transitive dependencies.
7. Only after those gates: reproducible validation in a disposable, unprivileged, network-denied, secret-free environment with separately approved resource limits.

No source payload has been copied into this framework or downstream projects. No source or dependency was executed or installed. This initial triage does not confer security, legal or production clearance.

## Related canonical records

- [Source qualification](source-qualification.md)
- [Third-party dependency audit](third-party-dependency-audit.md)
- [Topic 000002 P-384/P-521 qualification](topic-000002-p384-p521-soundness-review.md)
- [Topic 000003 fast ML-KEM/ML-DSA qualification](topic-000003-fastpq-soundness-review.md)
- [Topic 000004 FrodoKEM qualification](topic-000004-frodokem-soundness-review.md)
- [Canonical research artifact schema](../../schemas/crypto-research-artifact.schema.json)
- [Framework tracking issue #5](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/issues/5)
