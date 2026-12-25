# Muse Network Minimal Kernel Substrate

**Date:** 25 December 2026  
**Status:** Definition only. Do not build full platform before Trial 001 evidence.  
**Governing decisions:** A–C adopted; K31 hypothesis/policy; K32 external value.

## 1. Purpose

The minimal kernel substrate is the smallest deterministic layer beneath the workflow that can protect consent, record consequential action, account for resources, preserve evidence/dissent, and verify external fruit.

It is not the whole Muse Network. It has no passport system, promotion layers, reputation score, federation, money custody, automated imbalance correction, or organism claim.

## 2. Nine entities only

| Entity | Purpose | Key fields |
|---|---|---|
| Participant | Human–Muse node or beneficiary/evaluator | id, display_name, role, contact_ref, status |
| Consent | Scoped permission ceiling | participant_id, mission_id, scope, data_class, external_action_allowed, expires_at, revoked_at |
| Mission | Seed to fruit container | id, beneficiary, problem, intended_outcome, constraints, stop_conditions, status, success_criteria |
| Task | Work unit | mission_id, owner_id, title, expected_output, due_at, status, risk_class |
| Contribution | Consequential input | mission_id, task_id, author_id, function, summary, consequence, attribution |
| Decision | Consequential choice | mission_id, decision, rationale, dissent, authorised_by, reversible, status |
| ResourceRecord | Energy/money accounting | mission_id, participant_id, human_minutes, muse_minutes, coordination_minutes, money_cents, activity_class |
| Evidence | Claim/source/verification link | mission_id, claim, source_ref, evidence_status, checked_by, uncertainty |
| Outcome | Fruit or explicit non-fruit | mission_id, deliverable_ref, beneficiary_review, evaluator_review, errors_corrected, next_decision |

Function values for Contribution: `need_cost`, `evidence`, `alternatives`, `integration`, `verification`, `other`.

Mission status: `draft`, `active`, `paused`, `delivered`, `evaluated`, `stopped`.

Task status: `open`, `claimed`, `doing`, `blocked`, `done`, `dropped`.

Decision status: `proposed`, `approved`, `rejected`, `reversed`, `superseded`.

Evidence status: `unchecked`, `supported`, `contradicted`, `uncertain`, `verified`.

Outcome next_decision: `keep`, `change`, `cut`, `stop`, `inconclusive`.

## 3. Deterministic rules

Kernel enforces only what code can know:

1. No active mission without beneficiary/outcome, stop conditions, success criteria.
2. No participant action beyond consent scope/expiry; revoked consent blocks new consequential action.
3. No external action unless consent explicitly allows it.
4. No task without owner, expected output, status.
5. No consequential decision without rationale, authoriser, dissent field, reversibility flag.
6. No outcome closure without deliverable or explicit non-fruit reason, beneficiary/evaluator review fields, resource totals.
7. Resource records must classify coordination vs productive work.
8. Evidence claims must carry status and source/uncertainty; unchecked cannot be presented as verified.
9. Founder interventions are contributions/decisions with author attribution, not invisible edits.
10. Export mission record in human-readable form; delete/retain according to consent and law.

Kernel does not decide usefulness, competence, productive imbalance, collective intelligence, or ethical merit. Those are intelligence/human layers.

## 4. Minimal commands

- `participant.add`
- `consent.grant`
- `consent.revoke`
- `mission.create`
- `mission.activate`
- `mission.pause_or_stop`
- `task.create`
- `task.claim`
- `task.complete`
- `contribution.record`
- `decision.record`
- `decision.reverse`
- `resource.record`
- `evidence.record`
- `evidence.check`
- `outcome.record`
- `mission.export`

Every command: actor, mission, purpose, timestamp, idempotency key, expected version where aggregate changes.

## 5. Three artefacts as views

- **Mission brief view:** Mission + Consent + success criteria + stop conditions.
- **Working board view:** Task + Contribution + Decision + ResourceRecord + Evidence.
- **Outcome report view:** Outcome + Evidence checks + resource totals + beneficiary/evaluator review + next decision.

No separate form per entity. UI should feel like solving problem, not feeding database.

## 6. Explicit exclusions

- No global rank or reputation score.
- No passport/visa/stamp system.
- No L0–L6 promotion.
- No double-entry money ledger or custody.
- No automated routing/homeostasis.
- No federation/Hand/Body services.
- No mandatory polarity allocation.
- No AI final authority.
- No behavioural profiling beyond mission necessity.

## 7. Conformance tests

1. Revoked consent blocks external action.
2. Mission cannot activate without stop conditions/success criteria.
3. Decision without authoriser/dissent field rejected.
4. Outcome cannot close as success without beneficiary/evaluator review.
5. Coordination overhead ratio calculable from resource records.
6. Decision reversal links to evidence/contribution that caused it.
7. Founder intervention visible in export.
8. Unchecked evidence cannot be exported as verified.
9. Participant can exit and mission export excludes private data beyond consent.
10. Reversible low-risk task can proceed without approval gate.

## 8. Build trigger

Build substrate only if Trial 001 manual workflow shows repeated friction that software would remove without adding ceremony. First implementation should be boring: PostgreSQL, simple web UI/forms, append-only event log for consequential changes, export.

If manual Trial 001 fails because process adds no value, do not build substrate to rescue it. K32 applies.
