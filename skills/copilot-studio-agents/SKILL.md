---
name: copilot-studio-agents
description: Practical playbook for Microsoft Copilot Studio agents, summarised from Microsoft Learn (PL-7008 and related paths, Dec 2026). Use when building, reviewing or advising on Copilot Studio agents, choosing a harness (Microsoft Copilot, Customer Conversation, standard), writing agent instructions, adding knowledge (files, websites, SharePoint, Dataverse, web search), connector tools and inputs, MCP servers, skills, workflows or agent flows, autonomous triggers, Ask for approval, connected vs child agents, Preview vs Evaluate, Monitor, publishing to Teams / Microsoft 365 Copilot / web, governance, solutions and ALM, Copilot Credit costs, Microsoft 365 Copilot prebuilt agents (Researcher, Analyst, Prompt Coach, Idea Coach, Writing Coach), or coaching someone for the Applied Skill APL-6006 "Build an agent in Microsoft Copilot Studio".
---

# Copilot Studio agents playbook

Copilot Studio is Microsoft's low-code platform for agents and workflows. Since November 2026 the training (PL-7008) and the APL-6006 lab assume the **new experience** with agents on the **Microsoft Copilot harness** (formerly called the GitHub Copilot harness; old docs and URLs still use that name). The classic topic-based experience still exists as the **standard harness** (see reference 06).

Use this file for decisions and the build order. Open the reference files for click paths, settings and knowledge-check facts. All notes are our own summary of Microsoft Learn; UI names change, so when a click path does not match, say so and check the current docs rather than guessing.

## How to use this skill

1. Building or advising: run the build checklist below, opening the matching reference for detail.
2. Debugging: go to "Pitfalls and debugging".
3. Exam coaching: open `references/09-apl-6006-exam-prep.md` and drill the checklist in a practice tenant against the clock.
4. Cost questions: every build, Preview test and evaluation on the Copilot harness spends Copilot Credits before publishing. Warn before suggesting big test runs.

## Build checklist (mirrors the APL-6006 skill areas)

### A. Create and configure the agent (refs 01, 02)
- [ ] Pick the harness first (rules below). Switching later means rebuild and retest.
- [ ] Write the purpose: audience, goals, outcomes, sources, out-of-scope, escalation target.
- [ ] **Home** > **Agent** tile (or **Agents** > **New Agent**). Opens on **Build**.
- [ ] Choose the **solution** and type the final name BEFORE first save (name at first save fixes the read-only schema name).
- [ ] Set the primary language (location not shown in the training; check **Settings** / create flow).
- [ ] Instructions in markdown sections: role, behaviour, grounding, tone, boundaries, clarification, escalation. One observable rule per bullet. Each boundary says what to do instead.
- [ ] Name, description, icon. Greeting and suggested prompts: **...** > **Settings** > **Agent settings** > **Greeting & prompts** > **Greeting message** / **Add a suggested prompt** > **Done** > save.

### B. Generative AI and knowledge (refs 02, 03)
- [ ] **Model** list on **Build** > **Save**. Prefer a generally available model for production; rerun tests after any change.
- [ ] Content moderation: **...** > **Settings** > **AI & behavior**, levels **Minimum / Low / Medium / High / Maximum**. Not a substitute for scope instructions.
- [ ] Disable web search: **Build** > **Knowledge** > **Add knowledge** > **Public websites** > turn **Search all websites** off. While on, your saved sites are ignored and you cannot add sites or Bing Custom Search.
- [ ] Add knowledge: **Uploaded file**, **Public website**, **SharePoint**, **Dataverse** (Copilot connectors where licensed; Azure AI Search not supported on this harness). Give each source a precise name and a description of what it covers and does not.
- [ ] No general-knowledge switch on this harness: require approved sources in instructions and test an unanswerable question.

### C. Skills (ref 03)
- [ ] **Build** > **Skills**: upload `.md` or a ZIP containing `SKILL.md`, **Create from blank**, or **Generate with AI**.
- [ ] Name: lowercase letters, digits, hyphens, no leading/trailing hyphen. Valid YAML front matter, UTF-8 without BOM, unique name.
- [ ] Description decides WHEN it activates; instructions decide HOW it runs. Update via **...** > **Replace**; delete from the same menu (verify).

