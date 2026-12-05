# Module 8 notes: Analyze, monitor and tune AI-powered business solutions

## Why it matters
- Agents drift, knowledge goes stale, integrations break and users find new ways to confuse them. Reliability comes from an operating routine, not from the launch build.
- The architect owns the monitoring strategy: what is measured, who looks at it, how often, and what triggers a fix.

## Five layers to monitor
- Operational health: uptime, errors, throttling, slow processing.
- Performance: response time, action and tool call success, workflow completion.
- Quality: are answers and actions correct, on policy, and close to expected behavior.
- Usage: volume trends, adoption by team, which features get used, peak hours.
- Risk and compliance: guardrail hits, sensitive data handling, odd spikes, policy breaches.

## Monitoring operating model
- Named roles (ops, product owner, data engineer, architect) and an incident workflow.
- Shared metric definitions with a baseline so trends mean something.
- Log review cadence: daily for errors, weekly for quality, monthly for an ops review with the business.
- Change tracking and versioning so a quality drop can be tied to a release.
- Written description of expected agent behavior and limits, used as the yardstick.
- Thresholds and alerts for latency, exception volume, tool failures, guardrail triggers and sudden prompt spikes (possible misuse).
- Regular quality checks: human spot checks, scenario runs, review of low confidence answers, business rule checks.

## Microsoft tooling named
- Azure Monitor with Log Analytics and KQL for telemetry, dashboards and alert rules.
- Microsoft 365 admin analytics for usage and adoption by department.
- Copilot and agent analytics dashboards: invocations, completion trends, common queries, guardrail events.
- Power Platform admin center: environment health, connector limits, flow telemetry, DLP impact.
- Foundry or another central observability platform to join logs and traces across systems.
- Custom Power BI views: KPI tiles, usage heatmaps, drift charts, compliance trends, an agent health table (success rate, average response, errors today, trend).
- Best practice: one central log store, consistent naming, response SLAs, automated alerts on critical flows, results fed into a monthly review.

## Backlog and feedback analysis
- Backlog holds enhancement asks, feature gaps, repeat failures, user friction, operational risks, policy conflicts.
- Feedback sources: transcripts, usage analytics, support tickets, surveys, in-app ratings, dashboards.
- Sort items into six buckets: accuracy and reasoning, knowledge, performance, user experience, integration, governance.
- Rank on an impact versus effort grid. Weigh volume, severity, sentiment, and gaps against the real business workflow.
- Transcripts show where intent was misread, where users quit, missing content and where a human had to step in. Map each pattern to a root cause.
- Close the loop: consolidate, align to strategy, set a measurable target, ship an improvement release, check it after release, watch for regression.
- Report top themes, plans, usage and performance shifts, risks and expected outcomes to stakeholders.

## Diagnosis and tuning
- Root cause families: model or prompt, knowledge gap, integration failure, configuration error, governance blocking.
- Transcript review steps: what the user wanted, how the agent read it, output versus expected, friction point, proposed fix.
- Scorecard: success without human help, latency, error volume, grounded accuracy, guardrail compliance, satisfaction with few retries.
- Tuning levers:
  - Knowledge: add, update, remove or restructure content.
  - Behavior: adjust steps, add clarifying instructions, add a fallback for ambiguous requests.
  - Performance: lighter connector calls, fewer steps, smaller payloads, caching.
  - Governance: review DLP, labels and roles, and confirm logging still works after the change.
- Issue map: wrong answers usually mean a knowledge gap; slow runs mean workflow complexity; blocked actions mean roles or labels; odd behavior means instructions; repeated restarts mean API or connector settings.

## Telemetry interpretation
- Telemetry types: operational (latency, errors, throttling), model level (tokens, cost, consistency, drift), behavioral (completion, abandonment, prompt patterns), governance (interventions, blocked access, label conflicts).
- Look at patterns, not single events. Rising latency points to load, heavy prompts or slow connectors. Error spikes point to broken integrations or config. High tokens point to verbose output or bloated prompts. A quality drop points to drift or missing context.
- Diagnostic loop: baseline, spot the anomaly, correlate signals, find the root cause, tune, compare before and after.
- Model drift signs: changing answer patterns, falling accuracy on recurring tasks, more off-topic or invented answers. Track cost per useful outcome.
- KPIs: median responsiveness, accuracy and relevance, reliability, cost effectiveness, task completion without a human. Task completion is the best single signal of user success.
- Lifecycle: monitor, analyze, tune, validate, release, monitor again. Use versioning and rollback for every tuning change.

## Metrics to track per agent
- Task completion rate without human handoff, and handoff or escalation rate.
- Correct answer rate on a weekly sampled review (human or Claude-as-judge, human confirmed).
- Median and p95 latency.
- Tool or action failure rate, split by tool.
- Tokens and cost per conversation and per completed task.
- Abandonment rate and repeat-question rate.
- Guardrail or refusal events and blocked actions.
- Unanswered questions (knowledge gaps), listed verbatim.
- Satisfaction (thumbs, a one-click rating, or reply sentiment).
- Volume by channel and hour, and active users.

## For Trinity (SMB agent agency)
- Azure Monitor, Application Insights, Copilot Studio analytics map to: Langfuse (self-hosted) or plain structured logs, OpenTelemetry traces, and a small Postgres `agent_events` table (conversation id, agent version, tool, latency, tokens, cost, outcome, handoff flag). Umami for website or widget usage.
- Power BI dashboards map to a simple page in the client dashboard or Trinity OS reading that table. One tile per metric above, one row per agent.
- Alerts: a cron job or n8n flow that checks thresholds hourly and sends WhatsApp or email to the owner. Start with three alerts: error spike, cost per day over budget, handoff rate jump.
- Weekly 20 minute review per client: read 10 to 20 transcripts, tag each into the six backlog buckets, pick the top fix. Monthly short report to the client: volume, completion, top unanswered questions, changes shipped.
- Roofing example: a quote-intake agent. Watch completion of the intake form, missing address or photo rate, and quotes handed to a human. Unanswered questions about materials usually mean the price or product sheet needs updating.
- Real estate example: a lead qualification agent. Watch qualified lead rate, response time to first message, and viewings booked. Stale listings are the most common knowledge gap, so refresh the listing feed daily.
- Food example: an order or FAQ agent. Watch order completion, allergen questions (always route uncertain ones to staff), and peak-hour latency.
- Tuning order for small clients: fix knowledge first (cheapest), then instructions, then tool code, then model choice. Re-run the eval set after every change.
- Keep logs metadata-first. Store full transcripts only as long as the client agreed, and mask phone numbers and emails where possible.

Sources: https://learn.microsoft.com/en-us/training/modules/analyze-monitor-tune-ai-powered-business-solutions/ (units 1-introduction, 2-recommend-process-tools-monitoring-agents, 3-analyze-backlog-user-feedback-ai-agent-usage, 4-apply-ai-based-tools-analyze-identify-issues-perform-tuning, 5-monitor-agent-performance-metrics, 6-interpret-telemetry-data-performance-model-tuning, 7-knowledge-check, 8-module-summary)

These notes summarize Microsoft Learn content as of December 2026.
