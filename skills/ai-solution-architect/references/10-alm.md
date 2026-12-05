# Module 10 notes: Design an ALM process for AI-powered business solutions

## Why AI needs its own ALM
- Code is only part of the solution. Data, prompts, knowledge sources, connectors, model settings and guardrail policies all change behavior, so all of them must be versioned, promoted through environments and auditable.
- Core ideas across the module: environment separation, versioning and lineage, promotion gates with evidence, residency rules, clear roles, rollback.

## ALM for AI data
- Treat as versioned artifacts: training and fine-tuning sets, evaluation and golden sets, grounding knowledge (document libraries, tables, wikis), prompt assets, policies and guardrails, run telemetry and feedback.
- Separate data per environment (Dev, Test, Pre-Prod, Prod) with least privilege and no shared identities. Mutable experimental data in Dev; frozen promoted data in Prod.
- Phases and gates:
  - Plan and catalog: data contract (purpose, fields, retention, owner), sensitivity labels, catalog entry, KPIs and risk posture. Gate: contract approved, asset findable with owner.
  - Ingest and prepare: profile and fix quality, record lineage, stamp schema version and hash per snapshot, deterministic pipelines. Gate: quality and lineage report.
  - Develop and evaluate: never train on production knowledge; run accuracy, safety, robustness and cost evals on golden sets; keep model and data cards. Gate: thresholds met, risks addressed.
  - Stage and approve: privacy, security and compliance review; canary run with masked prod-like data (small slice first); freeze the gold set. Gate: change board approval, runbook and rollback ready.
  - Deploy and serve: promote gold corpora and refresh indexes, enforce region settings and connector allow and deny lists, publish the release in the catalog.
  - Operate and monitor: latency, cost per task, success, safety events, access denials; drift versus baseline triggers safeguards (circuit breaker, human review); scheduled re-evaluation.
  - Evolve and retire: refresh on new gold sets and retest; delete expired snapshots and transcripts per retention; keep audit trails.
- Residency rule of thumb: keep processing in-region by default; allow cross-region overflow only with explicit approval for that workload tier, otherwise block or delay the feature.
- RACI sample: data owner owns labels and retention, AI architect owns contracts, evaluation thresholds and deployment, security owns residency config with the platform admin, platform admin and product owner run deployment and drift response.
- Drift response: baseline per release (p95 latency, success percent, cost per task, safety flags); beyond threshold open an incident, route to the data owner, pause affected actions; nightly or weekly golden-set reruns stored for audit.
- Go or no-go list: contract approved, labels and DLP applied, connectors approved, immutable versioned snapshot, eval thresholds met, residency decision recorded, dashboards and budgets and alerts and rollback proven in Pre-Prod. Retirement list: notify consumers, archive or delete snapshots, revoke access, keep lineage.

## ALM for low-code agents, connectors and actions
- At least Dev, Test and Prod. No direct edits in Prod. Role-based access per tier. Only packaged (managed) releases in Test and Prod; unpacked editing only in Dev.
- Agents: scope and behaviors and knowledge added in Dev; reasoning, grounding, triggers and regression checked in Test; packaged deploy, monitoring, planned versions and change history in Prod.
- Connectors: built only in Dev, auth flow validated, DLP applied in Test, security approval, then published to Prod with versions and rollback.
- Actions: design inputs and outputs, build, validate order and error handling, promote, monitor success rate.
- Export solution packages to source control, track config changes, regular release cadence, an emergency patch path, rollback plan and user change communication.
- Gate checklist: DLP applied, knowledge sources verified, residency confirmed, risk and safety review passed, monitoring on.

## ALM for code-first agents (Foundry)
- Govern: orchestration logic, prompts and rules, action handlers, grounding config, permission mappings, connectors, safety policies.
- Each agent is a versioned bundle; production releases are immutable; changelog for every version; only bundles move between environments.
- Gate Dev to Test: core behavior works, first safety checks, data source mappings, connector config, prompt or code review.
- Gate Test to Prod: regression done, data access and policy sign-off, performance and cost check, human review of reasoning, documented version, dependencies and risks.
- Controls: residency, approved sources only, RBAC, prod secrets kept apart from dev, policies on outbound calls, secure identity for actions.
- Deploy via packaging and pipelines, config as code, automated deploys, rollback procedure, release calendar and change freezes.

