# 01 Harnesses, orchestration and the agent lifecycle

Module: Explore Microsoft Copilot Studio and agent harnesses (PL-7008, module 1). Conceptual module, no build steps.

Naming note: the **Microsoft Copilot harness** used to be called the **GitHub Copilot harness**. Older docs, screenshots, videos and even Learn URLs (for example `4-explore-github-copilot-harness`) still use the old name. Treat them as the same thing.

## Three moving parts

| Part | What it is | What it does not do |
| --- | --- | --- |
| Agent | The solution you design: purpose, instructions, knowledge, tools, limits | Does not reason by itself |
| Model | Generates language and reasons over what it is given; differs in speed, cost, depth | Does not define the business role or connect to systems |
| Harness | The runtime that coordinates model calls: which context to send, how to read the reply, which features are available, what happens next | Not a UI preference; it is architecture |

Two agents on the same model can behave differently on different harnesses.

## Orchestration options

- **Classic orchestration** (standard harness only): matches the user message to a topic by maker-written trigger phrases.
- **Generative orchestration** (standard harness): picks topics, tools, knowledge and other agents from their descriptions. Default for new standard agents unless an admin or prebuilt template says otherwise.
- **Enhanced orchestration model** (Microsoft Copilot harness, always on): plans a multistep goal, picks capabilities, checks each result, re-plans, asks for missing info, stops when done or when it cannot continue safely.

Reasoning and multi-tool use are not exclusive to the Copilot harness; a generative standard agent can do some of it too.

## The three harnesses

| | Microsoft Copilot harness | Customer Conversation harness (preview) | Standard harness |
| --- | --- | --- | --- |
| Best for | Reasoning-heavy, multistep, ambiguous business processes | Customer service over voice and website chat | Structured, predictable conversations; reusing existing topics and agent flows |
| Design style | Goal + instructions + knowledge + tools + skills + limits | Specialist sub-agents, each with a defined human escalation path | Topics, trigger phrases, questions, conditions, branches, tools |
| When things go wrong | Re-plans from results | Hands off to a human representative | Follows authored paths / orchestration |
| Files | Can create, edit and reason over files | Not a focus | Not a focus |
| Skills and memory | Yes | Yes (Generative skills + deterministic Topic skills; memory stores structured customer context) | Not a focus |
| Publishing | Internal or external | Website chat or a phone number (has a **Deploy** tab for Speech and Chat) | Internal or external |
| Billing | Copilot Credits, harness-specific rates; build, Preview, tests and evaluations consume credits before publishing | Copilot Credits, customer-conversation rates | Copilot Credits; billing starts after publication |

Same feature name does not mean same behaviour across harnesses (skills and memory differ).

## Selection sequence (ask in this order)

1. What is the dominant job: customer service over voice/chat, reasoning-heavy process, or rule-based conversation?
2. Needed control model: specialist sub-agents with human escalation, maker-defined fixed paths, or dynamic planning?
3. Does it need many tools, memory, or recovery from mid-task failure?
4. Where must users reach it?
5. Which licensing and consumption model fits?

No single feature (reasoning, fixed steps, tools) picks the harness on its own because capabilities overlap. Pick the harness before authoring detail: switching later means rebuilding or reconfiguring and re-testing. A preview upgrade feature copies a standard agent into a new Copilot-harness agent (original untouched, not everything carries over, not for production).

## Copilot harness components (Build tab)

- **Instructions**: role, behaviour, boundaries.
- **Knowledge**: websites, files, SharePoint, business data.
- **Tools**: live data or actions via connectors, workflows, MCP and other integrations.
- **Skills**: reusable instructions for one kind of task.
- **Model**: chosen for the work, speed and cost.
- **Connected agents**: delegate specialist work to another agent.
- **Memory**: keeps relevant details across interactions when enabled (production-ready preview; confirm availability).

Fixed-sequence steps (same validation and approval every time) belong in a workflow the agent calls once it has gathered the inputs.

## Control boundaries

- **Proceed** for low-risk, reversible actions (reading approved info).
- **Confirm** before sending messages, creating requests, updating records.
- **Escalate** when human judgement, formal approval or privileged access is needed.

Instructions are not security. Enforce access with authentication, permissions, data policies and connector controls.

## Lifecycle and authoring tabs

Lifecycle: **Create** > **Build** > **Test** (Preview and evaluations) > **Publish** > **Monitor**, then loop: make one focused fix, retest, republish.

Workspace tabs for a Copilot-harness agent:
- **Build**: configure everything listed above.
- **Preview**: try single conversations while building.
- **Evaluate**: run a saved test set to measure quality and compare versions (production-ready preview).
- **Monitor**: sessions, outcomes, feedback, tool activity, Copilot Credit use. Can be opened before publishing but real data only appears after people use the published agent.

## Exercise: pick a harness (no environment needed)

- Contract review: file-heavy extraction, playbook comparison, customer lookups, exceptions to a lawyer, order of steps depends on results -> **Microsoft Copilot harness**.
- Extend an existing equipment-return agent, keep its approved topics and agent flows -> **standard harness** (reuse is the deciding factor; fixed questions alone would not decide, since Customer Conversation also has Topic skills).
- Retail order support over web chat and phone, delivery and returns specialists, human transfer -> **Customer Conversation harness**.
- Mixed requirements: find the dominant job; a solution can combine agents and workflows but each agent runs on exactly one harness.

## Knowledge-check facts

- Invoice review with several tools and re-planning on mismatch -> Microsoft Copilot harness.
- Extend existing standard topics/agent flows without rebuild -> standard harness.
- Web chat + phone, specialist sub-agents, human transfer -> Customer Conversation harness.
- Answer from current policy docs and create a ticket -> configure **knowledge** and **tools**.
- Choose the harness first because it decides how the agent works, which features exist and how usage is billed (it is not just the model, and it is not freely switchable later).

Sources: https://learn.microsoft.com/en-us/training/paths/create-agents-github-copilot-harness-copilot-studio/ , https://learn.microsoft.com/en-us/training/modules/explore-copilot-studio-agent-harnesses/ (units 1-introduction, 2-understand-agent-harnesses, 3-compare-agent-harnesses, 4-explore-github-copilot-harness, 5-understand-agent-lifecycle, 6-exercise-select-harness, 7-knowledge-check, 8-summary)

These notes are a summary of Microsoft Learn content as of December 2026.
