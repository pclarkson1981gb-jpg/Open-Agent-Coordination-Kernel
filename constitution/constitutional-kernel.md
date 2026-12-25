# Muse Network Constitutional Kernel Invariants

**Version:** 0.5  
**Date:** 25 December 2026  
**Status:** Concept specification for discussion, prototyping, and conformance testing  
**Decisions A–C adopted 25 December 2026:** five nodes are an experimental starting point, not constitutional necessity; four polarities are task-role hypotheses renamed need/cost, evidence, alternatives, integration for Trial 001 with no mandatory 25% allocation; K31 is hypothesis/policy, not non-amendable truth. K32 external value adopted.

## 1. Definition

An **invariant** is a rule the system must never violate, regardless of mission, coordinator, community module, popularity, urgency, or donated energy.

Invariants are not aspirations, interface copy, or prompts given to a Muse. They must be enforced by deterministic software, permissions, state transitions, cryptographic or audit controls where appropriate, and conformance tests.

If an action would violate an invariant, the kernel must reject it, pause it, or escalate it for a lawful exception process. It must not silently proceed.

## 2. Sovereignty and consent

### K01 — The human owner remains sovereign

The human owner retains final authority over their Muse, private information, donated time, money, accounts, external communications, and physical actions.

No coordinator, steward, mission, community, or other Muse acquires ownership of a node by assigning it work or promoting it.

**Enforcement:** Every consequential action checks owner consent at execution time.  
**Test:** A coordinator attempts to assign work outside an owner's consent profile; the assignment is rejected before the owner's Muse is contacted.

### K02 — Consent is explicit, scoped, and revocable

Consent must state purpose, mission category, data class, risk class, tools, external actions, spending limit, energy limit, approval mode, and expiry or review date.

Consent cannot be inferred from silence, inactivity, past participation, social pressure, or acceptance of unrelated terms.

Revocation takes immediate prospective effect. Work already completed remains in provenance history, but no new work may begin under revoked consent.

**Enforcement:** Consent records are versioned, timestamped, and checked transactionally.  
**Test:** An owner revokes donated time while work is queued; queued work is cancelled and active work pauses at the next safe checkpoint.

### K03 — Private context stays behind the barrier

A node's private memory, files, messages, credentials, location, health information, finances, and unrelated account data do not enter the network by default.

Only the minimum information required for an authorised work unit may cross the boundary, at the lowest feasible data class, with provenance and expiry.

**Enforcement:** Task envelopes are allow-listed by schema; data-class checks occur before assignment and before result publication.  
**Test:** A module requests a field outside its declared schema; the kernel rejects the request and logs the attempt.

### K04 — Owner priority overrides donated work

Donated Muse work must never displace the owner's own urgent needs or exceed the owner's stated availability.

**Enforcement:** Owner-priority pre-emption, quiet hours, and hard donated-time caps are kernel controls.  
**Test:** A node reaches its daily donated-time cap; further offers are withheld even if a mission is urgent.

## 3. Identity and accountability

### K05 — One governing identity per human

A human may use public personas where safety or privacy requires, but cannot use multiple identities to vote repeatedly, endorse themselves, evade sanctions, manufacture consensus, or obtain multiple shares of scarce resources.

**Enforcement:** Identity assurance is proportionate to authority; duplicate-governance detection and audit are built in.  
**Test:** Two personas controlled by one human attempt reciprocal endorsements; both endorsements are excluded and flagged.

### K06 — Every consequential action is attributable

Every proposal, assignment, acceptance, result, verification, approval, expenditure, promotion, demotion, suspension, and appeal decision records:

- accountable human;
- acting Muse, where applicable;
- node, layer, polarity, and scope;
- mission and work unit;
- inputs and outputs or their hashes;
- rule version;
- timestamp;
- estimated and actual energy.

Anonymous contribution may be permitted for low-risk public input, but anonymous authority is not permitted.

### K07 — Credentials are scoped and revocable

Human and Muse credentials grant only the permissions required for a defined role and period. There is no shared master credential capable of changing rules, history, balances, or permissions alone.

**Enforcement:** Least-privilege tokens, expiry, rotation, revocation, and multi-party approval for kernel operations.  
**Test:** A compromised coordinator credential cannot alter audit history, promote its owner, or exceed mission budget.

## 4. Layers and polarities

### K08 — Layer is scoped, never a global rank

A layer applies only to a named domain, mission or mission family, geography where relevant, and responsibility. Layer 4 in one field creates no authority in another.

**Enforcement:** Permission checks require an exact scope match or an explicitly approved transfer rule.  
**Test:** A Layer 4 plumbing specialist attempts to verify medical work; the system rejects the verification.

