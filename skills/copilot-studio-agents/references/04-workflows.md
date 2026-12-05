# 04 Workflows as agent tools (Copilot Studio)

Practitioner notes for the Learn module "Automate agent tasks with workflows in Copilot Studio".
Scope: agents built on the Microsoft Copilot harness (the new **Build** page that groups
instructions, knowledge, tools, skills, model and memory) calling a standalone workflow as a tool.

Running example used by the module: Contoso, maker Priya, a **Contoso Task Alert Agent** that
sends a task notification email through a workflow named **Send Task Notification Email**.

---

## 1. Agent reasoning vs deterministic workflow

Core idea: let the agent think, let the workflow act. The agent decides *whether* and *with what*
to act; the workflow does the action identically every time.

Use agent reasoning for:
- Answers that depend on context (for example "which tasks are overdue?").
- Summarising, classifying, comparing.
- Picking which tool fits the request.
- Collecting missing details from the user before an action.
- Adjusting tone and detail to the person asking.

Use a workflow when any of these is true:
- The action needs exact fields, a fixed format or a fixed step order.
- It goes through a connector to send something, or to create, update or read a record.
- Fixed validation, approval or business rules apply.
- The user must confirm before it runs.
- You need a consistent, auditable execution record (compliance).

Quick comparison:

| Aspect | Agent reasoning | Workflow |
| --- | --- | --- |
| Output | Varies with context and model | Same steps, same shape every time |
| Input | Copes with vague or partial input | Needs defined inputs |
| Transparency | Harder to predict | Steps visible in the designer |
| Audit trail | Conversation history | Workflow activity, per step, timestamped |
| Good at | Reasoning, summarising, choosing | Sending, creating, updating |

Combined pattern (the normal case):
1. Agent talks, gathers details, decides a notification is warranted.
2. Agent calls the workflow with those details as typed inputs.
3. Workflow executes the same way every time and returns a result.
4. Agent turns the result into a reply to the user.

Rule of thumb: if letting the model write the email freely could change the format, drop a field
or guess the recipient, move that step into a workflow.

---

## 2. Input/output contract design

Define the contract before you open the designer. Every agent-callable workflow has two fixed steps:
- **When an agent calls the flow** (trigger): declares the inputs the agent sends.
- **Respond to the agent** (response): declares the outputs returned to the agent.

Connector actions sit between them. Trigger inputs are usable in those actions as *dynamic content*.

### Trigger inputs
For each input give:
- **Input name**: short noun phrase, for example `Recipient Email`, `Task Title`, `Due Date`.
- **Description**: one plain sentence on meaning and expected format. The agent reads this to find
  the value in the conversation or to ask the user for it. This is the main lever on input quality.

Input types available: **Text** (names, emails, free text), **Number**, **Boolean**,
**Date and time**, **File** (binary attachments for file-capable connectors).

Example contract (all **Text**):

| Input | Description (paraphrased) |
| --- | --- |
| Recipient Email | Full work or school email of the person to notify; must not be guessed or inferred |
| Task Title | Short title of the task |
| Task Details | Brief description of the task with relevant context |
| Due Date | Due date exactly as the user said it, e.g. October 15, 2026 |

Why Due Date is Text: avoids date parsing and format problems; the value drops straight into the body.

### Response outputs
Each output has an **Output name** plus either a static value or dynamic content.
Typical pair:
- `Status` (Text, static `Email sent`) so the agent knows it completed.
- `Confirmation` (Text, built from dynamic content, e.g. "Task notification sent to: " + Recipient Email)
  so the agent has something concrete to tell the user.

### Contract hygiene
- A description like `Email address` is too thin. Say purpose, context and format, and add
  "do not guess" where guessing is dangerous.
- Only include inputs the workflow truly needs. If the template never changes, hard-code it in the
  connector action rather than exposing a template input.
- Minimal plus well described means fewer missing or misread values.

---

## 3. Build and publish a standalone workflow (Workflows experience)

A standalone workflow lives on its own in the environment; publish once, attach to many agents.

