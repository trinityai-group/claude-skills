# 10 · Enterprise tool ecosystems with MCP

What this module is about: moving from consuming MCP tools to building production MCP servers: hosting and auth choices, versioned endpoints, structured logging, error classes with retry and circuit breakers, graceful fallbacks, health- and latency-based routing across instances, and governance of versions, dependencies and deprecation.

Case: a health provider's clinical agents sharing tools (drug interaction lookup, lab reference values, guideline retrieval, appointment scheduling) behind MCP servers with a 500 ms P95 target, managed identity, circuit-breaker fallback and a semver policy.

## 1. Production MCP server architecture

| Decision | Drives | Course example |
|---|---|---|
| Hosting | latency, cost, scaling | serverless containers for variable load, existing web app for low friction, functions for event-driven tools |
| Authentication | compliance, audit | managed identity internally, API keys for partners |
| Versioning | breaking changes, rollback | semver on the whole server |
| Observability | debugging, SLA | correlation ids linking agent spans to tool spans |

- Serverless containers scale with load (morning rounds spike) but scale-to-zero means cold starts that break a latency SLA: keep **at least one warm replica** in production.
- Function hosting fits stateless tools with per-call pricing; use a premium or flex plan for interactive agents to avoid cold starts. Kubernetes only if you already run a cluster or need GPUs, a mesh or fine autoscaling. Adding an MCP endpoint to an existing web app is the lowest-friction path.
- **Auth at the platform edge**, not in tool code: the host validates bearer token issuer, audience and signature before the request reaches the handler, so tool functions only see authorised calls.
- Auth patterns: workload identity for own resources; API keys for partners (in a vault, rotated quarterly, course caches the key for 4 hours); OAuth client credentials when the provider runs its own auth server (MCP server is the OAuth client); **OAuth identity passthrough** when downstream access must follow the individual user (first call yields a consent link, token stored and reused), giving per-user least privilege and per-user audit that a shared service identity cannot.
- **Version the whole server, not single tools**: URL prefix per version (/v1, /v2), breaking versions deployed alongside the old one, agents opt in on their own release cycle. Course: a flat severity string becoming a nested object is breaking, so v2 ships and v1 stays six months.
- Backward compatibility: extend with new optional parameters (two-drug check gains an optional additional_drugs list) instead of changing required ones.
- Structured JSON log per invocation: tool name, params with personal data scrubbed, duration, status, error type, caller agent id, correlation id. Feeds P50/P95/P99 dashboards per tool and end-to-end traces from agent decision to downstream API.
- Ecosystem extras: an API catalog makes MCP servers discoverable with version, auth scheme and lifecycle; a gateway in front applies rate limits, IP filters, token checks and per-partner quotas and can expose plain REST APIs as MCP; low-code connectors can replace a server whose only job is reading or writing one SaaS list (less control over errors and latency).

| Use MCP when | Use a direct function call when |
|---|---|
| 2+ agents share the tool | only one agent ever calls it |
| tools are discovered across teams | one-off integration |
| tool and agent release separately | they always deploy together |
| audit, rate limits or approval needed | no governance gate |
| 5+ external systems | one well-defined API |

- Course: drug lookups and formulary used by five agents get MCP; a one-agent ETL step stays a direct call.

## 2. Error classes, retry with backoff and jitter

| Error type | Handling | Example |
|---|---|---|
| Transient (timeouts, 429, 500, 502, 503, 504) | retry with exponential backoff plus jitter | network timeout on a drug lookup |
| Permanent (400, invalid code) | return a structured error immediately, never retry | unknown medication code |
| Degraded (slow but correct) | proceed, log a warning, investigate | 800 ms instead of 500 ms |

- Backoff: base 1 s, doubling (1, 2, 4 s ...), capped (course caps 10 to 30 s). **Jitter** adds a random offset (course 0 to 1000 ms) so many agents hitting the same 503 do not retry in lockstep and stampede a recovering service (thundering herd).
- Max attempts by urgency: course gives 5 attempts over 31 s (1+2+4+8+16) for safety-critical drug checks, 3 attempts over 7 s for scheduling. **The agent's own timeout must exceed the total retry window** or it cancels retries midway.
- Retrying a permanent error just burns compute and delays the useful error message for the agent.

