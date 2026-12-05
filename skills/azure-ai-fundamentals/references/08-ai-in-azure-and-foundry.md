# Module: Get started with AI in Azure (get-started-with-ai-in-azure)

## Words to get right
- **AI** is the goal (systems that act intelligently); **ML** is the main method (models that learn patterns from data). The model is the engine; **inference** is the model applying what it learned to new input.
- AI apps are model-powered and can improve through retraining or fine-tuning, but still need security, hosting, storage, app logic and a UI around the model.

## Azure building blocks
- Four service families: compute (rent machines), storage (files, databases, backups), networking (connect things securely), app services (host apps without managing servers).
- Hierarchy: **tenant** (the organisation's identity home, created with Azure or Microsoft 365) > **subscription** (billing and quota boundary) > **resource group** (folder of related resources, own permissions) > **resource** (one service, with a type, region, tier and permissions).
- **Azure portal** (portal.azure.com) for clicking; CLI or scripts for repeatable deployments.

## What an AI app on Azure needs
- **Security**: Microsoft Entra ID for identity and role-based access (RBAC); secrets such as API keys live in **Azure Key Vault**, fetched at run time with a **managed identity**, never in code or GitHub.
- **Hosting and scaling**: Azure App Service for web apps and APIs; Azure Kubernetes Service (AKS) for many containers. Scale out = more instances; scale up = bigger instance.
- **Data**: Azure SQL Database, Cosmos DB (global, real time), Azure Database for PostgreSQL. Data types: training, live input, outputs, app state, config, logs, security data.

## Microsoft Foundry
- Azure's PaaS for building, deploying and governing AI apps and agents. Built on Azure resources (compute, networking, identity, security), not separate from Azure.
- Four pillars: **Models** (a catalog of thousands: OpenAI GPT family, Anthropic Claude, Mistral, Cohere, Meta Llama, DeepSeek, Grok, Black Forest Labs, gated Hugging Face; leaderboards, playgrounds, deployment types standard, provisioned, batch), **Agents** (low-code or code-first, multi-agent, tool calling handled by the service), **Tools** (Foundry Tools: Speech, Vision, Language, Document Intelligence, Content Understanding and more), **Knowledge** (Foundry IQ, see 13-foundry-iq.md).
- **Foundry resource** = the Azure resource (model hosting, agent service, governance, monitoring, quotas). **Foundry project** = a workspace inside it (agents, evaluations, files, vector indexes, connections). One resource per team, many projects per use case.
- Workflow: create project > deploy a model from the catalog > try it in the Playground > call it from your own client app.
- Client app = what the user touches (collects input, sends request, shows output). Server = the model deployment (runs inference, applies instructions and safety, returns output).

## Endpoints
- An endpoint is the HTTPS address your code calls (REST, JSON in and out). Two common kinds: project endpoints and model endpoints.
- Authenticate with an API key or a Microsoft Entra ID token. Most developers use an SDK (Python, JavaScript, C#) rather than raw REST.

## Knowledge-check facts
- AI is the overarching goal; ML is a data-driven way to achieve it.
- Foundry is built on top of Azure and uses its resources.
- Endpoint = URL of the deployed model; key (kept as a secret in Key Vault) authenticates the call.
- Client application = the program the user interacts with that sends requests to the endpoint and shows results.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-with-ai-in-azure/ (units 1 to 8)
These notes summarize Microsoft Learn content as of December 2026.
