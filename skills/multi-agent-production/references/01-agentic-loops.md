# Designing stateful agentic loops (Microsoft Learn, Foundry Agent Service)

What this module is about: running an agent loop in production, meaning how to react to every way a run can stop, how to add planning and self critique, how to keep session state alive across restarts, how to branch a session, and how to move from the old thread/run API (Agents v1) to the newer Responses API (Agents v2).

Running example in the course: an investment research assistant for a fictional firm that analyses one stock at a time.

## Unit 2. Production loop architecture (v1 thread/run model)

Basic v1 flow: make a thread, add a user message, start a run, wait, read messages. Fine for demos, not for production.

Run status taxonomy (the "stop reason") and what your loop must do:

| Status | Meaning | Loop action |
|---|---|---|
| queued | waiting to start | keep polling |
| in_progress | still working | keep polling |
| requires_action | model asked for tools | run the tools locally, submit outputs, continue |
| completed | done | read result, exit loop |
| failed | error, details in last_error code + message | branch on the code |
| expired | hit the max run time | log, retry with a simpler prompt |
| cancelling | cancel requested | wait for cancelled |
| cancelled | stopped on request | clean up, exit |

- requires_action is the critical path. The run pauses with a submit_tool_outputs action holding a list of tool calls. You execute each one, pair each output with its tool_call_id, submit the batch, and the run resumes. Repeat while the status stays requires_action.
- failed error codes named by the course and their recovery: rate_limit_exceeded gets exponential backoff retry, context_length_exceeded gets prompt or context shrinking, invalid_prompt or bad config fails immediately.
- Context grows linearly with every turn. Track message count and a rough token estimate (characters divided by 4). The course flags 50K estimated tokens as the point to act, against a typical 128K context window.
- Three ways out when near the limit: prune old messages, summarise history into one compact system message, or start a fresh thread seeded with a handoff summary. Selective retention works well: keep user questions and final answers, summarise bulk tool data, drop acknowledgements.

Loop termination, combine all three:
- Max iterations. Around 3 for simple classification, 10 to 15 for multi step research. Always have a cap.
- Resource budget. Stop on cumulative tokens (example budget 120K) or wall time.
- Semantic completion. Agent emits a clear done marker or a structured field like status final. Needs prompt work so the signal is reliable.

Polling vs streaming: polling for backend jobs (simpler code), streaming for user facing UIs (live text deltas, error and done events). Both end with the same run object and statuses.

## Unit 3. Responses API, the Agents v2 model

Concept map:

| v1 | v2 | Change |
|---|---|---|
| Agent with GUID id | Agent with name + version | durable, versioned asset, create once at deploy time |
| Thread (messages only) | Conversation (typed items) | stores messages, tool calls, tool outputs as items |
| Run (async, polled) | Response (sync or background) | returns output items, or raises an exception |
| Message | Item | typed: message, function_call, function_call_output, others |

- Split clients. A project client is the admin plane (create agent versions). An OpenAI compatible client obtained from it is the runtime plane (conversations, responses). Calling responses on the project client is the top migration error.
- Core loop is four steps: create agent version, create conversation, create response referencing the agent by name, iterate output items.
- Tool calls: no requires_action. Scan response.output for function_call items, run them locally, then send a new request whose input is the list of function_call_output items keyed by call_id. The response is never an intermediate state.
- Three context strategies:

| Strategy | Server keeps history | Who controls retention | Use when |
|---|---|---|---|
| Conversation id | yes | service | long sessions, debugging, cross session continuity |
| previous_response_id chain | yes, per response | you pick the chain | stateless flows, branching |
| store=False | no | you, fully | zero data retention / compliance |

- If a conversation exceeds the window, the service truncates the input it sends to the model. The stored conversation is untouched. Facts that must never drop need your own persistence.
- Execution modes: synchronous (default, backend), streaming (UI), background=True (tasks that take minutes; returns in_progress, poll by response id, can reconnect from any process). Example poll interval in the course is 2 seconds.

## Unit 4. Reflection and planning cycles

Reflection is deliberate self critique for quality, not retry on error.

| Pattern | Use when | Typical passes |
|---|---|---|
| Plan then act | task needs explicit decomposition | 1 plan + 1 execute |
| Act then reflect | clear quality criteria exist | 2 to 3 critique cycles |
| Iterative refinement | uncertain solution space | 3 to 5 passes |

