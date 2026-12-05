# Responsible AI governance for multi-agent systems

What this module covers: keeping a chain of cooperating agents fair, explainable, private and auditable once it runs at scale for many teams and customer tenants.

Running example in the course: an 8-agent code review pipeline (preprocess, quality, security, architecture...) serving 20+ teams and several enterprise tenants.

## 1. Why multi-agent governance is different (intro)

- Bias compounds: each agent consumes the previous agent's *processed* output, so a small framing skew upstream gets amplified downstream.
- Transparency fragments: one recommendation can have five authors.
- Privacy exposure multiplies: every stage, log and trace is another place sensitive data can leak.
- Four pillars to build: fairness monitoring, transparency, privacy, accountability.

## 2. Fairness and bias monitoring

| Issue | Single agent | Agent chain |
|---|---|---|
| Input bias | caught at the input | amplified stage by stage |
| Framing bias | one judgment | inherited by every downstream agent |
| Output disparity | traceable to one model | needs multi-stage analysis |

Failure mode to remember: the preprocessor describes the same change as "experimental" for a junior and "innovative" for a senior; later agents scrutinise the first more harshly; the final output looks like it is about the code, but the bias was injected at step one. Looking only at the last agent shows nothing.

**Three fairness metrics (with course thresholds)**
- Consistency: keep a probe set of ~50 typical samples, resubmit monthly with different author metadata; pass when rating variance stays within 5%.
- False positive rate parity: segment alerts by language, framework, architecture; fail when one segment's FP rate is more than 10 percentage points above another.
- Recommendation balance: the mix of recommended architectures should track the mix actually submitted, not a house favourite.

**Three production detectors**
- Counterfactual disparity test (weekly): take ~20 recent real submissions, run each twice, once with author context and once stripped. Compare output vectors (quality, security, complexity) with cosine similarity; below 0.95 means flag for human review.
- Distribution monitoring (weekly): compare per-team score distributions with a two-sample Kolmogorov-Smirnov test; p < 0.05 means a team is treated differently; the alert should name which agent's outputs diverge.
- Adversarial probe pairs (monthly): ~100 functionally equivalent pairs that differ only in style, naming or framework (e.g. same auth logic in Flask and Express). Expect equal security ratings and close quality scores.

**Tracing the source**
- Structured provenance: every agent attaches input hash, decisions taken, patterns extracted with confidence, guidelines consulted, and which code regions drove its rating.
- Read provenance backwards: same patterns but different weights means bias is inside that agent; different patterns extracted from identical input means it came from upstream.
- Replay analysis: in a sandbox, inject the same input at each step in turn (skip the preprocessor, then the next agent...) and find the first step where the disparity appears.

**Mitigation at three points**
- Source: scrub prompts of person-centric phrasing; describe only what the artifact does.
- Architecture: blind processing; judging agents never see identity, history or team; the orchestrator re-attaches identity only after judgment, for routing notifications.
- Monitoring correction: a flagged disparity auto-routes to a human with both versions; the human's choice becomes training or eval data.

## 3. Transparency and explainability

- Attribution record per finding: agent id plus version, role, sub-task, confidence. Lets you attribute false positives to a specific agent and route developer feedback ("not applicable") only to the agent that produced it.
- Verifiable reasoning trace per finding: input region analysed, rule or pattern matched, concrete evidence, step from evidence to conclusion, external reference (e.g. OWASP category, CWE id), how confidence was derived. "The model saw something unusual" is not an explanation; a checkable citation is.
- Aggregation rules for the orchestrator:
  1. group findings by location (file and line range), not by agent;
  2. keep each agent's attribution inside the group;
  3. call out convergence when independent agents flag the same area (raises confidence);
  4. surface disagreements instead of hiding them.
- Two audiences, two views:
  - Developer view: issue, location, fix, high/medium/low badge, collapsible "why it matters", plus a review-level confidence line (e.g. how many findings were confirmed by more than one agent).
  - Audit view: every agent's input and output, matches, evidence, references, confidence factors, stage timestamps.
