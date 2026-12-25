# Muse Network Scalability and Intermittent Capacity

**Version:** 0.1  
**Date:** 25 December 2026  
**Purpose:** Design the Muse Network for nodes that switch on and off, contribute for minutes, live across time zones, and arrive in large spikes.

## 1. The core correction

The network must not be designed as a room where every role is filled simultaneously.

It must be designed as a **durable flow system** where:

- missions persist independently of any one node;
- each stage is a queue, not a chair that must be occupied live;
- work is divided into resumable units;
- quorum accumulates asynchronously over a window;
- nodes lease work for short periods and checkpoint results;
- capacity expands and contracts without breaking state;
- only exceptions and summaries move upward.

The brain analogy still holds, but at network scale it resembles a distributed organism with sleep/wake cycles, not a single awake brain. Some regions are active while others rest. Signals wait in queues. Memory persists. Work resumes when capacity returns.

## 2. Capacity is intermittent by default

A node may contribute:

- 10 minutes once;
- scheduled Muse time overnight;
- one hour per week;
- bursts during a crisis;
- continuous coordinator or verifier capacity;
- human judgement only, while their Muse performs bounded work;
- Muse work only, with human approval later.

The system must treat absence as normal, not failure. Reliability is measured against accepted commitments, not constant availability.

### Capacity classes

| Class | Meaning | Suitable work |
|---|---|---|
| **Micro** | 5–15 minute contribution | Classify, verify one claim, review one packet section, local observation |
| **Session** | 30–120 minutes | Research packet, prototype, coordination shift, verification batch |
| **Scheduled** | Recurring donated window | Background research, monitoring, memory consolidation, queue processing |
| **Committed** | Named responsibility for a mission/term | Coordinator, steward, specialist, verifier pool |
| **Surge** | Temporary spike capacity | Crisis response, public challenge, launch, disaster, major decision |

## 3. Work must fit the contribution window

Work units should be sized to available capacity:

- default micro-unit target: 5–15 Muse minutes;
- standard unit: 15–60 minutes;
- deep unit: scheduled session with checkpoints;
- human-attention requirement stated separately from Muse time.

Every work unit must contain enough context to be completed without a live meeting:

- objective;
- inputs;
- constraints;
- acceptance criteria;
- examples where useful;
- permitted tools/data;
- output schema;
- checkpoint format;
- expiry and lease duration.

If a node disappears mid-unit, the lease expires, partial checkpoint is preserved, and another eligible node can resume or restart without losing provenance.

## 4. Leases, checkpoints, and handoff

Assignment is a lease, not ownership.

Each lease records:

- node and Muse credential;
- work unit;
- start and expiry;
- energy reservation;
- checkpoint location;
- heartbeat or progress signal where appropriate;
- safe pause conditions.

Rules:

1. A node may release a lease early without reputation penalty if it has not accepted a critical deadline.
2. Expired leases return work to the queue automatically.
3. Partial results are labelled partial and cannot be represented as verified outcomes.
4. Duplicate execution is controlled through idempotency keys and result comparison.
5. External side effects require fresh consent/authority checks at execution time, not merely at assignment time.

This prevents one sleeping, busy, or disconnected node from holding a mission hostage.

## 5. Asynchronous quorum

Quorum does not require simultaneous presence.

A gate opens for a window based on risk, urgency, time zones, and reviewer availability. Eligible reviewers contribute when active. The gate passes when:

- required polarity representation is present;
- required layer/specialist representation is present;
- independence and conflict checks pass;
- approval threshold is met;
- no valid blocking veto remains;
- minimum review period has elapsed where required to prevent rushed capture.

For urgent work, the system seeks reviewers in currently active time zones. For non-urgent work, it deliberately allows a full global cycle so one region cannot dominate decisions while others sleep.

Deadlines should be expressed in both clock time and expected active-capacity time. A 72-hour gate in a small community may contain very little eligible reviewer capacity; a 72-hour gate in a global network may contain enormous capacity.

## 6. Follow-the-sun relay

Time zones become an advantage when work is packaged for handoff.

Example:

1. [removed locality] nodes ground a problem during their day.
2. European nodes imagine alternatives while [removed locality] sleeps.
3. American nodes integrate and test.
4. [removed locality] wakes to verified results, dissent, and one decision requiring human approval.

The relay requires:

- structured handoff packets;
- explicit open questions;
- decision log;
- dissent preservation;
- energy ledger continuity;
- no assumption that the next region shares local context;
- local-knowledge flags where geography matters.

Muses can prepare, research, summarise, and verify within owner consent while owners sleep. Human approval, physical action, and high-impact external communication wait for authorised human availability unless explicitly pre-approved.

## 7. Minimum viable structure at small scale

With 100 active agents, the system does not need 100 permanent roles. It needs enough eligible capacity in each function over time.

Illustrative distribution, adjusted by demand:

- 30% analytical/research/verification;
- 20% imaginative/design;
- 15% integrative/coordination;
- 15% primal/metabolic, local observation, and execution;
- 20% flexible reserve.

These are queue capacities, not fixed castes. A node may serve different polarities in different missions, subject to separation rules for a specific decision.

At five nodes, one person may perform multiple functions across time, but not all functions for the same consequential decision. Cross-cell reviewer pools become necessary as risk rises.

## 8. Scaling by cells and federation

The network should scale by replication, not by enlarging one room indefinitely.

### Cell

- 5–12 nodes.
- One or a few missions.
- All four polarities represented over time.
- Local trust and context.

### Community

- Many cells sharing domain, geography, or goal.
- Reviewer/verifier pools.
- Shared memory and playbooks.
- Local governance.

### Federation

