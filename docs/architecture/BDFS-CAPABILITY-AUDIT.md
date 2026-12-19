# BDFS Capability Audit — Initial Source Review

- **Status:** Initial source inspection; not a runtime certification
- **Reviewed upstream:** [Interested-Deving-1896/btrfs-dwarfs-framework](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework)
- **Reviewed branch:** `main`
- **Purpose:** Ground the AI framework adapter in actual BDFS interfaces and record constraints before implementation.

## 1. Confirmed integration surfaces

The inspected BDFS source contains these concrete integration surfaces:

| Surface | Source | What the source establishes |
|---|---|---|
| Blend mount CLI | `userspace/cli/bdfs_mount.c` | `bdfs blend mount` supports a kernel ioctl path and an explicit/automatic userspace `fuse-overlayfs` path. |
| Kernel control UAPI | `include/uapi/bdfs_ioctl.h` | Blend mount/unmount and userspace blend mount are represented by ioctl structures and command numbers. |
| Daemon socket | `userspace/daemon/bdfs_socket.c` | A Unix-domain request/response interface exists for a fixed set of daemon commands. |
| Adjacent AI sidecar | `src/server/api.ts` and `src/bridge/daemon-client.ts` | These files implement an eggs-ai HTTP sidecar and an eggs-gui daemon client; they are not BDFS namespace APIs and are not reusable as the BDFS adapter. |
| Blend implementation | `kernel/btrfs_dwarfs/bdfs_blend.c` | Kernel implementation contains the BDFS blend filesystem behavior. |
| Blend integration tests | `tests/integration/test_blend_layer.sh` | Tests describe userspace overlay behavior, write-to-upper, copy-up, whiteouts, teardown ordering, and conditional kernel-path tests. |

The CLI source documents this mode selection: the default path attempts the kernel blend ioctl and falls back to the userspace blend ioctl when the kernel module returns `ENODEV`. The userspace path requires explicit BTRFS upper, DwarFS image, and overlay work-directory paths.

This establishes an integration route, not a guarantee that the kernel module or userspace dependencies are installed and operational on a particular host.

## 2. Filesystem interface vs. agent API

The kernel ioctl UAPI is a privileged host-control interface. It is not suitable as an agent-facing protocol. The framework must call a narrow native host adapter or gateway that validates requests and delegates only permitted operations.

The BDFS daemon socket is also local infrastructure, not a remote API. The similarly named TypeScript bridge in `src/bridge/daemon-client.ts` is explicitly a client for the eggs-gui daemon at `/tmp/eggs-gui.sock`, not the BDFS daemon. The HTTP server in `src/server/api.ts` is an eggs-ai sidecar that integrates with eggs-gui and exposes AI assistance endpoints; it is not a namespace provider. Neither file should be treated as evidence of a stable BDFS namespace API or reused for this adapter. The inspected socket implementation currently:

- Accepts newline-delimited JSON requests over a Unix-domain stream socket.
- Reads a request with a single `recv` call rather than a complete framed-message loop.
- Extracts fields using string matching rather than a real JSON parser.
- Creates the socket with mode `0660`.
- Contains privileged command-dispatch paths.

These observations are sufficient to prohibit direct exposure of this socket to remote agents or untrusted clients. They do not, by themselves, prove the full daemon has no additional controls elsewhere. Before relying on it, audit the complete daemon lifecycle, socket directory ownership, peer credential checks, command allowlist, argument validation, and privilege transitions.

## 3. Adapter decisions

1. Treat BDFS as the authoritative filesystem namespace and source of blend semantics.
2. Keep kernel ioctls, mount paths, and daemon administrative commands behind a privileged native adapter.
3. Do not forward agent-supplied JSON directly to the BDFS daemon socket.
4. Do not expose the daemon socket over TCP or a remote gateway.
5. Put authentication, operation-level authorization, capability checks, path normalization, quotas, deadlines, and audit correlation in the framework boundary.
6. Pin and record the exact BDFS revision and supported host profile used by each tested adapter build.
7. Preserve explicit kernel/userspace mode reporting; do not claim kernel mode when the userspace backend is active.
8. Fail closed for authoritative operations when BDFS is unavailable.

## 4. Contract and fixture baseline added by this framework

The initial versioned transport-neutral contract is:

- `schemas/bdfs-namespace-provider-v1.schema.json`
- `tests/contract/fixtures/conformance-cases.json`
- `tests/contract/test_contract_fixtures.py`

The fixture set covers upper precedence, lower read-through, writes to upper, copy-up, whiteout deletion, missing capability denial, path-escape rejection, and fail-closed behavior.

The Python tests currently validate schema/fixture structure and coverage only. They do **not** mount BDFS, call the daemon, validate JSON Schema with an external validator, or prove kernel/userspace equivalence.

## 5. Remaining evidence required

- Confirm the BDFS daemon socket protocol framing and complete authentication/authorization behavior.
- Review the complete daemon command allowlist and job lifecycle.
- Verify supported BDFS build/install instructions and kernel/userspace version compatibility.
- Execute the BDFS blend integration suite on a disposable Linux test host with required dependencies.
- Add a native adapter that uses only a documented, version-pinned interface.
- Add real integration tests for authorization, traversal, symlink/mount escape, copy-up, whiteout, crash recovery, and concurrent writes.
- Design and implement a dedicated BDFS namespace bridge; do not reuse the eggs-gui daemon client or eggs-ai HTTP sidecar as a BDFS provider.

## 6. Read-only source references

- [Blend CLI](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/userspace/cli/bdfs_mount.c)
- [Kernel UAPI](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/include/uapi/bdfs_ioctl.h)
- [Daemon socket](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/userspace/daemon/bdfs_socket.c)
- [TypeScript daemon client](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/src/bridge/daemon-client.ts)
- [Blend integration tests](https://github.com/Interested-Deving-1896/btrfs-dwarfs-framework/blob/main/tests/integration/test_blend_layer.sh)