- Log for regulators: full trace, the aggregated explanation shown, developer response (accepted, rejected, modified), timestamp, agent and model version, any human override. Retention set per contract (course example: 7 years for financial services).

## 4. Privacy in multi-agent workflows

| Concern | Single agent | Agent chain |
|---|---|---|
| PII exposure points | one call | every stage, trace and log |
| Minimisation | one input scope | different needs per agent |
| Consent | one purpose | several processing purposes |

- Source code is full of PII people forget: commit emails, names and handles in comments, hard-coded keys, real customer rows in test fixtures, usernames in paths, connection strings.
- Detect before the first agent: run PII detection (patterns for structured data, an NER model for names) plus a high-entropy check for secrets (course uses Shannon entropy above ~4.5 on 32+ char tokens).
- Contextual redaction, not blanket deletion:
  - commit author email: keep for the review purpose but mark it "never use for training";
  - secrets: replace with a placeholder and raise a security alert that a credential was committed;
  - person names: redact contact names ("ask X") to a role placeholder, keep eponymous technical terms (a named algorithm).
- Data minimisation per agent: write a data map of the minimum fields each agent needs; the orchestrator filters payloads to that map, so even a compromised agent never receives out-of-scope data. Side benefit: fewer tokens, lower cost.
- Consent and purpose limitation: the contract defines the purpose (code review). Training, benchmarking or cross-customer pattern mining need separate, explicit consent. Turn off provider-side training on tenant data, log a purpose label on every processing step, and store per tenant: allowed purposes, forbidden purposes, post-termination retention (course example: 90 days), residency region. The orchestrator enforces it.
- Residency: every component (model endpoint, vector store, search index, blob, logs) in the contracted region; private networking, no global endpoints, geo-replication off. Keep a region-labelled data-flow diagram as a compliance artifact. Separate deployments, ideally separate accounts or subscriptions, per compliance boundary (EU vs US gov).

## 5. Audit and accountability

- Log every decision point with one correlation id per submission:
  - intake: time, input hash, tenant;
  - each agent: id and version, input or input hash, timing, trace, output with confidence, duration, tokens;
  - orchestrator: which agents ran in what order, how outputs were merged, conflicts and how they were resolved, human-review triggers, final result.
- Standard schema fields: timestamp, correlation_id, tenant_id, agent_id, action_type, input_hash (SHA-256), output, model_version, prompt_version. Model plus prompt version are what make "did the prompt change cause this?" answerable.
- Immutability is what gives logs evidential value. The queryable store holds the logs (course: 7 years financial, 3 years other enterprise). Where regulation requires WORM (SEC 17a-4(f), FINRA 4511 cited), continuously export to object storage under a *locked* time-based retention policy, so nothing can be edited or deleted until expiry.
- Responsibility matrix:
  - Product team: accuracy SLA (course: 95% precision for security findings), fairness thresholds, uptime, fixes.
  - Responsible AI officer or committee: monthly fairness review, approve high-risk changes, lead incident reviews, ensure artifacts are complete.
  - Customer: decides to accept or reject findings, does the remediation, reports bad findings.
  - Publish this in a Transparency Note: what the system does, what it does not do (it advises, humans decide), intended use, who owns which outcome.
- Standard compliance queries, run monthly: adoption rate per finding type; per-team score mean and stdev (require a minimum sample, course uses more than 10); version timeline (first and last use per model and prompt version).
- Close the loop:
  - monthly review with product, the RAI officer and customer success;
  - adoption under 60% for a finding type means a trust problem: investigate false positives vs unclear explanations;
  - a team scoring ~15 points lower on similar complexity opens a bias investigation (often the real cause is a framework that team uses);
  - fix flow: dev fix, replay on the historical biased cases, staging fairness tests, prod with monitoring, next month's audit confirms.

## Generic / Claude equivalent

