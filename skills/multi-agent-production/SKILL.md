---
name: multi-agent-production
description: Production playbook for multi-agent AI systems, distilled from four Microsoft Learn paths (architect, build production-grade capabilities, deploy and govern, monitor evaluate and operate) and mapped to any stack, including Claude and local models. Use when designing, reviewing, deploying, securing or governing a multi-agent or agentic system for a client or for our own products, when choosing an orchestration pattern or framework, when writing a CI/CD, rollback, security, privacy, audit, quota or deprecation plan for agents, when hardening prompts against prompt injection (prompt security, guardrails, prompt versioning), when building MCP tool ecosystems (retries, circuit breakers, tool versioning, registries), advanced RAG (hybrid search, reranking, chunking), agent memory (episodic, semantic, working, tenant isolation), observability and tracing (OpenTelemetry, drift, alerts), evaluation (LLM judges, regression suites), cost and latency optimisation (model routing, semantic cache, token budgets), human approval workflows (human in the loop, escalation thresholds), or incident response and debugging of agents in production, or when someone asks "should this be one agent or several".
---

# Multi-agent systems in production

Summary of 17 Microsoft Learn modules, rewritten as framework-agnostic rules. The detail, the numbers and the knowledge-check facts are in `references/` (one file per module). Read the matching reference before giving a detailed design.

**Owner context.** Rafael builds agents mostly with **Claude** (Messages API, Claude Agent SDK, Claude Code subagents) and **local models** (Ollama on the Mac, services on the Netcup VPS with Docker or Coolify). The course is written for Azure (Foundry Agent Service, Entra, Key Vault, APIM, Cosmos DB). Always translate the Azure parts with the table at the bottom, and never recommend a paid Azure service by default.

| Need | Read |
|---|---|
| The agent loop, tool loop, context budget, checkpoints, forks | `references/01-agentic-loops.md` |
| Single vs multi agent, hub and spoke, parallel fan-out, framework choice | `references/02-multi-agent-orchestration.md` |
| Planner and executor, replanning, handoffs, granularity | `references/03-task-decomposition.md` |
| A2A registries, shared state, ETags, tenant context, conflicts | `references/04-a2a-communication.md` |
| Contract tests, canary, environments, rollback | `references/05-cicd-multi-agent.md` |
| Per-agent identity, JIT, secrets, default deny, tenant isolation, compliance | `references/06-zero-trust-security.md` |
| Bias testing, attribution, privacy and consent, WORM audit | `references/07-responsible-ai-governance.md` |
| Version manifests, approval gates, quotas, chargeback, retirement | `references/08-agent-lifecycle-governance.md` |
| Prompt injection defense, system prompt frameworks, guardrails, prompt versioning, fine-tune or not | `references/09-advanced-prompting.md` |
| MCP servers, retry vs circuit breaker, tool routing, semver and registries | `references/10-mcp-tool-ecosystems.md` |
| Hybrid BM25 plus vector, RRF, reranking cascade, source routing, chunking | `references/11-advanced-rag.md` |
| Episodic, semantic, working memory, selection under token limits, retention, tenant isolation | `references/12-agent-memory.md` |
| Trace context, spans, decision logs, dashboards, drift baselines, alert correlation | `references/13-observability.md` |
| Journey-level metrics, LLM judge calibration, synthetic sets, regression suites | `references/14-evaluation.md` |
| Model tier routing, caching, token budgets, quality cost latency, SLAs | `references/15-performance-cost.md` |
| Confidence plus impact escalation, durable approvals, learning from rejections, audit | `references/16-human-in-the-loop.md` |
| Replay, root cause from traces, auto remediation, incident roles, post-mortems | `references/17-incident-response.md` |

## 1. First question: do you need more than one agent?

Litmus test: remove the second agent and let one agent do everything. If it still works, consolidate.

