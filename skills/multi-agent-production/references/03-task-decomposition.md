# 03 Task decomposition for multi-agent systems

What it covers: how to break a request into steps at runtime (prompt chains, planner agents, replanning), how agents pass work to each other without losing context, and how fine to slice the work.

## Unit 1 Introduction
- Orchestration patterns assume you know the task shape at design time. Decomposition is the runtime part: decide per request how to split and route.
- Running example is an investment research platform where requests range from a one-line lookup to multi-day analysis.
- Four skills: prompt chains, planner-driven adaptive decomposition, handoff protocols, granularity tuning.

## Unit 2 Prompt chain workflows
Core idea: one agent, several sequential LLM calls, each output is the next input. It structures reasoning inside one agent; it is not multi-agent.

| Chain type | Shape | Use when |
|---|---|---|
| Linear | A then B then C | Natural hard dependencies (extract, then benchmark, then write commentary) |
| Branching | classify, then route to one of N specialised branches | Input type changes the method (growth vs mature vs asset-heavy company) |

Rules
- Every step has an input contract and an output contract. Prefer JSON with explicit field names so the next step reads fields, not prose.
- The receiving step validates the incoming payload before doing anything. Fail at the boundary, not three steps later.
- Branch choice is made at runtime from the classifier output (include a confidence and reasoning field in the classifier JSON).
- Context injection: pass only what the step needs. Intermediate calculation steps get their direct inputs; the final synthesis step may get the whole chain. Write a small "package context for step N" helper.
- Validate twice per step: schema (fields present, types right) and semantics (values plausible, e.g. a margin of 5000 percent is a parse error). Put validation in a wrapper or decorator so it stays out of the analysis code.
- Checkpoint each step output under a key. On failure, resume from the last good checkpoint instead of rerunning expensive early steps. Course suggests about one hour cache expiry for a slow extraction step (its example step took about 45 s on a 200 page filing).
- Transient errors such as rate limits get exponential backoff (2 s, 4 s, 8 s, then stop). Logic errors fail fast with detailed context.

## Unit 3 Dynamic adaptive decomposition
| | Static | Dynamic |
|---|---|---|
| Plan made | at build time | at runtime by a planner LLM |
| Good for | uniform, predictable work | variable complexity |
| Cost | cheap, predictable, easy to debug | extra latency and tokens for planning, less predictable |

Meta-agent planner
- A planner agent never executes. It reads the request plus an agent registry (each specialist with capabilities, rough latency, rough cost) and emits a JSON plan.
- Each plan item: task id, description, assigned agent, depends_on list, expected output format, reasoning, and optionally a confidence.
- Plan level fields: complexity (simple, moderate, complex) and estimated time.
- Planner rules worth copying: include only needed subtasks; items with no dependencies may run in parallel; end with a synthesis step; fewer steps for simple queries; only assign agents whose capabilities fit.
- Executor loop: repeatedly pick tasks whose dependencies are all done, give them only their dependencies' outputs plus the original query, store results by task id, return the final task output.

Plan and execute
- Planning and execution are separate phases, so there is an inspection gate. In regulated settings a human or policy check can reject a plan (restricted data, rate limits) before any work runs.

Reflection and replanning
- After each task or parallel batch, the planner reviews: original query, current plan, completed results, remaining tasks.
- Three outcomes: continue, modify the remaining tasks while keeping completed work, or full replan from the current state.
- Use a confidence threshold. Cheap confirmation when results match expectations; deeper reflection when confidence is low or something surprising appears (bankruptcy, missing data source, unexpected M&A).
- Cap replanning cycles (the course says typically one) to avoid loops.

Agent selection and depth
- Match tasks to agents by capability text; fall back to embedding similarity when wording differs.
- Feed agent performance back to the planner (e.g. an agent that is weak on some document type gets those tasks rerouted or flagged for a human).
- Depth follows complexity: simple queries get 1 to 2 steps, complex or high-stakes ones get detailed plans with validation checkpoints.
- Low-confidence subtasks get validated (human or validator agent) before spending compute on them.

## Unit 4 Handoff protocols
- Hub and spoke: every result returns to the hub, which reroutes. Handoff: a specialist passes work straight to a peer when it discovers the rest belongs elsewhere. Faster and keeps context, but needs a strict protocol or context collapses.
- Handoff payload should carry: the task, context so far, source agent id, confidence, explicit reason, the output format expected back, and a deadline.
- In the course framework the protocol lives in agent instructions: the source agent's instructions say when to hand off, to whom, and which fields to pass (with a numeric trigger, e.g. foreign revenue above 30 percent); the target agent's instructions state its domain, out-of-scope list, and return format.
- Acknowledgment: the receiving agent checks the task against its stated domain. If out of scope it says why and hands back instead of doing poor work. For high stakes add an explicit confidence field to the return format.
- Constrain the routing graph with an allow list of source to target edges. This blocks surprise paths and helps detect cycles. Context can still be broadcast to all participants while the edge list controls who takes over.

