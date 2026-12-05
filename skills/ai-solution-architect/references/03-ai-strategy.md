# Module 3 notes: Design an overall AI strategy for business solutions

## CAF AI adoption mapped to the agent lifecycle
- CAF gives the adoption backbone (Strategy, Plan, Ready, Govern, Secure, Manage); the agent adoption guidance adds an operating model (Plan agents, Govern and secure agents, Build agents, Operate agents). Using both prevents agent sprawl.
| CAF phase | Agent lifecycle | Main outputs |
|---|---|---|
| Strategy | Plan agents | outcomes, ranked use cases, success metrics, ROI hypotheses, SaaS vs custom choice, data and responsible AI strategy |
| Plan | Plan agents | skills gap plan, starter project, PoC report, agent readiness check (data, governance, identity, connectors) |
| Ready | Govern and secure (foundation) | landing zone, resource layout, network, agent governance charter, data access model |
| Govern + Secure | Govern and secure (enforce) | policy set, risk register, controls on data, models, keys, endpoints, AI asset inventory, audit trails, escalation |
| (build) | Build agents | standard templates, evaluation gates, dev/test/prod environments, CI/CD with policy checks, reference architectures |
| Manage | Operate agents | deployment authority, telemetry, SLOs, cost reports, incident runbooks, rollout, tuning, deprecation rules |
- Example RACI: architect accountable for strategy, platform choice, building and operating agents; platform team for landing zone; security for policy; data owners consulted and responsible for grounding data.
- Governance swimlane gates: design review, evaluation, approval, rollout, monitoring.

## Agent strategy and platform choice
- Start from a measurable problem, impact and constraints, then choose a platform.
- Three tiers: SaaS prebuilt (fast, little customization), low-code (Copilot Studio, business-led), pro-code (Foundry or own containers and GPUs for full control, isolation, own models).
- SaaS-first rule: if a prebuilt agent meets the need, use it; otherwise go low-code; go pro-code only for complex orchestration, custom logic, strict isolation.
- Agent types across tiers: retrieval, task, autonomous.
- Design inputs: grounding sources, freshness, index schemas, least-privilege access, network isolation, latency and availability, monitoring, change management.

## Single vs multi-agent
- Default to one agent. Go multi-agent only if you cross security or compliance boundaries, separate teams own different data or release cycles, the roadmap clearly adds 3 to 5 or more functions, or the work has dependent steps across workstreams.
- Often a better prompt, better retrieval, policy controls or a bigger context window solves it without more agents.
- Orchestration patterns: sequential (staged pipeline), concurrent (parallel then merge), group chat (agents propose, a moderator decides), handoff (pass control to a specialist or a human on a rule), magentic (a manager pulls in the right specialists at runtime).
- Treat orchestration as a stateful workflow with branches and error handling; avoid brittle prompt-to-prompt chains.
- Connected-agent design: a main agent with mission, guardrails and metrics; helpers by role (planner, researcher, reviewer, actor) with minimal instructions, scoped permissions and clear inputs and outputs; prototype, measure latency, cost and accuracy; merge roles when one agent is enough.
- Review questions: one job and minimum tools per agent? scopes enforced per agent? graceful failure? traces at every handoff? Pass IDs instead of raw content; approvals and a break-glass path for risky actions.

## Prebuilt use cases
- Good fit: frequent, repetitive, knowledge-heavy tasks with time lost to search or drafting, where standard answers help.
- Score candidates on repetition per user per week, knowledge intensity, pain points, and the KPI moved (hours, ticket volume, cycle time).
- Categories: knowledge Q&A, summaries and reports, guidance agents, research and analysis, productivity workflows.
- Feasibility: data is reachable, chat interaction fits, no heavy orchestration, retrieval-level accuracy is acceptable.

## Rules and constraints
- One rule set, applied per platform. Low-code: platform-enforced governance, lighter actions, lower risk. Pro-code: architect-owned governance, deep tools, needs evaluation pipelines, higher risk.
- Data rules: least data needed, mask sensitive fields, curated sources only, limits on generated content, no message storage unless required, explicit memory policy (ephemeral vs persistent), no cross-domain access (HR, finance, legal).
- Behavior envelope: write what the agent may and may not do (may summarize, may not decide, may not move money). High-impact work (money, legal, health) gets human review. Audit every tool call.
- Environment: separate dev, test, prod; private networking for confidential work; allow-list outbound domains; SLOs, health monitoring, rollback.

