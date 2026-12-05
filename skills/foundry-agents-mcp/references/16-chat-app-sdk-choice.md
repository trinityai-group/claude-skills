# Module: Develop a generative AI chat app with Microsoft Foundry (path version)

Module `foundry-sdk`, 8 units (intro, model playground, choose endpoint and SDK, Responses API, ChatCompletions API, exercise, knowledge check, summary). The chat loop, `previous_response_id`, streaming and async basics are already in `03-foundry-sdk-chat-app.md` and SKILL.md Workflow B. This file keeps only what that module adds.

## Playground to code

The model playground has a **Code** button that writes a sample for the current session, with a choice of API (Responses or ChatCompletions), language and SDK, prefilled with your endpoint, deployment and settings. Loop: explore, generate code, adapt, return to the playground for new ideas.

## Two endpoints, two SDKs

| | Project endpoint | Azure OpenAI endpoint |
|---|---|---|
| Shape | `https://<resource>.services.ai.azure.com/api/projects/<project>` | `https://<resource>.openai.azure.com/openai/v1/` |
| SDK | Foundry SDK (`azure-ai-projects`, which pulls in `openai` and `azure-identity`) | OpenAI SDK (`openai`, plus `azure-identity` for tokens) |
| Client | `AIProjectClient(...).get_openai_client()` | `OpenAI(base_url=..., api_key=token_provider or key)` |

Choose the **Foundry SDK** when you need Agent Service, tool approvals, cloud evaluations, tracing, connections, datasets and indexes, governance, or non OpenAI "Foundry direct" models. Choose the **OpenAI SDK** for maximum OpenAI compatibility, portability of existing code and plain inference. You can mix both in one app: Foundry SDK for project features, OpenAI SDK for inference.

Auth options on the OpenAI client: Entra token provider (recommended), API key (keep in Key Vault, never in code), or `OPENAI_BASE_URL` plus `OPENAI_API_KEY` env vars with a bare `OpenAI()`. `AzureOpenAI(azure_endpoint=..., api_version=...)` exists only for when you need a specific dated Azure OpenAI API version.

## Responses API details worth keeping

- Recommended for new work; merges ChatCompletions and Assistants patterns; works with Foundry direct models too (for example a Phi deployment name in `model`).
- Response object fields: `output_text`, `id`, `status`, `usage` (input, output, total tokens), `model`.
- Parameters: `instructions`, `temperature` (0 to 2), `max_output_tokens`, `top_p`.
- **Manual chaining** instead of `previous_response_id`: keep a list of input items, append `response.output` after each call, then append the next user message. Use it to prune context, choose what to keep, or persist history in a database.
- `client.responses.retrieve(response_id)` fetches an earlier stored response.
- Context cost: every request re-sends instructions, the prompt, history, tool schemas, tool outputs and retrieved documents. Stateful chaining saves code, not tokens.
- Async only pays off when calls overlap: run several prompts with `asyncio.gather`; a single awaited call is no faster than sync.

## ChatCompletions

Still common for maintenance and cross platform code. Stateless: you keep the `messages` list (system, user, assistant) and resend it every turn; read `choices[0].message.content`.

Sources: https://learn.microsoft.com/en-us/training/modules/foundry-sdk/ (units 01-introduction, 02-chat-playground, 03-microsoft-foundry-sdk, 04-responses-api, 05-openai-api, 06-exercise)
These notes summarize Microsoft Learn content as of December 2026.
