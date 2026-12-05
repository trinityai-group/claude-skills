# Multi-agent orchestration (Microsoft Learn, Foundry)

What this module is about: deciding whether you really need several agents, picking an orchestration shape (hub and spoke, hierarchical, supervisor), building hub and spoke with agents exposed as tools, running agents in parallel with barriers and failure policies, and choosing a framework.

Running example: a research platform grown from 3 or 4 agents to 12 specialists (equities, fixed income, derivatives, geopolitical risk, compliance, ESG). Pain points that motivate the module: one agent timing out crashes the whole flow, and there is no way to reroute mid run.

## Unit 2. Agentic vs multi-agent

- Agentic = autonomy. The system picks its next action inside a loop (plan, act, observe, reflect) with a termination rule, chooses tools dynamically, accumulates context and adapts to evidence. One agent can be fully agentic.
- Multi-agent = agentic plus two or more agents, each with its own role, context, identity and loop, where the interaction does essential work. Strict subset of agentic.
- Not agentic: one shot chatbots, fixed extract then summarise then classify pipelines, hard coded LLM chains.
- Trap: one agent switching personas or system prompts mid loop is still single agent (one identity, one context, one tool set). Treat it as single agent.

Litmus test: if you removed the second agent and let one agent do everything, would it still work? Yes means consolidate. No means real multi-agent.

Multi-agent is justified only by one or more of:
- Specialisation quality big enough to pay for coordination (a compliance specialist catches what a generalist misses).
- Parallel latency wins on decomposable work (example 30 s sequential down to 10 s).
- Separation of duties (maker cannot be the checker).
- Security boundaries (different data scopes, identities, networks).
- Independent evolution by different teams on different release cadences.

What you sign up for once multi-agent: pattern selection, handoff payload protocols, parallel synchronisation, per agent identity and agent to agent auth, correlated tracing across agents, coordinated versioned releases, per agent cost attribution, guardrails on every agent and every handoff edge. A single agent needs none of these.

## Unit 3. Orchestration architectures

Five flat baseline patterns: concurrent, sequential, group chat, handoff, Magentic-One style orchestrator with specialists. All peers on one level.

Why flat breaks at around 10+ agents:
- Relationships grow as N(N-1)/2, group chats get chaotic.
- Failures cascade with no rule for abort vs continue.
- Nobody owns conflicts between sub domains.
Agent outputs are nondeterministic and need validation, so you need explicit orchestration rather than just a message bus.

| Pattern | How it works | Best when | Risk |
|---|---|---|---|
| Hub and spoke | central orchestrator knows the whole flow, spokes know only their domain; hub can retry with new params, skip optional spokes near a deadline, escalate conflicts | mostly deterministic flow, known spoke order | hub is a single point of failure, complex hub logic hard to debug |
| Hierarchical | top orchestrator over sub orchestrators, each over a cluster; each layer exposes a narrow structured contract | clear org or domain boundaries, sub flows evolve separately | latency between layers, interface versioning |
| Supervisor | reactive: check each output (rules or LLM judge), then route to retry, next step or human | agent quality varies, outputs need gating | complex evaluation logic, retry loops can stall |

- Coordinator role: serialises writes to shared state and manages waits between dependent agents.
- Adding a new specialist in hierarchical only changes its sub orchestrator.
- Patterns are framework independent.

Vocabulary map:

| Name | Mechanism |
|---|---|
| Hub and spoke | spokes registered as tools on a central agent |
| Sequential | prompt chaining, output feeds next input |
| Parallel | fan-out / fan-in with gather and a quorum rule |
| Planner | hub decomposes explicitly before dispatching |
| Maker-checker | supervisor gate, checker validates maker |
| Critic loop | critic returns feedback to the reasoning agent |

## Unit 4. Implementing hub and spoke

