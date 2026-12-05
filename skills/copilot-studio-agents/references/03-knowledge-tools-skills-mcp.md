# 03 Knowledge, tools, skills and MCP (agents on the Microsoft Copilot harness)

Practitioner notes for the Microsoft Learn module "Ground and extend agents with knowledge, tools, and skills" (Copilot Studio, agents powered by the **Microsoft Copilot harness**). Written in our own words.

Scope of the module: pick a model, set moderation, add knowledge, configure a connector tool, connect an existing MCP server, add or create a skill, test in **Preview**, refine. Building or debugging custom MCP servers and custom auth is explicitly out of scope.

Cost note: building and testing harness agents can burn **Copilot Credits** even before publishing. Confirm the environment has approved access and credit capacity first. The exercise also needs a SharePoint site where you can create a list and permission to use the SharePoint connector.

---

## 1. Concepts: which building block answers which question

| Block | Question it answers | What it is |
| --- | --- | --- |
| **Knowledge** | Which approved information should the agent use? | Files, public websites, SharePoint, Dataverse, other supported sources. Grounds answers. |
| **Tools** | What live data to fetch, or what action to take? | Callable actions: connector tools, MCP servers, workflow tools. |
| **Skills** | How should one specific kind of task be done? | Reusable Markdown instructions, loaded only when a request matches the skill description. |
| **Connected agents** | Which specialist agent should take this request? | A separate agent with its own instructions, knowledge, tools, owner and publish lifecycle. |

- Grounding = tying the answer to an approved source instead of the model's general knowledge.
- Agent level instructions still own role, boundaries, tone. A skill adds focused guidance on top; it never replaces them.
- On the **Build** page you see instructions, skills, tools, knowledge and connected agents side by side.

### Three tool types (all live under **Tools**)

| Type | Pick it when |
| --- | --- |
| **Connector tool** | An existing Power Platform connector action already does the job and you want to configure it directly in this agent. |
| **Model Context Protocol (MCP) server** | The org offers a shared, centrally managed set of tools and data used by several agents. |
| **Workflow tool** | A multi-step process or business rules must run the same way every time. A workflow is both something you build and a tool type the agent calls. |

### Decision order for tools

1. Existing connector does it? Start there.
2. Several fixed steps or rules? Workflow tool.
3. Org runs a shared MCP server with the capability? Use the server.
4. A separately owned, reusable specialist agent already covers the domain? Connect that agent.
5. Needs custom sign-in or server config? Go to the admin, developer or integration owner.

Example mapping: read one SharePoint list = connector tool. Read items, apply approval rules, create a request, return a request number = workflow tool. Shared inventory, reservation and ordering for many agents = MCP server.

### Connected agents vs child agents vs multi-agent

- **Multi-agent solution** = the architecture (several agents collaborate). Child agents and connected agents are two ways to build it.
- **Connected agent**: separate agent the main agent invokes. Can be another Copilot Studio agent, a Microsoft Foundry agent, an Agent2Agent (A2A) agent, or a Microsoft 365 Agents SDK agent. Use it when the capability needs its own management or is reused by several main agents.
- **Child agent**: lives inside its parent, organizes specialist instructions, knowledge and tools, but is not published or managed on its own.
- Copilot Studio to Copilot Studio connection rules: both agents on the Microsoft Copilot harness, same environment, connected agent published and available to connect, and owned by or shared with the maker who wires it up.
- End users: sharing the main agent is enough for it to call connected agents on their behalf. The connected agent does not need to be shared with each end user. The maker still needs ownership or shared access.
- Invoke permission is not data permission. With **User authentication** a tool runs with the caller's credentials. With **Agent author authentication** it runs with the author's credentials and can return data the user could not see themselves. Do not use "leave the connected agent unshared" as a data control; review tool auth and connection permissions instead.
- Routing uses the connected agent's name and description plus the message, conversation context and main agent instructions. Give each one a specific, non-overlapping description; test both "should delegate" and "should stay in main agent" prompts.

### Smallest suitable block rule

- No tool if static knowledge answers it.
- No workflow if one connector action finishes it.
- No connected agent if one agent can own the info and actions without messy routing or a separate lifecycle need.
- No long procedure in global instructions if a skill can hold it.
- Start with the one block that meets the need; add more only when testing proves the need.

---

## 2. Model selection and content moderation

Set both before you take a test baseline, because they change overall behaviour.

