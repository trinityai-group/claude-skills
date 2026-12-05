# Module 5 notes: Design AI agents for business solutions

## Responsible AI tenets
- Six principles: fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability.
- Apply them across the whole lifecycle. Design: name risks, users and unsafe scenarios. Build: bias checks, security review, write down how it works. Deploy: human oversight, pre-production validation, monitoring. Operate: improve from real usage and policy changes.
- Accountability means a named person owns outcomes; the agent never does.

## Business terms and CRM copilot customization
- Business terms = the shared vocabulary (product names, service categories, SLA tiers, case types, resolution words, team names, customer segments). Stored as CRM fields and picklists that the copilot reads.
- Without them summaries come out vague, use old wording, misread categories and suggest wrong next steps; staff stop trusting the tool.
- Admin steps: turn copilot features on (needs licence, roles, workspace, data to ground on), choose which fields feed summaries, exclude legacy fields, standardize picklist labels.
- Summaries can be a single paragraph (fast reading) or structured sections (issue, actions, pending, next steps, status) for strict documentation or regulated work.
- Four tuning levers: vocabulary, prompt settings (tone, structure, required fields, banned terms), data scope (which entities and fields it can see), and where output appears (case form, timeline, dashboards, role-specific forms).
- Good practice: same names across departments, few abbreviations, use the words customers actually say, give the glossary an owner, review output regularly, keep a human checking drafts, keep data scope narrow.

## Connectors
- A custom connector bridges an outside API and the CRM copilot; built from an OpenAPI definition with host, base URL and auth.
- Auth is OAuth 2.0 with the identity provider; two app registrations; on-behalf-of tokens can be switched on so actions run as the signed-in user.
- Connector actions are created and published in the agent builder, then an admin enables them; propagation can take days.
- Governance: third-party data brings its own terms and privacy rules; once connected that data shows up inside the productivity suite. Optional certification for tenant-wide use.

## Contact center channels
- Channels and AI fit: voice (live transcription, summary, intent, actions), live chat (suggested replies, knowledge, escalation triggers), messaging such as SMS and WhatsApp (automated flows, routing, sentiment), embedded widget (in-workflow guidance).
- Agent context = structured facts handed to the agent: who the customer is, case history, channel, transcript, queue and priority, skills. Expose only the fields needed (accuracy, privacy, least privilege).
- Design rules: adapt to channel, bind behaviors to the right workstream (voice, messaging, persistent chat), guardrails for unsupported actions, safe language and escalation, copilot enabled per environment and role.

## Three agent types
| Type | Starts from | Core parts | Example |
|---|---|---|---|
| Task agent | a user request or a workflow step | goals, skills (understand, interpret, plan, execute), actions with inputs, outputs, auth and error rules, knowledge, context, safety rules | create a record, submit a ticket, check stock |
| Autonomous agent | triggers (event, data change, schedule) | goal, trigger, instructions, knowledge, actions, publishing | onboarding requests, follow-ups, ticket creation without a person typing |
| Prompt and response agent | a user message | intent matching to topics, generative answers from knowledge as backup, system topics, condition branches, event triggers | FAQ and policy assistant |
- Goals should be actionable, observable, testable and tied to a business result.
- Rule examples worth copying: never change a credit limit, always confirm before submitting an order, escalate on complaint words.
- Best practice for all three: one high-value workflow first, small goals, clean structured data, least-privilege actions, logging, test with real edge cases, few and approved knowledge sources.
- Event triggers must be explicitly authorized and add consumption cost.

## Topics and fallback (conversation design)
- A topic = one user intent plus its flow: trigger phrases, message nodes, question nodes (choice, text, date, number), conditions, actions.
- Topic kinds: instructional, action, informational, system (greeting, escalation, fallback, end, disambiguation, error), reusable (authentication).
- Design from real user intents, write triggers in customer language, keep flows short, store answers in variables, reuse shared topics.
- Fallback should admit it did not understand, offer options, optionally hand to a human, and capture the phrase to improve coverage. It must not replace good intent coverage.

