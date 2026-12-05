# 09 - APL-6006 exam prep: Build an agent in Microsoft Copilot Studio

## What the credential is

- Name: **Microsoft Applied Skills: Build an agent in Microsoft Copilot Studio**. Code **APL-6006** (from the study guide URL and the notice on the page).
- Level **Intermediate**. Product **Microsoft Copilot Studio**. Roles **App Maker**, **Functional Consultant**. Subjects AI, automation, business applications.
- You prove you can build and ready an agent that runs on the **Microsoft Copilot harness**: define behaviour, add knowledge, tools, skills and workflows, evaluate it, and set it up for production.
- Big change: the learning content and the assessment were **heavily updated on 13 November 2026**. Anything studied before that (old topic-based Copilot Studio material) is partly out of date.

## Assessment format

Stated on the credential page
- Interactive **lab**, run in a live environment, English only.
- The lab takes a few minutes to load; you may do other things while waiting.
- After you launch it, you must wait **72 hours** before you can launch it again.
- Mouse movement and typed text are recorded for quality purposes.
- Accommodations are available (separate support page).
- The duration field on the page renders blank ("You will have  to complete").

Stated on the general Applied Skills support pages (apply to all labs)
- The APL-6006 credential page (checked 2 Dec 2026) says **2 hours** for this assessment. The general Applied Skills FAQ lists 45 minutes for intermediate labs, so trust the credential page. A limited extension can be requested when under 10 minutes remain (pop-up, select **Yes**).
- Most labs have **12 to 16 tasks**.
- Tasks arrive as simulated emails: in the right-hand **Instructions** pane, Step 1 is the scenario, Step 2 has **Open Emails**, Step 3 has the username and password (click to auto-type). There is a **Troubleshooting** section.
- Read every email first; tasks can usually be done in any order, but some depend on others. Do only what each task asks. Any method is allowed unless the email says otherwise.
- No save-and-resume. Leaving the lab, or a lab that ends abruptly, is scored as is and counts as an attempt.
- Finish with **Submit Assessment** and confirm **Yes**. Scoring takes a few minutes.
- Reconnect within **15 minutes** after a connection drop to keep your work.
- Score report: overall pass or fail plus per-skill strength indicators, no numeric score per skill. Skills carry different numbers of tasks, so good bars do not guarantee a pass.
- Retakes: 72 hours after the last attempt, from your profile. Only passed labs appear on your transcript.
- Technical: third-party cookies on, Edge or Chrome recommended, laptop or desktop, port 443 open, 1024 x 768 VM resolution, run the Lab Orientation and Connectivity Check beforehand.

Not stated anywhere I read
- Passing score or percentage, price, credential expiry or renewal, number of tasks specific to APL-6006, weights per skill area. Do not guess these.

## Skills measured (exact list)

Credential page, "Evaluated in this assessment":
1. Create and configure an agent in Copilot Studio
2. Configure generative AI and knowledge
3. Create and configure skills
4. Configure an agentic workflow
5. Configure tools
6. Share and publish an agent

Study guide sub-tasks (no weights are given):

**Create and configure an agent in Copilot Studio**
- Create an agent
- Add instructions
- Add suggested prompts
- Set the primary language of the agent
- Set the solution for the agent

**Configure generative AI and knowledge**
- Set the content moderation level for an agent
- Select a model for an agent
- Disable web search
- Add knowledge sources

**Create and configure skills**
- Create or update a skill
- Delete a skill

**Create and configure an agentic workflow** (the credential page shortens this to "Configure an agentic workflow")
- Add and remove workflow steps (typo "skteps" on the page)
- Configure workflow steps
- Configure inputs and outputs
- Interact with humans and agents
- Monitor workflows

**Configure tools**
- Add a tool to an agent
- Configure inputs to a tool
- Configure outputs from a tool
- Update agent instructions to reference the tool

**Share and publish an agent**
- Share an agent

Note: the overview mentions evaluating agent performance, but no evaluation task appears in the skills list.

## Recommended training

On the credential page (linked learning path, **PL-7008**): **Create agents with the Microsoft Copilot harness in Microsoft Copilot Studio**, 5 modules:
1. Explore Microsoft Copilot Studio and agent harnesses
2. Create instruction-driven agents in Microsoft Copilot Studio
3. Ground and extend agents with knowledge, tools, and skills
4. Automate agent tasks with workflows in Microsoft Copilot Studio
5. Evaluate, publish, and manage agents in Microsoft Copilot Studio

