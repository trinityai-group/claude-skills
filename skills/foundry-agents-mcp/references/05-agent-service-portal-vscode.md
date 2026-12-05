# Module: Develop an AI agent with Microsoft Foundry Agent Service (portal and VS Code)

Module `develop-ai-agents-azure-vs-code`, 11 units (intro, agents and Agent Service, development approaches, first agent in the portal, VS Code setup, configure and manage agents, tools, test/deploy/integrate, exercise, knowledge check, summary). Scenario: a healthcare organisation wants a secure agent for patient questions and appointment scheduling.

## Agents and why they matter

- An agent is a service that uses generative AI to understand a request, decide and act for a user or another program, instead of following fixed rules.
- Value: automates routine work, supports decisions with data, scales without adding staff, runs all day.
- Example families: personal productivity (Microsoft 365 Copilot), research, sales (lead qualification and follow up), customer service (refund handling), developer agents (GitHub Copilot).

## Security risks the module lists (and the fixes)

| Risk | What goes wrong |
|---|---|
| Data leakage | Agent pastes internal data into a customer answer |
| Prompt injection | Hidden instructions in input override behaviour, leak secrets |
| Privilege escalation | Agent (or whoever drives it) does admin actions in a connected system |
| Data poisoning | Corrupted context or training data steers decisions |
| Supply chain | A third party plugin, API or model endpoint is compromised |
| Over autonomy | Agent sends payments or publishes unverified content |
| Weak audit | No logs, so misuse cannot be traced |
| Model inversion | Repeated queries extract private training or prompt data |

Mitigations, security by design: RBAC and least privilege, prompt filtering and validation layers, human in the loop or sandbox for sensitive operations, full logging and traceability, regular audit of third party dependencies, ongoing validation to catch drift or poisoning. Unrestricted access to all enterprise data is the classic wrong answer.

## Foundry Agent Service in one paragraph

Fully managed: you do not run compute or storage. It handles the whole tool calling loop (run model, call tool, feed result back), keeps conversation state through the **Responses API** so you do not manage history by hand, offers a big tool catalog, lets you pick models, adds enterprise security (keyless Entra auth, content safety filters), optional bring your own Blob storage, and built in tracing. A working agent can be under about 50 lines of code.

Agent types:
- **Declarative** (configuration, not code)
  - **Prompt based**: one model + instructions + tools. Most common; focus of the module.
  - **Workflow**: multi agent orchestration defined in YAML (see `10-workflows.md`).
- **Hosted**: containerised agent written in code, hosted by Foundry. Full control of logic, platform runs infra.

## Portal versus VS Code

- **Portal** (`https://ai.azure.com`, Build > Agents > Create; name, description, model). Best for fast prototypes, visual forms, central management, sharing with non developers, watching tokens, latency and evaluations.
- **Foundry Toolkit for VS Code** (Marketplace extension). Sections: **Resources** (model deployments, declarative agents, hosted agents, connections, vector stores), **Tools** (model catalog, model playground, agent playgrounds remote or local, local visualizer, deploy hosted agents), Help and Feedback. Has a visual Agent Designer, code generation and YAML editing. Best for code first teams, Git versioning, quick iterate, offline design.
- Connect: Azure icon > sign in > subscription > Foundry > right click project > **Open in Foundry Extension**. Deploy a model from Resources > Model deployments > +.
- Many teams use both: portal to explore and demo, VS Code for real development and releases. Capabilities are the same; only the interface differs.
- Required: a Foundry project and a model deployment. Optional extras: Azure AI Search (Foundry IQ, file search at scale), Storage, Key Vault, Functions (custom tools).

## Configuration

- Properties: name, model deployment (dropdown shows only deployed models), description, system instructions, auto generated agent ID.
- **Temperature**: 0.1 to 0.3 focused, 0.7 to 1.0 creative; 0.3 to 0.7 typical for business. **Top P** default 1.0, lower for tighter output.
- Agent YAML (schema `https://aka.ms/ai-foundry-vsc/agent/1.0.0`) sections: metadata (version, name, description, id, authors, tags), `model` (id plus `options` temperature and top_p), `instructions` block, `tools` list. Tool entries look like `- type: code_interpreter`, `- type: bing_grounding` with a `connection_id`, `- type: file_search` with `vector_store_ids`.
- Best practice: commit YAML to Git, descriptive names and tags, comment unusual instructions, test after every change, start simple, one clear purpose per agent.

## Tools (overview)

- Catalog groups: **Configured** (built in, ready: Code Interpreter, File Search), **Catalog** (registry: Bing search, Azure AI Search, SharePoint, MCP servers), **Custom** (OpenAPI or your own).
- Code Interpreter = sandboxed Python for maths, data, charts, files. File Search = RAG over uploaded docs in a vector store. Bing Web Search = live web with citations. Azure AI Search = existing enterprise indexes. OpenAPI = call any API from a 3.0 spec.
- Others: browser automation, computer use, image generation, SharePoint, Fabric data agents, deep research, agent to agent, custom code interpreter, memory.
- MCP servers in the catalog: remote (production), local (dev testing), custom.
- Tips: built in before custom; every tool adds latency so only add what is needed; tell the agent when to use and not use each tool; keep File Search docs current; for many agents use a **toolbox** (one managed MCP endpoint, central auth, versioning, update once for all agents).

## Test, deploy, publish

- Playground tests: happy path, edge cases, boundaries (out of scope requests), multi turn context, tool invocation. Record results to catch regressions.
- Save to project: portal **Save**; VS Code **Save to Foundry**. Hosted agents: +Build > **Deploy to Microsoft Foundry**, either ZIP code deploy or container image from Azure Container Registry.
- Every agent gets a **stable endpoint**, its own **Entra agent identity** and an agent blueprint. Endpoint shape: `https://<resource>.services.ai.azure.com/api/projects/<project>/agents/<agent>/endpoint/protocols/openai/responses`. URL stays the same across versions; saving a new version routes traffic to it.
- Auth: Entra only, caller needs **Foundry User** role on the agent resource, no API keys. 403 means that role is missing. Token: `az account get-access-token --resource https://ai.azure.com`.
- Important: the agent identity does not inherit the project identity's permissions. Grant RBAC to the agent identity for every resource its tools touch, or tools that worked in dev fail after publish.
- Publishing distributes the agent to Teams and Microsoft 365 Copilot from the portal (see `09-publish-to-m365.md`).
- VS Code **View Code** generates integration code.
- Integration patterns: web app, backend event or schedule driven calls, chatbot mapping sessions to conversations, background automation.
- Production: Application Insights monitoring, managed identity, least privilege, retention policy, token limits, rate limiting, retries with exponential backoff, input validation. Published agent endpoints currently speak only the stateless Responses API, so the client keeps multi turn history.

## Knowledge check facts

- Main benefit of Agent Service versus plain APIs: it handles tool calling, state and infrastructure for you.
- Conversation state: managed through the Responses API.
- Not a good security practice: giving agents unrestricted access to all enterprise data.
- When a tool is needed the agent calls it automatically, processes the result and folds it into the answer (no user or developer prompt needed).

Sources: https://learn.microsoft.com/en-us/training/modules/develop-ai-agents-azure-vs-code/ (units 1 to 11) · https://learn.microsoft.com/en-us/training/paths/develop-ai-agents-on-azure/
These notes summarize Microsoft Learn content as of December 2026.
