# Topic 000006: FAEST and Potluck threshold signing — static soundness qualification

**Disposition:** research/link-only; no implementation, packaging, signing service or production use approved. This is a bounded static qualification of pinned source documentation and selected manifests. It is not an independent cryptographic, formal-methods, MPC, implementation, architecture or legal audit.

## Immutable source identity

- Repository: https://github.com/Interested-Deving-1896/crypto-notes
- Pinned commit: `a9d52cd52f439085d5bcb306a8c318cd258878e9`
- Topic: `notes/000006-faest/`
- Topic tree: `1b4e388582944b0c66713bd8b07390f802e07835`
- README blob: `d82d39227f13a57cb63c5ffaa5de7e261da968f5`
- SOUNDNESS.md blob: `91a87528d326a43f5c5ef184ed105af20f25890b`
- REQUIREMENTS.md blob: `1a08646cb0be89bf5ac53a4a7e91c25f9c5e47da`
- Lean README blob: `ce581ba51478ab0d3b031252d9a0615f2a1c3a70`
- Potluck Rust README blob: `27e9ae76c1ed3e0dc3041bb9d72c5b468ac1f84e`
- Potluck Rust Cargo.toml blob: `b164a2dd4166cbfd9e228244f83a5e0d473cbb8a`
- Potluck Rust Cargo.lock blob: `67271ecdeac1e4bc4c30f0d526b02148676a511f`
- Python requirements blob: `f14c29c38b8bb74c7b72dd53f004380a447208f5`

## What is described

The note concerns FAEST v3 and a modified FAEST′ variant that moves message binding into the last Fiat–Shamir challenge to permit advance threshold presignature computation. Potluck is an honest-majority MPC threshold-signing protocol for FAEST′. The note also includes a separate FAEST security proof and a paper on Schnorr analogues.

The source says its Lean development proves models of FAEST v3, FAEST′ and Potluck; the single signer and verifier in Rust are proved equal to models when given their coins; the rest of the implementation is linked to models by tests. It reports 519 Lean statements (263 results and 256 supporting games/models/hypotheses) in approximately 180,000 lines, and no `sorry`, added axiom or `native_decide`. Those are source descriptions, not an independent reproduction or review.

## Assurance scope and explicit gaps

The source's SOUNDNESS.md states three central gaps:
1. Potluck MPC theorems fix the hash function, while single-signer theorems idealize it as a random oracle; combining them relies on the random-oracle heuristic.
2. Security-level values are proved for an ideal cipher or are heuristic; applying them to AES is also heuristic.
3. Formal claims concern Lean models. Only the Rust single signer (given coins) and verifier are tied to those models by proofs; the rest of the code is tested.

The Lean project models no processor or programming language. It imports AES and SHAKE transcriptions from topic 000014 and transcribes FAEST from its specification. Model/game correspondence depends on reading, tests, explicit statements and proofs connecting definitions to outside references. Runtime and timing are not formalized. Results without Lean counterparts include resharing, universal composability of Potluck, repairs to parts of the specification's proofs, and the Schnorr-analogue constructions.

The source explicitly places multiple keys, cross-parameter-set/cross-scheme use, free precomputation, side channels and faults outside the security games. It also states that the honest Potluck parties must draw fresh seeds and keys, never reuse a session identifier, never roll back to an earlier state, and that the owner of an imported key is never corrupted. End-to-end theorems do not cover key import inside MPC, resharing, or direct signing with a real MPC.

## Critical signer and key-lifecycle requirements

The README identifies four rules; the first three address tested key-leaking misuses:

1. **One parameter set per key.** Fast and small parameter sets at a level share key formats. Deterministically signing under both can create two openings of overlapping trees. If a key is reused across parameter sets, the source recommends binding the set into signer randomness; the theorem assumptions otherwise require one set per key.
2. **Derive and validate the public key locally.** Regenerate the public key from the secret key using the signer's own stored (x), or verify every signature before release. A mismatched public key can cause a secret-dependent coefficient to be exposed; the source reports a key-recovery path in five calls for FAEST-EM-128f. FAEST′ signers must compute the public-key digest themselves. Signature verification is not a universal fault defence.
3. **Use the least admissible counter and enforce unique randomness.** Repeated signing randomness combined with different admissible counters can open the same tree twice. Racing threads, caller-supplied randomness, deterministic signing and birthday repetition are identified risks. The source notes a fresh 128-bit value repeats after roughly (2^{64}) signatures on one message.
4. **Do not use all-zero deterministic randomness.** The source recommends replacing it with stored secret uniform randomness independent of the key; it reports a much lower quantum security figure for the all-zero case.

These are security-critical operational conditions, not optional API preferences. They require durable, concurrency-safe, rollback-resistant enforcement and independent review of all signing entry points.

## Potluck presignature lifecycle and MPC assumptions

- Presignatures are one-time: no presignature may be used for two messages. The protocol requires agreed-message, fixed-quorum and quorum-overlap rules, with the exact application-side recordkeeping obligations described in the source.
- The MPC assumes an honest majority and rejects committees smaller than (2t-1). The protocol's security games assume static corruptions and private/authenticated channels for most traffic, as well as agreement on participant identities.
- Parties must not repeat seeds/keys, reuse session identifiers or roll back state. Presignature reuse prevention and cross-quorum consistency must survive crashes, concurrent requests, backups/restores and hostile coordinators.
- The source describes a one-time presignature store and quorum rules, but the security games do not automatically provide a durable distributed state service. The application must implement the relevant single-use and identity guarantees.
- Fault and abort handling is not equivalent to identifying a malicious participant; the Rust README describes abort without identifying who misbehaved for Potluck.

## FAEST′ message-binding and quantum caveats

