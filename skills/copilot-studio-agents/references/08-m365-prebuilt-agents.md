# 08 - Microsoft 365 Copilot prebuilt agents

Learning path: **Enhance your productivity with prebuilt Microsoft 365 Copilot agents** (beginner, no prerequisites, 1 module).
Module: **Explore prebuilt Microsoft Copilot agents** (11 units, about 57 minutes). The module is ai-assisted and dated September 2026.

Agents covered in depth: **Analyst**, **Researcher**, **Prompt Coach**, **Idea Coach**, **Writing Coach**.
Unit numbering on Learn skips 6 (there is no unit 6 page; it returns 404). The module itself says Microsoft keeps adding agents, so the list is not complete.

## Core ideas that apply to every prebuilt agent

- They live inside **Microsoft Copilot Chat** (the Copilot app at m365.cloud.microsoft.com). Nothing to build or train.
- Each one is tuned for one kind of job, so you pick the agent that fits the task instead of using plain chat for everything.
- They only see content the signed-in user already has permission to read, and they follow tenant policies.
- Their output is a draft. A human still checks facts and makes the decision, especially for high-stakes work.
- The exercises require your own licensed Copilot access plus Microsoft 365 data ("bring your own subscription"); Learn gives no course tenant.

## How to open a prebuilt agent (exact UI)

1. Go to `https://m365.cloud.microsoft.com` and sign in (the lab uses **Microsoft Edge**).
2. In the left navigation pane, look under **Agents** and select the agent (for example **Analyst** or **Researcher**).
3. If it is not pinned there, select **More agents**. The **Agent Store** window opens.
4. In the **Agent Store**, go to the **Built by Microsoft** section and pick the agent.
5. Each agent shows built-in suggested prompts; trying one or two is a quick way to learn its scope.
6. To attach a file (Analyst exercise): in the prompt box select **Add and manage sources** (the **+** icon), then **Upload images and files**, and choose the file.

## Analyst

What it does
- Turns structured data (tables, spreadsheets) into findings: trends, segment comparisons, anomalies, forecasts, what-if scenarios, and charts.
- In supported experiences it writes and runs **Python** to do the maths, and shows the steps so you can audit how it got the answer.
- Good for follow-up questions on the same dataset: change the chart, simplify the explanation for a non-technical reader, filter regions.
- No need to know advanced Excel formulas or BI tools; it understands business wording.

When to use it rather than a custom Copilot Studio agent
- One-off or recurring analysis of a file the user already has (business reviews, KPI tracking, survey results, outlier hunting).
- Build a custom agent instead when the analysis must follow fixed company rules every time, pull live data through a connector, or be shared as a governed tool for a team.

Prompt tips
- Upload or reference the file, then ask for one thing at a time: "top three trends", then "average per category", then "bar chart comparing X, Y, Z".
- Name the columns, time window and chart type you want.
- Prompt families from the unit: summarise, visualise, compare and filter, time-based, predictive or what-if.

Limits
- Needs clean, well-structured tabular data; messy or freeform input (screenshots, handwritten notes, prose) must be organised first.
- Not a replacement for an expert's interpretation or for human review of big decisions.
- Works on the data in the files given, not real-time feeds; rerun after the source changes.
- May miss subtle data inconsistencies.
- Not a substitute for enterprise BI (large reporting, dashboard design, data modelling).
- Very specialised queries may still need manual work.

Exercise recap (Use the Analyst agent, 10 min)
- Download the Project Nexus survey workbook, open **Analyst**, upload it via **Add and manage sources** > **Upload images and files**.
- Ask for the top three trends, then the average rating per survey category, then accept or request a bar chart of the four category averages.
- Optional extras: correlations, share of low scores, comment themes, recommendations, pie, radar, histogram, scatter, heatmap, box plots.

## Researcher

What it does
- Multistep research that combines the user's Microsoft 365 work data (files, emails, chats, meeting content) with approved web sources where the organisation allows web access.
- Produces structured, cited output so the reader can check the sources.
- Typical outputs: executive summaries, meeting or proposal background, competitor and trend comparisons, reports, white papers, briefings, go-to-market drafts, whitespace analysis, quarterly client reviews.
- May ask clarifying questions first (scope, detailed report vs. high-level summary, format).

When to use it rather than a custom agent
- Ad hoc research across what the user can already see.
- Build a custom agent when the knowledge set must be curated and fixed (specific SharePoint sites, policies), when answers must stay inside approved sources only, or when the job is repeated by many people with the same rules.

Prompt tips
- Be specific: time frame, region, industry, document or project name. Vague prompts give broad answers.
- Exercise pattern: "gather and summarise recent discussions, documents and emails about <topic> from the past 90 days", then narrow with "list my action items", "key decisions", "draft an email to the team".
- Other useful families: decisions in the last month, missed follow-ups from a meeting, one-page status update, open questions, list and link budget files from the last 60 days.

Limits
- Does not replace subject-matter experts or human judgment on sensitive topics.
- Source reach depends on what the organisation has enabled; it cannot reach every external or subscription-only system without integration.
- Permission-trimmed: missing results can simply mean the user lacks access.

