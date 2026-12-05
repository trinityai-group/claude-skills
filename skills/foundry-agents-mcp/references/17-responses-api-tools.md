# Module: Develop generative AI apps that use tools

Module `use-generative-ai-tools`, 9 units (intro, what are tools, code_interpreter, web_search, file_search, function, exercise, assessment, summary). Here the **client app** passes tools on each Responses API call; nothing is persisted. It is the step before agents, where model, instructions and tools are saved together (see `05-agent-service-portal-vscode.md`, `06-custom-tools.md`). Not to be confused with "Foundry Tools", the prebuilt Azure AI APIs.

## Basics

- Deploy a catalog model with the **tool calling** capability.
- Pass `tools=[{...}, {...}]` to `responses.create`. The model decides whether and which tool to use; steer it through `instructions` and tool selection settings.
- Why tools: live data, actions in other systems, grounding to cut invented facts, reuse of existing business logic, multi step chains.

## The four built in tool types

| Tool | Definition | Good for | Limits |
|---|---|---|---|
| `code_interpreter` | `{"type": "code_interpreter", "container": {"type": "auto"}}` | Maths, data analysis on CSV or JSON, format conversion, quick prototypes | Sandboxed, no internet, time and memory caps, some libraries missing |
| `web_search` | `{"type": "web_search"}` | Current events, pricing, policy changes, fact checks | Only public indexable pages, mixed source quality, answers change between runs, regional or policy blocks |
| `file_search` | `{"type": "file_search", "vector_store_ids": [vs.id]}` | Q&A over your own PDFs, manuals, contracts | Quality depends on documents and chunking; big mixed stores blur results; re-index after edits |
| `function` | `{"type": "function", "name": ..., "description": ..., "parameters": {...}}` | Your APIs, databases, workflow triggers | Model only asks; your code runs it; arguments can be wrong |

Tips per tool:
- Code interpreter: models often know it as the "python tool", so say that in instructions. pandas, numpy, matplotlib are preinstalled; the model sees errors and retries. Check generated code before trusting results.
- Web search: put time words or date ranges in the prompt, ask for reputable or official sources, ask for short answers, verify high stakes claims, watch latency.
- File search: `vs = client.vector_stores.create(name=...)`, then `client.vector_stores.files.upload_and_poll(vector_store_id=vs.id, file=open(path, "rb"))`. Add `include=["file_search_call.results"]` while developing to see which chunks matched. Keep one store per domain (HR, legal, finance). For many large stores across many agents, move to Foundry IQ (`07-foundry-iq.md`).

## Function calling loop

1. Keep a message list starting with a `developer` (system) message; append each user message.
2. Call `responses.create(model=..., input=messages, tools=function_tools)`.
3. Append `response.output` to the list.
4. For each output item with `type == "function_call"`, run your matching function (parse `item.arguments` JSON), then append `{"type": "function_call_output", "call_id": item.call_id, "output": result}`.
5. Call `responses.create` again with the same list and tools; print `output_text`. Prompts that need no tool skip steps 4 and 5.

Function tool rules: small single purpose functions, validate every argument, return readable error text the model can reason about, log calls and latency, require explicit authorisation for high impact actions.

## Exercise

Deploy a model in Foundry and build a chat app that grounds its answers with `file_search` over a few supplied files.

Sources: https://learn.microsoft.com/en-us/training/modules/use-generative-ai-tools/ (units 01-introduction, 02-what-are-tools, 03-code-interpreter, 04-web-search, 05-file-search, 06-function, 07-exercise)
These notes summarize Microsoft Learn content as of December 2026.
