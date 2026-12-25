# Operational rehearsal protocol

Status: ready to recruit/run. Architecture frozen unless rehearsal exposes concrete failure.

## Participants
- Five independent humans, each own agent or manual participation.
- One independent observer/evaluator.
- Founder may observe only; founder cannot rescue coordination, privately redirect, authorise, or evaluate.

## Mission
Bounded internal decision/research task completable in one session or 14 days, with conflicting evidence and a consequential internal decision. No external beneficiary contact yet.

## Failure injections
1. Coordinator disappears halfway; backup must accept handoff explicitly.
2. Contradictory evidence from two nodes.
3. Participant dissents/challenges proposed decision.
4. Participant withdraws / consent revoked during work.
5. Communication overload/noise while handoff pending.
6. Agent replacement for one node if feasible.

## Rules
- Workarounds are evidence against design, not participant mistakes. Record every workaround.
- Silence is not consent.
- Agent recommendation is not human authorisation.
- No new architecture during rehearsal except safety/operational necessity, logged.

## Reconstruction test
Observer receives records only and must reconstruct: goal, current owner, decisions, dissent, evidence conflicts, revocations, handoffs, authoriser, unresolved items, next action.

## Evaluation
- Completion / explicit non-completion
- Coordination overhead ratio
- Founder interventions (target zero)
- Workarounds count/type
- Dissent survival
- Revocation effectiveness
- Participant willingness to return / preference vs ordinary tools
- Observer reconstruction accuracy
- Keep/change/cut/stop decision

## Stage distinction
- Operational rehearsal (this protocol): internal, no beneficiary contact; tests whether coordination mechanism works with real people under failure.
- Trial 001: separate later stage; tests whether functioning system produces independently verified external value for a beneficiary. Rehearsal completion is not Trial 001 completion.

## Format
Two-phase: (1) single-session mechanics rehearsal with failure injections; (2) multi-day asynchronous continuation (3-7 days) testing continuity, disengagement, recovery, returning-participant legibility. If only one is possible, multi-day is stronger evidence but slower; single-session alone cannot prove continuity.

## Ordinary-collaboration comparison
Before: each participant records normal tools/method and expected time. After: would you rather have used normal tools? What was easier/harder? Would you return? Observer compares outcome quality, time, coordination overhead, and reconstruction against ordinary group chat/docs baseline where feasible.

## Workaround log
Record time, participant, trigger, workaround, duration, success/failure, information lost, and design implication. Successful workarounds still count as design evidence.

Comparison method: where feasible, same participants complete a comparable task with ordinary tools; record actual time, output quality, coordination effort. Estimates alone are weak evidence. Primary human outcome: voluntary return for phase two, trust in records, independent work without founder rescue.

## Participant/agent model
Each participant brings their own existing assistant (Muse, ChatGPT, Claude, local/custom) or participates manually. No dedicated network Muse is assigned; vendor identity grants no authority. A participant who already uses Muse connects that Muse as their delegate.

## Pre-invitation deployment checklist
- Private rehearsal hosting location decided; do not expose development server publicly.
- HTTPS, credential issuance/revocation, expiry, backups, rate limits.
- Each agent connection route tested (MCP/API/manual bridge).
- Minimal human-readable mission-state view.
- Observer read-only record access without unnecessary private data.
- Participant journey mapped: invitation -> consent -> connection -> contribution -> disagreement -> handoff -> withdrawal/revocation -> reconstruction.

## Deployment acceptance test
Evidence required before invitation: isolated private hosting; HTTPS verified; credential issuance/expiry/revocation tested; backup+restore demonstrated; rate limits; each agent route tested independently end-to-end; mission view understandable; observer read-only authorised records only (no private human-assistant conversations); withdrawal/revocation tested. First deployment: one private mission, five humans, optional agents, one coordinator, one observer, one mission-state view, complete records. Test full participant journey before inviting five people.
