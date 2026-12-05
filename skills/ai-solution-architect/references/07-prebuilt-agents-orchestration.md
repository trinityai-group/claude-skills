# Module 7 notes: Orchestrate configuration of prebuilt agents and apps

## Three AI experience models
| Model | What it is | Design points |
|---|---|---|
| Sidecar | chat panel next to the app; help, summaries, natural language queries on business data | domain vocabulary in prompts, role-based access, standard entity metadata for cross-module questions |
| Embedded | AI inside the screen where work happens (purchase order change analysis, collections summaries, demand insights, supplier email drafts) | use authoritative data, respect business rules, keep extensions updated |
| Outside (external orchestration) | agents acting on app data from elsewhere (team chat copilots, cross-app automation, routing, alerts) | governed APIs, residency and privacy rules, actions must pass the same approvals as in the app |

## ERP (finance and supply chain) copilot
- Built-in examples: collections and customer summaries, statement posting summaries, demand planning help, warehouse workload insight, supplier communication agent, purchase order change review, generative help.
- Extend with custom code, prompt-defined behaviors, extra data sources, business event triggers to automation, custom actions the copilot can call; app context can be passed to the chat; client plugins wrap app methods.
- Keep extensions modular, inside solution boundaries, aligned with existing workflows.

## Customer service AI
- Three families: a supervisor hub to adopt and monitor autonomous agents; autonomous service agents (discover customer intents from past cases, run case creation to closure, maintain knowledge articles, score quality of interactions); real-time assist for human reps.
- Orchestration styles: case-centric (reads case, suggests next steps, writes resolution summary), interaction-centric (reads messages, links knowledge and troubleshooting), multi-system (service plus field service, billing refunds, escalations).
- Preconditions: clean CRM fields, history, SLAs and knowledge; privacy-aware access; answers match policy and tone; modular behaviors so teams change logic without a rebuild.

## Proposing productivity-suite agents
- Treat an agent as a product with a backlog, guardrails and metrics, not as a prompt.
- Readiness checklist: business owner, users, outcome and definition of done; run-as identity (user, app, service) with least privilege; grounding data listed and labelled; tools, failure paths and approval points; DLP, audit and logging; versioning, rollout rings, rollback, sunset criteria; telemetry for adoption, quality, latency, cost, KPIs; support owner, incident runbook, ethics review, adoption comms. Include licence and long-term run costs.
- Five-step design: frame the recurring job to be done; map inputs, knowledge and write actions; set guardrails (who invokes, on what data, approvals, logging, reversal); prototype one narrow happy path on real material; operationalize (telemetry, quality checks, cost controls, rings, training).
- Sample ready-to-pilot agents each list entry point, inputs, guardrails and KPIs: executive briefing pack, portfolio risk analyzer, localization pack builder, compliance redactor, content quality checker, adoption lab designer, research brief creator, telemetry-to-insights report. Common guardrails: human approval before publishing, labelled content only, no write-back without approval, anonymized aggregate data, flag rather than auto-fix.
- Check out-of-the-box pilots before building anything custom.
- RACI baseline across architect, product owner, security and compliance, support and ops for: use case triage, data scoping, tool setup, guardrail reviews, telemetry and cost, change control. One accountable owner per task.
- Starter pilot KPIs: weekly active users at least about a third of the target group; first-output acceptance around 70 percent; median time saved around a quarter; policy violations at most about 1 per 1,000 runs; cost per successful outcome within about 10 percent of baseline.

## Sales and service copilots
- Behaviors: pull context from email, CRM, meetings and documents; summarize; draft replies, proposals or resolution steps; run multi-step actions.
- Sales prerequisites: CRM connected and synced (own or third-party CRM), opportunity, account, contact and activity fields complete, sales documents labelled, seller visibility controls. Flow: inbound email, summary, CRM update, proposal draft, seller review, customer.
- Service prerequisites: case engine connected, knowledge base checked for structure and labels, SLAs and escalation paths, notes and history. Loop: intake, summary, knowledge lookup, suggested actions, human review, resolution logged.
- Low-code AI models classify cases, extract fields from emails and attachments, predict lead quality or sentiment.
- Guardrails: labels on customer documents, DLP, audit trail of AI actions, residency and retention, human review before anything goes out, restricted actions on high-risk data, telemetry for drift and misuse.
- KPIs: prep time, lead-to-qualified speed, proposal consistency, handle time, first-contact resolution, knowledge accuracy, adoption, rework rate.

