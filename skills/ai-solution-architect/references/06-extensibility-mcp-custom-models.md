# Module 6 notes: Design extensibility of AI solutions

## When a custom model is justified
- Specialist domain language or logic (legal, health, engineering, finance, manufacturing).
- High-stakes decisions where accuracy affects compliance, money or safety.
- Data sovereignty: you must control where data is processed, stored and evaluated.
- Workflows or personalization a prebuilt copilot cannot support.
- High-volume inference where a small specialized model is cheaper than a large general one.
- Decision matrix: standard copilot wins when domain fit, compliance pressure, performance need and workflow complexity are low to medium; a custom model wins when they are high or full data control is required.

## Custom model platform (Foundry) and design steps
- Platform parts: model catalog of base models, fine-tuning and training pipelines, agent integration, safety controls (content filters, evaluations, audit), deployment options (hosted, private network, Kubernetes).
- Design steps: 1 set measurable targets (accuracy, time saved, cost); 2 audit data (gaps in labels, quality, variety; confirm policy allows training use); 3 choose path (fine-tune a foundation model, train a small domain model, or hybrid with a prebuilt copilot); 4 integrate with business apps, functions, search and automation; 5 validate with scenario tests, bias and safety checks, load and latency tests, ROI check.
- Operate: monitor drift, latency and odd outputs; governance per deployment; version trail with rollback; automated validation and approvals (MLOps or GenAIOps).

## Agents in the productivity suite (Microsoft 365 Copilot)
- An agent there is a scoped, instruction-led component that uses org data and connectors to do one job inside chat, email, docs and intranet.
- Design framework: A define the problem (task, business goal, decisions, systems touched; one high-value need per agent); B define behavior (role, allowed and banned capabilities, tone and compliance limits, when to escalate to a person); C connect data and tools within least privilege.
- Collaboration patterns: sequential (A then B then human review), parallel (several agents score, results merged), feedback loop (refine until quality bar), orchestrated (a lead agent delegates by intent).
- A guided builder covers purpose, instructions, data, actions and permissions, test prompts, publish to a target group.
- Running agents is ongoing work: watch quality and feedback, update instructions, enforce access, review logs, version, spot new scenarios.

## Four layers of agent extensibility
- Instructions: purpose, role and limits, preferred workflows, escalation rules. Changing prompts is the cheapest extension.
- Skills: retrieval skills, action skills via connectors or APIs, multi-step workflows, domain knowledge. Make them reusable across agents.
- Integration: read from systems of record, act through flows, call industry APIs, publish events. Watch least privilege and consistent entity mapping across systems.
- Pro-code in an IDE: custom logic, code-based tools, data transforms, own orchestration, source control and tests.
- Architecture patterns: modular agent (swap parts, reuse, isolate for compliance), multi-agent (research, workflow and communication agents with clear contracts), domain context (terms, rules, access and expected outcomes per domain).
- Microsoft's agent architecture guidance groups quality into fit for purpose, operability, and trust with traceability; it defers security basics to existing frameworks such as NIST and Well-Architected.

## MCP
- MCP is a standard contract for what context and tools an agent can reach and how to read them. In the ERP example it exposes entities (customers, vendors, products), process metadata (status values, approval chains), domain models and localization rules.
- Benefits: same business meaning across agents, fewer made-up answers, reuse across apps, better explainability and governance, faster extension.
- Layered instructions for MCP agents: purpose, role, behavior rules, how to use the context, action boundaries.
- Patterns: context-driven reasoning (compliance and finance tasks), workflow-integrated (approvals, exceptions, status summaries), multi-agent sharing one MCP vocabulary.
- Governance: access follows the user's identity, MCP scope matches compliance limits, log decisions, CoE ownership.

## Computer use (UI automation)
- The agent sees the screen, plans steps, clicks, types, scrolls, reads text and reports back.
- Use only when no API or connector exists (legacy apps, vendor portals, desktop-only tools), for repetitive UI tasks, cross-app copy work, or menus that change.
- Design: specific goal, allowed apps and data, banned actions, time and retry limits, explicit steps, descriptive element hints, verify after each step, graceful errors.
- Risks: UI changes break it; keep monitoring and a fallback; avoid entering sensitive data; log every action; tell users what it is doing.