### D. Agentic workflow (ref 04)
- [ ] **Workflows** > **New workflow**. Fixed first step **When an agent calls the flow** (inputs via **+ Add an input**: Text, Number, Boolean, Date and time, File; each with a precise **Description**) and last step **Respond to the agent** (outputs). Never delete these two.
- [ ] Add steps with **+** between them (for example **Office 365 Outlook** > **Send an email (V2)**), map dynamic content. Removing a step with **Delete** removes its outputs too; fix downstream references.
- [ ] **Respond to the agent** > **Networking** > **Asynchronous response** Off; answer within the 100-second limit (no long approvals before responding).
- [ ] Name under **Overview** > **Details** > **Edit**. **Save draft** > **Publish**. Status **Draft > Publishing > Ready / Error**; only **Ready** shows as a tool; every edit needs republish.
- [ ] Monitor: **Activity** panel, filter **Failed**, open the run to see the failing step, inputs and connector error.
- [ ] "Interact with humans and agents" is in the exam list but thinly covered: expect approval or human-input steps and agent calls inside a workflow; practise them.

### E. Tools (refs 03, 04, 06)
- [ ] **Build** > **Tools** > **Add a tool**: connector, **Workflows** filter, or **Model Context Protocol (MCP)** (HTTPS URL + auth; org servers may appear on an **MCP** tab; MCP is preview).
- [ ] Verb-phrase **Name** and a specific **Description**; the orchestrator selects tools mainly by description.
- [ ] Each input: **Fill using** = **Dynamically fill with AI** or **Custom value**.
- [ ] Check **Outputs**.
- [ ] **Permissions** = **Ask for approval** for anything that sends, writes or cannot be undone (otherwise **Always allow**).
- [ ] Reference the tool by exact name in **Instructions** (in the standard experience type `/` to insert it), and say to summarise details before asking for confirmation.

### F. Share and publish (ref 05)
- [ ] Evaluate first (**Evaluate** tab), then **Publish** on **Build** > **Publish agent** dialog > configure **Microsoft Teams** and **Microsoft Copilot** > fix readiness issues > **Publish** > share or submit to the org catalog (often admin approval).
- [ ] Updates go through **Publish your changes**; drafts never reach users until republished.
- [ ] Validate as a typical user (not maker/admin): auth, knowledge, citations, tools, workflows, connected agents, boundaries.

## Key decisions and rules of thumb

**Which harness**
- Microsoft Copilot harness: ambiguous, multistep, file-heavy, multi-tool work that must re-plan; skills and memory. Default for new builds and for APL-6006.
- Customer Conversation harness (preview): customer service over website chat or phone, specialist sub-agents, defined human hand-off.
- Standard harness: predictable topic paths, trigger phrases, branches, or reuse of existing topics and agent flows.
- Ask: dominant job, control model, tools/memory/recovery needs, channels, licensing. One feature alone never decides it.

**Agent reasoning vs workflow**: let the agent decide and gather details; put anything that must run identically every time (sending, writing records, business rules, approvals, audit) in a workflow it calls.

**Connected vs child agent**: connected = separately owned and published agent with its own lifecycle; reuse across agents or another team owns it. Copilot-harness to Copilot-harness needs same environment, connected agent published and shared with the maker. Child = lives inside the parent, not published alone; use to split a sub-task and keep the parent's tool list short. Test both "should delegate" and "should not delegate".

**MCP vs connector**: connector tool for one existing Power Platform action; MCP server when a centrally managed tool set must be shared by several agents (edit the server entry to refresh its tool list); workflow tool for fixed multistep logic.

**Fixed vs AI-filled inputs**: fixed (**Custom value**) for policy or environment values the user should not choose (site, list, mailbox, region, units). AI-filled for what the user naturally says (item, date, city, order ID); the agent asks if missing. Leaving everything AI-filled causes needless questions and wrong values.

**Ask for approval**: on for irreversible or outward actions (email, record writes, payments, deletes). Autonomous runs have no user to approve; put sign-off in a workflow (Approvals) or limit the agent to drafting.

**Auth**: user authentication runs tools with the caller's permissions; agent-author / maker-provided credentials use the maker's and can expose data. Autonomous triggers need **Maker-provided credentials** because no end user exists.

**Preview vs Evaluate**: **Preview** = quick single conversations, **New chat** per case, read activity details. **Evaluate** = saved, repeatable test sets at milestones; **General quality** is the only method, AI-graded Pass/Fail, does NOT compare to expected answers, runs as the signed-in **User profile**. Check boundaries and routing by hand.

**Solutions and ALM**: create in the right solution from the start; dev, test and prod environments; environment variables and connection references; **Power Platform Pipelines** (optional approvals); DLP data policies from admins; audit in **Microsoft Purview** > **Audit**.