**Model**
- **Build** tab, **Model** list in the components panel, choose, **Save**.
- Model drives reasoning depth, quality, speed and consumption.
- Production agents: use a generally available model. Preview and experimental models can vary in quality, latency, availability and cost.
- Changing the model means rerunning your representative tests; same instructions can behave differently.

**Content moderation**
- Designer toolbar **More options** (**...**), **Settings**, **AI & behavior**, **Moderation level**.
- Levels: **Minimum**, **Low**, **Medium**, **High**, **Maximum**. Pick per audience and org policy, then save.
- Higher = stricter filtering. Moderation does not replace explicit scope, refusal, escalation and confirmation instructions. Retest boundary cases after changing it.

---

## 3. Knowledge

### Source types

| Source | Best for |
| --- | --- |
| **Uploaded file** | A focused doc or small set the maker controls. |
| **Public website** | Public info from a specific domain. |
| **SharePoint** | Org docs and sites that must respect the signed-in user's permissions. |
| **Dataverse** | Structured table data, reached through Dataverse search. |

- What you can add depends on environment, licensing and policy. Check **Add knowledge** before planning.
- Prefer a few trusted sources. Overlapping, conflicting or stale sources make retrieval worse.

### Permissions

- Uploaded files: the uploaded copy is knowledge for the agent; original document permissions do not follow it. Only upload what suits the agent's audience.
- SharePoint and Dataverse: access depends on source permissions plus configured auth. Test with representative user accounts before publishing.
- Dataverse knowledge needs Dataverse search enabled, **Authenticate with Microsoft**, and permission on the underlying data. If tables do not show, ask the admin.

### Names and descriptions

- Manage under **Build** tab, **Knowledge** section.
- Each source gets a specific name and a description that says: what content it holds, what questions it answers, its authority or scope, and what it does NOT contain.
- Good pattern: "approved equipment standards by role, location and accessibility need; no stock levels". Bad: "Equipment document".

### Web search behaviour

- Web search lets the agent top up configured knowledge with the open public web. Broader, but unreviewed.
- While **Search all websites** is on, saved specific website sources are kept but ignored, and you cannot add a specific public website or a Bing Custom Search config until you turn it off.
- To turn off: **Build** tab, **Knowledge**, **Add knowledge**, **Public websites**, switch off **Search all websites**. Specific websites you add still work; the wider web is not searched.
- Turn it off when the agent must answer only from approved sources, then test an out-of-scope question to prove no unapproved web content appears.
- Turning off web search does NOT turn off the model's training knowledge. Harness agents have no general-knowledge on/off switch. Use instructions to require approved-source answers and test that the agent admits missing info instead of making it up.

### Validating grounding and citations

Test each source with known-answer questions plus one question it cannot answer. In **Preview**, check the response and activity details:
- intended source used;
- answer matches the source with no extra unsupported detail;
- citations name the source when available;
- source links open for a user with the expected permissions;
- when nothing covers it, the agent says it lacks approved information.

- Add an instruction like "cite the source for each rule or policy statement" when users must verify claims.
- Avoid instructions that strip references or force a format that hides citation markers.
- Wrong answer triage: does the source actually hold the right info? Wrong info found = fix source selection or description. Right info found but misused = fix agent instructions.

---

## 4. Connector tools

### Adding one

- **Build** tab, **Tools**, add a connector, pick service, action and connection. The action becomes a tool the agent can choose when a request fits.
- Connectors cover hundreds of services (SharePoint, Outlook, Dataverse, Salesforce, ServiceNow and more). The service returns data or an action result to the agent, which then answers the user.
- Data policies can block a connector or tool. Read the policy explanation in **Add a tool** and contact the admin; never work around it. A blocked tool can stop the agent from publishing or running.

### What to review on every connector tool

- **Name**: say what it returns or does ("Get equipment inventory", not "Get items").
- **Description**: what it does, when to use it, key limits. The agent uses it to decide if the tool fits.
- **Authentication**: whose credentials the connection uses and whether that fits the channel and data permissions (see **User authentication** vs **Agent author authentication** above).
- **Inputs**: how each required value is obtained.
- **Outputs**: what comes back, so you can check how the agent uses it.

### Inputs: fixed vs AI-filled

- **Fixed configuration**: same every call (SharePoint site, list name, environment, region). Set directly; do not make the agent infer it.
- **Request-specific**: varies per user or conversation (item name, date, location, email). Let AI fill it from the conversation and instruct the agent to ask when it is missing.
- For AI-filled inputs: clear name, explain what is needed, add a format example if users may not know it. For rule-bound values (valid email) configure the tool to check the value or re-ask.
- Configure in the tool's **Inputs** panel; controls vary by tool and experience.
- For MCP tools the server owner defines inputs; for workflow tools the workflow author defines them.

