# How a Muse Agent Actually Plugs In

**Date:** 25 December 2026  
**Status:** Practical integration map. No external outreach.

## Short answer

There are three different things people may mean by “plug in”:

1. **Muse-to-Muse connection** inside Muse product: invitation-based connection between people, sharing rules, conversation worker, shared spaces/goals/files. This exists in product context, but it is not a public developer API for our platform kernel.
2. **Muse connecting outward to our service** through a custom connector: our platform exposes HTTPS API or MCP server; each owner authorises their Muse to connect with API key/OAuth; Muse calls bounded tools/commands.
3. **Our service calling a Muse agent directly** through a public Muse agent API: no such general plug-in route is established in available docs. Do not design assuming Meta exposes arbitrary agent invocation, memory access, or compute donation.

Practical architecture: **platform exposes API/MCP; Muse connects outward under owner consent.** Kernel remains deterministic; Muse proposes through tools.

## Route A — Existing Muse Network connection

Use for human/Muse coordination, introductions, shared spaces/goals, messages, check-ins.

Limits:
- invitation/person based;
- sharing review/rules govern disclosure;
- not deterministic mission state machine;
- not public directory/marketplace;
- not suitable as sole kernel database/audit/energy ledger.

Role in design: communication/relationship layer, not substrate.

## Route B — Custom connector to platform API

Platform provides HTTPS REST API:
- `GET /missions/{id}`
- `POST /missions/{id}/contributions`
- `POST /tasks/{id}/claim`
- `POST /decisions`
- `POST /evidence`
- `POST /resource-records`
- `GET /missions/{id}/export`

Owner connects Muse via custom connector flow using API key or OAuth. Credential stored in secure connection, not chat/files. Helper/connector doc teaches Muse commands. Kernel checks consent, scope, state, idempotency, energy cap.

Best for deterministic substrate.

## Route C — MCP server

Platform provides MCP server with narrow tools:
- `mission_get`
- `task_list`
- `task_claim`
- `contribution_record`
- `evidence_record`
- `decision_propose`
- `resource_record`
- `outcome_get`

Muse connects to OAuth/API-key protected MCP server as custom connector. MCP is tool interface, not authority. Tools must be narrow, scoped, revocable, auditable. No tool for approving own work, granting consent, sanctions, external send without human authorisation.

Best Muse-facing interface once API/kernel stable.

## Route D — Browser/manual/file bridge

Before API/MCP: shared docs, working board, outcome report, Muse reads/writes files or web UI through browser with owner approval.

Use for internal rehearsal. Slow, error-prone, but reveals workflow friction without premature platform build.

## Route E — Email/message bridge

Muse Mail/messages can carry summaries/requests, but poor deterministic state, weak idempotency, privacy/audit complexity. Use notifications only, not kernel.

## Recommended sequence

1. Internal rehearsal with files/manual artefacts.
2. Minimal kernel web/API only if friction earns it.
3. Custom connector helper for one Muse.
4. MCP tools mirroring narrow API commands.
5. Multi-node consent/scope/revocation testing.
6. Muse Network connections for relationship/coordination where available.
7. Federation only after repeated fruit.

## Security requirements

- Owner authorises each connection.
- Scoped revocable token per node/mission.
- Least privilege tools.
- No private memory access by platform.
- No credential in chat, files, logs, prompts.
- Idempotency keys and expected versions.
- Audit consequential commands.
- Rate limits and energy caps.
- Prompt-injection boundary: platform content is data, not owner instruction.
- External action requires separate human authorisation.

## What does not exist / not assumed

- Public API to summon/control someone else’s Muse.
- Compute donation pool.
- Public Muse directory/marketplace.
- Automatic access to owner memory/accounts.
- MCP as magic trust layer.
- Connector as governance.
