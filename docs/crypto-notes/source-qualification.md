# crypto-notes source qualification and integration contract

**Status:** inventory completed; technical and licensing qualification pending. This document records a source snapshot and integration boundaries. It does not endorse the cryptographic constructions or authorize their use in production.

## Source identity and snapshot

- Source: [Interested-Deving-1896/crypto-notes](https://github.com/Interested-Deving-1896/crypto-notes)
- Branch: `main`
- Tree commit: `a9d52cd52f439085d5bcb306a8c318cd258878e9` (initial release; 2026-12-22)
- Recursive Git tree: 54,740 entries: 50,550 blobs and 4,190 trees.
- Aggregate blob sizes: 535,256,474 bytes (about 510.5 MiB). GitHub repository metadata separately reports about 708,591 KB.
- Top-level content is licenses, README files, and `notes/`. The expanded path-level inventory identified 223 numbered directories under `notes/`: one index-only directory (`000000-readme`, containing a README) and 222 research-topic directories (`000001` through `000222`), including `notes/000001-threshold-ml-dsa/`; the earlier one-substantive-note characterization was incorrect. This is a directory/path inventory, not a complete semantic, legal, or byte-by-byte review of every topic.
- Topic `000001-threshold-ml-dsa` is a research study of threshold signatures that produce ordinary ML-DSA-65 signatures, with worked designs, requirements, soundness discussion, Rust implementations, Lean material, benchmarks, vectors, data and supporting scripts. It is the subject of the detailed soundness and generated-vector review recorded so far; the remaining 221 research-topic directories are distinct corpus entries and have not received equivalent depth of review.

This inventory is pinned to the tree SHA above. Re-run it whenever the source ref changes; do not treat the branch name as immutable provenance.

## Corpus shape observed

The truncated repository-wide recursive-tree response returned at least 716 Markdown files, 5,004 Rust files, 4,104 Python files, 42 C files, 21 Go files, 33,089 Lean files, 954 TOML files, 5,004 lock/config/data formats combined across several extensions, and 550 SVG files, plus extensive CSV/TSV/JSON/JSONL and binary-like benchmark/vector data. These are counts in a truncated response prefix, not complete corpus totals; topic-level subtree scans show that the returned root counts materially understate large areas such as the Lean subtree of topic 000001. Counts by filename extension are descriptive, not a semantic audit.

The note's requirements document describes a substantial Linux toolchain and resource footprint, including Rust, Python, Go, Lean, C/CMake and benchmark/timing tooling. It documents large disk and memory requirements for some subprojects. No repository code, build script, package installation, benchmark, test, proof, or binary was executed as part of this qualification.

## Licensing and provenance

The source README says the contents are dual-licensed under MIT or CC0 1.0, while explicitly excluding third-party material (including published test vectors) from that blanket statement. The MIT file attributes copyright to Anthropic PBC (2026). Therefore:

1. Preserve both license files and the source commit/tree identity for any permitted reuse.
2. Do not assume the corpus-wide MIT/CC0 grant covers third-party vectors, copied standards, papers, dependencies, generated assets, or other embedded material.
3. Before copying any file into another repository or distributing a package, record its path, blob SHA, origin, applicable license, required notices, and review result.
4. If per-file rights cannot be established, link to the source rather than copying the material.

The source README says pull requests and issues will not be accepted. These downstream integration issues are tracking records in the consuming repositories; no contribution to the source repository is proposed.

## Architecture ownership

| Project | Responsibility |
|---|---|
| Agnostic-Unified-AI-Agent-Framework | Own the shared research-ingestion contract, source identity, provenance, qualification states and cross-project integration map. |
| FSA / FSA-AI | Orchestrate read-only inventory, policy gates, evidence capture and reproducible review through existing FSA authorization, engine registry and workflow binding. Do not create a parallel authorization or runner system. |
| UAAPI | Define provider-neutral schemas for source metadata, artifacts, cryptographic capability claims and provenance. Do not become a competing ingestion-policy owner. |
| BDFS | Provide content-addressed storage, immutable/read-only snapshots, integrity manifests and isolated research workspace patterns. A digest proves byte identity only, not authorship, authenticity or cryptographic security. |
| KPort | Surface only curated, reviewed educational/reference content. Keep documentation distinct from executable packages; default-deny packaging of research code and scripts. |

## Required provenance record

Each candidate artifact should carry at least:

- source repository URL and immutable commit/tree SHA;
- source-relative path and Git blob SHA (plus a separately recorded SHA-256 content digest where useful);
- source branch/ref as descriptive metadata, never as the sole identity;
- artifact kind (research text, specification, source, test, vector, benchmark, generated data, dependency manifest, tool/script, image);
- declared license, third-party origin and attribution/notice obligations;
- review state, reviewer identity, review date and evidence links;
- technical scope and explicit limitations;
- allowed handling (link-only, metadata-only, copy-permitted, isolated-test candidate, rejected);
- downstream consumers and versioned change history.

## Qualification gates

1. **Inventory:** retain the complete recursive tree snapshot and summarize changes on every source update.
2. **Rights:** complete file-level and third-party licensing review before copying or redistribution.
3. **Technical review:** have cryptography specialists independently review the paper's assumptions, threat model, proofs, implementation correspondence, parameter choices, side-channel claims and attack surface. A source README's claims are not independent evidence.
4. **Reproducibility:** review toolchain pins, dependency lockfiles, build scripts, test vectors, benchmark methodology and environment assumptions. Execute only later in a disposable, unprivileged, network-denied environment after separate approval and a threat-model review.
5. **Security boundary:** treat the material as untrusted research, not production cryptography. Do not use it for key generation, signing, encryption, wallet/custody, authentication, protocol deployment or sensitive data until independently validated and explicitly approved.
6. **Publication:** publish only provenance-complete summaries and curated educational material; keep code and executable artifacts quarantined unless individually qualified.

## Initial disposition

- **Accept:** source metadata and pinned tree inventory as research provenance.
- **Link-only pending review:** the research note, papers, vectors, standards excerpts, implementations, benchmark data and generated artifacts.
- **Do not execute or package:** all source code, shell scripts, build/test tooling and binaries until isolated-environment qualification and separate authorization.
- **Do not claim:** production readiness, formal verification of the entire system, constant-time behavior across all targets, or security of any proposed construction based only on repository descriptions or stored proof/benchmark artifacts.

## Related work

- Framework tracking: [issue #5](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/issues/5)
- FSA tracking: [issue #1667](https://github.com/Interested-Deving-1896/fork-sync-all/issues/1667)
- UAAPI tracking: [issue #61](https://github.com/Interested-Deving-1896/unified-agnostic-api/issues/61)
- BDFS tracking: [issue #310](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/issues/310)
- KPort tracking: [issue #43](https://github.com/Interested-Deving-1896/kde-neon-editions/issues/43)

This document is an initial architecture and provenance baseline, not a security audit or approval to consume the research as a cryptographic dependency.


## First-pass reading of the research's own soundness boundaries

The pinned note's own `SOUNDNESS.md` materially narrows how its proof claims must be represented:

- It describes two Lean developments: model/reduction/refinement results, and machine-code results for four programs in two honest-majority Moulin forms on x86-64 and AArch64. The latter is not a proof for every Rust crate or every design.
- The note distinguishes kernel-checked theorems from paper arguments, tests, assumptions and trusted components. It explicitly says many protocol bounds are argued on paper and are not mechanically checked.
- Its assumptions include hardness of named problems, random-oracle idealizations, ideal draws/channels/arithmetic, bounded work/loops, refinement laws, caller/operator duties and processor-model assumptions. Its trusted base includes Lean/Mathlib and check scripts, premise-testing programs, standard transcriptions, Charon/Aeneas/Rust tooling and processor models.
- Rust-to-Lean correspondence depends on translation and stated laws; the note says some laws are checked against code only by inspection. Timing is covered by tests for crates, not a general theorem. The machine-code results rely on a processor model and assumptions about timing.
- Operational rules are security-critical: fresh randomness, non-reused nonces, approvals, counters, protected state, rollback/cloning resistance, key erasure and committee binding. A correct proof under a model does not prove an operator will follow these rules.

Accordingly, store proof status per theorem/design/artifact with its exact assumptions and trusted base. Never collapse “Lean files exist” into “the implementation is formally verified” or “constant-time”. A cryptography specialist must independently assess the reduction chain and implementation claims before any downstream security reliance.


## Machine-readable shared contract (schema v1.0.0)

The canonical artifact record is defined in [`schemas/crypto-research-artifact.schema.json`](../../schemas/crypto-research-artifact.schema.json), with a minimal metadata-only example in [`fixtures/crypto-research-artifact-minimal.json`](../../fixtures/crypto-research-artifact-minimal.json). Downstream consumers should reference this schema rather than independently redefining field names or assurance semantics.

The schema deliberately separates immutable source and artifact identity, licensing review, research capability metadata, scoped evidence claims, independent review state, and handling disposition. A schema-valid record is only structurally complete: it is not a license grant, cryptographic validation, security approval, or authorization to execute/copy/promote an artifact. Unknown or unreviewed states remain explicit; no repository-level `verified` flag is defined.

The fixture identifies the source README by its observed Git blob SHA and keeps it link-only/unreviewed. It is not a blanket representation of all files in the source corpus. The PR adds a least-privilege GitHub Actions workflow that installs the pinned `jsonschema==4.23.0` validator and runs `scripts/validate_crypto_research_artifact.py` on relevant pull-request changes. That check validates the schema meta-schema and fixture conformance; it does not validate source authenticity, license rights, cryptographic claims, or production suitability.


## Partitioned structural census update (2026-12-30)

The pinned notes tree contains 223 numbered directories: `000000-readme` is an index-only directory containing one README, and `000001` through `000222` are 222 research topics. All 222 research-topic path inventories are now complete: 221 topic trees returned complete recursive responses, while the oversized `000001-threshold-ml-dsa` tree was fully enumerated by partitioning its 14 immediate child trees (including all 82 children of its Lean subtree). Topic `000012-pq-zcash` returned 22,333 blob entries totalling 239,548,361 bytes. The corpus-wide recursive GitHub tree response is itself truncated, so its returned 54,740 entries / 50,550 blobs are not a complete repository inventory. The path census surfaced numerous Cargo, Go, Python and Lean manifests/toolchains and build files across topics, but did not resolve dependencies or establish an SBOM, legal clearance, or technical qualification. See the expanded structural census in third-party-dependency-audit.md. All topics remain link-only/metadata-only pending artifact-specific review.


## Lean subtree enumeration update (2026-12-30)

The initial recursive response for `000001-threshold-ml-dsa/lean` was truncated. This has now been resolved for path enumeration: the Lean root contains 82 immediate child directories and 16 direct blobs, and all 82 child directories were fetched individually with complete recursive responses. The `ties/` subtree alone contains 23,148 entries / 21,278 blobs / 264,056,625 bytes. The Lean subtree's path inventory is now complete, but its file-content, semantic, dependency, provenance and legal review is not. See the updated third-party dependency audit for the pinned Lake dependency and license-path findings.


## Additional topic-level soundness qualification: 000003 (2026-12-31)

A static review of `000003-fast-mlkem-mldsa` is now recorded in [topic-000003-fastpq-soundness-review.md](topic-000003-fastpq-soundness-review.md). The note's 57 Lean claims concern specified C/assembly targets under formal models and explicit contracts; the source itself says these claims make no claim about ML-KEM/ML-DSA hardness or security, while compiled C machine code, processor detection and the Rust crate are tested rather than proved. Its own documentation assigns security-critical obligations to callers, including fresh randomness, correct `mu` construction, private/precomputed-key integrity, clearing, target/flag compatibility and exact build/link options. The source also identifies sampler termination/bounds and probability estimates that are assumptions or calculations rather than Lean theorems.

This is a topic-specific static reading, not independent specialist validation. It does not supersede the corpus-wide disposition: all research remains link-only/metadata-only pending artifact-level rights review and independent technical qualification. No source, dependency, proof, build, test, fuzzing or benchmark was executed or installed.


## Additional topic-level soundness qualification: 000002 (2026-12-31)

A static qualification of `000002-fast-p521-p384` is recorded in [topic-000002-p384-p521-soundness-review.md](topic-000002-p384-p521-soundness-review.md). It records the pinned source objects and distinguishes mathematical/source-level Lean claims from compiled-code behavior, the processor model's conditional constant-time claim, trusted parsers/translators/compilers, and tested or unproved behavior. It also records caller obligations for random seeds and nonces, protected curve/key/peer tables, memory layout, clearing, signals, SSBD/DIT and processor-specific builds. The source expressly says the proofs do not establish ECDH/ECDSA scheme security and do not prove whole exported Go functions constant-time.

This is a bounded static reading, not independent cryptographic, formal-methods, compiler/architecture or legal approval. The full proof/test environment and source-authored performance claims were not reproduced. No source/dependency was executed or installed; no build, test, proof, fuzz, mutation, benchmark or timing run occurred.


## Additional topic-level soundness qualification: 000004 (2027-01-01)

A static qualification of `000004-fast-frodokem` is recorded in [topic-000004-frodokem-soundness-review.md](topic-000004-frodokem-soundness-review.md). It distinguishes the source's 40 assembly-routine theorem set, Lean/Aeneas and Verus Rust-source claims, bounded Kani wrapper checks, tested compiled-Rust properties and processor-dependent timing assumptions. The source explicitly says its claims make no statement about FrodoKEM security. The qualification also records key-authentication, public-key validation, randomness, KDF/context-binding, ephemeral-set usage-count and supported-platform obligations.

The source's timing discussion includes uncovered speculative effects and application-level controls; its reported multi-processor timing tests and performance figures were not reproduced. The note's vector documentation names Botan 3.13.0 and liboqs 0.15.0 plus locally derived cases; source-family provenance and notices remain separate review items.

This is a bounded static reading, not independent cryptographic, formal-methods, compiler/architecture or legal approval. No source/dependency was executed or installed; no build, test, proof, fuzz, mutation, benchmark or timing run occurred. No source payload was copied.


## Additional topic-level soundness qualification: 000006 (2027-01-01)

A bounded static qualification of `000006-faest` is recorded in [topic-000006-faest-threshold-soundness-review.md](topic-000006-faest-threshold-soundness-review.md). The source distinguishes Lean models/proofs, a proved Rust single signer and verifier under stated conditions, and the remaining code linked by tests. It explicitly identifies the random-oracle composition gap between the fixed-hash MPC theorems and random-oracle single-signer theorems, heuristic application of ideal-cipher values to AES, and unmodeled runtime/timing behavior.

The review highlights critical operational rules against key leakage: one parameter set per key, local public-key derivation/validation, unique signing randomness and least-admissible counter handling, and avoidance of all-zero deterministic randomness. Potluck presignatures are one-time and require quorum-overlap, identity, fresh-seed/key, unique-session and no-rollback guarantees. The honest-majority MPC and model/listing/code divergences remain part of the trust boundary.

This is bounded static documentation/manifest inspection, not an independent cryptographic, formal-methods, MPC, implementation or legal audit. No source/dependency execution or installation, build, tests, proofs, fuzzing, mutation, benchmarks or timing runs occurred; no source payload was copied.