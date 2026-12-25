# AI-agent evidence workflow: Anacron CVE and Linux kernel optimization

**Date:** 2026-12-25  
**Purpose:** research and decision support, not autonomous remediation.

# Linux supply-chain finding and kernel optimization assessment

**Assessment date:** 2026-12-25  
**Mode:** evidence-led, read-only integration planning; no live host remediation, kernel installation, package deployment, or release.

## Finding A — Debian Anacron backdoor

Track **CVE-2026-159651**. The affected upstream Debian package versions are anacron **2.3-46 through 2.3-53**; Ubuntu 26.10 package **2.3-50ubuntu1** is explicitly identified as affected. Debian's fixed version is **2.3-53.1**. Debian 12 (bookworm) and Debian 13 (trixie) are listed as not affected because their package versions predate the malicious change. Do not infer derivative status from a distro family name: inspect the actual package source/version and vendor advisory.

The payload is unknown. A package update removes the known backdoor code but does not establish whether a host was previously compromised. If an affected package was installed, preserve evidence and follow the distribution's incident-response guidance; do not claim compromise or clean status from package version alone.

**Defensive inventory check (read-only):**
```sh
apt-cache policy anacron
dpkg-query -W -f='${Package} ${Version}\n' anacron 2>/dev/null || true
```
Compare the installed version against the affected range and the distribution's own fixed-version advisory. Never run a payload, create a trigger file, or test the backdoor on a production host.

## Finding B — x86 memory-management optimization

Track upstream commit **`909bdfd52e61aecc9cbceee0b95087524003e368`**, subject **`x86/mm: Remove the zapped-entry checks`**, authored by Kiryl Shutsemau. It removes 67 lines across five kernel files. The commit was merged into the **tip x86/mm development branch**; confirm its ancestry in the exact kernel source revision before treating it as present in a release or vendor branch.

The reported gains were measured in a KVM guest on Zen 4 with SafeRET enabled: 6% for 1 GiB anonymous-memory `MADV_DONTNEED`, 8% for shared-memory `MADV_DONTNEED`, and 5% for `munmap()`; transparent huge pages were unchanged. These are workload-specific results, not general CPU-performance guarantees. The change does not disable SafeRET/SRSO mitigation. Do not disable mitigations to chase performance.

## Shared acceptance requirements

- Record source URL, provider, package/kernel identity, full commit SHA, observation time, and evidence completeness.
- Separate confirmed upstream facts from derivative-package status and local-system observations.
- Treat missing, stale, conflicting, or incomplete evidence as **unknown**, never as safe/passed.
- Keep security disposition separate from performance qualification.
- Require exact source ancestry, supported configuration, build success, regression tests, and reproducible benchmark metadata before promotion.
- No automatic package installation, kernel installation, bootloader changes, reboot, mitigation changes, release, or mirror propagation.
- Preserve human approval and rollback/recovery gates for any future mutation.

## Primary references

- Debian CVE tracker: https://security-tracker.debian.org/tracker/CVE-2026-159651
- CVE record: https://www.cve.org/CVERecord?id=CVE-2026-159651
- Google Security disclosure (oss-security): https://www.openwall.com/lists/oss-security/2026/12/24/12
- Debian fixed commit: https://salsa.debian.org/debian/anacron/-/commit/1a02eb9a1b1adfa23c789dfcfadab5324d498ad7
- Kernel tip commit: https://git.kernel.org/tip/909bdfd52e61aecc9cbceee0b95087524003e368
- Kernel patch discussion: https://lists.openwall.net/linux-kernel/2026/11/05/2059
- Performance report: https://www.phoronix.com/news/Linux-7.5-x86-mm


## Agent workflow

1. Retrieve primary CVE, vendor package tracker, upstream source commit and patch discussion.
2. Distinguish direct evidence from media summaries and preserve source timestamps.
3. Resolve each target distribution/package independently; do not generalize Debian status to every derivative.
4. Verify the kernel commit against the exact target source SHA and identify whether it is merely in a subsystem branch, mainline, stable, or a vendor branch.
5. Compare build/test/benchmark results using equivalent configuration and hardware metadata.
6. Produce a recommendation with confidence, missing evidence, contradictory observations and a proposed verification plan.
7. Require a human security/kernel owner to approve any remediation or promotion.

Agents must not execute payloads, construct exploit triggers, disable mitigations, change package/kernel state, alter boot configuration, reboot, publish releases, or mark an asset clean without evidence. A confident-sounding summary is not an attestation.
