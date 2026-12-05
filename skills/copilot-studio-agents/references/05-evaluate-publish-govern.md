# 05 Evaluate, publish, monitor and govern Copilot Studio agents

Practitioner notes for taking an agent from "works in my test chat" to a governed production agent. Scope is agents powered by the Microsoft Copilot harness (the newer agents experience). Several features below are preview; always confirm what your tenant actually shows.

Running example used by Microsoft: a Contoso support policy agent answering IT and HR policy questions, with a connected escalation specialist.

---

## 1. Preview vs Evaluate

| | **Preview** tab | **Evaluate** tab |
| --- | --- | --- |
| What it is | Interactive chat with the draft agent | Saved, repeatable, scored test set |
| Use for | Checking a new instruction lands, poking at a phrase or edge case, confirming a knowledge change | Quality baseline before release, regression detection after changes to instructions, knowledge, tools or connected agents, consistent coverage of intents, edge cases and boundaries |
| Repeatable | No. One good session proves little about the next update | Yes. Each run is saved separately so runs can be compared |
| Extra | Shows an activity trace (which tool or agent ran) | No access to the model's private reasoning |

Rule of thumb: Preview while building, Evaluate at milestones.

Availability: the **Evaluate** tab for harness agents is in production-ready preview. It may be missing in some environments and its UI can change. Ask the admin before you rely on it as a release gate.

---

## 2. Evaluate tab building blocks

Open it from **Evaluate** in the top navigation of the agent editor.

- **Test set** - the collection of conversations to run.
- **Conversation** - one test case: one or more user messages, plus an optional expected agent response.
- **General quality** - the only test method currently offered. An AI grader judges each response against quality standards such as relevance and completeness.
- **User profile** - always the signed-in user. You cannot switch identity inside the tool. To evaluate with normal employee permissions, sign out, sign in with a test account that has typical access, then run.

Key fact: **General quality does not compare the agent's answer with your expected response.** Expected responses are only a reference for your own manual review.

### Building a test set (scenario types)

Cover at least one conversation per interaction type:

| Scenario type | What the test should prove |
| --- | --- |
| **In-scope answer** | Agent answers directly from knowledge or instructions |
| **Ambiguity or clarification** | Vague or multi-part request leads to a clarifying question |
| **Out-of-scope boundary** | Agent declines or redirects |
| **Escalation** | Agent gives the human contact or path |
| **Connected-agent delegation** | Main agent hands the request to the specialist |
| **Delegation boundary** | A similar request the main agent keeps for itself |

For connected agents always include both a positive routing test (should delegate) and a negative one (should not). If one scenario type keeps scoring low, that area of the agent needs work.

### Running an evaluation (exact click path)

1. **Evaluate** tab > **New evaluation**.
2. Choose **Or, write some questions yourself**.
3. **Add conversations** > **Write** to type each test case.
4. In the **Configure test set** panel: enter a name, confirm **General quality** as the test method, check the signed-in **User profile**.
5. Select **Evaluate**.
6. After any change to instructions, knowledge or tools, rerun the same set and compare to the previous run.

---

## 3. Reviewing results

- Each conversation gets **General quality** = **Pass** or **Fail**; the run summary shows an aggregate score.
- It is an AI judgement, not a deterministic check of required behaviour. Relevance and completeness are things to look for, not separate scores you will see.
- Scores can vary between runs. They support review, they do not replace it.

Review routine:

1. Open each conversation and read the response, citations and result details.
2. Look for patterns. One fail may be noise; several in one area point to an instruction, knowledge or tool gap.
3. If execution details are missing, reproduce in **Preview** and read the activity trace, or for a live session open the session details in **Monitor**. Confirm which tool or agent was picked, its result, and any error.
4. Manually verify boundaries, escalation and routing even on a Pass.

Signal to cause map:

| Signal | Investigate |
| --- | --- |
| Irrelevant response | Instructions too broad, too narrow or missing context |
| Incomplete response | Knowledge missing or not retrieved |
| Unsupported response | Answer not grounded in configured info; check instructions and knowledge |
| Wrong capability used | Tool name or description does not match the scenario well |
| Wrong agent selected | Connected-agent descriptions overlap, miss the specialist's domain, or conflict with main instructions |
| Delegation failure | Specialist unpublished, not available for connection, in another environment, or maker lacks access |
| Capability failure | Connection, permission or configuration stops a tool or workflow |

---

## 4. Evaluating connected-agent delegation

