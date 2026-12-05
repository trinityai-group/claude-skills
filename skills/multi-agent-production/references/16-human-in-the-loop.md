# 16 · Human-in-the-loop approval workflows

What this module is about: letting agents act alone on routine work while pulling a human in exactly when a decision is uncertain, high-impact or outside policy, with approval waits that survive restarts, feedback that fixes the agents, and audit records that prove the oversight is real.

Case: a retail customer-service platform where agents can approve return exceptions, bulk refunds and above-limit store credit; review everything and automation stalls, review nothing and one bad call costs real money.

## 1. The goal (intro)

- Four parts: confidence-based escalation, durable asynchronous approvals, active learning from reviewer decisions, audit trails for regulated decisions.
- Success means automation speed is kept and humans see only the decisions that need them (in the course about 8 to 12 percent of interactions escalate).

## 2. Confidence-based escalation

- **Triggers are composable**; no single metric decides. Four independent signals:
  - Confidence: the agent's own 0 to 1 certainty in its proposed action. Necessary but not enough, because it ignores stakes (0.70 is fine for a shipping notice, not for fraud).
  - Business impact: money, number of customers touched, reversibility.
  - Policy exception: anything outside the agent's mandate (return after 45 days on a 30-day policy, refund above order value, manager-level discount) escalates **even at very high confidence**, because the agent lacks authority, not knowledge.
  - Ambiguity: more than one valid reading where guessing harms the customer (two recent orders and "I want to return this"; defect warranty vs normal return). Ask the customer or a human; never guess.
- **Impact tiers and required calibrated confidence** (course values):

| Risk tier | Definition | Act alone only if calibrated confidence above |
|---|---|---|
| Low | under 50 USD, one customer, reversible | 0.60 |
| Moderate | 50 to 200 USD, or 2 to 10 customers | 0.75 |
| High | over 200 USD, over 10 customers, or irreversible (e.g. account closure) | 0.88 |
| Exception | any policy exception | always escalate |

- **Evaluation order**: policy exception first (always escalate), then ambiguity (always escalate), then impact tier combined with calibrated confidence. Any trigger firing escalates, and the escalation records which trigger fired.
- Confidence and amount combine with AND for autonomy: high confidence never overrides a high-impact or exception rule.
- **Calibrate before you threshold.** Self-reported LLM confidence is badly calibrated (course: a reported 0.90 bucket can be right only 65 to 72 percent of the time).
  - Build the curve from about 2,000 past decisions labelled correct or wrong by experts, bucket by reported confidence (e.g. 0.85 to 0.90), use the observed accuracy of the bucket as the calibrated value.
  - Calibrate per agent and per task (one agent may be well calibrated, an exception handler overconfident: reported 0.80 means real 0.63).
  - Recalibrate quarterly as prompts change.
- **Escalation UX**: tell the customer what is being escalated and why, when to expect an answer (course: within 4 hours), offer help with anything else, give a tracking reference. Escalation should look like designed service, not failure. The customer does not wait on the line.
- **Watch escalation patterns** by agent, category and trigger. Course example: a shipping-exception agent escalating 35 percent of requests; 80 percent were delayed international shipments; adding explicit guidance for that case dropped it to 15 percent.
  - Escalations approved untouched again and again: threshold too strict. Escalations often rejected or edited: agent less accurate than calibration claims; recalibrate.

## 3. Approval workflows with durable state

- An approval may take hours or days. Holding that in memory wastes compute and is lost on restart or scale-down. **Durable workflow**: persist state, pause with no compute while waiting, resume from the exact step when the decision event arrives; scales to thousands of pending approvals.
- Course examples: return exception pauses about 2 hours for a manager, then issues the label, updates the order, notifies the customer; bulk refund pauses up to about 24 hours for finance, then executes, logs and reports.
- Course architecture (low-code): agent posts the request to a workflow webhook, records a pending entry with a 24-hour TTL keyed by a tracking id, returns immediately; reviewers act on a chat card; the app polls or receives the decision (APPROVED, REJECTED, or TIMEOUT). Final decision goes to an audit store. Note the course's own demo polls a key-value store with a TTL, which is lighter than true durable execution; for waits that must survive restarts, keep workflow state in a database or a durable-execution engine.
- **What the reviewer must see** (no lookups needed): customer context (tier, tenure, order history, anonymised where needed), request details (order, product, dates, why it breaks policy), the agent's recommendation and reasoning, business impact (cost, precedent risk, lifetime value), the exact actions that run on approval (e.g. issue label, credit 249.99 in 3 to 5 days), one-click approve/reject with optional comment. Managers handle about 20 a day, so it must scan fast.
- **Timeouts and escalation** (course SLAs): urgent 1 hour, standard 4 hours, escalated 24 hours. On timeout, escalate to the next approver tier; if that also times out:
  - High stakes default to **reject**, with a message explaining the SLA was missed and the next step. A timeout must never become an uncontrolled approval.
  - Low stakes may default to **auto-approve** (course: loyalty adjustment under 25 USD after 2 hours).