## Prompt Coach

What it does
- Helps write better prompts: rewrites vague ones, explains why a prompt underperformed, teaches reusable patterns for writing, data analysis and brainstorming, and offers templates.
- It is a prompt-design helper; it does not perform the task.

When to use it
- Copilot's answer missed the mark and you want to fix the instruction before retrying.
- Building a personal prompt library for repeated tasks.

Limits
- Cannot run the prompt; you take the improved prompt to another agent such as Analyst or Researcher.
- Does not know your exact files, apps or system context, so advice is general.
- No domain expertise and no fact-checking; it assumes good intent and only improves clarity.

## Idea Coach

What it does
- A sounding board for ideas: refines early concepts, stress-tests plans for risks and gaps, expands options, reframes messaging for an audience (for example senior leadership or non-technical readers), can run structured lenses such as a SWOT.

When to use it
- Before sharing a proposal or pitch, to get critique and alternatives.

Limits
- Not a decision-maker.
- Output quality depends on how much context you give.
- Does not know your audience or company culture.
- Does not validate facts; send research or data checks to Researcher or Analyst.

## Writing Coach

What it does
- Improves clarity, tone, structure, style, grammar and consistency in emails, reports, proposals and presentations.
- Can draft openings, conclusions and transitions, make text more persuasive, and adapt it for a different audience.

When to use it
- Revising your own draft before it goes out.

Limits
- Needs direction: state goal, audience and context, then review the result.
- No subject-matter validation or fact-checking.
- Not a replacement for a human reviewer on high-stakes messages.
- May misread specialised or industry-specific intent.

## Quick chooser (from the module summary)

| Need | Agent |
| --- | --- |
| Forecast, trend analysis, insights from a spreadsheet | **Analyst** |
| Concise overview, content summary, structured research with citations | **Researcher** |
| Feedback on a proposal, improve an idea before sharing | **Idea Coach** |
| Fix clarity, tone or grammar in a draft | **Writing Coach** |
| Output was not what you expected, rework the prompt | **Prompt Coach** |

## Prebuilt agent vs. custom Copilot Studio agent (our rule of thumb)

The module does not compare them directly; this is a synthesis for the skill.
- Prebuilt: zero setup, personal productivity, uses whatever the user can see, generic behaviour.
- Custom (Copilot Studio): fixed instructions and boundaries, curated knowledge, connector or workflow tools, approval steps, evaluation, controlled publishing to Teams and Microsoft 365 Copilot, governance and Copilot Credit billing.
- Start with a prebuilt agent to prove the need; build custom when the behaviour must be repeatable, grounded only in approved sources, or must take actions.

## Agent Store and sharing notes

- The **Agent Store** window (opened from **More agents**) has a **Built by Microsoft** section where the prebuilt agents live.
- The exercise "use an agent of your choice" asks you to pick any Built by Microsoft agent other than Analyst or Researcher, try its suggested prompts, run three to five queries, check what data it can reach (calendar, mail, files, org data), and ask for a concrete output such as a summary, plan or status update.
- The module does not cover licensing tiers, usage caps, pinning, or how to share prebuilt agents. Treat those as not stated.

## Knowledge-check facts

The module assessment has five questions. Correct answers are inferred from the unit text (Learn does not show them without signing in):
1. Analyst advantage: it can run Python in supported experiences and refine its analysis. (Wrong options: handles unstructured text and images with high accuracy; removes the need for human review.)
2. Researcher strength: multistep research with well-structured, cited insights. (Wrong: equally good on structured and unstructured data; reaches subscription-only databases without integration.)
3. Writing Coach strength: improves clarity, tone and grammar with real-time suggestions. (Wrong: writes full reports with no direction; flags factual inconsistencies.)
4. Use Prompt Coach to refine an instruction before submitting it to Copilot. (Wrong: running Python on a spreadsheet; multistep cited research.)
5. Idea Coach strength: develops, organises and evaluates ideas through guided brainstorming. (Wrong: verifies every factual claim; manages SharePoint permissions.)

Other testable facts
- All prebuilt agents respect existing Microsoft 365 permissions and policies.
- Analyst is strongest on structured, tabular data and is not real-time.
- Researcher can use web content only where web access is enabled.
- Prompt Coach never executes the prompt.
- Idea Coach and Writing Coach do not fact-check.
- The set of prebuilt agents changes over time.

Sources: https://learn.microsoft.com/en-us/training/paths/enhance-productivity-prebuilt-agents/ , https://learn.microsoft.com/en-us/training/modules/explore-prebuilt-microsoft-365-copilot-agents/ (units 1-introduction, 2-examine-analyst-agent, 3-exercise-analyst-agent, 4-examine-researcher-agent, 5-exercise-researcher-agent, 7-examine-prompt-coach-agent, 8-examine-idea-coach-agent, 9-examine-writing-coach-agent, 10-exercise-agent-choice, 11-knowledge-check, 12-summary), plus the linked MS-4019 lab pages on microsoftlearning.github.io for exercises 03, 05 and 10.

These notes are a summary of Microsoft Learn content as of December 2026.