- Each spoke becomes one function tool on the hub. The tool description tells the hub's model when to call it, the parameter schema says what the spoke needs (optional knobs like summary vs detailed depth give the hub control).
- Hub prompt holds workflow order and decision logic. Spoke prompts hold only domain skill.
- Orchestration loop: run the hub; when it pauses for tool calls, map each call to a spoke, run the spoke (fresh thread per invocation, poll with a timeout, the course uses 30 s and 0.5 s poll interval), return the spoke's answer as the tool output, resume the hub, repeat until final answer.
- invoke_spoke never raises. On timeout, error status or exception it returns a small structured status object (timeout / error / exception plus spoke name) so the hub can reason about it.

Partial failure recovery (lives in the orchestrator, not in spokes):
- Fallback: substitute data with a flag, for example cached data marked as 30 minutes old; empty result for non critical enrichment.
- Circuit breaker: count consecutive failures per spoke; after 3, open the circuit for a cooldown and answer instantly with a circuit open status instead of calling.
- Graceful degradation: return what succeeded plus a completeness indicator; the hub prompt tells it to caveat missing parts.

Concurrent spokes: when the hub emits several tool calls in one turn, run them together with asyncio.gather and submit all outputs in one go (10 s + 8 s sequential becomes 10 s). Danger: dependent spokes in the same turn. Fix in the hub prompt (finish market analysis before asking for risk), so dependent calls land in separate rounds while independent ones still run together.

## Unit 5. Parallel spawning and synchronisation

- Fan-out with create_task per agent, fan-in at a barrier. Wall time equals the slowest agent (12 s vs 22 s; a report from 90 s to 25 s).
- gather with return_exceptions=True: one failure does not cancel the others; exceptions come back as values you inspect per task.
- asyncio.wait gives finer barriers: FIRST_COMPLETED for racing redundant providers, FIRST_EXCEPTION for fail fast.

Failure policies:

| Policy | Rule | Use when |
|---|---|---|
| Fail-fast | abort and cancel the rest on first failure | every agent critical, partial results worthless |
| Best-effort | use whatever finished, note the gaps | enrichment, partial beats nothing |
| Minimum-quorum | need K of N successes (example 2 of 3) else insufficient_quorum | regulatory or quality floor |

Missing agents in a quorum result are set to null and downstream synthesis must handle that. Insufficient quorum is treated as a workflow failure that may retry or escalate to a human.

Shared state races:
- Preferred: each agent writes its own section, one merge step after the barrier.
- If you need live updates: an asyncio.Lock around writes. Fine when agents mostly think and rarely write, bad when writes are frequent.

Deadlines: give every agent its own timeout derived from the total. Example 60 s total, two rounds: 25 s per round, 10 s left for orchestration overhead. Course example timeouts 15 s for critical agents, 20 s for the optional ESG one.

Quota: parallel calls hit rate limits at once. Size an asyncio.Semaphore from capacity (example 1,000 tokens per minute and 500 tokens per agent means max 2 concurrent).

## Unit 6. Choosing a framework

| Framework | Model | Platform fit | Natural patterns | Maturity |
|---|---|---|---|---|
| Microsoft Agent Framework | typed data-flow Workflow graph, executors and edges, graph checkpointing | native Foundry, managed identity, M365 | workflow, hub and spoke, concurrent | high, recommended successor to SK and AutoGen |
| Semantic Kernel | kernel and plugins, implicit conversation flow | native Foundry | hub and spoke, group chat, handoff | stable, migration guide to Agent Framework |
| LangGraph | explicit state graph, conditional edges, loops back for retries | custom nodes to call Foundry agents; tracing via an Azure integration package | supervisor, sequential pipelines | high, widely used |
| AutoGen | agents in a group conversation, round robin or dynamic turns, max rounds | only the model endpoint, agents live in your process | collaborative debate, adversarial review | legacy but maintained |
| CrewAI | role, goal, backstory; crew like an org chart | only the model endpoint | task delegation, hierarchical teams | low to medium, prototyping |

