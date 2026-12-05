# Module 6 notes: Introduction to vibe coding

## What it is
- Building software by describing the product experience in natural language and letting an agent (GitHub Copilot Agent) write the code; the person guides, tests and refines.
- Aims: lower start-up effort, keep the developer in flow, prototype fast, focus on intent over implementation.
- Users: non-programmers (sales pitch prototypes, teacher quiz apps, engineer data tools; best for hobby or prototype work) and programmers (rapid prototyping, new features, refactors, automation, docs, language or framework conversion).
- Benefits: speed, collaboration with non-technical people, accessibility, focus on intent, flow, learning from generated code, lower cognitive load.
- Limits: weak at architecture trade-offs, performance tuning, secure design, state and concurrency, cross-service integration; can add technical debt, break SOLID or DRY, lack tests. Debugging stays human. Needs guardrails and expert review; for less experienced developers keep it to experiments and non-critical apps.

## Process
- Fits greenfield, brownfield (the iteration phase can be adopted on any existing project), prototypes and business projects (automation, migration, docs).
- Phase 1, Envision and plan. Deliverables: brainstorm notes, a product requirements document (PRD), wireframes, quality guidelines (coding standards, security, testing).
- Phase 2, Initial prototype. Agent turns PRD plus wireframes plus guidelines into basic features, UI elements, navigation and sample data; it can also set up the environment.
- Phase 3, Iterative development. Loop: Prompt, Suggestion, Review, Refine, Repeat. Typical iterations: finish features with error handling, richer UI, swap sample data for real sources, tests, performance, refactoring.
- Phases overlap. Flow helpers: fewer context switches, immediate feedback, natural language, visible incremental progress. Work in focused blocks and trust the loop.
- Business scenarios: framework migration (React to Vue), language translation, platform adaptation, docs and wikis, automated review, best-practice enforcement.

## Prompts
- Kinds: question, request, task description.
- Good prompts are clear, specific (layout, behavior, styling) and contextual (refer to existing code).
- Techniques: general then specific; concrete examples with expected input and output; break into steps; no vague "this" or "fix the bug"; name uncommon libraries or include imports; manage context (open relevant files, close unrelated ones, highlight code, Add Context, `#file`, `#selection`); iterate; new thread per task and delete failed turns; keep code clean.
- Accept a suggestion when it meets the requirement, follows good practice, is readable, handles errors and matches project style.
- Reject when it solves the wrong problem, is insecure, over-complex, deprecated, lacks error handling or breaks standards (example: a password check that only tests length).
- Modify when the core is right but details, features, style, names or performance need work.
- Improve by refining the prompt, asking for targeted changes ("add error handling", "add TypeScript types"), building in small tested increments.

## Requirements and guidelines
- Vision questions: problem, audience, platform, MVP feature scope, tech stack, data, security and compliance. Copilot can condense the answers into a short vision.
- PRD sections: summary, audience, core features, UI per screen, navigation, sample data, technical requirements, styling, use cases, out of scope.
- MVP priority: must-have, should-have, could-have.
- UI and UX: low-fidelity wireframes, user-flow diagrams, interface specs. Tools: Microsoft 365 Copilot, Copilot Agent, Figma, draw.io. Fidelity levels: low, medium, high. Example flow: listing, details, cart, checkout, confirmation.
- Coding guidelines to generate with Copilot: style, security, testing, performance, accessibility (WCAG).

## Customizing Copilot responses
Three mechanisms:
1. Custom instructions (how to respond). Not used for code completions.
   - `.github/copilot-instructions.md` at the workspace root: included in every chat request, works in VS Code, Visual Studio and github.com. Setting `github.copilot.chat.codeGeneration.useInstructionFiles` must be on (default on).
   - `*.instructions.md` files: workspace copies in `.github/instructions/`, user copies in the VS Code profile (synced with Settings Sync). Front matter `description` and `applyTo` glob, for example `"**"` for everything or `"**/*.ts,**/*.tsx"`. Create with `Chat: New Instructions File`, edit with `Chat: Configure Instructions`, attach manually with Add Context > Instructions or `Chat: Attach Instructions`.
   - Settings per scenario: `github.copilot.chat.codeGeneration.instructions`, `...testGeneration.instructions`, `...reviewSelection.instructions`, `...commitMessageGeneration.instructions`, `...pullRequestDescriptionGeneration.instructions`; each takes `text` items or `file` references.
   - Mixing is allowed but there is no priority order, so avoid conflicts.
   - Tips: one short statement per rule, no links to outside standards, split by topic, keep in version control, scope with `applyTo`, reference instruction files from prompt files instead of duplicating.
2. Prompt files (what to do, on demand): `.github/prompts/<name>.prompt.md` with front matter `mode` (ask, edit or agent) and `description`; can take `${input:...}` variables. Run with `Chat: Run Prompt` or by picking it with `#` in chat.
3. Custom chat modes (how the session operates): `.github/chatmodes/` files with `description` and `tools` front matter, for example a read-only planning mode with `tools: []`. Pick from the mode picker; the mode persists for the session. Typical set: planning, research (web), implementation (all tools), review (read-only).

## Knowledge-check facts
- Vibe coding means describing the product in natural language instead of writing line by line.
- Non-programmers (sales, teachers, engineers) can prototype with it.
- Key limit: technical debt and weak architecture without expert review.
- Phases: Envision and plan, Develop initial prototype, Iterative development of features.
- Loop: Prompt, Suggestion, Review, Refine, Repeat; keeps momentum with quality.
- Flow comes from less context switching and fast feedback in natural language.
- Effective prompts: general then specific, examples, no ambiguity; split complex tasks.
- Weak first answer: iterate with more context, more detail or follow-ups.
- PRD is the blueprint for people and AI; prioritize must, should, could.
- Wireframes connect written requirements to implementation.
- Custom instructions are added to every chat request automatically.
- Cross-editor instructions live in `.github/copilot-instructions.md`.
- `applyTo` applies instructions automatically by glob pattern.
- Exercise (external GitHub lab): define requirements, build an e-commerce prototype with Copilot Agent, iterate on design and features.

Sources: https://learn.microsoft.com/en-us/training/modules/introduction-vibe-coding/ (units 1-introduction, 2-what-vibe-coding, 3-examine-vibe-coding-process, 4-create-effective-prompts-github-copilot, 5-identify-product-requirements-guidelines, 6-customize-github-copilot-responses, 7-exercise-get-started-vibe-coding-github-copilot, 8-knowledge-check, 9-summary)

These notes summarize Microsoft Learn content as of December 2026.
