# Topic 000003: fast ML-KEM, ML-DSA and SHA-3 — static qualification

**Disposition:** link-only / metadata-only. Independent cryptographic, implementation, legal and reproducibility reviews remain pending. This document records a static reading of the pinned source and its own claims; it is not a security audit, certification, or production approval.

## Immutable source identity

- Repository: https://github.com/Interested-Deving-1896/crypto-notes
- Commit/tree: `a9d52cd52f439085d5bcb306a8c318cd258878e9`
- Topic: `notes/000003-fast-mlkem-mldsa/`
- README blob: `d71d69fd34d5419c8c8d8dc62f3ca3c67cae0930`
- SOUNDNESS.md blob: `126e0ac804544407c20583518ec7ce77d49c6505`
- REQUIREMENTS.md blob: `8df2a12e1dee8c058257aa9d4e0d0af452c12cf1`
- C/Rust implementation README blob: `a8eb01a52926d37dafd2ca814543f2ac3e49f51a`
- Lean README blob: `69dde68c812bee5484d217c0f47a56485ab9f82c`
- Lean Lake manifest blob: `fbae97413517eaa16e8d791a4492d0f7b06dcc54`
- Lean toolchain blob: `ba8ebf2dbaf6a668cd2a0e086186d6d569b69ff5`
- Cargo.toml blob: `a1cbfe1f54b393ee215d7b80c7cc2e99fd6dbdff`
- Cargo.lock blob: `7ccb5c8ed040cdb80be85a8235a3a7d4d894059a`
- Vector source-digest manifest blob: `cab73a2d5044b2745f9b372b2af65a54b9be30f3`
- Vector README blob: `2640330643e3a522f45df28856eb54e04615a832`
- Wycheproof license blob: `7a4a3ea2424c09fbe48d455aed1eaa94d9124835`

All observations below refer to these immutable source objects, not the mutable `main` branch.

## What the topic describes

The README describes C implementations of ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SHA-3 (FIPS 202), with portable C and assembly variants for x86-64 and AArch64. The Rust crate wraps the C sources. The note reports performance comparisons and a Lean development concerning functional behavior, memory bounds and specified leakage.

Those are source-authored descriptions. This review did not reproduce the performance figures, build any target, inspect every assembly routine, or execute the Lean development.

## Proof claims and their exact limits

The topic's `SOUNDNESS.md` says its Lean development contains 57 claims across 63 functions and nine targets. It describes proofs about the C text and assembly under formal models of C, x86-64 and AArch64. The source explicitly limits the conclusions:

- The proofs take contracts, standards transcriptions, processor/language models, preprocessing/parsing and calling conventions as trusted inputs/components.
- The claims do not assume a hard problem and make **no claim about the security of ML-KEM or ML-DSA**.
- The machine code compiled from the C—including stack behavior—is tested but not proved. Processor detection in `cpu.c` and the Rust crate are also tested, not proved by these claims.
- The C/assembly proof applies to the stated target files, configurations, valid-call preconditions and model; it is not a blanket proof of every build configuration, compiler output, platform or downstream integration.
- The proof development's treatment of leakage is conditional on the formal processor model and its stated observer. The Lean README says timing independence for operand values hidden by the model is assumed and has only been measured.
- The paper's step from the permitted trace to secrecy is an argument, not simply a consequence that can be generalized to every caller, key-management environment or deployment.

### Important protocol/API conditions visible in the source

- The caller supplies random bytes. The source says key-generation seeds and ML-KEM encapsulation randomness must be secret and fresh for every operation.
- The caller must compute and validate message representatives correctly for the `_mu` functions; those functions accept arbitrary 64-byte `mu`. For HashML-DSA, the caller computes the message hash and the library does not check the OID or digest.
- Encoded private keys require integrity protection. The README warns that changing ML-DSA `rho` while retaining other key material can cause two signatures to reveal `s1`.
- Stored precomputed keys require integrity protection and must be used only with compatible builds, targets and processor flags. The library checks only the tag described by the README.
- The caller owns clearing random bytes, keys, precomputed keys and hash states.
- Build/link options are security-relevant. The README calls out `-fwrapv`, `-fno-lto`, stack-clash protection, fixed registers on AArch64, address-load post-processing for some GCC builds, and immediate binding or static linking on ELF to avoid lazy-loader register spills outside the clearing area.
- The contracts require valid buffer sizes/alignment, writable/disjoint output buffers, initialized inputs, correct lengths and library-produced precomputed keys. The models are single-threaded and assume buffers are not concurrently changed.
- ML-KEM matrix sampling termination is an explicit assumption. ML-DSA sampler and signing-attempt bounds can cause rejection; the source's probability calculations are not Lean-proved. It says the bounds exceed the corresponding FIPS 204 appendix C bounds, and its signing probability estimate relies on assumptions about generated keys and attempt independence.

