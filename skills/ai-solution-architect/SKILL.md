---
name: ai-solution-architect
description: Playbook for the AI solution architect role, based on the Microsoft Learn path "Architect AI solutions for business productivity" (11 modules) and rewritten for Trinity, an AI automation agency selling agents to small and mid-size businesses (roofing, real estate, food) built mostly on Claude and local models. Use when scoping, pricing, designing or governing an AI or agent solution for a business client, writing an AI strategy or roadmap, estimating ROI and TCO, deciding build vs buy vs extend, running client discovery, checking requirements and data readiness, choosing agent type, channels, tools and MCP connectors, orchestrating prebuilt agents in tools the client already pays for, planning monitoring, testing, evals and ALM, or writing a responsible AI, security, governance and compliance plan (GDPR, NZ Privacy Act). Maps Microsoft pieces (Dynamics 365, Copilot Studio, Azure AI Foundry, Purview, Entra, Power Platform, Dataverse) to generic equivalents. Not for coding the agent itself (use the Claude API or Agent SDK skills) or for GitHub Copilot tooling (use github-copilot-dev).
---

# AI solution architect playbook

The architect turns a business goal into an AI solution that is worth the money, safe, and can be run after launch. Five jobs: set the vision and roadmap, make the data ready, design the integration, keep it responsible, and track the numbers. Flow: goal, strategy, design, build, monitor and improve.

Use this skill to run a client engagement end to end, or to pull one artifact (discovery notes, ROI sheet, agent design card, test plan, governance checklist). Start from one measurable outcome per client. Never put invented numbers, testimonials or results in a proposal; use the client's real baseline or mark figures as assumptions.

## Microsoft to generic map

| Microsoft piece | Trinity equivalent |
|---|---|
| Dynamics 365 Sales, Customer Service, Finance, Supply Chain | the client's CRM or ERP: HubSpot, Pipedrive, Xero, Shopify, booking tool, spreadsheets |
| Copilot Studio (topics, agent flows, prompt actions) | Claude Agent SDK agents, Claude Code subagents and skills, n8n workflows, prompt templates |
| Azure AI Foundry, model router, custom models | Claude API (Haiku, Sonnet, Opus) plus local models in Ollama, a routing function |
| Microsoft 365 Copilot, Teams, SharePoint agents | WhatsApp, Slack, email or Google Workspace bots, web chat |
| Power Platform, Power Automate, AI Builder | n8n or Zapier-style flows |
| Dataverse, Fabric, semantic index | Postgres or Supabase with pgvector |
| Purview | data classification sheet, DLP rules, retention and purge jobs |
| Entra ID | the client's identity provider, SSO, OAuth scopes, least-privilege keys |
| Application Insights, Copilot Studio analytics | run log table in Postgres, Langfuse or OpenTelemetry, Umami |
| Power Platform pipelines, solutions | git, GitHub Actions, dev, test and prod environments |
| Defender for AI, Prompt Shields | input and output filters, tool allowlists, prompt-injection tests |
| MCP | MCP (same standard) |

## Engagement workflow
1. Discovery: run the checklist below; pick the one process that hurts most and its success number.
2. Data readiness: score each knowledge source; if under the bar, sell data clean-up as phase 0.
3. Strategy and roadmap: use built-in features first, then low-code flows, then custom agents. One agent per process until a security or team boundary needs more.
4. ROI and TCO: fill the worksheet with low, base, high cases; decide build, buy or extend.
5. Design: write an agent design card per agent (type, trigger, channel, knowledge, tools, autonomy, human checkpoints, fallback, metrics).
6. Build with ALM from day one: versioned prompts, tools, knowledge and model ids; dev, test, prod.
7. Test: golden set, edge and adversarial cases, prompt injection, end-to-end process runs, client UAT, numeric thresholds written first.
8. Pilot 4 to 8 weeks with named client champion; then monitor, tune and report monthly.
9. Governance throughout: checklist below, reviewed at each release.