## Knowledge sources (Copilot Studio)
- Generative orchestration picks topics, tools, sub-agents and knowledge by their descriptions, asks for missing inputs, and composes replies; classic orchestration matches trigger phrases and uses knowledge only as a fallback.
- Sources: public websites, uploaded documents, SharePoint, structured tables, enterprise connectors, a vector search index. User permissions are enforced at query time.
- Limits noted: about 500 knowledge objects per agent, a handful of unstructured sources used at once.
- Choose by data shape: structured to tables, semi-structured to a search index, unstructured to document stores; high precision needs semantic ranking; broad coverage needs many sources.

## Extend vs build custom agents
- Extend the existing assistant for simple retrieval, summaries and productivity inside the office suite, when data lives there and the team is low-code.
- Build custom for multi-step logic, high-volume automation, outside systems and APIs, autonomy and triggers, multi-agent work; it needs your own governance, monitoring and evaluation.

## Custom models
- Use catalog models for general tasks (summarize, classify, extract, translate, draft). Build or fine-tune only when prompts, retrieval and fine-tuning still miss accuracy, domain language is unique, compliance needs full control, or volume is so high that per-call savings pay off.
- Needs labeled data, a training and evaluation pipeline, annotation rules, retraining plan, ML skills. Weigh business, model, data, cost and operational fit.

## Prompt library and prompt engineering
- Four pillars: clarity, context, constraints, output format.
- Patterns: instruction plus context plus output; few-shot examples; role prompting; multi-step (extract, analyze, recommend, summarize); step-by-step reasoning for analysis.
- Library entries carry metadata: purpose, owner, version, last updated, systems, risk class, grounding sources. Review by domain, responsible AI and security people; test across inputs, edge cases and model versions; retire or update on rule changes; watch for drift.
- Score prompts on accuracy, completeness, safety, format adherence, reasoning quality and run-to-run variance.
- Pitfalls: overly long prompts, conflicting rules, missing context, too much forced reasoning, leaking sensitive data.
- Maturity: basic, guided, structured, optimized (examples and formats), enterprise (versioned, governed library).

## Small language models
- Customize by domain tuning, behavior tuning, or task tuning. Good for domain-specific work, edge or offline, high volume, tight latency or cost, data sovereignty.
- Not automatically safer or more accurate. Anti-patterns: SLM where RAG on a general model would do, underestimating data and evaluation work, using SLMs for broad creative reasoning. Risks: overfitting, weak edge cases.
- Scorecard: task success, latency, cost per 1,000 requests, safety incidents, drift.

## Roles, regulation, CoE, multi-app, training
- Roles: executive sponsor, AI CoE lead, product owner, domain specialist, data owner, responsible AI or compliance officer, change and skilling lead, plus builders (AI engineer, data engineer, developer, MLOps). Missing roles cause stalls, shadow AI, bad data or low adoption. Run a role mapping workshop and RACI.
- Regulation steps: list jurisdictions where data is stored, processed or accessed; map privacy, AI-specific, industry and local rules; classify risk (internal productivity low, customer-facing medium, automated decisions or regulated industry high); set residency, encryption, access and logging; add transparency, human oversight, evaluation, bias tests; map to controls; document and approve.
- AI CoE: sponsor, one accountable lead, mixed team; evolves from centralized to hybrid to advisory; owns strategy, skilling, standards, intake and prioritization, delivery patterns, operations. Failure modes: bottleneck, shadow AI, gatekeeping.
- Multi-app solutions: shared customer context across apps, continuity across long-lived records, intent routing to the right app, event triggers, row-level security honored, AI insights stored as structured records.
- User training: personas (everyday users, champions, managers, accessibility users); curriculum on how AI reads prompts, patterns, workflow use, responsible prompting (no sensitive data, verify output, know when to escalate); assets: playbooks, prompt library, scenario drills, in-app suggested prompts, office hours.

## Knowledge-check facts
- Questions render client side and were not captured. Summary anchors: unify CAF with the agent lifecycle; SaaS agent first; single agent until complexity is proven; explicit orchestration patterns; least privilege per agent; governance before build.

