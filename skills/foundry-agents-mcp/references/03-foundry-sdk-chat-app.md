# Module: Develop an AI app with the Microsoft Foundry SDK (path APL-3030)

The learning path "Develop a generative AI chat app using the Microsoft Foundry SDK" holds one module with 7 units (intro, what the SDK is, project connections, chat client, 30 min exercise, assessment, summary). It prepares for the Applied Skill of the same name. The module text was written while the SDK was in public preview, so details shift.

## The SDK

- Foundry has a REST API plus language SDKs. The core package is **Azure AI Projects**: Python `azure-ai-projects` (PyPI), .NET `Azure.AI.Projects` (NuGet), JavaScript `@azure/ai-projects` (npm). Each SDK evolves on its own schedule.
- Install: `pip install azure-ai-projects azure-identity` (plus `openai` for chat).
- A project exposes several endpoints:
  - the **project endpoint** (connections, agents, models in the Foundry resource), found on the project Overview or Home page,
  - an **Azure OpenAI** endpoint,
  - a **Foundry Tools** endpoint (Vision, Language and so on).
- `AIProjectClient(credential=DefaultAzureCredential(), endpoint=project_endpoint)` is the programmatic proxy for the project. Run inside an authenticated Azure session (`az login`).

## Connections

- Projects have connected resources at the parent (Foundry resource or hub) level and project level: Azure Storage, Azure AI Search, Azure OpenAI, other Foundry resources.
- `project_client.connections.list()` returns connection objects; filter with `connection_type=ConnectionType.AZURE_OPEN_AI` and similar enum values.
- `project_client.connections.get(connection_name, include_credentials=True)` returns one connection, including credentials (for example an API key) when the flag is true. Use those properties to call the connected service with its own library.
- Print `connection.name` and `connection.type` to inventory a project.

## Chat client

- Two ways to reach a deployed model: the Azure OpenAI SDK directly (key or Entra ID auth) or the Foundry SDK, which hands you an already authenticated OpenAI client via `project_client.get_openai_client(...)` (the module shows an `api_version` argument).
- That client can chat with any model deployed in the project's Foundry resource, including non-OpenAI models such as Phi. Switching models is just changing the deployment name.
- Chat Completions shape: `chat.completions.create(model=deployment, messages=[system, user])`, read `choices[0].message.content`.
- Responses shape: `responses.create(model=deployment, instructions=..., input=text)`, read `output_text`.

## Exercise (lab) highlights

- Deploy a GPT model in a new Foundry project, copy the **Azure OpenAI endpoint** (not the project endpoint) for this lab, use Entra ID auth.
- Repo `microsoftlearning/mslearn-ai-studio`, folder `labfiles/foundry-chat/python/chat-app`, venv on Python 3.13, `pip install -r requirements.txt`, set endpoint and `MODEL_DEPLOYMENT` in `.env`, `az login` (`--tenant` if needed), `python chat-app.py`.
- Client: `OpenAI(base_url=endpoint, api_key=get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default"))`.
- Progression the lab walks through:
  1. Chat Completions with a fixed system message plus the current user message (no memory).
  2. Responses API with `instructions` and `input` (still no memory; a follow-up question loses context).
  3. History: keep `last_response_id`, pass `previous_response_id=last_response_id`, store `response.id` after each turn. Follow-ups now work.
  4. Streaming: `stream=True`, print deltas from `response.output_text.delta` events, capture the id from `response.completed`.
  5. Async: `AsyncOpenAI` with `azure.identity.aio` credential and token provider, `await async_client.responses.create(...)`, `await credential.close()` in `finally`.
- Clean up the resource group afterwards.

## Knowledge-check facts

- The class that proxies a project = `AIProjectClient` (not ConnectionProperties, not ChatCompletionsClient).
- Value needed to build it = the **project endpoint** (not an OpenAI key, not the subscription id).
- SDK to chat with a model deployed in a Foundry resource = **Azure OpenAI** (OpenAI client), not Azure Machine Learning or Azure Language.
- `include_credentials` on `connections.get` defaults to true.
- Applied Skill lab checks: prepare and deploy a model, build a chat app with the SDK, implement chat history.

Sources: https://learn.microsoft.com/en-us/training/paths/apl-3030/ · https://learn.microsoft.com/en-us/training/modules/ai-foundry-sdk/ (units 01-introduction, 02-azure-ai-foundry-sdk, 03-connections, 04-chat-client, 05-exercise, 06-knowledge-check, 07-summary) · lab https://microsoftlearning.github.io/mslearn-ai-studio/Instructions/Exercises/03-foundry-sdk.html
These notes summarize Microsoft Learn content as of December 2026.
