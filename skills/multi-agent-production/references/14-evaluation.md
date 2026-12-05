# 14 · Evaluation frameworks for multi-agent systems

What this module is about: judging a multi-agent system by whether the user's whole journey succeeded, not by each agent's own score; using calibrated LLM judges for the parts metrics cannot see; building synthetic test sets with real coverage; and running regression gates plus production sampling so drift is caught, while keeping the test suite itself from going stale.

Case: the same 14-agent retail customer-service platform; each agent passes its own benchmark (search 92 percent, orders 97 percent, returns 94 percent) yet 18 percent of complex multi-step interactions end wrong, e.g. "return one item, upgrade shipping on another" yields a refund quote that ignores the shipping cost.

## 1. Component vs system evaluation (intro)

- Component level asks "did this agent do its subtask?"; system level asks "did the user get what they came for?". Green components do not imply a green journey: hand-offs, routing and combined answers fail between agents.
- Four layer targets still matter as diagnostics under the system score:

| Target | What is measured |
|---|---|
| Memory | does recall improve accuracy; amnesia and summary drift (see module 12) |
| Knowledge (RAG) | right documents retrieved: nDCG, MRR, downstream answer accuracy |
| Tools | correct results within SLA, validation accuracy, circuit-breaker trip rate |
| Prompts | stable quality across input variants: A/B with semantic diff, regression stability |

- System score says something is wrong; layer scores say where.

## 2. Multi-agent success metrics

- **Task completion rate** (primary, binary): explicit success criteria per interaction type, checked against final system state, rate = completed / total.
  - Search: at least one result, category matches, price current.
  - Order: order id exists, items verified, payment confirmed.
  - Return: authorisation id, refund amount > 0, label generated.
  - Course numbers: 82 percent overall; search 94, orders 89, multi-item modifications 67 (where coordination breaks).
  - No criteria defined for a type = error, never a silent pass.
- **Goal achievement index** (0 to 10, graded): weighted subgoals, course weights information accuracy 0 to 3 (30 percent), action correctness 0 to 4 (40 percent), customer effort 0 to 3 (30 percent). Failures clustering at 6 to 7 mean small fixes; at 1 to 2 mean capability gaps. Shift weights as the product matures (action early, effort later).
- **Journey coherence** (0 to 10): do the responses across the session form one consistent story? Example: agent 1 says damaged items can be returned, agent 2 says final sale no returns, agent 3 offers store credit. Each line defensible, the journey is broken. Score the whole transcript with a judge that also lists the contradictions (they point at the bad agent transition). Course rubric bands: 0 to 3 major contradictions, 4 to 6 minor, 7 to 9 mostly consistent, 10 fully consistent.
- **Business impact** alongside AI scores, because high completion can hide escalations:
  - Resolution rate without a human (completion 85 vs resolution 60 means "completed" tasks did not satisfy).
  - Session reopen rate (same issue back within hours = illusory completion).
  - Escalation rate, judged per type (15 percent fine for complex product choice, alarming for order status).

Course scorecard (week example):

| Metric | Actual | Target |
|---|---|---|
| Task completion | 82 percent | 90 |
| Goal achievement | 7.8 | 8.5 |
| Journey coherence | 8.2 | 9.0 |
| Resolution | 76 percent | 85 |
| Reopen | 12 percent | under 8 |
| Escalation | 14 percent | under 10 |

- By type: returns 78 complete / 70 resolved / 22 escalated; multi-item mods 67 / 58 / 28, clearly beyond current capability.
- Three-tier hierarchy: Tier 1 system health, Tier 2 by journey type, Tier 3 per agent (accuracy, latency, errors, tokens). Weekly review walks down: completion 78 overall, returns 68 drags it, refund-calculation agent at 72 vs validation agent at 88 is the fix. Prevents both polishing agents that do not move the system number and staring at the system number without a root cause.

## 3. LLM-as-judge and calibration

| Method | Measures | Multi-agent limitation |
|---|---|---|
| BLEU, ROUGE | text overlap | blind to meaning and journey coherence |
| Exact match | identical output | too brittle for language |
| LLM judge | rubric-based holistic quality | best for semantic and contextual checks |

