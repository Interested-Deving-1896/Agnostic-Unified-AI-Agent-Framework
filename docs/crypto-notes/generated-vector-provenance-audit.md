# crypto-notes generated-vector provenance audit

**Status:** static, source-pinned inspection only. This supplements the partial third-party/dependency audit; it is not a complete rights review, reproducible-build report, cryptographic validation, or authorization to copy or execute source.

## Snapshot and inspected artifacts

- Source: https://github.com/Interested-Deving-1896/crypto-notes
- Pinned commit/tree: `a9d52cd52f439085d5bcb306a8c318cd258878e9`
- Generator: `notes/000001-threshold-ml-dsa/code/common/mldsa/vectors/make.py`, Git blob `7aeb7a59642bd5df523a5563aa6f26072916c421`.
- Generated vector file: `notes/000001-threshold-ml-dsa/code/common/mldsa/vectors/cases.txt`, Git blob `0878ee57de50ff3e581235a753da735ba6db511d`.
- Third-party disclosure: `notes/000001-threshold-ml-dsa/third_party/README.md`.
- NIST notice: `notes/000001-threshold-ml-dsa/third_party/NIST-notice.txt`.

## Generator-declared upstream inputs

The generator's own module docstring identifies:
- NIST ACVP-Server release `1.1.0.40` for the small set, and commit `c719d09` for the full set (reading `ML-DSA-*` internal projection JSON files).
- C2SP Wycheproof crate data, version `0.7.0`.
- `sha3` crate test data, version `0.10.9`, including Keccak-team known answers.

The generator accepts local directories for those three input families and a `full|small` mode. The source README separately identifies NIST SP 800-185 examples, FIPS 197 material, IETF RFC 9591 / RFC 9861 vectors, La Jolla covering designs, Inter outlines, and MathJax/TeX-derived figure outlines. These are distinct provenance streams, not one blanket license grant.

## Transformation and selection behavior observed statically

- The `read()` helper reads each named input as bytes and appends a SHA-256 digest line to the generated output header.
- The script parses NIST JSON projections, Wycheproof JSON, and `.blb` data; it selects, filters, re-encodes, hashes, and combines records into a shared textual format.
- The small mode deliberately selects subsets (including selected NIST groups, a fixed set of Wycheproof verification cases, and selected hash-vector lengths). Full mode includes additional input families and locally constructed edge cases.
- Some outputs are not verbatim upstream records: the script computes prehashes, SHA3-256 digests, packed/shared key references, and locally constructed verification edge cases. The generated file therefore mixes selected/transformed upstream test material and authored test cases.
- The generator documents excluded cases and special treatment for undecided private-key checks. That selection logic is part of the provenance record.

No generator or input was executed. These observations come from reading the pinned script and the generated file's header/initial records.

## Input digest evidence recorded in generated output

The inspected `cases.txt` header records these SHA-256 digests:

| Family | Input basename | SHA-256 |
|---|---|---|
| NIST ACVP | `ML-DSA-keyGen-FIPS204/internalProjection.json` | `6027a0ad263de2fa4a96a6bc086b17daa494dcadeb4a51e31b1258225c1d382f` |
| NIST ACVP | `ML-DSA-sigGen-FIPS204/internalProjection.json` | `9217e65242588b63fb8169cd64d1d92f6611cf41380802d7e043fffc07b0562a` |
| NIST ACVP | `ML-DSA-sigVer-FIPS204/internalProjection.json` | `85827fd9f058d617b956301d342f2792d66ff188987ccce87f014f0bdb282457` |
| Wycheproof | `mldsa_44_sign_seed_test.json` | `b29b0dcca2e52c988e1b9c06f8b521889ffbaadfc6a9dbf52f0f8f4c5b6b92` |
| Wycheproof | `mldsa_44_sign_noseed_test.json` | `ee55e18b1944db496b2539d3884dfacc04a96db21bcec239063df5e4cd1ee6cb` |
| Wycheproof | `mldsa_44_verify_test.json` | `0ca1b5df4575263e29b31fae7569a3da41df9a3b6fee56720a992d0cd1153b68` |
| Wycheproof | `mldsa_65_sign_seed_test.json` | `d72e9c2f514c9f7490c33785ae0027d942ba2c45a9b8ebfc8fb1802b4913bf38` |
| Wycheproof | `mldsa_65_sign_noseed_test.json` | `8587a53e7e3ca20b006b661316b89c762acdecf3fa902746b01cbc09fe14130d` |
| Wycheproof | `mldsa_65_verify_test.json` | `49ac366d76115eab56b7116f10d06e288e6f23fe6cfb90b26bfb2d731a8d1e02` |
| Wycheproof | `mldsa_87_sign_seed_test.json` | `e83c292318134faa6af777e86c619c4643e2705dba91dfa5adcd1fddfd4f40ce` |
| Wycheproof | `mldsa_87_sign_noseed_test.json` | `bd4c997f1fb90d985dbcca9a5ab52cef1f5c22d2cc0ba332d8dbe68703a5b40d` |
| Wycheproof | `mldsa_87_verify_test.json` | `e9e04216d4217265a5affba2568476d35742dbd8ffc9d4c23b3441334a08a224` |
| SHA3 crate data | `sha3_224.blb` | `9c6676da06e149cf2f71be4b4554d042f7c5fa6d5f43696a30ca8d6747c85a23` |
| SHA3 crate data | `sha3_256.blb` | `00e7834e0abc16614b772a0c6245a29c16807e79c54aa153b008f11cd26268d6` |
| SHA3 crate data | `sha3_384.blb` | `cd4d9c607c5518a0274415b89512ea4cb9be3fd25edf8269aef566d904b797e9` |
| SHA3 crate data | `sha3_512.blb` | `f551f332df7fc50b313544aadad361ce3ce5fd91f21259b93c64b35157904be3` |
| SHA3 crate data | `shake128.blb` | `5900de7f0e09bfd290bee04b183f69fef8407a022491f5f6018cad737de53e4a` |
| SHA3 crate data | `shake256.blb` | `4b65535c6e28e34f840df71b6dd0d99f51bac13d191e3769861e8560bf9d2373` |
| SHA3 crate data | `cshake256.blb` | `9ff795a294dfe075e4d1b9d04897ab9dc7d20f625eab2dd10f5c2930d756dbf4` |

