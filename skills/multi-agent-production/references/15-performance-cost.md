# 15 · Optimizing multi-agent performance and cost

What this module is about: cutting the inference bill of a large agent system without hurting the customer, by routing each request to the cheapest model that can handle it, not calling the model at all when a cached answer is safe, sending fewer tokens on each call that does happen, and making the quality/cost/latency tradeoff explicit per customer segment with SLAs.

Case: a retail customer-service platform with 14 specialised agents and millions of daily interactions, running about 40 percent over its AI budget.

## 1. The problem shape (intro)

- One model for every agent is the fastest route to overspend. Within one agent, request complexity also varies a lot (a tracking-number lookup vs a delayed international shipment with weather exceptions).
- Four levers, which compound: model tier routing, multi-level caching, token and context management, segment-based tradeoffs with SLAs.
- Optimising one agent is easy; the hard part is 14 interdependent agents where long multi-turn sessions grow context quickly.

## 2. Model tier routing with quality floors

| Tier | Typical request | Model class in the course | Cost vs baseline |
|---|---|---|---|
| 1 simple | structured extraction, status lookup, store hours, catalog search | small model | 5 to 10x cheaper |
| 2 moderate | multi-step reasoning, overlapping intents, tone-adapted short text, comparisons | mid/flagship model | baseline |
| 3 complex | ambiguous high-stakes policy reading, conflicting criteria, legal threats, sensitive situations | flagship or reasoning model | 2 to 5x more |

- **The classifier must cost less than it saves.** Using the big model to decide whether to use the small one defeats the point. Course uses cheap heuristics: order-number regex or known template means tier 1; long or multi-sentence or comparison wording means tier 2; business-rule triggers (amount over a threshold, escalation keywords like legal or complaint, policy exception) mean tier 3. Default is tier 2. Course code example: transaction amount over 500 forces tier 3.
- **Quality floor protection**: after each routed call a light evaluator scores the answer 0 to 100 (completeness, consistency with retrieved context, hedging phrases such as "not sure"). Below the floor, retry one tier up.
  - Course floors: tier 1 needs 75, tier 2 needs 85. Tier 3 has no automatic step up; a tier-3 failure goes to human review. (The course code sets a tier-3 value of 60 but the text says failures go to a human; treat tier 3 as "flag for review".)
  - Cost of the floor is a few extra calls on misclassified requests; the customer never sees the cheap failure.
- Log every routing decision: tier assigned, tier actually used after retries, final score, latency, estimated cost.
- **Monthly tuning loop** (course numbers):
  - Over-routing: sample 200 tier 2 or 3 requests that scored above 90; if tier 1 matches quality on 70 percent or more, loosen heuristics toward tier 1.
  - Under-routing: any tier-1 pattern with retry rate above 15 percent gets routed straight to tier 2.
  - Course trajectory: 40/50/10 percent split across tiers in month one moved to 60/35/5 after three months, about 30 percent lower average cost per request at the same quality.
- Open-weight small models are valid tier-1/tier-2 targets only where the floor is demonstrably met; you then own benchmarking, version pinning and serving.

## 3. Multi-level caching

| Level | What it skips | Course hit rate | Saving per hit | Effort |
|---|---|---|---|---|
| Prompt (prefix) cache | re-reading a stable system prompt | applies to every call with the same prefix | about 50 percent of input tokens in the course's provider | low, design-time only |
| Semantic cache | the whole model call for a reworded repeat question | 20 to 40 percent | 100 percent | medium (store + embeddings) |
| Result cache | the whole call for deterministic input signatures | 10 to 25 percent | 100 percent | medium (invalidation) |

- Combined, the course claims 60 to 70 percent lower inference cost at its scale.
- **Prompt cache rule**: system prompts of 1,500 to 3,000 tokens stay byte-identical within a version; put all variable content (customer data, retrieved docs) after the stable prefix or the cache misses.
- **Semantic cache mechanics**: embed the query, compare against stored embeddings for that agent, return the stored answer if best cosine similarity is at or above the threshold, else call the model and store. Each entry keeps embedding, answer, timestamp, agent id and dependency tags. Course demo scans a bounded key set (500 keys) in app code; native vector search is the scalable version.
- **Threshold is the whole game**:
  - Course default 0.92. Too low (0.80, and certainly 0.60) gives false hits: different intents get the same answer. Too high (0.98) misses legitimate rewordings.
  - Risk: a false hit is a confidently wrong answer with no model in the loop, so it bypasses every guardrail on the model path. Scope the cache per agent, exclude personalised or account-specific answers, and never cache-serve anything containing customer data or amounts unless the key includes those values.
