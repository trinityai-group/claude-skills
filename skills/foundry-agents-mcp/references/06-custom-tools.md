# Module: Build agents with custom tools

Module `build-agent-with-custom-tools`, 7 units (intro, why custom tools, options, how to integrate, exercise, assessment, summary). Scenario: a retailer's support team drowns in repeat questions; an FAQ agent with an order lookup tool takes the routine load.

## Why custom tools

- Built in tools (knowledge, code interpreter, web) cover a lot, but some actions need your own code, a third party service or an internal API that a model cannot do alone.
- Gains: productivity (automate repeat steps), accuracy (deterministic, consistent output), fit to the business.
- Flow: user asks something, agent sees a tool whose description matches, calls it, gets the result, answers. Example: ski resort weather through a weather API tool.
- Example uses: CRM lookups and refunds for support, stock checks and reorders for manufacturing, appointment slots and reminders for healthcare, ticket triage for IT helpdesk, course suggestions from an LMS.

## The four custom tool options

| Option | What it is | Pick it when |
|---|---|---|
| **Function calling** (`FunctionTool`) | You describe a function (name, description, JSON schema). The model returns which function to call and with what arguments; your app runs it | The logic is a local function in your app code |
| **Azure Functions** (`AzureFunctionTool`) | Serverless function reached through triggers and bindings (lab example: storage queue in, storage queue out) | Event driven or already deployed serverless logic |
| **OpenAPI tool** (`OpenApiTool`) | Point the agent at an OpenAPI 3.0 spec; Foundry maps parameters and parses responses | An existing HTTP API has a spec |
| **Azure Logic Apps** | Low code workflow connectors | Business users already automate with Logic Apps |

Do not confuse with **Code Interpreter**: that is a built in sandbox where the model writes and runs its own Python. It is not how you expose your own function.

## Function calling, shape of the code

```python
tool = FunctionTool(
    name="recent_snowfall",
    description="Get recent snowfall totals for a city.",
    parameters={"type": "object",
                "properties": {"location": {"type": "string", "description": "City name"}},
                "required": ["location"], "additionalProperties": False},
    strict=True)
agent = project_client.agents.create_version(
    agent_name="snowfall-agent",
    definition=PromptAgentDefinition(model=deployment,
        instructions="Weather assistant. Use the functions to answer.", tools=[tool]))
```

The service does not run your function. Your loop reads `function_call` items, runs the Python function with `json.loads(item.arguments)`, and sends back a `function_call_output` with the same `call_id` (same loop as in `02-mcp-tools.md`).

## Azure Functions tool

`AzureFunctionTool(azure_function=AzureFunctionDefinition(input_binding=..., output_binding=..., function=AzureFunctionDefinitionFunction(name, description, parameters)))`. Bindings use `AzureFunctionStorageQueue(queue_name, queue_service_endpoint)`. The agent drops a message on the input queue; the function's queue trigger runs it and writes the result to the output queue, which the agent reads. Triggers decide when a function runs; bindings connect it to inputs and outputs without plumbing code.

## OpenAPI tool

- Save the spec as JSON, load it (lab uses `jsonref.loads` so `$ref` links resolve), wrap it: `OpenApiTool(openapi=OpenApiFunctionDefinition(name, spec, description, auth=OpenApiAnonymousAuthDetails()))`.
- Auth types supported: **anonymous**, **API key** (through a project connection), **managed identity**.
- Give each operation a clear `operationId` and parameter descriptions; the model reads them. Tip from the module's sample: a description such as "always use value j1" steers fixed parameters.

## Key idea

Tool use is declarative. You never write `if user asks X call Y`. Meaningful names, good descriptions and clean parameter schemas let the agent decide when and how to call each tool.

## Knowledge check facts

- Custom tools are callable functions that extend what an agent can do (not VS Code extensions, not fine tuned models).
- To use an OpenAPI 3.0 web service, add it as an OpenAPI specification tool in the agent definition (not by pasting its schema into instructions, not by rewriting it as hardcoded Python).
- A local function in your app code is exposed through function calling (not Code Interpreter, not Azure Functions).

Sources: https://learn.microsoft.com/en-us/training/modules/build-agent-with-custom-tools/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