Steps:
1. In Copilot Studio left nav select **Workflows** (lists workflows in the current environment with status).
2. Select **New workflow**.
3. Make sure the canvas has **When an agent calls the flow** and **Respond to the agent**.
4. Open the trigger, use **+ Add an input** for each contract input: choose type (e.g. **Text**),
   enter **Input name** exactly as in the contract, enter **Description**.
5. Name it: **Overview** tab > **Details** section > **Edit** > set **Workflow name**
   (e.g. `Send Task Notification Email`) and **Description** (what it does and when to use it) > **Save**.
   Name and description show in the tool catalog and influence agent selection.
6. Back on the **Designer** tab select **Save draft**.
7. Add the connector action, map dynamic content, configure response outputs (sections 4 and below).
8. In **Respond to the agent** settings, under **Networking**, keep **Asynchronous response** = **Off**.
9. **Save draft**, then **Publish**.

Status lifecycle: **Draft** -> **Publishing** -> **Ready** (usable as a tool) or **Error** (publish failed).
Only **Ready** workflows show up when adding tools to an agent.

If it does not appear in the tool list, check:
- It uses **When an agent calls the flow** and **Respond to the agent**.
- **Asynchronous response** is **Off**.
- It is published and **Ready**.

Time limit: agent-callable workflows must answer in real time, within the **100-second action limit**.
Keep only what the agent needs before **Respond to the agent**; speed up slow connector calls; never
put a possibly long approval before the response.

Environment and ALM: workflows are stored in the current Power Platform environment. If your org
requires solutions, set the right solution context before creating, or move it into a solution after.

After any later change: save and publish again before retesting the agent.

---

## 4. Connector actions and dynamic content

### Add an action
1. Select the **+** between **When an agent calls the flow** and **Respond to the agent**.
2. Search `Outlook` or `Send an email`.
3. Pick **Office 365 Outlook** > **Send an email (V2)**.
4. Sign in if prompted with an M365 account that has a mailbox and can send mail.

### Map dynamic content
- **To**: dynamic content picker > **Recipient Email**.
- **Subject**: static `Task notification:` + **Task Title**.
- **Body**: static labels plus inputs, for example lines for Task, Details, Due date, and a footer
  saying which agent sent it. Each placeholder is replaced by a dynamic content reference.

Sending identity: the connection on **Send an email (V2)** decides which mailbox sends. A creator
connection sends from the maker's mailbox. For production, agree with the admin on a service
account or shared mailbox.

### Remove an action
- Select the action card > **Delete** icon (top right of the card).
- Deleting an action deletes its outputs too, so any later field or expression referencing it
  becomes a broken reference. Find and fix those errors before saving or publishing.
- Never delete **When an agent calls the flow** or **Respond to the agent**.
- Then **Save draft**, test the affected path, **Publish** again.

### Configure the response
In **Respond to the agent**:
1. **Text** output `Status` = `Email sent`.
2. **Text** output `Confirmation` = `Task notification sent to:` + **Recipient Email**.
3. Confirm **Networking** > **Asynchronous response** = **Off**.

---

## 5. Add the workflow to an agent as a tool

Only published, **Ready** workflows in the same environment can be added.

1. Open the agent > **Build** tab > **Tools** section > **Add a tool** dialog.
2. Select the **Workflows** filter, pick the workflow.
3. In **Tools**, select it to open the configuration panel.

Configure:
- **Name**: verb phrase, e.g. `Send task notification email` (clearer than the internal name).
- **Description**: what it does, when to use it, what it needs. This is the single most important
  field for tool selection; vague text leads to wrong tool or missed calls.
- **Inputs**: each trigger input has **Fill using**:
  - **Dynamically fill with AI**: value comes from the conversation; the agent uses the input
    description and asks the user if missing before calling.
  - **Custom value**: fixed constant (region, template ID, etc.).
  For the notification case all four inputs use **Dynamically fill with AI**.
  If an input description is weak, fix it in the workflow trigger and republish.
- **Outputs**: verify `Status` and `Confirmation` are listed; tell the agent in its instructions to
  relay the result.

