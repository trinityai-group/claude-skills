# Module: Orchestrate a multi agent solution with the Microsoft Agent Framework

Module `orchestrate-semantic-kernel-multi-agent-solution`, 11 units (intro, the framework, orchestration, concurrent, sequential, group chat, handoff, Magentic, exercise, knowledge check, summary). Scenario: DevOps team of agents (monitoring, root cause analysis, automated deployment or rollback, reporting). Lab: an incident manager agent and a devops agent triage log file issues.

## Framework recap for multi agent work

- Open source SDK, provider agnostic. **Chat clients** share one interface (`BaseChatClient`; Azure OpenAI, OpenAI, Anthropic, Foundry and more).
- **Agents** reason with a model, tools and history. Conversation memory lives in **`AgentSession`**; messages carry roles USER, ASSISTANT, SYSTEM, TOOL.
- Tools: custom functions plus built ins (Code Interpreter, File Search, Web Search). Can mix agents from several sources, including Foundry Agent Service, and support human in the loop.

## Why orchestrate several agents

One agent is limited by one prompt and one instruction set. Several agents let you give each a distinct skill or viewpoint, combine their outputs for better accuracy, chain steps so each builds on the last, and route control dynamically.

## Workflows: the engine underneath

- A **workflow** is a structured sequence of steps that can mix agents and plain logic; supports **checkpointing** (save and resume state).
- **Executors**: the workers (an agent or custom code). Take input messages, produce outputs.
- **Edges**: how messages move.
  - **Direct**: A then B.
  - **Conditional**: only if a condition holds (no rooms, so suggest other dates).
  - **Switch case**: route to one of several executors by rule (VIP versus standard).
  - **Fan out**: one message to many executors at once.
  - **Fan in**: many results merged into one step.
- **Events** for observability: `WorkflowStartedEvent`, `WorkflowOutputEvent`, `WorkflowErrorEvent`, `ExecutorInvokeEvent`, `ExecutorCompleteEvent`, `RequestInfoEvent` (external request issued).

## The five patterns

| Pattern | How it works | Use when | Avoid when |
|---|---|---|---|
| **Concurrent** | Same task broadcast to all agents in parallel; results collected independently (agents do not see each other) | Brainstorming, ensemble reasoning, voting or quorum, latency matters, independent specialist views | Steps depend on each other or need strict order, quota limits, shared data conflicts, no way to reconcile contradictions, merging lowers quality |
| **Sequential** | Fixed pipeline; each output is the next input; agents do not choose what is next | Ordered dependent steps, draft then review then polish, data pipelines | Steps could run in parallel, one agent suffices, early failures cannot be stopped downstream, need backtracking or dynamic routing |
| **Group chat** | Shared conversation; a **chat manager** picks who speaks next and when to ask a human | Brainstorming, debate and consensus, cross discipline problems, **maker checker** loops, auditable single thread, human oversight | Simple delegation, real time speed needs, deterministic hierarchy, manager cannot tell when done, too many agents (keep to about three) |
| **Handoff** | One agent at a time fully passes control to the best suited next agent based on context or rules | Expert routing, escalation, fallback, customer support where the needed specialist emerges during the task | Fixed known order, simple rule routing, bad routing would annoy users, parallel work needed, risk of endless bouncing |
| **Magentic** | A **Magentic manager** plans, delegates, tracks progress and adapts, keeping a **task ledger** (goals, subgoals, plan) | Open ended complex problems with no set path, a documented plan for human review, agents with tools that act on real systems | Deterministic path, no need for a plan, simple tasks, speed first, likely stalls or loops |

Maker checker: the maker proposes, the checker critiques and sends feedback, repeat until good. Turn order is run by the group chat manager.

## Building each pattern (SDK shapes)

Common flow for every pattern (knowledge check calls the first step out): **1 define agents and their capabilities**, 2 choose and create the pattern (plus a manager if needed), 3 optional callbacks or transforms for input and output, 4 start a runtime, 5 invoke with the task, 6 read results asynchronously. Same interface for all patterns, so swapping patterns does not mean rewriting agents.

- Agents come from a chat client (`create_agent` in the module, `as_agent` in the current lab).
- **Concurrent**: `ConcurrentBuilder().participants([...]).build()`, `await workflow.run(task)`, `get_outputs()`; each message carries the author name.
- **Sequential**: `SequentialBuilder` with participants, `run_stream(task)`, watch `WorkflowOutputEvent` for the final conversation. Lab form: `SequentialBuilder(participants=[summarizer, classifier, action], output_from="all").build()` then `result = await workflow.run(text); result.get_outputs()`.
- **Group chat**: `GroupChatBuilder` with participants. Custom manager by subclassing **`GroupChatManager`**. Per round the manager calls, in order: `should_request_user_input`, `should_terminate`, then `filter_results` (if ending, summarise) or `select_next_agent` (if continuing).
- **Handoff** (module builds it as a control workflow): Pydantic models for structured JSON replies (`response_format`), small data classes between steps, executors for input storage (save to shared state, forward to classifier), transformation (JSON to typed routing object) and one handler per outcome with guard conditions. Condition factory functions feed `Case` objects in a **switch case edge group**, always with a **Default** case. Assemble with `WorkflowBuilder`, follow first matching case, terminal executor yields output.
- **Magentic**: agents (for example `ChatAgent`), an async event callback (orchestrator messages, agent stream updates, agent messages, final result), `MagenticBuilder` with participants, streaming callback and the **standard manager** (uses a chat client for planning; set max rounds, stall count, reset count), then `run_stream(task)` and read `WorkflowOutputEvent`.

## Choosing quickly

- Need speed and diverse opinions, no dependencies: concurrent.
- Fixed refinement chain: sequential.
- Discussion, review loops, human in the conversation: group chat.
- Do not know which expert until you read the request: handoff.
- Fuzzy goal, need a plan and adaptation: Magentic.
- No code, portal design: Foundry workflows instead (`10-workflows.md`).

## Knowledge check facts

- First step of the unified orchestration flow: **define your agents and describe their capabilities**.
- Brainstorming and collaborative problem solving: **Group chat**.
- Dynamically transferring control by context or rules: **Handoff**.

Sources: https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/ (units 1 to 11) · lab https://microsoftlearning.github.io/mslearn-ai-agents/Instructions/Exercises/08-agent-framework-multi-agents.html
These notes summarize Microsoft Learn content as of December 2026.
