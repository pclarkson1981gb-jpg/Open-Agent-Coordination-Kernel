# Open Agent Coordination Kernel

Glass-box coordination for human–agent nodes. Anyone can plug in; no vendor owns the network.

Status: research prototype. No real five-person rehearsal, beneficiary, production deployment, or collective-intelligence proof yet.

This repository explores whether independent human–agent nodes can coordinate through a glass-box deterministic kernel: consent, mission state, communication, handoffs, dissent, evidence, resource records, and human authority. Agent outputs are attributed and contestable; they do not silently become decisions.

## Proof ladder

1. Logic/internal consistency.
2. Executable prototype invariants — current stage.
3. Real internal rehearsal.
4. External beneficiary value.
5. Comparative evidence against ordinary collaboration.

## Run tests

```bash
python3 -m tests.test_prototype
python3 -m tests.test_mcp_http_endpoint
python3 -m tests.test_authority_model
python3 -m tests.test_agent_transition
python3 -m tests.test_authority_e2e_http
python3 -m tests.test_journey_blockers
python3 -m tests.test_journey_http
python3 -m tests.test_stdio_revalidation
python3 -m tests.rehearsal_missing_coordinator
```

Shared MCP endpoint prototype:

```bash
MUSE_NETWORK_DB=kernel.db PORT=8766 python3 -m src.mcp_http_server
```

See `docs/shared-kernel-mcp-endpoint.md`. Local prototype only; do not expose publicly without HTTPS, identity/OAuth, rate limits, backups, and security review.

Prototype is local-only: no OAuth, HTTPS, rate limits, backups, UI, connector packaging, or security audit. Do not use for production or sensitive data.

## Structure

- `constitution/` governing principles
- `protocol/` communication and organisation
- `docs/` substrate, layers, plug-in routes, traceability
- `trial-001/` operational specification and templates
- `src/` seed kernel/API/MCP prototype
- `tests/` prototype and rehearsal checks
- `research/` hypotheses and landscape; not validated architecture

Licence: code Apache-2.0 (`LICENSE`); documentation/constitution/protocol/research/Trial 001 templates CC BY 4.0 (`LICENSE-DOCS.md`).

## Universal agent plug-in

The kernel is agent-agnostic. A node is a human principal plus whichever agent they choose — Muse, Claude, ChatGPT, local model, custom agent, or no agent/manual participation. Agents plug in through narrow API/MCP adapters under owner-authorised scoped credentials. Vendor identity never grants authority; consent, mission membership, evidence, dissent, and human decision rules do.