### Approval or confirmation settings

- This module does not cover a tool level "ask for approval" or "ask for confirmation" setting. It only says moderation does not replace confirmation instructions. For confirmation behaviour, see the other reference files or current Copilot Studio docs; do not assume a setting name from this module.

### Quick connector check

Test the connection and action with known values, then in **Preview** send a request that should trigger it. Confirm: right tool chosen; fixed inputs used without asking the user; request inputs extracted or asked for; current data returned with nothing invented.

---

## 5. MCP servers

- MCP integration for harness agents is a **preview** feature; availability and requirements vary by server and environment.
- An MCP server publishes each tool's name, purpose, inputs and outputs. The agent reads those descriptions.
- Changes on the server (URL, auth, exposed tools) are not picked up automatically: edit the server entry in the **Tools** dialog to refresh and reread the tool list, then retest in **Preview**.
- Versus connector tool: MCP cuts repeated setup when many related tools serve many agents, but the maker controls the descriptions less, since the server defines them.
- Treat it as a shared service run outside the agent. Before using: who owns it, what it can do, how users sign in, what data it reaches, who supports it. Building servers and fixing custom auth belong to admins, integration specialists or developers.

### Connect

- Org-published servers may appear on the **MCP** tab in **Add a tool**: pick the gallery entry and follow its prompts.
- By URL (get the HTTPS address and sign-in requirements from the owner):
  1. **Build** tab, **Tools**.
  2. **Add a tool**, **Add**, **Model Context Protocol (MCP)**.
  3. Enter a clear name and description, the server address, and the auth details from the owner.
  4. Add it and review the exposed tools; each should have a clear name and description.
  5. Save, then test a matching request in **Preview**.
  6. Check activity details: expected tool chosen and expected result returned.
- If it fails or a tool's purpose is unclear, work with the server owner rather than changing settings blind.

---

## 6. Skills

### Structure

- A skill = name + description + Markdown instructions. The agent compares the user request with the description; on a match, the instructions steer the task.
- File starts with **YAML front matter** (name, description), then Markdown body.
- A skill package is a ZIP holding a `SKILL.md` plus optional scripts, templates or reference files.
- Three ways in: upload a ready-made skill, **Create from blank**, or **Generate with AI**.
- A skill can orchestrate other blocks: gather requirements, consult knowledge, call a tool, apply rules, check result, escalate.

### Review a supplied skill before adding

Does it define: activating requests, info to collect, steps and decision rules, knowledge and tools to use, validation and success criteria, escalation or refusal conditions?

### Add, create, update

- Upload: **Build** tab, **Skills**, upload the Markdown file or ZIP. Copilot Studio validates it before adding.
- Create: **Build**, **Skills**, **Create from blank**, then fill:
  - **Name**: unique, lowercase letters, numbers and hyphens, not starting or ending with a hyphen.
  - **Description**: what it does and when to activate.
  - **Instructions**: Markdown steps, response format, constraints, edge cases, tools to use.
  - Select **Create**, test in **Preview**.
- Generate: **Generate with AI**, describe behaviour, answer follow-ups, review, **Add to agent**.
- Update a blank-created skill: select it in **Skills**, edit name, description or instructions, **Save**.
- Update an uploaded skill: edit the source file or package, then select the skill, **More options** (**...**), **Replace**, upload the new version.
- After any update: new **Preview** conversation, rerun one request that should activate it and a nearby one that should not.

### Description vs instructions

- Description = activation guidance. Too narrow or vague = misses valid requests. Too broad = fires on unrelated ones.
- Steps correct but activation wrong: change only the description.
- Activates correctly but does the task wrong: change the instructions.

### Load check (do this before blaming activation)

The skill must appear under **Skills** after saving the agent. A skill can fail its load check while the rest of the agent keeps working. If missing or acting uninstalled, check:
- valid YAML front matter with non-empty name and description;
- name unique within the agent;
- UTF-8 without a byte-order mark;
- package has a readable `SKILL.md` and every referenced supporting file.
Fix the source and re-upload; tune the description only after it loads.

---

## 7. Refining behaviour in Preview

### Tool test pattern

New conversation in **Preview**, send a request that clearly needs the tool, open the activity details and confirm: expected tool selected, expected inputs passed, no auth or connection error, result used in the reply. Then send a request that should NOT use the tool, to prove the name and description are not too broad.

