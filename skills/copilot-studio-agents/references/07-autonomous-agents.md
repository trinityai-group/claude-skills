# 07 Autonomous agents: event triggers, agent flows, MCP actions, testing

Practitioner notes from the Learn module "Make your agent autonomous in Copilot Studio - Online workshop"
(path "Enhance agents with autonomous capabilities"), plus the agent-flow material from the tools workshop.
Scenario: the Contoso Coffee support agent answers "Order status" emails on its own by reading the
Dataverse **Machine Orders** table and replying through Outlook.

Items marked [not in path] come from general Copilot Studio product knowledge, not from these modules
(the path does not teach Ask for approval, multistage approvals, deep reasoning, governance or billing).
Verify them in current docs.

## 1. What an autonomous trigger is

- A trigger lets the agent act with nobody chatting: it reacts to an outside event instead of a user message.
  Examples: a Dataverse row added, an email arriving in Outlook, an approval being submitted.
- **Hard requirement: generative orchestration must be on.** Classic agents cannot have triggers.
- Mechanics: the event fires a connector trigger (built on Power Automate behind the scenes). It sends a
  **trigger payload** to the agent. The payload carries the event data (sender, subject, body, row fields)
  plus any event-specific instructions you wrote into it.
- The agent then follows two layers of guidance:
  - the **trigger definition**: which event, which filters, what goes into the payload;
  - the **agent instructions**: on Overview, and optionally inside the trigger itself.
- The agent can only use the tools, knowledge and permissions you gave it. Triggers do not add abilities;
  they just let existing tools run without a user prompt.
- Typical pattern: trigger (event) + instructions (what to do) + tools (how to act) + knowledge (what to look up).

## 2. Setting up a trigger (exact UI flow)

1. Agent **Overview** > **Triggers** section > **+ Add trigger**.
2. In **Add trigger**, pick the connector trigger, e.g. **When a new email arrives (V3)** (Office 365 Outlook)
   > **Next**.
3. Set the trigger **Name** (for example `Order Status email arrives`), confirm the connection is valid and points
   at the mailbox to watch > **Next**.
4. Configure parameters. Email example: **Folder** = Inbox (folder picker icon), **Subject Filter** = `Order status`.
   Filters here are your first line of defence against the agent acting on irrelevant events.
5. Optionally fill the additional instructions / payload message shown in the same window. This is the message
   the agent receives every time the trigger fires.
6. **Create trigger**.
7. Add matching guidance in Overview **Instructions** and **Save**, e.g.
   "When [Order Status email arrives] is triggered: look up the order by the Order ID in the email in the
   Machine Orders data, include status, requested by, price, created on; reply to the triggering email with
   the Email Management MCP Server."

### Writing trigger instructions well
- Name the trigger in the instruction so the orchestrator ties the rule to the event.
- Say exactly which payload field holds the key (Order ID in the body, sender address for the reply).
- Name the knowledge source and the tool to use, in order.
- Say what to do when data is missing or ambiguous (for example flag the email for a human instead of guessing).
- Keep the trigger filter tight (folder, subject, table and column conditions) so the agent is not woken for noise.

## 3. Giving the agent an action channel: Outlook MCP

1. **Tools** > **+ Add a tool** > **Model Context Protocol** tab > **Email Management MCP Server**.
2. **Create new connection** > **Create** (green check = valid). This mailbox is the one used to draft and send.
3. **Add** (or Add and configure). In the config page open **Additional details** and set
   **Credentials to use** = **Maker-provided credentials**. Reason: an autonomous run has no end user to sign in,
   and replies must come from the company mailbox, not the customer's.
4. Review the **Tools** list the server brings in, then **Save**.

Tools included automatically (Microsoft Graph under the hood):
- **SendEmail**: new outbound message.
- **ReplyToEmail**: reply inside the existing thread.
- **GetEmail**: read one message to extract details.
- **ListEmails**: find messages by folder, sender, subject.
- **FlagEmail**: mark for human follow-up.
- **ForwardEmail**: escalate to another person or queue.

A useful escalation chain: ListEmails > GetEmail > ReplyToEmail, and FlagEmail or ForwardEmail when a human is needed.

## 4. Agent flows as autonomous tools

- An agent flow is a Power Automate flow owned by the agent: trigger **When an agent calls the flow** with typed
  inputs, your steps, then **Respond to the agent**. Build from **Tools** > **+ Add a tool** > **Workflows**.
