# Topic 000004: Fast FrodoKEM — static qualification

**Disposition:** research/link-only and metadata-only. This is a bounded static reading of the pinned source's own documentation and selected manifests. It is not an independent cryptographic audit, formal verification, compiler/architecture assessment, legal opinion, certification or production approval.

## Immutable source identity

- Repository: https://github.com/Interested-Deving-1896/crypto-notes
- Pinned source commit: `a9d52cd52f439085d5bcb306a8c318cd258878e9`
- Topic: `notes/000004-fast-frodokem/`
- Topic tree: `64ca8696be4683533535c6996ef973d395b424b7`
- README blob: `7a5a2e321e227ac05a5d47612639eae1310b642f`
- SOUNDNESS.md blob: `a0ee199e07e31702e4aba7153040b43a045daf8d`
- REQUIREMENTS.md blob: `54d191a671a778b42d913960658403be6cb287d5`
- Rust toolchain blob: `7499af1bd85411697544cf7dcedd45a5e400eeb7`
- Cargo.toml blob: `96e7148783cf923b7820c6a2a56ef6813fe915b0`
- Cargo.lock blob: `fe81a61eb0a15a017fda75a1bd683750cd8673ac`
- Lean toolchain blob: `ba8ebf2dbaf6a668cd2a0e086186d6d569b69ff5`
- Lean/Rust overview blob: `2a5253c74e32213766e05590c17a25bc4111e65d`
- Vector README blob: `43bedd9a9598c1367ae5d1fe9e34b718078e3b37`

All observations below refer to these immutable source objects, not the mutable `main` branch.

## What the topic describes

The note presents `fastfrodo`, a Rust crate built around 40 x86-64 and AArch64 assembly routines, implementing twelve parameter sets of FrodoKEM version 03 of the cited Internet-Draft. The described optimizations fuse AES matrix expansion with multiplication, share public-seed-dependent AES rounds, use a Winograd inner-product identity on selected AMD processors, and overlap SHAKE work.

The README reports performance results, including a FrodoKEM-976-AES encapsulation result on a Zen 5 server core. These are source-authored benchmark claims, not reproduced measurements. The implementation has no portable fallback: the README specifies little-endian 64-bit Linux on x86-64-v3 with AES-NI or Neoverse N1 and later, with runtime selection of newer processor routines. The parameter-set draft/version and platform requirements must remain attached to any description; do not generalize the note to all FrodoKEM variants, processors or standards profiles.

## Proof claims and their limits

The source's SOUNDNESS.md describes four Lean theorems for each of 40 assembly routines: functional correctness under conditions, memory/address/jump safety, satisfaction of contracts consumed by the Rust proofs, and stack-frame behavior. It describes Rust-source proofs in Lean over an Aeneas translation and in Verus, plus bounded Kani checks of slice wrappers.

The source itself explicitly states that the claims say nothing about the security of FrodoKEM. Additional limits include:

- The assembly theorems are relative to the stated processor model, code placement, input/count bounds, memory-region separation, stack and table preconditions. They are not a proof of every compiler output, platform, caller or deployment.
- The Rust proofs rely on the correctness and scope of Charon/Aeneas translation, Verus transcription, generated Lean specifications/contracts, Rust toolchain and support code for randomness, feature detection and wiping. Verus claims additionally rely on Z3 rather than Lean-kernel checking.
- The model and trusted base include processor/language semantics, standards transcriptions, parser/translation paths, feature detection, random-source support and other code. The source's own list should accompany any assurance claim.
- Compiled Rust is tested for secret-dependent branches/addresses and residual secrets; those are not equivalent to a proof of the compiled binary's behavior.
- Constant-time claims are conditional on instruction timing. The source records operand-dependent timing concerns, unlisted instructions and processor-specific mitigations. It says some mitigations are tested but not proved and some effects remain unaddressed.
- The source reports statistical timing tests on twelve processors that detect no input dependence for complete operations down to stated limits, but also reports differences up to 0.2% in single routines/short functions on Zen 5 and Granite Rapids. Absence of a detected difference is not proof of constant-time behavior.
- The source identifies data-dependent prefetcher concerns and speculative store bypass as not covered by its theorems; one load/store-bypass effect is not tested. It also relies on processor-specific controls and application configuration.
- C9 takes a noise-bound condition as a hypothesis, with a failure probability taken from the designers' analysis. This is not an unconditional theorem about all possible inputs or an independent validation of the parameter analysis.

## Security-critical caller and operational obligations

The README explicitly assigns these duties to callers/operators:

- Authenticate stored private keys. The encoded key loader does not verify that the secret matrix belongs to the public key; alteration can expose the matrix. The loader's checks do not authenticate every private-key component.
- Validate public-key provenance and protocol context. The implementation checks public-key length alone; a degenerate public key can allow an attacker to compute the shared secret. Bind the shared secret through a KDF to identities, public key and transcript as the source recommends.
- Use the supported secure random source. If replacing `getrandom`, every byte must be filled with fresh output from a secure generator seeded by the operating system, including correct behavior across threads and forks. The crate does not detect repeated draws.
- Track parameter-set/key usage externally. The six eFrodoKEM sets with public keys that may see 256 or more ciphertexts are restricted by the cited draft; key bytes do not encode their set and may be reloaded. The caller must enforce set selection and ciphertext-use counts and must not reload long-lived keys under those sets.
- Respect platform, feature, build and runtime-dispatch requirements. Do not treat the crate as portable to unsupported processors or operating systems.
- Treat the source's timing caveats and application-level speculative-store-bypass controls as deployment constraints, not optional performance tuning.