Multi-agent is justified only by at least one of these:
- specialisation that clearly beats a generalist (a compliance checker that catches what a generalist misses)
- real parallel latency wins on decomposable work
- separation of duties (the maker must not be the checker)
- security boundaries (different data scopes, identities or networks)
- independent teams and release cadences

One agent switching personas or system prompts is still one agent. Once you go multi-agent you also own handoff protocols, synchronisation, per-agent identity, correlated tracing, coordinated releases, per-agent cost and guardrails on every edge.

## 2. The agent loop (any provider)

- Treat the stop reason as a state machine. Azure `requires_action` with submit tool outputs is the same thing as Claude `stop_reason: tool_use` answered with `tool_result` blocks matched by id. Loop until done, never assume one call finishes.
- Handle every exit: done, tool call, rate limit (backoff with jitter, honour retry-after), context too long (compact and retry), bad request (fail fast), timeout (log, retry simpler), cancelled (clean up).
- Always stop on three things together: max iterations (about 3 for simple classification, 10 to 15 for research), a resource budget (tokens or wall time), and a semantic done signal (a structured `status: final` field).
- Context budget: estimate tokens every turn. The course acts around 50K estimated tokens on a 128K window. Options: sliding window (keep last N), selective summarisation (keep questions, final answers, errors, collapse tool dumps), importance-weighted pruning, or a fresh session seeded with a summary. Summarise with a cheap model (Haiku or a local model). Use prompt caching for the stable prefix.
- Reflection: plan then act (validated JSON plan), act then reflect (domain checklist critique), iterative refinement. Default cap 3 cycles, stop at self-rated confidence 7 to 8. The first reflection gives most of the gain. Latency-sensitive chat gets at most 1 reflection. High-volume batch gets none, tune the prompt instead.
- Persist sessions yourself (Postgres or SQLite keyed by session id, Redis as hot cache). Provider-side history does not survive restarts, is not queryable and gives a weak audit trail.
- Checkpoints and branching: save the message list at a divergence point, then replay it into N branches (scenario analysis, A/B prompts, diagnostics). The same mechanism gives pause, resume and failure recovery. Fork only when the shared setup is expensive. Give checkpoints an expiry (7 to 30 days) or storage explodes.

## 3. Orchestration patterns

| Pattern | Use when | Watch out |
|---|---|---|
| Hub and spoke (spokes as tools on a hub) | flow is mostly known | hub is a single point of failure |
| Hierarchical (sub-orchestrators) | 10+ agents, clear domains | latency between layers, interface versions |
| Supervisor (gate every output) | quality varies, outputs need checking | retry loops can stall |
| Sequential chain | hard dependencies | context collapse |
| Parallel fan-out and fan-in | independent sub-tasks | rate limits, shared state races |
| Maker-checker, critic loop | high-stakes output | cost |

Flat peer groups break around 10 agents (N(N-1)/2 relationships, cascading failures, nobody owns conflicts).

Hub and spoke rules:
- A spoke call never raises to the hub. It returns a structured status (ok, timeout, error, circuit_open) so the hub can reason about it.
- Circuit breaker per spoke: after 3 consecutive failures open for a cooldown and answer instantly with a fallback. Blind retries keep burning time and tokens.
- Fallbacks: cached data marked with its age, empty result for optional enrichment, and a completeness flag the hub must caveat.
- Several tool calls in one turn run concurrently. Dependent calls must land in separate rounds (say so in the hub prompt).

Parallel rules:
- `asyncio.gather(..., return_exceptions=True)` so one failure does not cancel siblings, then apply per-agent criticality: required failure is fatal, optional failure is noted.
- Pick a failure policy explicitly: fail-fast, best-effort, or minimum quorum (K of N, else escalate).
- Each agent writes its own section, one merge after the barrier. Use a lock only if writes are rare.
- Per-agent timeouts derived from the total deadline. Size a semaphore from the rate limit.