- **TTL by volatility** (course): 24 hours for shipping estimates and other time-sensitive facts, 7 days for general queries, 30 days for stable policy explanations.
- **Invalidation** strategies, used together:
  - Dependency tags: each entry lists the entity ids it used (product, warehouse, carrier); a change to product X purges every entry tagged X. Extract ids by regex or a small NER model.
  - Version-based: entries store the version of each data source read; product catalog v47 purges everything built on older versions, so agents do not drift onto mixed policy versions.
  - Cascading: if the recommendation agent consumes pricing and inventory agents, a price change purges the recommendation cache too. Needs a map of which agent reads which agent and source.
- **Hit-rate reading** (course target 30 to 40 percent semantic): low means queries too varied or threshold too strict; high hit rate plus stale-answer complaints means invalidation too weak.
- **ROI check before building** (course worked example): one-time 16,000 engineering plus about 300 per month for store and embeddings, saving 0.002 per avoided tier-2 call at a 35 percent hit rate. At 1M requests per month payback is 40 months; at 10M it is about 2.4 months. Semantic caching pays at volume, not at small scale.

## 4. Token usage and context management

- Three sources of token creep: context accumulating down an agent chain (course example: 2,150 tokens reach the fifth agent when about 200 are relevant), full multi-turn history (keeping all history cost about 3x vs pruning), and whole tool payloads injected (a 50-field product record at about 400 tokens vs 3 needed fields at about 30).
- **Context digest**: instead of forwarding every prior agent's reasoning, keep a small key-value record of established facts (customer identified, tier, order number, order status, return eligible, exception needed, approval status). Each agent reads the fields it needs and updates only the fields it owns.
  - Guard against lossy summaries: a light validator checks that the digest preserves facts from the source context; on detected loss, fall back to full context for that request and log it to improve the digest schema.
- **Rolling window plus importance filter**: keep the last 3 exchanges (6 messages) plus older turns scored above 0.75 for long-term relevance: stated preferences, account-type facts, commitments made by the agent. The course trains the scorer on history where a later turn referred back to an earlier one.
- **Tool result schemas per agent**: project API responses to the fields the agent actually uses before they enter context.
- **Per-agent token budgets** (course): 2,000 for lookup agents, 4,000 for reasoning agents, 8,000 for policy-interpretation agents. Over budget means prune by priority:

| Priority | Component | When over budget |
|---|---|---|
| 1 | system prompt | never pruned |
| 2 | digest | rarely pruned |
| 3 | tool results | compressed first |
| 4 | important older turns | dropped if needed |
| 5 | rolling window | summarised if still tight |

- Course assembler reserves about 30 percent of the budget for the rolling window.
- Log every budget breach with what got compressed. Course finding: three agents kept breaching because each system prompt carried an 800-token policy document; moving it behind a retrieval tool freed the budget.

## 5. Quality, cost, latency tradeoffs and per-tier SLAs

- The triangle: higher quality usually costs money and time; lower latency or cost usually costs accuracy. A few moves win on two axes at once (prefix caching; result caching for deterministic queries), but beyond them you pick per use case.
- **Segment the customers** and give each a profile (course numbers):

| Segment | Share | Default tier | History | Semantic threshold | P95 / P99 | Completion | Satisfaction | Cost per interaction |
|---|---|---|---|---|---|---|---|---|
| Gold | 5 percent of customers, 35 percent of revenue | 2 or 3 | 5 turns | 0.93 | under 3 s / under 5 s | above 97 percent | above 4.5 of 5 | up to 0.015 |
| Standard | 85 percent, 60 percent of revenue | routed 1 to 3 | 3 turns + importance | 0.90 | under 6 s / under 10 s | above 94 percent | above 4.0 | up to 0.005 |
| Bulk API | automated clients | 1 only unless flagged | none | 0.85 | under 12 s / under 20 s | above 88 percent | n/a | under 0.001 |

