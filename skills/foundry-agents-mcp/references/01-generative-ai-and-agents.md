# Module: Get started with generative AI and agents in Azure

Beginner module, 7 units (intro, models, using a model, creating an agent, 35 min exercise, knowledge check, summary). Focus: model catalog, deployment, playground, agents, calling an agent from code.

## Models and the model catalog

- LLMs are the base of generative AI. Small models suit light apps (phones); domain models suit specialised work.
- Foundry needs an Azure subscription. It bundles a model catalog, deployment options and governance.
- The **model catalog** is a central hub to discover, filter (source, capability, inference task), compare and test models from many providers. It is not Microsoft-only.
- Two groups:
  - **Sold directly by Azure**: hosted by Microsoft under Microsoft Product Terms, tight Azure integration, enterprise SLAs, built-in security and compliance.
  - **Partners and community**: open-source or vendor-hosted, good for experiments and niche tasks.
- Frontier families listed: Microsoft MAI, OpenAI GPT, Anthropic Claude.
- Each catalog entry offers a description and capabilities, benchmarks, supported tasks and fine-tuning options, and responsible AI docs (model cards, limits). Compare on quality, safety and cost.
- Some models are limited by region and quota.

## Deployment

- Deploying turns a model into a callable service with a stable, secure endpoint, consistent performance, and controls against misuse.
- Settings: **deployment type** (for example standard, global batch, regional provisioned throughput; tied to throughput and data processing location), **model version**, **tokens per minute (TPM)**.
- A token is the smallest unit a model reads (word, subword, character, punctuation).
- TPM sets capacity and derived limits such as requests per minute. Higher TPM means more throughput. Image and specialised models may use capacity units instead.
- Throttling protects the service when limits are hit. Large prompts and high max output tokens burn TPM faster. Fix: lower max tokens or reduce concurrent requests.
- On deploy, Foundry allocates compute, creates an endpoint callable through the OpenAI Responses API, locks configuration (version, safety settings) and turns on monitoring (usage, latency, errors, cost).

## Using a model

- The **playground** is for trying prompts, comparing models and capturing settings before writing code.
- Key parameters: **temperature** (creative vs deterministic), **max output tokens** (caps length, affects token use and throttling).
- **Instructions** (system prompt) set behaviour, tone, tools and limits; the **user prompt** is the end user's request.
- Minimal client pattern from the module: OpenAI SDK, `base_url` set to the Azure OpenAI endpoint plus `/openai`, an API key from env vars, `client.responses.create(model=<deployment>, input=[system msg, user msg], max_output_tokens=..., temperature=...)`, print `response.output_text`. Key auth works for model deployments; prefer Entra ID.

## Agents

- An agent packages three things: a **model**, **instructions**, **tools**. Optional knowledge sources too.
- Agents can call tools on their own, break goals into steps, hold working memory in a conversation, and emit structured output.
- Model vs agent: the model is the intelligence; the agent is a reusable, task-focused worker built on it.
- Tool examples: Code Interpreter (data analysis, files), knowledge sources and web search, custom functions or APIs. Tools let the agent act on systems, run workflows and plug into enterprise apps.
- Calling from code uses the **Foundry Projects SDK** and the **Project API**: connect with `AIProjectClient` (project endpoint + `DefaultAzureCredential`), get an OpenAI client bound to the agent, create a conversation, call `responses.create`, read `output_text`. Install `azure-ai-projects>=2.1.0`.
- Two calling styles seen in the material:
  - `project_client.get_openai_client(agent_name="name")` with `allow_preview=True` on the project client, then `responses.create(conversation=conv.id, input=[...])`.
  - `project_client.get_openai_client()` then `responses.create(..., extra_body={"agent_reference": {"name": agent.name, "type": "agent_reference"}})`. This is the line that targets the agent rather than a model deployment.

## Exercise (lab) highlights

- Create a project at ai.azure.com (unique name, Foundry resource, resource group, recommended region).
- Catalog, search a small GPT model, Deploy with defaults; the model playground opens.
- Show that the playground keeps chat history (follow-up with a pronoun works) and that **New chat** clears it.
- Write instructions that restrict the model to one domain, then test an off-topic question that it should refuse.
- Under Tools, add **Web search**, ask a location question.
- **Save as agent**. The **YAML** tab shows model, instructions, reasoning settings and tools (tools can appear as an `mcp` toolbox entry with `require_approval: never`).
- **Publish > Preview web app** gives a shareable test chat. **Continue in code** shows sample Python. Key auth is not supported for agents; use Entra ID.
- **Monitor** tab: overview metrics and token usage (some metrics need Application Insights). **Cost** tab: token usage per day. Project level **Cost Control** tab sets spending thresholds for project and agents.
- Clean up by deleting the resource group.

## Knowledge-check facts

- Model catalog = central hub to discover, filter, compare and test models from multiple providers.
- Playground benefit = test prompts, compare models, capture settings to reuse in code. It does not deploy for you or write the system prompt for you.
- Publishing an agent = it becomes a managed Azure resource with a stable endpoint you can share and integrate without exposing the project or source. It does not make running free and does not remove the Project API.
- The call that targets a published agent is the `responses.create` call carrying the agent reference in `extra_body` (type `agent_reference`), not `get_openai_client()` alone and not `agents.get`.
- Agent = model + instructions + tools.
- Throttling fix = lower max tokens or concurrency, or raise TPM.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-with-generative-ai-and-agents/ (units 1-introduction, 2-generative-ai-models, 3-using-generative-ai-models, 4-creating-an-agent, 6-exercise, 7-knowledge-check, 8-summary) · lab https://microsoftlearning.github.io/mslearn-ai-fundamentals/Instructions/Exercises/02a-generative-ai.html
These notes summarize Microsoft Learn content as of December 2026.
