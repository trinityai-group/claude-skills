---
name: github-copilot-dev
description: Playbook for working with GitHub Copilot in VS Code, based on the Microsoft Learn path "Get started with AI-assisted development" (AZ-2007) and its Applied Skill. Use when the user asks how to use Copilot (Ask, Plan or Agent agents, inline chat, Quick Chat, smart actions, slash commands like /explain /fix /tests /setupTests /doc, chat variables like #codebase, Next Edit Suggestions, code review with Review selection or Review changes, terminal quick fix, Test Explorer test generation), wants to set up Copilot custom instructions (.github/copilot-instructions.md, *.instructions.md with applyTo, prompt files, chat modes), wants to plan a vibe coding project with Copilot Agent, or is preparing for the "Accelerate AI-assisted development by using GitHub Copilot" credential. Also covers the path "Develop agents and applications using agentic programming tools": custom Copilot agents (.agent.md, tools field, handoffs with send false, subagents, user-invokable, target cloud), prompt files (.prompt.md as slash commands), AGENTS.md and CLAUDE.md as Copilot instructions, Copilot hooks, spec-driven development with GitHub Spec Kit (specify CLI via uv, constitution.md, /speckit.specify, /speckit.clarify, /speckit.plan, /speckit.tasks, /speckit.analyze, /speckit.implement, team and CI governance), and the GitHub Copilot SDK (CopilotClient, sessions, infinite sessions, AIFunctionFactory tools, OnPreToolUse Allow Deny Ask, SessionIdle and AssistantMessageDelta events, BYOK, customer-facing vs back-office agents). Not for Claude Code's own features.
---

# GitHub Copilot development playbook

Copilot in VS Code has two halves. Inline suggestions (ghost text and Next Edit Suggestions) help while you type. Chat surfaces (Chat view, inline chat, Quick Chat, smart actions) take natural language and act on code. Most tasks are about picking the lightest surface that can do the job, giving it the right context, and reviewing what comes back.

Use this skill to advise a user, to write Copilot config files for their repo, or to plan a Copilot-driven workflow. Plan names and numbers change often, so point to docs.github.com/en/copilot/get-started/plans for current limits.

## Surfaces at a glance

| Surface | Open with | Best for |
|---|---|---|
| Ghost text | just type (line, comment, blank line) | finishing lines, boilerplate, code from a comment |
| Next Edit Suggestions | edit code; gutter arrow appears | follow-on edits after a rename, type change or fix |
| Inline chat | Ctrl+I (editor or terminal) | one bounded change in view, `/explain #selection`, `/doc` |
| Quick Chat | Ctrl+Shift+Alt+L | a quick question that should not enter main history |
| Chat view | Ctrl+Alt+I or Toggle Chat | conversations, multi-file work, agents |
| Smart actions | right-click, or sparkle icons | Explain, Review, Fix, Generate Tests, Generate Docs without writing a prompt |

Ghost text keys: Tab accept, Esc dismiss, Ctrl+Right Arrow accept one word, Alt+] and Alt+[ cycle, Ctrl+Enter opens up to 10 more. NES needs `github.copilot.nextEditSuggestions.enabled`; Tab jumps to the spot, Tab again accepts.

## Built-in agents in the Chat view

| Agent | Edits files? | Choose it when |
|---|---|---|
| Ask | No (offers Apply in Editor, Insert at Cursor, Copy) | understanding code, comparing options, small snippets |
| Plan | No, read-only research | the task is ambiguous, multi-file, or needs team conventions confirmed |
| Agent | Yes, plus terminal and tools | the task is clear and you want it built, run and self-corrected |

Two more pickers shape every session.
- Agent Target: Local (interactive in the editor), Copilot CLI (background on your machine), Cloud (works on GitHub, ends in a PR), Third-party (Anthropic or OpenAI harness).
- Permissions: Default Approvals (only safe read-only tools run unasked), Bypass Approvals (all tools auto-approved), Autopilot (preview, also answers its own questions). Start with Default Approvals.

Agent can spend several premium requests on one prompt. Use Ask or inline chat for small things.

## Prompt keywords
- `@` participants set the domain: `@vscode`, `@terminal`, `@github`. Not available in Agent mode or inline chat.
- `/` commands state intent: `/explain`, `/fix`, `/tests`, `/setupTests`, `/fixTestFailure`, `/doc`, `/new`, `/plan`, `/clear`, `/compact`.
- `#` variables add context: `#codebase` (searches the workspace for relevant files, works in every agent), `#selection`, `#editor`, `#file:<name>`, `#<folder>`, `#<symbol>`, `#terminalSelection`, `#terminalLastCommand`, `#fetch`, `#githubRepo`.
- Other context: Add Context button (files, instructions, problems, symbols, screenshot, terminal output, search results, test failures, tools), drag files or tabs into chat.

## Workflows

### 1. Understand an unfamiliar codebase
1. Chat view, Ask. Prompt: `/explain #codebase give me the architecture, entry points and main classes`.
2. Drill in with named targets ("how does `LoanService.Extend` validate dates?").
3. For one block: select it, right-click Explain, or Ctrl+I with `/explain #selection`.
4. Quick throwaway questions go to Quick Chat so the main history stays focused.

### 2. Document code
1. Inline docs for one method: select, Ctrl+I, "document the selected method and list valid values of currentState" (or `/doc`). Keep or Undo.
2. Whole project: Agent with a scoped prompt ("add XML doc comments to all C# classes, skip tests and JSON, make sure it still builds"), or Plan first then Start Implementation.
3. README: Ask with `#codebase` and the list of required sections, or Agent to create README.md, UsageExamples.md and ChangeLog.md with cross links. Attach outside files (contributing rules, contacts) through Add Context.
4. Walk edits with the up and down arrows, Keep or Undo each, or all at once from the bottom bar.

### 3. Build a feature
1. Explore in Ask: "what is the cleanest way to add X here? #codebase".
2. Small, local code: inline chat at the insertion point, or a descriptive comment and ghost text.
3. Multi-file feature: Plan, answer its questions, review steps and verification, then hand off to Agent.
4. Agent edits stream in as diffs. Approve terminal commands, review, Keep or Undo. Checkpoints let you roll back; staging in Source Control accepts pending edits.
5. New project skeleton: `/new Node.js Express TypeScript` gives a file tree and Create Workspace button.

### 4. Unit tests (C# example; same idea elsewhere)
1. Test project: Command Palette, `.NET: New Project...`, xUnit, NUnit3 or MSTest Test Project; then `dotnet add tests/X.Tests.csproj reference src/X.csproj`. Or run `/setupTests` in Agent.
2. Optional Ask pass: "which edge cases matter for CalculateDiscount?".
3. Agent plus Default Approvals: `/tests cover success, failure and boundary cases for this file, then run them`.
4. Run from Test Explorer (beaker icon) or the green play buttons; `Test: Run All Tests` in the Command Palette.
5. More cases: in the test file, type a comment like `// throws when total is negative` and accept ghost text.
6. Failures: hover the test in Test Explorer, Fix Test Failure (sparkle); `/fixTestFailure` for several; or have Agent loop until green.

### 5. Fix, refactor and review
- Errors in the editor: hover the squiggle, sparkle, Fix using Copilot; or select, right-click Generate Code > Fix; or `/fix`.
- Failed terminal command: sparkle in the terminal gutter offers a Quick Fix that explains it.
- Refactor one section: select, Ctrl+I, "split this into cleanse, build and print methods". If the file belongs to an active chat edit session, Ctrl+I opens Ask in Chat; set `inlineChat.askInChat` to false to change that.
- Refactor across files: Ask to understand, Plan for the steps, Agent to execute, then run tests.
- Review selection: select code, right-click Review. Standard feature, all plans, any language, no custom guidelines. Comments in the COMMENTS panel; Apply and Go To Next or Discard and Go to Next.
- Review changes: Source Control, hover CHANGES, GitHub Copilot Code Review - Uncommitted Changes. Premium with a monthly quota, also on github.com PRs, limited language list, honors custom instructions (first 4,000 characters per file). Results inline and in Problems.
- Neither review catches everything; keep a human reviewer.

### 6. Vibe coding a prototype with Agent
1. Envision and plan: ask Copilot to turn your answers (problem, audience, platform, MVP scope, stack, data, security) into a vision, then a PRD (summary, audience, features, UI per screen, navigation, sample data, tech, styling, use cases, out of scope). Rank features must, should, could. Have it describe low-fidelity wireframes and a user flow. Generate coding guidelines (style, security, testing, performance, accessibility).
2. Save guidelines as custom instructions (below) before building.
3. Initial prototype: Agent builds core features, UI, navigation and sample data from the PRD.
4. Iterate: Prompt, Suggestion, Review, Refine, Repeat. One feature per loop, test each.
5. Hand anything production-bound to experienced review: architecture, security, performance, tests.

## Custom instructions and reusable prompts

Repo-wide rules, read on every chat request and by Review changes. Works in VS Code, Visual Studio and github.com:

```markdown
<!-- .github/copilot-instructions.md -->
# Project rules
- Target .NET 8; use C# 12 features where they help readability.
- Validate all external input; never hardcode secrets or connection strings.
- New public methods get XML doc comments.
- When reviewing code, flag nested ternaries and missing null checks.
```

Scoped rules applied by glob:

```markdown
<!-- .github/instructions/tests.instructions.md -->
---
description: "Unit test conventions"
applyTo: "tests/**/*.cs"
---
- Use xUnit with Arrange-Act-Assert sections.
- Name tests Method_Scenario_ExpectedResult.
- Use [Theory] with [InlineData] for boundary values.
```

Reusable task prompt, run with `Chat: Run Prompt` or picked with `#`:

```markdown
<!-- .github/prompts/new-endpoint.prompt.md -->
---
mode: "agent"
description: "Scaffold a REST endpoint with tests"
---
Create a minimal API endpoint for ${input:resource}. Follow the repo rules, add input validation, and add xUnit tests in tests/.
```

Facts to remember:
- `github.copilot.chat.codeGeneration.useInstructionFiles` must be on (default on).
- Instruction files do not affect inline code completions.
- `*.instructions.md` live in `.github/instructions/` (workspace) or the user profile (synced). Create with `Chat: New Instructions File`; attach with Add Context > Instructions or `Chat: Attach Instructions`.
- Per-scenario settings: `github.copilot.chat.codeGeneration.instructions`, `testGeneration.instructions`, `reviewSelection.instructions`, `commitMessageGeneration.instructions`, `pullRequestDescriptionGeneration.instructions` (each under `github.copilot.chat.`), taking `text` or `file` entries.
- VS Code also reads `AGENTS.md` (nested ones apply to their folder) and `CLAUDE.md` as always-on instructions; good for repos shared with Claude Code.
- Conflicts: the newer module gives an order (pinned or manual, then `.instructions.md`, then `copilot-instructions.md`, then `AGENTS.md`/`CLAUDE.md`, then org-level). Still avoid conflicting rules; one short rule per line, say why, skip what linters enforce.
- Custom chat modes (`.github/chatmodes/`) became custom agents (`.agent.md`) in VS Code 1.106; see below.

## Custom agents and handoffs
- `.github/agents/<role>.agent.md` (team) or user profile (personal); org-level agents appear when signed in. Claude Code style agent files also load.
- Front matter: `description`, `name`, `tools`, `model` (one id or a fallback list), `agents` (allowed subagents), `handoffs`, `argument-hint`, `user-invokable`, `disable-model-invocation`, `target` (`client` or `cloud`), `mcp-servers`. Body is prepended to every prompt.
- `tools` is the guardrail: planner and reviewer get `['search', 'read', 'fetch']`, implementer adds `edit` and `terminal`. Omitting it gives all tools.
- Subagent: the agent calls another mid-answer and gets the result back (needs the `agent` tool; hide helpers with `user-invokable: false`).
- Handoff: a button after the answer switches agent with history. Fields `label`, `agent`, `prompt`, `send`, `model`. Keep `send: false` so the user reviews the pre-filled prompt.
- Chains: plan to implement, implement to review to fix, failing tests to code (TDD), debug to patch to test, plan to upgrade to review.
- Prompt files: `.github/prompts/x.prompt.md` runs as `/x`; front matter `description`, `name`, `agent`, `model`, `tools`; variables `${file}`, `${selection}`, custom inputs; needs `chat.promptFiles`.
- Copilot hooks (preview) live in settings `github.copilot.chat.hooks`: `postSaveFile`, `preRunTerminalCommand`, `postRunTerminalCommand`.

## Spec-driven development with GitHub Spec Kit
- Spec is the source of truth; phases Specify, Plan, Tasks, Implement, each closed by a review gate. Change the spec first, then regenerate. Skip it for throwaway prototypes.
- Install (ask first): `uv tool install specify-cli --from git+https://github.com/github/spec-kit.git`; then `specify init <name>` or `specify init --here`, `specify check`. Needs Python 3.11+, Git, uv.
- Commands: `/speckit.constitution`, `/speckit.specify`, `/speckit.clarify`, `/speckit.plan`, `/speckit.tasks`, `/speckit.analyze`, `/speckit.checklist`, `/speckit.implement [task range]`.
- Works with Copilot, Claude Code, Cursor, Gemini CLI and others; the Markdown artifacts are agent-neutral. For the hands-on Claude Code flow use the `spec-kit` skill.
- Team rules: spec reviewed before code, one branch per spec, review PRs against acceptance criteria, named constitution owners; CI checks spec sections, criteria-to-test coverage and constitution violations.

## GitHub Copilot SDK (Technical Preview)
- Embeds the Copilot CLI agent engine in your app: app, SDK client, JSON-RPC, CLI in server mode. Node, Python, Go, .NET. Copilot seat or BYOK.
- `CopilotClient` (singleton, `AutoStart`), `CreateSessionAsync(SessionConfig)` with `Model`, `SystemMessage` (Append or Replace), `Tools`, `InfiniteSessions` (auto compaction thresholds).
- Tools in .NET via `AIFunctionFactory.Create` with `[Description]` parameters; catch errors and return text.
- Events: `AssistantMessageEvent`, `AssistantMessageDeltaEvent` (streaming), `SessionIdleEvent` (turn finished), `SessionErrorEvent`, tool start and complete.
- Hooks: `OnPreToolUse` returns Allow, Deny or Ask; also `OnPostToolUse`, `OnUserPromptSubmitted`, `OnErrorOccurred` (Retry, Skip, Abort), `OnSessionStart`, `OnSessionEnd`.
- Customer-facing agents: tone, own-data-only, minimal tool output, RAG tool, `escalate_to_human`. Back-office agents: structured params, maths in tools, one session per event, least privilege, audit log, advisory-mode switch.

## Rules of thumb
- Lightest surface first: ghost text, then inline chat, then Ask, then Plan, then Agent.
- Plan first when the job is ambiguous or spans files; go straight to Agent when it is crisp.
- Start general, then add specifics; give example input and output; split big jobs; never say "this" without a target.
- Keep related files open for completions; close unrelated ones. Prime with a sample of the style or library version you want, then delete it.
- New chat thread per task; delete dead-end turns; `/compact` when context is full.
- Treat output like third-party code: read, build, test, scan. Do not auto-run unreviewed code.

## Pitfalls and debugging
- Suggestions follow the old library version: paste a current-version sample into an open tab, or state the version in the prompt or instructions.
- Weak answers: missing context. Add `#codebase`, the exact files, the error text, or test failures.
- `@` participants silently ignored: you are in Agent mode or inline chat.
- Ctrl+I opens the Chat view instead of inline chat: active edit session; see `inlineChat.askInChat`.
- Custom rules ignored: check the file path and name, the `applyTo` glob, the `useInstructionFiles` setting, and that review rules fit in 4,000 characters.
- Agent stuck in a loop: pause, add context or narrow the scope, or Undo and restart with a smaller prompt.
- Free plan surprises: Review changes, cloud agent and PR summaries need paid plans; chat and completions have monthly caps.
- Org seats: public-code matching and some features follow org policy, not personal settings.
- A smart action is missing from the right-click menu: the menu is being reorganized; type the request in chat instead.

## Reference files
- references/01-get-started.md: tools landscape, plans, setup, settings, completions, chat UI, limits.
- references/02-documentation.md: explain and document code, prompt keywords, README and inline docs.
- references/03-code-features.md: ghost text, NES, best practices, building features with chat.
- references/04-unit-tests.md: Test Explorer, test projects, /tests, /setupTests, fixing failures.
- references/05-code-improvements.md: quick fixes, refactoring, inline chat vs agents, code review.
- references/06-vibe-coding.md: vibe coding phases, prompts, PRD, instructions, prompt files, chat modes.
- references/07-custom-agents.md: instruction file updates, prompt files, .agent.md fields, subagents, handoffs, hooks.
- references/08-spec-kit.md: SDD method, spec and plan writing rules, Spec Kit install and commands, team and CI governance.
- references/09-copilot-sdk.md: Copilot SDK architecture, sessions, tools, events, hooks, customer-facing vs back-office patterns.
- references/credential-assessment.md: the Applied Skill lab and how to prepare.

Sources: https://learn.microsoft.com/en-us/training/paths/accelerate-app-development-using-github-copilot/ , https://learn.microsoft.com/en-us/training/modules/get-started-github-copilot/ , https://learn.microsoft.com/en-us/training/modules/generate-documentation-using-github-copilot-tools/ , https://learn.microsoft.com/en-us/training/modules/develop-code-features-using-github-copilot-tools/ , https://learn.microsoft.com/en-us/training/modules/develop-unit-tests-using-github-copilot-tools/ , https://learn.microsoft.com/en-us/training/modules/implement-code-improvements-using-github-copilot-tools/ , https://learn.microsoft.com/en-us/training/modules/introduction-vibe-coding/ , https://learn.microsoft.com/en-us/credentials/applied-skills/accelerate-app-development-by-using-github-copilot/ , https://learn.microsoft.com/en-us/training/paths/create-embed-custom-code-agents/ , https://learn.microsoft.com/en-us/training/modules/configure-customize-github-copilot-visual-studio-code/ , https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-greenfield-intro/ , https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/ , https://learn.microsoft.com/en-us/training/modules/develop-ai-enabled-apps-using-github-copilot-sdk/

These notes summarize Microsoft Learn content as of December 2026.
