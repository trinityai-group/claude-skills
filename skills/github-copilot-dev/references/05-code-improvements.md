# Module 5 notes: Implement code improvements using GitHub Copilot tools

## Toolbox
- Chat view agents: Ask (questions, no edits), Plan (step-by-step plan, then hand off), Agent (autonomous edits, terminal, tools).
- Inline chat: suggestions show in the editor like a commit diff with no prose; deleted lines are hidden by default but can be shown.
- Smart actions (right-click): Generate Code > Fix, Generate Code > Review (may sit at the top level now), Explain, Generate Code > Generate Tests, Generate Code > Generate Docs. The context menu is changing; if an action is missing, select code and type "fix this code" or "review this code" in chat.

## Quick fix options
- Fix smart action: select, right-click, Generate Code > Fix. Opens inline chat with a diff; Accept or Close; refine with a follow-up prompt.
- `/fix` slash command: works in Ask, inline chat and Quick Chat.
- Code actions: hover a compile or lint problem, sparkle, Fix using Copilot.
- Tests: Fix Test Failure sparkle in Test Explorer, or `/fixTestFailure` in chat. Agent watches test output and auto-fixes and reruns.
- Terminal: when a command fails, a sparkle appears in the terminal gutter offering a Quick Fix that explains what went wrong and suggests a fix. Inline chat (Ctrl+I) also works in the terminal for shell help.

## Refactoring
- Definition: change internal structure, keep external behavior.
- Common scenarios: optimize slow code (for example `find ... -print0 | xargs -0 wc -l` instead of a loop), remove repetition (pull a repeated calculation into a function), make code concise, split big functions (cleanse, print, process), rewrite conditionals for readability (if chain to switch expression), reshape to a house style (arrow functions, descriptive parameter names).
- Prompt practices: general then specific, examples of input and output, break tasks down, give the right context, iterate with follow-ups ("no recursion, add caching", "better names"), keep history relevant.
- Context window: VS Code auto-compacts long chats; `/compact` summarizes on demand; the input box shows usage.
- Context tools: Tools button in Agent, `#codebase`, `#fetch` (web page), `#githubRepo` (search a GitHub repo), `#<file>`, `#<folder>`, `#<symbol>`, drag and drop, attach problems, test failures or terminal output. Agent finds files on its own.

## Inline chat refactor flow
1. Understand first: `/explain how is authentication implemented here?`.
2. Select the code, Ctrl+I (or Editor Inline Chat in a Copilot menu).
3. Prompt, for example "split ProcessData into cleansing, printing and processing methods".
4. Review the in-place diff, Accept or Close, then run and test.
- Gotcha: if the file is part of an active chat editing session, Ctrl+I opens Ask in Chat instead. Set `inlineChat.askInChat` to false to always get plain inline chat.
- Use inline chat for one well-bounded section; use Chat view agents for multi-file changes.

## Chat view refactor flows
- Ask: add `#codebase` and files, ask questions, then a precise refactor prompt (for example replace reflection in an EnumHelper with static dictionaries per enum); Apply, Insert or Copy; test.
- Plan: same prompt, review the plan, hand to Agent, step through edits with up and down arrows, Keep or Undo per edit or all at once, test.
- Agent: task like "make JsonPatronRepository use LINQ like the other repositories, keep behavior"; optionally limit tools; confirm commands; it self-heals but may stall, so pause and add context or restart; review, test; revert with Undo in chat or Revert in the editor.
- Plan vs Agent: Plan designs first; Agent finds context and edits right away, handles tasks that need tools or terminal, takes longer, self-heals, and can burn many backend requests per prompt.

## Code review
| | Review selection | Review changes |
|---|---|---|
| Where | VS Code | VS Code and github.com |
| Plan | Standard, all subscribers | Premium (Pro, Pro+, Business, Enterprise), monthly quota |
| Scope | Highlighted code | All staged or unstaged changes, or a PR |
| Languages | All | C, C#, C++, Go, Java, JavaScript, Kotlin, Markdown, Python, Ruby, Swift, TypeScript |
| Custom guidelines | No | Yes |

- Review selection: select, right-click, Review. Comments land in the COMMENTS panel and inline. Apply and Go To Next or Discard and Go to Next. Nothing is committed automatically.
- Review changes: Source Control view, hover CHANGES, select GitHub Copilot Code Review - Uncommitted Changes. Usually under 30 seconds. Comments inline and in the Problems tab.
- PR reviews need the GitHub Pull Requests extension in VS Code. Each time Copilot posts review comments on a PR, one premium request is used. Auto-review on all new PRs bills the PR author; bot or Actions PRs bill the triggering user or a billing owner.
- Custom review rules: `.github/copilot-instructions.md` for repo-wide rules, `.github/instructions/**/*.instructions.md` for path-specific rules. Only the first 4,000 characters of each instruction file are read by code review.
- Settings route for review-selection instructions: `github.copilot.chat.reviewSelection.instructions`.
- Copilot review misses things; always add a human review.

## Knowledge-check facts
- Agents improve modularity by suggesting refactors based on codebase context.
- Bug fixes come as code suggestions based on the error and surrounding context.
- Refactoring improves internal structure without changing external behavior.
- `#codebase` lets Copilot search the codebase for the relevant files.
- Plan before Agent gives a reviewable step-by-step plan before any change.
- Review selection is standard for everyone; Review changes is premium with a monthly quota.
- Failed terminal command: sparkle in the gutter with a Quick Fix that explains and suggests a fix.
- Focus a review with `.github/copilot-instructions.md` or path-specific `.instructions.md` files.
- Exercise (external GitHub lab): refactor a C# app for quality, reliability, performance and security using Ask, Agent, inline chat and Plan.

Sources: https://learn.microsoft.com/en-us/training/modules/implement-code-improvements-using-github-copilot-tools/ (units 1-introduction, 2-review-github-copilot-code-improvement-features, 3-examine-github-copilot-fix-options, 4-review-code-refactoring-scenarios, 5-refactor-code-github-copilot-inline-chat, 6-refactor-code-github-copilot-chat-modes, 7-examine-github-copilot-code-review-features, 8-exercise-refactor-existing-code-github-copilot, 9-knowledge-check, 10-summary)

These notes summarize Microsoft Learn content as of December 2026.
