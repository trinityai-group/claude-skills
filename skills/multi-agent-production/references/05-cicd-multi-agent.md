# 05 · CI/CD for multi-agent systems

What this module is about: shipping updates to a set of interdependent agents without breaking the contracts between them, using dependency-ordered pipelines, behaviour-gated progressive rollout, separated environments and automatic (partial) rollback.

Case used throughout: an 8-agent code-review system (ingest, syntax, style, security, perf, docs, orchestrator, reporting) serving regulated enterprise tenants.

## 1. Why multi-agent CI/CD is different

| Concern | One agent | Many agents |
|---|---|---|
| Pipeline shape | straight line test, build, deploy | a dependency graph with ordered stages |
| Versioning | one tag | a matrix of versions that must be compatible |
| Integration tests | agent vs external services | agent vs the agents that call it or that it calls |
| Rollback | one component | coordinated, possibly several components |

Core insight: a new prompt or model can change outputs completely while uptime, latency and error rate look normal. Infra health checks are not enough; you need behavioural (eval) signals.

## 2. Dependency graph, contracts, ordering

- Model agents as a DAG. Edge "A depends on B" means A calls B's tools or parses B's output.
- Keep the graph in a machine-readable manifest in the repo (per agent: name plus the list it depends on). Generate the deploy workflow from it once the graph grows; do not hand-maintain job order.
- **Contract = tool input schema + response JSON shape.** On every PR touching agents: extract current schemas, diff against a committed baseline, walk the graph to find consumers of anything changed, fail the build on breaking changes.
- Compatibility rules:
  - Safe: adding an optional input parameter, adding a new tool.
  - Breaking: adding a *required* parameter, changing a required param's type, removing a tool or a field consumers read.
- **Consumer-driven contract tests** (Pact or plain schema asserts) call the provider's new version with sample input and assert the fields, types and allowed enum values the consumer relies on. They run before any deploy job; failure stops the pipeline.
- **Deploy order = graph order.** Providers first, consumers after; siblings with no edge between them deploy in parallel. In CI this is just job dependencies (one job waits for the jobs it needs).
- Exception: a consumer may go first only if it is proven backward compatible with the old provider.

## 3. Progressive delivery

| Strategy | Traffic | Rollback speed | Use for |
|---|---|---|---|
| Canary | small percent, then step up | moderate (hours) | validating behaviour at real scale |
| Blue-green | full switch at once | seconds | config changes, infra changes, urgent fixes |
| Feature flags | per tenant toggle | instant | gradual rollout of a behaviour by customer |

Canary numbers from the course:
- Start around 5 percent, watch about 24 h, then 25, 50, 100 over several days.
- A scheduled gate job (every 4 h during the canary) runs the eval set against the canary endpoint and compares to the stable baseline.
- Within 5 percent of baseline: add 20 points of traffic. Worse than that: automatic rollback and fail the job.
- Example domain gate: canary missing 15 percent more vulnerabilities than prod = fail.

Gate metrics: eval score, error or invalid-output rate, P95 latency, task success rate. Baseline = the stable version scored on the same representative eval set.

Blue-green: two full stacks, validate green completely, then flip the router (DNS, front door, reverse proxy). Costs double infra during the switch; gives the fastest way back.

Feature flags: deploy code everywhere, activate per tenant from runtime config. Lookup order: tenant override first, then global flag. Rollout path: internal tenant, then beta customers, then everyone, with no redeploy.

Layer them: blue-green in staging, canary in prod, flags for per-tenant exposure. Defence in depth for releases.

## 4. Environments

| Tier | Purpose | Data | Deploy cadence |
|---|---|---|---|
| Dev | fast iteration | synthetic | many per day |
| Staging | production parity | anonymised prod data | daily |
| Prod | customers | live | weekly or on trigger |

- Every resource name carries the env suffix (agents-dev, agents-staging, agents-prod) so you can't touch prod by accident.
- Env differences live in config namespaces, not in code: model choice, temperature, data connector (mock vs anonymised vs live). Agents read an ENVIRONMENT variable and load their namespace. Course example: cheap mini model in dev (about 97 percent cheaper), full model in staging and prod, lower temperature (0.3) above dev.
- Infra as code parameterised by env: CPU, memory, min and max replicas, model deployment. Course sizing: dev 1 to 2 replicas, staging 2 to 5, prod 5 to 20. Ingress internal only.
- **One secrets store per environment, never shared.** Prod agent identities can read only the prod vault; dev identities get nothing in prod. A dev compromise must not expose prod secrets.
- **Promotion gate** staging to prod: protected environment with required human reviewers. Reviewers check staging passed, eval metrics are fine, timing fits customer maintenance windows. Course reflection: also respect tenant version pins and data residency when sequencing promotion.
- Promotion only moves forward (DTAP rule: dev, test, acceptance, prod; staging = acceptance). Nothing promotes backward.
- Developer environment standards: dev container as the single definition of the toolchain; recommended editor extensions file; pinned CLI versions in CI (not runner defaults); lock files committed plus a bot proposing dependency bumps as PRs; repo AI-instruction files (AGENTS.md, CLAUDE.md, copilot instructions) treated as first-class SDLC artefacts.
- Well-Architected lens for hosting choices: reliability (multi-region, probes, circuit breakers, auto rollback), security (per-env RBAC, isolated vaults, OIDC CI auth, no stored creds), cost (small models in dev, scale to zero off-prod), ops excellence (IaC, approvals, naming), performance (warm pods, burst scaling, parallel agents).

