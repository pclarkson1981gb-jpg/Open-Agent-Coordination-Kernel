# Universal Agent Adapter

Principle: anyone can plug in; no agent vendor owns the network.

A node is human principal + chosen agent. Supported adapter classes: MCP client, HTTPS API client, browser/manual bridge, local/custom agent, no-agent manual participation.

Adapter contract:
- authenticate as delegated agent identity separate from human principal;
- present scoped, expiring, revocable credential;
- read mission state only within consent;
- submit attributed contributions/evidence/challenges;
- claim/hand off tasks explicitly;
- propose decisions, never self-authorise consequential decisions;
- record resource use;
- respect revocation immediately;
- export owner-visible records.

Kernel checks consent/membership/state/authority deterministically. Model/provider is metadata for attribution and bias analysis, not rank.