| Tool type | Extra check |
| --- | --- |
| **Connector tool** | Fixed values unchanged; request values pulled from conversation or asked for. |
| **MCP tool** | Correct tool picked from the server; server-defined inputs sent. |
| **Workflow tool** | Required inputs received, expected steps run, expected output returned. |

### Failure to first thing to inspect

| Symptom | Inspect first |
| --- | --- |
| Unrelated or outdated source used | Knowledge content, scope, description |
| Right source, but a general boundary broken | Agent instructions |
| Wrong external operation runs | Tool name and description |
| Right tool, missing or wrong value | Tool input description and fill method |
| Valid task does not activate a skill | Skill description |
| Skill activates but skips a step | Skill instructions |

Method: classify the failure, make one focused change, start a new **Preview** conversation, rerun the same prompt, then test a nearby case that should not change (regression check).

### Completion criteria

Write expected behaviour before testing. For a recommender: cites the policy, uses live inventory, explains fit to requirements, never recommends unavailable items, names missing info instead of inventing it. Judge evidence, selected blocks and outcome, not exact wording.

---

## 8. Exercise walkthrough (Contoso Equipment Advisor, about 50 min)

The Learn unit page gives only the outline (the detailed lab steps sit behind the exercise launch link):
1. Create a harness agent named **Contoso Equipment Advisor**.
2. Create a small SharePoint list holding equipment inventory.
3. Add the equipment policy as knowledge (with a precise description; consider turning off **Search all websites**).
4. Add a SharePoint connector tool for the inventory: fixed site and list, AI-filled request values, clear name and description.
5. Upload the supplied recommendation skill under **Skills** and confirm it loads.
6. Test in **Preview**: a laptop request should activate the skill, read policy, call inventory.
7. A broader "complete home-office or workplace setup" request fails to activate the skill; widen the skill description, retest, and check a nearby request still behaves.

---

## 9. Gotchas

- **Search all websites** on = your specific website sources are silently ignored and you cannot add new ones or Bing Custom Search.
- Turning web search off does not stop training-knowledge answers; there is no toggle for that on the harness. Use instructions plus tests.
- Uploaded files lose original permissions; anyone who can use the agent can get that content.
- Dataverse knowledge silently unavailable without Dataverse search, **Authenticate with Microsoft** and table permissions.
- **Agent author authentication** can leak data the user should not see, including through connected agents.
- Not sharing a connected agent is not a security boundary.
- Blocked connectors (DLP) can stop publish or run; do not work around policy.
- MCP is preview; server-side changes need a manual refresh of the entry in **Tools**.
- You cannot edit MCP tool descriptions or inputs as freely as connector ones; the server owner controls them.
- A skill that fails load checks fails quietly; the rest of the agent still runs. Check BOM, encoding, YAML, unique name.
- Skill names: lowercase, digits, hyphens only, no leading or trailing hyphen.
- Uploaded skills cannot be edited in place; use **Replace**.
- Always retest after model change; preview models are not for production.
- Change one thing at a time and always open a fresh **Preview** conversation.
- Building and testing consume **Copilot Credits** before publishing.

---

## 10. Knowledge-check facts

1. Answering policy questions from approved documents with visible provenance: configure a **knowledge source** plus grounding and citation instructions (not a connector tool or approval workflow).
2. Connector needs the same SharePoint site every time but a search term from the user: set the site address as a **fixed value** and let the agent **fill the search term from the conversation**.
3. MCP server beats per-agent connector actions when a **centrally managed collection of tools and data must be shared across multiple agents** (not for one familiar action in one agent, not for fixed-step processes, which are workflows).
4. Uploaded skill fires for "laptop" but not for "complete home-office setup": refine the **skill description** first so it covers the broader requests (permissions and auth mode do not control activation).
5. Separately maintained HR agent, reused by several main agents, keeping its own ownership and publish lifecycle: use a **connected agent** (not a child agent, not a workflow tool).

---

Sources: https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/1-introduction/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/2-distinguish-agent-components/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/3-configure-validate-knowledge/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/4-configure-connector-tools/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/5-connect-mcp-server/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/6-apply-supplied-skills/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/7-refine-agent-behavior/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/8-exercise-create-equipment-agent/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/9-knowledge-check/ , https://learn.microsoft.com/en-us/training/modules/ground-extend-agents-knowledge-tools-skills/10-summary/

These notes are a summary of Microsoft Learn content as of December 2026.
