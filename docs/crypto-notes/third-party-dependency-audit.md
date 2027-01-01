# crypto-notes third-party material and dependency audit (partial)

**Status:** targeted source-file inspection completed for the pinned snapshot; full file-level rights and dependency-license clearance remain **incomplete**. This is a provenance and risk-triage record, not legal advice, an SBOM, a security audit, or authorization to copy, build, execute, package, or deploy the source.

## Snapshot

- Repository: https://github.com/Interested-Deving-1896/crypto-notes
- Commit: `a9d52cd52f439085d5bcb306a8c318cd258878e9`
- Tree: `a9d52cd52f439085d5bcb306a8c318cd258878e9`
- The pinned root `notes/` tree SHA is `4ecb18cf25e7c2165de5a44781afb575aa3b4a35`; its non-recursive tree contains exactly 223 numbered directories: `000000-readme` (one index README) and 222 research topics numbered `000001` through `000222`. The `000001-threshold-ml-dsa` subtree required partitioned inspection because its descendants exceeded recursive-tree response limits. This is a corpus of 222 research topics plus an index directory, not one substantive note; review depth remains uneven and topic-specific.
- No source files were copied into downstream repositories. No source, build scripts, tests, Lean proofs, benchmarks, binaries, or dependencies were executed or installed.

## Directly inspected third-party disclosure

The pinned file `notes/000001-threshold-ml-dsa/third_party/README.md` identifies the following material and destination paths:

| Material | Declared origin / version | Referenced destinations |
|---|---|---|
| Wycheproof test cases | C2SP Wycheproof; crate `wycheproof 0.7.0` | `code/common/mldsa/vectors/cases.txt`, `lean/Fips204/Witness/Vectors.lean` |
| NIST ACVP test cases | NIST ACVP-Server `1.1.0.40` | Same vector files |
| Keccak / SHA-3 known answers | Keccak team; crate `sha3 0.10.9`; one SP 800-185 example | `cases.txt` |
| TurboSHAKE known answers | Crate `sha3 0.10.9` | `lean/Fips204/Witness/Statement.lean`, `lean/run/keccak-more.txt` |
| cSHAKE / KMAC examples | NIST SP 800-185; partly crate `tiny-keccak 2.0.2` | Rust, Python, Lean tests/spec files listed in the source disclosure |
| AES-128 and Keccak examples | FIPS 197 and Keccak team | Tests under `code/aggregate` |
| FROST / TurboSHAKE vectors | RFC 9591 / RFC 9861; IETF Trust and document authors | `code/yardsticks/vectors/rfc9591-e1.txt`, sponge tests |
| Covering designs | La Jolla Coverings Repository v1.2; Daniel M. Gordon; one 25-point design credits Dietmar Pree | `code/calc/variants/shared_keys_rows.py`, `_stateless_seeded_covering.txt` |
| Figure letter outlines | Inter 4.0; Inter Project Authors | `figures/` |
| Formula outlines / TeX font shapes | MathJax 3.2.2 / `mathjax-full`; MathJax Consortium and Design Science, Inc. | `figures/` |

The disclosure is useful provenance, but it does not by itself establish that each destination contains only the described material, that every required notice accompanies every redistributed form, or that all embedded assets and data are covered by the stated notice files.

## Notice files observed

- `notes/000001-threshold-ml-dsa/third_party/Apache-2.0.txt` contains the Apache License 2.0 text. Apache-2.0 redistribution conditions include retaining applicable copyright, patent, trademark and attribution notices, providing a license copy, marking modified files, and carrying forward applicable NOTICE attributions where present.
- `notes/000001-threshold-ml-dsa/third_party/NIST-notice.txt` contains NIST's notice requiring the notice to remain intact and explicit acknowledgement of NIST as source for NIST-developed software; modified works should identify the change date and nature.
- A pinned Git-tree reconciliation corrected the earlier filenames: the five topic directories contain `LICENSE.wycheproof`, not `third_party/Apache-2.0.txt`. Exact paths are `notes/000002-fast-p521-p384/code/small/testdata/LICENSE.wycheproof`, `notes/000002-fast-p521-p384/go/testdata/LICENSE.wycheproof`, `notes/000003-fast-mlkem-mldsa/vectors/LICENSE.wycheproof`, `notes/000006-faest/potluck/rust/vectors/LICENSE.wycheproof`, `notes/000010-single-framework/lean/LICENSE.wycheproof`, and `notes/000014-standards/vectors/LICENSE.wycheproof`. The six paths resolve to the same Git blob `7a4a3ea2424c09fbe48d455aed1eaa94d9124835`, whose contents are the Apache License 2.0 text. This resolves the five-path 404 discrepancy as a filename/path error in the earlier inventory, not as missing notices. The license text itself does not identify every covered payload's copyright owner or prove that the associated vectors were copied from the declared upstream version; those associations still require file-level provenance review.
- The root `LICENSE-MIT` identifies copyright as Anthropic PBC (2026); root `LICENSE-CC0` contains the CC0 1.0 legal code. The source README expressly says third-party material retains its own license. These root licenses must not be treated as superseding third-party terms.

## Dependency and toolchain observations

The pinned threshold ML-DSA workspace manifest is `notes/000001-threshold-ml-dsa/code/Cargo.toml`; its lockfile is `notes/000001-threshold-ml-dsa/code/Cargo.lock`.

