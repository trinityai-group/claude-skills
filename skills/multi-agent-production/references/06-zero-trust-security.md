# 06 · Zero-trust security for multi-agent systems

What this module is about: treating every agent as untrusted by default, so each call between agents is authenticated, least-privileged, network-restricted, tenant-scoped, encrypted and auditable, and mapping that to compliance evidence.

Case: a multi-tenant code-review agent system handling customers' proprietary source code, where cross-tenant leakage is the worst-case failure.

## 1. Threat model and telemetry (intro)

- Perimeter model trusts everything inside the network; zero trust trusts nothing, including agent-to-agent calls behind the gateway.
- STRIDE as the threat vocabulary, mapped to controls:
  - Spoofing and Elevation of privilege: per-agent identity, JIT access.
  - Tampering: network isolation, encrypted channels (mTLS).
  - Repudiation: immutable audit records (agent id, time, action).
  - Information disclosure and lateral movement: tenant isolation, residency.
  - Denial of service: resource limits (not deep in this module).
- AI-specific threats (prompt injection, model extraction, adversarial input) use the OWASP LLM Top 10; this module covers the infra layer underneath.
- Feed traces, structured logs and audit records into a SIEM, with SOAR runbooks for automatic containment when an agent's call pattern turns anomalous.

## 2. Per-agent identity and least privilege

| Layer | Perimeter | Zero trust |
|---|---|---|
| Network | trusted inside VNet | explicit allow-list per agent |
| Identity | shared service accounts | one identity per agent |
| Authorization | by network location | identity + RBAC + context |
| Data | DB passwords | scoped tokens |

