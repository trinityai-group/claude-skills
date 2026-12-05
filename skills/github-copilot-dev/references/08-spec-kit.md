# Modules 8 and 9 notes: Spec-driven development with GitHub Spec Kit (intro and enterprise)

Two modules from the path "Develop agents and applications using agentic programming tools": the greenfield intro and the enterprise developer module. Merged here because they overlap. For running Spec Kit inside Claude Code, the separate `spec-kit` skill covers the hands-on flow; this file is the method, review habits and team practice.

## What SDD is
- Spec-driven development: the spec is the main artifact and code is generated from it. Code serves the spec, not the other way round.
- Answer to vibe coding: a one-line prompt gives code that looks right but misses intent; a precise spec closes that gap.
- Living documents: when requirements change you change the spec and regenerate plan and tasks. Production incidents and slow paths feed back into the spec as new requirements or constraints.
- Human steers (writes the spec, sets limits, checks output); AI drafts spec, plan, tasks and code and flags gaps.

## Four phases plus a gate after each
1. Specify: what and why. Output spec.md. Gate: is it complete?
2. Plan: how (architecture, stack, constraints). Output plan.md. Gate: is it feasible?
3. Tasks: small, ordered, checkable work items. Output tasks.md. Gate: does every requirement have a task?
4. Implement: one task at a time, check each against the spec. Gate: code matches the spec.
- Found something mid-build? Update spec or plan first, then tasks, then code. No silent code-only fixes.

## Compared with other methods
| | Main artifact | Change handling | Notes |
|---|---|---|---|
| Waterfall | requirements doc, written once | expensive | SDD keeps the upfront thinking, drops the rigidity |
| Agile or Scrum | working software | welcome | run a mini spec, plan, tasks, implement cycle per story |
| TDD | tests | refactor around tests | unit level; use TDD inside SDD's implement phase |
| BDD | Given-When-Then scenarios | update scenarios | put Gherkin scenarios into the spec |
| SDD | spec | edit spec, regenerate | built for AI agents |

- Good fit: complex work with clear goals, regulated work, team work with AI, comparing several technical approaches from one spec.
- Overkill: quick proofs of concept, one-off scripts, rapid experiments. Use plain prompting or vibe coding there.

## What goes in each file
- constitution.md: non-negotiable project rules. Sections: technology standards, security, performance and scale, coding standards, compliance and governance. Make each rule testable ("p95 under 200 ms", not "fast"). Changes rarely. Review with security and architecture owners.
- spec.md: summary (one or two sentences, user view), user stories, acceptance criteria (observable facts), functional requirements, non-functional requirements, edge cases.
- plan.md: architecture overview, stack and key decisions with reasons, build order, constitution check, assumptions and open questions, alternatives considered.
- tasks.md: phased list (foundation, core, UI, security, tests). Each task actionable, testable, as independent as possible, short. Order by dependency: schema, then API, then UI, then tests.

Spec writing rules:
- Numbers, not adjectives: "files up to 50 MB", "under 5 s on a 10 Mbps link".
- One term per concept throughout ("document" everywhere, never "file" in one place and "attachment" in another).
- Spell out every error path and the message the user sees.
- Split any spec that runs past about 300 lines into separate features.
- Say what, not how. Library choices go in the plan unless the constitution fixes them.
- Check the spec against the constitution before planning.
- Swapping a technology later should change the plan, not the spec.