## Client discovery checklist (short form; full in references/02)
- Business: what they sell, to whom, region, staff count.
- Pain: the single process to fix first; current baseline and how it is measured; the number that proves success in 90 days.
- Process walk: trigger, people, tools, handoffs, waits, weekly volume, seasonal peaks.
- Never automate: prices, legal promises, refunds, safety or allergen advice without a person.
- Channels: phone, WhatsApp, email, web form, Instagram DM, marketplaces.
- Systems: CRM or ERP, calendar, email, files; API access, plan tier, who has admin.
- Knowledge: where price lists, specs, policies, FAQs, listings, menus live; owner of each.
- Data risk: personal or sensitive data, applicable law, residency wishes, consent today.
- People: daily users, tech comfort, languages, internal champion, sign-off person.
- Budget and timing: setup range, monthly run cost, who pays API usage, decision date, pilot appetite.

## Data readiness checklist (score 0, 1, 2 each; under 10 of 16 means fix data first)
- Accuracy, checked by the owner against the real source.
- Relevance, only what the job needs.
- Timeliness, known update date and refresh schedule.
- Cleanliness, one version, no duplicates, readable text.
- Availability, reachable by API or export, indexable.
- Access, per-role permissions; agent account has only needed scopes; retrieval respects the user's rights.
- Ownership, a named owner per source.
- PII, identified, minimized, masked, lawful basis known, kept out of logs and out of endpoints that train on data.

## ROI and TCO worksheet outline (full in references/04)
1. Header: client, process, baseline period, owner, assumptions version.
2. Baseline: volume, minutes per item, loaded hourly rate, error rate and cost, lost leads or orders and their value.
3. One-time: discovery, data clean-up, build and integration, eval set, training, setup fee.
4. Monthly: tokens by model tier, hosting, maintenance, monitoring and evals, human review time, subscriptions, retainer.
5. Benefits: hours saved times rate; revenue lift (extra leads answered times conversion times job value times margin); errors avoided times cost per error.
6. Results: net monthly benefit, payback months (one-time cost divided by net monthly benefit), year-one ROI, 3-year TCO with a price-change allowance.
7. Sensitivity: low, base, high for adoption, minutes saved, conversion lift, token cost.
8. Decision: pilot length, success criteria, go or no-go date.

## Build vs buy vs extend
- The client's current tool already does it well enough: switch it on and configure (buy).
- Tool covers most of it but lacks their knowledge or a connection: extend with knowledge base, prompts, n8n or MCP connector.
- Process is specific, spans several systems, or is a selling point: build a custom agent.
- Data, legal or residency rules no vendor meets: build, with local models for sensitive steps.
- A few items per week: do not build; give a prompt template or a simple flow.
- Pick the shortest payback the client can maintain; count our maintenance in TCO; keep prompts, knowledge and logs in client-owned storage to avoid lock-in.
- Model routing: local model for classify and extract and private data, Haiku for volume, Sonnet as default, Opus for costly-error reasoning; fallback and per-run cost logging. Check current model ids and prices before quoting.

## Agent design essentials (references/05 to 07)
- Pick the type by trigger: prompt-response (user message), task (a request to do something), autonomous (event or schedule). Anything that reaches customers or touches money gets a human approval step at first.
- Write the client's glossary into prompts and CRM fields before building.
- Fixed menus for set paths; generative answers only when grounded, with citations. Fallback admits it did not understand, offers options, hands off to a person and logs the phrase.
- Grounding pipeline: ingest, clean, chunk by meaning, hybrid search, cite, refresh on schedule, test with real queries.
- Extension ladder: better prompt, then retrieval, then tools, then a small local model, fine-tuning last.
- MCP: one server per client system, read-only first, write tools behind approval, every decision logged.
- Computer use or Playwright only where no API exists, with step checks, retry limits and a manual fallback.
- Pilot KPI starters: weekly active users near 30% of target group, about 70% of first drafts accepted, about 25% time saved, at most about 1 policy violation per 1,000 runs, cost per outcome near baseline.

## Readiness checklist before go-live
- Success criteria and baseline agreed in writing; client champion and accountable owner named (RACI).
- Data readiness score at or above the bar; refresh jobs running.
- Agent design card signed off; human checkpoints and escalation path tested.
- Test thresholds met on the golden set; injection and refusal cases pass; end-to-end run across CRM, calendar and messaging passes; client UAT done.
- Monitoring live: run log, error, cost and handoff alerts, daily, weekly and monthly review owners.
- ALM ready: versions tagged, one-command rollback, kill switch, budget cap.
- Users trained on what the agent does and never does; customers told they are talking to an AI.
- Governance checklist completed.

