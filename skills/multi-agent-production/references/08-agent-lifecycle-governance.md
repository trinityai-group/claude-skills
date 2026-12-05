# Enterprise agent lifecycle governance

What this module covers: operating a multi-tenant agent platform over time, covering versioning and approvals, per-tenant quotas, cost chargeback, and clean retirement of agents and models.

Running example in the course: 8 agents on independent release cadences (security weekly, quality monthly, architecture quarterly) serving 20+ enterprise tenants.

## 1. The four lifecycle risks (intro)

- An unapproved prompt change reaches every tenant at once.
- One tenant's batch job eats shared quota and times out everyone else.
- Nobody can say what each team's agent usage costs.
- Retired versions keep running forgotten, costing money and accumulating debt.

## 2. Versioning and approval workflows

**What an agent version is.** Four parts that change at different speeds and through different processes:

| Part | Classic software | Agent system |
|---|---|---|
| Logic | commits | orchestrator plus agent code (normal CI/CD) |
| Runtime dep | packages | model deployment and version (config, not source control) |
| Config | config files | system prompt plus tool schemas |
| Quality bar | test results | eval benchmark scores |

- Changing any one part means a new agent version, and it must be tested, approved and rolled out.
- A model swap alters tone, latency and token use even with an identical prompt.
- One word in a prompt ("potential" vs "confirmed" issues) can trade recall for precision.

**Version manifest** (YAML in git next to the agent; single source of truth):
- agent id, semver, status;
- model block: name, pinned version, API version, temperature, max tokens, endpoint;
- prompt: version label, content hash, file path;
- tools: name, version, endpoint, auth method;
- eval baseline the next version must meet or beat (course example: precision 0.95, recall 0.88, F1 0.91, FP rate 0.05, named benchmark set and date);
- approval: approver, date, reason, needs-customer-approval flag;
- dependencies: minimum orchestrator and sibling agent versions.

Diffing two manifests answers "what changed?" without guessing. Rolling back means redeploying the previous manifest.

**Tiered approval gates**
- Automated (every version): unit tests for tool integrations, contract tests on output schema vs orchestrator, evals at or above the previous baseline, security scan (no leaked secrets, no vulnerable deps). Any failure rejects the build. Low-risk changes (dep bumps, tiny tuning such as temperature 0.3 to 0.28) auto-approve to staging.
- Manual: model version change, prompt rewrite touching more than 20% of the text, new tool, or any lowered eval baseline. Approver is the product owner or the Responsible AI officer, reviewing the manifest plus old vs new eval comparison.
- Customer: tenants with contractual approval rights. The version ships to internal tenants, sits as "pending customer approval" for those tenants, and customer success sends the manifest and eval diff.

**Rollout rings by tenant tier**
- Tier 1 aggressive (internal and early adopters): within hours of approval.
- Tier 2 standard: after 7 days stable in Tier 1; problems mean hold, fix in the next version, retry.
- Tier 3 conservative (regulated): after 30 days stable across Tiers 1 and 2.
- Eligibility is computed by automation from the tenant's tier; nobody gets a version earlier than their tier allows.

**Version pinning**
- Tenant may freeze on a supported (not retiring) version, maximum 90 days, with a business reason, approved by customer success.
- When the pin ends, the tenant jumps to the current version for its tier, skipping intermediates.
- Critical CVE overrides the pin: forced upgrade to a patched version within 24 hours, with notice and CVE details.

**EU AI Act hook.** High-risk uses (hiring, credit, clinical support) need a technical file; a material change (performance, purpose, risk profile) triggers reassessment. Make the manifest that file: add fields for risk classification, a material-change flag and a link to conformity docs, and treat the manual gate as the reassessment trigger.

## 3. Usage quotas and rate limiting

**Quota storm.**
- Shared deployment (course: 240k TPM); normal reviews cost 2k to 5k tokens.
- One tenant batches a repo (200 files, ~500k tokens) as 50 concurrent calls, pushing 50k+ TPM for minutes.
- Everyone gets 429s, retries amplify load, the batch half-fails, and there are 3 to 5 minutes of global degradation.
- Multi-agent makes it worse: each submission hits the model once per agent (4+ calls).

**Three quota layers**
1. Model deployment: separate pools by workload (course: prod 200k TPM, batch 40k TPM, internal 20k TPM). Batch routes to its own pool, so exhausting it cannot hurt interactive traffic.
2. Per-agent gateway limit, global across tenants (course: security agent 1,000 RPM, entry preprocessor 2,000 RPM). Protects an agent from an orchestrator bug such as an infinite loop.
3. Per-tenant caps by plan:

| Plan | Requests/hour | Token cap | Gateway TPM in policy example |
|---|---|---|---|
| Premium | 500 | 2M | 60k |
| Standard | 200 | 750k | 25k |
| Developer | 50 | 100k | 5k |