These details make caller integration, build flags, randomness, key storage, memory clearing and operational discipline part of any future assurance case. A correct theorem under the source's contracts does not prove these obligations are met by an integrator.

## Dependency and toolchain inventory (static declarations only)

- `code/Cargo.toml` describes package `fastpq 0.1.0`, edition 2021, Rust minimum 1.82, and no Cargo dependencies in the inspected lockfile. The implementation README says the crate is `no_std`, wraps the C sources and invokes a C compiler from its build script.
- `lean/lean-toolchain` pins Lean `v4.34.1`.
- `lean/lake-manifest.json` pins Mathlib at `d13f23b723b8a846827a245b89c10fc7d3f11612`, and community dependencies plausible, LeanSearchClient, import-graph, ProofWidgets4, aesop, quote4, batteries and lean4-cli at explicit revisions. It also declares local path dependencies on the sibling `000015-processor-model/lean` and `000014-standards/lean` projects.
- `REQUIREMENTS.md` documents Ubuntu 24.04 toolchains, C/C++ build tools, Rust, Lean/Mathlib, Python, cross-compilers, QEMU and additional tools for full proof, fuzz, mutation and timing levels. It describes external comparison harnesses that additionally use Go, Zig and other libraries.
- The vector README says the C library, crate and Lean contracts pass 7,816 cases, based on stored results and a `record.sh` workflow. This is a claim in the source documentation; it was not reproduced here.

This is a direct-manifest/toolchain inventory, not a resolved SBOM, vulnerability review, license scan or build reproducibility result. No dependency resolution, package manager, build script, test, proof, fuzz run, mutation run, benchmark or timing experiment was performed.

## Test-vector provenance and licensing

The vector README identifies three published-vector families:
- NIST ACVP-Server inputs, with a declared source commit `975de31eb83d`;
- NIST CAVP SHA-3/SHAKE response files;
- C2SP Wycheproof `testvectors_v1`, commit `3fa63dd0344a`, with an adjacent `LICENSE.wycheproof`.

It also describes locally constructed edge and rare-case vectors generated by Python scripts. The source's `sources.sha256` file records digests for the listed upstream inputs. The separate cross-topic audit has byte-verified the 21 ML-KEM/ML-DSA JSON inputs in topic 000003 against the exact C2SP/Wycheproof upstream commit and records the six corpus Wycheproof license files as identical to the upstream license blob. These comparisons establish the recorded byte identities, not semantic correctness, complete legal mapping for all transformed data, or approval to redistribute every vector family. NIST CAVP and ACVP notices/terms must be assessed for their particular data and transformations; the Wycheproof Apache-2.0 license does not cover the NIST data.

## Risk and handling disposition

| Area | Current disposition |
|---|---|
| Research text and performance claims | Link-only; claims not independently reproduced |
| C/assembly/Rust implementation | Do not execute, build, package or use as a dependency pending specialist review and isolated execution approval |
| Lean proof artifacts | Link-only; theorem scope, assumptions and trusted base must accompany any claim |
| NIST/C2SP vectors | Preserve per-family provenance and notices; no blanket redistribution clearance |
| Benchmarks/timing results | Treat as source-authored results, not reproduced evidence |
| Downstream production use | Not approved |

## Review work still required

1. Independent cryptographic review of the implementation, proof statements, assumptions, standards transcription and permitted-leakage argument.
2. Independent compiler/architecture review of the C/assembly correspondence, build flags, ELF binding, processor dispatch and stack-clearing claims.
3. Legal review of NIST ACVP/CAVP material, C2SP vectors, local transformations, third-party assets and all dependency licenses/notices.
4. Reproducible validation in a disposable, unprivileged, network-denied, secret-free environment after a separately approved threat model and runner are available.
5. Verification that downstream callers actually satisfy randomness, `mu`, key integrity, alignment, clearing, target selection and storage obligations.

Until those reviews are complete, topic 000003 remains research material only. No source payload has been copied into this framework or any downstream project.

## Related canonical records

- [Source qualification](source-qualification.md)
- [Third-party dependency audit](third-party-dependency-audit.md)
- [Generated-vector provenance audit](generated-vector-provenance-audit.md)
- [Canonical research artifact schema](../../schemas/crypto-research-artifact.schema.json)
- [Framework tracking issue #5](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/issues/5)