## Unit 5 Handoff reliability and context preservation
- Partial handoff: keep completed work and remaining work in separate fields. The receiver owns only the remaining part and must not redo the completed part.
- Context collapse: A summarises for B, B summarises that for C, details vanish. The rule is raw data is summarised at most once. Prefer giving the receiver the full history plus structured outputs; tell agents to return full structured findings, not compressed summaries.
- Summary unit phrasing: keep a base context plus incremental deltas instead of resummarising.
- Chain depth limit of 3 to 4 handoffs even with full history (token growth hurts quality and cost). At the limit, stop and return to the hub for a fresh plan.
- Failure ladder: retry same agent (transient), reroute to an alternative (capability mismatch), escalate to hub (persistent). After two failed attempts on different agents, escalate to hub or human.
- Log every attempt: source, target, reason, accepted or rejected, result or failure reason. Course example: failure logs showed one specialist rejecting 40 percent of handoffs because senders omitted currency details; fix was making that field mandatory.

## Unit 6 Granularity
| Level | Agents | Works for | Fails for |
|---|---|---|---|
| Coarse | 1 to 2 | simple tasks, tight latency | tasks needing deep specialisation |
| Medium | 3 to 5 | most analytical workflows | very uniform or very unusual tasks |
| Fine | 6 or more | clearly separable specialist parts | tasks sharing one context throughout |

Illustrative numbers from the course (teaching values, not benchmarks)
| | Single | 3 agents | 6 agents |
|---|---|---|---|
| Latency | 42 s | 50 s | 61 s |
| Tokens | 8,200 | 10,600 | 14,300 |
| Quality | 72 | 89 | 92 |
| Resource index | 1.00 | 1.31 | 1.81 |
- Quality to cost ratio = quality gain percent divided by cost increase percent. Medium about 0.77, fine about 0.35. Default to medium; use fine only when quality is worth the cost.

Decision rules
- Measure, do not guess: run the same query set single-agent vs medium vs fine and compare latency, calls, tokens, rated quality.
- Cut at capability interfaces: the next agent must be able to work from this step's output alone. If it needs to know how the previous step worked internally, the boundary is wrong (bad example: page 1 to 50 vs remaining pages).
- Anti-patterns: nano-tasks (price lookup, percent change, JSON formatting as separate agents; use tools instead), redundant coordination (splitting interdependent parts of one balance sheet), decomposing to look sophisticated.
- Stay single-agent when: sub-tasks share the same data, steps are strictly sequential, reasoning must be integrative, coordination exceeds task complexity, or one agent already does it well. Course case: one integrated economics agent beat four split agents by 15 percent quality and 40 percent lower latency.
- Adaptive granularity by query type: public company 3 agents, private company 2, macro 1, quick lookup is a direct tool call. Retest when data or capabilities change.

## Generic / Claude equivalent
| Azure piece | Framework-agnostic or Claude equivalent |
|---|---|
| Microsoft Foundry model deployment | Claude Messages API (Opus, Sonnet, Haiku), or local models via Ollama behind an OpenAI-compatible endpoint |
| Agent Framework chat client per chain step | One Messages API call per step with a JSON schema in the system prompt or a forced tool call for structured output |
| Meta-agent planner + executor | Orchestrator Claude in a tool loop that emits a plan JSON, then a plain Python or TS executor; or Claude Agent SDK main agent spawning subagents per task |
| Agent registry dict | YAML or JSON file of subagent definitions (Claude Code `.claude/agents/*.md` descriptions act as the capability catalogue) |
| HandoffBuilder handoff tools | A `handoff_to(agent, reason, payload)` tool you define; the loop swaps system prompt and tool set; an allow-list dict of edges plus a visited set for cycle detection |
| Context broadcast to all participants | Keep one shared message transcript or event log (SQLite or Postgres table) that every agent reads in full |
| Checkpoint cache with expiry | Redis with TTL, or a SQLite table keyed by run id and step id |
| Embedding capability match | Any embedding model (local nomic or bge via Ollama) plus cosine similarity |
| Human plan review gate | Pause the loop and require approval (Claude Code permission prompt, a CLI confirm, or a dashboard button) |

Pseudo-sketch of the executor, own wording
```
while pending: ready = [t for t in pending if deps_done(t)]; run ready in parallel; reflect(); maybe_replan(max=1)
```

## Knowledge-check facts
1. Planner's plan rests on a wrong assumption revealed by early results. Answer: send the intermediate results and the discrepancy back to the planner so it revises the remaining plan while keeping completed steps. Why: that is the reflection and replanning pattern; restarting wastes work and ignoring it continues down a wrong path.
2. Receiver rejects a handoff as outside its domain. Answer: log the rejection and reason, look up an alternative agent with the needed capability in the registry, reissue the handoff. Why: rejection is a capability mismatch, so reroute (step two of the failure ladder), not a circuit-breaker failure or a forced fallback to the sender.
3. Six agents vs two agents, similar quality, two agents at 40 percent of the time and 35 percent of the cost. Answer: the six-agent design is over-decomposed; extra agents add coordination overhead without quality gain. Why: the granularity rule is to pick the setup with the best quality to cost ratio.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/ ; https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/1-introduction/ ; https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/2-design-prompt-chain-workflows/ ; https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/3-implement-dynamic-adaptive-task-decomposition/ ; https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/4-configure-agent-handoff-collaboration-protocols/ ; https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/5-ensure-handoff-reliability-context-preservation/ ; https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/6-optimize-decomposition-granularity/ ; https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/7-knowledge-check/ ; https://learn.microsoft.com/en-us/training/modules/aaai-apply-task-decomposition-multi-agent-azure/8-summary/
These notes summarize Microsoft Learn content as of December 2026.
