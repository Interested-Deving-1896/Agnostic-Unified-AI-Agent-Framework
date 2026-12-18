# BDFS Namespace Contract Tests

Run the standard-library fixture checks from the repository root:

```sh
python3 -m unittest discover -s tests/contract -v
```

These tests check that the versioned contract schema and conformance scenarios
remain structurally consistent. They do not exercise a live BDFS mount.

Live provider conformance must run in a disposable Linux environment with a
pinned BDFS revision and the required BTRFS, DwarFS, FUSE, and privilege
prerequisites. Never run destructive storage tests against a production host.