## Platform tool picking (Foundry catalog)
- Retrieval and grounding: vector, hybrid and semantic search over indexed content.
- App and data connectors: CRM, ERP, databases, REST endpoints.
- Workflow and action tools: create or update records, notify, run flows, call custom APIs.
- Reasoning and planning tools: step decomposition, branching, choosing the next action.
- Specialized: summarization, classification, custom ML, validation.
- Rule: pick the tool that meets the need with the least complexity, reuses existing systems, and keeps answers grounded and compliant.

## Code-first, generative pages and agent feed
- Generative pages: describe a screen in plain language and the platform scaffolds layout and data bindings.
- Code-first developers add custom controls, event handlers, business logic, integrations, caching and compliance checks.
- Agent feed: an AI layer inside the app that surfaces summaries, next-best actions, anomaly alerts.
- Prompt-first for prototypes, code-first for complex enterprise logic, agent-driven for decision support; combine for high-volume workflows.

## Grounding data pipeline
- Ingest and prepare: start with trusted sources at the right refresh rate, remove duplicates, clean, tag, keep sensitivity labels, skip personal data you do not need.
- Chunk on semantic boundaries sized to the model context; embed; prefer hybrid search (vector plus keyword plus reranker).
- Index outside the live system; only mark fields searchable or filterable when used; one index unless audiences or compliance differ; rebuild side by side before cutover; refresh on a freshness target.
- Retrieve top K with filters (product, region, role), build a prompt that cites sources.
- Watch cost (top K and token caps), carry access controls into the index, support deletion requests, evaluate with real queries (answer quality, citation correctness, latency, coverage).

## AI inside a business app (canvas app pattern)
- Map the current process: actors, inputs, decisions, repetitive and error-prone steps.
- AI pays off for repetitive updates, interpreting or summarizing data, guidance, natural language input, multi-step manual work.
- Placement: data capture (generated fields), decisions (suggestions), documents (generated text), help (assistant panel), updates (natural language edits), automation (AI-started actions).
- Check what data AI sees, what it may do, data loss boundaries.

## Well-Architected pillars
- Reliability (retries, fallbacks, redundancy), security (least privilege, DLP, safe connectors), operational excellence (monitoring, ALM, alerts), performance efficiency (right-size flows, offload heavy compute), experience optimization (consistent UX, accessibility). The cloud version adds cost optimization (licences, premium connectors).

## Classic NLU vs trained intent models vs generative orchestration
| Need | Pick |
|---|---|
| fixed commands, regulated precision, deterministic output | classic NLU intents |
| varied phrasing in a bounded domain, entity extraction, retraining | trained intent classifier (CLU) |
| open-ended language, grounding, summarizing, drafting, multi-turn reasoning | generative orchestration |
- Start structured, add generative only where it earns its cost; always ground generative answers; guard with instructions and topic triggers.

## Agent flows and prompt actions
- Agent flows = trigger plus actions, built from a plain-language description then refined in a visual designer; run inside the agent platform on its message capacity (vs a separate automation licence for classic flows). One flow per major task; test agent and flow together; watch analytics for errors.
- Prompt actions = reusable instruction blocks the agent calls. Structure: goal, context, rules, optional examples, output format. Types: transform, summarize, extract, generate, classify.
- Keep each prompt to one job, constrain length, fields and banned content, test with many phrasings, document every prompt for audit.

## Success criteria and adoption goals
- Criteria must be business aligned, measurable, outcome driven, time bound and feasible with the data available. Categories: business value, efficiency, user experience, quality and accuracy, risk and compliance, scalability.
- Adoption readiness has four sides: organization (leaders, AI literacy, change plan, new roles), data (quality, availability, governance), technical (infrastructure, integration, monitoring), users (visible value, training, feedback loop).
- Adoption plan steps: north-star outcomes, measurable scenarios with high feasibility and impact, feasibility check (data, security, skills, model type), program governance.