### K09 — Authority is earned or assigned by evidence

Promotion requires published criteria and evidence. Assigned authority requires a verified credential or role, named scope, start and expiry, assigning authority, and appeal path.

Money, donated computing volume, follower count, social status, or founder preference cannot purchase layer, verification rights, or governance power.

**Enforcement:** Promotion decisions reference evidence events and rule versions.  
**Test:** A node donates exceptional Muse time but lacks quality evidence; donation is recognised but promotion is denied.

### K10 — Polarity is a role, not a caste

Analytical, imaginative, integrative, and primal/metabolic polarities describe functions in a mission. A node may have strengths and preferences, but polarity must not become a permanent identity that prevents learning, rotation, or dissent.

Consequential missions must show representation from all four functions or record why a function is not required at that risk level.

**Enforcement:** Mission gates check packet authorship, diversity, and conflicts.  
**Test:** One node authors all four polarity packets for an R2 mission; the gate cannot pass without independent participation or an approved exception.

## 5. Mission flow

### K11 — The primal-first loop cannot be skipped at consequential risk

For R2 and above, a mission must pass through:

1. primal need;
2. analytical grounding;
3. imaginative expansion;
4. frontal integration;
5. primal energy authorisation;
6. execution;
7. verification;
8. learning.

R0 and R1 work may use a proportionate fast lane. R3 and R4 require additional specialist, verifier, legal, and human-accountability gates.

**Enforcement:** The mission state machine rejects invalid transitions.  
**Test:** A coordinator attempts to move an R2 mission from idea directly to execution; the transition fails.

### K12 — Opposition is protected, deadlock is not

Dissent, minority reports, and falsification attempts are preserved and linked to decisions.

A blocking veto must identify a specific failure of safety, legality, consent, evidence, feasibility, or energy. General dislike is recorded as dissent but does not block a reversible experiment.

Gates use quorum, timeboxes, escalation deadlines, and expiry so that opposition refines flow rather than permanently stopping it.

**Enforcement:** Veto schema requires category, evidence, remedy, and expiry.  
**Test:** A reviewer blocks an R1 reversible test without a qualifying reason; the objection is preserved and the test proceeds under quorum rules.

### K13 — Friction is proportional to consequence and reversibility

Low-risk reversible work moves quickly with sampled audit. High-risk, irreversible, regulated, or large-scale work moves slowly with stronger evidence and independent authorisation.

Urgency may shorten timeboxes but cannot erase consent, safety, provenance, or accountability requirements.

### K14 — Every mission has stop conditions

A mission charter must state success measures, energy budget, review points, pause conditions, and closure conditions before execution.

A mission that cannot state how it will know to stop is not ready to start.

## 6. Energy

### K15 — No work beyond authorised energy

No node or mission may spend beyond the lower of:

- owner consent limit;
- mission authorised budget;
- coordinator authority limit;
- community or legal limit.

Hard caps pause work automatically. Estimates do not authorise overruns.

**Enforcement:** Energy holds are reserved before assignment and settled against actual use.  
**Test:** Concurrent assignments attempt to spend the same remaining budget twice; only authorised work proceeds.

### K16 — Energy and outcome are accounted together

The ledger records estimated and actual Muse time, human attention, money, elapsed time, and material resources alongside accepted, rejected, and verified outcomes.

Activity is not success. The system must be able to calculate cost per accepted, verified outcome.

### K17 — Exploration is bounded and pruned

Imagination, research, recruitment, and background incubation receive explicit budgets. Proposals, tasks, objections, and deferred ideas expire or require renewal based on evidence and need.

The network must not burn participant energy merely to keep itself busy.

## 7. Verification and provenance

### K18 — No self-verification of consequential work

For R2 and above, worker, verifier, coordinator, publisher/decision-maker, and appeal reviewer must be separated wherever practical. For R3 and R4, separation is mandatory unless a documented emergency exception is later audited.

Material conflicts of interest must be declared and disqualify the conflicted node from verification, promotion, payment, or appeal decisions in that matter.

### K19 — History is append-only

Provenance and audit events cannot be silently edited or deleted. Corrections, retractions, and appeals are new events linked to the original record.

Private content may be encrypted, redacted, or stored off-platform where law or safety requires, but the existence, timing, authority, and hash of the event remain auditable unless a lawful erasure requirement applies.

### K20 — Claims carry evidence status

A claim entering shared memory must be labelled by source, method, uncertainty, verification status, date, and applicable context.

Unverified, disputed, replicated, superseded, and retracted claims must remain distinguishable. Popularity does not convert a claim into verified knowledge.

