# 17 · Debugging production multi-agent incidents

What this module is about: finding and fixing production failures in a distributed agent system under time pressure, by replaying the failing run exactly, testing a short ordered list of hypotheses against traces, automating the fix for failures you have seen before, and running incidents with clear roles and blameless post-mortems so each one makes the next shorter.

Case: at 3:47 AM checkout completion in a 14-agent retail customer-service platform drops 15 percent; the SLA clock gives about 45 minutes before escalation to leadership.

## 1. Why multi-agent debugging is different (intro)

- The failure often starts several agents upstream of where the error shows up.
- The cause may be a model version or prompt change, not a code change.
- Reproducing needs the exact multi-step flow, model versions and tool responses; "try it again in staging" usually passes.

## 2. Incident replay and handling nondeterminism

- Sources of nondeterminism: sampling in model outputs, live tool data that changes, runtime routing that depends on load, cache hit vs miss.
- **Replay = capture every variable input once, then re-run in isolation.** Snapshot contents (course schema):

| Component | Why | Example |
|---|---|---|
| Input data | exact request as received, no normalising | raw message, ids, session state, prior turns |
| Model versions | behaviour differs per version | pinned dated model id per agent, endpoint |
| System prompts | prompts change often | full text plus SHA-256 hash per agent |
| Tool responses | live data drifts and holds PII | synthetic mocks with the same structure |
| Trace context | timeline and call order | trace id, spans, parent-child, durations, status |