## Spec Kit tool
- Open-source toolkit from GitHub. Not a model: a CLI plus prompt templates that drive whatever coding agent you use.
- Needs Python 3.11+, Git and `uv`. Works on macOS, Linux and Windows (PowerShell scripts).
- Install (documented commands; do not run without the user's go-ahead):
  - persistent: `uv tool install specify-cli --from git+https://github.com/github/spec-kit.git`, update with `uv tool upgrade specify-cli`
  - one-off: `uvx --from git+https://github.com/github/spec-kit.git specify init`
- Terminal commands: `specify init <name>` or `specify init --here` in an existing folder; `specify check` checks Git and the agent.
- `specify init` flags noted for locked-down setups: `--no-git`, `--here`, `--force`, `--github-token`, `--skip-tls`, `--debug`. Init asks which agent you use.
- Supported agents include GitHub Copilot (VS Code), Claude Code, Cursor, Windsurf, Gemini CLI, Amazon Q Developer CLI and others. The spec, plan and tasks files are the same whichever agent you pick, so there is no lock-in. In Claude Code you type the same `/speckit.*` commands.
- Layout after init: `.github/agents/`, `.github/prompts/` (one prompt template per command), `.specify/memory/constitution.md`, `.specify/scripts/` (bash and PowerShell), `.specify/templates/`, `specs/<feature>/`.
- `SPECIFY_FEATURE` env var overrides feature detection in folders without Git.
- Templates can be customized per organization (required sections, wording).

Chat commands, in order:

| Command | Output | Tip |
|---|---|---|
| `/speckit.constitution <principles>` | constitution.md | on an existing repo it can infer rules from the code |
| `/speckit.specify <feature description>` | spec.md | include what, where, who, limits, UX |
| `/speckit.clarify` | updated spec.md | answers questions on gaps; run 2 or 3 passes until only deferred items remain |
| `/speckit.plan <stack and constraints>` | plan.md | edit or rerun if it picks the wrong stack |
| `/speckit.tasks` | tasks.md | split vague tasks like "add auth" |
| `/speckit.analyze` | consistency report | run after tasks, before implement |
| `/speckit.checklist` | quality checklist | self-review before sharing a spec |
| `/speckit.implement [tasks 1-3 or T001-T027]` | code | review each task; small ranges beat one big run |

Habits: always review generated files, commit spec, plan and tasks with the code, rerun with a better prompt for big misses and hand-edit small ones, never skip the order.

## Team and enterprise practice
- Shared constitution owned by named maintainers (senior devs or architects). Large orgs: one org-wide constitution plus team ones that add local rules.
- Review the spec before anyone codes; it is faster than reviewing code and catches reuse chances.
- One feature branch per spec, holding spec, plan, tasks and code. Commit the spec first, then plan, then tasks, then code, then open the PR.
- Code review checks the code against the spec's acceptance criteria and edge cases, the plan and the constitution. If the code legitimately differs from the plan, update plan.md in the same PR.
- Distributed teams: specs work well asynchronously; give each spec an owner; resolve conflicts by appeal to the constitution and write the decision down.
- Onboarding: new people read the main specs and plans first, then take small tasks. Before someone leaves, have them update their specs.

## CI and governance
- Spec lint in CI: required sections present, template followed (a script run by GitHub Actions or Azure Pipelines on PRs that touch `specs/`).
- Coverage check: each acceptance criterion has a matching test (by naming convention or a mapping file).
- Constitution check: scan code and infrastructure files for banned choices (for example a cloud the constitution forbids).
- PR template with a "which spec and which criteria does this satisfy" section.
- Turn tasks into tracked issues (for example `gh issue create` per task, labelled by feature), or link work items to spec files.
- Notify owners when a spec changes; audit for drift between spec and code on a schedule; track spec coverage.
- Version specs with releases and keep a dated changelog per spec.
- Deployment gates: all acceptance criteria tested, no open constitution violations, docs match the spec.
- Name spec owners and hold short spec retrospectives.

## For Trinity
- Use the constitution for client-wide rules (stack, data handling, no client data to providers that train on it, logging) and reuse it across that client's features.
- For quick demos and prototypes skip SDD; switch to it once a client pays for a production build.

## Knowledge-check facts
Both knowledge-check pages load in the browser, so questions were not captured. Key points: four phases Specify, Plan, Tasks, Implement with a gate after each; the constitution holds non-negotiables and is checked in every later phase; `/speckit.clarify` removes ambiguity; `/speckit.analyze` checks consistency across files; Spec Kit works with many agents including Claude Code.

Exercises (external GitHub labs): build a greenfield RSS reader, then add a document-upload feature to an existing app with Spec Kit.

Sources: https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-greenfield-intro/ (units 1-introduction, 2-what-spec-driven-development, 3-examine-spec-driven-development-principles-processes, 4-compare-spec-driven-development-other-methodologies, 5-examine-spec-driven-development-workflow-phases, 6-introduction-github-spec-kit, 7-examine-github-spec-kit-environment-installation, 8-examine-github-spec-kit-commands-results, 9-exercise-create-greenfield-application-github-spec-kit, 10-knowledge-check, 11-summary) , https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/ (units 1-introduction, 2-review-spec-driven-development-approach, 3-examine-github-spec-kit, 4-establish-project-principles-constitution-file, 5-write-effective-spec-file, 6-create-technical-plan-file, 7-generate-implementation-tasks-file, 8-examine-github-spec-kit-development-environment, 9-exercise-implement-product-feature-github-spec-kit, 10-scale-spec-driven-development-team-collaboration, 11-integrate-spec-kit-advanced-deployment, 12-knowledge-check, 13-summary)

These notes summarize Microsoft Learn content as of December 2026.
