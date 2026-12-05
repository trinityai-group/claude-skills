# Module: Build agent driven workflows in Microsoft Foundry

Module `build-agent-workflows-microsoft-foundry`, 11 units (intro, understand workflows, patterns, create workflows, add agents, Power Fx, maintain, use in code, exercise, assessment, summary). Scenario: a SaaS support team triages a stream of tickets (billing, API errors, how to) with several agents, branching logic and human escalation instead of one do everything agent.

## What a workflow is

- A **declarative, visual** orchestration (a workflow agent, defined in YAML underneath). You describe steps and conditions; the platform runs them and keeps state.
- Built from connected **nodes**. Some call agents, some branch, some move data, some talk to the user.
- Reason to use one: coordinate specialised agents (classify, decide, resolve) and add oversight, such as pausing for a human when confidence is low.

## Patterns offered as templates

| Pattern | Shape | Good for |
|---|---|---|
| **Sequential** | Fixed order, each output feeds the next | Pipelines: validate, enrich, answer. Best starting point |
| **Human in the loop** | Workflow asks a question, waits, resumes on the reply | Approvals, confirmations, missing context |
| **Group chat** | Control passes between agents based on context or rules | Several specialists collaborating on complex or multi domain requests |

## Node types

| Group | Nodes | Role |
|---|---|---|
| **Invoke** (agent node) | Invoke agent | Call an existing project agent or create one inline. Returns free text or **structured output** (JSON) |
| **Flow** | **If/Else**, **Go To**, **For Each** | Branch on a condition, jump to a node, loop over a list |
| **Data transformation** | **Set Variable**, **Reset Variable**, **Parse value** | Store, clear, extract or convert values |
| **Basic chat** | Send message, ask question | Talk to the user, capture replies into variables |
| **End** | End | Finish, optionally return a result or status |

- **Variables** are the shared state between nodes: agent results and user answers land in variables and drive later decisions.
- The canvas does **not autosave**. Save often; every save is a version.
- Workflows run in a chat context, so you can test them in the chat window and watch the path taken.

## Agents inside a workflow

- Add with an **Invoke agent** node. Its editor configures tools, knowledge bases, memory and guardrails for that agent.
- Context (user input, earlier variables) is passed in; the reply comes back for later nodes.
- Reuse agents across workflows (one classifier, many resolvers) for modular design.
- **Structured outputs**: set a response format such as a JSON schema in the **Details** tab parameters of the Invoke agent editor. Predictable fields (category, confidence) make routing reliable.
- Save the output into a variable in the node's **Action settings**.

## Power Fx, the glue

Excel like expressions used in conditions, variable assignments and loops. Two variable scopes: **System** (conversation context such as last message, user info) and **Local** (`Local.X`, created during the run).

Handy formulas: `Upper(Local.Input)`, `Lower(...)`, `Len(...)`, `Local.Confidence > 0.8`, `If(Local.Confidence > 0.8, "Proceed", "Escalate")`, `Sum(Local.ItemList, Amount)`, `Count(Local.ItemList)`, `IsBlank(Local.Input)`, `IsEmpty(Local.ItemList)`, `ForAll(Local.ItemList, Upper(Name))`, `Concatenate(Local.FirstName, " ", Local.LastName)`.

Typical triage design: For Each ticket > Invoke classifier agent (JSON: category, confidence) > Set Variable > If/Else on `Local.Confidence > 0.8` > route to the matching resolver agent, else ask a human or escalate.

## Maintaining workflows

- Canvas and **YAML** are two views of the same thing; edits in one show in the other. YAML suits source control and advanced settings.
- Each save makes an **immutable version**: compare, roll back, see who changed what.
- Attach **notes** to nodes to explain decisions and variable use.
- Prune unused nodes, handle structured outputs consistently, document, use version history.

## Calling a workflow from code

A saved workflow is invoked by name like an agent, through the project's OpenAI client:

```python
conv = openai_client.conversations.create()
stream = openai_client.responses.create(
    conversation=conv.id,
    extra_body={"agent": {"name": "triage-workflow", "type": "agent_reference"}},
    input="Users can't reset their password from the mobile app.",
    stream=True)
for event in stream:
    if event.type == "response.output_item.done" and event.item.type == ItemType.WORKFLOW_ACTION:
        print(event.item.action_id, event.item.status)     # progress per action
    elif event.type == "response.completed":
        print(event.response.output)                       # final text items
```

- `input` can be a question, a ticket, a data payload or an empty string just to start it.
- Events: `response.completed` (finished), `response.output_item.done` (one item, such as a workflow action, done). You can also skip streaming and read the final response.
- Human in the loop: when the workflow pauses, send another message into the same conversation to resume.
- You can download the YAML from the portal and keep it in your repo.
- Uses: web apps, REST APIs and microservices, batch runs, automated tests in CI/CD, custom UIs.

## Knowledge check facts

- The node that calls an AI agent is the **agent node** (Invoke agent), not a logic or data node.
- Processing many tickets without duplicating nodes: **For Each**.
- Structured agent outputs give predictable data that is stored in variables, tested in conditions and used to trigger steps (they do not replace loops or If/Else).

Sources: https://learn.microsoft.com/en-us/training/modules/build-agent-workflows-microsoft-foundry/ (units 1 to 11)
These notes summarize Microsoft Learn content as of December 2026.
