# Superfly agent ecosystem — source qualification notes

Audit snapshot: 2026-12-23. Public repository metadata and text files were inspected without installing, building or executing upstream packages. The commit hashes in the architecture document are inventory snapshots, not approved dependency pins. This is not a complete dependency, vulnerability or legal audit.

## Package/runtime surface

| Source | Declared runtime / version | Direct dependency observations | Initial disposition |
|---|---|---|---|
| [pi-sprites](https://github.com/superfly/pi-sprites) | npm 0.1.0; Node >=24 | `@fly/sprites ^0.3.0`; Pi coding-agent peer; TypeScript build; unit tests; separate live E2E script | High-priority Pi adapter candidate; live E2E must remain disabled in our qualification |
| [pi-durable-sprites](https://github.com/superfly/pi-durable-sprites) | npm 0.1.0; Node >=24 | Pi Durable ^1.1, pi-env ~1.1, Sprites SDK ^0.2.3, TypeBox; Vitest | Candidate durable Pi adapter; inspect lifecycle and persistence semantics before use |
| [sprites-js](https://github.com/superfly/sprites-js) | npm 0.3.0; Node >=24 | Bundles local `@fly/client-signals`; TypeScript build and integration tests | Low-level JS SDK candidate; provider adapter only |
| [sprites-py](https://github.com/superfly/sprites-py) | Python >=3.10; package 0.9.0 | httpx, websockets, client-signals; CLI entry point | Low-level Python SDK candidate; provider adapter only |
| [sprites-openai-agents](https://github.com/superfly/sprites-openai-agents) | Python >=3.10; package 0.2.2 | `openai-agents >=0.18.2,<0.28`; `sprites-py >=0.3,<0.9` | Optional agent-framework adapter; dependency range needs compatibility testing |
| [strands-sprites](https://github.com/superfly/strands-sprites) | Python >=3.10; alpha | `strands-agents >=1.59,<2`; `sprites-py >=0.7.2,<1`; pytest timeout configured | Research/qualification candidate only; documented output and cancellation risks remain blockers |
| [skills](https://github.com/superfly/skills) | Agent Skills/plugin payloads; not a single runtime package | Installs via skills CLI; includes Fly MCP, flyctl routing and broad platform operation references | Treat all skills as untrusted tool instructions; separate privileged platform actions from coding |
| [sprites-codex-plugin](https://github.com/superfly/sprites-codex-plugin) | Codex marketplace packages | Two separately installable plugins and MCP endpoints; Python packaging/validation scripts | Do not conflate Fly and Sprites plugin identities, endpoints or OAuth grants |

Node package manifests in the Pi and JS sources declare Node 24 or newer. The Python SDKs declare Python 3.10 or newer. Do not collapse these into a single shared runtime image; each adapter needs its own reproducible build and compatibility matrix.

## Security and workflow observations

- `pi-sprites` has a root SECURITY.md with private reporting instructions and explicitly identifies local credential leakage, untrusted project setup execution, cross-session routing, public RPC/service exposure and destructive-operation confirmation bypass as reportable trust-boundary risks.
- A root SECURITY.md was not found at the inspected main-branch paths for pi-durable-sprites, sprites-js, sprites-py, sprites-openai-agents or strands-sprites. This is a documentation/response-process gap to resolve with maintainers, not proof that no private policy exists.
- `pi-sprites` declares a distinct `test:e2e` script that targets a live environment. Our qualification must never invoke it without a separately approved, disposable test account and explicit authorization. Mock/unit-only tests come first.
- `strands-sprites` README documents that `working_dir` is not a filesystem boundary, command output is buffered without a size limit, and cancellation does not guarantee immediate remote process termination. A wrapper must enforce path isolation, streaming output caps, deadlines and independent teardown confirmation.
- `skills` bundles a hosted Fly MCP endpoint and references deploy, secrets, machines, networking, storage, volumes and billing-adjacent operations. Its destructive/billable confirmation hook is useful defense-in-depth but is not an authorization boundary for FSA. Never pass those privileges to a coding agent by default.
- `sprites-codex-plugin` documents independent Fly.io and Sprites plugin identities/endpoints and separate OAuth authorization. Marketplace discovery does not install a plugin, but installation and OAuth must remain separate user-authorized actions.
- SDK APIs support remote commands, filesystem transfer, services and checkpoints. These are powerful capabilities, not proof of isolation. Provider-side tenancy, persistence, snapshot retention, deletion guarantees, network policy, quotas, logs and billing semantics still require primary-source review and controlled qualification.

## Required next evidence before adapter approval

1. Resolve exact upstream commits and package-lock/uv lockfile hashes; inspect full transitive dependency graphs and generate SBOMs.
2. Review every install/build/publish script and GitHub Actions workflow, including action SHAs, permissions, fork-PR behavior, secret exposure and live integration triggers.
3. Check advisories and release history for all direct/transitive dependencies at the pinned revisions.
4. Confirm data residency, tenant isolation, VM lifecycle, persistence/retention, checkpoint confidentiality, network exposure, service URL defaults, resource quotas, deletion and billing behavior with current provider documentation.
5. Implement mock-only conformance against the Framework schema, including malicious path, credential, network, output-flood, timeout, cancellation and teardown-failure cases.
6. Only after independent review, consider a disposable test tenant with explicit authorization. No account linking, OAuth, API token, Sprite provisioning, remote execution, deploy, billable operation or production activation is authorized by this document.

## Decision

Sprites is a viable candidate for an optional remote execution backend, but none of the eight repositories is approved for installation or production use by this inventory. The Framework contract must remain provider-neutral; BDFS/Incus/local environments remain first-class; FSA #1011 remains the authorization authority.