## Low-code platform AI features
- Central AI hub to find and govern models, copilots and automation; copilots that generate apps, tables, flows and pages from plain language; prebuilt models (documents, receipts and invoices, business cards, sentiment, classification, object detection) and custom ones (prediction such as churn or lead score, classification, entity extraction); a low-code agent builder.
- Model lifecycle: data and labels, train and validate, deploy, monitor drift, retrain or retire.
- Architect duties: environment strategy, labels and DLP, roles, connector approval, data mapping and retention, monitoring and iteration.
- Rough fit: text generation and automation creation via copilots, prediction and document extraction via prebuilt models, conversations via the agent builder.

## Interoperable ERP agent chats
- The in-app agent picks a source per question: system data, a plugin action, or an outside knowledge base, then merges a grounded answer and may act.
- Extra sources: document libraries, policies, vendor portals, product catalogs, SOPs, other line-of-business systems via plugins, custom databases or search indexes, pricing and compliance rules.
- Map each business question to its source (credit limit from ERP, certificate from document store, change payment terms through a plugin) and combine in one answer.
- Plugins fill gaps: fetch external data, validate rules, trigger workflows, write back. Respect app security roles, validate outside data, log plugin actions, review accuracy.

## Knowledge for in-app help
- Good sources: validated process documents (PDF, RTF, Word), task guides, knowledge articles, policies tied to tasks. Avoid unrelated content (it pollutes answers), unclassified sensitive data, and some virtual entity types.
- Process: prepare (accurate, on-topic, consistent terms, labelled), ingest into the agent's knowledge, test with scenario questions and check unrelated content does not leak in, publish and refresh sessions, govern (versions, labels, quarterly review, retest after each platform release).
- Allow general model knowledge only when broader explanations help and risks are handled; restrict it for regulatory or financial precision.

## For Trinity (SMB agent agency)
Use prebuilt features of tools the client already pays for before building anything:
- First ask what they already have: HubSpot, Pipedrive or GoHighLevel AI features, Shopify Sidekick and Shopify Flow, Xero or QuickBooks automation and bank-feed rules, Google Workspace Gemini, WhatsApp Business quick replies and catalog, booking tools (Calendly, OpenTable, Square) with built-in reminders.
- If a built-in feature covers 80 percent of the need, configure it, write the client's glossary and templates into it, and charge for setup and training. Build custom only for the gap.
- Custom work goes where tools do not talk to each other (the "outside" model): an n8n flow or Claude Agent SDK service that reads the CRM, the inbox and the job tool and acts across them.

Mapping:
| Microsoft piece | What we use |
|---|---|
| Dynamics 365 Finance and Supply Chain | Xero, QuickBooks, MYOB, inventory in Shopify or a spreadsheet, supplier portals |
| Dynamics 365 Customer Service and Contact Center | Shopify inbox, HubSpot service, Zendesk or Freshdesk, WhatsApp Business |
| Copilot for Sales | HubSpot or Pipedrive plus a Claude email-summary and proposal-draft workflow |
| Agent hub and autonomous service agents | an n8n plus Claude pipeline with a review queue (Slack or a simple dashboard) |
| AI Builder prebuilt models | Claude vision for receipts, invoices, roof photos and menus; Ollama model for simple tagging |
| Power Platform AI hub and DLP | one inventory sheet of all agents, keys in a secrets manager, per-client environments |
| Client plugins and knowledge sources | MCP servers and tool functions; a Drive or Notion folder as the knowledge base |

Sector examples:
- Roofing: sidecar-style assistant in the team chat answering "what did we quote for 12 Smith St" from the CRM; embedded summary on each job card; outside agent that turns inbound quote requests into CRM leads plus a draft reply for approval.
- Real estate: summarize buyer enquiries into the CRM, draft listing descriptions from approved facts only, schedule viewings through the existing calendar tool.
- Food: menu and allergen bot from one approved source document, order-status answers from the POS, supplier reorder suggestions from stock levels with owner approval.
- Copy the readiness checklist and RACI into every proposal (the client owner is Accountable for data scope and guardrails; Trinity is Responsible for build and telemetry).
- Start every pilot with the KPI table above and adjust targets to the client's baseline; report against it monthly.

Sources: https://learn.microsoft.com/en-us/training/modules/orchestrate-configuration-prebuilt-agents-apps/ (units 1-introduction, 2-orchestrate-ai-features-dynamics-365-apps-finance-supply-chain, 3-design-ai-solutions-dynamics-365-apps-customer-experience-service, 4-propose-microsoft-365-agents-business-scenarios, 5-orchestrate-configuration-microsoft-365-copilot-sales-service, 6-propose-microsoft-power-platform-ai-features-ai-hub, 7-design-interoperability-finance-operations-agent-chats-sources, 8-process-knowledge-sources-dynamics-365-finance-supply-chain-management, 9-knowledge-check, 10-summary)

These notes summarize Microsoft Learn content as of December 2026.
