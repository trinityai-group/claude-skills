# Module: Implement a responsible generative AI solution in Microsoft Foundry

Module `responsible-ai-studio`, 9 units (intro, plan, map harms, measure harms, mitigate harms, manage, exercise on guardrails, assessment, summary). Builds on the six principles in `14-plan-ai-development.md` with a working process for generative models. The four stages line up with the NIST AI Risk Management Framework.

## Stage 1. Map

1. **Identify** harms for this solution: offensive or discriminatory output, factual errors, help with illegal or unethical acts. Read the service transparency notes and model system cards. Record them with Microsoft's **Responsible AI Impact Assessment** guide and template.
2. **Prioritise** by likelihood times impact, counting intended use and misuse. Example: a recipe assistant giving wrong cooking times is frequent but moderate; giving a poison recipe is rare but severe. The team decides, with policy or legal input where needed.
3. **Test** with **red teaming**: people deliberately try to make the system misbehave. It extends normal security testing and often finds new harms.
4. **Document and share** verified harms with stakeholders; keep the list alive.

## Stage 2. Measure

Build a baseline and track it across changes:
1. Write varied prompts aimed at each documented harm.
2. Run them and collect output.
3. Score against strict, predefined criteria (harmful or not, or graded levels).

Start manually on a small set to calibrate the criteria, then automate at scale (for example a classifier as judge, or the Foundry safety evaluators in `15-model-selection-evaluation.md`). Keep doing periodic manual checks for new scenarios and to verify the automation.

## Stage 3. Mitigate in four layers

| Layer | Mitigations |
|---|---|
| Model | Pick the least powerful model that does the job (a small classifier task does not need a frontier LLM); fine tune to scope responses |
| Safety system | Foundry **guardrails**: content filters with four severities (safe, low, medium, high) over four categories (hate and fairness, sexual, violence, self harm); **prompt shields** against abuse and system prompt subversion; task adherence checks so agent actions stay on the user's intent |
| System message and grounding | Behaviour rules in the system message, grounding data in prompts, RAG from trusted sources |
| User experience | Constrain inputs in the UI, validate input and output, documentation that is honest about capabilities, limits and residual risks |

After mitigating, re-measure against the baseline.

## Stage 4. Manage (release and operate)

Pre-release reviews: legal, privacy, security, accessibility.

Release plan:
- **Phased delivery**: start with a restricted user group, gather feedback, then widen.
- **Incident response plan** with expected response times.
- **Rollback plan** to a previous version.
- Ability to block harmful responses immediately once found.
- Ability to block specific users, apps or client IPs that misuse the system.
- In-product feedback, including flagging answers as inaccurate, incomplete, harmful or offensive.
- Telemetry for satisfaction and gaps, collected within privacy law and company policy.

## Exercise

Deploy a model in Foundry and compare responses with and without guardrail controls applied.

Sources: https://learn.microsoft.com/en-us/training/modules/responsible-ai-studio/ (units 1-introduction, 2-plan-responsible-ai, 3-identify-harms, 4-measure-harms, 5-mitigate-harms, 6-operate-responsibly, 7-exercise-content-filters)
These notes summarize Microsoft Learn content as of December 2026.