- Store snapshots as JSON indexed by trace id and time. Capture automatically for **every failed request**, and on demand for any flagged trace.
- Four parts: snapshot recorder (hooks into tracing), replay runner (CLI taking a trace id), mock tool interceptor, comparison validator (diffs each step's output against production and lists divergences).
- **Prompt hash check**: if a current prompt's hash differs from the snapshot, warn that exact reproduction is not possible.
- Temperature and settings: the knowledge check names a different model version or a different temperature between production and replay as the usual reason the same input gives a different answer. So record sampling parameters too (temperature, top_p, max tokens, tool choice), and use low or zero temperature in the replay runner where the model supports it. Even then LLM output is not guaranteed byte-identical; the safe practice is also to **record the raw model response of each step**, so a replay can stub it and test only downstream logic, and run the step live several times to measure variance.
- **Bisection**: run steps 1 to 4, pause, change the input at step 5, see whether the divergence persists. Version bisection: replay with each prompt or model version that changed since the incident to find the one that introduced the regression (git-bisect for agents).
- **Replay safety**: a replay must never charge a card, send an email or touch inventory. A replay-mode flag is checked before every side effect and routes all tools to mocks. Run replays on separate resources: own model quota, test storage, internal-only network, no write access to production data.
- Payoff: test a candidate fix against the exact failing conditions before deploying it.

## 3. Hypothesis-driven root cause analysis from traces

- Separate four layers: symptom (what monitoring saw: completion down 15 percent), observable failure (what customers hit: payment errors), proximate cause (payment API rejects price values), root cause (the change that started the chain: a new model deployment on the pricing agent changed price formatting). Fixing the proximate cause alone (extra error handling in the payment agent) lets it recur.
- Course story: the payment agent looked guilty but was clean; the cause was three agents upstream. (The course explains the malformed prices once as currency symbols and once as verbose output causing truncation; the lesson is the same.)
- **Test hypotheses in order of frequency, one at a time** (do not fan out while the system degrades):

| # | Hypothesis | Evidence | Test | Typical fix |
|---|---|---|---|---|
| 1 | model deployment change | deploy log for the last 24 h | replay with old and new version | revert, or update the consumer to accept both |
| 2 | prompt regression | prompt history in git (last week) | replay with the previous prompt | revert or add explicit format rules |
| 3 | tool failure | API status, tool-span latency and errors (course: catalog latency 200 ms to 3,000 ms) | check tool health and recent tool deploys | fix the tool or adjust timeouts |
| 4 | orchestration/routing regression | routing rule or delegation changes | route the failing request by hand to the right agent | correct routing, add fallback |
| 5 | configuration change | config history, feature flags, connection strings | toggle the flag in staging | revert or finish the feature |

- Exception to strict order: when evidence points straight at one (knowledge check: errors start 47 ms into a tool call that was redeployed 15 minutes before), test that one first.
- **Differential trace analysis**: take all requests in the incident window, split failed vs successful, compare span by span. Course result: pricing span 3,200 ms vs 450 ms, error rate 34.5 percent vs 1.2 percent (1,456 failed vs 8,234 good samples); failures start 3:17, two minutes after a 3:15 deploy. That differential is the evidence.
- **Canary / spread analysis**: segment failures by customer attributes (tier, region), request traits (category, value, payment method) and infrastructure (pod, model endpoint, region). Concentrated means a scoped cause; uniform means systemic.
- **Change correlation**: list every deploy, flag change and dependency degradation in the 6 hours before onset and line them up against the start time.
- Close with a blameless write-up: summary, timeline, root cause, contributing factors (no output-format validation, no canary for model updates, missing regression cases), immediate fix, preventive actions with owners.

## 4. Automated detection and remediation

- Three detection types: anomaly (deviation from baseline), threshold (course: checkout error rate above 5 percent), pattern (a failure signature such as clustered gateway timeouts).
- Alert tiers: P1 pages on-call with 5-minute acknowledgement; P2 goes to chat with 30-minute acknowledgement; P3 opens a ticket for business hours. Target 80 percent of alerts being real; review thresholds monthly to avoid alert fatigue.
- **Automate only known failure modes with proven safe fixes.** Course examples: gateway health check fails 3 times in a row means fail over to the backup and page on-call to inform, not ask; search index over 2 hours stale means rebuild and alert data team; inventory cache hit rate under 5 percent means flush and re-warm. Course claims MTTR from 45 minutes to under 2.
- Runbook shape: receive alert context (metric, value, failing trace ids), act, **verify the metric recovered**, report success or escalate.
- Runbook safety rules: idempotent, time-limited (course: 5 minutes), rate-limited (course: no more than 3 restarts per hour), every action logged. Novel failures always go to a human.
- **Circuit breaker per external dependency**: sliding window of the last 50 calls; open at 40 percent failures; while open use the fallback (cache, backup service, degraded mode); every 30 seconds let one probe through (half-open); close on success. Stops one slow tool from dragging every agent down.
- **When automation fails**: 3 attempts, then page L1; L1 acknowledges in 5 minutes (P1) or 30 (P2) or it auto-escalates to L2; L2 in 15 minutes or to the service owner. Authority grows by tier: L1 restarts, config changes, runbooks; L2 rollbacks, feature disable, architectural changes; owner declares major incidents, engages vendors, authorises spend.
- Vocabulary: SLI is the measurement (P95 latency, errors per 1,000, MTBF, MTTR); SLO the internal target (course: P95 under 2 s over 7 days, 99.9 percent); SLA the external promise, looser to leave an error budget (course: 99.5 percent). P1 means the SLA is threatened, P2 the SLO is at risk, P3 early warning.

## 5. Incident roles, response process and post-mortems

| Severity | Course definition | Respond | Updates | Mechanism |
|---|---|---|---|---|
| P1 | customers blocked (checkout error rate above 5 percent, login down, data loss) | under 5 min, IC within 5 | every 30 min to execs | page everyone |
| P2 | degraded (completion down 10 to 50 percent, wrong outputs above 10 percent, fallback agent carrying load) | diagnose in 30 min, fix within 4 h | every 2 h | chat notification |
| P3 | one agent poor (3x latency), non-critical breakage under 5 percent of traffic | next business day | daily | ticket |
| P4 | leading indicators (cache hit collapse, confidence trending down, API latency rising within SLA) | business hours | weekly | backlog item |

- When unsure, classify higher; downgrading is cheap, a late P1 is not.
- **On-call**: L1 is a trio on 7-day shifts with a handoff meeting: an AI engineer (models, prompts, eval comparisons, prompt rollback), a platform engineer (infra, runbooks, deploys), a product manager (impact, status updates, customer success). L2 (seniors plus engineering manager) joins on escalation or when a P1 passes 1 hour. Service owner joins for P1 over 2 hours or P2 hitting major customers.
- **Incident command roles** (borrowed from emergency-management ICS):
  - Incident Commander: coordinates, does not debug; owns go/no-go on fixes, escalations and the timeline; declares resolution.
  - Technical Lead: one named person driving diagnosis and the fix, reports every 15 to 30 minutes; helpers support but do not drive.
  - Communications Lead: status page, affected customers, exec impact summaries, support team ETA.
- IC first 5 minutes: acknowledge the page, confirm severity, open a dedicated incident channel, name the Technical and Communications Leads, ask for an initial assessment. Every 15 to 30 minutes ask: current hypothesis, what is being tested, what is needed.
- IC decision rules (course): approve rollbacks immediately for P1, check impact first for P2; disable a feature if it restores service and record the customer impact; engage the vendor at once for a confirmed vendor P1; course card allows the IC to authorise up to 10K of extra spend on a P1 without exec sign-off.
- Close when metrics are at baseline for 30+ minutes, a preliminary root cause exists, customers were told, and a post-mortem is booked **within 48 hours**.
- **Blameless post-mortem template**: summary with impact (course example: completion 94 to 79 percent, about 1,450 customers, 43 minutes, about 87,000 in abandoned carts), timeline from change to restore, root cause, contributing factors, what went well (detected in 2 minutes, diagnosed in 18 via replay, rollback under 5), what went badly (wrong first hypothesis cost 10 minutes, unclear rollback authority, support told after 25 minutes), action items each with owner and due date. Store in a searchable place and share widely.
- **Track reliability**: tag post-mortem actions and review monthly (done, in progress, blocked); look for patterns across incidents and fix the shared contributing factor once (e.g. canary for all model updates) instead of per incident. Metrics: MTBF rising each quarter, MTTD under 5 minutes for P1, MTTR under 1 hour for P1, zero repeats of a post-mortemed root cause.
- Course arc: first failure 43 minutes, the second similar one 18 minutes using the post-mortem, the third fixed by an automatic runbook in 90 seconds.

## Generic / Claude equivalent

| Azure piece | Use instead (Claude + local/VPS stack) |
|---|---|
| Blob Storage replay snapshots | JSON snapshots in MinIO or plain disk on the VPS, or a Postgres JSONB table keyed by trace id; scrub PII before storing |
| Azure OpenAI pinned deployments | pin dated Claude model ids per agent in config; log model id, temperature and other sampling params on every span; for Ollama pin the model tag and digest |
| Replay runner + mock tool interceptor | a replay script on the Agent SDK or Messages API that loads the snapshot, verifies prompt hashes, swaps every tool for a recorded or synthetic stub, and optionally stubs recorded model outputs |
| Application Insights traces + KQL | OpenTelemetry to Langfuse or Phoenix for agent spans, Grafana Tempo for traces, Loki for logs; SQL or LogQL for failed-vs-successful differential queries |
| Deploy and config history (App Configuration) | git history for prompts and config, Coolify or Docker deploy logs, a feature-flag table in Postgres with an audit trigger |
| Azure Monitor alerts + action groups | Grafana alerting or Prometheus Alertmanager, with webhooks to Telegram, Slack or ntfy; Uptime Kuma for health checks |
| Azure Automation runbooks / Functions | scripted remediation triggered by alert webhooks (n8n flow, or a small FastAPI receiver running idempotent scripts) with a lock and rate limit in Redis |
| Durable Functions for multi-step remediation | Temporal or Inngest, or a Postgres state machine for remediation that waits and verifies |
| Circuit breakers | pybreaker or opossum in agent code, or LiteLLM fallbacks for model endpoints; Redis for shared breaker state across workers |
| PagerDuty and escalation policy | Grafana OnCall OSS self-hosted, or a simple escalation script (ntfy/Telegram with acknowledgement timeout) for a one-person team |
| Confluence post-mortem store | markdown post-mortems in the repo or the Obsidian vault, action items as GitHub issues with a reliability label |

## Knowledge-check facts

1. Same customer input, production approved a refund but replay asks for more information. Correct: the run is nondeterministic, likely because a model version or temperature differs between production and replay. Why: the inputs are stated as identical, and treating replay output as the truth to swap into production misreads what replay is for.
2. 12 percent of checkouts fail, errors start 47 ms into the order-validation tool call, and that service was redeployed 15 minutes before onset. Correct: test the tool-failure hypothesis first. Why: timing and the trace location both point at the tool; nothing indicates a model update or routing change.
3. Post-mortem shows three engineers paged at once, each chasing the same symptom with conflicting fixes, adding 90 minutes. Correct: adopt incident command with a named Incident Commander coordinating all threads and decisions. Why: one engineer only removes needed expertise, and a 30-minute delay before paging slows response without fixing coordination.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-debug-production-multi-agent-incidents-azure/ · https://learn.microsoft.com/en-us/training/modules/aaai-debug-production-multi-agent-incidents-azure/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-debug-production-multi-agent-incidents-azure/2-implement-agent-replay-production-debug/ · https://learn.microsoft.com/en-us/training/modules/aaai-debug-production-multi-agent-incidents-azure/3-design-root-cause-analysis-agent-failures/ · https://learn.microsoft.com/en-us/training/modules/aaai-debug-production-multi-agent-incidents-azure/4-configure-automated-detection-remediation/ · https://learn.microsoft.com/en-us/training/modules/aaai-debug-production-multi-agent-incidents-azure/5-establish-incident-response-postmortem-processes/ · https://learn.microsoft.com/en-us/training/modules/aaai-debug-production-multi-agent-incidents-azure/6-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-debug-production-multi-agent-incidents-azure/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