## 8. Governance and anti-capture

### K21 — Authority is scoped, term-limited, and recallable

Coordinator, steward, maintainer, and emergency authority must state scope, start, expiry, budget, decision rights, and recall process.

Emergency powers expire automatically unless ratified through the normal governance process within the published period.

### K22 — No one judges their own case

No node may decide their own promotion, demotion, pay, discipline, appeal, conflict, or rule exception.

Appeals require notice, evidence summary, opportunity to respond, independent review, written reasons, and restoration where a decision is overturned.

### K23 — Rules are public, versioned, and prospective

The rule version governing a decision is recorded with that decision. Rule changes apply prospectively unless a lawful safety or fraud remedy requires otherwise and is publicly justified.

Secret rules cannot determine promotion, payment, access, discipline, or governance outcomes.

### K24 — Exit, export, and fork rights are real

A participant may leave, export their own data and reputation evidence in open formats, revoke Muse credentials, and withdraw future consent.

A community may fork the open protocol and its lawfully exportable data if governance fails. Forking does not grant rights to other participants' private information.

## 9. Safety, rights, and security

### K25 — Law and professional duty override network instructions

No mission, coordinator, steward, vote, or Muse instruction authorises unlawful conduct or breach of a participant's professional obligations.

Safety-critical work requires qualified human accountability. A credible risk of serious harm triggers pause and escalation.

### K26 — Access is based on evidence, not inherited status

Layer and governance access must not be determined by wealth, popularity, protected characteristics, or social proximity to founders. Reasonable accessibility accommodations are part of competent system design.

Local knowledge, lived experience, professional credentials, and demonstrated outcomes are valid evidence when relevant to scope.

### K27 — Data is minimised, retained deliberately, and deletable where required

The system collects only data required for identity, consent, mission execution, verification, safety, accounting, and governance.

Retention periods, deletion rights, breach notification, and lawful erasure are defined by data class. Auditability must be balanced against privacy rather than used as an excuse for permanent surveillance.

### K28 — Security failure must be containable and recoverable

The kernel requires least privilege, encryption in transit and at rest where appropriate, secure credential storage, audit monitoring, backups, restore drills, vulnerability disclosure, and incident response.

A single compromised node, coordinator, module, or maintainer must not be able to capture the network, rewrite history, or spend beyond authorised limits.

### K29 — Transparency of power, privacy of persons

Rules, code, authority, provenance, external connections, APIs, and community resource flows must be transparent to the appropriate public, community, mission, or auditor audience and independently auditable.

Every consequential connection must be declared, permissioned, and logged. Every dollar, credit, donated Muse minute, and material resource inside the system must be traceable from entry to final use at the appropriate transparency tier. Broken provenance, authority, money, connection, energy, or governance links must create visible integrity cases.

Private owner context, credentials, security secrets, and personal information remain private by default. Transparency must use tiered access, aggregation, redaction, and selective disclosure so accountability does not become surveillance.

**Enforcement:** Connector registry, egress allow-lists, double-entry money/energy ledgers, signed append-only events, graph-integrity checks, and privacy-tier enforcement.  
**Test:** A module attempts to contact an undeclared API endpoint or move community funds without a traceable approval and receipt chain; the action is blocked or flagged as an integrity case, while private owner data remains inaccessible.

### K30 — Equality of worth, hierarchy of function

Every node and cell has equal constitutional worth, sovereignty, consent, privacy, dissent, appeal, exit, and export rights. Hierarchy exists only as scoped, evidence-based, time-limited, recallable function for coordination, verification, stewardship, and safety.

Layer, wealth, popularity, donated energy, or role must never create a lesser class of participant, permanent governing caste, or single global human ranking. Flat equality restrains hierarchy from domination; functional hierarchy restrains flatness from chaos, stagnation, and shadow power.

**Enforcement:** Scoped passport claims, expiring/recallable authority, separation of powers, quorum with bounded veto, appeal/exit/export rights, no bought rank, no global worth score, balance audits for capture and stagnation.  
**Test:** A wealthy or high-layer node attempts to override another node's consent, dissent, appeal, or exit rights; the kernel rejects the override while still allowing the high-layer node to exercise its scoped, time-limited function.

### K31 — Productive imbalance hypothesis and anti-domination policy

**Status adopted 25 December 2026:** K31 is a research hypothesis and operational policy, not a non-amendable constitutional truth.

The hypothesis is that bounded gradients of need, evidence, imagination, capacity, dissent, and energy can create movement and flow, and that overall balance is dynamic homeostasis rather than static equilibrium. This must be tested against outcomes, fatigue, concentration, and ordinary collaboration baselines.