- Practical rules that follow from the course design:
  - Generate the tracking id before posting the card, and make the resume step idempotent on that id, so a double click or a retried webhook cannot execute the action twice.
  - Re-check preconditions on resume (order already refunded elsewhere? amount changed?) because hours may have passed since the request was built.
  - Sign the approve/reject callback and bind it to the approver identity; a forwarded link must not let someone else approve.
  - The agent session is released while waiting; the customer is notified by message when the decision lands.

Pseudo-sketch of the state machine, own wording
```
PENDING -(approve)-> APPROVED -> EXECUTE -> DONE | PENDING -(reject)-> REJECTED -> NOTIFY
PENDING -(deadline)-> ESCALATED -(deadline)-> REJECTED (high stakes) or APPROVED (low stakes)
```

- **Every decision goes to an append-only audit record**: who decided (hashed but traceable), when, what context they saw, decision, comment, resulting actions, and the trace id of the agent's original decision. Never update or delete, only append.
- Monthly look at approval rates by agent, request type, approver and impact. Low approval for one agent means bad recommendations. Near-total approval everywhere suggests rubber-stamping; add spot checks and reviewer training.

## 4. Active learning from reviewer feedback

- Two feedback streams:
  - Approve/reject: implicit, sparse (only escalated cases), high quality; a rejection with a comment is an expert-labelled wrong answer plus the fix.
  - Explicit corrections: ratings, thumbs, flags, free text; plentiful but noisy (people rate the outcome, not the agent).
- **Make feedback near-free**: rejection reason as a dropdown (wrong policy, outside authority, insufficient context, tier mismatch, wrong calculation, other), about 3 seconds. Thumbs up/down got 42 percent completion vs 8 percent for 1-to-5 stars plus explanation. Managers flag responses in one click with a category, linked to the trace.
- **Rejections become regression tests** (monthly): pull rejections from the audit store, keep ones with a clear category or a comment over about 20 characters, sample about 100 stratified across categories and agents, turn each into input + rejected output + correct action + category + trace id. Any prompt change must pass the whole suite, including these, before deploy.
- **Prioritise what to fix**: score = 0.4 x confidence-outcome mismatch + 0.3 x novelty + 0.3 x frequency; work on the top 20 percent.
  - Mismatch: confident but rejected (blind spot) or unsure but approved (threshold too tight). A low-confidence rejection already worked as designed.
  - Novelty: embedding distance from known cases. Frequency: big clusters of similar failures.
- **Fix the prompt, not the threshold**: course example, 18 percent of rejections were discounted-item returns refunded at list price (129.99) instead of the amount paid (79.99). Fix: state the rule explicitly in the prompt, add the case to the suite, re-run, deploy, confirm the pattern disappears next month.
- Loop: top 3 to 5 issues per month, fix, test, deploy, monitor. Course result: rejection rate 28 percent down to 12 percent in six months.

## 5. Audit workflows for regulated decisions

| Category | Examples | Human review | Logging | Retention | Compliance review |
|---|---|---|---|---|---|
| Routine | status lookups, quotes, policy FAQ | none | app logs only | 30 days | none |
| Notable | in-policy returns, small loyalty adjustments, discount codes | none (in bounds) | audit DB, no PII | 1 year | annual report |
| Auditable | exceptions, refunds over threshold, bulk ops, account status | required | full audit trail + trace link | 3 years | quarterly sampling |
| Regulated | data access requests, fraud, regulatory holds, compliance closures | required + legal | immutable record | 7+ years | every instance |

