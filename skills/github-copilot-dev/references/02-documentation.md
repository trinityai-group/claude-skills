# Module 2 notes: Generate documentation using GitHub Copilot tools

## Which tool explains or documents what
| Goal | Tools |
|---|---|
| Understand code | Chat view in Ask, inline chat, Explain smart action, Quick Chat |
| Inline comments and doc comments | Chat view (Ask, Plan, Agent), inline chat |
| Project docs (README, usage, changelog) | Chat view in Ask, Plan or Agent |

## Prompt keywords
- Chat participants, `@` prefix: `@vscode` (editor features and settings), `@terminal` (shell and terminal), `@github` (web search, code search, enterprise knowledge). They set the domain.
- Slash commands, `/` prefix: express intent. `/clear` new session, `/explain`, `/fix`, `/tests`, plus others such as `/new`, `/setupTests`, `/fixTestFailure`, `/plan`, `/compact`, `/doc` (doc comments in inline chat).
- Chat variables, `#` prefix: add context. `#selection`, `#<file or folder>`, `#codebase`, `#terminalSelection`, `#terminalLastCommand`, `#file`, `#editor`.
- `#codebase` runs a search over the workspace and adds the hits as context; the model stays in control and can chain it with other tools; works in Ask, Plan and Agent. GitHub suggests using it often.
- Chat participants are not available in Agent mode or in inline chat. Inline chat accepts slash commands and variables.

## Prompt quality rules
- Clear, short, specific; name the file and symbol ("explain calculateTotal in shoppingCart.js", not "how does this work").
- For long asks, write several short sentences: goal first, details after.
- Split complex work into a series of prompts that build on each other.

## Explaining code
- Chat view opens with Ctrl+Alt+I (or Toggle Chat). It defaults to Ask and remembers the last agent used.
- UI parts: toolbar (history, new chat, move, hide), response area, Attach Context (paperclip), Ask Copilot box, Start Voice Chat, agent dropdown, Pick Model, Send (with a dropdown of send options).
- Example asks: concepts, brainstorming, `/explain #codebase`, `/fix #codebase`, `@vscode how do I disable the minimap?`.
- Inline chat: Ctrl+I, Esc closes. Best for questions about code in the active editor, for example `/explain #selection`.
- Explain smart action: right-click, Explain. With nothing selected it explains the whole active file. Answer goes to the Chat view.
- Quick Chat: Ctrl+Shift+Alt+L. Same context features as Ask, no history management, does not pollute the main chat history.

## Project documentation workflow
1. List required doc types and sections (README sections such as title, description, TOC, install, usage, features, configuration, contributing, license, credits, contact, changelog).
2. Gather resources; some sections (contributing, credits, contact) need files outside the code, so open them and attach them.
3. Ask mode route: build up a chat history of questions about the codebase, then ask for a README with named sections, review, paste into README.md.
4. Plan mode route: describe the doc task, answer open questions, then Start Implementation (switches to Agent) or Open in Editor (save the plan as Markdown).
5. Agent mode route: one prompt for several files (README.md, UsageExamples.md, ChangeLog.md) with cross links and consistent terms. Use `#codebase` and attached files since participants are not available.
- Agent mode is strongest for multi-file docs, architecture summaries, usage tables, batch doc tasks and cross-linking.
- Billing note in this module: in Agent mode each prompt you send counts as one premium request times the model multiplier; follow-up tool steps are not billed separately. (Module 1 phrases it as "may use several premium requests"; check current GitHub docs.)

## Inline code documentation workflow
- Ask: request docs for a class ("suggest inline documentation for the ConsoleApp class"), then Apply in Editor. Step through edits with the up and down arrows, Keep or Undo each hunk, or Keep or Undo all from the bottom bar.
- Plan: ask for a plan covering classes, properties and methods across files, then Start Implementation.
- Agent: one scoped prompt, for example document all C# classes but skip JSON, Markdown and the test project, and make sure the solution still builds. Watch status messages, approve terminal commands, then Keep or Undo.
- Inline chat: select code, Ctrl+I, prompt like "document the selected method and list the currentState options", Keep or Undo.
- Agent costs more than the other modes; pick the lightest tool that does the job.

## Knowledge-check facts
- Participants, slash commands and variables exist to make the context and intent of the question clear.
- Copilot explains unfamiliar code by producing natural language descriptions of what it does and why.
- Reviewing output is about accuracy and completeness of the explanation or docs.
- Chat view modes for docs: Ask, Agent and Plan.
- Project docs give the essential picture of a project's scope and purpose.
- Agent mode advantage: it reads the whole project and links and summarizes across files.
- Inline docs make code more readable and maintainable for others.
- Plan mode produces a detailed plan that can be handed to Agent.
- Exercise (external GitHub lab): analyze an unfamiliar C# codebase in Ask mode and produce a README.md.

Sources: https://learn.microsoft.com/en-us/training/modules/generate-documentation-using-github-copilot-tools/ (units 1-introduction, 2-review-github-copilot-explain-document-features, 3-examine-github-copilot-prompts-keywords, 4-analyze-explain-code-using-github-copilot, 5-generate-project-documentation-using-github-copilot, 6-generate-inline-code-documentation-using-github-copilot, 7-exercise-analyze-document-code-github-copilot, 8-knowledge-check, 9-summary)

These notes summarize Microsoft Learn content as of December 2026.