- Workspace package metadata declares `MIT OR CC0-1.0`, Rust edition 2024, minimum Rust `1.95`, and `publish = false`. This is the workspace's declaration, not a completed license review of every dependency or vendored input.
- Direct registry dependency families named in the manifest include AES, AWS-LC, blst, Commonware crates, curve25519-dalek, ed25519-dalek, FIPS204, getrandom, libc, ML-DSA, ML-KEM, num-bigint/num-traits, rand_chacha, Rayon, rustix, rustls PKI/webpki, SHA-2/SHA-3, subtle, shake, and zeroize. The lockfile pins resolved versions and transitive dependencies; it is not a license inventory.
- The workspace also defines many local crates and multiple feature/processor-specific build variants. A dependency audit must distinguish first-party workspace crates, registry dependencies, generated/embedded material, and third-party code/data imported from sibling topic directories.
- The note's check scripts describe use of Rust/C/C++, Python, Go, Lean, sanitizers, Miri, fuzzing and processor-specific timing checks. The tools README says the common harness itself requires Linux, Git, Bash 4.4 and Python 3.11, plus per-tool requirements. The threshold note's `check.sh` imports files from sibling topics including standards and processor-model notes, so its provenance is not confined to one topic directory.
- No Cargo metadata command, dependency resolver, license scanner, build, test, proof, benchmark, timing run, package installation, or source execution was performed. Dependency license identifiers, license texts, source origins, build scripts and transitive NOTICE obligations remain unverified.

## Important scope correction

The original source-qualification document described the corpus as one substantive note. The later expanded inventory identified **223 numbered directories: one index-only README directory and 222 research-topic directories**. The qualification document has been corrected on this branch. This correction does not mean that all 222 research topics have received the same depth of content, legal, or dependency review.

## Required follow-up before any copying or execution

1. Generate a complete, reproducible path-to-artifact inventory for each candidate topic, including all third-party payload destinations, notices, generated assets, binary files and embedded datasets.
2. Inspect the actual contents of every third-party destination and compare them with the cited upstream source/version/commit; distinguish verbatim copies, transformations, excerpts, derived vectors and independently authored examples. The six corrected Wycheproof license-file paths above are confirmed at the pinned Git tree; the complete set of associated vector payloads is not yet mapped.
3. Verify each license and notice at the relevant source version. Record required attribution, modification notices, patent terms, NOTICE propagation, redistribution conditions and any restrictions or unresolved rights.
4. Produce a complete dependency inventory from lockfiles and non-Rust manifests, then independently verify each direct/transitive dependency's version, source, license expression, license text, exceptions, notices and vendored content. A package's declared SPDX expression is a lead, not clearance.
5. Review build scripts, generators and imported sibling-topic code for provenance and supply-chain risk before any execution. Do not execute network-fetching or destructive scripts during static review.
6. Have qualified counsel or the responsible legal reviewer resolve ambiguous rights, and have an independent cryptography specialist assess technical claims separately. Neither review substitutes for the other.
7. Keep disposition at `link_only` / `metadata_only` until an artifact-specific record justifies a narrower, explicit handling decision.

## Current disposition

- Source identity and the directly inspected disclosure/notice file identities: recorded as research provenance.
- Third-party payloads, vectors, figure assets and dependency graph: **unreviewed for redistribution clearance**.
- Copying, vendoring, package publication and runtime use: **not authorized by this audit**.
- Execution and installation: **not performed**; any future isolated execution requires a separate threat-model and authorization gate.
- Cryptographic assurance: not assessed by this licensing/provenance work; no security or production-suitability claim is made.

## Related records