Decision rules:
- Ecosystem fit and enterprise auth matter most: Agent Framework (or keep SK if already invested).
- Auditable, explicit control flow or many conditional branches (regulatory traces): LangGraph.
- Agents debating improves quality (committee simulation): AutoGen style group chat, or the equivalent group pattern in Agent Framework for new work.
- One week proof of concept: CrewAI, plan to migrate before production because custom retry, partial failure and sync logic get hard.
- Frameworks are thin adapters. Mixing is allowed (main orchestrator in one, a LangGraph sub flow inside). Pick the pattern first, framework second.

## Generic / Claude equivalent

| Azure piece | Framework agnostic or Claude equivalent |
|---|---|
| Foundry Agent Service hub and spoke agents | Claude Messages API: hub gets one tool per spoke; your handler calls the spoke (another Claude call or a local Ollama model) and returns a tool_result |
| requires_action loop on the hub | stop_reason tool_use loop; parallel tool_use blocks in one reply can be run with asyncio.gather |
| Spoke thread per invocation | fresh messages list per spoke call, Claude Agent SDK subagents, or the Agent tool in Claude Code |
| Agent Framework Workflow / LangGraph | LangGraph works with Claude and Ollama directly; Claude Agent SDK for loop plus tools; plain asyncio for small graphs |
| Managed identity per agent | separate API keys or service accounts per agent from Vault or SOPS, scoped tool permissions per agent |
| Rate limit quota | provider rate limits per key; route through LiteLLM or Kong for per agent budgets, retries and fallback models |
| Circuit breaker | small in-process counter, or pybreaker, or gateway level breaker in Kong / LiteLLM fallbacks |
| Cosmos DB shared state | Postgres or SQLite per section rows, merged after the barrier; Redis locks if cross process |
| Distributed tracing | OpenTelemetry spans with one trace id across agents, Langfuse or Phoenix self hosted |
| Per agent cost attribution | log usage tokens per call with agent name, aggregate in Postgres |
| Azure OpenAI endpoint for AutoGen / CrewAI | point them at Anthropic or an Ollama OpenAI compatible endpoint |

Pseudo-code, quorum fan-out with a circuit breaker:

```
async def call(spoke, args):
    if breaker[spoke].open(): return {"status": "circuit_open"}
    try: r = await wait_for(run(spoke, args), timeout=t)
    except Exception: breaker[spoke].fail(); return {"status": "error"}
    breaker[spoke].ok(); return {"status": "ok", "data": r}

res = await gather(*[call(s, a) for s, a in jobs], return_exceptions=True)
ok = [r for r in res if isinstance(r, dict) and r["status"] == "ok"]
if len(ok) < QUORUM: escalate()
```

## Knowledge-check facts

1. A spoke (market data feed) keeps timing out. Answer: a circuit breaker on the hub that stops delegating after a threshold of consecutive failures and returns a graceful fallback for that domain. Why: removing and redeploying is manual and slow, and blind triple retries keep wasting time and tokens on a broken dependency.
2. Four parallel agents, three required and one optional. Answer: gather all four with return_exceptions=True, then treat failure in any required agent as fatal and let the optional one fail quietly. Why: siblings keep running and you apply per agent criticality in one barrier; return_exceptions=False loses the other results on the first error.
3. Code review system needing strict, auditable routing by change type. Answer: LangGraph, conditional edges route to the right reviewer from explicit analysis of the change. Why: AutoGen conversation and CrewAI role delegation keep control flow implicit and hard to audit.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/ , https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/1-introduction/ , https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/2-differentiate-agentic-multi-agent-architectures/ , https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/3-examine-advanced-orchestration-architectures/ , https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/4-implement-hub-spoke-orchestration/ , https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/5-design-parallel-agent-spawn-synchronization/ , https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/6-compare-orchestration-frameworks/ , https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/7-knowledge-check/ , https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/8-summary/
These notes summarize Microsoft Learn content as of December 2026.
