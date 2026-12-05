# Module: Use a Microsoft AI Code model for AI-assisted coding

Module `microsoft-ai-code`, 6 units (intro, get to know MAI-Code, generate code with it, exercise, knowledge check, summary). You use MAI-Code through a coding assistant (Microsoft Copilot Code, GitHub Copilot in VS Code, Copilot CLI), not a Foundry deployment. The lab needs an active GitHub Copilot account with MAI-Code access and builds a small app.

## Reading the name

`MAI-Code-1.1-Flash` = family (coding model) + version + variant (Flash = fast, efficient). Names and variants change; pick the latest model whose name starts with MAI-Code.

## What it can do

Explain a repository, turn requirements into a plan, generate functions, components, tests, scripts and config, change several files for one feature, diagnose and fix bugs, refactor without changing behaviour, read screenshots or designs (if the tool accepts images), and in agent mode search files, edit, run commands and react to test output. Languages include Python, C++, HTML, CSS, .NET, Java, JavaScript, TypeScript.

It does not know your unwritten requirements, and plausible code is not proof of correct code.

## Selecting it

Open the assistant's chat or agent pane > model picker > newest MAI-Code > choose the mode (ask or plan mode for questions and design, **agent mode** to edit files and run tools) > confirm the model before sending. Missing from the picker usually means the tool, subscription, rollout or an org admin policy does not allow it.

## Prompting: five parts

1. **Objective**: what to create, change or fix.
2. **Context**: relevant files, current behaviour, architecture, conventions.
3. **Constraints**: languages, frameworks and versions, allowed dependencies, security and accessibility rules.
4. **Acceptance criteria**: observable behaviour that means done.
5. **Validation**: tests, lint, build or manual checks it must run and pass.

The module's sample asks for a small multi city clock web app with keyboard accessible controls, input validation, unit tests, and running the test and lint commands: bounded goal plus its own proof.

## Working loop

- Small task: implement and validate in one go.
- Larger task: have it inspect and summarise the existing design, propose a plan, review the plan before any edit, build one coherent slice at a time, read diffs and command output, refine the prompt when gaps appear.
- Paste real error messages and failing test output instead of asking it to guess.
- Never put secrets, credentials or personal data in the prompt.

## Before accepting the change

Read the code against the requirements; run build, tests, linter, type checker; review new dependencies and generated config; check authentication, authorisation, input validation, error handling, data protection; test accessibility and UX; scan the final diff for unrelated edits. Add human review for security controls, production infrastructure, financial calculations and sensitive data flows.

Sources: https://learn.microsoft.com/en-us/training/modules/microsoft-ai-code/ (units 01-introduction, 02-model-overview, 03-use-mai-code, 04-exercise)
These notes summarize Microsoft Learn content as of December 2026.