- One judge per criterion, never one prompt for everything: factual accuracy (against catalog, order DB, policy docs as ground truth), task completion (intent vs final state), tone (no casual tone on payment failures, no defensiveness, no robotic replies to frustration), consistency (contradictions across agents, e.g. price changes between search and checkout).
- Judge prompt has four parts: rubric with explicit score bands, full context (original request, full transcript, system state after), the single criterion, a strict output format (score, 2 to 3 sentence reasoning, missing requirements). Force structured output and parse robustly.
- Known judge biases: length, position (earlier items rated higher), verbosity.
- **Calibration**: 50 to 100 interactions scored by human experts; run the judge; measure agreement. Course bar: Cohen's kappa above 0.7 = usable. Below: revise rubric, add context or switch judge model, then re-measure. Course example: kappa 0.62 because the judge rewarded "please" and "thank you"; adding "ignore politeness, only judge whether requirements were met" raised it to 0.78.
- Look at disagreement cases first, especially mid-range scores, and also compare means: a judge that is consistently 2 points low is systematically miscalibrated even if it ranks well.
- **Multi-judge consensus** for release decisions: 3 different models or 3 prompt variants, average; spread above 3 points goes to human review. If many cases disagree (course reflection: 5-point spread on 12 percent), check prompt ambiguity vs genuinely hard cases vs model-specific bias.
- Use built-in agent evaluators for generic signals (intent resolution, tool-call accuracy, task adherence, response completeness) and custom judges only for domain rules such as refund maths or return policy.
- Quality evals on normal inputs plus red-team evals on adversarial inputs (OWASP LLM Top 10: direct and indirect injection, system-prompt extraction, jailbreak, cross-tenant leakage, token-exhaustion DoS) every pipeline run; the per-category pass rates double as compliance evidence.

## 4. Synthetic test datasets

| Source | Plus | Minus |
|---|---|---|
| Production samples | real behaviour | PII, cannot target edge cases |
| Hand-written cases | full control, no PII | slow, thin coverage |
| LLM-generated synthetic | scalable, systematic, privacy-safe | must be validated |

- Scenario taxonomy in four levels: category (search, order, modify, return, account, shipping), complexity (single item, multi-item, cross-category, constrained), persona (first-time, repeat, premium, international), adversarial condition (vague, contradictory, impatient, policy edge case).
- Course target: 20 scenarios x 5 complexity variants x 2 personas x 2 adversarial conditions = 400 cases (the level list shows 4 complexity examples but the math uses 5).
- Example ladder for search: "chocolate truffles" (baseline), "sugar-free dark under 20" (multi-attribute), "something sweet for a gift" (vague), "cheap luxury chocolates" (contradictory); each run as regular and premium persona to test service differentiation.
- Generation prompt specifies scenario, persona, adversarial condition and asks for opening message, 2 to 3 follow-ups, expected behaviour, ground-truth resolution and evaluation criteria as JSON. Use higher temperature (course 0.8) so 10 runs give 10 different phrasings.
- Ground truth in three forms: binary state checks (authorisation created, refund correct, label issued), rubric breakdowns matching the goal index (3/4/3 points with named criteria), and "must include" lists instead of exact strings (auth number, amount, timeline, shipping instructions).
- Parameterised factories cover boundaries: 3 items x 3 damage types x order ages 5, 15, 35 days around a 30-day window = 27 cases, with should_complete derived from the rule.

## 5. Regression pipelines, drift and stale suites

| Change | Code changed? | Impact | Caught by |
|---|---|---|---|
| Code deploy | yes | possibly high | CI tests + eval |
| Model update | no | medium to high | regression eval |
| Prompt edit | yes (text) | medium | regression eval |
| Gradual drift | no | small daily, cumulative | production sampling |

