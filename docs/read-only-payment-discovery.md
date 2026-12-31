# Read-only RTR public-documentation discovery

This tool contract permits agents to summarize public Payments Canada and provider documentation only. It is not a banking connector.

**Permitted:** fetch/inspect public documentation through separately approved public-source retrieval; retain URL, source class, access time, and freshness warning.

**Denied:** customer account data, balances, transaction records, account identifiers, credentials, account linking, payment initiation/cancellation, fund movement, consumer-app automation, and inferring API availability from RTR participation.

KOHO's indirect settlement participation is a rail-participant fact, not evidence of a supported public developer API. The agent must preserve the distinction among rail, participant, settlement agent, consumer application, and partner/developer channel. Unknown or unverified fields stay unknown.

The contract's `execution_enabled: false` and default-deny policy are normative. Any future expansion beyond public documentation requires a separately reviewed and authorized capability contract.