Path prerequisites: a Copilot Studio environment where you can create, evaluate and publish; Copilot Credits in that environment (building, previewing and testing consume credits); an M365 account with Outlook and Teams; permission to install an agent in Teams or Microsoft 365 Copilot (or an admin who approves it).

The study guide still lists older "supporting modules": Get started with Microsoft Copilot Studio, Design agent conversations using topics, Add structured automation to agents in Microsoft Copilot Studio. Prefer PL-7008; it matches the new harness UI.

## UI cheat sheet (from the PL-7008 units)

- Model: **Build** tab > **Model** list in the components panel > choose > **Save**. Use a generally available model; rerun tests after switching.
- Moderation: **...** (More options) on the designer toolbar > **Settings** > **AI & behavior** > **Moderation level**: Minimum, Low, Medium, High, Maximum > save.
- Greeting and suggested prompts: **...** > **Settings** > **Greeting & prompts** > **Greeting message**; **Add a suggested prompt** (repeat) > **Done** > save > check in **Preview** with a new chat.
- Knowledge: **Build** > **Knowledge** > **Add knowledge**. Types: uploaded file, public website, SharePoint, Dataverse (needs Dataverse search and **Authenticate with Microsoft**). Give each source a specific name and a description saying what it covers and what it does not.
- Disable web search: **Build** > **Knowledge** > **Add knowledge** > **Public websites** > turn off **Search all websites**. While it is on, specific website sources are ignored and cannot be added. General model knowledge has no off switch; control it with instructions.
- Skills: **Build** > **Skills** > **Create from blank** (Name lowercase letters, numbers, hyphens, no leading or trailing hyphen; Description; Instructions in Markdown) > **Create**. Or **Generate with AI** > **Add to agent**. Or upload a `SKILL.md` or ZIP. Update a blank-made skill by editing and **Save**; an uploaded one via **...** > **Replace**. Delete is done from the skill's **...** menu (the unit does not show the exact item name; expect **Delete**).
- Connector tool: **Build** > **Tools** > **Add a tool** > choose connector, action, connection. Set Name, Description, Authentication, **Inputs** (fixed value vs filled from conversation), review **Outputs**.
- Workflow: left nav **Workflows** > **New workflow**. Trigger **When an agent calls the flow** (**+ Add an input**: type, **Input name**, **Description**); response **Respond to the agent** (add outputs; **Networking** > **Asynchronous response** = **Off**; 100-second limit). Add a step with the **+** between cards; remove with the card's **Delete** icon (never remove the trigger or response). **Overview** tab > **Details** > **Edit** for name and description. **Save draft** > **Publish**; status goes Draft, Publishing, Ready (or Error).
- Test and monitor a workflow: node test via an action's **Test** tab; whole run via **Test** in the command bar > **Run**; **Activity** panel, filter **Failed**, open the run to see the failing step.
- Workflow as a tool: **Build** > **Tools** > **Add a tool** > **Workflows** filter > pick the Ready workflow > set name and description > each input **Fill using**: **Dynamically fill with AI** or **Custom value** > **Permissions**: **Ask for approval** (or **Always allow**) > check **Outputs** > put the tool's exact name in **Instructions** > **Save**.
- Publish: **Build** > **Publish** > **Publish agent** dialog > select and configure **Microsoft Teams** and **Microsoft Copilot** > **Publish**; then share or add to catalog from the confirmation. Updates: **Publish** > **Publish your changes**.
- Hooks (not in skills list, but nearby): **...** > **Hooks**; **Done** only adds to draft, then save and publish.

Gaps in what I read: the **solution** must be chosen before the agent's first save (PL-7008 module 2, unit 2; the name at first save also fixes the read-only schema name). Where to set the **primary language** is not shown in the units; expect it in the create flow or **Settings**, confirm in a practice tenant. Deleting a skill is not shown step by step; expect it on the skill's **...** menu next to **Replace**, and verify. "Interact with humans and agents" (workflow) is not detailed in the units fetched beyond approval prompts and the agent call and response; treat it as likely meaning approval or human-input steps and agent actions inside a workflow, and verify.