## Behavior, reasoning and voice
- Behavior comes from instructions, knowledge, actions and tools, and policies.
- Instruction template: purpose, scope (can and cannot), tone, allowed data, quality bar and output format, what to do when unsure, when to call a human.
- Standard reasoning for chat, summaries and high volume; deep reasoning for multi-step rules, analysis, trade-offs and validation (slower, costlier).
- Voice and IVR: short phrases, confirm before acting, handle interruptions and going back, confidence checks, short spoken answers.

## Intranet and team-chat agents (Teams and SharePoint)
- Agents answer in chats and channels, summarize threads, create tasks, and answer from site pages, libraries and lists; installed on a site they use that site as main source.
- They inherit the user's permissions and cannot see what the user cannot.
- Optimize: well-structured and tagged content, metadata, concise answers, clarifying questions, versioning, usage monitoring, periodic content review.
- Patterns: site knowledge assistant, team project assistant, policy assistant, site maintenance helper.

## For Trinity (SMB agent agency)
| Microsoft piece | What we use |
|---|---|
| Foundry custom models and fine-tuning | Claude via API with good prompts and retrieval first; local models in Ollama (Qwen, Gemma) for cheap classification or private data; fine-tuning only with a labelled dataset and a clear cost case |
| Microsoft 365 Copilot agents | Slack, WhatsApp or Google Workspace bots; a Google Chat or Slack app reading Drive docs |
| Agent Builder declarative agents | a Claude Project or Claude Code skill with instructions and files; Agent SDK for deployed ones |
| Copilot Studio extensibility layers | prompt files, Claude Code skills and subagents, n8n workflows, custom tools in the Agent SDK |
| Power Automate flows | n8n |
| MCP in Copilot Studio | MCP as is: wrap the client's CRM, booking or accounting API as an MCP server |
| Computer Use in Copilot Studio | Claude computer use or Playwright scripts |
| SharePoint and Teams grounding | Google Drive or Notion folder as the knowledge base, with sharing rules respected |
| Deep reasoning toggle | higher effort or a bigger model only for the hard step; small model for routing |

Practical guidance:
- Small clients almost never need a custom model. Climb the ladder: better prompt, then retrieval over their docs, then tools, then a local small model for a narrow high-volume task (classify leads, tag invoices), then fine-tuning last.
- Use a local model when data must stay on premises or volume is high and the task is simple; use Claude when quality, reasoning or writing matter.
- Build one MCP server per client system (for example a roofer's job management tool, a property CRM, a restaurant POS) and reuse it across their agents; scope it read-only first, add write tools behind approval.
- Computer use is for portals without APIs (supplier price portals, council permit sites, old POS back offices). Run it on a schedule with screenshots logged, never with the owner's banking or tax logins, and keep a manual fallback.
- Multi-agent only when one agent's prompt gets too long or tools conflict: a lead-intake agent, a quoting agent, a follow-up agent with clear handoffs.
- Voice agents (phone answering for trades and restaurants): short answers, confirm name, address and time back to the caller, transfer to a person on low confidence.

Sources: https://learn.microsoft.com/en-us/training/modules/design-extensibility-ai-solutions/ (units 1-introduction, 2-design-ai-solutions-custom-models-microsoft-foundry, 3-design-agents-microsoft-365-copilot, 4-design-agent-extensibility-copilot-studio, 5-design-agent-extensibility-model-context-protocol-copilot-studio, 6-design-agents-automate-tasks-apps-websites-computer-copilot-studio, 7-design-agent-behaviors-copilot-studio-reasoning-voice-mode, 8-optimize-solution-design-agents-microsoft-365-teams-sharepoint, 9-knowledge-check, 10-summary)

These notes summarize Microsoft Learn content as of December 2026.