## For Trinity (SMB agent agency)
Mapping:
| Microsoft piece | What we use |
|---|---|
| Dynamics 365 Sales or Customer Service | the client's CRM or system: HubSpot, Pipedrive, GoHighLevel, Shopify, Xero, a Google Sheet |
| Dataverse fields and option sets | CRM custom fields and picklists, or Postgres or Supabase tables |
| Copilot Studio topics and system topics | Claude Agent SDK app with routed intents, or a WhatsApp bot with a menu plus Claude for free text |
| Agent flows and Power Automate | n8n workflows, Claude Code subagents and skills for internal jobs |
| Prompt actions and Prompt Coach | versioned prompt templates in the repo (goal, context, rules, examples, output) |
| Custom connector plus Entra OAuth | small API wrapper or MCP server with the client's OAuth app; secrets in env, never in prompts |
| Contact Center channels | WhatsApp Business, website chat, phone via a voice agent, Instagram DMs |
| Foundry tools and AI Search | Claude API tool use, local models in Ollama for cheap classification, pgvector or SQLite FTS for retrieval |
| Generative pages and agent feed | a small Next.js or Retool style dashboard with a daily AI summary panel |

Practical guidance:
- Build the client's glossary first. Roofing: job types (reroof, repair, membrane, gutter), stages (lead, site visit, quote sent, won, scheduled, done), materials. Real estate: listing status, buyer or seller, viewing, offer. Food: menu items, allergens, order status. Put the same labels in CRM picklists and in the agent prompt.
- Choose the agent type by trigger. Customer asks a question: prompt and response. Staff ask it to do something: task agent. Something happens (form submitted, email arrives, booking made): autonomous agent with a hard rule list and a human approval step for anything sent to customers or touching money.
- Classic menus beat generative for fixed paths (opening hours, booking, order status, allergen list). Use Claude for free text, summaries and drafts.
- Fallback for SMB bots: say it did not understand, offer three buttons, hand to the owner's WhatsApp or phone, log the phrase for next week's topic review.
- Keep grounding small: the quote price list, FAQ, service area, policies. Hybrid search is overkill under a few hundred documents; good chunking and citations still matter.
- Every client gets success criteria in the proposal: one value metric (response time, quotes sent per week, missed calls recovered), one quality metric (human acceptance rate of drafts), one safety metric (wrong answers or escalations per 100 chats).
- Never promise outcomes we cannot measure, and never show invented case-study numbers.

## Agent design card (fill one per agent)
```
Agent name:
Purpose (one sentence, business outcome):
Users (staff role or customer type):
Channel (WhatsApp, web chat, email, Slack, voice, internal dashboard):
Type (prompt-response / task / autonomous) and trigger:
Knowledge (sources, owner, refresh rate):
Tools and actions (read / write, which system, auth method):
Autonomy level (suggest only / act with approval / act alone within limits):
Human-in-the-loop points (before sending to customers, before money, before deleting):
Hard rules (never do / always do):
Fallback and escalation (what it says, who it hands to, how fast):
Data it must not see or store:
Success metrics (value, quality, safety) with pilot targets:
Owner on client side / owner at Trinity:
```

Sources: https://learn.microsoft.com/en-us/training/modules/design-ai-agents-business-solutions/ (units 1-introduction, 2-define-core-tenets-responsible-ai-guidelines-ai-business-solutions, 3-design-business-terms-copilot-dynamics-365-apps-customer-experience-service, 4-design-customizations-copilot-dynamics-365-apps-customer-experience-service, 5-design-connectors-copilot-dynamics-365-sales, 6-design-agents-integration-dynamics-365-contact-center-channels, 7-design-task-agents, 8-design-autonomous-agents, 9-design-prompt-response-agents, 10-propose-foundry-tools-given-requirement, 11-propose-code-first-generative-pages-agent-feed-applications, 12-design-topics-copilot-studio-fallback, 13-design-data-processing-ai-models-ground, 14-design-business-process-include-ai-components-power-apps-canvas-app, 15-apply-power-platform-well-architected-framework, 16-determine-use-standard-natural-language-processing, 17-design-agent-flows-copilot-studio, 18-design-prompt-actions-copilot-studio, 19-define-success-criteria-adoption-goals, 20-knowledge-check, 21-summary)

These notes summarize Microsoft Learn content as of December 2026.