(The prose calls the token caps daily, while the gateway example applies them as a monthly quota; pick one period deliberately.)

**Count tokens, not requests.** One huge prompt can cost as much as hundreds of small calls, so request counters do not stop storms. The gateway policy keys a counter on tenant id (from a header the orchestrator injects), estimates prompt tokens before forwarding (rejecting oversize prompts early), and enforces two limits:
- per-minute token rate exceeded: HTTP 429 plus Retry-After (course: 60 s);
- periodic token quota exhausted: HTTP 403 until reset;
- remaining quota returned in a response header.

Counters are per tenant, so tenant A being throttled never affects tenant B.

**Priority reservation.** Reserve capacity share by tier (60% premium, 30% standard, 10% developer). Below saturation anyone can borrow the full pool; near the TPM ceiling, reservations kick in, developer traffic is throttled first and hardest, and premium last.

**Client behaviour on 429**
- Honour Retry-After, otherwise exponential backoff (base 2 s, doubling) with jitter (random 50 to 100% of the delay), maximum ~5 tries.
- Emit a telemetry event per throttle.
- After retries run out, return a structured error so the orchestrator can queue for later, tell the tenant to upgrade, or fall back to another deployment with headroom.
- Non-quota errors fail fast.

## 4. Cost allocation and chargeback

- Three cost types:
  - model tokens (input cheaper than output; big models cost more than mini ones);
  - compute (container vCPU-seconds and GB-seconds, including always-on baseline);
  - storage (blobs, vectors, search index, telemetry logs; small but growing).
- Meter at every cost point with tenant context:
  - read token usage from each model response and emit a counter tagged tenant, agent, model and operation;
  - time each invocation and emit vCPU-seconds (allocated vCPU times duration) tagged tenant, agent and instance;
  - tag stored objects with tenant metadata and partition vectors per tenant.
- Monthly job (on the 1st):
  1. pull actual billed totals per category from the cloud bill;
  2. pull per-tenant usage sums from metrics;
  3. allocate each category by usage share (40% of tokens means 40% of model cost);
  4. emit a per-tenant report (model, compute, storage, total).
- Shared baseline (orchestrator idling; course: typically 10 to 15% of compute) is spread across active tenants, not dumped on one. Storage can be split evenly or by operations.
- Team dashboard: monthly total with a 3-month trend, cost per review (unit economics), top 5 cost drivers, tokens per review with outliers, and auto-generated savings tips. Course examples:
  - route easy checks to a mini model;
  - move batch work off-peak;
  - semantic cache for repeated patterns (23% repeats in the example);
  - right-size containers (12% CPU use means halve the vCPU).
- Outcome: the conversation shifts from "the AI bill is big" to "team X's batch agent was 40% of model spend", which drives real optimisation (the course cites ~30% savings as plausible).

## 5. Retirement and deprecation

**Zombie agents** are superseded versions still running. They:
- keep burning compute, storage, dedicated quota and monitoring (course: 3 zombies in a year can reach 15 to 20% of infra cost);
- rot (end-of-life model, prompts with since-fixed bias, unpatched CVE deps);
- break consistency when mixed with newer agents (new fields or terms the old agent misreads).

**Model deprecation playbook**
- Watch provider retirement announcements and map them to manifests ("which agents use model X?").
- Judge effort: drop-in swap, or prompt rewrite plus re-eval because context, limits or behaviour differ.
- Set milestones at 90, 60 and 30 days before retirement.
- Open tickets with customer-facing agents first.
- Migrate through the normal path: new version, eval old vs new, gates, rollout rings.
- If migration is costly and usage is low or superseded, retire instead of migrating.

**Retirement checklist**
1. No active tenant pins on that version (wait for expiry or negotiate early migration).
2. Orchestrator has no references or legacy branches for it; tests pass without it.
3. Archive its outputs, traces and config per retention policy (e.g. 7-year customers go to long-term archive).
4. Disable, do not delete, its workload identity so old audit logs still resolve; delete it ~90 days later.
5. Update runbooks, docs and diagrams.

**Graceful deprecation endpoint**
- Pinned tenants still get served, with a deprecation warning, the migration endpoint and days left, and each use is logged to track migration.
- Everyone else gets HTTP 410 Gone with replacement endpoint, migration guide, breaking changes, support contact, and deprecation and deletion dates.
- Use the platform's stop or block control as soon as retirement is decided, to keep new workloads off it while the checklist runs.