## For Trinity (SMB agent agency)
### Mapping
- Copilot Studio low-code tier: n8n flows plus a Claude call node, or a Claude Code agent configured with skills and tools.
- Foundry pro-code tier: Claude Agent SDK service on the VPS with MCP tools; local models through Ollama for cheap or private steps.
- Containers and GPUs tier: self-hosted open models on a rented GPU only when a client demands it; rarely worth it for SMBs.
- Microsoft 365 Copilot prebuilt agents: features already inside the client's tools (Gmail, HubSpot AI, Shopify assistant).
- Agent Framework orchestration patterns: the same patterns built with Agent SDK subagents or n8n branches.
- Landing zone and Azure Policy: one VPS project per client (or per tenant schema), separate dev and prod, secrets in env files never in prompts, allow-listed outbound calls.
- Purview and regional boundaries: data classification sheet, DLP rules, model endpoints chosen for region and data-retention terms.
- AI CoE: Trinity itself acts as the client's outsourced CoE; the client names one champion.

### Rules for small clients
- One agent per process first (lead reply for roofing, enquiry and viewing booker for real estate, order and review helper for food). Add a second agent only when a boundary exists, such as a customer-facing bot that must not see financials.
- Write the behavior envelope into the contract and the system prompt: the agent may draft, sort, summarize and book; it may not set prices, promise dates, refund or give safety, legal or allergy advice without a person.
- Keep a prompt library per client in git: name, purpose, owner, version, risk class, sources, test cases.
- Use small local models for classification and routing, Claude for customer-facing language and reasoning.
- Regulation, noted generically: NZ Privacy Act 2020 (privacy principles, breach notification), GDPR for Portugal and EU clients (lawful basis, data subject rights, transfers), EU AI Act risk tiers and transparency duties for chatbots (tell people they are talking to AI). Check current text before advising; Trinity is not a law firm.
- Train the client's staff in one short session: what the agent does, what it never does, how to correct it, how to escalate.

### AI strategy and roadmap template (one page)
1. Business goals: 2 to 3 outcomes with baseline and target numbers.
2. Use case shortlist: 3 to 5 candidates scored on value, feasibility, data readiness, risk; pick one starter.
3. Approach per use case: buy (existing tool feature), extend (configure plus our prompts and connectors), or build (custom agent); reason in one line.
4. Data plan: sources, owners, readiness score, clean-up tasks.
5. Architecture sketch: channels, agent(s), tools and APIs, models (Claude tier, local model), storage, human approval points.
6. Guardrails: behavior envelope, data rules, risk class, legal basis, AI disclosure.
7. People: sponsor, champion, users, training session, support contact.
8. Roadmap: phase 0 data clean-up, phase 1 pilot (4 to 8 weeks, success criteria), phase 2 rollout, phase 3 second use case.
9. Measures: KPIs, monitoring, monthly review.
10. Budget: setup, monthly running cost, ROI and payback (see 04-cost-benefit-roi-tco.md).

Sources: https://learn.microsoft.com/en-us/training/modules/design-overall-ai-strategy-business-solutions/ (units 1-introduction, 2-implement-ai-adoption-process-cloud-adoption-framework-azure, 3-design-strategy-building-ai-agents-business-solutions, 4-design-multi-agent-solution, 5-develop-use-cases-prebuilt-agents-solution, 6-define-solution-rules-constraints-building-ai-components, 7-determine-generative-ai-knowledge-sources-agents-built-copilot-studio, 8-determine-build-custom-agents-extend-copilot, 9-determine-custom-ai-models-created, 10-provide-guidelines-creating-prompt-library, 11-develop-use-cases-customized-small-language-models-solution, 12-provide-prompt-engineering-guidelines-techniques, 13-identify-key-business-user-roles-ai-workloads, 14-evaluate-regional-local-ai-data-regulation-compliance-requirements, 15-include-elements-microsoft-ai-center-excellence, 16-design-ai-solutions-use-multiple-dynamics-365-apps, 17-design-user-prompt-training-ai-solution-adoption, 18-knowledge-check, 19-summary)

These notes summarize Microsoft Learn content as of December 2026.