- **Audit record sections**: decision identity (id, type, agent and version, session, UTC time, trace id); input context (structured summary without raw PII, tier, policy and data-source versions, tool calls); agent recommendation (action, raw and calibrated confidence, reasoning, impact, which trigger escalated); human review (hashed approver, decision, time, comment, minutes to decide); execution outcome (actions done, status, errors, customer notified, financial impact).
- Enables queries like "all exceptions in Q1", "all approvals where calibrated confidence was under 0.70", average review time by type.
- **Monthly exception report**: per agent (escalations, approval rate, average confidence, review time, money approved), per approver (volume, approval rate, speed, later reversal rate), patterns (categories, policies, time of day), SLA health (share decided within 4 hours, timeouts, oldest pending).
- Warning signs: high rejection for one agent means fix its prompt; above 95 percent approval everywhere means agents too timid or reviewers not scrutinising.
- **Meaningful oversight** (what privacy rules on automated decisions expect): reviewers really assess, can override, get enough context and time. Evidence that oversight is real: course cites reviewer rejection rates of 12 to 15 percent, spot checks, reviewer training, examples of overrides.
- **Right to explanation**: from the record you can tell a customer which policy applied, what the agent weighed, that a human reviewed, and why.
- **Reversal**: any auditable decision can be reversed within 30 days with a justification and compensating actions (reverse refund, cancel credit, notify); the reversal is a new linked record. Reversal rate above 2 percent in a category triggers root cause analysis.

## Generic / Claude equivalent

| Azure piece | Use instead (Claude + local/VPS stack) |
|---|---|
| Foundry agent self-confidence + escalation thresholds | Ask Claude for a structured verdict (tool call or JSON) with action, confidence and reasoning; decide escalation in plain code with the risk table, never inside the prompt |
| Calibration dataset | Postgres table of past decisions with reported confidence and human label; a weekly script builds per-agent bucket accuracy |
| Power Automate approvals + Teams adaptive cards | n8n self-hosted on the VPS, or a small web app, sending Telegram, Slack or WhatsApp messages with approve/reject buttons that hit a signed callback URL |
| Durable workflow state (Durable Functions, Power Automate run state) | Temporal or Inngest for long waits with timers, or a Postgres state machine (pending, approved, rejected, timed_out, escalated) driven by a durable job queue (pg-boss, Graphile Worker, BullMQ on Redis) |
| Redis pending-approvals with TTL | Postgres row with a deadline column plus a scheduled timeout job; Redis only as a cache, not the source of truth |
| Claude Code / Agent SDK in-process approval | Agent SDK permission callback or hook that blocks the tool call and creates the approval record, resuming the session when the decision arrives |
| Cosmos DB append-only audit | Postgres table with INSERT-only grants for the app role, a trigger that rejects UPDATE/DELETE, optional hash chain column; nightly dump to object storage with retention per tier |
| Foundry evaluation regression suite | promptfoo or a pytest eval harness over the rejection-derived cases; run in CI before any prompt change |
| Application Insights KQL exception reports | SQL views in Postgres plus a Grafana or Metabase dashboard; monthly report generated by a cron job |

## Knowledge-check facts

1. A 350 USD exception with 0.91 confidence, above the 0.75 confidence gate. Correct: escalate, because the amount above 200 USD independently requires human approval. Why: confidence does not override the impact rule, and customer tier is not the trigger.
2. Pending approvals lost when the orchestrator scaled down with an in-memory state machine. Correct: move approval state into a durable workflow service so it survives restarts and scale events. Why: a higher minimum instance count still loses state on any crash or deploy, and a 15-minute approval window does not fit how humans work.
3. 78 percent of high-confidence rejections cluster on waiving the 30-day window for certain product categories. Correct: fix how the prompt states that policy and its real exception criteria for those categories, then validate against the rejected examples. Why: lowering thresholds only adds reviewer load without fixing the misunderstanding, and deleting the category rule throws away real policy.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-design-human-in-loop-approval-workflows/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-human-in-loop-approval-workflows/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-human-in-loop-approval-workflows/2-design-confidence-threshold-escalation/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-human-in-loop-approval-workflows/3-implement-approval-workflows-agent-actions/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-human-in-loop-approval-workflows/4-build-active-learn-human-feedback/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-human-in-loop-approval-workflows/5-configure-audit-workflows-regulated-decisions/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-human-in-loop-approval-workflows/6-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-human-in-loop-approval-workflows/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