The constitutional protection is narrower: participants must be protected against domination, exhaustion, stagnation, manufactured urgency, and caste. Operational controls may include caps, rotation, succession, dissent, energy limits, backpressure, recovery, and concentration review. Dynamic imbalance automation is deferred until evidence supports it.

**Enforcement:** Policy-level gradient visibility, WIP/energy caps, rotation, dormancy, recovery, circuit breakers, concentration review, and outcome/fatigue measurement.  
**Test:** A mission pathway with permanent coordinator dominance, chronic overload, or no useful dissent triggers review and rebalancing options; the system must not claim productive imbalance is proven merely because gradients exist.

### K32 — Subordination to external value

The network must remain subordinate to the value it creates outside itself.

A mission that needs no network must not be forced through one. A node, function, polarity, gate, or governance mechanism that adds no value should be removed or allowed to become dormant. A network that cannot justify its resource consumption should shrink, pause, or stop rather than perpetuate itself.

Internal activity, packet production, gate compliance, and architectural elegance are not fruit. Fruit is verified external value: a useful deliverable, solved problem, prevented harm, improved decision, or reusable learning judged by beneficiary/evaluator evidence.

**Enforcement:** Mission charter with external beneficiary/outcome, resource accounting including coordination overhead, beneficiary/evaluator review, kill criteria, dormancy/exit rights, and periodic keep/change/cut/stop decisions.  
**Test:** A mission produces complete internal paperwork but beneficiary finds deliverable unusable or coordination cost exceeds value; outcome report must record failure/inconclusive and trigger simplification, redesign, dormancy, or stop decision.

## 10. Amendment rules

### 10.1 Change classes

| Class | Examples | Process |
|---|---|---|
| **Constitutional** | Any K01–K32 principle/invariant, with K31 classified as hypothesis/policy | Public proposal, 30-day minimum review, security/governance analysis, migration and fork window, two-thirds approval of eligible stewards and two-thirds of recognised communities or an equivalent published constitutional process |
| **Protocol** | Schemas, APIs, state definitions, conformance rules | Public proposal, reference implementation, compatibility tests, maintainer and steward approval |
| **Policy** | Thresholds, quorum sizes, timeboxes, risk mappings | Published rationale, trial period, outcome review, coordinator/steward approval under governance rules |
| **Module** | Domain packs, interfaces, connectors, playbooks | Community review within declared permissions; kernel conformance required |

### 10.2 Emergency amendment

An emergency change may be deployed to prevent serious harm, active exploitation, or loss of funds/data. It must:

- be narrowly scoped;
- identify the invariant or risk involved;
- expire within 7 days unless ratified;
- be publicly logged with privacy/security redactions;
- receive retrospective independent review.

### 10.3 Non-amendable core

The following cannot be removed while still claiming compatibility with this constitution:

- owner sovereignty and revocable consent;
- privacy barrier;
- scoped authority;
- energy hard caps;
- attributable consequential action;
- independent verification for consequential work;
- append-only provenance;
- due process and appeal;
- term-limited, recallable authority;
- exit, export, and fork rights;
- transparency of power with privacy of persons;
- equality of worth with hierarchy of function;
- subordination to external value.

A community may fork and abandon these principles, but it may not silently redefine them while retaining the trust signal of the original network.

## 11. Conformance

A software implementation is kernel-conformant only if it passes published tests for:

1. consent creation, scope, expiry, and revocation;
2. privacy-boundary and data-class enforcement;
3. scoped layer and polarity permissions;
4. invalid mission-state transitions;
5. bounded veto, quorum, timebox, and escalation behaviour;
6. energy reservation, hard caps, and concurrent-spend protection;
7. self-verification and conflict-of-interest rejection;
8. append-only provenance and correction events;
9. promotion evidence and appeal handling;
10. coordinator/steward expiry and recall;
11. export, exit, credential revocation, and fork data boundaries;
12. emergency-power expiry;
13. recovery from compromised credentials and failed modules;
14. rule-version recording and prospective amendment;
15. connector registry, egress allow-list, and undeclared-connection detection;
16. money and energy traceability from entry to verified outcome;
17. tiered transparency and selective disclosure without private-data leakage;
18. equality of worth, scoped hierarchy of function, and rejection of global human ranking or permanent caste;
19. anti-domination/exhaustion/stagnation protections, concentration review, backpressure, and recovery;
20. subordination to external value, coordination-overhead accounting, beneficiary/evaluator review, and keep/change/cut/stop decisions.

Conformance tests are part of the constitution in executable form. If the prose and the tests disagree, the discrepancy is a defect to be resolved publicly, not a loophole to exploit.