Framework choice (pick the pattern first, the framework second, mixing is fine):
- **LangGraph**: explicit, auditable control flow with conditional edges. Default for regulated or branch-heavy flows. Works with Claude and Ollama.
- **Microsoft Agent Framework**: typed workflow graphs with checkpointing, best if the client lives on Azure and Microsoft 365. Successor to Semantic Kernel and AutoGen.
- **AutoGen style group chat**: agents debating improves quality (committee review). Legacy, maintained.
- **CrewAI**: one-week proof of concept. Plan to migrate before production.
- **Claude Agent SDK or plain asyncio**: our default for small graphs and Claude-first builds.

## 4. Task decomposition and handoffs

- Prompt chains: each step has an input and output contract (JSON), validate schema and plausibility at the boundary, checkpoint each step, backoff on transient errors, fail fast on logic errors.
- Planner and executor: the planner never executes. It reads an agent registry (capabilities, latency, cost) and emits a plan with task ids, assigned agent, depends_on, output format. The executor runs ready tasks in parallel and passes only their dependencies' outputs.
- The plan is an inspection gate. In regulated work a human or policy check can reject it before anything runs.
- Replanning: after each batch the planner reviews results and continues, modifies the remaining tasks (keeping completed work) or replans. Cap at about 1 replan cycle.
- Handoff payload: task, context so far, source agent, confidence, reason, expected return format, deadline. Allow-list the source to target edges and detect cycles.
- **Handoff rejection** is normal: the receiver checks scope and hands back with a reason. Log it, find another capable agent in the registry, reissue. Failure ladder: retry same agent (transient), reroute (mismatch), escalate to hub or human after two different agents fail.
- Context collapse: summarise raw data at most once. Prefer full history plus structured outputs. Limit chains to 3 to 4 handoffs, then go back to the hub.
- Log every handoff (source, target, reason, accepted or rejected). Rejection stats reveal missing mandatory fields.

Granularity:
- Default to medium (3 to 5 agents). Fine-grained (6+) only when the quality gain beats the cost. The course numbers: quality to cost ratio about 0.77 for medium vs 0.35 for fine.
- **Over-decomposition signs**: nano-agents for lookups or formatting (use tools), splitting interdependent parts of one artefact, similar quality to a smaller design at much higher time and cost.
- Cut at capability interfaces: the next agent must work from this step's output alone.
- Stay single-agent when sub-tasks share the same data, are strictly sequential or need integrated reasoning. Measure single vs medium vs fine on the same query set.

## 5. Agent to agent communication (A2A) at scale

- Discovery registry instead of hardcoded endpoints: agent id, endpoint, capabilities (agent card), health, version, TTL. Register with TTL 300 s, heartbeat every 60 s, ignore agents silent for 2 min, drain on shutdown.
- Route by capability ("who can do Y"), with region, canary share and capacity as extra dimensions.
- **Cached registry snapshot** in every router: refresh every 30 s, fresh up to 5 min, tolerate stale up to 15 min. Circuit-break the registry after 3 failures in 60 s.
- Shared state: one document per task, each agent owns its section. **Optimistic concurrency**: read with version (ETag), write only if unchanged, on mismatch (HTTP 412) reread, merge, retry up to 3 times. Use a distributed lock with owner token and expiry only when changes cannot be merged (reserving the same capital).
- Stamp contributions with version and timestamp, and carry upstream versions into downstream outputs so stale inputs are detectable.
- Tenant context (client id, sub-scope, jurisdiction) travels in every call. Every data function refuses to run without it. Tenant id in every cache key, document id and retrieved RAG item.
- Conflicts: detect cheapest first (rules on structured fields, then embedding similarity below about 0.6, then a temperature-0 judge returning consistent, inconsistent or complementary). Resolve by authority table, consensus vote, synthesis agent or deadline decoupling. Low-confidence cases go to a human.
- **Conflict log**: both outputs, agent ids, class, method, winner, confidence, human override with reason. Never resolve silently.

## 6. CI/CD and rollback

