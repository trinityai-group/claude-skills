# Module 3 notes: Develop code features using GitHub Copilot tools

## Two ways Copilot writes new code
1. Inline suggestions: ghost text at the cursor plus Next Edit Suggestions (NES).
2. Chat: Chat view (Ask, Plan, Agent), inline chat, Quick Chat, smart actions.

## Ghost text completions
- Best languages per the module: Python, JavaScript, TypeScript, Ruby, Go, C#, C++.
- Triggered from a comment (describe the struct or method) or from code (start a line, or press Enter after a finished line).
- Several candidates: cycle with the `<` `>` arrows next to Accept (Alt+] and Alt+[).
- Ctrl+Enter opens a tab with up to 10 more suggestions, each with its own accept button.
- Suggestions can come in stages: after Tab, press Enter to see the next stage.
- Accept close-enough suggestions and fix them early; later suggestions copy whatever patterns are already in the file.

## Next Edit Suggestions
- Setting: `github.copilot.nextEditSuggestions.enabled` = true.
- Make an edit, watch for the gutter arrow, Tab to jump to the spot, Tab again to accept, Esc to dismiss.
- Use cases: rename propagation, type changes flowing to callers, logic fixes (inverted condition, keyword typo), adapting pasted code.

## Best practices from the module
- Completions shine for: finishing lines and names, repetitive code, code from comments, tests during TDD.
- Chat shines for: questions in natural language, big chunks you then iterate on, targeted tasks via participants, commands and variables, persona prompts ("act as a senior C++ dev focused on quality, then review this").
- Context for completions: keep related files open, put a top-of-file comment, add your own imports or references (pins library versions), use meaningful function names, write specific function comments.
- Prime with sample code: paste an example of the style or library version you want into an open tab, let Copilot follow it, then delete the sample.
- Garbage in, garbage out: keep quality high. In a quick hacking session you can switch completions off from the Copilot status menu.
- Chat prompts: start general then specific, give examples, split big tasks, avoid "this", point at code (open or select files, `#file:package.json`), iterate, keep history relevant (new thread per task, delete dead-end turns), follow good code practices.

## Chat for new features
- `/new console application in C#` or `/new Node.js Express Pug TypeScript` scaffolds a workspace; the answer can include a file tree and a Create Workspace button.
- Chat view: Ctrl+Alt+I or Chat in the title bar. Move Chat into Editor Area or New Window for space.
- Responses can contain text, images, buttons, references and file trees; history is kept to improve later answers.
- Code block actions: Apply in Editor, Insert at Cursor (Ctrl+Enter), Copy; under More Actions: Insert into Terminal (Ctrl+Alt+Enter), Insert into New File.
- Three session choices: Agent Target (Local, Copilot CLI, Cloud, third-party), agent (Ask, Plan, Agent), permission level (Default Approvals, Bypass Approvals, Autopilot).
- Ask route: add `#codebase` and files, ask exploratory questions, then a precise feature prompt; Apply, Insert or Copy the snippet.
- Plan route: describe the task, answer clarifying questions, review summary, steps, verification and decisions, then start implementation in the same session or in a background or cloud session.
- Agent route: high-level task ("meal planner with React and Node", "replace current auth with OAuth"); optionally limit tools with the Tools icon; confirm terminal and non-built-in tool calls; it self-corrects; edits stream in as inline diffs; Keep or Undo per hunk. Staging in Source Control accepts all pending edits. VS Code keeps checkpoints so you can roll back.
- Inline chat route: Ctrl+I at the insertion point or on a selection (no selection means whole file as context), describe the feature or regex, review the diff, Accept.

## Knowledge-check facts
- Keep prompts to coding questions or tasks for better results.
- Best context: meaningful names, specific comments, related files open.
- Better chat: participants, slash commands, variables, and specific prompts.
- A high quality bar matters because Copilot copies your existing patterns.
- Two completion sources: a comment and a code line.
- Suggestions are based on the code context in the editor.
- Multiple suggestions are reviewed with the left and right arrows.
- NES predicts where the next edit belongs and what it should be, even elsewhere in the file.
- Exercise (external GitHub lab): add features to a C# app with inline chat and with the Chat view in Ask and Agent.

Sources: https://learn.microsoft.com/en-us/training/modules/develop-code-features-using-github-copilot-tools/ (units 1-introduction, 2-examine-code-development-features-github-copilot, 3-examine-github-copilot-best-practices, 4-generate-code-github-copilot-code-completions, 5-generate-code-github-copilot-chat, 6-exercise-develop-code-features-github-copilot, 7-knowledge-check, 8-summary)

These notes summarize Microsoft Learn content as of December 2026.