## 3. Circuit breakers and graceful fallback

- Retry handles short blips; a **circuit breaker** handles sustained failure by failing fast instead of making every caller wait through timeouts.
- States: Closed (normal), Open (reject immediately with a structured error, no network call), Half-Open (after a recovery timeout, let test calls through; enough successes close it, any failure reopens it).
- Course thresholds: open after 5 consecutive failures or more than 30 percent errors within 60 s; recovery timeout 30 s; 2 half-open successes to close.
- **Structured fallback, not a generic error**: status unavailable, reason (circuit open), a safe next step (consult pharmacist), retry_after_seconds. The agent then tells the user automated checking is down and routes to manual review. It must never imply "no interaction found" (unsafe) nor flatly refuse (bad UX).
- Health endpoint per server: checks downstream API, credentials and breaker state, reports healthy, degraded or unhealthy. Monitoring polls about every 30 s, can open breakers pre-emptively, alerts and scales after 3 failed checks.
- Long outages: the module's reflection point is that a 10-minute partition keeps cycling Open and Half-Open; lengthen recovery timeouts progressively and lean on the fallback path rather than probing every 30 s.

| Situation | Tool |
|---|---|
| occasional transient errors, rate under control | retry with backoff and jitter |
| error rate climbing or dependency clearly down | breaker opens, fail fast |
| breaker open or retries exhausted | structured fallback to a safe manual path |

## 4. Tool selection and routing

- A **tool registry** maps a tool name to live instances: endpoint, semver, health status, rolling P50 and P95 over about 5 minutes. Agents resolve names at runtime instead of hardcoding URLs, enabling zero-downtime replacement.
- Course refresh rates: health polled every 30 s, latency metrics pushed every 60 s.

| Strategy | Decides by | Use |
|---|---|---|
| Latency-based | lowest recent P95 among healthy or degraded instances | minimise agent wait |
| Capability-based | minimum version that supports the requested feature, then latency | new optional params only on v1.1+ instances |
| Weighted | configured traffic percentages | canary rollouts |

- Always filter unhealthy instances before ranking by latency; a fast instance with 50 percent errors is not a candidate. Course: P95s of 450, 380 and 520 ms pick the 380 ms one.
- Canary course plan: 5 percent for 24 h, then 25, 50, 100 over about a week. Proceed after about 1,000 canary calls if error rate is no more than 5 percent higher and latency no more than 10 percent higher than stable; otherwise drop the canary to 0 at once.
- Hourly auto-rebalancing from metrics (course: 420 vs 350 ms P95 over 4 h shifts weights 50/50 to 30/70). Log every routing decision with strategy, endpoint and the deciding value.
- **Cached routing table**: if the registry itself is down (maintenance), each router keeps the last good table with a TTL (course: 5 minutes) and uses it when live lookups fail, so agents keep working without hardcoded endpoints or a pause.

## 5. Dependency governance and semantic versioning

| Lifecycle | Registry state | Agent sees |
|---|---|---|
| Active | active | normal results |
| Deprecated | deprecated with sunset date | results plus a deprecation warning field |
| Retired | retired | structured error with migration guide and replacement version |

- The registry becomes source of truth: versions with release date, lifecycle, deprecation and sunset dates, breaking-change list, minimum agent SDK, and a **dependency graph** of which agent (identity taken from its token) called which tool version, last seen within 7 days.

| Change | Bump |
|---|---|
| remove or rename a required param, change a param type | MAJOR |
| change response structure, remove a response field | MAJOR |
| add optional param, add response field | MINOR |
| fix logic without contract change | PATCH |

- Write the breaking-change policy down (course: param removal, type changes, field removal are breaking; new optional params, new fields, changed error text are not) so review debates end.
- **Registry compatibility check in CI before deploy**: read the tool version, query the registry for consuming agents and their declared ranges (e.g. caret 1.x), fail the pipeline if the new version falls outside any range. Course: 1.3.0 passes for 12 agents on 1.0 to 1.2; 2.0.0 is blocked with "would break 12 agents".
- Deprecation workflow: announce with a sunset window (course unit: 90 days), mark deprecated, warn on every call, weekly per-team report (calls this week, days left, migration link), after sunset return errors instead of results so remaining callers surface as incidents.