- Publish the flow, then back on the agent give it a **Name**, a **Description** and a **Completion** setting.
- Deterministic steps (Dataverse updates, approvals, notifications) belong in agent flows; the agent decides
  when to call them, the flow guarantees how it runs.
- Full cancellation-flow lab steps are in reference 06, section 6, Lab C.

## 5. Human in the loop and approvals [not in path]

- Not covered by this path. Product options to look up:
  - Inside an agent flow, the Approvals connector actions such as **Start and wait for an approval**, or the
    agent-flow **Run a multistage approval** step (stages can be human or AI), pause the run until a decision.
  - In topics or flows, request-for-information style steps that send a form to a person and wait.
- Rule of thumb: any autonomous action that spends money, deletes data, or sends something externally on a
  sensitive matter should either pass through an approval step or be limited to drafting plus **FlagEmail**.
- Long waits happen in the flow, so the agent turn is not blocked; keep approval flows in agent flows, not prompts.

## 6. Testing autonomous runs

- Normal production path: publish the agent, then it reacts to events by itself.
- Lab path keeps the agent unpublished and uses the trigger test:
  1. Create a real event: send yourself an email with subject `Order status` and a body asking about a real
     Order ID (the Machine Orders table must already contain a record; use the Machine Ordering app if not).
  2. Overview > **Triggers** > **flask icon** next to the trigger.
  3. In **Test your trigger**, pick the latest trigger instance (refresh if none) > **Start testing**.
  4. The **Activity map** opens beside the test pane and shows each step: knowledge lookup, tool calls, inputs, outputs.
  5. Check Outlook for the agent's reply.
- Every new trigger needs a first run so its connection is allowed before it works unattended.
- Lab-tenant LabAdmin accounts may get the send denied; the drafted reply still appears above the denial.
- After go-live, watch the **Activity** page for autonomous runs (date, summary, status, channel).

## 7. Deep reasoning [not in path]
Not mentioned in these modules. In product, a reasoning model option can be enabled under the agent's generative AI
settings and invoked from instructions with a reason keyword for harder multi-step judgement. Check current docs and
licensing before using it in a trigger, since every autonomous run spends capacity.

## 8. Governance and costs [mostly not in path]
- From the path: autonomous behaviour runs on the author's connections and tools; agents act only within what the
  author grants. **Maker-provided credentials** mean the agent acts with the maker's mailbox and data rights.
- [not in path] Autonomous triggers consume Copilot Studio capacity (messages or credits) per run, including runs
  that end up doing nothing, so tight filters save money. Admins can restrict connectors with data policies (DLP)
  per environment, and triggers using blocked connectors will not run.
- Use a service mailbox and a dedicated environment for production autonomous agents, not a person's account.
- Keep the agent unpublished while testing so real events do not fire it early.

## Gotchas
- No generative orchestration, no triggers.
- Trigger fires but nothing happens: check the instruction names the trigger, the tool is attached, and the
  connection got its first-run approval.
- End user credentials on a tool used by a trigger will fail; there is no user in an autonomous run.
- Loose filters (whole inbox, no subject filter) wake the agent for every email and burn capacity; and reply-all loops
  are possible if the agent's own sent mail lands in the watched folder.
- Unpublished agents only react through the manual trigger test.
- The test needs real data; no matching Order ID means the reply has nothing to say.
- The agent may draft from knowledge rather than a live query; for exact status use a Dataverse knowledge source or a flow.

## Knowledge-check facts
- The main purpose of autonomous triggers is to activate the agent automatically when specific events happen, such as a new Dataverse row.
- The logic of an autonomous trigger is configured with **Microsoft Power Automate** (behind the scenes).
- An email arriving in Outlook is a valid trigger event (logging in to a PC or minimizing Copilot Chat are not).
- The message the agent receives when the trigger fires is defined in the **trigger payload** message while configuring the trigger (not in Topics or Analytics).
- Triggers are only available when generative orchestration is enabled.
- Triggers can be extended with tools so the agent takes action on the event, not just reads it.

Sources: https://learn.microsoft.com/en-us/training/paths/enhance-autonomous-agents/ ; https://learn.microsoft.com/en-us/training/modules/autonomous-agents-online-workshop/ (units introduction, autonomous-triggers, email-trigger, check, summary) ; https://learn.microsoft.com/en-us/training/modules/copilot-tools-online-workshop/agent-flows

These notes are a summary of Microsoft Learn content as of December 2026.
