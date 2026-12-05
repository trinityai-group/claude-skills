# Module: Discover and connect agents with the A2A protocol

Module `discover-agents-with-a2a`, 8 units (intro, define an A2A agent, agent executor, host an A2A server, connect to an A2A agent, exercise, assessment, summary). Scenario: a technical writer's routing agent sends a topic to a remote **title agent**, passes the title to a remote **outline agent**, returns the outline.

## What A2A is

- **Agent to Agent** protocol: a standard for agents (possibly from different vendors or platforms) to discover each other, share context, call each other's capabilities and exchange results.
- Advantages: cross platform collaboration; each agent runs its own model (pick or fine tune per agent); **standard web auth**, because A2A defines no auth of its own, agents declare schemes such as OAuth 2.0 or API keys in their card.
- MCP versus A2A in one line: MCP connects an agent to **tools**; A2A connects an agent to **other agents**.

## Agent skill

One capability the agent offers. Fields: **id**, **name**, **description**, **tags**, **examples** (sample prompts), **input and output modes** (text, JSON). Example: `generate_blog_title`.

## Agent card

The agent's digital business card, fetched by clients and routers:
- identity: name, description, version,
- **supported interfaces**: one or more endpoints, each with URL, protocol binding (JSON-RPC, gRPC or HTTP/REST) and protocol version,
- **capabilities**: streaming, push notifications, extended card,
- default input and output modes,
- **skills** list,
- **security** schemes it accepts.

Served at the well known path **`/.well-known/agent-card.json`**. An **extended card** with more detail can be offered to authenticated callers. The card never holds secrets.

## Agent executor

The bridge between the protocol and your logic; the only server part that knows how your agent works.
- **execute**: read the request through **`RequestContext`**, do the work, push results (messages, task updates, artifacts) onto the **`EventQueue`**.
- **cancel**: stop a running task; a simple agent may just say it is not supported.
- Wrapping a Foundry or Agent Framework agent: use a **`TaskUpdater`** to mark the task submitted then working, convert the A2A message into agent input, run the agent and **stream each update back as an artifact**, then mark it **complete** (or failed on error).

## Hosting the server

Three parts:
1. **Agent card** exposed at the well known endpoint.
2. **Request handler** that routes requests to the executor's execute or cancel and tracks the task lifecycle in a **task store** (needed even for simple agents: tasks, streaming, resubscribe).
3. **Server application**: Starlette app with routes for the card and A2A messages, run by an ASGI server such as **Uvicorn** on a port.

Order: define skills and card > build the request handler (executor + task store + card) > add routes > start Uvicorn. Smoke test: `curl http://localhost:<port>/.well-known/agent-card.json`.

## Client side

1. Know the server **base URL**.
2. Fetch the **agent card** from the well known path (lab: `A2ACardResolver(...).get_agent_card()`).
3. Initialise the client with the card.
4. Send messages with a role and content, each request with a unique ID: **non streaming** (wait for the full reply) or **streaming** (partial results, good for long tasks).
5. Handle both reply types: **direct messages** or **task objects** that need follow up status or result calls (and can be cancelled).

## Remote agent as a tool (the routing pattern)

A routing agent resolves each remote agent's card, connects (lab: `A2AAgent(name=card.name, description=card.description, agent_card=card, url=url)`) and exposes it as a tool (`remote.as_tool()`). Tool name and description come from the card, so the router's model decides which agent to call. For multi step requests it chains them, feeding the title agent's result to the outline agent.

Lab layout for reference: `agent_definitions.py`, `agent_executor.py`, `a2a_server.py` (one server per agent type), `routing_client.py`, `run_all.py`.

## Knowledge check facts

- A2A server's job: host the agent over HTTP, expose its agent card and pass incoming requests to the executor (not run business logic itself, not cache replies).
- Agent executor: processes incoming requests and produces responses or events.
- Agent card: metadata about skills, capabilities and endpoints (not an API key store, not a dashboard).

Sources: https://learn.microsoft.com/en-us/training/modules/discover-agents-with-a2a/ (units 1 to 8) · lab https://microsoftlearning.github.io/mslearn-ai-agents/Instructions/Exercises/09-multi-remote-agents-with-a2a.html
These notes summarize Microsoft Learn content as of December 2026.
