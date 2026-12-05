# 13 · Distributed observability for multi-agent systems

What this module is about: following one user request through many agents with a single trace, logging each agent decision as a queryable record tied to that trace, rolling the telemetry up into dashboards and alerts, and catching behavioural drift with rolling baselines while correlating related alerts into one incident.

Case: a retail customer-service platform with 14 specialised agents (search, orders, returns, shipping, recommendations) serving millions of interactions a day; every agent passes its own tests, yet checkout complaints spike and nobody can tell which agent in the chain caused a given failure.

## 1. The problem (intro)

- 14 agents means 14 unlinked log streams; "order agent said success, payment agent logged a charge, inventory agent updated stock" cannot be tied to one customer without a shared id. Timestamps plus guessing is not debugging.
- Four layers that build on each other: distributed tracing, structured decision logs, aggregation and dashboards, anomaly detection. Goal: move from "something failed, find it" to "this agent is drifting, act before customers notice".

## 2. Distributed tracing across agents

| Tracing type | Scope | Mechanism |
|---|---|---|
| Single service | one agent | parent-child spans inside the process |
| Multi-agent distributed | many agents | trace context propagated across every hop |

- Vocabulary: a trace is the whole user interaction; a span is one unit of work (one agent's turn, one LLM call, one tool call) with timing, status, attributes and a span context holding trace id + span id.
- W3C Trace Context: the caller sends a `traceparent` header shaped `00-<trace-id>-<parent-span-id>-<flags>`. The receiver extracts it, opens a child span with the same trace id and a new span id, and injects it again on any downstream call.
- **Propagation is not automatic on hand-rolled agent-to-agent HTTP calls.** Caller: inject the current context into outgoing headers. Receiver entry point: extract from incoming headers and start its span with that context as parent. Skip either side and you get a new trace id and lose the chain. SDK-managed calls may carry built-in instrumentation; custom endpoints never do.
- One backend for all agents; the trace view renders a waterfall so the failing span and the slow span are visible in one picture.
- Keep the exporter connection string or API key in an environment variable read by the SDK, never in code.
- Span design: instrument semantic boundaries only: agent entry and exit, every LLM call, every tool call, every agent-to-agent call. Not loop iterations, helpers or assignments. Course example: about 40 to 60 spans per interaction (one entry span per agent, 2 to 4 LLM calls and 1 to 2 tool calls per agent, plus orchestration spans).
- Useful span attributes from the course: agent id, downstream agent, operation type, query length.
- Sampling:
  - Head-based: decide at trace start (course: 1 to 5 percent random). Cheap but misses rare errors.
  - Tail-based: decide after the trace completes. Course policy: keep 100 percent of error traces, 10 percent of slow traces (over 5 s), 1 percent of successful ones.
  - Gotcha: an SDK sampler runs at span start, before status and duration exist, so it cannot do tail decisions. Use an end-of-span processor for alerting hooks and the collector's tail-sampling processor for real keep/drop at scale.
- Tracing is passive until you add alerts on its metrics: P95 span duration over SLO, error-rate SLI breaches, unusual agent-to-agent call patterns.

## 3. Structured logging of agent decisions

- Free-text "agent CRASHED" lines cannot answer "which agent fails most", "which customer tier sees most errors", "does the error rate follow the model version". Log JSON records with a fixed schema shared by every agent.

| Field group | Fields | Purpose |
|---|---|---|
| Trace correlation | trace_id, span_id | join to the trace |
| Agent identity | agent_id, agent_version | which agent and build |
| Session | session_id (hashed), customer_tier | link to the interaction |
| Operation | operation_type, model_id | what kind of work |
| Performance | input_tokens, output_tokens, latency_ms | cost and speed |
| Outcome | status, error_code | success or failure class |

- Decision logging, not transcript logging: per decision point store the structured input, the chosen output and a short reason. Routing: classified intent in, target agent and confidence out. Tool call: tool name and params in, result summary and error code out. Full conversation history per call is expensive and a privacy risk.
- Typical operation types: LLM_ROUTING, LLM_CALL, TOOL_INVOCATION.
- Queries this unlocks: routing decisions with confidence under 0.8 in the last hour; tool calls over 1 s; P95 latency by agent and operation for 24 h.
- Put trace_id and span_id in **every** log line, even ones that look unrelated; then one query by trace id returns every agent's log for that interaction in order. Also mirror status onto the span (set error status and an error.code attribute) so the trace view shows it.
- Privacy rules (course policy): hash customer and session ids with SHA-256 (truncated hash is fine as a join key), never log emails, addresses, card numbers or other regulated data, log amounts not card numbers and categories not names, retain logs 90 days. Enforce in a shared logger helper so individual developers cannot forget.

## 4. Aggregation, dashboards and alerts

| Dimension | Example aggregate | Tells you |
|---|---|---|
| Agent | P95 latency per agent | bottleneck agent |
| Model | tokens per model | cost and model choice |
| Operation | error rate per operation | reliability priorities |
| Customer tier | escalation rate per tier | service gaps |
| Error type | count per class | root-cause targets |

- Metrics that matter:
  - End-to-end latency as P50, P95, P99, never averages; P95 shows the slowest 5 percent.
  - Per-agent latency, split into LLM time, tool time and own processing. Course example: end-to-end P95 8 s with search agent P95 6 s points straight at search.
  - Tokens in and out separately, by agent and model, daily and weekly trend (runaway context or bloated prompts show here).
  - Escalation-to-human rate by tier and interaction type.
  - Errors by class: 4xx bad input or policy, 5xx service failure, model errors (content filter, context length), tool errors (external API).
- Dashboard with four tabs: Overview (request rate, 24 h P95, error rate, escalation rate), Agent performance (per-agent table with sparklines and drill-down), Cost (tokens and cost per interaction by tier, model mix, candidates for moving to a smaller model), Incident response (error traces last hour, anomaly alerts, trace-id drill-down).
- Course alert rules:

| Alert | Fires when | Routing |
|---|---|---|
| Latency degradation | P95 end-to-end up more than 50 percent vs 1 h rolling baseline for 10 min (premium tier: 30 percent, 5 min) | chat channel (warning) |
| Per-agent errors | any agent above 5 percent errors in a 5 min window | page on-call (critical) |
| Escalation spike | escalation rate triples vs daily average over 1 h | page on-call (critical) |
| Token anomaly | total tokens double vs daily average over 4 h | ticket for next workday (info) |

- Suppress the upstream symptom: if the orchestrator errors because a downstream agent fails, alert only on the downstream agent.
- Two separate views: real-time (refresh about every 2 min, windows of 30 min to 4 h, "what is failing now") and analytical (daily batch, 30 days to 1 year, expensive joins precomputed off-peak into rollup tables, e.g. cost per resolved interaction, errors by hour of week).

## 5. Anomaly detection and alert correlation

Course examples of agent-specific anomalies:

| Anomaly | Normal | Anomalous | Likely cause |
|---|---|---|---|
| Routing drift | 80 percent to search | 40 percent to search | prompt injection or model drift |
| Latency spike | P95 1.2 s | P95 8.5 s | stuck tool call, slow endpoint |
| Token explosion | avg 800 | avg 2,400 | prompt injection, context leak |
| Escalation surge | 5 percent per day | 18 percent per day | model quality regression |

- Baselines: per agent and per metric, 14-day rolling mean and standard deviation (captures weekday vs weekend). Warning at 2 sigma, critical at 3 sigma. Recompute weekly so seasonal shifts do not page you. Example: routing share 75 +/- 8 percent, a drop to 50 percent is a 3 sigma alert.
- Dynamic thresholds learn time-of-day patterns (e.g. P95 1.2 s business hours, 0.8 s at night). Sensitivity mapping: low about 3 sigma, medium 2 sigma, high about 1.5 sigma; start at medium and tune on false positives.
- Z-score detector: z = (current - mean) / std, anomaly when |z| > 3; needs at least 14 days of data before it says anything; guard std = 0. Course example: 14 days around 890 tokens, today 2,650 is flagged critical.
- **Blind spot of adaptive thresholds**: slow drift gets learned as normal. Course case: a recommendations agent's tokens rose 40 percent over three weeks with no code change and the dynamic threshold never fired. Add a cumulative week-over-week change check per agent against a fixed limit.
- Output-content anomalies, not just volume: run a safety classifier on outputs (hate, violence, sexual, self-harm hits may mean a successful injection) and track the mix of response types per agent per day. Course example: search agent normally 85 percent product info, 10 percent not-found, 5 percent escalation; a day at 60/30 means it is wrongly calling stock unavailable.
- Correlation: anomalies within the same 5 min window on the same agent or along a known dependency chain become one incident with all signals attached. Example: payment agent latency + errors + tokens together = one failing payment gateway, not three problems. Implement with suppression rules for upstream symptoms plus a small correlation function that receives every alert, groups, enriches and sends one notification.

## Generic / Claude equivalent

| Azure piece | Use instead (Claude + local + EU VPS) |
|---|---|
| Azure Monitor OpenTelemetry Distro | plain OpenTelemetry SDK (Python or JS) in each agent, OTLP exporter to an OpenTelemetry Collector container on the VPS |
| Application Insights trace waterfall | Grafana Tempo or Jaeger for traces; Langfuse or Arize Phoenix (self-hosted) for LLM-aware traces with prompts, tokens and cost |
| Log Analytics structured logs | JSON logs to Grafana Loki (via the collector or Promtail/Alloy); Postgres table for decision logs you want to SQL-join |
| KQL queries | PromQL for metrics, LogQL for Loki, TraceQL for Tempo, SQL for Postgres or ClickHouse rollups |
| Workbooks | Grafana dashboards (Overview, Agents, Cost, Incident folders) |
| Metric alerts, dynamic thresholds | Prometheus or Grafana alert rules; rolling baseline and z-score as recording rules or a small Python cron |
| Alert processing rules, action groups | Alertmanager inhibition and grouping rules, routes to Telegram, ntfy, email |
| Function-based correlation | small webhook service (Python) behind Alertmanager that groups alerts by window and dependency map |
| Content Safety on outputs | Claude Haiku or a local Llama Guard via Ollama as an output classifier |
| Foundry tracing view | Claude Agent SDK and Claude Code OpenTelemetry export (tokens, cost, tool calls) into the same collector |
| Tail sampling | collector tail_sampling processor (errors 100 percent, slow 10 percent, rest 1 percent) |

Pseudo-sketch, own wording: on every outbound agent call `inject(ctx, headers)`; on every inbound `ctx = extract(headers); with span(parent=ctx)`; every log line carries trace_id and span_id.

## Knowledge-check facts

1. Logs from the search agent and the order agent for the same complaint cannot be linked. Correct: distributed tracing with W3C context, one trace id created at the entry point and passed via traceparent through every agent call. Why: one central log file still has no shared key; a session id helps grouping but gives no parent-child call structure or timing and breaks across async hops.
2. Recommendations agent tokens up 40 percent over three weeks, dynamic thresholds adapted and stayed quiet. Correct: add a rolling baseline comparison of week-over-week change per agent that alerts when cumulative change passes a set limit. Why: raising a static threshold makes detection worse, and tail sampling on large requests keeps traces but raises no drift alert.
3. Checkout orchestrator fires latency +60 percent, errors 8 percent and doubled tokens within 3 minutes. Correct: correlate into one incident with suppression rules so on-call gets a single page with all three signals. Why: three parallel incidents split one root cause across people, and muting everything for 30 minutes delays response to a real outage.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-implement-distributed-observability-multi-agent-opentelemetry/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-distributed-observability-multi-agent-opentelemetry/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-distributed-observability-multi-agent-opentelemetry/2-design-distributed-trace-multi-agent-systems/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-distributed-observability-multi-agent-opentelemetry/3-implement-structured-log-agent-decisions/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-distributed-observability-multi-agent-opentelemetry/4-configure-telemetry-aggregation-dashboards/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-distributed-observability-multi-agent-opentelemetry/5-build-anomaly-detection-agent-behavior/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-distributed-observability-multi-agent-opentelemetry/6-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-distributed-observability-multi-agent-opentelemetry/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
