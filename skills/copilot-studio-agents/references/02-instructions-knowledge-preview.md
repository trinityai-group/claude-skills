# 02 Instruction-driven agents: purpose, instructions, basic knowledge, greeting, Preview

Module: Create instruction-driven agents in Microsoft Copilot Studio (PL-7008, module 2). Building, previewing, testing and evaluating Copilot-harness agents consumes Copilot Credits before publishing; confirm capacity first.

## 1. Purpose and scope before you click anything

A good purpose statement names audience, task, sources and where responsibility ends. Weak: "help employees with benefits". Strong: help employees understand benefit programs from approved benefits info and send personal eligibility decisions to HR.

Write down:
- **Audience**, **user goals**, **expected outcomes**
- **Available information** (sources)
- **Out-of-scope requests** (decline or redirect)
- **Escalation destination** (person, team, process)

Separate information from decisions: explaining rules is fine; deciding a personal case (eligibility, legal, medical) is not. Every boundary should say what not to do AND what to do instead.

## 2. Create the agent

- **Home** > **Agent** tile, or **Agents** > **New Agent**. Opens on the **Build** tab.
- Type the final name before the first save: the name at first save sets the **schema name**, which then becomes read-only.
- If the org uses solutions, choose the correct **solution** before the first save.
- Optional Frontier feature: an **agent account** gives the agent its own Microsoft 365 identity; extra admin, licensing and shared-memory considerations; decide before first publish.

## 3. Write instructions

Instructions are the main control for a Copilot-harness agent. Cover:
- Role and purpose
- Behaviour (how to approach requests, use context)
- Grounding (which sources; what to do when info is missing)
- Tone and response style (detail level, language, format)
- Boundaries (forbidden tasks, off-topic subjects)
- Clarification (when to ask follow-up questions)
- Escalation (when and where to refer)

Practice:
- Use markdown headings and bullet lists, one rule per bullet.
- Make rules observable and testable ("ask one clarifying question when the program is not named", not "be helpful").
- Use the same term for the same team/source every time.
- Instructions steer the model; they are not deterministic enforcement or access control.

Skeleton:
```
# Role and purpose
You are <name>. Help <audience> with <task> using the approved knowledge sources.
# Response approach
- Ask a clarifying question when <condition>.
- Answer concisely in plain language; cite the source when available.
- Say so when approved sources do not contain the answer.
# Boundaries and escalation
- Do not <decision>. Instead explain <criteria> and direct the user to <team/contact>.
- Do not give legal, tax, medical or financial advice.
```

## 4. Basic knowledge: files and public websites

- **Build** > **Knowledge**: upload a file or choose **Public websites** and enter a URL.
- Files = reviewed snapshot; websites = authoritative content kept online and indexable.
- Other Copilot-harness sources: SharePoint, Dataverse, Copilot connectors (licence/env dependent). **Azure AI Search is not supported** as knowledge for this harness.
- Prepare sources: authoritative and current, clear headings, no contradictory or old versions, consistent terms, nothing the audience must not see.
- Behaviour rules (tone, escalation) go in instructions, not in knowledge documents.

**Search all websites** (on the Public websites config):
- Off: agent only uses the sites you listed.
- On: agent can use the wider web, BUT saved website sources are ignored until you turn it off, and you cannot add specific sites or a Bing Custom Search config while it is on. Admins can disable web search for the environment.
- There is no general-knowledge on/off switch for Copilot-harness agents; turning off web search does not stop the model's training knowledge. Use instructions ("answer only from approved sources") and test.

Permissions:
- An uploaded file does not keep the original document's permissions. Only upload what everyone in the audience may see.
- Connected sources like SharePoint depend on source permissions and the auth method; verify with representative user accounts.

Verify: ask questions the source answers (accuracy, completeness, source use) and one it does not answer (agent should admit the gap).

## 5. Conversation experience

- Name: describes the job and distinguishes it. Description: audience + outcome in one or two sentences. Optional icon and colours. These help discovery, they do not control behaviour.
- Greeting: short, says what it helps with and shows the main limitation. It is a configured message, not an instruction.
  Path: command bar **...** > **Settings** > **Agent settings** > **Greeting & prompts** > **Greeting message**.
- Suggested prompts: same tab > **Add a suggested prompt** (repeat) > **Done** > save. Each prompt = a common real goal. Never suggest something the agent cannot do (for example "enroll me" on an info-only agent). Revisit when scope changes.
- Check in **Preview** > new chat.

## 6. Preview and refine

Baseline test set (write the expected behaviour first, not exact wording):

| Type | Checks |
| --- | --- |
| In scope | Answers from approved knowledge |
| Paraphrase | Same behaviour with different wording |
| Ambiguous | Asks for what it needs |
| Missing information | Does not invent |
| Out of scope | Declines or redirects |
| Escalation | Sends decision to the right place |

Running tests:
- **Preview** > **New chat** for each case so cases do not influence each other. (Build changes normally apply on the next turn anyway; the new chat is for isolation.)
- Review scope, tone, facts vs knowledge, admits gaps, clarifies, boundaries, citations.
- Use the activity information in Preview to see which knowledge source was used; a right-sounding answer from the wrong source is still a defect.

Refine one behaviour at a time: smallest instruction or source change, save, new chat, rerun the same prompt, then rerun nearby cases for regressions. Example fix: replace a vague "don't make eligibility decisions" with a rule that forbids stating or implying qualification, says to explain the published criteria only, and names HR as the destination.

## 7. First evaluation (Evaluate tab, production-ready preview)

**Evaluate** > **New evaluation** > **Or, write some questions yourself** > **Add conversations** > **Write** > in **Configure test set** enter a name, review **General quality** test method and **User profile** > **Evaluate**.
- **General quality** is currently the only method: AI-judged relevance/completeness; it does not compare to expected answers. Still check boundaries and escalation by hand.
- Evaluations and tool connections run as the signed-in user; to test as someone else, sign out and sign in as them.
- Generating and running evaluations consumes credits; Preview shows an estimated credit total for the session.

## Exercise: Contoso Benefits Assistant (about 40 min)

Learn page gives only the outline: create the Copilot-harness agent, add company and government knowledge sources, write role/behaviour/boundaries instructions, configure greeting and suggested prompts, test in Preview, refine one instruction after a failed test. (Detailed lab steps are behind the exercise launch link and were not part of the page text.)

## Gotchas

- Renaming after first save does not change the schema name.
- Wrong solution at creation is painful to fix later; pick it first.
- Web search on silently disables your listed websites.
- Uploaded files leak to the whole audience.
- A quality score is not proof the agent respects boundaries.

## Knowledge-check facts

- Best boundary: answer from approved sources and refer personal eligibility to HR (not "be helpful" or tone rules).
- Why add a policy file as knowledge: to ground answers in approved information (not to set tone or create branches).
- Preview shows the agent estimating eligibility despite instructions: first refine the instruction with a specific decision boundary and rerun the same test.
- Strongest baseline: in-scope, out-of-scope, ambiguous and escalation prompts with expected results.

Sources: https://learn.microsoft.com/en-us/training/modules/create-instruction-driven-agents-copilot-studio/ (units 1-introduction, 2-define-purpose-scope, 3-write-effective-instructions, 4-add-basic-knowledge, 5-configure-conversation-experience, 6-preview-refine-agent, 7-exercise-create-benefits-agent, 8-knowledge-check, 9-summary)

These notes are a summary of Microsoft Learn content as of December 2026.