- Keep an agent dependency manifest (DAG) in the repo. Deploy providers before consumers, siblings in parallel.
- **Contract tests** on every PR: diff tool input schemas and output shapes against a committed baseline, find consumers, fail on breaking changes. Safe: new optional parameter, new tool. Breaking: new required field, type change, removed field.
- Infra health is not enough, a prompt or model change can wreck behaviour with green dashboards. Gate on evals.
- **Canary**: about 5 percent for about 24 h, then 25, 50, 100. Gate job compares the eval score with the stable baseline. Within 5 percent, step up. Worse, automatic rollback. Blue-green for config, infra and urgent fixes. Feature flags for per-tenant exposure.
- Environments: dev (synthetic data, cheap model), staging (anonymised data, prod model), prod. Config namespaces, not code branches. One secrets store per environment. Promotion only forward, with human approval into prod.
- Rollback triggers: eval drop over 5 percent, error rate over 2x baseline, P95 over 150 percent of SLO, schema violations over 1 percent. The rollback job runs without manual approval and opens an incident.
- **Partial rollback** is allowed only if the version mix still satisfies every contract. Walk the graph in reverse and roll back consumers that depend on the new shape. Tag each release batch so a full consistent set can be restored.

## 7. Security (zero trust)

- **One identity per agent**, never shared. Blast radius equals that agent's own grants. Narrowest resource scope per function.
- JIT for sensitive operations: eligible, request, human approves, 1 to 4 h, auto-revoke.
- Validate the caller on every agent-to-agent call: signature, issuer, audience, expiry, caller id on an allow-list. Else 403.
- Auth flow choice: service identity for own resources, on-behalf-of (delegated user token) when the user's permissions must apply, OAuth code plus PKCE for third-party SaaS, static keys only as last resort (vault, per env, rotated at least quarterly). Dual-key rotation.
- **Default-deny network**, ingress and egress, then one rule per legitimate path. No public endpoints except one authenticated gateway. mTLS between agents. Baseline the call graph and alert on new edges.
- Tenant id comes only from a verified token claim, never the request body. Enforce in the data layer too (partition or row-level security). Object owner must match the request tenant. Alert on more than 10 violations an hour.
- Per-tenant encryption keys allow crypto-shredding of backups.
- Compliance: **EU data residency** enforced by policy on every component (model endpoint, vectors, logs, backups), not by convention. Encryption does not make a cross-border transfer allowed. Minimise data per agent. Keep records of processing. Red-team in CI.

## 8. Responsible AI governance

- Bias compounds down a chain. Check every stage, not only the final output.
- **Counterfactual bias test** weekly: run about 20 real inputs with and without identity context, flag cosine similarity below 0.95. Monthly probe pairs that differ only in style or framework. KS test on per-team score distributions (p < 0.05).
- Locate bias by replaying the same input from each step onward and finding where the gap appears.
- Blind processing: judging agents never see identity, the orchestrator reattaches it after judgment.
- **Attribution report** per finding: agent id and version, evidence (rule or pattern matched), confidence, reference (CWE, guideline). Group findings by location, show convergence and disagreement.
- Privacy: detect PII and secrets before the first agent, redact by context, filter each agent's payload to a data map, log a purpose label on every step.
- **Consent for training**: using client data to train, benchmark or mine across customers is a new purpose and needs separate explicit consent. Anonymising names is not enough. Turn provider training off.
- Audit record per decision: timestamp, correlation id, tenant, agent id, action, SHA-256 input hash, output, model version, prompt version.
- **WORM storage** when regulation demands it (SEC 17a-4(f) is the course example): export to object storage under a locked retention policy. Longer retention or replication alone is not immutable.
- Publish a responsibility matrix and a transparency note (it advises, humans decide).

## 9. Lifecycle governance

