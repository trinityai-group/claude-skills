# Module 1 notes: Get started with GitHub Copilot

## Where Copilot sits among Microsoft and OpenAI AI tools
- Foundry Tools: prebuilt cloud AI services (speech, vision, language) called through REST or SDKs. For apps that need AI features without training models.
- Microsoft Foundry portal: build, train, evaluate and deploy models through a visual UI.
- AI Builder: Power Platform add-in for low-code AI (prediction, form processing, object detection).
- Copilot Studio: author conversational copilots and chatbots without code; web app or inside Teams.
- Semantic Kernel SDK: open-source SDK that wires model output into existing C#, Python or Java code. For new agent work Microsoft now points to Microsoft Agent Framework (MAF), its successor.
- Visual Studio IntelliCode: ML completions in Visual Studio. Its VS Code extension is deprecated and replaced by Copilot.
- ChatGPT: general chat, outside the IDE. Good for brainstorming, not an IDE-integrated coding tool.
- GitHub Copilot: AI pair programmer inside the editor and on GitHub. Uses models from several vendors (OpenAI, Anthropic, Google).

## Plans (check docs.github.com/en/copilot/get-started/plans for current numbers)
- Free (individuals), Pro, Pro+, Business (organizations, central policy), Enterprise (GitHub Enterprise Cloud).
- Free plan, per the module tables: about 2,000 completions and 50 chat messages a month; Agent mode, MCP, Next Edit Suggestions, prompt files and repo or personal custom instructions are included.
- Free plan code review: only Review selection in VS Code. Review changes needs a paid plan.
- Business and Enterprise add file exclusion, content exclusion, org-wide policy management and organization custom instructions.
- Copilot cloud agent and PR summaries are not in Free.
- IDEs with Copilot: VS Code, Visual Studio, JetBrains, Vim/Neovim, Eclipse, Xcode (plus Azure Data Studio for completions).

## Feature list worth remembering
- Code completion (ghost text) and Next Edit Suggestions (VS Code).
- Copilot Chat: GitHub.com, GitHub Mobile, IDEs, Windows Terminal.
- Built-in agents in the VS Code Chat view: Agent, Plan, Ask.
- Copilot in the cloud (cloud agent): assign an issue, it works on a branch and opens a PR for review. Paid plans only.
- Copilot in the CLI, PR summaries, Copilot Extensions (GitHub Apps, Marketplace), custom instructions, Copilot Memory (preview), Copilot Spaces (grounding bundles), commit messages in GitHub Desktop.

## Setup
- In VS Code, Copilot is built in. Hover the Copilot icon in the Status Bar, choose Use AI Features (or Set up Copilot if already signed in), authenticate with GitHub. No plan yet means you land on Free.
- Settings: Manage (gear, bottom left) then Settings. Groups: code editing (inline suggestions, NES, per-language), chat (incl. terminal chat location), agent (agent mode, max requests, tool approval).
- Behind a proxy or firewall: allowlist Copilot URLs, maybe install a custom SSL cert.
- Organizations: subscribe to Business, set policies, set networking, grant seats (pilot with keen teams first; self-service claiming works well), drive adoption, then add extras.
- Free plan is unavailable if you have a managed user account, an org-assigned seat, an existing Pro or Pro+, or free Pro as a student, teacher or maintainer.

## Account-level settings (github.com, profile, Copilot settings)
- Toggles, on by default: Copilot in GitHub, Copilot in GitHub Desktop, Copilot in the cloud per repo, web search via Bing, non-Microsoft coding agents (Claude, Codex; paid plans).
- Public code matching: block or allow. When blocked, a suggestion plus about 150 characters of surrounding code is compared with public GitHub code and hidden on a match. Org members inherit this setting.
- Prompt and suggestion collection for product improvement: opt in or out. Your data is not used for model training, and that cannot be switched on.

## Limitations to keep in mind
- Narrower scope for rare languages; JavaScript is among the best supported.
- Can mirror biases in training data.
- Security: always review generated code, especially in sensitive apps.
- Small chance of matching public code: treat output like third-party code (test, IP scan, vuln scan); do not let the IDE auto-run unreviewed code.
- Code may look valid and still be wrong.
- Not meant for non-coding questions.

