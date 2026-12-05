# Module 10 notes: Develop AI-enabled apps with the GitHub Copilot SDK

From the path "Develop agents and applications using agentic programming tools". The SDK is in Technical Preview, so names and options may change; check the repo docs before coding. For deploying SDK apps to Azure, the separate `azure-hosted-copilot-sdk` skill applies.

## Agents in one paragraph
- An agent pursues a goal: it reasons, plans, calls tools, keeps context and loops (reason, act, observe) until done. A chatbot follows set paths; a script follows fixed rules.
- Patterns named: ReAct (reasoning and tool calls in one loop) and RAG (fetch documents to ground answers).
- Use an agent when a task spans several systems, several steps or decisions, and can run with little oversight. A single lookup does not need one.

## What the SDK is
- Lets your own app embed the same agent engine that runs GitHub Copilot CLI: agent loop, tool calling, model choice, streaming, context handling, auth.
- Flow: your app, then the SDK client, then JSON-RPC, then Copilot CLI running in server mode as a local process. The SDK starts and stops that process.
- Packages: Node or TypeScript `@github/copilot-sdk`, Python `github-copilot-sdk`, Go `github.com/github/copilot-sdk/go`, .NET `GitHub.Copilot.SDK` (tools via `Microsoft.Extensions.AI`).
- .NET needs .NET 8+, Copilot CLI on PATH, a Copilot subscription or BYOK.
- Auth options: signed-in CLI user, OAuth GitHub App user tokens, env vars `COPILOT_GITHUB_TOKEN`, `GH_TOKEN` or `GITHUB_TOKEN`, or BYOK (your own OpenAI, Azure AI Foundry or Anthropic key, no Copilot seat needed).
- Model per session; route cheap models to routine work and stronger ones to hard reasoning.

## Core objects
- `CopilotClient`: one per app (singleton). Options `AutoStart` (launch CLI on first session), `LogLevel`, `CliPath`, `GithubToken`. Call `StartAsync()`.
- `CopilotSession`: one conversation or task, with its own history, model, system message and tools. Created by `CreateSessionAsync(SessionConfig)`.
- `SessionConfig`:
  - `Model`
  - `SystemMessage` with `Mode` `Append` (add to the default) or `Replace` (yours only) and `Content`
  - `Tools`
  - `InfiniteSessions` (`InfiniteSessionConfig`): automatic context compaction for long sessions. `BackgroundCompactionThreshold` is the context fill percentage that starts compaction in the background; `BufferExhaustionThreshold` is the percentage that forces it to avoid overflow.
- Send with `session.SendAsync(new MessageOptions { Prompt = ... })` and always await with a timeout.

## Tools
- In .NET: `AIFunctionFactory.Create(handler, "tool_name", "when to use it")`, with `[Description]` on each parameter so the model fills values correctly.
- Keep tools in one service class; one job per tool; clear names and descriptions; not too many tools.
- Catch errors inside the handler and return a readable error string so the model can explain or try another path, instead of throwing.

Sketch (own wording, .NET):

```csharp
var tools = new List<AIFunction> {
  AIFunctionFactory.Create(
    async ([Description("Job number from the quote")] string jobId) =>
      await jobs.GetStatusAsync(jobId),
    "get_job_status",
    "Return the current stage and next visit date for a roofing job.")
};
var session = await client.CreateSessionAsync(new SessionConfig {
  Model = "<model id>",
  SystemMessage = new SystemMessageConfig { Mode = SystemMessageMode.Replace,
    Content = "You answer customers about their own job only. Escalate disputes." },
  Tools = tools
});
```

## Events
| Event | Use |
|---|---|
| `AssistantMessageEvent` | full response text (collect for non-streaming) |
| `AssistantMessageDeltaEvent` | token chunk in `Data.DeltaContent` (stream to a chat UI) |
| `SessionIdleEvent` | all work including tool calls finished; complete your awaiting task here |
| `SessionErrorEvent` | failure, message in `Data.Message` |
| `ToolExecutionStartEvent`, `ToolExecutionCompleteEvent` | a tool ran (good for logs and progress) |