- Suite = full synthetic set (course 400) + 20 to 30 canary cases that must always pass + historical failure probes (every fixed bug becomes a permanent test; course: refund miscalc on multi-item edits, contradictory currency conversion, gift message leaking PII into logs).
- Order: canaries first (about 5 min), stop on failure; then full set (about 45 min) with probes in parallel.
- Gold baseline = scores of the current known-good production version (course v2.3.1: 82 percent completion, 7.8 goal, 8.2 coherence, 76 resolution).
- Course block thresholds: completion may drop at most 2 points, goal index 0.3, coherence 0.5, and no single interaction type more than 5 points. Per-type checks matter because an overall pass can hide a collapsed category. Set thresholds from run-to-run noise (noise of +/-1 percent means a 2 percent gate).
- CI gate: build, then eval job writes a report artifact and exits non-zero on regression, deploy job depends on it.
- Production drift: score a 1 percent random sample of live traffic with the same judges, 7-day rolling average, alert when it falls below baseline minus tolerance. Course story: completion slid 82 to 77 over 10 days with no deploy; root cause a new rate limit on the catalog API causing timeouts.
- **Stale suites**: a passing suite only proves what it covers. Review at least quarterly and on triggers (catalog changes, policy changes, agents added or removed, routing changes). Course Q1 review: 23 cases fixed, 12 for discontinued products, 8 for a 30 to 45 day return-window change, 3 that still routed to a deleted agent. Stale ground truth causes false failures; missing coverage causes false confidence.

## Generic / Claude equivalent

| Azure piece | Use instead (Claude + local + EU VPS) |
|---|---|
| Foundry evaluation SDK, evaluate() batch runs | promptfoo (YAML test suites, model-graded asserts, CI friendly), DeepEval (pytest style), Ragas for RAG layer metrics |
| Built-in agent evaluators (intent, tool-call accuracy, task adherence) | DeepEval agent and tool-correctness metrics, promptfoo tool-call asserts, or your own checks on the Claude tool_use blocks |
| GPT-4o judge, multi-judge with GPT-4o + mini + Claude | Claude Sonnet as main judge, Claude Haiku as cheap second judge, a local Qwen or Llama via Ollama as third independent judge |
| Judge score storage and dashboards | Langfuse (self-hosted) scores and datasets, or a Postgres table plus Grafana |
| Human calibration labels | Langfuse annotation queues or Argilla (self-hosted); compute Cohen's kappa with scikit-learn |
| Synthetic data generation | Claude with forced JSON tool output from a taxonomy file; Ragas or DeepEval synthesizers for RAG questions |
| AI Red Teaming Agent | promptfoo redteam, garak or PyRIT in CI |
| GitHub Actions deploy gate | same pattern in GitHub Actions or Gitea/Forgejo Actions on the VPS; promptfoo exits non-zero on failed thresholds |
| Production sampling to time-series DB | sample 1 percent of Langfuse traces, score with the same judges in a nightly job, store in Postgres or Prometheus, alert from Grafana |

Pseudo-sketch, own wording: `if canaries fail: block; run full + probes; for m in metrics and per_type: if baseline[m] - now[m] > gate[m]: block`. Use prompt caching on the fixed judge rubric to make large eval runs cheap, and the Batch API for non-urgent nightly scoring.

## Knowledge-check facts

1. Returns agent 9.2 and order agent 9.1 on their own coherence, yet 35 percent of combined return-plus-upgrade journeys feel contradictory. Correct: journey coherence across the whole interaction is not being measured. Why: latency does not create contradictions, and per-step task completion is exactly the component view that already looks green.
2. Judge on 50 human-labelled cases averages 6.1 vs humans 8, correlation 0.41. Correct: the judge is misaligned; study the biggest disagreements, clarify mid-range rubric bands, recalibrate on the labelled set. Why: 0.41 is well under the course bar (kappa above 0.7) and a systematic 2-point offset is not acceptable; blaming the humans without evidence just discards the ground truth.
3. Regression suite passes, but it is six months old and the catalog gained 3,000 SKUs and a whole new category. Correct: the suite has no coverage for the new category, so the pass says nothing about it; review and extend the synthetic set (quarterly and on catalog changes). Why: a pass only validates covered scenarios, and assuming retrieval generalises is the false confidence the course warns about.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-design-evaluation-frameworks-multi-agent-azure/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-evaluation-frameworks-multi-agent-azure/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-evaluation-frameworks-multi-agent-azure/2-define-multi-agent-success-metrics/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-evaluation-frameworks-multi-agent-azure/3-implement-model-judge-multi-agent-evaluation/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-evaluation-frameworks-multi-agent-azure/4-design-synthetic-test-datasets-multi-agent/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-evaluation-frameworks-multi-agent-azure/5-build-regression-test-agent-drift/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-evaluation-frameworks-multi-agent-azure/6-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-evaluation-frameworks-multi-agent-azure/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