## ALM for custom models
- Stages: plan (use case, success criteria, limits, failure paths), data prep (contracts, curated and golden sets, versioned pipelines), develop (fine-tune or bring your own model, record hyperparameters and data versions), evaluate (accuracy, cost, latency, safety; publish a model card), deploy (registry with version lock, access control, encryption, audit logs), monitor (drift, retrain triggers), retire (decommission, archive, document the successor).
- Gate 1: data quality, safety and bias tests, documentation. Gate 2: beats baseline, cost and latency acceptable, security and compliance sign-off, rollback plan.

## ALM inside business apps (ERP, CRM, service)
- Govern predictions, copilot prompts, feature pipelines, knowledge sources, automations and integrations.
- Use environment variables for endpoints, model names and connection strings. Use synthetic or anonymized data in Test.
- Prompts must use the business vocabulary of the app (vendor, ledger, work order, case) and be scenario tested.
- Extra guardrails for high-impact actions (posting journals, approving purchase orders).
- CRM and service flow: define use case and data limits, prepare knowledge, build prompts and behaviors, package with semantic versions, validate multi-turn and safety with anonymized real cases, stage in Pre-Prod, deploy through a pipeline (Azure DevOps or GitHub Actions), monitor and retune.
- Audit: track prompt versions, decision logs and mapping changes; send high-risk releases through a change board.

## For Trinity (SMB agent agency)
- Power Platform solutions and pipelines map to: one git repo per client agent, prompts and tool definitions as files, GitHub Actions to run the eval set and deploy, and three environments (dev on the Mac, staging on the VPS with a test number or test CRM, prod).
- Foundry agent versions map to tagged git releases plus a `VERSION` and `CHANGELOG.md`; the version string is logged with every conversation event.
- Purview labels and data contracts map to a one-page data sheet per client: sources, owner, what is personal data, retention, where it is stored.
- Model registry maps to pinning exact model IDs (Claude model ID, Ollama model tag and digest) in config; never use a floating "latest" alias in prod.
- Change board maps to Rafael plus the client owner approving any change that touches prices, bookings, payments or customer messages.
- Small clients rarely need Pre-Prod; staging plus a short canary (one staff member or 10 percent of traffic) is enough.

## ALM plan outline
1. Inventory of versioned assets: system prompt and instructions, tool and API definitions, knowledge files and their index, eval golden set, guardrail rules, model IDs and parameters, environment config.
2. Versioning: everything in git; semantic versions for the agent; knowledge snapshots with date and hash; model ID pinned per release; secrets in a vault or env vars, never in the repo.
3. Environments: dev (local, fake data), staging (VPS, test accounts, anonymized or synthetic records), prod. No editing prompts directly in prod.
4. Release gates: eval set passes thresholds; prompt-injection and safety cases pass; tool tests pass; cost per conversation within budget; client sign-off for behavior changes; monitoring and alerts on.
5. Deployment: CI deploys a tagged release; canary first; announce changes to client staff.
6. Rollback: previous tag redeployable in one command; previous knowledge snapshot kept; a kill switch that routes all traffic to a human or a fallback message.
7. Model change procedure: new model or version runs the full golden set side by side; compare quality, latency and cost; switch only if equal or better.
8. Monitoring hooks: version logged on every event; drift checks weekly against the golden set.
9. Retirement: export what the client needs, delete data per retention, revoke keys and webhooks, keep the change log.

Sources: https://learn.microsoft.com/en-us/training/modules/design-alm-process-ai-powered-business-solutions/ (units 1-introduction, 2-design-alm-process-data-used-ai-models-agents, 3-design-alm-process-copilot-studio-agents-connectors-actions, 4-design-alm-process-microsoft-foundry-agents, 5-design-alm-process-custom-ai-models, 6-design-alm-process-ai-dynamics-365-apps-finance-supply-chain, 7-design-alm-process-ai-dynamics-365-apps-customer-experience-service, 8-knowledge-check, 9-summary)

These notes summarize Microsoft Learn content as of December 2026.
