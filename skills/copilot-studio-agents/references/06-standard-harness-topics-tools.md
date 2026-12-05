# 06 Standard harness: topics, knowledge, orchestration and tools

Practitioner notes from the Learn path "Enhance agents with autonomous capabilities", modules
"Build an initial agent with Microsoft Copilot Studio" and "Use tools in Copilot Studio - Online workshop".
Workshop scenario: **Contoso Coffee** support agent with a Dataverse **Machine Orders** table
(from the "Agents in a Day" solution).

Items marked [not in path] come from general Copilot Studio product knowledge, not from these modules.
Verify them in the current docs before relying on them.

## 1. Creating the agent

- Portal: `https://copilotstudio.microsoft.com`. Pick the right environment first with the
  **Environment selector** (top right). An environment holds agents, data, apps and flows.
  Default environment is fine for learning; real work belongs in a dedicated environment
  (create one in the Power Platform admin center).
- Trial needs a Microsoft 365 license first, then **Start free** and **Start free trial**.
- Create path: **Create** (left nav) then **New agent**. Two ways in:
  - Describe it in plain language in the conversational builder; the right side shows what it has gathered;
    type `Confirm` to accept a suggested name, then **Create**.
  - **Skip to configure**, then set name and **Language** and **Create**.
- First agent in a new environment can take up to about 15 minutes to provision; later ones are quicker.
- Templates exist (for example Team Navigator, Safe Travels, Weather Check) and ship with topics,
  actions and knowledge already wired.
- The **Agents** list ellipsis menu gives open, export, delete.

### Main agent pages (classic labels used in the module)
- **Overview**: details, instructions, knowledge, tools, triggers, publish status.
- **Knowledge**: grounding sources.
- **Topics**: authored conversation paths.
- **Tools** (older UI said **Actions**): connectors, flows, prompts, MCP and so on.
- **Activity**: recent runs with date, summary, status, channel.
- **Analytics**: **Summary**, **Customer satisfaction**, **Sessions**, **Billing**, **Boost conversations**.
- **Channels**: where the agent is exposed.

## 2. Topics, trigger phrases and NLU

- Built-in NLU: you train a classic topic simply by listing **trigger phrases**; no separate NLU service.
- Entities (standard and custom) can be pulled out of user messages and stored in **variables**.
- Overlapping topics cause disambiguation ("Did you mean X or Y?"). Use **Topic Overlap Detection**
  and you can hide topics from the Did You Mean prompt.
- **Conversational boosting** system topic fires on unknown intent (no other topic matched) and holds the
  **Create generative answers** node. Open its properties via the pencil to choose sources,
  **Content moderation** level, and save the answer to a variable.
- Under generative orchestration the trigger node on a topic becomes **Triggered by agent**: the topic is
  picked by its description, not by phrase matching. Converting an agent rewrites triggers automatically.
  Write topic descriptions as carefully as you would write tool descriptions.

## 3. Knowledge and generative answers

- Two flavours: your own sources, and general model knowledge. Toggle **Allow the AI to use its own general
  knowledge** in the Overview Knowledge section. Turn it off when answers must come only from your data.
- Add via **Knowledge** then **+ Add knowledge**: **Public websites**, **Upload files** (click to browse),
  SharePoint, OneDrive, Dataverse tables and more. A source must show **Ready** before it is used.
- Answers come back with citations.
- Recommended rollout: launch with generative answers, watch analytics, then author dedicated topics only
  for the most frequent or most important questions.

## 4. Orchestration modes

| | Classic | Generative (default for new agents) |
|---|---|---|
| Topic choice | trigger phrase match | description-based, can pick several |
| Tools | only called from inside a topic | chosen by the agent at runtime |
| Knowledge | fallback, or called inside a topic | chosen alongside tools and topics |
| Missing info | you author **Question** nodes | agent generates the questions itself |
| Replies | you author **Message** nodes | agent writes the reply |
| Multi-intent | no | yes, runs selections in sequence |
| Event triggers | no | yes (required for autonomy) |

- Switch: **Orchestration** toggle in Overview **Details**, or **Settings** then **Generative AI**.
- Selection signals, most important first: the description of each topic, tool or knowledge source; then
  names; then input and output parameter names and descriptions.
