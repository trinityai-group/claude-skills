# Module 7 notes: Configure and customize GitHub Copilot in VS Code (custom agents, handoffs, prompt files)

From the path "Develop agents and applications using agentic programming tools". Builds on module 6; this file covers what is new or changed.

## The four customization layers
- Instruction files: always-on rules (how to answer).
- Prompt files (`.prompt.md`): saved tasks run as slash commands (what to do).
- Custom agents (`.agent.md`): a role with its own instructions, tools, model and next steps (who is answering).
- Agent skills (`SKILL.md`): packaged know-how an agent can pull in when relevant.
- Typical chain: Planner, then Implementer, then Reviewer, with the developer checking each step.

## Instruction files, updated facts
- `.github/copilot-instructions.md` is sent with every chat request in that workspace. `/init` in chat drafts one from the workspace.
- VS Code also reads `AGENTS.md` and `CLAUDE.md` as always-on instructions. Nested `AGENTS.md` in subfolders apply only to files under that folder. Useful when one repo is shared by several agent tools.
- `*.instructions.md` in `.github/instructions/` (or the user profile). Front matter fields:
  - `applyTo`: glob, for example `src/Backend/**/*.cs`.
  - `description`: also used for semantic matching, so the file can be pulled in for a matching question even when no matching file is open.
  - `name`: label in the Chat Instructions menu and diagnostics.
- Organization-level instructions: set by a GitHub org admin, picked up automatically when signed in.
- Conflict order, highest first: instructions added by hand or pinned in the chat, then `.instructions.md`, then `copilot-instructions.md`, then `AGENTS.md` or `CLAUDE.md`, then org-level. (Module 6 said there is no priority order; this newer module gives this chain. Still avoid conflicting rules.)
- Setting named in this module: `chat.includeApplyingInstructions` (on by default).
- Check it worked: the instruction file shows up under References in the answer; or right-click the Chat view, Diagnostics, to list loaded files and errors.
- Writing tips: say why a rule exists, add a two-line example, skip what linters already enforce, one rule per line, split by area with `applyTo`.
- Limits: no effect on inline completions; long files dilute; following them is likely, not guaranteed.

## Prompt files, updated facts
- `.github/prompts/<name>.prompt.md` (team) or user profile (personal). File name becomes the slash command: `generate-tests.prompt.md` runs as `/generate-tests`.
- Front matter: `description`, `name`, `agent` (which agent runs it), `model`, `tools`. Older docs used `mode`.
- Variables: `${file}` (active file), `${selection}`, plus custom inputs the user is asked for.
- Setting: `chat.promptFiles` must be on.

## Custom agents (`.agent.md`)
- Replaced "custom chat modes" from VS Code 1.106. Show up in the agents dropdown next to the built-in agents; `/agents` lists and switches them.
- Locations: `.github/agents/` (shared in git) or the user profile (personal). Org-level agents also appear when signed in.
- File = YAML front matter + Markdown body. The body is added in front of every prompt while the agent is active.
- Create: agents dropdown, Configure Custom Agents, Create new custom agent; or `Chat: New Custom Agent`. Pick Workspace or User profile, name it by role (`planner`, `code-reviewer`, `test-writer`).
- VS Code also accepts Claude Code style agent files without changes.

Front matter fields:

| Field | Meaning |
|---|---|
| `description` | placeholder text in the chat box when selected |
| `name` | display name; default is the file name |
| `tools` | allowed tools, for example `['search', 'read']`; leaving it out gives all tools |
| `model` | one model id, or a list tried in order as fallbacks |
| `agents` | names of agents this one may call as subagents |
| `handoffs` | buttons that move the chat to another agent |
| `argument-hint` | hint about what to type |
| `user-invokable` | `false` hides it from the dropdown (subagent only); default `true` |
| `disable-model-invocation` | `true` means it acts only through tools, no model call |
| `target` | `client` (VS Code, default) or `cloud` (runs remotely, for long jobs) |
| `mcp-servers` | MCP servers this agent can use |

Common tools: `read`, `edit`, `search`, `fetch`, `terminal`, `agent` (call other agents). A listed tool that does not exist in the current setup is skipped silently.

Tool sets by role:
- Planner or reviewer: `['search', 'read', 'fetch']` or `['search', 'read']`, never `edit`.
- Implementer: `['search', 'read', 'edit', 'terminal']`.
- Always list tools explicitly; the list is the guardrail.

## Subagents vs handoffs
- Subagent: the calling agent runs another agent mid-answer and gets the result back automatically. Needs `agents: [...]` and the `agent` tool. Mark helper agents `user-invokable: false`.
- Handoff: after an answer, a button offers the next agent. The user clicks, the chat switches, history carries over.

Handoff entry fields:
- `label`: button text.
- `agent`: target file name (without `.agent.md`) or its `name`.
- `prompt`: optional text for the next agent.
- `send`: `false` (default) pre-fills the prompt for the user to edit and send; `true` sends at once. Keep `false` to stay in the loop.
- `model`: optional model for that step, written like `Claude Sonnet 4 (Anthropic)`.

An agent can offer several handoffs (for example Start Implementation and Write Tests First).

Example planner (own wording):

```markdown
---
description: Plans a change and lists files to touch; never edits
tools: ['search', 'read', 'fetch']
handoffs:
  - label: Start implementation
    agent: implementer
    prompt: Implement the plan above, one step at a time, and run the build.
    send: false
---
You are the planning lead. Restate the goal, list files to create or change,
give ordered steps and risks. Ask questions if the request is unclear.
Do not change any file.
```

## Chains worth reusing
- Plan, then Implement.
- Implement, then Review (read-only), then optional Fixer with edit rights.
- TDD: Test writer creates failing tests, user checks them, Implementer makes them pass.
- Debug, then Patch, then Test.
- Refactor or upgrade: Planner maps the migration, Upgrader edits, Reviewer checks.

## Other runtime options
- Cloud agents (`target: cloud`) and background agents run long jobs without blocking the editor.
- Copilot hooks (preview): shell commands at lifecycle points, set in VS Code settings under `github.copilot.chat.hooks`, not in agent files. Events named: `postSaveFile`, `preRunTerminalCommand`, `postRunTerminalCommand`. Example use: run the linter after each edit. Format may change.

## Mapping to Claude Code
- `.agent.md` is close to a Claude Code subagent in `.claude/agents/*.md` (name, description, tools, model in front matter, prompt in body).
- `.prompt.md` is close to a Claude Code slash command or skill.
- `AGENTS.md` and `CLAUDE.md` are read by both tools, so put shared repo rules there.
- Copilot hooks are close to Claude Code hooks in settings.json.

## Knowledge-check facts
The knowledge-check page loads its questions in the browser, so they were not captured. Key points from the module: agents live in `.github/agents/`, `tools` limits what an agent may do, handoffs with `send: false` keep the human in control, subagents return results to the caller, instruction files do not affect inline completions.

Exercise (external GitHub lab): build and chain custom agents for a C# project.

Sources: https://learn.microsoft.com/en-us/training/modules/configure-customize-github-copilot-visual-studio-code/ (units 1-introduction, 2-examine-benefits-customize-github-copilot, 3-customize-copilot-responses-instruction-files, 4-create-custom-github-copilot-agents, 5-chain-agents-handoffs-multiple-step-tasks, 6-exercise-create-chain-custom-copilot-agents, 7-knowledge-check, 8-summary)

These notes summarize Microsoft Learn content as of December 2026.
