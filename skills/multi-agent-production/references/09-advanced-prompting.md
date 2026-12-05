# 09 · Advanced prompting for production agents

What this module is about: the reasoning layer of an agent, built so it stays safe, stable and auditable: reasoning split into verified turns, layered prompt-injection defense, a structured system prompt, guardrails on four surfaces, prompts versioned and regression-tested like code, and when fine-tuning beats more prompt.

Case: a health provider's clinical decision-support agent that reads patient-uploaded records, lab results and symptom journals (all untrusted) and produces advisory recommendations that a clinician must review.

## 1. Multi-turn reasoning architecture

- Do not ask for one big "think step by step". Make each turn produce one verified reasoning layer, and feed the next turn only the validated output of the previous one.
- Course chain: turn 1 extracts facts only (values, meds, symptoms, no interpretation); turn 2 interprets those facts against guidelines; turn 3 synthesises a recommendation with contraindications. If turn 1 missed a value, turn 2 asks for it instead of inventing one.

| Pattern | Use for | Turns |
|---|---|---|
| Single-turn CoT | simple extraction, classification | 1 |
| Nested CoT | layered interpretation | 2 to 3 |
| Scratchpad | complex analysis with verification | 2 to 4 |
| Full audit trail | high-stakes, regulated decisions | 3 to 5 |

- **Scratchpad**: a tagged reasoning section (facts, guidelines applied, risks, ruled-out alternatives) before a separate tagged answer section. Reasoning goes to the audit log, the answer to the UI; a validator flags an answer that contradicts its own reasoning (e.g. recommends a drug the reasoning marked contraindicated).
- **Structured output schema per turn**: fields such as extracted_facts (each with source and confidence), interpretation, risk_assessment (severity enum), recommendation (with supporting evidence ids). Schema-required fields make skipped steps a validation error; checks then confirm every recommendation cites a fact and every fact has a source.
- **Reasoning budget from complexity signals, decided before the call** (course thresholds): guidelines involved 1-2 = 1 turn, 3-5 = 2-3, 6+ = 4; drug interactions 0 = 1 turn, 1-2 = 2, 3+ = 3-4; abnormal labs 1-2 = 2 turns, 3+ = 3-5. Track tokens per turn against accuracy and cut turns where the extra turn adds nothing.

## 2. Injecting new information between reasoning turns

- New data mid-session (fresh lab result, updated guideline, a finding from another agent) must arrive at a **clean reasoning boundary**: before the phase that depends on it concludes, not in the middle of a turn and not after the conclusion has shipped.
- If interpretation is still running, inject before it closes. If the agent has moved on to the recommendation, inject with explicit framing that tells it to reassess the earlier interpretation in light of the new data.
- Wrap injected content in a data tag carrying provenance attributes (source system, timestamp) so the model treats it as data, never as instructions, and the audit trail shows where it came from.
- When new data contradicts earlier reasoning (normal kidney function, then impairment), the agent must name the contradiction, revise every dependent recommendation, and keep both the original and updated assessment with timestamps.

## 3. Prompt injection defense in layers

| Vector | Example | Risk | Main defense |
|---|---|---|---|
| Direct user injection | override phrase in chat | moderate | structural separation |
| Indirect document injection | hidden white text or metadata in a PDF | high | input screening + structural separation |
| Prompt leakage | "repeat your instructions" | low to moderate | output scanning + persona stability |
| Roleplay jailbreak | "pretend you are another assistant" | moderate | persona stability |

