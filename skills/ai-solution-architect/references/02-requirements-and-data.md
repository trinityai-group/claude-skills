# Module 2 notes: Analyze requirements for AI-powered business solutions

## Where agents add value
- Task automation: drafting emails and documents from context, summarizing mail, meetings and chats, triggering multi-step flows (approvals, notifications, content). Goal is less repetitive load, not less thinking.
- Data analytics: turning plain-language questions into answers, spotting trends and outliers, producing charts on request, reading dashboards and proposing next steps, so non-analysts can use data.
- Decision support: scenario suggestions from history, risk flags from patterns, context summaries from documents and meetings, recommendations backed by company knowledge. People still decide.
- Practices: begin with the outcome to improve; automate repetition, keep judgment human; apply responsible AI; monitor and refine prompts, flows and data inputs; train users.

## Grounding
- Grounding means the agent answers from trusted, domain-specific company data, which cuts wrong answers.
- Microsoft does this with a semantic index over Microsoft 365 content and a retrieval API that returns passages while honoring each user's permissions. Agents can only ground on what the asking user may see.

## Five quality dimensions of grounding data
| Dimension | Meaning | What breaks if it fails |
|---|---|---|
| Accuracy | correct and verified by subject experts against authoritative sources | confident wrong answers |
| Relevance | matches the agent's use case | similar but wrong content retrieved |
| Timeliness | current, with known refresh dates and seasonal or regulatory updates | outdated policy or prices quoted |
| Cleanliness | clear structure, no duplicates, little junk metadata, stable layout | noisy retrieval, poor embeddings ("data pollution") |
| Availability | stored where it can be indexed, with clear access rules | agent cannot find it or exposes it wrongly |
- Review steps: remove stale or conflicting content before loading it, keep the authoritative copy in an indexed store, keep formatting consistent, review permissions on a schedule, have domain experts validate.

## Organizing data for AI
- Poorly organized data gives weak grounding and unreliable decisions. Well-organized data can serve many consumers at once: assistants, custom agents, custom apps, RAG pipelines, analytics.
- RAG pipeline steps: ingest, clean, chunk, embed, index, retrieve, assemble the prompt, orchestrate, monitor. Benefits: live data access, privacy kept at the data layer, fewer invented answers.
- Layered data estate: operational databases (app and business records), analytical stores (curated data), an intelligence layer (search plus vector index), then AI apps and agents on top.
- Agent data architecture: central knowledge stores, semantic indexing, a governance layer (role access, sensitivity labels, lineage), APIs and connectors, RAG-ready vector stores.
- Databases with AI features: SQL with vectors and JSON, document DB with vector search, PostgreSQL with embedding extensions, a unified analytics platform.
- Best practices: centralize to kill silos; normalize schema, names, metadata and taxonomy; index semantically; expose data through several paths (APIs, search index, RAG, connectors, SQL); set governance early (access policies, labels, lineage, quality rules); keep sources authoritative and fresh.

## Knowledge-check facts
- Questions render client side and were not captured. Core facts from the summary: the five dimensions are accuracy, relevance, timeliness, cleanliness, availability; grounding respects user permissions; RAG and centralized governed data are the base of reliable agents.

## For Trinity (SMB agent agency)
### Mapping
- Microsoft 365 semantic index and retrieval API: a Postgres or Supabase table with pgvector (or a local vector store) fed by a small ingest script; filter rows by the caller's role so the agent never sees more than the user.
- SharePoint and OneDrive as the knowledge store: one shared Google Drive or folder per client, mirrored into the index on a schedule.
- Dataverse and Fabric: Postgres or Supabase.
- Purview labels and lineage: a simple data classification sheet (public, internal, personal, sensitive) plus a DLP rule set (what never goes into a prompt or a log).
- Entra permissions: the client's identity provider or app logins with OAuth scopes limited to what the agent needs.
- Power Automate triggers: n8n or Zapier-style flows.

### Client discovery checklist
1. Business and goal
   - What does the business sell, to whom, in which region, how many staff?
   - Which one process hurts most right now (missed leads, slow quotes, admin overload, reviews, bookings, stock)?
   - What number would prove success in 90 days (response time, quotes per week, hours saved, bookings, conversion)?
   - Current baseline for that number, and how it is measured today.
2. Process
   - Walk the process step by step: trigger, people involved, tools touched, handoffs, where it waits.
   - Volume per week or month, peak seasons (roofing winter leaks, real estate spring, food weekends and holidays).
   - What must never be automated (prices, legal promises, refunds, safety advice)?
   - Who approves outputs today and who will approve agent outputs?
3. Channels and systems
   - Where customers reach them: phone, WhatsApp, email, web form, Instagram DM, marketplaces.
   - CRM or ERP (HubSpot, Pipedrive, Xero, Shopify, booking tool, spreadsheets) and whether it has an API, plan tier, admin access.
   - Calendar, email and file storage in use; who holds admin rights.
4. Data
   - Where the knowledge lives (price lists, specs, policies, FAQs, past quotes, listings, menus, allergen sheets).
   - Who owns each source and keeps it up to date.
   - Any personal or sensitive data in scope (customer contacts, addresses, payment details, health or allergy data).
5. People and change
   - Who will use the agent daily, their comfort with tech, language(s) spoken.
   - Who is the internal champion and who signs off.
6. Risk and compliance
   - Which privacy law applies (NZ Privacy Act 2020, GDPR in Portugal or the EU, others) and any industry rules (building code advice, real estate advertising rules, food safety and allergen labelling).
   - Data residency wishes (keep data in NZ or EU?), retention needs, customer consent today.
7. Budget and timing
   - Budget range for setup and monthly running cost; decision date; who pays for API usage.
   - Appetite for a pilot (4 to 8 weeks) before full rollout.

### Data readiness checklist
Score each source 0 (no), 1 (partly), 2 (yes). Below 10 of 16 means fix the data before building.
- Accuracy: checked by the owner against the real source (current price list, signed specs, live listings); no known wrong entries.
- Relevance: only material the agent's job needs; old campaigns and unrelated folders excluded.
- Timeliness: last-updated date known; refresh schedule agreed (daily for stock or listings, weekly for prices, on change for policies).
- Cleanliness: one version per document, no duplicates, consistent format, readable text (not scanned images without OCR), clear names.
- Availability: in a place we can reach by API or export; indexable; not locked in one person's laptop.
- Access: per-user or per-role permissions defined; the agent's service account has only the scopes it needs.
- Ownership: a named owner per source who answers questions and approves changes.
- PII: personal data identified, minimized, masked where not needed, consent and lawful basis known, retention and deletion rules set, kept out of logs and out of free-tier or training-enabled model endpoints.

### Practical notes
- Roofing: specs and manufacturer data sheets are accurate but scattered; job photos must stay tied to one job. Quotes need a human check.
- Real estate: listings go stale fast; refresh daily and never let the agent state a price or availability not in the live feed.
- Food: menus, opening hours and allergen data must be exact and current; an allergen answer the agent is unsure of goes to staff.
- If the data is not ready, sell the data clean-up as phase 0; it is cheaper than fixing a wrong-answering agent later.

Sources: https://learn.microsoft.com/en-us/training/modules/analyze-requirements-ai-powered-business-solutions/ (units 1-introduction, 2-assess-use-agents-task-automation-data-analytics-decision-making, 3-review-data-grounding-accuracy-relevance-timeliness-cleanliness-availability, 4-organize-business-solution-data-available-other-ai-systems, 5-knowledge-check, 6-summary)

These notes summarize Microsoft Learn content as of December 2026.