## Timed practice lab script (45 minutes, own tenant)

Scenario: build "Contoso Equipment Helper" that answers equipment policy questions and emails a task notification.

0:00 to 0:03 Read everything first. Write a checklist of all tasks and their dependencies (workflow must be Ready before it can be a tool).

0:03 to 0:10 Agent basics
1. Create the agent (Copilot harness). Name and description.
2. Paste instructions: purpose, scope, refusal rule, escalation contact, "answer only from approved sources and say when information is missing".
3. Set primary language and confirm the solution.
4. **Settings** > **Greeting & prompts**: greeting plus three suggested prompts. Save.

0:10 to 0:17 Generative AI and knowledge
5. Pick a GA model on **Build** > **Model**.
6. **Settings** > **AI & behavior** > Moderation level **High** (or what the email says).
7. **Knowledge** > **Add knowledge** > **Public websites** > turn off **Search all websites**.
8. Add one uploaded file and one public website with good descriptions. Save.

0:17 to 0:23 Skills
9. **Skills** > **Create from blank**, name `equipment-recommendation`, description plus Markdown steps. Create.
10. Edit its description, Save. Create a throwaway skill and delete it.

0:23 to 0:33 Workflow
11. **Workflows** > **New workflow**. Add inputs Recipient Email, Task Title, Due Date.
12. Add **Office 365 Outlook** > **Send an email (V2)**, map dynamic content. Add then delete a spare action.
13. **Respond to the agent**: outputs Status and Confirmation; Asynchronous response Off.
14. Rename on **Overview**, **Save draft**, **Publish**, wait for **Ready**. Run **Test** once and open the run in **Activity**.

0:33 to 0:39 Tools
15. **Tools** > **Add a tool** > **Workflows** > add it. Inputs **Dynamically fill with AI**; **Permissions** **Ask for approval**; check outputs.
16. Add one connector tool with one fixed input.
17. Edit instructions to name both tools exactly. Save. One Preview test of each.

0:39 to 0:43 Share and publish
18. **Publish** with Teams and Microsoft Copilot channels.
19. Share the agent with a named user or group as the email requests.

0:43 to 0:45 Recheck each email against the result, then **Submit Assessment**.

## Self-check list

- [ ] I can find Model, Knowledge, Tools, Skills on the **Build** tab without searching.
- [ ] I know moderation lives in **Settings** > **AI & behavior** and its five levels.
- [ ] I know greeting and suggested prompts live in **Settings** > **Greeting & prompts**.
- [ ] I can turn off **Search all websites** and explain why website sources are ignored while it is on.
- [ ] I know where primary language and solution are set (verify in tenant).
- [ ] I can create, edit, replace and delete a skill and state the name rules.
- [ ] I can build a workflow with both required steps, inputs, outputs, Async Off, and publish to Ready.
- [ ] I can add and delete a workflow step and fix broken dynamic content after a delete.
- [ ] I can read a failed run in the **Activity** panel.
- [ ] I can add a workflow and a connector as tools, set Fill using and **Ask for approval**.
- [ ] I reference tools by exact name in instructions.
- [ ] I can publish to Teams and Microsoft Copilot and share the agent.
- [ ] I read all emails before touching anything and submit only once.

Sources: https://learn.microsoft.com/en-us/credentials/applied-skills/build-an-agent-in-microsoft-copilot-studio/ , https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-6006 , https://learn.microsoft.com/en-us/credentials/support/assessment-duration-lab-experience , https://learn.microsoft.com/en-us/credentials/support/assessment-lab-frequently-asked-questions , https://learn.microsoft.com/en-us/credentials/support/retake-policy , https://learn.microsoft.com/en-us/credentials/support/applied-skills-faq , https://learn.microsoft.com/en-us/training/paths/create-agents-github-copilot-harness-copilot-studio/ , and units from the modules create-instruction-driven-agents-copilot-studio, ground-extend-agents-knowledge-tools-skills, automate-agent-tasks-workflows-copilot-studio, evaluate-publish-manage-agents-copilot-studio on learn.microsoft.com/en-us/training/modules/.

These notes are a summary of Microsoft Learn content as of December 2026.