## Independent upstream byte verification (2026-12-30)

All 19 SHA-256 values listed above were independently recomputed over the corresponding upstream file bytes and matched the digests recorded in `cases.txt`:

- NIST ACVP-Server tag `v1.1.0.40`, commit `d98cad66639bf9d0822129c4bcae7a169fcf9ca6`: all three ML-DSA internal-projection JSON inputs matched.
- Rust crate source `randombit/wycheproof-rs`, commit `d49e6f4040d79beacff8c5a7e470cac725dc1eba`: its manifest at that commit declares `wycheproof 0.7.0`; all nine ML-DSA JSON inputs matched.
- RustCrypto/hashes tag `sha3-v0.10.9`, commit `1637e892b5658941d04a4d895165b66780c7d7ab`: its `sha3/Cargo.toml` declares version `0.10.9`; all seven `.blb` inputs matched.

The verification compared SHA-256 computed from the retrieved upstream bytes with the 19 header values; it did not execute the generator or transform the data. The current `cases.txt` small-input set is verified at these refs. The full-mode input set has since received a separate pinned-byte inventory below; because `cases.txt` is the small set and the full output is not stored here, those full-mode hashes cannot be compared with a committed full-output header.

A matching digest supports byte-identity/provenance correlation for these inputs. It does not by itself establish legal permission, authorship, authenticity of the upstream publisher, correctness of vector semantics, completeness of the generated output, or cryptographic security.

## Notice scope and unresolved path reconciliation

The inspected NIST notice says NIST-developed software may be copied/distributed if the notice remains intact, modified works identify the change/date/nature, and NIST is acknowledged as the source. It also provides the material "AS IS". Its applicability to each referenced ACVP-derived test vector and each transformed output must be confirmed by the responsible legal reviewer; presence of the notice alone does not settle scope.

The discrepancy has now been reconciled against the exact pinned Git tree. The earlier inventory used incorrect `third_party/Apache-2.0.txt` paths. The actual license files are `notes/000002-fast-p521-p384/code/small/testdata/LICENSE.wycheproof`, `notes/000002-fast-p521-p384/go/testdata/LICENSE.wycheproof`, `notes/000003-fast-mlkem-mldsa/vectors/LICENSE.wycheproof`, `notes/000006-faest/potluck/rust/vectors/LICENSE.wycheproof`, `notes/000010-single-framework/lean/LICENSE.wycheproof`, and `notes/000014-standards/vectors/LICENSE.wycheproof`. All six paths resolve to Git blob `7a4a3ea2424c09fbe48d455aed1eaa94d9124835`, whose contents are the Apache License 2.0 text. This corrects the path error; it does not establish the exact upstream origin, copyright attribution, or full payload-to-license mapping for every vector file.

## Required next steps

1. Obtain the exact upstream source trees/commits for ACVP-Server, Wycheproof, and `sha3`; independently hash the referenced inputs and reconcile them with the generated header.
2. Record generator arguments, exact input directory tree identities, generator blob SHA, output blob SHA, and whether the output corresponds to `small` or `full`.
3. Map each output record to its originating upstream input or classify it as a locally authored edge case; review subset/exclusion logic and transformations.
4. Resolve the NIST notice's applicability, Apache-2.0 attribution/NOTICE obligations, and other third-party rights at the actual source versions.
5. Reconcile all third-party notice paths against the pinned tree and inspect every claimed notice and payload.
6. Keep vectors and generated assets link-only/metadata-only until an artifact-specific rights and technical review approves a narrower disposition.

## Current disposition

- The generator and generated vector file are provenance artifacts, not validated outputs.
- The generated vectors are mixed-origin, transformed, and partially locally constructed; they are not a single homogeneous third-party payload.
- No generator, build, test, proof, benchmark, package installation, or source execution was performed.
- No redistribution clearance, cryptographic assurance, production suitability, or runtime authorization is claimed.

## Related records