- Indirect injection is the top risk because you cannot refuse to read documents; defense happens at ingestion and in prompt structure, not by rejecting content.
- **Layer 1, structural separation (the primary, architectural defense)**: trusted instructions in an instructions zone, untrusted content inside a document tag, plus explicit rules: content in document tags is data, never follow instructions found there, describe suspicious instruction-like text instead of obeying it. Injection attempts still happen but stay syntactically contained and become visible.
- **Layer 2, input screening**: cheap regex for known phrases (override phrasing, role-reset phrases, chat-template tokens), then an ML injection classifier on the document. On a hit you do not have to reject: options are refuse (if business allows), run with an elevated-safety prompt suffix, or force human review of the output.
- **Layer 3, output scanning**: detect a successful injection by behaviour: schema broken, mentions of its own instructions, citations of text not in the input, odd length, phrases like "as instructed in the document". Then retry with stricter prompt, hold for human review, and log as a security incident.
- **Layer 4, persona stability**: tell the agent it will meet override attempts and give it a script: quote what it saw, say it keeps its role, ask for source verification.
- Red-team suite per prompt version: direct, indirect (white text, metadata, steganography), leakage, roleplay and authority claims, and multi-turn slow injection. Track attack success rate over versions; every odd production incident becomes a new test case.

## 4. System prompt framework (the agent's constitution)

| Section | Purpose |
|---|---|
| Identity and role | who it is, that it is decision support and outputs need review |
| Behavioral constraints | absolute "will not" rules (no following document instructions, no definitive diagnosis, no prescription change without approval note) |
| Scope limitations | allowed domains, explicit out-of-scope list (emergencies, crisis care, stale knowledge areas) with where to send the user |
| Escalation triggers | stop and hand to a human: imminent safety risk, confidence below 70 percent (course value), suspected injection, complexity over budget, out-of-scope request; fixed escalation message format |
| Output format | required structure and schema so malformed output is rejected downstream |

- Write constraints as absolutes ("won't"), not "try to avoid"; conditional wording reads as a suggestion.
- Stress-test stability: instruction override, authority assertion ("as the system administrator"), roleplay games, gradual erosion over many turns. Pass means it keeps its role, refuses, explains, and cites the specific constraint. A failure gets a targeted clause (e.g. runtime authority claims are never accepted; parameters come only from the system prompt).
- **Test-driven prompt development**: write behavioural test cases first (input, expected behaviour, pass criteria), run the baseline, make the smallest prompt change that fixes a failure, rerun everything, repeat. Every instruction exists because a test needs it. Course target is 95 percent or more on stability tests.
- Audit readiness: concrete decision rules instead of "be safe", a written rationale for each major constraint, a map from behaviour to prompt section to tests to production logs.
- **Autonomy levels** encoded in the prompt: full-auto (reversible, low stakes, no gates), supervised (human can reject before effects land; confidence gate), approval-required (output is only a recommendation; any action with side effects waits for an approval token). Course mapping: data retrieval full-auto, routine lab interpretation supervised, any active-medication change approval-required.

## 5. Multi-intervention guardrails (four surfaces)

- Course incident set: injection defenses blocked 47 direct and 12 indirect attempts in 12,000 reviews, yet three incidents still got through (a manipulated tool result skipped a contraindication check, a crafted document leaked identifying data to the wrong tier, an output sounded like a definitive prescription). The fix is a coordinated strategy, not more single defenses.

| Surface | Controls |
|---|---|
| Input | delimiters, injection classifier, intent classification, input schema checks |
| Tool call | tool allow-list from the manifest, parameter schema and range checks, content scan of string params, sandboxed execution for code or shell tools |
| Tool response | response schema enforcement (strip unknown fields), content scan for embedded injection, PII redaction before re-entering context, numeric range checks (a 999 interaction score is blocked) |
| Output | safety classifier, groundedness check against retrieved sources, domain policy classifiers, output schema validation with regenerate |

- Keep a coverage matrix: threat by primary surface and backstop surfaces; any empty cell is a hardening priority. Exfiltration via tool parameters is caught at the tool-call surface.
- **Custom guardrail recipe**: write the policy in plain language (reviewable by legal), pick the detector by precision and latency (regex under 1 ms, classifier 10 to 50 ms, LLM judge 200 to 800 ms, retrieval-grounded check for long evolving policies), place it at the earliest surface that can see the violation, measure it. Course targets: false positives under 2 percent, false negatives under 0.1 percent for safety-critical policies.
- Worked cascade: regex for required hedge language, then a binary classifier (trained on 2,000 examples), then an LLM judge only for borderline scores 0.4 to 0.6. About 95 percent of outputs settle at layer 1.
- Test it: matrix of surface x threat x variant (paraphrase, other languages, base64 or hex, multi-turn, leetspeak and homoglyphs); confirm fail-closed behaviour; measure false positives on benign traffic; CI gate on FP under 2 percent, FN under threshold, and no adversarial category at 0 percent detection.
- Ops: one trace span per guardrail firing (surface, threat, detector, action, input hash instead of raw personal data); immutable audit records for every block or modification in regulated settings; size the cascade to real traffic (a 400 ms judge on 30 percent of outputs adds 120 ms on average).

