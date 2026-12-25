# Muse Network Code Traceability

**Question:** How does prototype code represent everything discussed?  
**Answer:** It does not. It represents only the smallest executable kernel slice that survived adversarial reduction.

## Represented in code

| Discussion | Code representation |
|---|---|
| Minimal substrate | participant, consent, mission, task, contribution, decision, resource_record, evidence, outcome tables |
| Consent sovereignty/revocation | require_consent, revoke_consent, external_allowed flag |
| Identity/auth | bearer token issue/hash/revoke/authenticate; actor override in API |
| Persistence/idempotency | SQLite file, idempotency table, replay/conflict test |
| Four functions | contribution.function need_cost/evidence/alternatives/integration/verification/other |
| Energy accounting | resource_record human/muse/coordination minutes, overhead ratio |
| Communication thin layer | thread/message, urgency, visibility, sender_type/principal |
| Organisation succession thin layer | handoff, acknowledgement, assignment_history |
| Dissent/human authority | decision challenge, dissent preserved, proposer cannot authorise own decision |
| Operational legibility | mission_state goal/tasks/decisions/evidence/disputed/pending handoffs/needs_attention |
| Plug-in route | HTTP API server + MCP-style JSON-RPC tools |
| Missing Coordinator rehearsal | simulated five nodes, contradictory evidence, dissent, handoff, revocation, overload |

## Partially represented

- Transparency/provenance: event table only; no hash chain, selective disclosure, connector registry.
- Evidence: claim/source/status only; no claim graph, verification workflow, reproducibility package.
- Organisation: handoff only; no role assignment engine, recall, appeal, Hand/Body.
- Communication: message/thread only; no queues, digest generation, notifications, routing, anti-flood enforcement.
- Energy: recording only; no caps, leases, WIP/backpressure, fatigue, capacity scheduling.
- Identity: participant/token only; human principal vs Muse identity vs platform identity not fully separated.
- Outcome/K32: outcome table exists; beneficiary/evaluator workflow not implemented.

## Not represented

- Million-node scaling, intermittent capacity, follow-the-sun relay.
- Cell/Hand/Body federation.
- Passport, layers/promotion, reputation.
- Money ledger/custody.
- Holographic scaling, dynamic imbalance automation.
- Brain/polarity cognition beyond function labels.
- Collective intelligence.
- Real Muse connector packaging/OAuth/UI/hosting/security audit.
- External beneficiary value.

## Interpretation

Code is a kernel seed, not the organism. It proves some deterministic rules can execute. It does not prove communication quality, organisation legitimacy, human preference, collective intelligence, or external fruit.