Reference the tool in **Instructions** (on **Build**), using the exact tool name, e.g. "when the user
asks to send a task notification and all details are confirmed, use the Send task notification email
tool". Exact names help the agent map requests to the tool. Then select **Save**.

---

## 6. End-user confirmation

In the tool configuration panel: **Permissions** dropdown > **Ask for approval**.
The alternative, **Always allow**, runs without the approval step.

Use **Ask for approval** when the tool:
- Sends a message or email to someone else.
- Creates or changes a record in a system of record.
- Is hard or impossible to undo.

Behaviour: agent shows a confirmation, waits. Approve -> workflow runs. Cancel -> agent acknowledges,
nothing runs. Add an instruction asking the agent to summarise recipient and task details before
asking for approval so the user knows exactly what will happen.

---

## 7. Testing paths and diagnosis

Write success criteria first, for example: agent asks for missing inputs before confirming; the
confirmation shows what will happen; after approval the email arrives with correct subject, body,
format; reply uses workflow outputs; on cancel no email is sent.

### Designer test scopes
- **Node test**: select one action, open its **Test** tab (or play button), give sample upstream
  values, run, read **Output**. Runs only that action against the live connector. Does not publish.
- **Whole-workflow test**: **Test** in the top command bar, enter trigger inputs, **Run**, inspect
  the run in the **Activity** panel. May auto save and publish before running.
- Both hit live connectors and can send real mail: use a test mailbox and dummy data.

### The four paths (run all before release)
1. **Success**: in **Preview**, new conversation, give all four details. Watch tool selection ->
   input extraction -> confirmation -> run -> reply built from `Status`/`Confirmation`. Check the inbox.
2. **Missing information**: e.g. only a task title. Agent must ask for recipient and due date rather
   than guess, then confirm, then run. If it calls with empty or wrong values, sharpen input descriptions.
3. **Cancellation**: full details, then decline at the prompt. Expect a clean acknowledgement, no
   email, agent still usable. If it sends anyway or loops, check **Permissions** = **Ask for approval**.
4. **Controlled failure**: whole-workflow test in the designer with **Recipient Email** set to an
   invalid string. If input validation blocks it, read the validation message (no run is created).
   If it runs, **Send an email (V2)** should fail and the workflow must not report success.
   Do this in the designer, not via the agent, so you don't teach the agent to accept bad addresses.

### Reading workflow activity (run history)
1. **Workflows** in left nav > open the workflow.
2. **Activity** panel > filter by **Failed**.
3. Select the run; the canvas shows step-by-step details.
4. Find the failing step: it shows the inputs it received and the connector error.
Use it to confirm inputs, classify the cause (bad input, connection error, connector service problem),
and decide whether to tighten input descriptions. Afterwards re-run the success path with valid data.

In **Preview**, expand a turn's activity details to see which tool was chosen, inputs sent and outputs
received, without opening the designer.

### Symptom table

| Symptom | Likely cause | Look at |
| --- | --- | --- |
| Workflow never selected | Tool name/description vague or overlaps another tool | Tool description |
| Called with missing/wrong input | Input description not specific enough | Input description |
| No confirmation shown | Permission allows run without approval | **Permissions** -> **Ask for approval** |
| Runs but no email | Connection error, bad recipient, connector issue | **Activity** panel, connector action details |
| Status **Error** | Publish or connector auth problem | **Overview** tab, connection settings |

Wrong tool picked most often means a description that is too broad; compare it with the user's
message and with other tools' descriptions.

---

## 8. Copilot Credit notes

This module does not state Copilot Credit rates or billing rules for workflow runs. Do not quote
numbers from it. Practical guidance consistent with the module: designer tests and Preview runs
execute real connector actions, so keep test runs deliberate, and check current Copilot Studio
licensing and billing docs (or the admin) for how agent tool calls and workflow runs are metered.

---

## 9. Exercise walkthrough (condensed, about 55 minutes)