## 5. Automated rollback

| Trigger | Detection | Threshold | Reaction time |
|---|---|---|---|
| Eval score drop | scheduled quality eval | more than 5 percent down | 4 to 6 h |
| Error rate spike | APM alert | more than 2x baseline | 5 min |
| Latency | metric alert on P95 | P95 above 150 percent of SLO | 10 min |
| Schema violations | output validation | more than 1 percent of responses | 15 min |

- Triggers must reflect behaviour, not just liveness. Use P95, not averages.
- Alert fires a webhook into CI (repository dispatch with agent name, env, trigger type). The rollback job runs **without manual approval**: find the previous stable revision, reactivate it, notify on-call, open an incident issue. Goal: MTTR from hours to minutes.
- **Partial rollback**: roll back only the regressed agent so healthy agents keep their progress, BUT walk the graph in reverse. If its consumers were updated in the same batch and are not compatible with its old version, roll them back too.
- Tag each deployment batch (release tag listing every agent version shipped together) so a rollback can restore the whole consistent set.
- Version skew rule: any mix of versions left running must still satisfy every contract. Mismatched pairs cause cascading failures.
- Blameless postmortem in the incident issue: what degraded (e.g. score 0.87 to 0.79), which signal fired, rolled-back and restored versions, root cause (e.g. new prompt lowered recall on low-severity findings), prevention (e.g. add those cases to the eval set).

## Generic / Claude equivalent

| Azure / GitHub piece | Framework-agnostic equivalent for a Mac + VPS setup |
|---|---|
| GitHub Actions jobs with needs | any CI with job dependencies: GitHub Actions, Gitea or Forgejo Actions, Woodpecker, Drone; or a Makefile or script doing a topological sort of the manifest |
| Foundry agent tool schemas | JSON Schema for each agent's tools and outputs (Pydantic or Zod models, MCP tool schemas) committed as the baseline |
| Pact contract tests | pytest or vitest asserting provider output against consumer schemas; jsonschema validation; Pact itself is framework-neutral |
| Container Apps revisions + traffic weights | Docker or Coolify on the VPS, two containers (stable, canary) behind Caddy, Traefik or nginx weighted upstreams |
| Traffic Manager / Front Door blue-green | reverse proxy upstream switch or DNS swap; keep the old container running until confident |
| App Configuration feature flags | a flags table in Postgres or SQLite, a YAML file, or Unleash / Flagsmith / GrowthBook self-hosted |
| Azure AI Evaluation SDK gate | your own eval harness (promptfoo, DeepEval, Inspect, or a pytest set with an LLM judge, Claude or a local model) producing a score JSON compared to baseline |
| Bicep env templates | docker-compose overrides per env, Coolify env sets, Terraform or Ansible with an env variable |
| Key Vault per environment | SOPS + age files per env, HashiCorp Vault or OpenBao paths per env, Infisical; separate keys per env |
| GitHub environment required reviewers | protected environments in your CI or a manual approval step; at minimum a tagged release only you can push |
| Azure Monitor alert to repository dispatch | Prometheus Alertmanager, Grafana or Uptime Kuma webhook to the CI API, or a cron script that checks metrics and runs the rollback script |
| Teams webhook + GitHub incident issue | Slack, Telegram or ntfy push plus an issue in Gitea or GitHub |
| Model tiers (mini in dev, full in prod) | Haiku or a local Ollama model in dev, Sonnet or Opus in staging and prod, set by env config |

## Knowledge-check facts

1. Analysis agent adds a new **required** output field that the orchestrator consumes. Correct: contract tests must prove the orchestrator can consume the new schema, and the analysis agent (provider) deploys before the orchestrator (consumer). Why: providers go first in graph order and a schema change is not automatically safe.
2. Canary at 10 percent, after 24 h eval scores are 8 percent below baseline. Correct: stop the canary and roll back to stable. Why: 8 percent exceeds the 5 percent gate; the gate is there to act, not to wait or push to 100 percent.
3. Only the security agent was rolled back; orchestrator and others stay new. What makes it safe: the old security agent version must still satisfy the contracts the current versions of the other agents expect. Why: partial rollback is fine when version skew stays contract-compatible; neither "always roll back all" nor "safe unless it is the orchestrator" is right.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-implement-cicd-multi-agent-systems-github-actions/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-cicd-multi-agent-systems-github-actions/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-cicd-multi-agent-systems-github-actions/2-design-multi-agent-deployment-pipelines/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-cicd-multi-agent-systems-github-actions/3-implement-progressive-deployment-strategies/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-cicd-multi-agent-systems-github-actions/4-configure-multi-environment-agent-strategies/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-cicd-multi-agent-systems-github-actions/5-automate-rollback-procedures/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-cicd-multi-agent-systems-github-actions/6-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-cicd-multi-agent-systems-github-actions/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