**Who decides**
- Product proposes, with a replacement, timeline and justification. Triggers: replaced, model deprecated, or under 10 requests a month across all tenants.
- Customer success checks pins, usage and contractual version commitments.
- Security confirms the agent is not the only detector of an actively exploited issue (that defers retirement).
- Governance committee (RAI officer, engineering lead, product) decides: at least 90 days from announcement to deletion, risks acceptable, cost justifies the timing.
- Record a retirement block in the manifest: status, deprecated and deletion dates, replacement, reason, approver.

## Generic / Claude equivalent

| Azure piece in the course | Framework-agnostic / Claude-and-local equivalent |
|---|---|
| Foundry versioned agent configs | Manifest YAML per agent in git; prompts as files with a content hash; tag releases; config loaded at runtime from the manifest |
| Foundry model deployments and versions | Pinned, dated model ids (exact `claude-*` id, never a floating alias), or a pinned Ollama tag and digest for local models |
| Approval gates in CI/CD | GitHub Actions with eval job (promptfoo, Inspect or own pytest evals) plus GitHub Environments with required reviewers for high-risk diffs; a CODEOWNERS rule on `prompts/` and the manifests |
| Tenant rollout tiers and pins | Feature flags (Unleash, Flagsmith, GrowthBook, or a Postgres `tenant_config` table with tier, pinned_version, pin_until) |
| APIM llm-token-limit, per-agent RPM | LiteLLM proxy: virtual key per tenant with TPM/RPM limits and max budget; or a Redis token bucket keyed `tenant:{id}:tpm`; Nginx, Traefik or Kong rate limits for per-agent RPM |
| Separate deployments for prod, batch, internal | Separate API keys or workspaces per workload; send bulk work through the Anthropic Message Batches API; route batch to local Ollama models |
| Priority header and reserved share | Weighted queues (e.g. separate worker pools or Redis streams per tier) in front of the model; LiteLLM priority or router settings |
| Backoff on 429 | The Anthropic SDK already retries with backoff; add jitter, honour `retry-after`, and handle rate-limit and overloaded errors with a queue fallback |
| Azure Monitor custom metrics (OpenTelemetry) | OpenTelemetry metrics into Prometheus or Grafana; Langfuse records token usage and cost per trace, tagged with user/tenant and metadata |
| Cost Management totals and tags | Anthropic Console usage and cost reporting (or the Admin usage API) for billed totals; LiteLLM spend tracking per key; VPS cost split by container CPU share |
| Foundry Control Plane inventory, stop and block | An agent registry table (id, version, owner, last_used, monthly_cost, status) plus a dashboard; a gateway kill switch per agent version |
| Azure OpenAI model retirement notices | Anthropic model deprecation page and emails; keep a calendar mapping each pinned model id to its retirement date, with 90/60/30 day reminders |
| Managed identity disable-then-delete | Revoke the agent's API key or service token (keep the record for audit lookups), delete it after the retention window |

## Knowledge-check facts

1. A prompt change to focus the security agent on privacy compliance, affecting all 20 tenants. Answer: manual approval gate with sign-off from the Responsible AI officer and a customer's designated reviewer. Why: a prompt rewrite changes behaviour for every tenant, which is high risk, so automated evals alone are not enough, and prompt changes definitely need approval.
2. One tenant's Friday batch takes 80% of model quota and times others out. Answer: per-tenant rate limiting at the gateway keyed on tenant id, with a burst allowance that blocks only on sustained overuse. Why: global equal limits punish everyone, and buying more quota does not isolate the noisy tenant.
3. A model used by 3 agents across 15 tenants retires in 90 days; what comes first? Answer: identify which agent versions in which tenants use it, then set 60 and 30 day evaluation and migration milestones. Why: inventory before action; pushing untested upgrades breaks the approval flow, and pinning blocks the required migration.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-govern-enterprise-agent-lifecycle-azure/ , https://learn.microsoft.com/en-us/training/modules/aaai-govern-enterprise-agent-lifecycle-azure/1-introduction/ , https://learn.microsoft.com/en-us/training/modules/aaai-govern-enterprise-agent-lifecycle-azure/2-design-agent-version-approval-workflows/ , https://learn.microsoft.com/en-us/training/modules/aaai-govern-enterprise-agent-lifecycle-azure/3-implement-usage-quotas-rate-limiting/ , https://learn.microsoft.com/en-us/training/modules/aaai-govern-enterprise-agent-lifecycle-azure/4-design-cost-allocation-chargeback-models/ , https://learn.microsoft.com/en-us/training/modules/aaai-govern-enterprise-agent-lifecycle-azure/5-establish-agent-retirement-deprecation-processes/ , https://learn.microsoft.com/en-us/training/modules/aaai-govern-enterprise-agent-lifecycle-azure/6-knowledge-check/ , https://learn.microsoft.com/en-us/training/modules/aaai-govern-enterprise-agent-lifecycle-azure/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
