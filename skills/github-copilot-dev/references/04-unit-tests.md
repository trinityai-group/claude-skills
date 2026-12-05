# Module 4 notes: Develop unit tests using GitHub Copilot tools

## Environment (C# in VS Code)
- Needs .NET 8 SDK or later, the C# Dev Kit extension, and a test framework package.
- C# Dev Kit gives: Test Explorer (beaker icon on the Activity Bar, tree of all tests), green run buttons beside test classes and methods (right-click for Run Test or Debug Test), results as editor decorations and in Test Explorer, stack trace links, `Test:` commands in the Command Palette, `Testing` settings.
- Supported frameworks: xUnit, NUnit, MSTest.
- New test project: Command Palette (Ctrl+Shift+P or Cmd+Shift+P), `.NET: New Project...`, pick xUnit Test Project, NUnit3 Test Project or MSTest Test Project. Solution Explorer, right-click solution, New Project opens the same command.
- Packages added: xUnit gets Microsoft.NET.Test.Sdk, xunit, xunit.runner.visualstudio, coverlet.collector. NUnit gets Microsoft.NET.Test.Sdk, NUnit, NUnit3TestAdapter. MSTest gets Microsoft.NET.Test.Sdk, MSTest.TestAdapter, MSTest.TestFramework, coverlet.collector.
- Link to the code under test: `dotnet add <test.csproj> reference <app.csproj>`.
- Useful commands: `Test: Run All Tests`, `Test: Debug Failed Tests`, `Test: Show Output`.

## Three-stage workflow
1. Set up the environment (test project plus reference).
2. Generate tests with Copilot in the Chat view.
3. Run with Test Explorer, then extend coverage and fix failures with Copilot.

## Generating tests
- Recommended start: Agent with Default Approvals, Local target. Agent writes into a test file, can run tests and iterate.
- Ask first if you want analysis only: edge cases, framework choice, assertion style, a sample test shown in chat without writing to disk.
- `/setupTests`: recommends and configures a framework; in Agent it can install packages, scaffold the project and suggest testing extensions.
- `/tests`: tests for the active file or the selection; Agent picks up the existing framework and style, appends to an existing test file or creates one. Example: "/tests cover success, failure and edge cases for the methods in this file".
- Plain language also works: "write xUnit tests for CalculateDiscount including zero and negative values and run them".
- Context: Add Context button, drag files or tabs, `#file`, `#selection`, `#editor`, `#codebase`, attached convention docs.
- Review: walk the diff, Keep or Undo (whole or per hunk), build, run in Test Explorer, refine with follow-ups.
- Team standards: put them in a `*.instructions.md` file with `applyTo: tests/**` (framework, naming, Arrange-Act-Assert, parameterized boundary tests). Commit it so everyone gets the same behavior.
- Generated tests never cover everything; human review stays.

## Plan and Agent for bigger test jobs
| Agent | Use for tests |
|---|---|
| Ask | Read-only analysis, edge cases, framework questions |
| Plan | Multi-file test strategy to review before code exists |
| Agent | Scaffold, write, run and fix tests across files |

- Plan: pick Plan or type `/plan <task>`; answer questions (framework, naming, dependencies); review summary, steps, verification; start implementation in the same session, a background session or a cloud session, or open the plan in the editor.
- Agent: optionally restrict tools (file edits, terminal for `dotnet test`); a prompt like "make sure a test project exists, add xUnit tests for every method in the selected file, run them"; approve commands; interrupt to change scope; Keep or Undo.
- Rule: Plan first when there is ambiguity, many files or conventions to confirm; Agent directly for well-defined tasks; Plan then Agent for a reviewable contract plus automation.
- Agent sessions can use several premium requests.

## Extending and fixing
- Ghost text in a test file that already has one or two good tests: new line after the last test, type a method name or a comment like "test that ProcessOrder throws on negative total", Tab to accept. Works best when the pattern (AAA, parameterized attributes) and the using directives are already there.
- Test Explorer: hover a failing test, select Fix Test Failure (sparkle). Copilot attaches test and output and may change app code, test code or both. Keep or Undo, rerun.
- `/fixTestFailure` in the Chat view for several failures or when you want to attach more context.
- Agent can run tests, read failures, fix and rerun until green.
- Pick: ghost text for more cases in an existing file; sparkle for one failing test; `/fixTestFailure` for several or with extra context; Agent run for multi-file repair.

## Knowledge-check facts
- Test Explorer (C# Dev Kit) is the tree view that lists, runs and debugs tests.
- New xUnit project: Command Palette, `.NET: New Project...`, xUnit Test Project.
- `/tests` generates tests for the active editor code; `/setupTests` sets up a framework.
- Built-in agents: Ask, Plan, Agent.
- Multi-step scaffold, generate and run work: the Agent.
- Generate and write tests into a test project from the active file: start with Agent.
- More edge cases inside an existing test file: ghost text.
- Fastest fix for one failing test: the Fix Test Failure sparkle in Test Explorer.
- Exercise (external GitHub lab): create a test class and unit tests with the Chat view and Agent.

Sources: https://learn.microsoft.com/en-us/training/modules/develop-unit-tests-using-github-copilot-tools/ (units 1-introduction, 2-examine-visual-studio-code-support-unit-tests, 3-generate-unit-tests-chat-view, 4-plan-automate-tests-using-agents, 5-extend-fix-tests-using-github-copilot, 6-exercise-develop-unit-tests-github-copilot, 7-knowledge-check, 8-summary)

These notes summarize Microsoft Learn content as of December 2026.
