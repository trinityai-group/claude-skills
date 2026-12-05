# Module 1 notes: Introduction to agentic AI business solution architecture

## The architect's job
- AI adoption is a business change (process, people, culture), not only a tech upgrade. The architect connects business strategy to the technical build and keeps it compliant, scalable and secure.
- Five responsibilities:
  - Vision and roadmap: an adoption plan tied to business priorities.
  - Data architecture: data is ready, owned and governed.
  - Integration: AI wired into the workflows people already use.
  - Security and ethics: responsible AI principles applied in the design.
  - Performance monitoring: KPIs defined up front and tracked after launch.
- Transformation flow: business goals, then AI strategy, then architecture design, then implementation, then monitoring and optimization. The Cloud Adoption Framework (CAF) is the reference backbone (see module 3).

## Practices for scaling
- Start from a measurable business outcome, not from a tool.
- Modular design so pieces can be swapped or grown.
- Responsible AI as a default, not an add-on.
- Work across roles: business owners, developers, data people.
- Scale through automation (deploy and monitor), standard frameworks and tools, models that keep improving with new data, and ongoing user training.

## Microsoft stack in one view
- Prebuilt AI APIs (vision, speech, language, decision), a machine learning platform for custom models, hosted generative models (Azure OpenAI), and Foundry as the platform to build, deploy and manage AI apps and agents.
- Tooling: ML studio UI, SDKs in many languages, CLI and REST for automation.
- Copilot: AI embedded in Microsoft 365 and Dynamics 365 (drafting, summaries, insights, task automation). Copilot Studio builds and customizes agents.
- Out-of-box agent resources: prebuilt agents for common jobs (customer service, sales automation, workflow optimization), templates for custom agents, and a scenario library of adoption guides. Benefits claimed: faster deployment, built-in integration, alignment with Microsoft responsible AI standards.
- Responsible AI principles named across the path: fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability.

## Knowledge-check facts
- Questions render client side and were not captured; the summary stresses: AI adoption is strategic, the architect owns roadmap plus data plus integration plus responsible AI plus KPIs, and prebuilt agents are the fast first step.

## For Trinity (SMB agent agency)
- Map of Microsoft pieces to what Trinity actually uses:
  - Azure OpenAI or Foundry models: Claude API (Haiku, Sonnet, Opus tiers) plus local models through Ollama on the Mac or VPS.
  - Foundry agent hosting: Claude Agent SDK services on the Netcup VPS, Claude Code agents for internal work.
  - Copilot Studio: Claude Agent SDK for code agents, n8n for low-code flows the client can see.
  - Dynamics 365: the client's own CRM or ERP (HubSpot, Pipedrive, Xero, Shopify, a booking system, a spreadsheet).
  - Microsoft 365 Copilot: the client's inbox, Google Workspace or WhatsApp Business, where staff already work.
  - Prebuilt agents and scenario library: Trinity's own reusable agent templates (lead reply, quote draft, review response, booking assistant) that get tailored per client.
- In a small business Rafael plays every role on the list (architect, data owner adviser, integrator, monitor). Write the five responsibilities into each proposal so the client sees who owns what after handover.
- Always start a pitch from one measurable outcome per client: roofing (quote turnaround time, missed calls answered), real estate (lead response time, viewings booked), food (orders handled, reviews answered, stock waste).
- Prefer an existing tool feature before a custom agent: if the CRM or Shopify already has a decent AI feature, extend it; build only where Trinity adds clear value.
- Keep the six responsible AI principles as a short checklist in every statement of work; small clients trust plain language ("the agent never sends a price without your OK").

Sources: https://learn.microsoft.com/en-us/training/modules/introduction-agentic-ai-business-solution-architecture/ (units 1-introduction, 2-architect-role-ai-transformation-businesses, 3-microsoft-ai-technologies-overview, 4-microsoft-ai-technologies-business-solutions, 5-identify-out-of-box-microsoft-ai-agent-resources, 6-identify-out-of-box-microsoft-ai-agents, 7-knowledge-check, 8-summary)

These notes summarize Microsoft Learn content as of December 2026.