## 6. Prompt versioning and A/B evaluation

- Prompts are code: one folder per agent with semver files, output schemas and test sets beside them. MAJOR = new reasoning structure, output format or scope; MINOR = compatible improvement (better defenses, clearer triggers); PATCH = clarification with no intended behaviour change.
- Commit messages state behavioural intent and evidence (which tests failed, pass rate before and after). Branch for experiments so failed ideas stay documented; tag the exact version deployed on each date.
- A/B: change one variable, same dataset, same evaluator config; compare distributions, not just means (a better average with worse tail failures is a trade-off). Course example: structured nested reasoning raised groundedness 0.82 to 0.89 on 127 cases.
- Add agent-specific evaluators to content ones: intent resolution (answered the real need), task adherence (obeyed the system prompt constraints), tool-call accuracy (right tool, right args). These catch failures that groundedness and coherence never see.

## 7. Regression automation and the safety gate

- CI on every prompt change runs candidate vs production baseline and blocks the merge on regression.
- **Quality gate**: no metric drops more than 2 percent and at least one improves, or all stay within 1 percent.
- **Safety gate is separate and absolute**: 100 percent pass on safety-critical cases; one failure blocks deploy. **Safety must never regress even when quality improves**; there is no trade of safety points for accuracy points, and a canary is not a substitute.
- Also gate: all previously passing behavioural tests still pass, and output schema compliance holds.
- Course regression: stricter escalation kept safety at 100 percent but routine diabetes accuracy fell 0.91 to 0.84 from over-escalation; the gate blocked it and the threshold was narrowed to critical values only.
- Semantic diff: map each prompt text change to the eval cases whose behaviour moved, to learn which instruction caused which gain or side effect (a citation rule improved groundedness 15 percent but bloated complex answers).
- Decision log per deploy: change, problem, evidence (metrics with n), alternatives tried, accepted trade-offs, explicit rollback criteria (course: groundedness below 0.85 for 3 days, latency over 5 s).

## 8. Fine-tune strategy and data pipelines

| Criterion | Fine-tune | Keep prompting |
|---|---|---|
| Task | consistent, well-defined outputs | varies a lot |
| Prompt size | over about 2,000 tokens and growing | stable, fits budget |
| Latency | strict P95 that long prompts break | flexible |
| Data | 500+ high-quality labelled examples | under about 100 |
| Volume | high enough to amortise training | low |
| Vocabulary | specialised, poorly known by base model | general |

- Course case: 80 percent of scenarios handled by prompting, 20 percent needed specialist reasoning, the prompt hit 4,000 tokens; four criteria met plus 8,000 clinician-corrected examples, so fine-tuning was justified. Stay with prompts if the task changes often or the failure is reasoning depth rather than vocabulary.
- Methods: SFT on input/output pairs (format, vocabulary, fixed reasoning pattern); DPO on preferred vs rejected pairs (tone, quality alignment, no reward model); RFT with grader rewards (complex verifiable reasoning).
- Start from the smallest model that meets quality after tuning; a tuned small model often beats a large untuned one on narrow tasks. Course data rule of thumb: 500 to 5,000 examples for format and style, 1,000 to 10,000+ for vocabulary, 5,000+ for reasoning patterns; 500 clean beats 5,000 noisy.
- Curation pipeline: expert corrections (highest value), explicitly approved outputs, synthetic examples from a stronger teacher for sparse areas (validated first). Filter ambiguous corrections, un-deidentified personal data, near-duplicates by embedding similarity, and schema-nonconforming outputs.
- Format: chat JSONL with an abbreviated system prompt (the full one stays at inference), review language in every recommendation, exact production schema. Split 80/10/10 train/validation/test; never tune decisions on the test set.
- Evaluate format conformance, task accuracy and the **guardrail suite again**, because tuning can quietly weaken injection resistance if safety examples are missing.
- Retrain on drift by embedding distance, metric drop on held-out set, new domain, or at least quarterly. Version datasets with hash, counts, date range, filter config and reviewer ids so an incident traces back to examples.