- **Never share an identity between agents.** Blast radius of a compromised agent = exactly its own grants, not the union of all agents'.
- Tie identity lifecycle to the workload (deleted with the container) so no orphan identities pile up.
- Scope roles by function at the narrowest resource: ingest writes the input bucket only, analysis reads the input bucket only, report writes the output bucket only.
- Platform gotcha: on hosted agent platforms, unpublished agents may share one project identity; publishing creates a new distinct identity and **does not copy role grants**. Re-grant every downstream resource or tool calls fail in prod.
- Keep an inventory of all agent identities with owners, expiry and conditional-access policies.
- User-context work (e.g. reading a customer's private repo) uses delegated tokens obtained per request, so the agent never holds standing access to customer resources and never exceeds the invoking user's rights.

## 3. JIT access, workload identity, caller validation

- **JIT for sensitive operations** (prod customer data, security config, non-anonymised code): agent is only *eligible*; it requests activation, a human approves, the role lives 1 to 4 hours, then auto-revokes. Every attempt is audited; a fully compromised agent still needs a human yes.
- Workload identity federation: bind the orchestrator's service account (Kubernetes SA via an OIDC issuer) to a cloud identity so pods hold no secrets in env or config; SDKs pick it up automatically.
- **Validate the caller on every agent-to-agent request**: verify token signature against the issuer's published keys, issuer, audience, expiry, then check the caller id against an allow-list of expected agent identities. Otherwise 403. Skipping any check lets forged or expired tokens through.

## 4. Auth flows and secrets lifecycle

| Scenario | Flow | Reason |
|---|---|---|
| Agent to own cloud service (DB, storage, model endpoint) | managed / workload identity | no credentials, auto-rotated tokens |
| Agent to agent inside one trust boundary | workload identity tokens | service-to-service, no user |
| Agent reads a user's resources in the same IdP | on-behalf-of token exchange | user permissions enforced, user shown as actor in audit |
| Agent reads third-party SaaS for a user (first consent) | OAuth2 auth code + PKCE | explicit consent; refresh token kept in the vault |
| Partner API with keys only | key fallback | last resort, with strict hygiene |

- Managed identity is wrong when the user's permission level must be enforced downstream: it grants the service's broader access, a privilege-escalation risk. Use OBO there.
- PKCE always for auth-code flows; refresh tokens are password-grade secrets, vault only.
- Key fallback is acceptable only with: vault storage (never env vars, images, config, code), loaded at startup via identity; rotation at least quarterly and immediately on suspicion; separate keys per environment and per downstream service.
- Object types: secrets (strings, simplest, no crypto identity), keys (encrypt and sign; HSM keys never leave the HSM), certificates (mTLS, non-repudiation, auto-renew 30 to 90 days before expiry). Prefer certificates over shared secrets for service-to-service auth.
- **Blue-green secret rotation**: keep primary and secondary; app tries primary then secondary; create new, update the external system, verify, then disable old. On rotation events, flush in-memory caches to avoid stale-credential failures. For APIs without native rotation, a scheduled function provisions a new key, stores it, tests it, retires the old.
- Vault RBAC at secret granularity: agents get read on only their own secrets; CI/CD principal gets manage; admin is break-glass only. Use RBAC with audit, not legacy access policies.
- Encryption at rest tiers: provider-managed keys (default), customer-managed keys (CMK: revoke the key and data becomes unreadable, i.e. **crypto-shred** for erasure of backups you cannot delete), double encryption for high-security government workloads. In transit: TLS 1.2+ everywhere, mTLS between agents.

## 5. Stop lateral movement

- Default network is allow-all between pods. Replace with **default deny** (ingress and egress, allow only DNS), then add one rule per legitimate path. Example: specialists accept traffic only from the orchestrator on one port; specialists cannot reach each other.
- No public endpoints for agents or their dependencies (model endpoint, DB, blob, vault); disable public network access and reach them over private links. Single authenticated gateway is the only public entry.
- **mTLS between all agents** via a service mesh (Istio or Linkerd sidecars) so both sides prove identity and certs rotate automatically; app code stays plain HTTP. Managed-Istio gotcha: label the namespace with the revision label, the generic injection label is silently ignored.
- Baseline the communication graph (who calls whom) and alert on any new edge. Course example rule: flow logs retained 90 days, alert when an off-baseline path is seen more than 5 times.
- Layers are independent: policy, private networking, mTLS, anomaly detection; one failing still leaves others.

## 6 and 7. Tenant isolation and encryption

| Model | Security | Cost | Update effort |
|---|---|---|---|
| Per-tenant agents | maximum | low efficiency (duplicate infra) | high (N deploys) |
| Shared agents, logical isolation | high only if implemented rigorously | high efficiency | low |
| Hybrid | high where it matters | medium | medium |

- Decision rules: highly regulated data (health, finance) means per-tenant or hybrid with per-tenant storage; low sensitivity and cost-critical means shared with strict logical isolation; few high-value customers means per-tenant premium.
- Course choice: shared specialist agents, per-tenant storage for code and reports.
- **Tenant context propagation**: derive tenant id only from a verified token claim at ingress (never from request body), store in request-scoped context, pass it on every downstream call and query. Missing context = refuse.
- Enforce in the data layer too: tenant id as partition key, every read and query scoped to it, so a buggy query still cannot cross tenants.
- Boundary check at every endpoint: tenant in the request context must equal the tenant owning the requested object, else 403 plus a security log entry, even for authenticated callers.
- Per-tenant CMK in the customer's own vault: the customer can revoke and lock you out cryptographically.
- Alert on violations: one tenant with many attempts (compromise), one agent violating across many tenants (bug), sudden spikes (attack or bad deploy). Course threshold: more than 10 violations per hour. Treat as high-priority incidents.

## 8. Compliance controls

| Framework | Agent-level controls |
|---|---|
| EU data privacy | region-locked deploys, per-tenant deletion workflow, minimal data per agent, consent logs |
| SOC 2 Type II | RBAC + MFA, central logs, HA, CI/CD audit trail, eval quality gates |
| HIPAA | encryption at rest and in transit, role-based PHI access, audit logs, mTLS, backups |
| ISO 27001 | security policies, threat models, asset inventory, incident runbooks |
| EU AI Act | risk tier per AI system, transparency in outputs, human review for high-risk decisions, technical file with versions |

- **Residency**: EU tenants' data stored and processed only in EU regions; enforce with a deny policy on resource location for EU-tagged resources, not just convention. Encrypting a cross-border transfer does not make it allowed.
- **Data minimisation per agent**: orchestrator sends each agent only the fields it needs (style agent gets formatting info, architecture agent gets signatures and imports, security agent gets full code because it must). Document this in data-flow diagrams for auditors.
- **Records of processing**: log consent, which agent processed what, purpose, data categories, legal basis, retention, deletion on erasure. Keep audit logs about 7 years (2555 days) for SOC 2. Monthly automated report per tenant, agent and purpose.
- Continuous verification: compliance posture scanning against SOC 2, ISO, HIPAA baselines; quarterly access reviews where no answer defaults to deny and auto-applies; annual pen test of endpoints, network and tenant boundaries.
- AI red-teaming in CI each deploy (sensitive-data leakage across tenants, prohibited actions, task adherence) produces fresh evidence for audits, DPIAs and the AI Act file. Subject access requests have a 30-day deadline; good logs make that feasible.

## Generic / Claude equivalent

| Azure piece | Equivalent for agents built with Claude and local models on a Mac + VPS |
|---|---|
| Managed identity / Entra agent identity per agent | one service account and one scoped API key per agent (separate Anthropic workspace keys, separate DB roles, separate S3 or MinIO users) |
| Entra workload identity federation | short-lived signed tokens per agent (JWT from your own issuer, SPIFFE/SPIRE, Vault AppRole or OIDC), no static keys in containers |
| PIM just-in-time | Vault dynamic secrets with short TTL, Teleport access requests, or a human-approval step (Telegram or Slack button) that issues a time-boxed credential |
| Caller validation middleware | verify JWT signature, iss, aud, exp and allow-listed agent id in each agent's HTTP or MCP server; or mTLS client cert checks |
| Key Vault + rotation | SOPS + age in git, HashiCorp Vault or OpenBao, Infisical; dual-key rotation script on a cron |
| CMK / crypto-shred | per-tenant data keys wrapped by a master key in Vault transit or age; delete the tenant key to shred backups |
| Private endpoints, internal ingress | services bound to 127.0.0.1 or a Docker internal network; reach the VPS over WireGuard or Tailscale; only the reverse proxy is public |
| NSGs / K8s NetworkPolicy default deny | ufw or nftables default-deny, separate Docker networks per agent group, Tailscale ACLs, egress allow-list proxy (Squid, Smokescreen) so agents can only reach approved hosts such as the model API |
| Istio / Linkerd mTLS | Caddy or Traefik with client certs, Tailscale (WireGuard-encrypted node identity), or Linkerd on k3s |
| API Management gateway | one reverse proxy entry with auth (Caddy + forward auth, Authelia, Pomerium) |
| Cosmos partition key isolation | Postgres row-level security keyed on a tenant setting per session, or schema-per-tenant / DB-per-tenant for sensitive tenants |
| Azure Policy residency deny | host EU data only on an EU VPS, pin model endpoints to EU regions where offered, or keep sensitive data on local models; IaC check that rejects non-EU hosts |
| Sentinel / flow logs / KQL alerts | Loki or Grafana alerts on logs, OpenTelemetry traces, Wazuh or CrowdSec as a lightweight SIEM; alert on new agent-to-agent edges |
| Defender compliance dashboard, access reviews | periodic scripted audit (open ports, key ages, who holds which key), quarterly key and access review with default revoke |
| AI Red Teaming Agent | promptfoo red-team, garak or PyRIT runs in CI against your agent endpoints |

## Knowledge-check facts

1. Orchestrator, security agent and style agent share one identity with blob write rights. Correct: risky because any agent can alter storage the others rely on; give each agent its own identity with only the permissions it needs. Why: shared identity merges the blast radius; network placement and expiry timing are not the issue.
2. Parsing agent, normally allowed to talk only to the orchestrator, tries to reach the output-storage agent. Correct: possible lateral movement by a compromised agent; default-deny network policy blocks it and communication-graph anomaly detection alerts on it. Why: it is off-baseline, so neither "normal" nor "just add it to the allow-list" is right.
3. EU enterprise customers' source code. Correct: process only in EU regions, prohibit cross-region transfers out of the EU, enforce allowed regions with policy for all agent deployments. Why: the course treats residency as an architectural requirement here, and encryption in transit does not substitute for it.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/2-apply-zero-trust-identity-agent-networks/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/3-secure-agent-access-jit-workload-identity/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/4-design-authentication-flows-secrets-lifecycle/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/5-prevent-lateral-movement-agent-networks/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/6-implement-tenant-context-data-isolation/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/7-validate-tenant-boundaries-enforce-encryption/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/8-configure-compliance-controls/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/9-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-secure-multi-agent-systems-azure-zero-trust/10-summary/
These notes summarize Microsoft Learn content as of December 2026.
