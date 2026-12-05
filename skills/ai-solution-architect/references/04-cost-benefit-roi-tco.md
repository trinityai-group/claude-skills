# Module 4 notes: Evaluate costs and benefits of an AI-powered business solution

## Why ROI work matters
- AI projects fail on overstated productivity, understated running costs, no measurement plan, and value nobody can explain to leadership.
- A good ROI case is measurable, repeatable, tied to outcomes, and based on real usage data.
- ROI answers "is it worth it"; TCO answers "what does it really cost over its life". Keep them separate.

## Benefit categories
- Productivity: time saved per task, less manual entry, faster resolution, automated summaries or classification.
- Cost savings: fewer labor hours, lower overhead, fewer tickets, less manual review.
- Revenue: better conversion, faster lead qualification, retention, upsell and cross-sell.
- Risk reduction: fewer compliance breaches and errors, more consistent data.
- Strategic: new models, better customer experience, differentiation.
- Summary groups these as hard financial value, soft strategic value, and early time-based signals (cycle time).

## TCO cost drivers
- Five domains: infrastructure (compute, storage, network, high availability), development and integration (design, orchestration, connectors, auth, compliance, testing), data quality and preparation (cleaning, labeling, indexing, refresh, drift checks), expertise and staffing (architects, engineers, MLOps, subject experts, change management), operations and licensing (monitoring, evaluation, retuning, incidents, usage or subscription fees).
- Lifecycle view also lists change management (skilling, rollout, process redesign) and decommissioning (retiring models, migrating).
- Copilot Studio analytics track usage (sessions, users, duration), automation (completion, abandonment, success), savings (time and cost per task) and quality (feedback, errors, escalations). Savings can be set per run or per tool; only resolved runs count.

## ROI method
1. Scope one process with clear boundaries and a no-AI baseline period: volume, handle time, error or rework rate, backlog, satisfaction proxy.
2. Map value levers: time saved per step, quality lift, throughput per person.
3. Quantify: minutes saved per run, successful runs, fully loaded hourly rate.
4. Annual benefit = minutes saved / 60 x runs per year x labor rate, plus error cost avoided, plus material working-capital effects.
5. Model TCO across the five domains.
6. Net benefit = annual benefit minus annual TCO; ROI % = net benefit / annual TCO x 100; payback months = one-time cost / net monthly benefit. Also NPV and cost-benefit ratio.
7. Sensitivity: optimistic, expected, conservative by varying adoption, minutes saved, labor mix and rework effects. Field research on assistant tools is a directional anchor only; your own telemetry wins.
8. Validate with finance, operations, business owner; package one slide: problem, intervention, measured impact, financials, confidence and risks, decision ("pilot N weeks with criteria X, scale on pass").
- Illustrative case in the unit: email triage saving under 2 minutes per message at high volume and partial adoption gives a payback well under a year. Treat as a pattern, not a benchmark.

## Build vs buy vs extend
- Build: unique process, competitive edge, full control of data and behavior, strong engineering team. Risks: cost, time, ongoing maintenance.
- Buy: speed matters more than fit, standard process, low AI maturity, vendor support wanted. Risks: lock-in, limited extension, gaps for niche needs.
- Extend: existing platform works but needs company knowledge, prompts, connectors or custom actions. Balanced cost and speed.
- Relative TCO: build high on all five domains; buy low except operations (medium); extend medium on most but high on data preparation, because grounding is the work.
- Flow: requirements, strategic importance, vendor options, extend feasibility, custom feasibility, TCO per option, ROI forecast, weighted score, pick best value to cost.

## Model router
- One endpoint in front of several models that picks a model per request by task type, complexity, cost, latency and custom rules; adds versioning, monitoring and fallback.
- Gains: cheaper (small models for simple tasks, big ones only when needed), faster, more reliable (failover, version switches), supports hybrid build-and-buy.
- Rule types: static ("classification goes to the small model"), weighted (A/B and gradual rollout), fallback (backup on failure), version-based (stable vs experimental).
- Steps: choose a strategy (cost, performance, accuracy or hybrid), register models, set rules, wire into agents and services, monitor latency, cost, accuracy and usage split. Run a routing workshop per organization.