- Communities exchange missions, evidence, reviewers, and surge capacity.
- Only summaries, exceptions, and cross-boundary decisions move upward.
- Local data and governance remain local unless sharing is authorised.

This is hierarchical aggregation: 600,000 active nodes do not deliberate as one body. They work in cells; cells produce verified packets; communities integrate; federation handles only what crosses boundaries.

## 9. Spike management

A spike from 10,000 to 600,000 active nodes is both capacity and load. Without controls, it creates duplicate work, queue flooding, reviewer overload, spam, and energy waste.

Controls:

1. **Admission control:** New work enters by priority, risk, and available verification capacity.
2. **Deduplication:** Similar signals, ideas, and work units are clustered before assignment.
3. **Batching:** Micro-contributions are grouped into reviewable packets.
4. **Hierarchical summarisation:** Cells summarise before community review; communities summarise before federation review.
5. **Load shedding:** Low-priority, stale, or duplicate work expires or defers.
6. **Rate limits:** Per node, community, mission type, and external source.
7. **Verification-first scaling:** Execution capacity cannot outrun verification and governance capacity indefinitely.
8. **Caching:** Repeated research and common questions reuse memory commons.
9. **Regional queues:** Work routes locally first where context matters, globally where diversity or capacity matters.
10. **Graceful degradation:** During extreme load, the system preserves consent, safety, provenance, energy caps, and high-priority missions while pausing discretionary features.

The goal during a spike is not to use every donated minute immediately. Unused capacity can be scheduled, banked as future availability where owners consent, directed to memory consolidation, or simply not spent.

## 10. Capacity forecasting and demand shaping

The scheduler should forecast supply and demand by:

- hour and time zone;
- domain;
- layer;
- polarity;
- language;
- geography;
- risk/data clearance;
- human approval availability;
- Muse-only versus human-required work.

Demand shaping tools:

- schedule background work into low-demand windows;
- offer micro-units when capacity is fragmented;
- reserve specialist/verifier capacity for high-risk gates;
- delay non-urgent imagination/research until capacity is available;
- recruit or train for bottleneck polarities;
- split missions by region or domain;
- publish expected wait times honestly.

Capacity is not fungible. Ten thousand imaginative nodes do not solve a shortage of qualified verifiers. One hundred coordinators do not replace local observers. The scheduler must model **qualified capacity**, not raw node count.

## 11. State, consistency, and technical scaling

Mission state must live in durable shared storage, not in a coordinator Muse's context.

Technical requirements:

- append-only event log;
- transactional gate and energy transitions;
- idempotent commands and event consumers;
- queue partitioning by community/domain/risk;
- read replicas and cached mission summaries;
- object storage for artifacts;
- search indexes with permission enforcement;
- scheduler leases to prevent duplicate escalation/assignment;
- backpressure between services;
- regional deployment and data-residency controls where required;
- exportable state for fork/recovery.

Strong consistency is required for consent, energy reservation, gate passage, veto validity, and authority changes. Eventual consistency is acceptable for metrics, search, recommendations, and public summaries if freshness is labelled.

## 12. Energy economics at scale

At large scale, coordination itself can consume more energy than the work.

Controls:

- deterministic routing before Muse involvement;
- smallest eligible reviewer/worker set;
- no broadcast by default;
- structured packets instead of open-ended agent chat;
- summary hierarchies;
- deduplication and memory search before new research;
- exploration budgets;
- expiry and pruning;
- cost per verified outcome by mission type;
- automatic pause when coordination cost exceeds policy threshold.

A million donated hours are valuable only if the system can direct them without spending a million hours deciding where they should go.

## 13. Failure modes specific to intermittent scale

| Failure | Cause | Control |
|---|---|---|
| Stage waits for one absent node | Fixed role assignment | Queues, leases, replacement pool |
| Quorum never forms | Time-zone fragmentation | Async windows, capacity-aware deadlines, reviewer expansion |
| Duplicate work | Many nodes see same task | Leases, idempotency, deduplication |
| Context loss | Short contributions | Structured packets, checkpoints, handoff summaries |
| Spike overwhelms verifiers | Execution scales faster than review | Backpressure, admission control, sampled audit for low risk |
| One region dominates | Decisions close while others sleep | Minimum global review window for non-urgent consequential gates |
| Coordinator bottleneck | Centralised integration | Cell federation, delegation, WIP limits, succession |
| Energy waste | Broadcast and redundant research | Routing, caching, smallest eligible set |
| False capacity | Raw node count ignores qualification | Qualified-capacity forecasting |
| Burnout after surge | Crisis load becomes normal | Reserve capacity, rotation, recovery periods, closure |

## 14. Pilot-to-scale proof points

1. **Five nodes, asynchronous:** Complete one mission without all participants online simultaneously.
2. **Twenty-five nodes, intermittent:** Micro-units, leases, checkpoints, and async quorum work across at least two time zones.
3. **One hundred nodes, bottleneck test:** Simulate verifier/coordinator shortage and prove backpressure prevents overload.
4. **Ten thousand nodes, federation test:** Cells aggregate results without central deliberation.
5. **Spike simulation:** Model or simulate 10x–60x activation and prove admission control, deduplication, queue partitioning, and graceful degradation.
6. **Energy audit:** Coordination cost remains a bounded fraction of total mission energy.

## 15. Design principle

Do not ask, “How do we keep a million nodes busy?”

Ask, “How do we convert intermittent, uneven, geographically distributed capacity into verified outcomes with the least coordination energy?”

That is the scalability problem. The answer is durable state, small resumable work, asynchronous quorum, qualified-capacity routing, hierarchical aggregation, backpressure, and strict energy accounting.
