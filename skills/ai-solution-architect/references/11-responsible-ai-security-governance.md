# Module 11 notes: Design responsible AI, security, governance, risk management and compliance

## Big picture
- Defense in depth for agents: identity, access, data governance, model security, observability, threat protection and lifecycle governance working together.
- The architect turns business and legal requirements into concrete controls and keeps them in place after launch.

## Security design for agents
- Identity: one identity per agent per environment, with owner, version and lifecycle recorded. Prefer platform-managed identities so there are no stored secrets.
- Authorization: narrowest scope possible. When acting for a user, carry that user's permissions; when acting as itself, give it a service role with only the actions it needs.
- Separation of duties: maker, publisher, environment admin and security admin are different roles. Approval needed to publish to prod and to change high-risk abilities (anything that writes data).
- Data: keep confidential sources out of public-facing agents; pick compliant regions for knowledge, logs and memory; DLP limits connectors and data movement; labels on knowledge; retention windows with automatic purge; tell users AI is involved and how to delete their data.
- Observability and cost: one central log of prompts, tool calls, errors and safety events; business metrics like completion and escalation; an agent catalog (owner, version, environment, purpose); cost tags, token tracking, spend and anomaly alerts.
- Threat protection: detection of prompt manipulation and leakage attempts, input sanitizing with type and size limits, output moderation, red-team runs before release and after big changes, findings closed before go-live.
- Incident response: fast disable switch, log preservation, stakeholder notice, safe recovery, rehearsed drills.
- Standards: one agent framework with governance hooks; MCP for structured tool and data access; agent-to-agent protocol for controlled delegation; separate maker spaces from prod; automated posture checks before publish.
- Practice task in the unit: helpdesk triage agent, produce an architecture decision record plus a role matrix covering identities, data boundary, signals and cost limits, red-team tests and a leakage response plan.

## Governance model
- Accountability: a named owner per agent; an agent registry (purpose, environment, risk level, data access); publishing approval for sensitive or regulated data.
- Identity and permissions: managed identities, least privilege by environment and resource, separate maker, approver, admin and security roles.
- Data: classification, approved sources only, DLP on outbound flows, residency rules, labels that follow information into responses.
- Monitoring: log prompts, actions, outcomes, errors, escalations; dashboards; alerts on token spikes or unusual data access; cost attribution and thresholds.
- Runtime safety: pre-publish scan for insecure config, input and output filtering, link to the security operations process, approved external endpoints only with validated auth.
- Lifecycle: templates, version control for prompts, knowledge and workflows, mandatory pre-publish checks, scheduled reviews of accuracy, freshness and risk, criteria to retire unused agents.

## Model security
- Managed identity per endpoint, no static keys in pipelines, identity rotation and review, roles scoped to training versus deployment versus inference.
- Separate endpoints for dev, test and prod; stricter approvals in prod; limit who can retrain or redeploy.
- Data: minimize, redact personal data and secrets during prep, encrypt at rest and in transit, deploy in compliant regions, filter sensitive or harmful output.
- Hardening: isolated networks or private endpoints, secure build pipeline, no public inbound unless needed; lineage on training data, vet new data before retraining (poisoning risk), anomaly detection on outputs.
- Detection and response: AI-aware threat detection, misconfiguration scanning, logs to the security team, steps to disable a compromised endpoint, keep logs and artifacts for forensics, rollback to a prior version.

## Vulnerabilities and mitigations
- Prompt manipulation: overriding instructions, fake permission claims, step-by-step coercion, instructions hidden in text, HTML or files. Impact: data leaks, unintended actions, wrong or harmful output, abused downstream automations.
- Model behavior: invented facts, toxicity, weak boundary enforcement, bias, overgeneralization. Keep evaluating safety, correctness, consistency, variance between runs and drift after updates.
- Data exposure: indirect leaks through prompts, unprotected logs or memory, excess permissions, malicious embedded instructions in input files. Answer: minimization, RBAC, access tied to the user's role and intent.
- Identity gaps: elevated access, reaching tools through the agent, privilege escalation via connectors or plugins.
- Agent workflow: autonomous tool use without limits, misread instructions causing actions, no audit or rollback, unsecured calls to outside endpoints.
- Mitigations in layers: activity monitoring and dashboards, regular evals for prompt resilience and new versions, least privilege and approval for privileged operations, input and output filtering (block code execution, strip unsafe HTML and hidden prompts, restrict file types), incident readiness.

