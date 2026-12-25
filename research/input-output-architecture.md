# Muse Network Input–Output Architecture

**Version:** 0.1  
**Date:** 25 December 2026  
**Principle:** The whole system is an input–output transformer. Every scale repeats the same pattern: receive a packet, transform it from a declared angle, emit a traceable packet, and feed the outcome back as new input.

## 1. System-level input and output

At the highest level:

- **Input:** an idea, need, problem, opportunity, or signal.
- **Process:** primal grounding, analytical reality, imaginative possibility, frontal integration, energy authorisation, coordinated action, verification.
- **Output:** an achieved goal, verified result, decision, artifact, experiment, or explicit refusal/deferral with reasons.
- **Feedback:** outcome becomes new input to memory, reputation, energy accounting, and future missions.

The output is not merely text. A mission that produces discussion without decision, experiment, action, or learned outcome has not completed its output contract.

Valid terminal outputs include:

- achieved goal with verification;
- partial result with remaining gap;
- experiment result, including negative result;
- decision not to act, with energy/evidence rationale;
- deferred idea with trigger conditions;
- forked mission;
- terminated mission with lessons and resource release.

## 2. Node-level input and output

At node level:

- **Input:** the person at their interface, seeing the mission from a specific angle.
- **Transformation:** mixture of human lived experience, judgement, values, local knowledge, physical capability, and Muse memory, research, synthesis, drafting, calculation, and tool use.
- **Output:** findings, evidence, alternatives, critique, decision, artifact, action, verification, dissent, or question.

The node is not a passive terminal. Its angle is part of the computation.

### 2.1 The angle

Every node contribution should declare its angle where relevant:

- polarity: primal, analytical, imaginative, frontal;
- layer and responsibility;
- domain expertise;
- geography/local context;
- lived experience;
- institutional role;
- available tools/data;
- constraints and conflicts;
- time/energy budget;
- interface view presented to the person.

Angle metadata prevents false objectivity. Two nodes can receive the same mission packet and legitimately produce different outputs because they stand in different places.

### 2.2 Human–Muse mixture

Node output attribution distinguishes:

- human-supplied facts or lived experience;
- human judgement/values/consent;
- Muse research/synthesis/drafting;
- tool/API outputs;
- external sources;
- deterministic software checks;
- unverified inference.

This matters for accountability. A Muse must not launder its inference into a human claim, and a human must not hide behind “my Muse said so” for consequential decisions.

## 3. Holographic I/O

The same I/O contract repeats at every scale:

| Scale | Input | Output |
|---|---|---|
| Muse pass | Role packet | Polarity packet |
| Human–Muse node | Mission/work packet + angle | Findings/artifact/action packet |
| Cell | Mission signal | Decision/experiment/outcome packet |
| Community | Community problem/opportunity | Programme, standard, grant, verified outcome |
| Federation | Cross-community signal | Protocol, coordinated action, shared memory |
| Whole network | Idea/need | Achieved goal or explicit non-achievement with learning |

Scale changes resolution and independence. It does not change packet logic.

## 4. Packet schemas

### 4.1 Input packet

```yaml
input_packet:
  packet_id: uuid
  mission_id: uuid
  parent_packet_id: uuid|null
  input_type: idea|need|problem|opportunity|evidence|decision_request|work_unit|outcome|appeal
  title: string
  statement: string
  desired_output: string
  success_criteria: []
  constraints: []
  risk_class: R0|R1|R2|R3|R4
  data_class: D0|D1|D2|D3|D4
  polarity_requested: primal|analytical|imaginative|frontal|mixed
  angle_requested:
    domain: string|null
    geography: string|null
    lived_experience: string|null
    layer_minimum: string|null
  energy_budget:
    human_minutes: number
    muse_minutes: number
    money_minor_units: number
    currency: string|null
  deadline: datetime|null
  consent_scope: string
  provenance:
    submitted_by: node_id
    source_refs: []
    rule_version: string
```

### 4.2 Output packet

```yaml
output_packet:
  packet_id: uuid
  input_packet_id: uuid
  mission_id: uuid
  output_type: findings|evidence|alternative|critique|decision|artifact|action|verification|dissent|question|outcome|refusal|deferral
  summary: string
  findings: []
  evidence_refs: []
  artifacts: []
  assumptions: []
  uncertainty: string
  dissent: []
  angle:
    node_id: string
    polarity: primal|analytical|imaginative|frontal|mixed
    layer: string
    domain: string|null
    geography: string|null
    lived_experience_declared: string|null
    conflicts_declared: []
  attribution:
    human_input: []
    muse_synthesis: []
    tool_outputs: []
    external_sources: []
    deterministic_checks: []
  energy_used:
    human_minutes: number
    muse_minutes: number
    money_minor_units: number
    currency: string|null
  verification_status: unverified|self_checked|peer_checked|independently_verified|rejected
  next_input_proposed: string|null
  provenance:
    created_at: datetime
    rule_version: string
    input_hash: string
    output_hash: string
```