- Classic usually only appears in old Power Virtual Agents era bots.

## 5. Tools

A tool is a reusable capability stored in a tools registry, so one tool can be attached to several agents.

| Type (UI name) | What it is for |
|---|---|
| **Prebuilt** / connector | Power Platform connector actions (Teams, Outlook, SharePoint, MSN Weather...) |
| **Prompt** | AI Builder style prompt: transform text, documents, images, data with its own instructions |
| **Agent flow** (Add tool window may label it **Workflows** or **Agent workflows**) | Power Automate cloud flow for back-end steps, approvals, notifications, Dataverse writes |
| **Custom connector** | services outside Power Platform and Dataverse |
| **REST API** | your own internal API logic |
| **Model Context Protocol (MCP)** | attach an MCP server, all its tools come in together |
| **Computer Use** | agent gets a virtual machine for RPA on legacy apps and browsing |

Adding a tool: **Tools** page, **+ Add a tool**, pick a tile or a connector, create or confirm the
connection, then **Add** or **Add and configure**. Tools can also be added from Overview.

### Tool configuration that matters
- **Details**: **Name** and **Description**. The description is what the orchestrator reads; write when to use it.
- **Inputs** [not in path for the label, verify]: each input has a **Fill using** choice:
  - **Dynamically fill with AI** (default): the agent extracts the value from the conversation or asks for it.
  - **Custom value**: a fixed value or a variable/formula you set, never asked from the user.
  Rule of thumb: fix anything that is policy or locale (units, region, mailbox, table), let AI fill what the user
  naturally says (city, order number). The weather lab shows the cost of leaving everything AI-filled: the agent
  had to ask for the unit system too.
- **Completion**, **After running**: **Write the response with generative AI**, **Send specific response**
  (then **Message to display**), and other options such as an adaptive card or no response. Use a fixed message
  for confirmations of side effects.
- **Additional details**, **Credentials to use**: **End user credentials** (acts as the person chatting; each user
  must connect) or **Maker-provided credentials** (acts as the author's connection; needed for autonomous runs and
  shared mailboxes). Choose deliberately; maker credentials mean every user borrows the author's access.
- First call of a connector in test may say additional permissions are required: **Connect** in chat, open
  **Manage your connections**, **Connect**, **Submit**, then **Retry** in the chat.

### Wiring a tool into instructions
In Overview **Instructions** (pencil), type `/` to open the dynamic content menu and insert the tool by name, e.g.
"When a user wants to cancel an order: use [Order Cancellation Flow]". Then **Save**.

## 6. Lab steps

### Lab A: generative answers + first connector action (module 1)
1. Overview: turn off general knowledge, **Continue**.
2. **Knowledge** > **+ Add knowledge** > **Public websites** > add the Learn Copilot Studio URL > **Add**.
3. Test pane: ask something new; the **Create generative answers** node lights up in Conversational boosting.
4. Upload the workshop PDF via **Upload files**; wait for **Ready**; ask about it; check citation.
5. Turn **Orchestration** to Enabled; open **Greeting** topic; see **Triggered by agent**.
6. Add tool **Get forecast for today** (MSN Weather) > **Next** > **Next** > **Finish**. Test "What's the weather".

### Lab B: prompt tool (Customer Issue Prompt)
1. **Tools** > **+ Add a tool** > **Prompt** (under Create new).
2. Rename to `Customer Issue Prompt`.
3. **Instructions** area: **+ Add content** > **Text** input, **Name** `Customer Issue`, give **Sample data**, **Close**.
4. Write instructions that reference the input and ask for an empathetic reply pointing to the support site.
5. **Test** shows the **Model response** using the sample data; you can also change the model here.
6. **Save** > **Add and configure**.
7. Overview instructions: "When a user presents an issue with a machine: use [Customer Issue Prompt]" via `/`.
8. Test; the activity map shows the captured input and the prompt output.

### Lab C: agent flow (Order Cancellation Flow)
1. **Tools** > **+ Add a tool** > **Workflows** (new agent flow). Designer opens with **When an agent calls the flow**
   and **Respond to the agent**.