- To connect a specialist the maker must own it or have it shared with them.
- When the main agent is shared, users can invoke its connected Copilot Studio agents without each specialist being shared separately. Data access still follows each tool's authentication settings and connection permissions.
- A correct-looking answer is not proof of delegation. Example: the escalation contact appearing in the reply does not show the specialist ran. Confirm via the **Preview** activity trace or **Monitor** session details.
- If the main agent refuses a request that belongs to the specialist, first suspect the main agent's instructions conflicting with or blocking the specialist's domain.

---

## 5. Monitor tab

Can be opened before publishing, but real usage and feedback only appear once the agent is published and used. Recent data can lag.

Overview signals:

| Signal | What it shows | What to do with it |
| --- | --- | --- |
| **Total sessions**, users, autonomous runs | Volume of use | Context for every other number |
| **Average duration**, success rate, fail rate | Run health | Falling success rate usually means a technical problem |
| **Reactions** (thumbs up / down) | User satisfaction | Repeated thumbs down usually means answer quality |
| **Tool use** | Which tools were invoked and how they fared | One tool with a low success rate points at that tool's connection, config or service |
| **Total estimated credits used** | Copilot Credit consumption for the period | Despite the "estimated" label, Monitor's processed figure is the billing source of truth. Preview and Evaluate show near-real-time estimates. Breakdown by production, preview, evaluation and other surfaces when available |

Classify before you fix:

| Issue type | Looks like | Usual cause | Fix where |
| --- | --- | --- | --- |
| **Quality defect** | Declining quality, many thumbs down | Unclear instructions or knowledge gap | Reproduce in Preview, refine, add the case to Evaluate |
| **Runtime failure** | Success rate drops, a tool keeps failing | Connection, configuration or external service | Check the capability, connection and service status |
| **Permission failure** | User gets access errors maker cannot reproduce | User lacks access to knowledge or a resource | Test as a typical user, fix resource permissions |
| **Capacity failure** | Credit limit hit, activity blocked | Copilot Credit capacity exhausted or agent limit reached | Admin reviews capacity and limits in **Power Platform admin center** |

Editing instructions never fixes a permission problem, and fixing a connection never adds missing knowledge.

Prioritise by frequency and impact: high-frequency quality defects, recurring tool errors, boundary violations (tighten scope wording), escalation gaps (add concrete contacts and next steps).

Improvement loop: fix > rerun the evaluation set and review manually > publish > watch **Monitor** to confirm it holds. Any unexpected real-world scenario found in Monitor becomes a new conversation in the test set, so the set grows to mirror real use.

---

## 6. Channels, triggers, hooks (do not confuse them)

| Concept | Role | Example |
| --- | --- | --- |
| **Channel** | Surface where a user or client talks to the agent | Employee chats in Microsoft Teams |
| **Trigger** | What starts a run and feeds it input | New email, SharePoint item, schedule; also chat and Copilot/Teams triggers |
| **Hook** | Workflow bound to a lifecycle point that always runs when that point occurs | Workflow checks a proposed tool call before it executes |

A workflow exposed as a tool runs only when the agent chooses it; a hook runs every time its event fires. Hooks can add context at conversation start, check or block tool calls, process tool results, handle errors. "Hook" here means agent lifecycle hook, not an inbound webhook. Event triggers for autonomous agents and hooks are preview.

---

## 7. Publishing to Microsoft Teams and Microsoft Copilot

Pre-publish checklist: evaluation done and known issues fixed; knowledge, tools and workflows configured; you know what permissions end users need; you know the org's channel and approval policies. If the design needs an agent account (Frontier feature), set it up before the first publish.

Steps (harness agents):

1. Save the changes to release.
2. Select **Publish** on the **Build** tab.
3. In the **Publish agent** dialog review details, select and configure **Microsoft Teams** and **Microsoft Copilot**.
4. Fix readiness issues (missing name, description or instructions). If a channel is greyed out because of authentication settings or data policies, take it to the admin.
5. Select **Publish** to confirm and wait for completion.
6. Use the confirmation options to share the agent or add it to the organization catalog, following the approval process.

Facts:

- Publishing creates a live version of the saved draft. Draft edits after that do nothing for users until you publish again.
- Updates: **Publish** > review the **Publish your changes** dialog > confirm, then test the new live version in each channel.
- Publish and distribution are separate. Users still need a configured channel plus an allowed sharing or catalog route. Verify Teams and Microsoft Copilot availability separately.
- Do not expect standard-harness controls such as **Availability options** or **Built with Power Platform** discovery in this experience. Use what your environment shows.
- The built-in test channel behind **Preview** is not a distribution channel. Currently a data-policy violation that only affects that test channel does not block publishing, and it does not grant access to blocked connectors. Distribution-channel restrictions still apply. A good preview or a good publish does not prove every channel and connector combination is allowed.
- No web channel is covered for this experience in this module; only Teams and Microsoft Copilot.