- Plan then act: ask for a JSON plan (steps with action and rationale), validate it in code, then execute. Planner and executor can be different agents sharing the same context.
- Act then reflect: after the first answer, inject a critique prompt with domain checklist (finance: unsupported assumptions, missing risks, weak competitor view; code: security, performance; diagnosis: alternative causes) and ask for a revision.
- Stop rules for iterative refinement: self rated confidence 1 to 10 with stop at 8 or more; an external validator agent; or semantic convergence (stop when the diff between passes is small). Recommended threshold 7 to 8. Default cap 3 cycles. A threshold of 6 ships mediocre work, 9 burns cost.
- Diminishing returns: first reflection gives the biggest gain. Cost example: 5K tokens single pass plus 4K per reflection, so 3 cycles is 17K, a 3.4x multiplier.
- Budget by workload: latency sensitive chat max 1 reflection (2 to 3 calls total); accuracy critical 2 to 3 cycles plus external checks; high volume batch no reflection, tune the prompt instead.
- Capture structured reasoning traces with a JSON schema (recommendation, reasoning steps, confidence, revision notes) for audit and future training data.
- v2 version: chain the plan call and the execute call, or each critique call, with previous_response_id instead of injecting thread messages. No polling.

## Unit 5. Session state and context management

Service threads alone do not survive app restarts, cannot be found across instances without the id, give a weak audit trail and no analytics. Persist externally at checkpoints.

Persistence tiers:
- In memory / service only. Fine for stateless lookups where the user can just retry.
- Durable document store (Cosmos DB in the course). Two options: let the platform write thread data to your DB automatically (bring your own storage), or serialise messages yourself into a custom schema when you need extra fields, analytics or compliance shaped records.
- Hot cache in front (Redis). Session id to metadata lookups in under 1 ms, full state load from the durable store only when needed, about 5 to 10 ms.
- Check a managed memory feature (preview in Foundry) before building custom long term memory.

Schema advice: session id, created and updated timestamps, user id, workflow type, messages array. Persist after every run (durable, more writes) or at explicit checkpoints (cheaper, less durable). Session id as partition key is fast for single lookups but weak for cross session analytics; split metadata and messages into separate containers if needed. Restore = create a new thread and replay stored messages in order.

Context window pressure shows as rising cost, rising latency, then overflow. 100 data heavy messages can pass 100K tokens. Strategies:
- Sliding window: archive everything, keep the last N (example 20) in a fresh thread.
- Selective summarisation: keep questions, final answers, errors; collapse long tool output into one summary line.
- Importance weighted pruning: system and user instructions score 9 to 10, final answers 7 to 8, tool results 3 to 4, acknowledgements 1 to 2; drop from the bottom until under a target token count.

Scoping: task scoped threads (one per job, focused, no cross contamination; the course picks this) vs conversation scoped threads (one per user session, carries preferences forward).

v2 still needs your own store for: cross session memory (preferences, past decisions), audit trails with business metadata (conversation items are not queryable), store=False flows, and anything beyond 128K where truncation would drop key facts. Store those facts and inject them as system context each session.

## Unit 6. Fork based sessions and resumption

Fork = checkpoint shared context once, then branch. Git branching analogy.

| Use case | Typical branches |
|---|---|
| Scenario analysis (bull, bear, base) | 2 to 3 |
| Diagnostic alternatives | 3 to 5 |
| Design alternatives | 2 to 4 |
| A/B prompt tests | 2 to 10 |

- v1 mechanics: serialise messages to a named checkpoint document, create a new thread per branch, replay, append the branch instruction, tag with parent checkpoint metadata, run branches (can be parallel).
- Same mechanism gives pause and resume (save on pause, replay on return) and failure recovery (resume from the last good checkpoint with a fixed prompt or tool).
- Lifecycle rules or storage explodes (10 jobs x 3 forks = 30 threads): time based expiry (30 days unless archived, or 7 days for non archived on busy systems), delete after result extraction, archive fork results then delete the thread, delete parent checkpoint when all children finish.
- Fork only when shared setup is expensive or you need parallel alternatives or resumption. Do not fork for sequential try A then B, fully independent tasks, or tiny shared context.
- v2: point several new responses at the same previous_response_id (no serialisation), or copy conversation items into new conversations for long branches. Launch branches with background=True and poll both.

## Unit 7. Migrating v1 to v2

Agents v1 SDK retires 31 March 2027. A migration tool converts code constructs but not stored threads, runs or messages.

Steps: swap SDK package (new major version is not compatible with the old one, update all imports together) then split client, then versioned agents, then conversations, then responses instead of runs and polling, then output item tool handling, then verify.