The Learn unit only gives the goal; the steps below follow units 3 to 5.
1. Create the **Contoso Task Alert Agent** (Copilot harness agent).
2. **Workflows** > **New workflow**; trigger **When an agent calls the flow** with four **Text** inputs:
   Recipient Email, Task Title, Task Details, Due Date (with strong descriptions).
3. **Overview** > **Details** > **Edit**: name `Send Task Notification Email`, add description, **Save**.
4. Add **Office 365 Outlook** > **Send an email (V2)**; map To, Subject, Body with dynamic content.
5. **Respond to the agent**: `Status` = `Email sent`, `Confirmation` = text + Recipient Email;
   **Asynchronous response** **Off**.
6. **Save draft** > **Publish**; wait for **Ready**.
7. Agent **Build** > **Tools** > **Add a tool** > **Workflows** filter > add it. Set tool name and
   description, all inputs **Dynamically fill with AI**, **Permissions** = **Ask for approval**,
   verify outputs.
8. Update **Instructions** with the exact tool name and a "summarise before approval" step; **Save**.
9. Run success, missing-information, cancellation and controlled-failure tests; inspect **Activity**.

---

## 10. Gotchas

- Draft workflows are invisible to agents; publish and wait for **Ready**.
- **Asynchronous response** must stay **Off**, otherwise the workflow is not offered as a tool.
- 100-second limit: no long approvals or slow calls before **Respond to the agent**.
- Deleting an action silently breaks later dynamic content references; fix before save/publish.
- Every workflow edit needs save plus publish before the agent sees it.
- Fixing an input description means editing the workflow trigger and republishing.
- Creator connection = email sent from your own mailbox; plan a service or shared mailbox for prod.
- Designer tests use live connectors and can send real email; whole-workflow test may auto publish.
- Solution-aware orgs: set solution context first or move the workflow later.
- Tool description beats everything else for selection; use exact tool names in instructions.

---

## 11. Knowledge-check facts

1. Same formatted email every time regardless of phrasing -> use a workflow with defined inputs that
   calls the Outlook connector action (not agent reasoning, not a knowledge source holding a template).
2. Recipient Email described only as "Email address" and agent passes wrong/incomplete values -> the
   description lacks format and context, so the agent cannot reliably pick the right value.
3. Tool runs without asking approval -> check the **Permissions** dropdown and select **Ask for approval** first.
4. Failure at **Send an email (V2)** with inputs confirmed correct -> inspect the connector action's
   connection settings and the failed step's error details (not tool description, not switching to **Custom value**).

Other testable facts from the units:
- Agent-callable workflow = **When an agent calls the flow** + **Respond to the agent**, actions between.
- Status path: **Draft** -> **Publishing** -> **Ready** or **Error**.
- **Fill using** options: **Dynamically fill with AI** or **Custom value**.
- **Permissions** options: **Ask for approval** or **Always allow**.
- Failed runs: **Activity** panel filtered by **Failed**.
- Four test paths: success, missing information, cancellation, controlled failure.

---

Sources:
- https://learn.microsoft.com/en-us/training/modules/automate-agent-tasks-workflows-copilot-studio/1-introduction/
- https://learn.microsoft.com/en-us/training/modules/automate-agent-tasks-workflows-copilot-studio/2-plan-workflow-automation/
- https://learn.microsoft.com/en-us/training/modules/automate-agent-tasks-workflows-copilot-studio/3-build-publish-standalone-workflow/
- https://learn.microsoft.com/en-us/training/modules/automate-agent-tasks-workflows-copilot-studio/4-add-configure-workflow-tool/
- https://learn.microsoft.com/en-us/training/modules/automate-agent-tasks-workflows-copilot-studio/5-test-troubleshoot-workflow/
- https://learn.microsoft.com/en-us/training/modules/automate-agent-tasks-workflows-copilot-studio/6-exercise-create-task-notification-agent/
- https://learn.microsoft.com/en-us/training/modules/automate-agent-tasks-workflows-copilot-studio/7-knowledge-check/
- https://learn.microsoft.com/en-us/training/modules/automate-agent-tasks-workflows-copilot-studio/8-summary/

These notes are a summary of Microsoft Learn content as of December 2026.