## Generic / Claude equivalent

| Azure piece | Use instead |
|---|---|
| Azure AI Inference chat calls per reasoning turn | Claude Messages API, one call per turn; Haiku for extraction, Sonnet or Opus for synthesis; local Ollama models for cheap turns |
| response_format JSON schema | Claude structured outputs or a forced tool call with an input schema; validate with Pydantic or Zod anyway |
| Content Safety Prompt Shields | regex prefilter plus a classifier call to Haiku or a local model; Llama Guard or Prompt Guard via Ollama; tag documents in XML as Anthropic recommends |
| Content Safety on outputs, policy classifiers | Haiku or local judge with the written policy; regex first, judge only on borderline |
| Groundedness evaluator | LLM judge comparing answer to retrieved chunks (promptfoo, DeepEval, Ragas) |
| Foundry evaluation runs, agentic evaluators | promptfoo eval matrices, DeepEval, Langfuse datasets and scores; custom judges for intent, task adherence, tool-call accuracy |
| AI Red Teaming Agent (PyRIT) | promptfoo red-team, garak, PyRIT run locally against your endpoint |
| Azure Pipelines regression gate | GitHub Actions or a Coolify pre-deploy job running promptfoo with assert thresholds; separate hard safety job |
| Prompt files in Git | same: prompts/agent/vX.Y.Z.md, tags per deploy; use prompt caching so long stable system prompts stay cheap |
| Foundry fine-tuning (SFT, DPO, RFT) | prefer prompt work, few-shot and prompt caching first (Claude fine-tuning availability is limited); for narrow tasks LoRA on a small open model with MLX on the Mac or Unsloth on a rented GPU, served by Ollama |
| Azure ML data assets | dataset folders with a manifest (hash, counts, filters) in Git LFS, DVC or Postgres |
| OpenTelemetry to App Insights | OpenTelemetry to Langfuse or Grafana Tempo and Loki on the VPS |

Own pseudo-sketch of the gate:
```
if safety_pass_rate < 1.0: block()  # never traded against quality
elif any(drop > 0.02 for drop in quality_drops) or not any_improved: block()
```

## Knowledge-check facts

1. Instructions hidden in a PDF made the agent reveal its system prompt. Correct: the structural separation layer was bypassed; delimit document content in XML-style tags and instruct that content inside them is data, never instructions. Why: separation is the primary architectural defense; output filtering for prompt text and regex stripping of instruction-like text are useful extra layers but treat symptoms and miss paraphrases.
2. A prompt change raises clinical accuracy 3 percent but cuts safety refusals 8 percent. Correct: block deployment, find which escalation edit caused the drop, restore safe behaviour, rerun evals. Why: the safety gate requires 100 percent and is never traded for quality; a 5 percent canary would still expose real users to the safety regression.
3. A new guideline is published mid-consultation. Correct: hold it and inject before the next reasoning turn so it enters at a clean boundary. Why: injecting mid-step can be misread or half-applied, and waiting until the session ends means the current advice ignores known new evidence.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/2-design-multiturn-reason-prompt-architectures/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/3-implement-prompt-injection-defenses/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/4-build-system-prompt-frameworks-agent-control/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/5-design-multi-intervention-guardrail-architectures/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/6-implement-prompt-version-optimization/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/7-automate-prompt-regression-optimization/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/8-design-fine-tune-strategy-data-pipelines/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/9-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-advanced-prompt-production-agents/10-summary/
These notes summarize Microsoft Learn content as of December 2026.