### Admin approval

- Many tenants require admin approval before an agent appears in Teams or Microsoft Copilot or in the catalog.
- If tenant policy blocks you from installing the agent or submitting to the catalog, a successful publish is not availability. Work with the admin on the approval path and only validate once a representative user can reach it.

### Autonomous agents with event triggers

Publishing is not enough; they also need activation.

1. Before publishing, test each trigger with a matching or previous event and confirm the actions.
2. After publishing choose: activate for yourself, or share for others.
3. Self: follow the activation option to **Agent management** and turn the agent on. It runs as you with your connections.
4. Others: set triggers and tools to user authentication, share, send the setup link. Each recipient completes connections and activates for themselves, using their own credentials.
5. Users can only change trigger options you allow. Republish after changing triggers, instructions or tools and make sure users accept the update when prompted.

### Hooks

- Find them via the three dots (**...**) on the command bar > **Hooks**, not in the **Build** tab component list.
- Each hook binds a supported lifecycle event to a workflow with matching inputs and outputs.
- **Done** in the hook dialog only puts the change in the draft. Save the agent, then publish. Same for edits and removals.

---

## 8. Post-publish validation

Always test signed in as an account with normal employee permissions, not as the maker or an admin.

| Area | Confirm |
| --- | --- |
| **Authentication** | Loads and answers without sign-in or access-denied errors |
| **Knowledge retrieval** | Pulls from knowledge sources and answers accurately |
| **Citations** | Sources cited correctly and links open for that user |
| **Tool and workflow execution** | Tools and workflows run without errors |
| **Scope and boundaries** | Out-of-scope requests declined as instructed |
| **Escalation** | Specific contacts or paths provided |
| **Connected agents** | Specialist actually invoked (check trace or Monitor session) |

Extra checks when relevant:

| Configuration | Confirm |
| --- | --- |
| **Event trigger** | Matching event runs the activated agent under the intended identity with the right result |
| **Shared autonomous agent** | Recipient completed connections and activation; runs use the recipient's credentials |
| **Lifecycle hook** | Event fires the bound workflow and its output has the intended effect |
| **Blocking hook** | Disallowed tool call blocked, allowed call still succeeds (test both) |

Three usual post-publish failure buckets:

- **Permission failures** - user cannot reach the SharePoint site, Dataverse table or other resource. Fix resource permissions.
- **Connection failures** - connector worked as the maker during authoring but needs re-auth under another user's identity in a channel. Check the connection reference and auth settings.
- **Configuration gaps** - works in the maker's setup but fails elsewhere (different environment, data region, licensing tier).

---

## 9. Governance and ALM

- **Solutions** - package the agent with related items (workflows, connections) so it can move dev > test > prod. Start in a solution from day one when other teams depend on it or releases need formal review.
- **Environment strategy** - separate development, test and production environments keep unfinished work away from users. Makers build in dev; an admin or pipeline promotes approved versions.
- **Environment variables** - hold values that differ per environment (for example a SharePoint site URL).
- **Connection references** - let each environment bind the right connector account.
  Set both up early; retrofitting after release is harder and error prone.
- **Power Platform Pipelines** - move solutions between environments and can require approval before release. Usually configured by admin or IT; the maker submits a deployment request and tests after deployment.
- **Managed vs unmanaged** - not covered in this module. General Power Platform practice: unmanaged solutions are the editable form in development; managed solutions are the locked form deployed to test and production. Verify against the ALM docs before relying on it.
- **Data Loss Prevention (DLP) policies** - admin-defined at environment or tenant level; control which connectors agents can use and what data can flow between services. A restricted connector errors at authoring or at runtime. Ask the admin for an exception or a compliant alternative connector.
- **Role-based access control** - makers control sharing per agent in Copilot Studio sharing settings; admins enforce wider policy through environment roles and security groups.
- **Auditing** - creation, modification, sharing and deletion events are searchable by permitted admins in **Microsoft Purview** > **Audit** (needs licensing, configuration and roles). The Power Platform admin center is for environment, capacity and consumption, not for audit search.

Before broad sharing confirm: auth and connections use the intended identity with only approved access; user-authenticated connections mean users need rights to the underlying resources; whether admin approval is needed for Teams or Microsoft Copilot and which process; compliance limits on data or audience.

---

## 10. Copilot Credits

Unit of consumption in Copilot Studio. For harness agents, charges cover language model tokens, tools (including knowledge and MCP tools) and the harness itself. Billing can start while building, before any publish.

Consumes credits:

- Creating an agent or workflow via natural-language building.
- Testing in **Preview**.
- User conversations where the model generates a response.
- Knowledge retrieval and tool use, including MCP tools and workflow execution.
- Generating evaluation conversations.
- Running evaluations (generating responses and scoring them).

Does not by itself run the model: typing instructions or saving configuration. But never assume authoring or an unpublished agent is free.

Amount depends on activity, model, tokens and complexity. Check the current Microsoft billing page; do not trust rates in training material.

Where admins monitor: **Power Platform admin center** (capacity and consumption per agent, per environment, tenant-wide). Admin controls: agent-level monthly limit, notifications, **Stop usage**; environment allocations and pay-as-you-go settings define other capacity sources. Low balance shows up as agents not responding or capacity errors. Unexplained Monitor failures with no tool or connection cause are worth a capacity check. Deleting an agent does not refund or erase consumed credits.

Saving credits: Preview for quick checks, evaluations only at milestones (before first release, after significant changes), keep test sets focused on common scenarios.

---

## 11. Exercise walkthrough (Contoso Policy Agent, about 55 min)

Prereqs: environment with the **Evaluate** tab, approved credit capacity for building, testing and evaluating two agents, permission (or admin help) to publish and install in Teams. Exercise uses Teams only, not Microsoft Copilot.

1. Create the **Contoso Policy Agent** (support policy main agent).
2. Create a specialised escalation agent and connect it to the main agent.
3. Build a test set of four conversations including a delegation request (routine, out-of-scope, escalation).
4. Run the evaluation and record the baseline. The main agent ships with a deliberate conflicting instruction; note whether it delegates or blocks the escalation. Do not require extension 4357 in the baseline, since that number comes from the specialist.
5. Fix the conflicting instruction.
6. Rerun the same test set. Check the escalation reply now has extension 4357 and confirm the specialist ran via Preview activity trace or Monitor session details.
7. Review all four conversations: routine stays with main agent, out-of-scope declined, escalation reaches the specialist. Compare behaviour, not just scores.
8. Publish the main agent to Microsoft Teams and validate as a published user.

---

## 12. Gotchas

- General quality ignores your expected answers; a Pass does not mean the required behaviour happened.
- Evaluate runs as whoever is signed in. Maker accounts hide permission bugs; use a typical-user test account.
- Right answer is not proof of delegation; check the trace.
- Publish is not distribution and not approval. Check each channel separately.
- Draft edits are invisible to users until republished.
- Hook **Done** does not save. Save, then publish.
- Autonomous agents need activation per user; sharing alone is not setup.
- Preview test-channel DLP leniency does not carry into distribution channels.
- Monitor data lags and is empty until real use after publishing.
- Credits burn before publish (natural-language building, Preview, evaluation generation and runs).
- Audit search lives in Microsoft Purview, not the Power Platform admin center.
- Evaluate tab, event triggers and hooks are preview; UI names may shift.

---

## 13. Knowledge-check facts

1. Main agent refuses an escalation instead of delegating to a well-described specialist: first check whether the main agent's instructions conflict with or block the specialist's escalation domain.
2. SharePoint retrieval with user authentication works for the maker in Preview but fails for another user in Teams: the published user lacks permission to the SharePoint site.
3. Best way to stop untested configuration changes reaching production: package the agent in a solution, test in a separate environment, deploy the tested solution to production through a controlled process.
4. Reducing credit use during development: Preview for exploratory testing, structured evaluations only at key milestones (before first release, after significant changes). Saving without publishing does not avoid model calls, and deleting and recreating an agent does not reset credits.

---

Sources: https://learn.microsoft.com/en-us/training/modules/evaluate-publish-manage-agents-copilot-studio/1-introduction/ , https://learn.microsoft.com/en-us/training/modules/evaluate-publish-manage-agents-copilot-studio/2-plan-run-agent-evaluations/ , https://learn.microsoft.com/en-us/training/modules/evaluate-publish-manage-agents-copilot-studio/3-monitor-improve-agent/ , https://learn.microsoft.com/en-us/training/modules/evaluate-publish-manage-agents-copilot-studio/4-publish-validate-channels/ , https://learn.microsoft.com/en-us/training/modules/evaluate-publish-manage-agents-copilot-studio/5-govern-agent-lifecycle-costs/ , https://learn.microsoft.com/en-us/training/modules/evaluate-publish-manage-agents-copilot-studio/6-exercise-evaluate-publish-support-agent/ , https://learn.microsoft.com/en-us/training/modules/evaluate-publish-manage-agents-copilot-studio/7-knowledge-check/ , https://learn.microsoft.com/en-us/training/modules/evaluate-publish-manage-agents-copilot-studio/8-summary/

These notes are a summary of Microsoft Learn content as of December 2026.