- An agent version is code + model version + prompt and tool schemas + eval baseline. Changing any of them is a new version. Keep a **version manifest** in git (pinned model id, prompt hash, tools, eval baseline, approver, dependencies).
- **Approval gates**: automated for every version (tests, contracts, evals at or above baseline, security scan). Manual for model change, prompt rewrite over 20 percent, new tool or lowered baseline. Customer approval where contracts require it.
- Rollout rings by tenant tier: internal within hours, standard after 7 days stable, regulated after 30 days. Pins up to 90 days, overridden by a critical CVE within 24 h.
- **Per-tenant rate limits** count tokens, not requests. Three layers: separate model pools per workload (batch never starves interactive), per-agent limits (catches orchestrator loops), per-tenant caps by plan. 429 with retry-after for rate, 403 when the period quota is gone. Reserve capacity by tier near saturation. Clients back off with jitter, about 5 tries, then queue or fall back.
- Chargeback: meter tokens, compute seconds and storage per tenant and agent, allocate the real bill by usage share, spread idle baseline across tenants.
- **Model deprecation migration**: inventory which agent versions in which tenants use the model, set 90, 60 and 30 day milestones, migrate customer-facing agents first through the normal eval and gate path, or retire if usage is low.
- Retirement: no active pins, no orchestrator references, archive outputs, disable (not delete) the identity for about 90 days, update docs. Pinned tenants get a deprecation warning, everyone else HTTP 410 with the replacement.

## 10. Build and operate (rules of thumb, modules 09 to 17)

- **Prompts**: untrusted content goes inside data tags and is never instructions (structural separation is the main defense; input screening, output scanning and persona stability are extra layers). Guard input, tool call, tool result and output, cheapest check first (regex, classifier, LLM judge on borderline only). Split reasoning into validated turns and inject new information only between turns, tagged with source and time.
- **Prompt changes** pass two separate gates: safety must stay at 100 percent, quality may not drop more than about 2 percent. A safety regression blocks the deploy even when quality improves. Prompt work before fine-tuning.
- **Tools (MCP)**: transient errors (429, 5xx, timeouts) get exponential backoff with jitter, permanent errors return at once, sustained failure opens a circuit breaker with a structured fallback and retry_after. Version servers with semver, CI checks the new version against every consumer's declared range in the registry, sunset dates with warnings. Routers keep a cached routing table with a TTL (about 5 min) for registry outages.
- **RAG**: hybrid BM25 plus vector fused with RRF (rank only, no score normalising). Rerank as a cascade: top 50, cross-encoder to 10, LLM to 3. Keep a stage only if it earns its cost offline. Parent-child chunking when small chunks split meaning. Store the embedding model version on every chunk.
- **Memory**: working (session), episodic (dated records), semantic (patterns in vectors). Store few, scored memories, rank by similarity plus decayed importance plus recency inside a fixed token budget. Consolidate and prune on a schedule, never prune critical items. Tenant isolation needs two layers: partition key or row-level security plus an app validator bound to the session.
- **Observability**: propagate W3C traceparent on every agent hop (hand-rolled HTTP does not do it for you), spans at agent, LLM, tool and A2A boundaries, decision logs with trace and span ids and no PII, tail sampling that keeps all errors. Rolling 14-day baselines per agent catch spikes, a week-over-week check catches slow drift. Correlate alerts on one dependency chain into one incident.
- **Evaluation**: gate on journey-level task completion, use per-agent scores only to diagnose. One LLM judge per criterion, calibrated on 50 to 100 human-labelled cases (kappa above 0.7). Suites built from a taxonomy, every past bug becomes a permanent probe, review the suite whenever catalog, policy or roster changes (stale suites pass while production drifts).
- **Cost and latency**: route by cheap heuristics to Haiku, Sonnet or Opus (or a local model as tier 0) with a quality floor that retries one tier up. Byte-stable prompt prefix for caching. Semantic cache only at high similarity (about 0.90 to 0.93), scoped per agent with TTLs and invalidation. Token budget per agent, SLA per customer segment.
- **Human approval**: escalate when calibrated confidence is below the bar for the impact tier, high confidence never overrides an amount or irreversibility rule, policy exceptions always go to a human. Approval waits live in durable state with timeouts and escalation; high-stakes timeouts default to reject. Rejections become regression cases and prompt fixes, not threshold tweaks.
- **Incidents**: snapshot failed runs (input, pinned model id, prompt hash, sampling settings, raw model and tool outputs) and replay in a side-effect-free mode; LLM steps stay nondeterministic, so stub recorded outputs and bisect. Test one hypothesis at a time from the trace. Automate only known fixes (idempotent, rate-limited, verified). Name an incident commander who does not debug, blameless post-mortem within 48 h.