- Canonical schema: [crypto-research-artifact v1.0.0](../../schemas/crypto-research-artifact.schema.json)
- Source qualification: [crypto-notes source qualification](source-qualification.md)
- Framework tracking: [issue #5](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/issues/5)
- FSA tracking: [issue #1667](https://github.com/Interested-Deving-1896/fork-sync-all/issues/1667)
- UAAPI tracking: [issue #61](https://github.com/Interested-Deving-1896/unified-agnostic-api/issues/61)
- BDFS tracking: [issue #310](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/issues/310)
- KPort tracking: [issue #43](https://github.com/Interested-Deving-1896/kde-neon-editions/issues/43)


The generated-vector audit now independently verifies all 19 SHA-256 input digests recorded in the pinned `cases.txt` header against upstream bytes at pinned NIST ACVP-Server, Wycheproof crate-source, and RustCrypto `sha3` refs. This confirms input-byte matches for the current small set only; it does not clear licensing, validate transformations, or verify the generator's separate full mode. See [the generated-vector provenance audit](generated-vector-provenance-audit.md) for exact refs and scope.


## Generated-vector provenance supplement

The threshold ML-DSA note's generated `cases.txt` file is produced by a source-controlled transformation script and combines selected upstream test material with derived and locally constructed cases. See [the generated-vector provenance audit](generated-vector-provenance-audit.md) for the inspected generator, declared upstream inputs, recorded input digests, notice-scope caveats, and unresolved path reconciliation. This remains static provenance work only; no generator or dependency was executed.


## Partitioned corpus structural census (2026-12-30)

A further read-only path census was performed against the pinned notes tree SHA above. The census used the 223 directory entries in the non-recursive notes tree (one index-only README directory and 222 research-topic directories) and fetched recursive Git trees by topic directory rather than relying on the truncated repository-wide recursive response.

- All 223 directories were individually enumerated. The `000000-readme` directory contains one README. All 222 research-topic path inventories are now complete: 221 topic trees returned complete recursive responses, and the oversized `000001-threshold-ml-dsa` tree was completely enumerated by partitioning its 14 immediate child trees, including all 82 immediate children of its Lean subtree. The initial recursive response for `000001` was truncated, but the partitioned child-tree inventory resolves that path-enumeration limitation.
- Topic 000012-pq-zcash alone returned 22,333 blob entries totalling 239,548,361 bytes in its recursive subtree response. This demonstrates that the corpus is materially broader than the threshold ML-DSA study and that large topic-specific dependency and artifact inventories need their own treatment.
- The path census surfaced numerous Cargo manifests/lockfiles, Go module manifests/sums, Python requirements/pyproject files, Lean toolchain pins, Makefiles and build/test subtrees across multiple topics. These are dependency and execution-surface indicators only; they are not a resolved SBOM, license scan, provenance verification, or security review.
- The scan also reconfirmed that a filename-only search for exact LICENSE, NOTICE, or COPYING patterns is insufficient: relevant files can use names such as LICENSE.wycheproof, while words such as notice may occur in ordinary theorem or TeX filenames. Each hit must be classified by content and associated payload, not by filename alone.
- The recursive repository-wide tree response at the pinned commit reports truncated: true; its 54,740 returned entries and 50,550 blob count must not be represented as a complete repository-wide census. Topic-level enumeration is therefore the safer method, with further partitioning required for oversized subtrees.

This census did not retrieve or execute all candidate files, resolve dependencies, install packages, run scanners, build, test, benchmark, or check proofs. It did not establish the licensing or technical status of the 221 other research topics. It is a structural inventory supplement only.

### Updated scope and disposition

The detailed soundness and generated-vector analysis remains specific to 000001-threshold-ml-dsa. The structural census shows many other topics contain substantial code, proof, build and dependency material, including a particularly large 000012-pq-zcash tree. No topic should be treated as technically, legally, or operationally qualified merely because its directory was enumerated. All topics remain link-only/metadata-only pending artifact-specific provenance, rights and technical review.


## Focused scope triage: topic 000012-pq-zcash (2026-12-30)

The structural census identified 000012-pq-zcash as a major independent review target (22,333 blobs; 239,548,361 bytes). Its pinned README describes the work as an exploration using Tachyon/Zcash as a complex setting, explicitly says it is not a proposal for Zcash, and assembles twelve experimental ledgers. This is a research study, not a production integration recommendation.

The topic's own SOUNDNESS.md materially limits its claims:

- It states that Lean theorems concern mathematical models and that nothing is proved about prototype source or binaries; prototypes are tested.
- It says no design has a whole-design quantum security level. The stated security bounds default to classical attackers unless a claim says otherwise.
- For the recursive and lattice-node designs, witness extraction through recursion is assumed (A3); the document says there is no reduction for this assumption and no figure for its strength. The logged design is the only main design with a money-creation bound that does not assume extraction through recursion, and that bound still depends on ideal-oracle, collision, circuit-correctness and other stated assumptions.
- The assumptions include ideal primitives (A1), costly collisions (A2), correct circuits (A4), lattice hardness at selected parameters (A5), signature/keyed-primitive security (A6), chain/upgrade conditions (A7), and device/prover/user behavior (A8). The trusted base separately includes Lean/Mathlib and model statements, standards transcriptions, compiled checkers, loop bounds, exported circuit/parameter/vector files, and programs behind figures/tests.
- The soundness document says the recursive and logged designs do not fully satisfy the stated privacy game because a wallet can leak a secret by refusing to pay. It also states that the programs neither run in constant time nor clear secrets unless explicitly identified as doing so; the cited leak tests cover specific trial-decryption prototypes, not the entire codebase.
- The proof chain has no final theorem about C, C++, Rust, Python or assembly. Several circuit checks are compiled programs, and the relevant theorems trust compilers and export programs.

The topic's REQUIREMENTS.md describes a substantial execution environment: Linux; Python 3.11+ (3.12/3.13 for programs); Bash 4.4; Lean 4.34.1 with pinned Mathlib; Rust 1.99.1; GCC 13 / Clang 18; OpenSSL 3.5+ for some programs; and other native tools. It states that the full check level involves roughly 11,750 Lean modules, about 220 processor-hours for Lean stages plus 200 for other stages, at least 64 GB RAM, and 27 GB disk. These are source-authored requirements/estimates, not independently reproduced measurements. The code requirements file pins ten Python package versions. The topic has numerous nested Cargo manifests and lockfiles; its requirements document also names reused code/data from topics 000001, 000003 and 000014, plus BLAKE3 crate C sources and a pinned lattice-estimator source. The dependency and sibling-topic provenance graph is therefore broader than the topic's own root directory.

The path scan did not surface filenames matching its license/notice-name patterns inside 000012-pq-zcash. This is not evidence that no notices or third-party rights apply: embedded assets, source headers, copied material and dependencies require content-level inspection. The recursive subtree path inventory is complete for this topic, but its files, dependencies, notices, source origins and technical claims have not been exhaustively reviewed.

Disposition: link-only/metadata-only. Do not promote its ledger designs, code, parameters, proofs, benchmarks or prototype outputs into BDFS, UAAPI, FSA or KPort as production-ready crypto. No source, dependency, build, test, proof, benchmark, package or binary was executed or installed in this review. An independent cryptography specialist and legal/licensing review remain required before any narrower use.


## Partitioning the oversized 000001-threshold-ml-dsa subtree

To avoid relying on its truncated recursive response, the top-level children of the pinned 000001-threshold-ml-dsa tree were enumerated separately. The following recursive child-tree responses were complete: code (16,077 entries / 14,758 blobs / 154,967,736 bytes), machine (8,929 / 8,306 / 129,445,242 bytes), figures (870 / 868 / 30,712,031 bytes), proofs (623 / 622 / 30,959,969 bytes), commonware (767 / 646 / 5,219,864 bytes), bench (108 / 88 / 1,511,646 bytes), benchmarks (136 / 134 / 22,457,104 bytes), ideas (313 / 301 / 7,263,403 bytes), map (22 / 20 / 5,206,244 bytes), results (54 / 54 / 389,984 bytes), security (39 / 39 / 2,627,231 bytes), and specs (171 / 166 / 6,769,588 bytes). The initial recursive Lean child response was truncated at 72,093 returned entries / 66,920 blobs / 624,861,104 bytes. This limitation has now been resolved for path enumeration: the non-recursive Lean root contains 82 immediate child directories and 16 direct blobs; all 82 child directories were fetched individually with complete recursive responses. The `ties/` child alone contains 23,148 entries / 21,278 blobs / 264,056,625 bytes. The complete partitioned path inventory therefore covers the Lean subtree, although file-content, semantic, provenance and legal review remain incomplete. The `third_party/` child contains three blobs totalling 16,207 bytes.

These are GitHub recursive tree response counts and blob sizes for the listed child trees, not a semantic or legal inventory. In particular, the Lean child remains incomplete and requires further partitioning. The result explains why the earlier repository-wide recursive response's 33,089 Lean-file count was an undercount: that number came from a truncated prefix, while the separately enumerated Lean subtree alone returned at least 66,920 blobs before truncation. Do not reuse earlier extension totals as complete corpus totals.

The code subtree contains many nested Cargo manifests and lockfiles; the machine subtree includes Rust manifests and Makefiles; the figures/map subtrees include package manifests. The complete dependency graph, vendored source origins, per-file notices and artifact provenance remain to be resolved. The presence of a third_party directory with three blobs does not establish that all external material is located there; the README identifies material in other code/vector/figure paths as well.


## Lean subtree dependency and license-path audit (2026-12-30)

The previously truncated `000001-threshold-ml-dsa/lean` subtree has now been path-enumerated completely by fetching all 82 immediate child trees individually; every child response was complete. The 82 child trees include 23,148 entries / 21,278 blobs / 264,056,625 bytes in `ties/`. Filename-pattern screening across the 82 child trees found no `LICENSE`, `LICENCE`, `COPYING`, `NOTICE`, copyright, patent or vendored-source files. Apparent matches were code/test names such as `Graupel/Moves/Quantum/Proof/KeyFalseLicense.lean`, not legal notices. This is a path-name screen only and does not rule out inline copyright headers, embedded notices, copied excerpts, or unmarked third-party material.

The root Lean project pins `leanprover/lean4:v4.34.1` and its `lake-manifest.json` lists the following remote packages at exact revisions:

| Package | Repository | Pinned revision | LICENSE observed at that revision |
|---|---|---|---|
| mathlib | `leanprover-community/mathlib4` | `d13f23b723b8a846827a245b89c10fc7d3f11612` | Apache-2.0 |
| plausible | `leanprover-community/plausible` | `118aa17ee84656b8bd727fef7c458ee8c833385c` | Apache-2.0 |
| LeanSearchClient | `leanprover-community/LeanSearchClient` | `ddf04cf3949fa556442341e87d47f9f6e6074707` | Apache-2.0 |
| importGraph | `leanprover-community/import-graph` | `e928b72544873815af278d38681b31c0293588e3` | Apache-2.0 |
| proofwidgets | `leanprover-community/ProofWidgets4` | `106ff4fafc74ef4ac99d81dbf3ab399118f497a5` | Apache-2.0 |
| aesop | `leanprover-community/aesop` | `355695d523e41d0554926416cba2a2b3544fbbc9` | Apache-2.0 |
| Qq | `leanprover-community/quote4` | `6a489d9af5d0c47e5b259e2e8bcdfc1811b5a259` | Apache-2.0 |
| batteries | `leanprover-community/batteries` | `f2effa3d803fda822b1f97b806c47cf2adfbcbc2` | Apache-2.0 |
| Cli | `leanprover/lean4-cli` | `e92c9f15fdfacc8536f31cfb3b7ad26c3c8cd204` | MIT |

The Lean 4.34.1 toolchain repository also contains an Apache-2.0 `LICENSE` at the named version tag. The eight community package LICENSE files are Apache-2.0 text; `lean4-cli` carries an MIT license. The project additionally uses a local path dependency on `notes/000014-standards/lean`, whose own Lake manifest declares no remote packages and whose toolchain is also Lean 4.34.1. Its code remains covered by the source repository's stated top-level dual-license declaration subject to any file-specific/third-party notices; no separate license file was found in that Lean subtree by path screening.

The `lean/check/controls/` subtree contains fixture manifests for negative/control tests (a local `mathlib` path fixture, moved-source/program-name lakefiles, and a deliberately different Lean 4.0.0 toolchain fixture). These are not additional production dependency pins. The `ties/` subproject has its own Lake manifest and repeats the local standards path plus pinned mathlib/community dependencies; its package manifest was inspected and is consistent with the main dependency family.

This is a bounded direct-manifest and upstream-license-file check, not a complete transitive SBOM or legal clearance. It does not establish the license of every dependency file, bundled web asset, generated artifact, proof input, or any third-party code/data elsewhere in the 222-topic research corpus (plus the index-only README directory). No package manager, Lean/Lake command, dependency resolver, build, proof checker or test was run; no dependencies were downloaded or installed. The dependency metadata and observed license texts are static repository evidence only.

The FIPS204 external proof layer was also inspected. `Fips204.Statement.External` explicitly places collisions of the pre-hash function outside the stated claims; the theorem layer proves transformations between formatted external inputs and internal game inputs, not security of the external pre-hash function itself. The Rust-refinement-side `Refine/Mldsa/External.lean` states its `GamesMeetCode` result with explicit key/signature length and `sampleInBall` preconditions. These scoped conditions must remain attached to any downstream summary of the proof claims.


## Corpus-wide path-name screening reconciliation (2026-12-30)

The `notes/` tree has 223 numbered directories, but these are not 223 research topics: `000000-readme/` contains only one README index file, and `000001` through `000222` are 222 research-topic directories. All 222 research-topic path inventories have now been enumerated. The 221 topics other than `000001-threshold-ml-dsa` returned complete per-topic recursive-tree responses; the `000001` topic was covered by complete child-tree enumeration, including all 82 children of its Lean subtree. The initial repository-wide recursive response remains truncated and is not a complete inventory.

A filename-pattern scan across the topic path inventories found the six Wycheproof license files already reconciled above: two under `000002-fast-p521-p384`, and one each under `000003-fast-mlkem-mldsa`, `000006-faest`, `000010-single-framework`, and `000014-standards`. The `000001-threshold-ml-dsa/third_party/` directory contains `Apache-2.0.txt`, `NIST-notice.txt`, and its README. Two filename matches were false positives on content inspection: `000169-frege-superquadratic-lower-bound/tex/notice.tex` is a mathematical section, and `000001-threshold-ml-dsa/lean/Graupel/Moves/Quantum/Proof/KeyFalseLicense.lean` is a Lean source file. No other conventional legal-notice filename candidates surfaced in this path-name scan. This is not a content-level copyright scan and cannot rule out inline headers, embedded notices, copied excerpts, assets, or unmarked third-party material.

The path scan also identified dependency/build metadata across the corpus: many nested Cargo manifests and lockfiles, Go module files, Python requirements/pyproject files, Node package manifests, Lean Lake manifests/toolchain pins, and Makefiles. The concentration varies substantially by topic; `000012-pq-zcash` alone has many separate Rust manifests/lockfiles, while most of the smaller theory topics have only Lean Lake configuration. These paths are indicators for follow-up, not a resolved dependency graph or SBOM. No package resolver, license scanner, package manager, source code, build, test, proof, benchmark or binary was run or installed.


## PQ-Zcash dependency and license declarations (2026-12-30)

The pinned `000012-pq-zcash/REQUIREMENTS.md` and code metadata add concrete dependency details to the earlier scope triage:

- The code tree pins Rust `1.99.1` in `code/rust-toolchain.toml` and Lean `4.34.1` in `code/lean-toolchain`.
- `code/requirements.txt` pins ten Python packages: `blake3==1.0.11`, `cryptography==51.0.1`, `matplotlib==3.11.2`, `mpmath==1.4.1`, `numpy==2.5.5`, `pycryptodome==4.6.0`, `pytest==9.2.0`, `python-flint==0.9.0`, `scipy==1.18.1`, and `sympy==1.12`. These are declared pins, not independently fetched or verified package artifacts.
- The requirements document says Rust workspaces have separate `Cargo.lock` files and names `blake3`, `blake2b_simd`, `tiny-keccak`, `sha3`, `shake`, `sha2`, `aes`, `ml-kem`, `ml-dsa`, `fips204`, and `fips205` as reused crates in workspaces that do not bring their own. A sampled `shared/blake3-proof/Cargo.lock` pins `blake3 1.8.7` and its transitive registry dependencies with crate checksums; the corresponding workspace has six local members. Other independent Cargo workspaces exist throughout the topic, so this sample is not a complete Rust SBOM.
- The requirements document pins `malb/lattice-estimator` to commit `53da5982597709ba0fdf94ea37a84d822310fd84`. Its README at that exact commit declares the estimator licensed under LGPLv3+; the source repository's root tree at that commit did not expose a conventional LICENSE/COPYING file in the path scan, so the README's license declaration and external license link are recorded rather than treating a local license text as present. The source README says the estimator provides heuristic estimates and that results may vary across versions; the PQ-Zcash code calls it for stored lattice-price calculations and says it is not run by any check.
- `000012-pq-zcash/code/README.md` states that many programs use test keys and fixed seeds for comparable output, and unless specifically stated they do not run in constant time or clear secrets. It also warns that many lattice prototypes process secrets in floating point, with timing and rounding that can vary by operand and processor. Its leak tests cover only the specified trial-decryption prototypes.

These details make the dependency surface more concrete but do not establish complete third-party rights or technical suitability. In particular, Python package license metadata, all individual Cargo workspace dependency graphs and package license texts, the full BLAKE3 C-source provenance, Sage/Passagemath packaging, and all generated/test assets still require separate artifact-level review. No package manager, Cargo, Sage, Python package installation, dependency resolver, source code, test, build, proof, benchmark or binary was executed. No dependency was downloaded or installed.


The generated-vector provenance audit now also records byte-level SHA-256 identities for all 11 NIST ACVP JSON files used in full mode at `c719d09ba78c58c8a2083f0967c23fafb2e088bc` (release commit reported unsigned), alongside the previously verified 9 Wycheproof 0.7.0 and 7 `sha3` 0.10.9 inputs. This completes the pinned input-file identity inventory for the generator's documented full mode; it does not reproduce or validate a full generated output, which is not stored in the inspected snapshot. See [generated-vector provenance audit](generated-vector-provenance-audit.md).


## Cross-topic Wycheproof payload-to-source reconciliation (2026-12-30)

The six `LICENSE.wycheproof` files are not merely matching license text: their Git blob `7a4a3ea2424c09fbe48d455aed1eaa94d9124835` is exactly the `LICENSE` blob at C2SP/wycheproof commit `3fa63dd0344abb611f1fb1d77e119938603ea230`. The README and source manifests in the consuming topics provide the following payload-level provenance evidence:

- **`000002-fast-p521-p384`:** `code/small/testdata/README.md` identifies `nist.txt` as NIST CAVP data selected from `cryptography_vectors` 50.0.2, `rfc.txt` as RFC 6979 / RFC 5903 / RFC 9180 material, `wycheproof_*.txt` as transformed C2SP Wycheproof crate 0.7.0 data under `LICENSE.wycheproof`, and `edge_*.txt` as locally selected edge cases. Its Go testdata README says `*_test.json.gz` are unchanged Wycheproof 0.7.0 JSON files compressed with `gzip -9n`, while `nist.txt.gz` is selected/converted CAVP data from `cryptography_vectors` 50.0.2. Thus the Apache notice covers the Wycheproof payloads only, not the RFC/NIST/cryptography_vectors or authored edge material.
- **`000003-fast-mlkem-mldsa`:** `vectors/convert.py` and `sources.sha256` pin NIST ACVP-Server at `975de31eb83d`, C2SP Wycheproof at `3fa63dd0344abb611f1fb1d77e119938603ea230`, and NIST CAVP SHA-3/SHAKE archives. All 21 Wycheproof JSON inputs listed in `sources.sha256` (nine ML-DSA and twelve ML-KEM files) were independently fetched from `testvectors_v1/` at the exact C2SP commit and their SHA-256 digests all matched the local manifest. The converter verifies these digests before producing selected vector text. Its README distinguishes the selected subset from the complete upstream sets and identifies additional locally constructed edge cases.
- **`000006-faest`:** `potluck/rust/vectors/README.md` identifies the Wycheproof GCM/GMAC data as crate `wycheproof` 0.7.0 and other inherited vectors as coming through topic `000003`; NIST CAVP data comes from `cryptography_vectors` 50.0.2. Both Wycheproof JSON inputs in `sources.sha256` (`aes_gcm_test.json`, `aes_gmac_test.json`) were independently fetched from C2SP/wycheproof `testvectors_v1/` at commit `3fa63dd0344abb611f1fb1d77e119938603ea230` and matched their recorded SHA-256 digests. The `LICENSE.wycheproof` does not grant rights to the separate CAVP/cryptography_vectors material or the topic's locally constructed vectors.
- **`000010-single-framework`:** The Lean README explicitly says its embedded published test vectors include C2SP Wycheproof and points to the adjacent `lean/LICENSE.wycheproof`. `Frm/InvVecData.lean` pins the ECDSA source file `ecdsa_secp256r1_sha256_p1363_test.json` to C2SP commit `3fa63dd`; the upstream file at that commit has 262 tests, of which exactly 241 have 64-byte signatures, matching the Lean file's declared selection. The Lean evidence records 173 valid and 68 invalid cases, with 44 cases whose `r` or `s` is not below the curve order. `Frm/EvVec.lean` embeds one RSA-2048/SHA-256 test signature plus eight invalid signatures from `rsa_signature_2048_sha256_test.json`; the embedded valid signature matches upstream test ID 4, and the eight invalid signatures match IDs 9, 11, 24, 215, 236, 238, 243 and 246 at the same C2SP commit. The embedded modulus also matches that upstream test group. The `EvVec.lean` comment calls the valid case “test 84”, but the exact value match is test ID 4 at the pinned C2SP commit; that comment/source-version discrepancy remains unresolved and must not be silently normalized. The README does not separately pin the RSA file's commit, so the matching record is strong content correlation, not an explicit source declaration.
- **`000014-standards`:** Its per-document vector READMEs and `sources.tsv` identify multiple Wycheproof source streams. Four complete local JSON files were compared byte-for-byte with upstream files: RFC 8452 `aes_gcm_siv_test.json` (C2SP commit `3fa63dd`), RFC 9180 `hpke_x25519_encap_test.json` (commit `c0cfeee0654850a5f407628a00381e6e685227cd`), RFC 9380 `bls_hash_to_g2_test.json` (commit `3fa63dd`), and SP 800-186 `ec_prime_order_curves_test.json` (commit `3fa63dd`). In each case, local and upstream Git blob IDs and byte lengths are identical. RFC 9881 reuses Wycheproof ML-DSA key/signature lines from the FIPS 204 vectors in topic `000003`, rather than defining an independent source copy. The folder READMEs explicitly list distinct terms for other vector sources (including IETF Trust, cryptography_vectors Apache-2.0 OR BSD-3-Clause, Botan BSD-2-Clause, BoringSSL Apache-2.0, noble-curves MIT, and other named projects); the Wycheproof license is not a blanket license for the entire standards vector corpus.

These checks establish exact byte identity for the 21 ML-KEM/ML-DSA source JSON files, two FAEST GCM/GMAC source JSON files, and four complete standards-vector JSON files, plus selected embedded ECDSA/RSA records in the single-framework Lean development. They do not establish that every transformed vector, generated file, copied fragment, third-party asset or all versions in the other 215 research topics have complete provenance or legal clearance. The 000010 RSA comment mismatch is retained as an explicit unresolved source-record discrepancy. No converter, model, Lean checker, test, build, package manager or dependency was executed or installed.


### Field-level comparison of the embedded 000010 ECDSA/RSA vectors

The 241 ECDSA cases in `000010-single-framework/lean/Frm/InvVecData.lean` were parsed as static data and compared by test ID, validity, message bytes and signature bytes with the 241 upstream 64-byte-signature cases in `ecdsa_secp256r1_sha256_p1363_test.json` at C2SP/wycheproof commit `3fa63dd0344abb611f1fb1d77e119938603ea230`. All **241 of 241** local cases matched the corresponding upstream record exactly. This is a field-level data comparison, not execution of the Lean theorem or ECDSA verifier.

For `000010-single-framework/lean/Frm/EvVec.lean`, the embedded RSA-2048/SHA-256 public modulus matches the upstream key group; the local message is the same `313233343030` message; the local valid signature matches test ID 4; and all eight `rsaBad` signatures match upstream invalid test IDs 9, 11, 24, 215, 236, 238, 243 and 246 in `rsa_signature_2048_sha256_test.json` at the same C2SP commit. The source comment's “test 84” label is inconsistent with the matching upstream record ID 4. The README does not separately declare an RSA file revision, so the record match is strong byte-level evidence for the selected payload but does not replace an explicit source pin or explain the stale test-number comment.


## Topic 000010 single-framework proof-scope qualification (2026-12-30)

The pinned `000010-single-framework/SOUNDNESS.md`, `README.md`, `REQUIREMENTS.md` and `check.sh` were inspected statically. The topic reports 383 security results, 617 supporting/evidence results and 503 tests of definitions on small systems. It uses Lean 4.34.1 without Mathlib and states that its proofs use Lean's three standard axioms. The source describes these as theorems about **abstract protocols**, not an implementation: it has no implementation, models no processor or programming language, and no theorem links the model to code or a processor. It proves the reductions for 17 of the paper's 22 instance rows; other schemes/claims are argued or cited rather than established by the same Lean theorems.

Its own soundness document identifies important assumptions and trusted components:

- A1/A2 include ideal tags, pads, masks, commitments and proofs of knowledge, and a trusted dealer for shares, MAC keys and presignatures (or a resource realizing that dealing).
- A3 is a random oracle with **classical** queries; some uses require domain separation and injective challenge inputs.
- A4 assumes the security of the underlying single-party games (EUF-CMA, key-only forgery, secrecy and other games). The document explicitly says no theorem bounds a game of A4 and no game is shown to be hard.
- The model has no running time, so the efficiency of simulators and reductions is trusted (T3). No theorem ties the model to source code or a processor.
- The ideal execution does not establish correctness, output delivery, privacy of client inputs/outputs, identifiable abort, or strong/one-more unforgeability. The quantum-query extension is argued in the paper, not proved by the classical Lean development, and does not cover all bounds.
- The trusted base includes Lean 4.34.1's kernel/three axioms/core library and the adequacy of the mathematical definitions; the document says no theorem relates its resources, protocols and simulators to CryptHOL.

The README says `check.sh full` builds and audits the proofs, then replays them in Lean's kernel and two external kernels (con-leche and nanoda) shipped with Lean 4.35.0; the script uses the Lean 4.35.0 release as an exporter/tool source while not running that release's Lean executable. `REQUIREMENTS.md` targets Ubuntu 24.04 and lists Bash, Git, Python 3.11+, a C compiler, shared tools, elan/Lean 4.34.1, TeX Live for the paper, and an unpacked Lean 4.35.0 release for full proof replay. The source-authored estimate in the README is 20–45 minutes on 12 cores. These are documented requirements and estimates, not reproduced measurements. No `check.sh` level, Lean/Lake build, proof replay, mutation test, or package installation was performed in this review.

The embedded Wycheproof vectors described in the previous section are test data for specific abstract statements; they do not convert the protocol model into a production implementation or establish cryptographic security of a deployed threshold signer. The topic remains link-only/metadata-only pending independent cryptography review and rights review for each reused artifact.


## Topic 000003 fastpq dependency and vector inventory (2026-12-31)

A bounded static inspection of `000003-fast-mlkem-mldsa` adds the following direct metadata to the topic-specific review:

- The Rust `fastpq 0.1.0` manifest is edition 2021 with minimum Rust 1.82; the inspected Cargo.lock contains only the workspace package entry. The topic README describes the crate as `no_std`, dependency-free, and a wrapper over C sources that invokes a C compiler from its build script.
- The Lean project pins Lean 4.34.1. Its Lake manifest pins Mathlib at `d13f23b723b8a846827a245b89c10fc7d3f11612`, plus plausible, LeanSearchClient, import-graph, ProofWidgets4, aesop, quote4, batteries and lean4-cli at explicit revisions. It has local path dependencies on the sibling processor-model and standards Lean projects.
- The requirements document describes a broad optional verification/tooling environment, including C/C++ compilers, Rust, Lean/Mathlib, Python, cross-compilers, QEMU, fuzzing tools, mutation tooling and timing tooling. External library-comparison scripts additionally name Go, Zig and other libraries. These are source-declared requirements, not evidence that those tools or dependencies were installed or run.
- The vector README reports 7,816 cases passing across the C library, Rust crate and Lean contracts, attributed to stored results and a record script. This result was not independently reproduced in this review.
- The vector README identifies NIST ACVP, NIST CAVP and C2SP Wycheproof as separate source families, plus locally constructed rare/edge vectors. The Wycheproof folder has its own Apache-2.0 license file; it must not be treated as a license for NIST vector material or locally transformed data.

See [topic 000003 static qualification](topic-000003-fastpq-soundness-review.md) for the exact pinned source object identities, proof limitations, caller obligations and remaining review gates. This is a direct-manifest and documentation inventory only, not a resolved SBOM or legal clearance. No dependency resolution, package manager, build, test, proof, fuzzing, mutation run, benchmark or timing experiment was performed.


## Topic 000002 P-384/P-521 dependency, toolchain and vector inventory (2026-12-31)

A bounded static review of topic `000002-fast-p521-p384` records:

- The Go module manifest declares Go 1.26 and direct dependency `golang.org/x/sys v0.47.0`. This is not a complete resolved dependency inventory.
- The requirements document names C/C++ compilers, Rust, Go, Lean/Mathlib, Charon/Aeneas, cross-compilers, QEMU, patched Valgrind, LLVM/Clang, fuzz/mutation and timing tools, and other research utilities.
- The source describes a very large validation environment (thousands of hours and roughly 2 TB disk for its full build; about 10,000 processor-hours for the C/Rust proof build; 64 GB RAM for Sail checks). These are author-provided estimates, not independently reproduced results.
- The vector documentation separates C2SP Wycheproof, NIST, RFC and locally generated edge vectors. The inspected C/Rust and Go Wycheproof license paths resolve to the same Apache-2.0 text blob `7a4a3ea2424c09fbe48d455aed1eaa94d9124835`. That license does not blanket-cover the other vector families, generated data, figures or benchmark assets.
- The source-authored vector/test claims and performance/timing reports were not reproduced.

See [topic 000002 static qualification](topic-000002-p384-p521-soundness-review.md) for the pinned object identities, theorem limitations, caller obligations, trusted base and review gates. This is not a resolved SBOM, license scan, legal clearance or independent security assessment. No package manager, source, dependency, build, test, proof, fuzz, mutation, benchmark or timing experiment was run.


## Topic 000004 FrodoKEM dependency, toolchain and vector inventory (2027-01-01)

A bounded static inspection of `000004-fast-frodokem` records:

- The Cargo manifest declares runtime dependency `zeroize 1.9.0` and test dependencies `aes 0.8.4`, `sha2 0.10.9` and `sha3 0.10.8`; the lockfile pins the resolved graph, including zeroize 1.9.2, sha3 0.10.9, digest 0.10.7, keccak 0.1.6, cipher 0.4.4, cpufeatures 0.2.17 and libc 0.2.191. This is a static lockfile inventory, not a license or vulnerability scan.
- The source pins Rust 1.99.0 and Lean 4.34.1, while the requirements document also names Rust 1.99.1, Lean 4.35.0, nightly/Miri, Aeneas, Charon, Verus/Z3, Kani, QEMU, Valgrind, cross-compilers, fuzz/mutation tooling, Botan 3.13.0 and liboqs 0.15.0 for different stages.
- The vector README describes 90 checked-in blocks (36 Botan KAT, six liboqs response references, 48 derived rejection/change cases) and optional full-set checks of 300 Botan and 600 liboqs cases. These are source-authored descriptions; not regenerated or reproduced.
- The vector sources and transformations need separate rights/provenance treatment. Botan's BSD-2-Clause and liboqs's MIT project licenses do not by themselves establish complete attribution/notice coverage for every transformed vector, NIST-derived input, generated asset, figure, benchmark or transitive dependency.
- No package resolution, installation, license scan, vulnerability scan, source execution, build, test, proof, fuzz, mutation, benchmark or timing experiment was performed.

See [topic 000004 static qualification](topic-000004-frodokem-soundness-review.md) for pinned source identities, proof/timing limitations, caller obligations and review gates. This inventory is not a resolved SBOM or legal clearance.


## Topic 000006 FAEST/Potluck toolchain and provenance notes (2027-01-01)

A bounded inspection of the topic README, SOUNDNESS.md, Lean README, requirements, and selected Potluck Rust workspace files records:
- Root Python requirements declare cryptography 51.0.1, mpmath 1.4.1, numpy 2.2.6, plus figure-only pillow 12.3.0 and playwright 1.57.0.
- Declared toolchains include Rust 1.99.0 (Rust 1.89 minimum), Lean 4.34.1 and a Lean 4.35.0 cross-check, plus Charon/Aeneas, QEMU, Valgrind, cargo-fuzz, Miri, cargo-mutants, OpenSSL, PARI/GP, compilers and external FAEST reference code.
- The Lean project imports AES/SHAKE transcriptions from topic 000014. The selected Potluck Rust workspace manifest is mostly local workspace crates; its lockfile excerpt is not a complete per-crate dependency/license inventory.
- The source reports a three-paper corpus, figures, vector/test assets, reference code and generated material. Their per-artifact origins, modification status, license texts and notice obligations require a separate inventory. No blanket rights conclusion is possible from this selected inspection.
- Source-reported benchmark results, test counts and tool prerequisites were not reproduced. No package resolution, installation, source execution, build, test, proof, fuzz, mutation, benchmark or timing experiment was performed.

See [topic 000006 static qualification](topic-000006-faest-threshold-soundness-review.md). This is not a resolved SBOM, vulnerability scan or legal clearance.