## Code completions
- Ghost text appears in gray (no syntax colors) when you type a line, a comment, or a blank line.
- Tab accepts, Esc dismisses.
- Accept Word: Ctrl+Right Arrow. Next or previous alternative: Alt+] and Alt+[.
- The ellipsis on the hover toolbar has Accept Line, Always Show Toolbar, Open Completions Panel.
- Accept next line needs a custom keybinding for editor.action.inlineSuggest.acceptNextLine.
- Comments drive suggestions: describe the data or method and Copilot drafts it, using nearby code as context.
- NES: predicts where your next edit goes and what it is. Typical cases: catching typos or flipped operators, propagating a rename or type change (Point to Point3D adds z), adapting pasted code.

## Chat surfaces
- Chat view: Secondary Side Bar on the right. Toggle Chat or Ctrl+Alt+I. Toolbar at top, responses in the middle, input and pickers at the bottom.
- Agent picker: Agent, Plan, Ask.
- Agent Target dropdown: Local (interactive), Copilot CLI (background on your machine), Cloud (GitHub PR flow), Third-party (Anthropic or OpenAI harness).
- Permissions picker: Default Approvals (only safe read-only tools auto-run), Bypass Approvals (all tool calls auto-approved), Autopilot (preview, also answers its own clarifying questions and runs until done).
- Add Context options: Files and Folders, Instructions, Problems, Symbols, Screenshot Window, Terminal command output, Search results, Test failures, Tools (for example #fetch), Recent Files. Or drag from Explorer, or type # variables.
- Code blocks in answers: Apply in Editor (smart apply), Insert at Cursor, Copy; shell commands also get Insert into Terminal.
- Agent edits: Undo Last Edit and Redo Last Edit in the Chat title bar. Tool and terminal runs ask for confirmation; the Continue dropdown can auto-approve a tool for the session, workspace or always.
- Agent mode can spend several premium requests on one task.
- Smart actions: right-click menu Explain, Review, Fix. Sparkle icons also show in Test Explorer (fix failing test), the terminal gutter after a failed command, Source Control (commit message) and F2 rename (name suggestions).
- Quick Chat: Ctrl+Shift+Alt+L or Chat menu. Light panel at the top; Open in Chat View to continue.
- Inline chat: Ctrl+I in the editor or the terminal. Best for small, targeted edits in view; use the Chat view for multi-file work.

## How Copilot answers
Input processing, then language model analysis, then response generation, then output formatting (syntax highlight, links to the context it used). You remain responsible for checking the answer.

## Knowledge-check facts
- Main benefit: higher developer productivity and time for more satisfying work.
- Primary function in VS Code: AI pair programmer with completions plus a chat interface.
- Completion management has three options: accept fully, accept partially, cycle alternatives.
- If initial completions do not fit, open the Completions Panel for more alternatives.
- Plan agent is the one for a step-by-step plan before changes; it hands off to Agent.
- Unit test help: Copilot drafts tests from the code in the editor or the selected code.
- Customize Copilot by changing VS Code settings.
- NES predicts both the location and the content of your next edit from recent changes.
- The exercise (external GitHub lab) is a tour of Copilot settings and UI in a C# VS Code setup.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-github-copilot/ (units 1-introduction, 2-examine-ai-assisted-programming-tools, 3-compare-github-copilot-plans, 4-review-github-copilot-features, 5-examine-github-copilot-setup-process, 6-configure-github-copilot-settings-visual-studio-code, 7-manage-github-copilot-policies-features-extensions, 8-examine-github-copilot-code-completion-features, 9-examine-github-copilot-ai-assistance-features, 10-examine-chat-view-features, 11-examine-inline-chat-smart-actions-quick-chat, 12-exercise-examine-github-copilot-settings-interface, 13-knowledge-check, 14-summary)

These notes summarize Microsoft Learn content as of December 2026.