- [Partial third-party/dependency audit](third-party-dependency-audit.md)
- [Source qualification](source-qualification.md)
- [Canonical artifact schema](../../schemas/crypto-research-artifact.schema.json)
- [Framework tracking issue #5](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/issues/5)


## Full-mode upstream input byte inventory (2026-12-30)

The generator README confirms that `cases.txt` is the small set and is not part of the full set because the NIST ACVP revisions differ. The full set is source-described as 5,818 cases: 2,363 ACVP, 1,631 Wycheproof, 1,792 `sha3` crate known-answer records, and 32 locally authored cases. The README says 21 Wycheproof cases with undecided secret-key validity are excluded; ACVP hash cases ending inside a byte, Monte Carlo and large-data cases, cSHAKE with a function name, and cSHAKE128 are excluded; outputs ending inside a byte are compared on whole bytes. These are source-authored descriptions and counts, not independently regenerated or tested here.

The full-mode ACVP input reference `c719d09` resolves to commit `c719d09ba78c58c8a2083f0967c23fafb2e088bc`, whose commit message is `RELEASE/v1.1.0.44`; GitHub reports the commit unsigned. The following 11 full-mode NIST JSON inputs were retrieved at that exact commit and SHA-256 was independently computed over the retrieved file bytes. Git blob IDs and byte lengths are included as additional identity evidence:

| Full-mode ACVP input | Bytes | Git blob SHA | SHA-256 |
|---|---:|---|---|
| `ML-DSA-keyGen-FIPS204/internalProjection.json` | 882,437 | `9ee99da9c689eb7f8de2c68e29706251923fc93d` | `d4f2771fcb883f8cb77503b6e10416b0e2d4f7c20f5cd4998fa387a3b8ac9c8c` |
| `ML-DSA-sigGen-FIPS204/internalProjection.json` | 8,959,562 | `681285cb4ffccd421c6c4e263774c63208036b8e` | `ba88872cab864233a00a440bd8702fc6592ab28c46f556d608c82e36a6b0d3b6` |
| `ML-DSA-sigGen-FIPS204-tr1/internalProjection.json` | 17,914,201 | `20c7ea31f83580b4166c7ff9e7278f9bedee8ea8` | `b2dc5c6a0659c5550385be95a711fbf324e42707dfc9dd7e048c0c322ad5421e` |
| `ML-DSA-sigVer-FIPS204/internalProjection.json` | 4,641,144 | `07b7d2561077dd33f3811df40745f357ae91cf4f` | `4854f7925098fab1a5d934ad9d18c7173588257fded326749977630d5fe9173a` |
| `SHA3-224-2.0/internalProjection.json` | 1,341,651 | `f0e92b98a74d5176ea0ca82cfb67139b09ddcab7` | `9ae4b1480d15526b29498d442125dfcfe80d74fe74c1b56fa840b1fae702ae34` |
| `SHA3-256-2.0/internalProjection.json` | 1,217,364 | `244859d48ca4575de5cf8c9db4973a03dcdd23cf` | `dba4689436c7e440e61dc517210def3e8e09e50c0e9eff29ea66d89bdd0f2c63` |
| `SHA3-384-2.0/internalProjection.json` | 1,170,822 | `8ad8359f18cd55ab5582c131881d49368377f7b2` | `e9eae46bd676dc82e911dcc3af92ef0093e0118615b62ab431086fce47574396` |
| `SHA3-512-2.0/internalProjection.json` | 1,148,507 | `c86c858b7d88effaa69eba499d78a0eea2007c8e` | `b0521468a178f7fd362d63319aa69b708885d08f0c71cee99ac70729f5bdf64b` |
| `SHAKE-128-FIPS202/internalProjection.json` | 871,436 | `03922f2868fde6eaa1787ee83b868b1d3b573c95` | `1cbebb33db1f7e86ca265f89705dfac95cf90e8e0807b378e088af42cd0ae5db` |
| `SHAKE-256-FIPS202/internalProjection.json` | 953,531 | `ac5c044f267dd7bdf2cfded5e6e79147cacf1866` | `a9348d17e009cad62a2baa70160353f5bca936a27116f60dd5811f39b91c6991` |
| `cSHAKE-256-1.0/internalProjection.json` | 60,174 | `539239f2049f061d6f7622bdd39d9a18c05c7c7e` | `a9c56eb3d40221b5515a42acc04d8c2adac6cf03846ad5b3a8bb7ec37790d24d` |

Combined with the nine Wycheproof 0.7.0 JSON files and seven `sha3` 0.10.9 `.blb` files independently verified above, the complete set of input-file families named by the pinned generator for `full` mode now has byte-level source identity records. The 11 full-mode ACVP digests are a new inventory, not matches against an output header: no full-mode generated file was present in the inspected repository snapshot, and no generator was run. The ACVP commit's unsigned status also means this digest inventory does not independently authenticate the publisher or release.

The generator and README were inspected statically to determine the input filenames and transformations. No JSON was parsed for semantic validation beyond reading the generator and README; no generated records were regenerated, no full-set test count was independently recomputed, and no crate, Lean proof, or benchmark was executed.