## Generic / Claude equivalent

| Azure piece | Use instead |
|---|---|
| Container Apps / Functions / App Service hosting | MCP servers built with the official Python or TypeScript SDK (or FastMCP) in Docker on the Netcup VPS via Coolify; keep one replica always running |
| Foundry Agent Service as MCP client | Claude Messages API MCP connector, Claude Agent SDK, or Claude Code with project .mcp.json |
| Entra built-in auth, managed identity | Caddy or Traefik forward auth (Authelia, Pomerium) validating JWT iss, aud, exp before the server; per-agent tokens |
| OAuth identity passthrough | MCP spec OAuth flow per user with tokens stored encrypted in Postgres; or delegated tokens from your own IdP (Keycloak, Authentik) |
| Key Vault for partner keys | SOPS + age, Infisical, Vault or OpenBao; quarterly rotation cron |
| API Management in front of MCP | LiteLLM proxy for model traffic, Caddy or Traefik for tool traffic with rate limits; Kong or APISIX if per-partner quotas are needed |
| API Center tool catalog | a registry table in Postgres (tool, version, endpoint, lifecycle, dependents) exposed read-only to agents; cache it in Redis with a TTL |
| tenacity retry, custom breaker | tenacity or backoff in Python, p-retry plus opossum or cockatiel in Node; pybreaker; breaker state in Redis if several replicas share it |
| Application Insights logs and percentiles | OpenTelemetry to Grafana Tempo and Loki, or Langfuse for agent traces; Prometheus histograms for P95 |
| Azure Monitor alerts and autoscale | Grafana alerting or Uptime Kuma on /health; Coolify restart or scale policies |
| GitHub Actions compatibility gate | same, with a script using node-semver or Python packaging.specifiers against the Postgres registry |
| Logic Apps connector tools | n8n or Activepieces workflow called as a plain tool when one agent only needs a SaaS read or write |

Own pseudo-sketch of the call path:
```
ep = router.pick(tool, min_ver) or cached_table.pick(tool); if breaker(ep).open: return fallback()
retry(call(ep), on={429,5xx,timeout}, backoff=1s*2^n + jitter, max=agent_timeout)
```

## Knowledge-check facts

1. 15 percent of drug lookups fail with transient timeouts. Correct: retry with exponential backoff and jitter while watching the failure-rate metric, opening the breaker only if it keeps rising. Why: opening the breaker immediately cuts off 85 percent good traffic, and propagating raw errors pushes infrastructure handling onto the agent.
2. Agents depend on tool v2.1 and v3.0 removes a parameter. Correct: run the CI compatibility check against the registry, notify owners of agents on 2.1, set a sunset date (the question says at least 30 days; the unit's own policy uses 90), and block v3.0 in production until consumers migrate or acknowledge. Why: "2.1 is still there" ignores routing and silent breakage, and docs-only announcements with no deadline never finish migrations.
3. The registry is down for 2 minutes. Correct: each router caches the last good routing table with a 5-minute TTL and uses it when live lookups fail. Why: hardcoded endpoints rot and bypass health routing; pausing all clinical agents for maintenance is an avoidable outage.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-build-enterprise-tool-ecosystems-mcp-azure/ · https://learn.microsoft.com/en-us/training/modules/aaai-build-enterprise-tool-ecosystems-mcp-azure/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-build-enterprise-tool-ecosystems-mcp-azure/2-design-production-mcp-server-architecture/ · https://learn.microsoft.com/en-us/training/modules/aaai-build-enterprise-tool-ecosystems-mcp-azure/3-build-mcp-servers-error-handle-fallback/ · https://learn.microsoft.com/en-us/training/modules/aaai-build-enterprise-tool-ecosystems-mcp-azure/4-implement-tool-selection-route-logic/ · https://learn.microsoft.com/en-us/training/modules/aaai-build-enterprise-tool-ecosystems-mcp-azure/5-govern-tool-dependencies-version/ · https://learn.microsoft.com/en-us/training/modules/aaai-build-enterprise-tool-ecosystems-mcp-azure/6-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-build-enterprise-tool-ecosystems-mcp-azure/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