Tool availability changes: Azure Functions tool removed (move to function tool via MCP or OpenAPI); Connected Agents removed (use workflows and agent to agent); MCP goes from preview to GA; web search new and GA; image generation and A2A new in preview.

Verification checklist: no old imports, agent version has name and version, conversation id created, single turn returns a message item, tool items appear and results submit, second turn remembers the first, forced error is caught by try/except.

Common mistakes: responses on the admin client; leftover requires_action loop that never fires; passing an id where a name is expected (404); not scanning output for tool items; expecting last_error instead of catching exceptions.

Note: the course's own v2 tool snippets use two different item type names between units (function_call / function_call_output in one, tool_call / tool_result in another). Check the live SDK types before copying either.

## Generic / Claude equivalent

| Azure piece | Framework agnostic or Claude equivalent |
|---|---|
| Foundry Agent Service v1 run + status poll | Claude Messages API call; the stop_reason field is the status |
| requires_action + submit tool outputs | stop_reason tool_use: run each tool_use block, reply with tool_result blocks matched by tool_use_id, call again until end_turn |
| completed / failed / expired | end_turn or max_tokens / HTTP errors (429 rate limit, 529 overloaded, 400 context too long) handled with backoff and try/except |
| Responses API v2 output items | Claude content blocks (text, tool_use, tool_result); same iterate and resubmit loop |
| Conversation (server history) | your own message list in Postgres or SQLite; Claude Agent SDK sessions with resume |
| previous_response_id chain / fork | copy the message array up to the fork point and append different branch prompts; Agent SDK session fork |
| store=False | default for Claude Messages API and local Ollama: you always send full history |
| background mode | job queue (Redis + RQ/Celery, or asyncio tasks) storing a job id you poll |
| Agent name + version | prompt + tool definitions in git with a version tag, or a row in a prompts table |
| azure-ai-projects split client | one Anthropic client, or LiteLLM pointing at Claude and Ollama behind one API |
| Cosmos DB checkpoints | Postgres jsonb or SQLite table keyed by session id |
| Azure Cache for Redis | Redis or Valkey |
| Managed Memory preview | your own facts table injected into the system prompt, or a memory MCP server |
| DefaultAzureCredential / Managed Identity | env vars from a secrets store (Vault, SOPS, 1Password CLI), never in code |
| json_schema response format | Claude structured output or a forced tool call whose input schema is the plan |
| Thread summarisation at 50K | count tokens with the token counting endpoint, summarise with a cheap model (Haiku or a local Ollama model), keep summary as a system block; prompt caching for the stable prefix |

Tiny loop sketch, any provider:

```
messages = [user_msg]
for i in range(MAX_ITERS):
    reply = model(messages, tools)
    messages.append(reply)
    if reply.stop == "end_turn": break
    results = [run_tool(c) for c in reply.tool_calls]
    messages.append(tool_results(results))
    if tokens(messages) > BUDGET: messages = compact(messages)
```

## Knowledge-check facts

1. Run comes back requires_action. Answer: it is waiting for tool results, so read the tool calls, execute them, submit the outputs to continue. Why: it is a pause for tools, not an error and not a request for a new user message.
2. 20 to 30 turn session, token cost rising linearly. Answer: periodically summarise older messages into a high priority system message and prune the raw ones it replaced. Why: cuts tokens while keeping key context; deleting the thread loses context and a hard token cap just truncates blindly.
3. Explore two hypotheses from the same research start with least repeat work. Answer: checkpoint the thread at the divergence point, restore into two new threads, run each with its own hypothesis. Why: shared setup runs once and branches stay isolated.
4. v2 response holds one message item and two tool call items. Answer: iterate output, run the functions locally, call responses again with the results as input items. Why: v2 has no requires_action or submit and poll, and function tools are not executed server side.
5. Most significant v1 to v2 changes. Answer: split client (project client plus OpenAI client) and replacing the run polling loop with a synchronous response returning output items. Why: it is not a rename, and the API is not backward compatible.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/1-introduction/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/2-examine-production-agentic-loop-architecture/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/3-examine-foundry-responses-api-v2-model/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/4-implement-agent-reflection-planning-cycles/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/5-design-session-state-context-management/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/6-implement-fork-based-sessions/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/7-migrate-agentic-loops-agents-v1-to-v2/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/8-knowledge-check/ , https://learn.microsoft.com/en-us/training/modules/aaai-design-agentic-loops-azure-ai-agent-service/9-summary/
These notes summarize Microsoft Learn content as of December 2026.