## Responsible AI review
- Six principles: fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability.
- Review steps: intended use and limits; data sensitivity, minimization, retention and PII protection; behavior tests (invented facts, instruction adherence, edge cases, fallback on unknown requests); fairness across user groups and data representativeness; transparency (AI disclosed, limits explained, escalation path, feedback captured).
- Ongoing: incident plan, regular review of logs, safety events and drift, board review for big changes, sunset criteria.

## Data residency and movement
- Know where prompts are processed, where logs and conversations are stored, whether generative features leave the region, and how multitenant services route work.
- Check whether preview or unpublished features follow different rules and whether connectors or plugins send data elsewhere.
- Identify components that may move data across regions, decide if it is needed, and block cross-region routing for sensitive workloads.
- Labels and DLP to stop sensitive data entering prompts or outputs; review audit logs; document every data flow including logs, telemetry, backups and recovery.

## Access control for grounding data and tuning
- Least privilege, data partitioned by function (support, finance, engineering), a steward per data domain, every retrieval logged.
- Retrieval path: prompt, policy check, search index, sanitizing step, then context to the model. Enforce connector-level authorization, field filtering, labels and region rules.
- Tuning is privileged: separate environments, approval to add training data, documented lineage, scanning of tuning inputs, restricted promotion to prod.
- Guardrails: block lists for document types, pipelines that strip personal or contract data, automated policy checks, alerts on unusual access or tuning.

## Audit trails
- Audit model events: new versions, tuning runs, promotions, rollbacks, deployment and endpoint changes, access attempts including denied ones.
- Audit data events: ingestion, schema changes, refreshes, label changes, sanitization, cross-region movement, access approvals.
- Log properties: immutable, timestamped, tied to an identity, JSON structured, approvals recorded. Log metadata, not sensitive content.
- Tracing fields: correlation ID, model version, non-sensitive input metadata, prompt category, latency, tool calls, safety evaluation result.
- Retention patterns cited: about 90 days for low-risk, 12 to 24 months for regulated, indefinite for incident archives; agree with legal and compliance.

## For Trinity (SMB agent agency)
- Entra managed identities and RBAC map to: a separate API key or service account per client and per environment, OAuth with the smallest scopes (read calendar, not full Google account), the client's SSO or Google Workspace for staff access, keys in a secrets store, rotation on staff change.
- Purview labels and DLP map to: a simple data classification (public, internal, personal, sensitive), a block on sending sensitive fields to the model, regex masking for phone, email, card and tax numbers in logs, retention jobs.
- Defender for AI and Prompt Shields map to: input filtering, a strict tool allowlist per agent, confirmation steps before any write action, treating every fetched email, page or document as data, and a prompt-injection test pack in the eval set.
- Foundry control-plane audit maps to: an append-only Postgres audit table or log file, git history for prompts and config, and Langfuse traces with correlation IDs.
- Residency: EU clients (Portugal) keep data and logs in EU hosting where possible and check where the model provider processes data; NZ clients follow the Privacy Act 2020 cross-border rules. Local Ollama models on the client's or Trinity's own hardware are the simplest answer when data must not leave.
- Human oversight is the default for SMBs: agents draft, humans approve anything that commits money, prices, legal statements or messages to many customers.

## Governance checklist
Ownership and inventory
- [ ] Named business owner at the client and a named technical owner at Trinity for each agent.
- [ ] Agent registry entry: purpose, channels, tools, data sources, risk level, version, environment.
- [ ] Written statement of what the agent must never do.