Pattern: subscribe with `session.On(evt => switch ...)`, collect text, and resolve a `TaskCompletionSource` on `SessionIdleEvent` so event code fits async/await.

## Session hooks (guardrails in code)
- `OnPreToolUse`: runs before a tool call and returns `PermissionDecision` `Allow`, `Deny` or `Ask` (ask the user). Main place for approval rules, such as refunds over a limit.
- `OnPostToolUse`: log or trim results before the model sees them.
- `OnUserPromptSubmitted`: inspect or rewrite the user prompt.
- `OnErrorOccurred`: return `ErrorHandling` `Retry`, `Skip` or `Abort`.
- `OnSessionStart`, `OnSessionEnd`: setup, cleanup, audit.
- Guardrails come from three places: which tools exist, the system prompt, and code checks in handlers and hooks.

## Design checklist
- Context: system prompt with role, capabilities, workflow steps, rules; plus user data injected at session start.
- Tools: the actions, with schemas and business logic in handlers.
- Policies: in the prompt, in handler validation, in hooks.
- Failure plan: retry, alternative path or escalate; say which in the prompt and in `OnErrorOccurred`.

## Two deployment patterns
Customer-facing (support, sales):
- Prompt sets tone, length (for example three sentences unless asked), and asks a clarifying question when unsure.
- Inject the signed-in user's context; rule that it only discusses that user's data; tools return the minimum fields (city, not full address).
- RAG tool such as `search_knowledge_base(query)` for policies and products; keep the source current.
- `escalate_to_human(reason)` tool that passes the gathered context; at launch, route replies through a human review queue.

Back-office or autonomous (finance, stock, IT ops):
- Structured tool parameters, never free text into systems; maths in tools, not in the model.
- Replay historical cases and compare with what staff decided before go-live.
- Started by cron or webhook; one fresh session per task or event so contexts do not mix.
- Handlers: retries with backoff, timeouts, one tool per atomic transaction, least-privilege service accounts, audit log of every call marked as agent-made.
- Human safety net: `notify_manager(issue)` tool, regular expert review, a switch that drops the agent to advisory mode (log recommendations, take no action).
- Cost: cheaper model for routine steps, batch many items in one session, split analysis and execution into separate sessions with different tools.

Business examples in the module: e-commerce returns, CRM lead scoring and outreach, invoice matching against purchase orders with variance limits, inventory rebalancing, first-response IT incidents (starting with safe actions only).

## Mapping to the Claude stack
- Same shape as the Claude Agent SDK: client, session, tools, hooks with allow, deny or ask before tool use, streaming events. If a client is on GitHub Copilot already, this SDK is an option; otherwise build the same design on the Claude Agent SDK.
- The customer-facing vs back-office split, the escalation tools and the advisory-mode switch carry over to any agent framework.

## Knowledge-check facts
The knowledge-check page loads in the browser, so questions were not captured. Key points: SDK talks JSON-RPC to Copilot CLI in server mode; `SessionIdleEvent` means the turn is done; `AssistantMessageDeltaEvent` is for streaming; `OnPreToolUse` returns Allow, Deny or Ask; BYOK removes the need for a Copilot subscription; infinite sessions compact context automatically.

Exercise (external GitHub lab): add an AI support agent with order lookup and return tools to a Blazor e-commerce portal.

Sources: https://learn.microsoft.com/en-us/training/modules/develop-ai-enabled-apps-using-github-copilot-sdk/ (units 1-introduction, 2-what-ai-agent, 3-what-github-copilot-sdk, 4-examine-ai-agent-use-cases, 5-design-ai-agents, 6-implement-ai-agents-github-copilot-sdk, 7-adapt-extend-ai-agents, 8-exercise-integrate-ai-agent-github-copilot-sdk, 9-knowledge-check, 10-summary)

These notes summarize Microsoft Learn content as of December 2026.