## Review checklist (use on any client design)

- [ ] Multi-agent justified by the litmus test and a named reason
- [ ] Loop handles every stop reason, has iteration, budget and done-signal limits
- [ ] Context budget and compaction strategy defined, sessions persisted outside the provider
- [ ] Spokes return structured status, circuit breakers and fallbacks exist, failure policy chosen per fan-out
- [ ] Handoff payload schema, edge allow-list, rejection path and depth limit defined
- [ ] Granularity measured, no nano-agents
- [ ] Shared state uses section ownership plus optimistic concurrency, conflicts detected and logged
- [ ] Contract tests in CI, deploy order from the DAG, eval-gated canary, automatic and partial rollback
- [ ] One identity and one key per agent, caller validation, default-deny network, egress allow-list
- [ ] Tenant id from verified claims, enforced in the data layer and cache keys
- [ ] Residency, data map per agent, consent record for any training use
- [ ] Counterfactual bias test, attribution report, audit schema, WORM where required
- [ ] Version manifest with pinned model ids, approval gates, per-tenant token limits, cost metering
- [ ] Deprecation watch on every model id in use, retirement process written
- [ ] Untrusted content structurally separated, guardrails on all four surfaces, separate safety and quality gates on prompt changes
- [ ] Tool calls: backoff with jitter, circuit breakers with fallbacks, semver compatibility check against the registry in CI, cached routing table
- [ ] RAG: hybrid plus RRF, reranking stages justified by offline metrics, chunking strategy and embedding version per chunk
- [ ] Memory tiers defined, per-query memory budget measured, tenant isolation in storage and app layer, deletion cascades to embeddings
- [ ] One trace id across every hop, decision logs linked to traces, rolling baselines and correlated alerts
- [ ] Journey-level release gate, judge calibrated against human labels, production sampled for drift, suite reviewed recently
- [ ] Tier router with quality floor, cache thresholds and TTLs justified, token budget per agent, SLA per segment
- [ ] Approval gate combines confidence and impact, durable approval state with timeouts, rejections feed the regression suite
- [ ] Failed runs snapshotted for replay, RCA order documented, runbooks idempotent, incident roles and post-mortems defined

## Azure to generic and Claude mapping

