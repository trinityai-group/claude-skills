# Module: Develop an AI agent with the Microsoft Agent Framework

Module `develop-ai-agent-with-semantic-kernel` (old slug, content is now about the Microsoft Agent Framework), 7 units (intro, understand framework agents, create a Foundry agent, add tools, exercise, knowledge check, summary). Scenario: an agent that reads submitted expense data, formats a claim and emails it to the right people.

## What the framework is

- The **successor to both Semantic Kernel and AutoGen**, built by the same teams. AutoGen's simple agent abstractions plus Semantic Kernel's enterprise features (session state, type safety, middleware and filters, telemetry), plus **graph based workflows** for explicit multi agent orchestration.
- Every agent derives from one **Agent base class**, so the interface is the same whatever model provider sits underneath.

| Building block | Purpose |
|---|---|
| Model clients | One interface to many AI providers |
| Agent session | Built in conversation state across turns |
| Context providers | Plug in memory that surfaces relevant info |
| Function tools | Your functions, schema generated automatically |
| MCP clients | Discover tools at runtime over MCP |
| Middleware | Intercept, log or change agent actions before and after they run |
| Workflow orchestration | Sequential, concurrent, group chat, handoff (see `12-multi-agent-orchestration.md`) |

Every agent supports function calling, multi turn chat (local or service side history), structured (schema validated) outputs, streaming, and service provided tools where the provider has them.

## Providers

Only the Responses style providers keep **service side chat history**: Foundry Agent Service, Azure OpenAI Responses, OpenAI Responses. Chat Completions (Azure or OpenAI), Anthropic Claude, Amazon Bedrock, GitHub Copilot and Ollama keep history locally in the session. Switching provider changes only the client config. **Foundry is the recommended production provider** because the conversation survives restarts and scale out, and it adds MCP and Azure integration.

## Creating a Foundry agent, the steps

1. Foundry project with a deployed model; you need the **project endpoint** and **model deployment name**.
2. Auth with Azure credentials (`DefaultAzureCredential`, or `AzureCliCredential` in the labs). No keys or connection strings in code.
3. Create the **Foundry chat client** (credential, endpoint, model). It routes requests and manages service side sessions.
4. Create the **agent** with instructions and optional tools; schemas are generated for you.
5. Open a **session** (thread) and run the agent; the run coordinates tool calls and returns the answer.

Naming drift: the knowledge check uses the earlier names **`AzureAIAgentClient`** (client), **`ChatAgent`** (agent) and **`AgentThread`** (conversation state). The current lab code uses `FoundryChatClient` from `agent_framework.foundry`, `Agent` from `agent_framework`, and sessions. Same roles, newer names; check the installed package before writing code.

Shape of the current lab code (own paraphrase):

```python
from typing import Annotated
from pydantic import Field
from agent_framework import Agent, tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def send_claim(to: Annotated[str, Field(description="Recipient address")],
               subject: Annotated[str, Field(description="Email subject")],
               body: Annotated[str, Field(description="Itemised claim text")]) -> str:
    """Email an expense claim."""
    return "sent"

client = FoundryChatClient(project_endpoint=ep, model=deployment, credential=AzureCliCredential())
async with Agent(client=client, name="ExpenseAgent",
                 instructions="Build the claim and send it with the tool.",
                 tools=[send_claim]) as agent:
    reply = await agent.run(["Claim these expenses: ..."])
    print(reply.text)
```

- One `run` = one exchange. For a real conversation reuse the same **session** (thread). With Foundry the history is stored service side; with local providers it lives in the session object and is lost on restart.
- **Non streaming** returns a full response; **streaming** yields partial updates you iterate asynchronously. Both expose a `text` property with the combined answer.

## Tools

- **Service provided** (Foundry runs them): Code Interpreter, File Search, Web Search, hosted MCP tools, Azure AI Search through a connection, **Foundry Toolboxes** (named, versioned bundles of hosted tool configs). Some (AI Search, Bing grounding, SharePoint) are preview and may not work with other providers.
- **Custom function tools**: pass plain Python functions in `tools=[...]`. Describe them either with `Annotated[type, Field(description=...)]` on each parameter plus a docstring, or with the **`@tool` decorator** (explicit name, description, optional Pydantic schema).
- Several tools: just pass a list; the model picks, no routing code.
- **Tool approval**: `approval_mode` on `@tool` makes the agent pause for human confirmation before irreversible, costly or sensitive calls.
- **Agent as a tool**: wrap an inner agent as a function tool for an outer coordinating agent.
- Best practice: specific descriptions, annotate every parameter, return structured meaningful data, one job per tool, return an error message instead of raising so the model can recover.

## Knowledge check facts

- Steps: create an `AzureAIAgentClient`, define a `ChatAgent` with instructions and tools, create an `AgentThread` for the conversation.
- Conversation state and messages are held by the **AgentThread** (now the session).
- Custom functionality: Python functions with type annotations and descriptions passed to the agent's `tools` parameter (not portal connection strings, not model changes).

Sources: https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/ (units 1 to 7) · lab https://microsoftlearning.github.io/mslearn-ai-agents/Instructions/Exercises/07-agent-framework.html
These notes summarize Microsoft Learn content as of December 2026.