## Governance checklist (full in references/11)
- Ownership: named owner per agent, maker vs publisher vs admin roles separated, change approval for risky releases.
- Identity and access: one identity per agent per environment, least privilege, secrets in a vault, no shared keys.
- Data: classification, minimization, residency choice, retention and purge, no client data to providers that train on it.
- Prompt manipulation: input and output filters, tool allowlist, fetched content treated as data, red-team and injection tests, kill switch.
- Human oversight: approvals for money, legal, safety and allergen actions; advisory mode available.
- Audit trail: append-only, tied to identity, metadata over content, correlation id and model version on each event.
- Responsible AI review against the six principles (fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability), repeated, not once.
- Incident response: who is called, how to disable, breach notice duties under GDPR or NZ Privacy Act 2020.
- Vendor and model terms: data use, training opt-out, region, retention; recheck at each renewal. Not legal advice; confirm with the client's adviser.

## Monitoring, testing and ALM in one breath (references/08 to 10)
- Monitor five layers: health, performance, quality, usage, risk. Best single metric: tasks completed without a human. Watch drift and cost per completed task.
- Triage feedback into accuracy, knowledge, performance, UX, integration, governance; fix knowledge first, then instructions, then tools, then model.
- Version everything that changes behaviour (data, prompts, knowledge, connectors, model ids, guardrails). Never edit in prod. Re-run frozen golden sets on every change and model swap; canary, then full rollout.

## Reference files
- references/01-architect-role.md: role, responsibilities, responsible AI principles, prebuilt first.
- references/02-requirements-and-data.md: where agents help, grounding quality, RAG pipeline, full discovery and data readiness checklists.
- references/03-ai-strategy.md: adoption phases, multi-agent patterns, rules and constraints, knowledge sources, prompt library, SLMs, roles, regulation, CoE, strategy and roadmap template.
- references/04-cost-benefit-roi-tco.md: benefit types, TCO drivers, ROI method, worksheet, build vs buy rules, model routing.
- references/05-designing-agents.md: agent types, CRM customization, channels, topics and fallback, grounding, NLP vs generative, agent flows, success criteria, agent design card.
- references/06-extensibility-mcp-custom-models.md: custom models, extension layers, MCP, computer use, reasoning and voice, instruction template.
- references/07-prebuilt-agents-orchestration.md: built-in AI in existing tools, experience models, agent as product, RACI, pilot KPIs, knowledge source hygiene.
- references/08-monitor-and-tune.md: monitoring layers, routine, backlog triage, tuning loop, metrics per agent.
- references/09-testing.md: testing probabilistic systems, thresholds, prompt validation, cross-system scenarios, AI-generated test cases, test plan outline.
- references/10-alm.md: versioning, environments, promotion gates, golden sets, rollback, ALM plan outline.
- references/11-responsible-ai-security-governance.md: security design, governance model, model security, prompt manipulation, residency, access, audit, full governance checklist.

Sources: https://learn.microsoft.com/en-us/training/paths/architect-agentic-ai-business-solutions/ , https://learn.microsoft.com/en-us/training/modules/introduction-agentic-ai-business-solution-architecture/ , https://learn.microsoft.com/en-us/training/modules/analyze-requirements-ai-powered-business-solutions/ , https://learn.microsoft.com/en-us/training/modules/design-overall-ai-strategy-business-solutions/ , https://learn.microsoft.com/en-us/training/modules/evaluate-costs-benefits-ai-powered-business-solution/ , https://learn.microsoft.com/en-us/training/modules/design-ai-agents-business-solutions/ , https://learn.microsoft.com/en-us/training/modules/design-extensibility-ai-solutions/ , https://learn.microsoft.com/en-us/training/modules/orchestrate-configuration-prebuilt-agents-apps/ , https://learn.microsoft.com/en-us/training/modules/analyze-monitor-tune-ai-powered-business-solutions/ , https://learn.microsoft.com/en-us/training/modules/manage-testing-ai-powered-business-solutions/ , https://learn.microsoft.com/en-us/training/modules/design-alm-process-ai-powered-business-solutions/ , https://learn.microsoft.com/en-us/training/modules/design-responsible-ai-security-governance-risk-management-compliance/

These notes summarize Microsoft Learn content as of December 2026.
