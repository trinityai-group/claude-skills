# 04 Enterprise agent communication with A2A

What it covers: scaling from a few hardcoded agents to dozens of networked ones, using discovery registries, shared state with optimistic concurrency, tenant isolation, and detection, resolution and audit of contradictory agent outputs.

## Unit 1 Introduction
- A single orchestrator passing context objects between agents works while agents are few and live in one process. At dozens of agents across regions the hub becomes a bottleneck and a single point of failure.
- A2A gives each agent a discoverable identity (an agent card) and a standard interface. Agents register capabilities in a registry; peers look them up at runtime and talk directly.
- Four problems to solve: discovery, shared state consistency, multitenant isolation, conflicting outputs.
- The course flags the Foundry A2A integration as preview; check GA status before production.

## Unit 2 A2A ecosystems at scale
| Problem | Effect | Pattern |
|---|---|---|
| Hardcoded endpoints | every client changes when agents change | central discovery registry |
| Unknown capabilities | requests hit the wrong agent | capability-based routing |
| One instance fails | no failover | multiple instances with load distribution |

Registry record (one JSON doc per agent): agent id (also partition key), endpoint URL, capability list from the agent card, health status (healthy, degraded, draining, offline), last heartbeat, version, TTL.

Lifecycle numbers
- Register on startup with TTL 300 s.
- Heartbeat every 60 s resets the TTL and carries queue depth and error rate.
- Router ignores any agent whose last heartbeat is older than 2 min.
- On SIGTERM: mark draining, finish in-flight work, mark offline, let TTL expire. Crashed agents vanish via TTL. This gives zero-downtime version swaps.

Routing
- Ask "who can do task Y", not "call address X". Rank specialists above generalists that claim the same base capability.
- Extra dimensions: same-region preference, version-aware canary (example 5 percent new, 95 percent stable), capacity-aware (concurrent requests per instance).
- Load distribution: round-robin for stateless equal instances; latency-based using a moving window of the last 20 response times and picking from the fastest quartile; capability-weighted where extra sub-capabilities raise weight. Keep per-instance metrics in a fast cache; failures temporarily lower an instance's weight. Least-connections is also mentioned.

Registry resilience
- Multi-region active-active replicas; router uses the nearest and fails over.
- Client-side cached snapshot: refresh every 30 s; serve as fresh up to 5 min, tolerate stale up to 15 min during long outages.
- Circuit breaker: 3 consecutive registry failures within 60 s opens the circuit; serve from cache for 5 min without calling the registry, which prevents retry storms.

## Unit 3 Distributed shared state
| Store | Role | Trade-off |
|---|---|---|
| Local agent memory | single agent scratch | fast, lost on restart, not shared |
| Durable document DB | authoritative cross-agent task state | survives restarts, replicated, slower |
| In-memory cache with pub/sub | hot state and invalidation | very fast, volatile |

- One document per task; each agent writes only its own section (contributions keyed by agent). Fewer write collisions, schema grows as agents join.
- Consistency: strong is safest but slow and less available; session gives each agent read-your-writes and is the course pick when an orchestrator sequences turns; eventual needs explicit conflict handling.
- Cache-aside reads: check cache, else read DB and cache it with a 5 min TTL. On every successful write, delete the cache key and publish an invalidation message; subscribers drop their copies.

Optimistic concurrency with ETags
- Read doc plus its version tag, merge your change locally, write with an "only if unchanged" condition. A mismatch returns HTTP 412; reread the now newer doc, reapply your change on top, retry. Course uses up to 3 attempts, then report failure.
- Best when conflicts are rare and agents touch different sections.

Pessimistic locking
- Use when concurrent changes would be hard to reconcile (example: two executors reserving the same capital).
- Distributed lock = set key only if absent, with unique owner token and expiry (30 s in the course) so a crashed holder cannot deadlock. Release with an atomic compare-then-delete so you never free someone else's lock.

Semantic conflicts and versioning
- Two writes can both succeed technically yet contradict (growth vs reduce exposure). Stamp each contribution with version and timestamp; the synthesis step compares them and escalates contradictions.
- Put the version of each upstream input into downstream outputs so stale dependencies are detectable (causality tracking).

## Unit 4 Context isolation vs sharing
| Model | Isolation | Efficiency | Fit |
|---|---|---|---|
| Dedicated instances per client | physical | low, idle waste, N deployments | strictly regulated clients |
| Shared pool with context isolation | logical | high | standard clients |
| Hybrid | per client | balanced | mixed client base |
- Typical choice: share stateless reasoning over public data; isolate client-specific state such as holdings and trade history.
- Context propagation: orchestrator builds a tenant context (client id, optional portfolio id, jurisdiction) and sends it in every A2A call's metadata. Receiver validates it and keeps it in request-scoped storage; every query, write and response is scoped and tagged with it. Context is hierarchical (client, then portfolios) so agents scope at the right level.
- Guard every data function with a check that refuses to run when tenant context is missing.

Four leakage vectors and fixes
1. Response cache: include tenant id in every cache key.
2. Prompt context injection (RAG or memory): verify each retrieved item belongs to the current tenant before it enters the prompt.
3. Shared state docs: put tenant id in every key and doc id.
4. Errors and logs: strip tenant details from user-facing errors; full detail only in the secured audit store.