2. On the trigger: **+ Add an input** > **Number**, name `Order ID` (the column is text but holds digits).
3. Add **Microsoft Dataverse** **List rows**; connection with OAuth (allow pop-ups). **Table name** Machine Orders.
   **Filter rows** `ppcat_orderid eq '<Order ID>'` using the lightning bolt dynamic content between the quotes.
   Use the column logical name.
4. Add **Update a row**, same table. **Row ID** via the fx editor: first item of List rows body/value, then its
   primary key column. Under **Advanced parameters** > **Show all**, set **Order Status** = Canceled.
5. **Publish** the flow, then **Go back to agent**. It appears as **Untitled** on Tools.
6. Set **Name** `Order Cancellation Flow`, a clear **Description**, **Completion** > **Send specific response**
   with a confirmation message, **Save**.
7. Reference it in instructions with `/`. Test: ask to cancel, give an Order ID, confirm the row changed.

## 7. Testing and publishing

- **Test** pane (top right). Ellipsis > **Track between topics** shows the path. **Refresh** resets conversation and
  variables. The activity map shows each tool call with inputs and outputs.
- **Publish** > **Publish**. Takes minutes; applies to every connected channel. Status appears at the bottom of Overview.
- Channels need at least one publish first. Teams: **Channels** > **Microsoft Teams** > **Turn on Teams**.
- **Demo website** (ellipsis next to **Settings**) lets unlicensed people try the published version, but only when
  **Settings** > **Security** > **Authentication** is **No authentication**. Never do that on an agent with
  private knowledge or write tools.
- Share for co-authoring: ellipsis > **Share** (users or security groups).

## 8. Analytics quick reference
Total sessions, Engagement rate, Resolution rate, Escalation rate, Abandon rate (no activity within 1 hour), CSAT (1 to 5).
**Sessions** download: last 28 days only, 7 days per download, CSV with transcript and outcome.

## 9. Child vs connected agents [not in path]
These modules do not teach multi-agent setups. Product rules of thumb:
- **Child agent**: lives inside the parent agent, shares its settings and connections, cannot be reused by
  others. Use for a focused sub-task with its own instructions and tools to keep the parent's tool list short.
- **Connected agent**: a separate, published agent in the same environment that has the setting allowing other
  agents to connect to it turned on. Has its own knowledge, tools, owners and lifecycle. Use when another team
  owns it, when it is reused by several parents, or when it needs different settings or authentication.
- Both need generative orchestration, and both are chosen by their description just like tools.

## Gotchas
- Wrong environment is the most common cause of "my agent or table is missing".
- Tools only fire reliably when their **Description** says when to use them; the instructions reference via `/` helps.
- Flow input type must match what the agent can extract (Number for an all-digit ID even if the column is text).
- A newly published agent flow shows up as **Untitled**; rename it or the orchestrator gets no signal.
- Dataverse filters use logical column names, and text values need single quotes.
- Locale can break pasted fx expressions; rebuild with the expression editor and dynamic content.
- Connections created in test belong to the maker; check **Credentials to use** before publishing.
- Demo website and **No authentication** expose the agent publicly.
- Knowledge sources not in **Ready** state are silently ignored.

## Knowledge-check facts
- Generative answers can use a public-facing website as a source (not an on-premises Excel file or a OneDrive-hosted PDF in that question's framing).
- Copilot in Copilot Studio exists to help create agents using natural language.
- The feature that answers from multiple sources without authoring topics is **Generative Answers**.
- You test an agent by selecting the **Test** button in the top right.
- Generative orchestration lets the agent pick the best combination of topics, tools and knowledge per query.
- Classic orchestration is the mode where you explicitly define when tools or topics are used.
- Tools let the agent run real-time tasks through connectors, flows or AI Builder prompts.
- A prompt tool generates a dynamic AI response from user-provided input.

Sources: https://learn.microsoft.com/en-us/training/paths/enhance-autonomous-agents/ ; https://learn.microsoft.com/en-us/training/modules/create-copilots-copilot-studio/ (units introduction, copilot-creation, copilot-creation-with-natural, copilot-generative-answers, copilot-deploy, check, summary) ; https://learn.microsoft.com/en-us/training/modules/copilot-tools-online-workshop/ (units introduction, tools-overview, prompt-tool, agent-flows, check, summary)

These notes are a summary of Microsoft Learn content as of December 2026.