- Availability targets: gold 99.9 percent with under 0.01 percent errors; standard 99.5 percent with under 0.1 percent errors; bulk must sustain 10,000 requests per minute.
- **SLA breach triggers** (course): gold P95 above 3 s for more than 2 hours in a week means RCA and a corrective plan; standard satisfaction under 4.0 for three days in a row means leadership review; bulk average cost over budget for a month means a cost plan is due.
- Decision rule: a saving that risks a stricter segment's SLA does not ship; a latency gain that stays inside cost limits ships.
- **A/B every optimisation**: course example tests a semantic threshold of 0.92 vs 0.90 on 10 percent of standard traffic for two weeks, plus both configs on the same 500 labelled held-out interactions. Ship only if quality improves with p below 0.05 and cost rises under 10 percent. Watch the hit-rate drop (course: 35 to 28 percent means 7 points more model calls).
- **Quality circuit breaker**: if an agent's average rating drops below 3.8 of 5 over a 4-hour window, automatically revert it to conservative settings (higher tier, less caching, fuller context) and alert engineers. Implicit signals: escalation to humans 20 percent above baseline, reopening a session within 5 minutes, rising abandonment.
- **Parallelism** cuts wall-clock time to the slowest branch (course: four independent 15 s agents take 60 s sequentially, 15 s in parallel) but raises peak token/rate-limit use; hitting the quota causes retries that eat the gain. Parallelise when latency is the binding SLA and you have headroom; stay sequential when cost binds or steps depend on each other; batch when throughput matters more than per-request latency. Optimise only the critical path shown in traces.

## Generic / Claude equivalent

| Azure piece | Use instead (Claude + local/VPS stack) |
|---|---|
| Foundry deployment tiers (mini / 4o / reasoning) | Claude Haiku for tier 1, Sonnet for tier 2, Opus for tier 3; a local Ollama model on the Mac as a free tier 0 for trivial extraction where it passes the floor |
| Model router / API Management routing | LiteLLM proxy on the VPS (router, fallbacks, budgets, per-key spend) with your own heuristic classifier in front; escalation on quality floor done in app code |
| Lightweight quality evaluator | Haiku as a cheap grader with a fixed rubric, or rule checks (schema, length, hedge phrases) before any LLM grader |
| Azure OpenAI prompt prefix caching | Claude prompt caching: mark the stable system prompt and tool definitions with cache_control and keep variable content after the breakpoint; check current pricing for read/write rates |
| Azure Cache for Redis semantic cache | Redis or Valkey with vector search, or pgvector in Postgres, GPTCache-style wrapper; local embeddings (nomic or bge via Ollama) so the cache itself costs nothing per call |
| Result cache with dependency tags | Redis keys with TTL plus a tag-to-keys set per entity id; version stamps per data source in Postgres |
| tiktoken budgets | Anthropic token counting endpoint or the usage block on each response; per-agent budgets enforced in the context assembler |
| Bulk API tier | Message Batches API for non-urgent bulk work (lower price, higher latency) |
| Foundry evaluation + A/B | promptfoo or a small Python eval harness on a labelled set; feature flag split (Unleash or a Postgres flag table) |
| Application Insights cost and latency dashboards | OpenTelemetry + Langfuse or Phoenix for per-call cost and traces, Grafana for SLO panels and the quality circuit breaker alert |

## Knowledge-check facts

1. A tier-1 lookup scores under the floor of 75. Correct: retry on the next tier and return that answer if it passes. Why: that is the quality-floor mechanism; failing to the customer or only logging for a monthly review both ignore it.
2. Semantic threshold 0.60 makes a running-shoes size-10 question and a hiking-boots size-12 question share one cached answer. Correct: the threshold is too low, different intents count as equal; raise it. Why: lowering it further makes false hits worse, and the two queries are not the same request even though both mention footwear.
3. An optimisation brings bulk P95 to 4 s but pushes gold P95 to 4.5 s against a 3 s SLA. Correct: roll it back and find a bulk saving that does not touch gold latency. Why: segment SLAs are hard constraints; comparing gold to the bulk target or announcing a "temporary" breach both accept an SLA violation.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/ · https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/2-design-model-route-agent-ecosystems/ · https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/3-implement-multi-level-cache-strategies/ · https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/4-optimize-token-usage-context-management/ · https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/5-balance-quality-cost-latency-tradeoffs/ · https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/6-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