Storage-level isolation
- Partition the DB by tenant id, include tenant in doc ids, always pass the partition, and explicitly disable cross-partition queries so a missing scope fails instead of scanning everyone.
- The cache has no partitions, so prefix every key with the tenant.
- Audit every access: timestamp, agent id, operation, client id, portfolio id, resource, outcome. Alert when one agent touches several clients inside 60 s or partition checks start failing. The log is the evidence that no session ever crossed tenants.

## Unit 5 Conflict detection
| Type | Cause | Detect | Resolve |
|---|---|---|---|
| Resource contention | concurrent writes | ETag mismatch | retry with merge |
| Output inconsistency | different domain objectives | rules, similarity, LLM judge | priority weighting, consensus, synthesis |
| Deadline | dependency chain cannot meet timing | dependency graph check | decouple or approximate |
- Output inconsistency is the most common and most harmful in client-facing analysis; you cannot prevent it, so detect it before it reaches users.
- Detection ladder, cheapest first: rule checks on structured fields (opposite actions on the same symbol, opposite sign on the same metric); embedding cosine similarity, flag below about 0.6 for outputs expected to agree; small LLM judge at temperature 0 returning JSON with CONSISTENT, INCONSISTENT or COMPLEMENTARY plus reasoning and confidence.
- Judge confidence drives automation: high confidence auto-resolves, low confidence goes to a human.

## Unit 6 Resolution and audit trails
- Priority-based: explicit authority table (course example compliance 100, risk 75, market analysis 50, reporting 25; reporting never overrides). Higher wins; equal or unmapped escalates.
- Consensus: several same-type agents vote (2 of 3 vs 3 of 3 trades false positives against false negatives). Fails when all share the same bad upstream data.
- Orchestrator synthesis: a synthesis agent reads both outputs and writes a balanced recommendation that names the trade-off.
- Deadline decoupling: use cached or historical input as an approximation, or restructure the task to drop the dependency.
- Confidence-weighted choice is also mentioned, with justification logged.
- Escalations below 0.5 judge confidence are flagged for human review in the example.
- Conflict log record: detection time and detector version; both agent ids and full output snapshots; conflict class; method used and winner; judge confidence; approvals or human overrides with justification. Overrides become precedent.
- Uses: regulator evidence, finding agents that often disagree (recalibrate), tracking auto-resolution success.

## Generic / Claude equivalent
| Azure piece | Framework-agnostic or Claude equivalent |
|---|---|
| Foundry Agent Service hosting A2A agents | Any HTTP service exposing the open A2A protocol with an agent card at its well-known path; agents built on the Claude Messages API, Claude Agent SDK, or local models via Ollama |
| Cosmos DB registry with TTL | Postgres table with last_heartbeat and a cleanup job, Redis keys with EXPIRE, or Consul or etcd service registry |
| Cosmos DB task state with ETags | Postgres row with a version column and UPDATE where version matches (zero rows updated means conflict), or SQLite for single-host setups |
| Cosmos DB partition key per tenant | Postgres row-level security on tenant_id, schema per tenant, or separate SQLite files per tenant |
| Azure Managed Redis cache, lock, pub/sub | Self-hosted Redis or Valkey (SET NX EX locks, pub/sub); NATS or RabbitMQ for invalidation and event fan-out |
| Multi-region replicas | Postgres streaming replicas or managed regional replicas; keep the client-side snapshot cache regardless |
| Azure AI Inference consistency judge | Claude Haiku (or a small local model) with a forced JSON tool output at temperature 0 |
| Embedding similarity | Local embedding model via Ollama, cosine in numpy or pgvector |
| Entra identity on agent calls | Signed tokens per agent (JWT or mTLS) and API keys scoped per tenant |
| Audit store | Append-only Postgres table or JSONL logs shipped to a log store; never delete rows |

Tiny own pseudo-sketch of an optimistic write
```
for i in 1..3: doc = read(id); merge(doc, mine); if write_if_version(doc, doc.v): break
```

## Knowledge-check facts
1. Registry down for 30 s during a partition, lookups fail. Answer: keep a TTL-bound snapshot of the registry in each routing service and fall back to it when the live registry is unreachable. Why: that is the client-side cache pattern; retries alone keep failing and env-var endpoints bring back hardcoding.
2. Two agents read version 5 and both write version 6. Answer: the second write fails on ETag mismatch; that agent rereads the doc that now contains the other agent's equity analysis, adds its risk metrics on top, and retries as version 7. Why: optimistic concurrency detects and merges, it neither silently overwrites nor drops work.
3. Bullish market output vs high-risk warning, priority picks one. Answer: log the full conflict record (both outputs, producing agents, method applied, final result, timestamp) before proceeding. Why: regulated platforms need an audit trail of every conflict and resolution; discarding silently loses evidence and escalating everything defeats automation.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/ ; https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/1-introduction/ ; https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/2-design-agent-agent-ecosystems-scale/ ; https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/3-implement-distributed-shared-state-management/ ; https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/4-design-context-isolation-share-strategies/ ; https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/5-build-conflict-detection-resolution-mechanisms/ ; https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/6-resolve-conflicts-maintain-audit-trails/ ; https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/7-knowledge-check/ ; https://learn.microsoft.com/en-us/training/modules/aaai-design-enterprise-agent-communication-a2a/8-summary/
These notes summarize Microsoft Learn content as of December 2026.