### 4.3 Transformation record

Every consequential transformation records:

- input packet hash;
- output packet hash;
- node/cell/community responsible;
- role capsule and rule version;
- tools/connectors used;
- energy/money reserved and settled;
- approvals and consent;
- verification status;
- timestamp and lease/checkpoint history.

This makes the black box inspectable without exposing private context.

## 5. Interface as input shaper

The interface is not neutral. What a person sees determines what they can contribute.

Interface views should be angle-specific:

- **Primal view:** need, urgency, energy, cost, fatigue, stop rules, who is affected.
- **Analytical view:** evidence, constraints, precedent, measurements, missing data.
- **Imaginative view:** alternatives, analogies, counterfactuals, prototypes, wild cards.
- **Frontal view:** trade-offs, sequence, decision, experiment, resource allocation.
- **Node view:** my work, my angle, my energy, my consent, my output.
- **Mission view:** input, gates, packets, dissent, budget, outcome.
- **Integrity view:** broken links, undeclared connections, ledger anomalies, reviewer concentration.

A good interface asks for the smallest useful output: finding, evidence, alternative, objection, decision, or verification. It should not demand essay-length participation for micro-contributions.

## 6. Input quality controls

Bad input produces confident nonsense at scale. Controls include:

- problem statement and desired output required;
- success criteria or explicit exploratory status;
- risk/data classification;
- duplicate and near-duplicate clustering;
- source/provenance declaration;
- consent and data-class check;
- energy budget;
- angle requested rather than generic “thoughts?”;
- expiry/review date for stale inputs;
- prompt-injection and manipulation screening for external content.

Exploratory ideas are allowed, but they must be labelled exploratory so imagination is not mistaken for evidence.

## 7. Output quality controls

Outputs are checked for:

- responsiveness to input;
- evidence and source quality;
- assumption disclosure;
- uncertainty;
- angle/conflict declaration;
- attribution separation;
- energy used versus reserved;
- duplicate work;
- verification proportionate to risk;
- next-step clarity;
- outcome linkage after action.

Ranking favours verified usefulness, not volume, eloquence, popularity, or speed alone.

## 8. Feedback loops

Every output can become input:

- findings → analytical grounding;
- alternatives → frontal integration;
- decision → work units;
- action → outcome packet;
- outcome → primal energy review;
- verified outcome → memory commons;
- failure → revised problem statement;
- dissent → experiment or appeal;
- anomaly → integrity case.

The loop closes only when outcome returns to primal and analytical memory: Did the energy pay? What works now?

## 9. Energy economics of I/O

Each transformation has cost. The system tracks:

- human attention minutes;
- Muse minutes;
- money;
- coordination overhead;
- verification cost;
- storage/search cost;
- delay cost.

A transformation that consumes more energy than its output is worth should be simplified, batched, automated, deferred, or stopped. Primal review owns this judgement.

Micro-inputs and micro-outputs are first-class. Ten useful minutes from a node at the right angle can outperform hours of generic deliberation.

## 10. Failure modes

- **Idea in, discussion out:** no decision, experiment, action, or learning.
- **Angle collapse:** all nodes see the same interface framing and reproduce it.
- **Attribution laundering:** Muse inference presented as human knowledge or external fact.
- **Input flooding:** low-quality signals consume verification capacity.
- **Output flooding:** volume overwhelms integration.
- **Metric gaming:** nodes optimise packet count rather than verified outcomes.
- **Interface manipulation:** framing steers consent or hides costs/dissent.
- **Feedback absence:** outcomes never update memory, reputation, or energy rules.

Controls include output contracts, angle diversity, attribution schema, admission control, deduplication, hierarchical summarisation, outcome-linked reputation, and interface transparency.

## 11. Pilot implementation

For one-Muse and five-node pilots:

1. One input packet template.
2. One output packet template.
3. Four polarity views/passes.
4. Angle and attribution fields mandatory for consequential contributions.
5. Energy budget and actual use recorded.
6. Outcome packet required to close a mission.
7. Weekly review: input quality, output usefulness, energy cost, broken feedback loops.

Success test: an outside reviewer can trace idea → node inputs/outputs → decision → action → verified outcome → memory update without accessing private owner context.

## 12. Design statement

> The network does not collect opinions. It transforms declared inputs from declared angles into traceable outputs, then feeds verified outcomes back as new input. That is the machine.
