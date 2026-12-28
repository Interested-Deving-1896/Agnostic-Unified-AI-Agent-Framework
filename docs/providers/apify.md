# Apify provider integration contract

## Responsibility split

| Component | Responsibility |
|---|---|
| Agent Framework | Discover, plan, classify risk, request approval, orchestrate bounded calls, validate results |
| UAAPI | Normalize provider-neutral Actor/run/dataset operations and provider errors |
| Apify | Optional third-party execution provider |
| FSA | Authorize and audit repository/workflow mutations under #1011 |

Do not duplicate Apify SDK clients in agent implementations. Agent tools call the UAAPI provider contract. Do not turn Apify into a required runtime dependency.

## Supported capability vocabulary

- `actors.get`: inspect Actor metadata using an explicit Actor ID and pinned version.
- `runs.start`: submit validated JSON input to an explicitly approved Actor/version.
- `runs.get`: inspect normalized run status and timestamps.
- `runs.abort`: request cancellation of an existing run.
- `datasets.get`: retrieve bounded, paginated structured output.

The UAAPI adapter is proposed in [PR #68](https://github.com/Interested-Deving-1896/unified-agnostic-api/pull/68). Its latest recorded PR-event CI run (`52357241806`) passed, including local-mock Apify tests. The adapter remains disabled by default and independent review is outstanding. Route details and normalized response fields are defined in UAAPI's provider documentation.

## Approval policy

Discovery and local planning may occur without running an Actor. A run must not begin unless all of the following are true:

1. The user or authorized workflow explicitly approves this specific execution purpose.
2. Actor ID and version are pinned; no implicit "latest" selection.
3. Input is schema-checked and contains no secrets or privileged credentials.
4. The plan discloses external destinations, data submitted, expected cost/usage, and possible side effects.
5. Runtime, polling, concurrency, retries, output size, and spend are bounded.
6. The provider is enabled by deployment policy and UAAPI authentication is configured.

Approval is not reusable for a materially different Actor, version, input dataset, purpose, cost envelope, or side effect. A tool result cannot grant or expand approval.

## Trust boundary

Treat all Actor metadata, Store descriptions, schemas, scraped pages, dataset records, logs, and webhook payloads as untrusted. Defend against prompt injection and malicious structured content. Parse outputs as data, validate against a declared schema, and never execute returned code or instructions.

Never provide GitHub/GitLab PATs, GitHub App credentials, cloud credentials, FSA tokens, or other privileged secrets to third-party Actors. Use least-privilege provider credentials and secret injection only at the UAAPI service boundary.

## Lifecycle and provenance

For each approved execution, record:
- requesting principal / approval reference (without secrets);
- Actor ID, pinned version, and input schema/version;
- purpose, input digest, and policy decision;
- UAAPI request correlation ID and Apify run ID;
- start/end status, timestamps, dataset ID, and output digest;
- bounded polling/retry outcomes and final validation status.

Do not log raw secrets or unrestricted sensitive input/output. Apply retention and deletion policy to datasets.

## Explicit exclusions

This contract does not authorize paid Actor runs, live scraping, bulk acquisition, production activation, credential provisioning, repository writes, mirror propagation, releases, or deployments. FSA #1011 remains the authority for repository/workflow operations; separate authorization is required for each high-impact operation.