FAEST′ moves message binding into the third challenge and changes the verifier at three points. The note gives a classical message-bound argument under random-oracle assumptions. For quantum forgers, it reports only a generic bound based on collisions in a 128-bit challenge, ending near (2^{43}) queries. This must not be presented as an unchanged quantum guarantee or as a drop-in protocol upgrade. Separate keys/algorithm identifiers, version negotiation and cross-scheme domain separation require review.

## Trusted assumptions and model/code mismatches

The source enumerates assumptions A0–A9, including one-wayness/pseudorandomness, many-key AES/tree hiding, second-preimage resistance, challenge-vector unpredictability, SHAKE PRF/collision resistance, AES-CTR multi-key pseudorandomness, authenticated/private channels and single-use presignatures. Some assumptions are difficult to falsify efficiently or are argued/heuristic; some quantitative levels depend on ideal-cipher values or reductions with large losses.

SOUNDNESS.md also records model/listing/code divergences:
- The Lean circuit for constraints has roughly a quarter more products than code.
- Some masked-product message ordering differs; the claimed equivalence is argued.
- Layer cuts and stream-length bounds differ from code paths; some values are measured rather than bounded.
- Larger-committee stream layout is a model setting and was tested for programs tried; code layout equivalence is partly argued.
- Some protocol steps have paper arguments but no listing.

The source reports additional limits for fault scope, timing and side channels; these must be evaluated against each deployment threat model. Statistical or functional tests do not establish universal constant-time behavior or resistance to physical faults.

## Declared toolchain and dependency evidence

The inspected Potluck workspace manifest declares edition 2024, Rust 1.89 minimum, local workspace crates and no external workspace dependencies in that root manifest. The lockfile is primarily a workspace-local crate graph; this excerpt is not a complete per-crate dependency or license inventory.

The source requirements declare Python 3.11–3.13 with cryptography 51.0.1, mpmath 1.4.1, numpy 2.2.6, and figure-only pillow/playwright; Rust 1.89+ with toolchain 1.99.0; Lean 4.34.1 plus Lean 4.35.0 for kernel cross-checks; and tools including Charon/Aeneas, QEMU, Valgrind, cargo-fuzz, Miri, cargo-mutants, OpenSSL, PARI/GP, compilers and reference FAEST code. The Lean project imports topic 000014. The root requirements also call out substantial proof and test resource requirements.

These are declared prerequisites only. This review did not resolve or install dependencies, inspect every crate manifest/lockfile, run a license/vulnerability scanner, or reproduce the toolchain.

## Performance and evidence boundaries

The README and Potluck Rust documentation report specific LAN/WAN timings, traffic, round counts, memory and CPU measurements on an emulated network and named AMD hardware. They are source-authored benchmarks, not independently reproduced results or general service SLAs. The source itself says some signing-time differences are comparable to run-to-run variation.

No build, test, proof, fuzz, mutation, taint, differential test, benchmark, timing experiment, reference implementation, paper PDF or cryptographic attack reproduction was run or installed during this review.

## Handling disposition

| Material | Disposition |
|---|---|
| FAEST v3 / FAEST′ specifications and papers | Link-only; separate independent cryptographic and standards review |
| Lean models and proofs | Link-only; theorem scope, A0–A9, model correspondence and heuristic assumptions must accompany claims |
| Rust single signer and verifier | No production use; proof is conditional on models/coins and selected primitives |
| Remaining Rust/Python/MPC code | Do not execute, package or deploy pending independent implementation and MPC review |
| Potluck presignatures and key shares | No deployment; one-time, quorum, fresh-randomness, no-rollback and session-ID requirements require durable enforcement |
| Side-channel/fault claims | No general guarantee; separate processor, compiler and physical fault review required |
| Benchmarks | Source claims only; not reproduced |
| Dependencies, papers, vectors, figures and other third-party materials | No blanket legal/redistribution clearance; per-artifact provenance and notice review remains open |

## Required independent review gates

1. Cryptographic review of FAEST v3 and FAEST′, challenge/message binding, parameter sets, classical and quantum bounds, AES assumptions and cross-scheme use.
2. MPC review of Potluck, honest-majority model, corruption timing, channels, session identifiers, presignature one-time enforcement, quorum overlap and abort behavior.
3. Formal-methods review of theorem statements, A0–A9, all models, the model/listing/code differences, random-oracle composition gap and trusted base.
4. Implementation review of every signer entry point, randomness, counters, parameter-set binding, public-key derivation, key import, concurrency, storage, backups, rollback and fault handling.
5. Compiler/architecture/side-channel review of assembly, runtime CPU selection, timing, speculative effects, memory clearing and physical fault assumptions.
6. Legal/provenance review of the three papers, figures, references, vectors, reference implementation and all direct/transitive dependencies.
7. Only after the preceding gates: approved reproducible validation in a disposable, unprivileged, network-denied, secret-free environment.

No source payload has been copied into this framework or downstream projects. No source/dependency was executed or installed. This qualification does not confer cryptographic, legal or production clearance.

## Related canonical records

- [Source qualification](source-qualification.md)
- [Third-party dependency audit](third-party-dependency-audit.md)
- [Topic 000002 P-384/P-521 qualification](topic-000002-p384-p521-soundness-review.md)
- [Topic 000003 fast ML-KEM/ML-DSA qualification](topic-000003-fastpq-soundness-review.md)
- [Topic 000004 FrodoKEM qualification](topic-000004-frodokem-soundness-review.md)
- [Topic 000005 Sylvanite initial risk triage](topic-000005-sylvanite-initial-risk-triage.md)
- [Canonical research artifact schema](../../schemas/crypto-research-artifact.schema.json)
- [Framework tracking issue #5](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/issues/5)
