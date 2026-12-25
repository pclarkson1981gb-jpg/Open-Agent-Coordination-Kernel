# Muse Network Communication Protocol

**Date:** 25 December 2026  
**Status:** Internal design. External outreach paused until communication/organisation rehearsed.  
**Principle:** Muses absorb volume; humans receive judgement-sized signals.

## 1. Protocol goal

Move the right signal to the right node, in the right form, at the right time, with known attention cost, consent boundary, decision consequence, and escalation path — without flooding humans, hiding dissent, or creating shadow decisions.

## 2. Channels

| Channel | Participants | Default visibility | Use |
|---|---|---|---|
| Private node channel | Human ↔ own Muse | Owner-private | Values, consent, personal context, draft thinking |
| Muse coordination channel | Muse ↔ Muse | Mission participants on summary | Task routing, evidence clustering, handoffs |
| Cell working channel | Five nodes + Muses | Cell | Working board discussion, dissent, decisions |
| Human judgement channel | Humans, Muses support | Cell/Hand as needed | Values, conflict, consequential approval |
| Hand/Body channel | Cell representatives/Muses | Community/federation | Summaries, exceptions, surge, appeals |
| External channel | Named human ↔ beneficiary/public | Recorded summary | Only after internal readiness and authorisation |

No consequential decision lives only in private/social channel. It must enter decision record before execution.

## 3. Message envelope

Every consequential message carries:

```yaml
message_id: uuid
mission_id: uuid
thread_id: uuid
type: signal|evidence|alternative|challenge|decision_request|decision_record|task|handoff|escalation|outcome
from_node: participant_id
from_actor: human|muse|human_muse|tool
to: node|cell|hand|body|beneficiary|evaluator
function: need_cost|evidence|alternatives|integration|verification|coordination
urgency: silent|digest|interrupt|meeting
summary: one sentence
consequence: what changes if accepted
evidence_refs: []
uncertainty: low|medium|high + note
energy_cost_estimate: human_minutes, muse_minutes
decision_needed_by: timestamp|null
consent_scope: private|mission|community|public
expires_at: timestamp|null
```

Human-facing version shows summary, consequence, decision needed, dissent, cost. Full envelope available on demand.

## 4. Urgency classes

- **Silent:** logged Muse coordination; no human notification.
- **Digest:** included in daily/weekly summary.
- **Interrupt:** human decision/action needed before deadline; must state cost of delay.
- **Meeting:** ambiguity/conflict/commitment cannot resolve asynchronously.

Urgency inflation is protocol violation. Coordinator/verifier audits interrupt rate.

## 5. Routing rules

1. Route to smallest competent unit: node → cell → Hand → Body.
2. Route by function: need/cost, evidence, alternatives, integration, verification.
3. Route by consent: never send private context beyond scope.
4. Route by energy: respect node caps, rest, timezone, WIP limits.
5. Route by independence: verifier not author; approver not proposer for consequential work.
6. Cluster duplicates before human exposure.
7. Summarise upward; detail stays local unless exception.
8. Escalate only with state, evidence, dissent, options, decision needed.

## 6. Acknowledgement and silence

States: `sent`, `received_by_muse`, `seen_by_human`, `accepted`, `declined`, `blocked`, `expired`.

- Muse receipt is not human consent.
- Human seen is not approval.
- Silence is not consent for consequential/external/irreversible action.
- Low-risk reversible tasks may proceed under pre-agreed consent if no objection by stated time.
- Expired decision requests escalate or default to smallest safe reversible step/stop.

## 7. Thread discipline

- One thread = one mission question/decision/task.
- Thread owner responsible for summary and closure.
- New evidence appends; decision reversal creates linked record, not silent edit.
- Thread closes with decision, outcome, deferral reason, or fork.
- Long threads trigger Muse compression: state, agreements, dissent, open decisions.

## 8. Handoff packet

Required when work moves node/cell/timezone:

- mission state;
- goal and stop conditions;
- evidence and uncertainty;
- dissent/minority report;
- decisions already made;
- energy used/remaining;
- consent limits;
- next decision and owner;
- what not to do.

Receiver Muse checks completeness; incomplete handoff returns with missing fields, not human blame.

## 9. Dissent protocol

Challenge message must state:
- claim/path challenged;
- evidence or value at stake;
- predicted failure;
- test/alternative;
- severity: preference, material, safety/consent/legal.

Material dissent pauses consequential step until answered, tested, or recorded as minority report by authorised human. Safety/consent/legal dissent triggers bounded veto review.

## 10. Escalation ladder

1. Task owner + Muse resolve.
2. Coordinator reframes, clusters, assigns verifier.
3. Cell human judgement session.
4. Hand appeal/verifier pool.
5. Body constitutional review for rights/capture/systemic failure.

Escalation packet includes attempts made, energy spent, options, recommendation, dissent. Escalation without packet returns to sender Muse for compression.

## 11. External communication boundary

Paused currently. When enabled:
- named human sender;
- beneficiary consent/context;
- no AI impersonation;
- no promises beyond authorised scope;
- summary recorded in mission;
- personal data minimised;
- beneficiary can correct problem understanding;
- external feedback enters evidence/outcome, not private founder channel.

## 12. Anti-flood and anti-capture controls

- Interrupt budget per human/week.
- Broadcast requires audience justification.
- Coordinator cannot be sole router; alternate route to verifier/appeal.
- Founder messages tagged and counted like any node.
- Muse summaries preserve dissent and uncertainty; no smoothing away conflict.
- Metrics: interrupts, duplicate rate, decision latency, handoff failures, dissent conversion, coordinator concentration, fatigue.

## 13. Protocol tests

1. Duplicate signals cluster into one digest item.
2. Muse receipt does not count as human consent.
3. Material dissent pauses consequential decision.
4. Incomplete handoff rejected with missing fields.
5. Founder interrupt counts against same budget.
6. Private context does not cross consent scope.
7. Escalation packet preserves dissent/uncertainty.
8. External message blocked without named human authorisation.
9. Node rest/lease expiry reroutes task without guilt/shadow pressure.
10. Thread closure requires decision/outcome/deferral/fork.