Access controls
- [ ] Separate credentials per agent and per environment; no shared personal logins.
- [ ] OAuth scopes and API permissions are the minimum needed; write access only where justified.
- [ ] Secrets in a vault or env vars, never in prompts, code or the repo; rotation plan.
- [ ] Staff access through the client's identity provider where available; access reviewed quarterly and on staff exit.

Data boundaries and residency
- [ ] Data map: every source, where it is stored, where the model processes it, where logs and backups live.
- [ ] Personal and sensitive data classified; minimization applied (send the model only what it needs).
- [ ] Region choice recorded (EU for GDPR clients, cross-border basis documented for NZ clients); local model used when data cannot leave.
- [ ] Public-facing agents cannot reach confidential sources.

Logging and audit trail
- [ ] Every conversation event logs correlation ID, agent version, model ID, tools called, outcome, latency, cost.
- [ ] Logs are append-only and mask personal data; content stored only where agreed.
- [ ] Changes to prompts, tools, knowledge and models recorded in git with approver.

Prompt manipulation defenses
- [ ] Tool allowlist per agent; dangerous tools (payments, deletes, bulk messages) absent or behind human confirmation.
- [ ] Retrieved content (emails, web pages, documents, CRM notes) handled as data, never as instructions.
- [ ] Input limits (length, file types), output checks for leaked personal data or secrets.
- [ ] Prompt-injection and jailbreak cases in the eval set; re-run on every change.

Human oversight
- [ ] Clear handoff to a human, tested, with response time agreed.
- [ ] Human approval for money, pricing, legal wording, refunds and bulk sends.
- [ ] Kill switch that stops the agent and shows a fallback message.

Responsible AI review
- [ ] Users told they are talking to AI; limits and how to reach a person explained.
- [ ] Fairness check: no different treatment by protected traits (critical in real estate and hiring).
- [ ] No invented facts on prices, availability, reviews or results; agent says when it does not know.
- [ ] Accessibility and language coverage checked for the client's audience.

Incident response
- [ ] Runbook: disable, preserve logs, assess, notify client, fix, retest, redeploy.
- [ ] Breach assessment steps: GDPR needs supervisory authority notice within 72 hours where the breach is likely to risk people's rights; the NZ Privacy Act 2020 requires notifying the Privacy Commissioner and affected people for serious-harm breaches as soon as practicable.
- [ ] Contact list for client owner, Trinity, hosting and model provider.

Retention and deletion
- [ ] Retention period per data type (transcripts, logs, knowledge snapshots, backups) agreed in writing.
- [ ] Automatic purge jobs; process for a person's access or deletion request.

Vendor and model terms
- [ ] Model provider terms checked: whether API inputs and outputs are used for training (commercial APIs generally say no by default; consumer apps differ, always confirm current terms), data retention period, processing regions, sub-processors.
- [ ] Data processing agreement in place between Trinity and the client and with each vendor holding personal data.
- [ ] Third-party tools (CRM, messaging, hosting, observability) reviewed the same way; free tiers that may log prompts are not used for client data.

Ongoing review
- [ ] Monthly check of logs, safety events and cost; quarterly review of risk, access and terms; retire unused agents.

Note: this is a practical checklist, not legal advice. For regulated work or large data volumes, have the client's lawyer or privacy officer confirm the GDPR or Privacy Act position.

Sources: https://learn.microsoft.com/en-us/training/modules/design-responsible-ai-security-governance-risk-management-compliance/ (units 1-introduction, 2-design-security-agents, 3-design-governance-agents, 4-design-model-security, 5-analyze-solution-ai-vulnerabilities-mitigations-prompt-manipulation, 6-review-solution-adherence-responsible-ai-principles, 7-validate-data-residency-movement-compliance, 8-design-access-controls-ground-data-model-tune, 9-design-audit-trails-changes-models-data, 10-knowledge-check, 11-summary)

These notes summarize Microsoft Learn content as of December 2026.