**Costs**: building, Preview, evaluations, conversations, knowledge and tool calls (MCP and workflows included) use Copilot Credits. Admins watch and cap usage in **Power Platform admin center** (monthly agent limit, notifications, **Stop usage**). **Monitor** shows **Total estimated credits used**. Deleting an agent does not refund credits. Standard-harness billing starts after publishing.

**Prebuilt agent vs custom**: if a Microsoft 365 Copilot prebuilt agent (Researcher, Analyst, Prompt Coach, Idea Coach, Writing Coach) already does the job over the user's own content, use it; build in Copilot Studio when you need your own knowledge, tools, workflows, boundaries or channels (ref 08).

## Pitfalls and debugging

Method: fresh **Preview** chat > read activity details > classify (wrong source, wrong tool, wrong input, skill not activating, step skipped, permission, runtime, capacity) > change ONE thing > rerun the same prompt > rerun neighbours for regressions.

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Answers from the web or general knowledge | **Search all websites** on, or weak grounding rule | Turn it off; add "only approved sources, say when unknown" |
| Listed website ignored | Web search is on | Turn web search off |
| Users see data they should not | Uploaded file loses permissions; author auth | Remove file or use permission-aware source; user auth |
| Wrong or no tool chosen | Vague tool description or name | Specific verb-phrase name and description; name it in instructions |
| Agent keeps asking for a value | Input AI-filled that should be fixed, or vague input description | **Custom value** or clearer description with format |
| Skill never fires | Bad front matter or vague description | Fix YAML/encoding; sharpen description |
| Skill fires but steps wrong | Skill instructions | Edit instructions, not description |
| Workflow not in tool list | Not published or status not **Ready** | **Publish**, wait for **Ready** |
| Workflow times out | Slow step before **Respond to the agent**, async on | Async Off, keep under 100 s, move slow work after response or elsewhere |
| Broken step after edit | Deleted action's outputs still referenced | Re-map dynamic content, save, republish |
| Email sent from maker's mailbox | Creator connection | Change connection or accept and document |
| Connected agent never called | Not published or shared, different harness or environment, or main instructions block the domain | Fix sharing and instructions; test delegation cases |
| Works for maker, fails for users | Permissions, connections needing re-auth | Validate as typical user; fix connections |
| Trigger never runs or loops | Loose filters, first-run connection not approved, end-user credentials | Tight filters, run once via test, maker-provided credentials |
| Monitor empty | Not published or not used yet | Expected; use Preview/Evaluate |
| Credits run out | Capacity | Admin in Power Platform admin center |

Never change a production agent and publish without rerunning the evaluation set.

## Reference files

- `references/01-harnesses-and-lifecycle.md`: harnesses, orchestration types, components, lifecycle tabs, selection exercise.
- `references/02-instructions-knowledge-preview.md`: purpose, instructions template, files and websites, greeting and prompts, Preview baseline, first evaluation.
- `references/03-knowledge-tools-skills-mcp.md`: models, moderation, all knowledge types, connector tools and inputs, MCP, skills, connected agents, refining.
- `references/04-workflows.md`: workflow contract, building, publishing, adding as a tool, confirmation, test paths, Activity.
- `references/05-evaluate-publish-govern.md`: Evaluate, Monitor, publishing to Teams and Microsoft Copilot, validation, governance, ALM, credits.
- `references/06-standard-harness-topics-tools.md`: classic experience: topics, triggers, variables, orchestration modes, tools, agent flows, publishing, demo website.
- `references/07-autonomous-agents.md`: event triggers, payload, testing, credentials, Email MCP, approvals.
- `references/08-m365-prebuilt-agents.md`: Researcher, Analyst, Prompt Coach, Idea Coach, Writing Coach.
- `references/09-apl-6006-exam-prep.md`: assessment format, skills measured, timed practice lab, self-check.

Items marked "[not in path]" or "verify" in the references came from general product knowledge or were not shown in the training; confirm them before relying on them.

Sources: https://learn.microsoft.com/en-us/training/paths/create-agents-github-copilot-harness-copilot-studio/ , https://learn.microsoft.com/en-us/training/paths/enhance-autonomous-agents/ , https://learn.microsoft.com/en-us/training/paths/enhance-productivity-prebuilt-agents/ , https://learn.microsoft.com/en-us/credentials/applied-skills/build-an-agent-in-microsoft-copilot-studio/ (unit-level URLs are listed in each reference file)

These notes are a summary of Microsoft Learn content as of December 2026.