## Knowledge-check facts
- Questions render client side and were not captured. Summary anchors: ROI has hard, soft and time-based parts; TCO has five drivers; base savings on real analytics; build, buy, extend chosen by uniqueness, strategic weight, time to value and compliance.

## For Trinity (SMB agent agency)
### Mapping
- Copilot Studio ROI analytics: our own run log (Postgres or Supabase table: run id, client, task, resolved yes or no, minutes saved estimate, tokens in and out, model, cost, escalated yes or no) and a monthly report.
- Foundry model router: a small routing function in the agent service, or the routing step in n8n, choosing between local Ollama models, Claude Haiku, Sonnet and Opus.
- Licensing: Claude API usage, n8n hosting, VPS, any CRM add-on the client needs.

### ROI and TCO worksheet outline
1. Header: client, process, baseline period, owner, date, assumptions version.
2. Baseline: monthly volume, minutes per item, people and loaded hourly rate (wage plus on-costs, or the owner's own time value), error or rework rate, cost per error, lost leads or orders per month and average value.
3. One-time costs: discovery and design, data clean-up, build and integration, testing and evaluation set, training session, Trinity setup fee.
4. Recurring costs per month: model tokens (volume x average tokens x price per tier, split by router mix), hosting (VPS share, database, n8n), maintenance and prompt updates, monitoring and evaluation runs, human review time for approvals, third-party subscriptions, Trinity retainer.
5. Benefits per month: hours saved x loaded rate; revenue lift (extra leads answered x conversion x average job or order value x margin); error reduction (errors avoided x cost per error); optional capacity gain (work absorbed without hiring).
6. Results: net monthly benefit, payback months = one-time cost / net monthly benefit, year-one ROI %, 3-year TCO (one-time plus 36 months recurring plus a model price change allowance), 3-year net benefit.
7. Sensitivity table: low, base, high for adoption rate, minutes saved, conversion lift, token cost; show payback in each.
8. Decision line: pilot length, success criteria, go or no-go date.
- Example frames: roofing, value of answering after-hours enquiries within 5 minutes; real estate, viewings booked from instant replies; food, staff hours saved on review replies and order questions. Use the client's real numbers; never invent results in a pitch.

### Build vs buy vs extend rules (Trinity)
1. The client's existing tool already does it well enough: buy or switch it on; Trinity configures and trains.
2. The tool does most of it but lacks their knowledge or a connection: extend with prompts, knowledge base and an n8n or MCP connector.
3. The process is specific to the client, spans several systems, or is a selling point: build a Claude Agent SDK agent.
4. Hard data, legal or residency rules that no vendor meets: build, with local models for the sensitive steps.
5. Low volume (a few items per week): do not build; offer a prompt template or a simple automation instead.
6. Prefer the option with the shortest payback that the client can maintain; count Trinity's maintenance in TCO.
7. Avoid lock-in: keep prompts, knowledge and logs in client-owned storage so models or vendors can be swapped.

### Routing notes
- Local model (Ollama) for classification, extraction, deduping, spam filtering, private notes that must not leave the box.
- Claude Haiku for high-volume simple replies, summaries and tagging.
- Claude Sonnet as the default for customer-facing writing and tool use.
- Claude Opus only for hard reasoning, long documents, planning or quote checks where errors are costly.
- Add fallback (another tier or a "we will get back to you" human handoff) and log which model handled each run so cost per task is visible. Check current model ids and prices before quoting.

Sources: https://learn.microsoft.com/en-us/training/modules/evaluate-costs-benefits-ai-powered-business-solution/ (units 1-introduction, 2-roi-criteria-ai-powered-business-solution-including-total-cost-ownership, 3-create-roi-analysis-proposed-ai-solution-business-process, 4-analyze-whether-build-buy-extend-ai-components-business-solutions, 5-implement-model-router-intelligently-route-requests-most-suitable-model, 6-knowledge-check, 7-summary)

These notes summarize Microsoft Learn content as of December 2026.