| Azure piece | Use instead |
|---|---|
| Foundry Agent Service, threads and runs, Responses API v2 | Claude Messages API tool loop, Claude Agent SDK sessions, Ollama via an OpenAI-compatible endpoint, LiteLLM in front of both |
| Agent name plus version | prompt and tool files in git with a manifest and tag |
| Cosmos DB | Postgres (jsonb, version column for ETag-style writes, row-level security) or SQLite |
| Azure Cache for Redis | Redis or Valkey (cache, SET NX EX locks, pub/sub), NATS or RabbitMQ for events |
| Managed identity, Entra workload identity | one service account and scoped API key per agent, short-lived JWTs, SPIFFE, Vault AppRole |
| PIM JIT | Vault dynamic secrets with short TTL or a human approval button that issues a time-boxed credential |
| Key Vault | SOPS + age, HashiCorp Vault or OpenBao, Infisical, one store per environment |
| Private endpoints, NSGs, network policy | Docker internal networks, services on 127.0.0.1, WireGuard or Tailscale ACLs, nftables or ufw default deny, egress proxy |
| Istio mTLS | Caddy or Traefik with client certs, Tailscale node identity, Linkerd on k3s |
| APIM gateway, token limits | Caddy plus forward auth, LiteLLM virtual keys with TPM and budgets, Redis token buckets |
| Container Apps revisions, traffic split | Docker or Coolify on the VPS behind a weighted reverse proxy, blue-green by upstream switch |
| GitHub Actions with environments | any CI with job dependencies and a manual approval step, CODEOWNERS on prompts and manifests |
| App Configuration flags | Postgres tenant_config table, Unleash, Flagsmith or GrowthBook |
| Monitor, App Insights, Sentinel | OpenTelemetry, Langfuse or Phoenix, Grafana with Loki, Wazuh or CrowdSec |
| Immutable Blob (WORM) | S3 Object Lock in compliance mode or MinIO object locking, plus a hash chain in Postgres |
| Content Safety, AI Red Teaming Agent | promptfoo, garak, PyRIT in CI |
| Regional deployment | EU VPS for storage and logs, Claude through an EU region on Bedrock or Vertex when residency is contractual, local models for data that must not leave the box |
| Foundry model deprecation | pinned dated Claude model ids and Ollama tags, watch Anthropic deprecation notices, manifest lookup of every agent using a model |
| Cost Management | Anthropic usage and cost reporting, LiteLLM spend per key, container CPU share on the VPS |
| Content Safety Prompt Shields | regex plus a Haiku or local classifier, Llama Guard or Prompt Guard, untrusted text in XML data tags |
| Foundry fine-tuning | prompt work, few-shot and prompt caching first, then LoRA on a small local model (MLX, Unsloth) |
| API Center tool catalog, MCP hosting | Postgres registry table cached in Redis, MCP SDK servers in Docker via Coolify |
| Azure AI Search hybrid and semantic ranker | Postgres pgvector plus full-text or BM25 (ParadeDB), Qdrant, Meilisearch, RRF in SQL or code, local bge-reranker, Haiku as final reranker |
| Cosmos DB memory with vector search | Postgres jsonb plus pgvector with row-level security, SQLite locally |
| Application Insights, KQL, alert processing | OpenTelemetry Collector to Grafana Tempo, Loki, Prometheus, Langfuse or Phoenix, Alertmanager grouping to Telegram or ntfy |
| Foundry evaluations, GPT judge | promptfoo, DeepEval, Ragas, Langfuse datasets, Claude Sonnet and Haiku plus a local model as judges |
| Model router, Redis semantic cache | LiteLLM router with own heuristic classifier, Message Batches API for bulk, Redis or pgvector cache with local embeddings |
| Power Automate approvals, Teams cards, Durable Functions | n8n or a small web app with Telegram, Slack or WhatsApp buttons on a signed callback, Temporal, Inngest or a Postgres state machine with pg-boss |
| Automation runbooks, on-call | Grafana alerting webhooks into n8n or a FastAPI receiver running idempotent scripts, Grafana OnCall OSS or ntfy |

Rules for using this skill: never invent client metrics, label course numbers as course examples, and check live SDK docs before copying any API shape. The course itself notes its Foundry A2A integration is preview, and its v2 tool item names differ between units.

Sources: https://learn.microsoft.com/en-us/training/paths/aaai-1-architect-production-grade-multi-agent-ai-solutions/ · https://learn.microsoft.com/en-us/training/paths/aaai-2-build-production-grade-multi-agent-capabilities-microsoft-foundry/ · https://learn.microsoft.com/en-us/training/paths/aaai-3-deploy-govern-agentic-ai-solutions-azure/ · https://learn.microsoft.com/en-us/training/paths/aaai-4-monitor-evaluate-operate-multi-agent-ai-solutions-azure/ (module and unit URLs listed at the end of each reference file).
These notes summarize Microsoft Learn content as of December 2026.
