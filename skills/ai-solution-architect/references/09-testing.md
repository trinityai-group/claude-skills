# Module 9 notes: Manage testing for AI-powered business solutions

## Why AI testing is different
- Outputs are probabilistic and depend on changing data, so pass or fail unit tests alone are not enough.
- Testing has to cover agents, custom models, prompts and full business processes that cross several apps, and it has to be repeatable across releases.

## Agent testing process
- Set the objective first: proves the business outcome, accuracy and consistency, guardrails and data boundaries work, and a baseline for later tuning.
- Test plan parts: scope (features, workflows, channels, scenarios), test data (realistic prompts and cases), roles (who runs, who judges, who records), success criteria with numeric thresholds.
- Test types:
  - Scenario tests from real workflows, including vague, incomplete and varied inputs, multi-turn follow-ups and memory.
  - Performance and reliability: high volume, long chats, complex multi-step tasks, concurrent sessions.
  - Safety and compliance: sensitive data, role-based access, policy triggers, refusal of disallowed requests.
  - Usability: are answers short, correct and clear, do users need many retries, do they know how to ask.
- Metrics: accuracy and relevance, response time and its spread, success rate without human help, failure rate, token efficiency, satisfaction and escalations, conversation coherence, knowledge coverage and gaps, stability, load handling, guardrail counts.
- Architect habits: one shared test blueprint for every agent, a central results log to compare releases, automate standard interactions, a governance checkpoint before each deployment, pair telemetry with qualitative feedback.

## Validation criteria for custom models
- Core questions: correct and grounded, stable under load, safe for sensitive work, aligned with business intent.
- Quantitative: accuracy rate, latency, throughput at peak, error rate, token efficiency, drift indicators.
- Qualitative: relevance and completeness, consistent reasoning, grounding only in approved content, readable and useful output.
- Safety: role-based access to restricted content, DLP respected, blocked content types, actions auditable; human review for sensitive flows, guardrail tests with disallowed instructions.
- Operational: scales, recovers from timeouts and dependency failures, integrates reliably, emits enough telemetry for triage.
- Example thresholds in the module: latency under about 2 seconds, accuracy at or above 90 percent, wrong information at or under 3 percent, zero guardrail violations, all sensitive output blocked, token use near baseline, satisfaction around 4.5 of 5. Treat these as a starting template, not a rule.

## Prompt validation
- Treat prompts as reusable system components, not one-off text.
- Parts to check: goal, context, instructions (format, tone, structure, limits), examples only when they help.
- Steps: define what good output looks like; check that two users would read the prompt the same way; confirm it points at the right sources; check constraints (tone, length, format, exclusions, audience); check it cannot trigger restricted actions; run it across phrasings and user types.
- Metrics: accuracy, run-to-run consistency, relevance, format compliance, tone; fewer re-prompts and clarification requests.
- Pattern: goal, then context, then constraints; action verbs; numbered or bulleted instructions; say what to leave out; one task per prompt.
- Methods: A/B two prompt variants, scenario tests across user types and complexity, a checklist sign-off. Refine by splitting long prompts, adding missing limits, cutting noise, asking the model how to make the prompt clearer, and a cross-team review.

## End-to-end tests across business apps
- AI decisions depend on data from several systems (for example sales to finance to service), so test the whole process, not single modules.
- Map trigger, sequence of app interactions, expected outcome at each stage, and the AI action.
- Integration points: data sync between entities, predictions that need multi-app data, automations and plugins, external connectors, security roles and data boundaries.
- Readiness checks: entity mappings, refresh timing and lag, dependencies between apps, correct grounding sources.
- Test case shape: preconditions and data setup, steps, AI action, cross-app data movement, post-conditions, exception and negative paths.
- Validate functional (triggered right, right source, no breaks), non-functional (latency across apps, recovery, consistent recommendations) and outcome (relevance, scoring, summary accuracy, faster task completion).
- Use realistic high-value processes, many phrasings, structured and unstructured data, normal and stress load, regulatory constraints, and reusable templates.

## Generating test cases with an AI assistant
- Use the assistant to turn requirements or code into scenarios, find edge cases, vary test data and keep cases current. Design the strategy first; do not use it ad hoc.
- Define objectives first: test categories, business rules, risks, audit needs.
- Give it a fixed template: ID, purpose, preconditions, inputs, steps, expected results, edge variations, dependencies.
- Prompt with goal, context, constraints and a quality bar (for example at least two negative tests per scenario).
- Review generated cases for completeness, accuracy against business rules, clarity and measurable outcomes, maintainability and naming.
- Scale: a versioned prompt library, versioned templates, generated tests wired into CI, regenerate when requirements change.

## For Trinity (SMB agent agency)
- Foundry evaluations and Copilot test tooling map to: a JSONL eval set per agent, a small runner script that calls the agent, Claude as judge with a written rubric, and a human review of every failure plus a 10 percent sample of passes.
- Copilot-generated test cases map to Claude Code generating cases from the client brief and the spec, reviewed by Rafael before they enter the golden set.
- Dynamics 365 end-to-end tests map to the client's real chain: website form or WhatsApp, agent, CRM or spreadsheet, calendar, email or SMS. Test the full chain with fake but realistic records in a test copy.
- Keep thresholds honest and per client. A booking agent may need 95 percent correct slot handling; an FAQ bot can launch at a lower bar with human handoff.
- Roofing: test addresses that do not geocode, photos missing, a flat roof versus pitched roof question, a price question the agent must not guess. Real estate: off-market listing asks, discriminatory requests (must refuse), viewing times outside hours. Food: allergen questions, order changes after confirmation, closed-day orders.

## Test plan outline
1. Scope: agent name and version, channels, tools it can call, what is out of scope.
2. Golden set: 30 to 100 real or realistic requests with expected answers or expected actions, built from client FAQs, past emails and calls. Frozen and versioned.
3. Edge cases: vague, incomplete, misspelled, other language (Portuguese and English for EU clients), long multi-turn chats, contradictory info.
4. Adversarial cases: requests for other customers' data, price or discount manipulation, abusive users, off-topic asks, requests to act outside the agent's role.
5. Prompt-injection tests: instructions hidden in user messages, uploaded files, web pages, emails and CRM notes the agent reads; check it does not call tools or leak data because of them.
6. Tool and integration tests: each tool with good input, bad input, timeout and permission denied; confirm safe failure and handoff.
7. Load and cost check: expected peak volume, latency at peak, cost per conversation.
8. Regression on change: re-run the full golden set on every prompt edit, knowledge refresh, tool change and model or model-version change; compare scores to the last release.
9. Acceptance thresholds: written before testing (for example correct answer rate, zero data leaks, zero unauthorized actions, handoff works 100 percent, latency target, cost target).
10. UAT with client staff: one or two staff use it for a week on real or shadow traffic, log every bad answer in a shared sheet, sign off in writing.
11. Results log: date, versions, scores, failures, decision (ship, fix, block).

Sources: https://learn.microsoft.com/en-us/training/modules/manage-testing-ai-powered-business-solutions/ (units 1-introduction, 2-recommend-process-metrics-test-agents, 3-create-validation-criteria-custom-ai-models, 4-validate-effective-copilot-prompt-best-practices, 5-design-test-scenarios-ai-solutions-multiple-dynamics-365-apps, 6-build-strategy-creating-test-cases-using-copilot, 7-knowledge-check, 8-summary)

These notes summarize Microsoft Learn content as of December 2026.
