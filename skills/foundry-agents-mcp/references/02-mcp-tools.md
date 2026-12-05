# Module: Integrate MCP tools with Azure AI agents

Intermediate module, 7 units (intro, tool discovery, server and client setup, Azure AI agents with MCP, 30 min exercise, assessment, summary). Scenario: a cosmetics retailer wants an inventory assistant that checks stock and weekly sales and recommends restock or clearance.

## Why MCP

- Agents need tools outside the model (APIs, databases, internal services). Hand-wiring each one gets messy as systems grow.
- MCP benefits:
  - **Dynamic tool discovery**: the agent gets a live list of tools with descriptions from a server. Integrate once, less maintenance than per-API code.
  - **Interoperability across LLMs**: swap or evaluate models without redoing integrations.
  - **Standardized security**: one consistent auth approach across MCP servers instead of a key scheme per API.
- Dynamic discovery means tools are added, updated or removed centrally without touching agent code, agents always get the latest tool version, and complexity moves into a dedicated service.
- Further benefits: scalability (no agent redeploy for new tools), modularity (agent just delegates), maintainability (one place to manage tools), flexibility (many tool types, complex workflows).

## Roles

- **MCP server**: a registry that hosts tool definitions. In Python, `FastMCP("name")` builds tool schemas from type hints and docstrings; functions marked with the `@mcp.tool` decorator become tools. Tools are an MCP primitive that exposes executable functions to clients. Definitions are served on request, so tools change without redeploying the agent.
- **MCP client**: the bridge between server and agent. It opens a client session, then:
  1. discovers tools with `session.list_tools()`,
  2. generates Python function stubs that wrap them,
  3. registers those functions with the agent.
- Invocation goes through `session.call_tool(tool_name, tool_args)`.

## Client-side integration pipeline

1. Server hosts tools decorated with `@mcp.tool`.
2. Client connects (lab: stdio transport, server launched as a subprocess via `stdio_client(server_params)`, then `ClientSession(read, write)` and `await session.initialize()`).
3. Client fetches tools with `await session.list_tools()`.
4. Each tool is wrapped in an **async** function that awaits `session.call_tool`. Async lets the agent call tools without blocking.
5. Wrappers become `FunctionTool` definitions (name, description, JSON schema parameters, `strict=True` in the lab).
6. The function tools go into the agent's tool list (lab: `project_client.agents.create_version(agent_name=..., definition=PromptAgentDefinition(model, instructions, tools))`).
7. Runtime loop: for each `function_call` item in the response, parse `item.arguments` with `json.loads`, await the wrapper, append a `function_call_output` with the same `call_id` and `result.content[0].text`, then send the list back with `previous_response_id` and the `agent_reference`.

Wrapper pattern (own wording of the lab idea):

```python
def make_wrapper(name):
    async def call(**kwargs):
        return await session.call_tool(name, kwargs)
    call.__name__ = name
    return call

wrappers = {t.name: make_wrapper(t.name) for t in tools}
```

Gotcha: start the FastMCP server with `mcp.run(show_banner=False)` when using stdio, otherwise the banner text breaks the protocol stream.

## Remote MCP servers with Foundry Agent Service

- With the built-in MCP tool you do not open a client session or write wrappers; the service calls tools automatically during a run. You can attach several servers as separate tools.
- Needs a remote MCP endpoint (examples: `https://api.githubcopilot.com/mcp/`, `https://learn.microsoft.com/api/mcp`) and an agent configured with the MCP tool.
- `MCPTool` parameters:
  - `server_label` unique id for the server (for example GitHub),
  - `server_url`,
  - `allowed_tools` optional list to restrict tools (an empty list means all tools),
  - `require_approval` optional: `always` (default, human approves every call) or `never`.
- Custom headers carry API keys, OAuth tokens or other server headers (module mentions `update_headers`). Current docs prefer storing credentials in a project connection and passing `project_connection_id`.
- Steps: create the MCPTool, apply headers, set approval mode, create the agent with the tool in its tools list, prompt the agent, read tool results in the response.
- Approval flow: an approval-required call returns an `mcp_approval_request` item (which server, which tool, which arguments). Reply with an `mcp_approval_response` holding `approval_request_id` and `approve` true or false. Loop because one answer can trigger more calls.

## Extra facts from the current Foundry MCP docs

- The agent runtime only accepts remote MCP endpoints. Host local servers on Azure Container Apps (any Linux container language, stateless, HTTP) or Azure Functions (streamable HTTP, key auth, no npx).
- Private MCP servers need Standard agent setup with private networking and a dedicated subnet.
- Non-streaming MCP calls time out at 100 seconds; use background mode or faster tools.
- "Invalid tool schema" comes from `anyOf`, `allOf` or multi-type parameters.
- Model never calls the tool: check instructions and that `server_label`, `server_url`, `allowed_tools` match the server.
- Agent stuck after approval: send the approval in the same conversation using the request item id.
- With the Microsoft Copilot harness, every response call needs a `conversation`, and `previous_response_id` is not supported.
- Security: Microsoft does not vet third-party MCP servers. Treat tool descriptions and outputs as untrusted (indirect prompt injection), require approval for write actions, log approvals and calls, prefer servers run by the provider itself rather than proxies.
- Foundry Toolboxes bundle many tools (web search, code interpreter, file search, AI Search, MCP, OpenAPI, agent-to-agent) behind one MCP endpoint with central auth.

## Exercise (lab) highlights

- Uses the Foundry Toolkit for VS Code, deploys a GPT model (Global Standard, high TPM), clones `MicrosoftLearning/mslearn-ai-agents`, folder `Labfiles/03-mcp-integration`, venv plus `pip install -r requirements.txt`, `.env` with project endpoint and deployment name, `az login`.
- Part 1: `agent.py` attaches `MCPTool(server_label="api-specs", server_url="https://learn.microsoft.com/api/mcp", require_approval="always")`, creates the agent version, a conversation, calls `responses.create` with the agent reference, runs the approval loop, prints the answer, deletes the agent version.
- Part 2: `server.py` (FastMCP "Inventory" with inventory and weekly sales tools) and `client.py` (stdio session, list tools, async wrappers, FunctionTool list, inventory agent whose instructions hold the restock and clearance thresholds, function-call loop).

## Knowledge-check facts

- MCP server role = hosts tool definitions and makes them discoverable by the client. It does not run the agent or route between agents.
- Client gets tools by calling `session.list_tools()`; not a static JSON file, not a WebSocket subscription.
- Wrap tools in async functions so the agent can invoke them without blocking.
- `require_approval` default is `always`.
- With Foundry's MCP tool you do not call `session.call_tool` yourself.

Sources: https://learn.microsoft.com/en-us/training/modules/connect-agent-to-mcp-tools/ (units 1-introduction, 2-understand-mcp-tool-discovery, 3-mcp-client-server-setup, 4-use-azure-ai-agents-with-mcp, 5-exercise, 6-knowledge-check, 7-summary) · lab https://microsoftlearning.github.io/mslearn-ai-agents/Instructions/Exercises/03-mcp-integration.html · docs https://learn.microsoft.com/en-us/azure/ai-foundry/agents/how-to/tools/model-context-protocol · https://modelcontextprotocol.io/introduction
These notes summarize Microsoft Learn content as of December 2026.