Failure to meet these obligations can invalidate the conditions under which the source's formal statements are presented.

## Dependency and toolchain inventory (static declarations only)

- The inspected Cargo manifest declares `fastfrodo` as a non-published edition-2024 crate with direct runtime dependency `zeroize 1.9.0`; test dependencies are `aes 0.8.4`, `sha2 0.10.9` and `sha3 0.10.8`.
- The lockfile resolves the inspected graph to versions including zeroize 1.9.2, aes 0.8.4, sha2 0.10.9, sha3 0.10.9, digest 0.10.7, keccak 0.1.6, cipher 0.4.4, cpufeatures 0.2.17, libc 0.2.191 and their listed transitive dependencies. A lockfile is not a license inventory or vulnerability assessment.
- `rust-toolchain.toml` pins Rust 1.99.0; the requirements document separately names Rust 1.99.1 for Verus-related checks and nightly-2026-11-14 for Miri/fuzz work.
- The Lean project pins Lean 4.34.1; requirements also name Lean 4.35.0 for kernel checks. Lean/Mathlib, Aeneas, Charon, Verus/Z3, Kani, QEMU, Valgrind, cross-compilers, LLVM/Clang, fuzz/mutation tools, Botan, liboqs and Python are among the declared validation tools and sources.
- The source requirements identify substantial platform-specific and multi-stage checks. These are declared prerequisites, not evidence that the tools were installed or checks reproduced in this review.

This is a manifest/lockfile and requirements-document inventory only. No package resolution, install, license scanner, vulnerability scan, source execution, build, test, proof, fuzz, mutation, benchmark or timing experiment was performed.

## Test-vector provenance and licensing

The vector README describes 90 checked-in blocks: 36 Botan known-answer cases, six liboqs response-file references, and 48 locally derived rejected/changed-ciphertext cases. It identifies Botan 3.13.0 and liboqs 0.15.0 as upstream sources, and describes two larger optional checks over 300 Botan cases and 600 liboqs response cases. The regeneration script uses both source trees and Botan to derive additional cases.

The README states Botan is BSD-2-Clause and liboqs is MIT-licensed. Those upstream project licenses do not automatically resolve the rights or notice obligations for every copied or transformed vector, generated block, reference implementation, NIST-derived input, figure, benchmark artifact or dependency. The topic's vector README does not, by itself, provide a complete per-file attribution/notice map. The exact upstream input bytes, regeneration script, transformations and required notices still need independent provenance/legal review.

No vector regeneration, reference implementation, source checkout or test was executed. The 90-block and optional full-set figures above are source documentation claims, not independently reproduced inventory counts.

## Handling disposition

| Material | Disposition |
|---|---|
| Research note, algorithms and performance claims | Link-only; source-authored claims not independently reproduced |
| Assembly, Rust and support code | Do not execute, package or use as a production dependency pending independent review and separately approved isolated validation |
| Lean/Verus proofs and processor model | Link-only; theorem scope, assumptions, trusted base and solver/translation dependencies must accompany claims |
| Timing/constant-time claims | Conditional and processor-specific; not a general constant-time guarantee |
| Botan/liboqs/NIST and locally derived vectors | Preserve per-source provenance and notices; no blanket redistribution clearance |
| Production FrodoKEM use | Not approved |

## Required independent review

1. Cryptographic review of the FrodoKEM draft transcription, parameter sets, KEM API, key validation, key authentication, randomness, KDF/context binding and ephemeral-set usage restrictions.
2. Formal-methods review of Lean/Verus theorem statements, Aeneas/Charon translation, contracts, processor model, Z3 reliance, Kani bounds and trusted base.
3. Compiler/architecture review of all assembly routines, runtime dispatch, processor timing, speculative effects, memory clearing and application-level mitigations.
4. Legal/provenance review of Botan, liboqs, NIST-derived material, transformed vectors, generated assets, figures and dependency licenses/notices.
5. Reproducible validation in a disposable, unprivileged, network-denied, secret-free environment after an approved threat model and runner are available.

Until these gates are satisfied, topic 000004 remains research-only. No source payload has been copied into this framework or any downstream project.

## Related canonical records

- [Source qualification](source-qualification.md)
- [Third-party dependency audit](third-party-dependency-audit.md)
- [Topic 000002 P-384/P-521 qualification](topic-000002-p384-p521-soundness-review.md)
- [Topic 000003 fast ML-KEM/ML-DSA qualification](topic-000003-fastpq-soundness-review.md)
- [Canonical research artifact schema](../../schemas/crypto-research-artifact.schema.json)
- [Framework tracking issue #5](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/issues/5)