| Azure piece in the course | Framework-agnostic / Claude-and-local equivalent |
|---|---|
| Azure AI Evaluation SDK (probes, metrics) | Own pytest eval harness, promptfoo, DeepEval or Inspect; scipy `ks_2samp`, cosine similarity in numpy |
| Azure AI Language PII detection | Microsoft Presidio (OSS) or spaCy NER plus regex; detect-secrets, gitleaks or TruffleHog for keys; a local Ollama model as a second-pass classifier |
| Azure AI Content Safety | Claude's own refusals plus a guard model (Llama Guard via Ollama) or a moderation step in the pipeline |
| Azure Monitor Log Analytics + KQL | Langfuse or Arize Phoenix traces over OpenTelemetry; Postgres `agent_audit` table queried with SQL; ClickHouse when volume grows |
| Export to Blob with locked retention (WORM) | S3 Object Lock in compliance mode, or MinIO with object locking on the VPS; optionally a hash chain (each row stores the previous row's hash) in Postgres |
| Foundry "no training on customer data", CMK, private network | Anthropic API (commercial terms, no training on API data by default), zero-data-retention where needed; local models via Ollama for data that must not leave the box |
| Regional deployment / data residency | Pin the provider region or endpoint (e.g. Claude via an EU cloud region on Bedrock or Vertex); EU-hosted VPS for storage, logs and vectors; local models for strict cases |
| Per-agent data map enforced by orchestrator | Pydantic schema per agent; the orchestrator builds each agent's prompt only from allowed fields; separate tool permissions per sub-agent |
| Correlation ids, agent and prompt versions | OpenTelemetry trace id as correlation id; store the model id string (e.g. a pinned `claude-*` id) and a prompt file hash on every span |
| Transparency Note | A short markdown "system card" in the repo and on the customer docs page |

Minimal pattern (own pseudo-code): `out = agent(redact(filter(payload, DATA_MAP[agent])))`, then `audit.write(corr_id, agent.id, agent.ver, sha256(in), out, model_id, prompt_hash)`.

## Knowledge-check facts

1. Junior-tagged submissions get 23% more security findings than equivalent senior code; how do you find the agent responsible? Answer: replay the same submission starting at each pipeline step with junior vs senior metadata and find where the gap first appears. Why: only controlled replay localises the source; stripping metadata or retraining hides or guesses rather than diagnoses.
2. A developer asks which agent recommended a schema redesign and on what evidence. Answer: a structured attribution report with the source agent id, the specific evidence (rule or pattern matched), confidence, and a link to the relevant guideline. Why: raw conversation dumps or a global confidence plus temperature are not verifiable per-finding explanations.
3. Using customer-submitted code to fine-tune future models under EU privacy law. Answer: get separate, specific consent from the enterprise customer. Why: training is a new purpose beyond the contracted review; removing names is not enough, and the code still contains personal data.
4. A financial customer cites SEC 17a-4(f) and needs WORM audit storage. Answer: export logs to object storage with a locked time-based retention policy. Why: longer workspace retention or geo-redundancy does not prevent modification or deletion; a locked immutability policy does.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-scale-responsible-ai-governance-multi-agent/ , https://learn.microsoft.com/en-us/training/modules/aaai-scale-responsible-ai-governance-multi-agent/1-introduction/ , https://learn.microsoft.com/en-us/training/modules/aaai-scale-responsible-ai-governance-multi-agent/2-design-fairness-bias-monitor/ , https://learn.microsoft.com/en-us/training/modules/aaai-scale-responsible-ai-governance-multi-agent/3-implement-transparency-explainability/ , https://learn.microsoft.com/en-us/training/modules/aaai-scale-responsible-ai-governance-multi-agent/4-configure-privacy-protection-multi-agent-workflows/ , https://learn.microsoft.com/en-us/training/modules/aaai-scale-responsible-ai-governance-multi-agent/5-establish-audit-accountability-frameworks/ , https://learn.microsoft.com/en-us/training/modules/aaai-scale-responsible-ai-governance-multi-agent/6-knowledge-check/ , https://learn.microsoft.com/en-us/training/modules/aaai-scale-responsible-ai-governance-multi-agent/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
