# Module: Select, deploy, and evaluate Microsoft Foundry models

Module `model-catalog-evaluate`, 8 units (intro, explore catalog, benchmarks, deploy, evaluate, exercise, knowledge check, summary). Scenario: a retail support chatbot that must be accurate, on tone and safe. Extends the catalog basics in `01-generative-ai-and-agents.md` with the numbers you actually compare and the evaluation tooling.

## Catalog

- About 1,900 models (Microsoft, OpenAI, Anthropic, Meta, Mistral, Cohere, Hugging Face and more).
- Two billing groups: **sold directly by Azure** (billed on your subscription, includes Azure OpenAI) and **partners and community** (own licence and price, often an Azure Marketplace subscription with terms to accept on deploy).
- Filters: collection, capabilities (reasoning, tool calling, multimodal), source, inference task, fine tuning method, industry.
- Model types to recognise: LLMs (deep reasoning, more compute), SLMs such as Phi (cheap, fast, can run at the edge), chat completion vs reasoning models, embeddings (semantic search and RAG), image, video, image analysis, text to speech, speech to text, and regional or domain models that can beat general ones in their niche.

## Benchmarks, by family

Open the **Model leaderboard** for rankings, or a model card's **Benchmarks** tab for one model.

| Family | What it reports | Read it as |
|---|---|---|
| Quality | Quality index = mean accuracy over datasets such as Arena-Hard, BIG-Bench Hard, GPQA, HumanEval+ and MBPP+, MATH, MMLU-Pro, IFEval. Normalised 0 to 1 | Higher is better |
| Safety | HarmBench attack success rate (standard, contextual, copyright); ToxiGen F1 for spotting implicit hate; WMDP knowledge of bio, cyber, chem hazards | ASR lower is safer; ToxiGen F1 higher is better; WMDP higher means more dangerous knowledge |
| Cost | Price per 1M input tokens, per 1M output tokens, and an estimated blend at 3 input : 1 output | Lower is cheaper |
| Performance | Latency mean, P50, P90, P95, P99, time to first token; generated tokens per second, total tokens per second, time between tokens | Leaderboard uses mean TTFT (lower better) and GTPS (higher better) |

Tools on top: **scenario leaderboards** (reasoning, coding, math, QA, groundedness; start here if your app fits one), **trade off charts** (quality vs cost, throughput or safety; top right wins), and **side by side compare** of two or three models (benchmarks, context window, languages, endpoints, function calling, structured output, vision). A slightly weaker but much cheaper or faster model is often the right call.

## Deployment types

| Type | Where data is processed | Billing | Use for |
|---|---|---|---|
| Global Standard | Any Azure region | Pay per token | Default, highest quota |
| Global Provisioned | Any region | Reserved PTUs | Predictable high throughput |
| Global Batch | Any region | About 50% cheaper | Big async jobs finished within 24 h |
| Data Zone Standard / Provisioned / Batch | Inside one data zone (US, EU, APAC) | Token / PTU / batch | Data zone compliance |
| Regional Standard / Provisioned | One region | Token / PTU | Regional residency, low volume |
| Developer | Any region | Pay per token | Evaluating fine tuned models only |

Each model lists the types it supports; prefer Global Standard in a Foundry resource when allowed. Deploy with default or custom settings; the **deployment name** is what code passes as `model`. Managed compute deployments also need a VM SKU (Azure Machine Learning quota) and instance count. After deploy you land in the playground; manage deployments under Build > Models (endpoint, keys, metrics, delete).

To call it you need three things: endpoint (project endpoint or OpenAI v1 endpoint), auth (key, or Entra ID which is recommended for production), deployment name.

## Evaluation

Why: catch quality and safety problems before users do, track regressions, prove compliance.

**Manual**: playground exploration (side by side with synced prompts), structured review of a test set scored 1 to 5 on relevance, informativeness, engagement, accuracy and safety, and user studies. Captures tone and brand fit that metrics miss.

**AI assisted metrics** (a GPT model acts as judge):
- Quality: **groundedness** (answer based on supplied context, not invented; Groundedness Pro gives a yes or no verdict), **relevance** (addresses the question), **coherence** (logical flow), **fluency** (language correctness).
- Risk and safety: self harm, hateful and unfair, violent, sexual, protected material, indirect attack (jailbreak). Reported as **defect rate**: share of responses above a severity threshold (normally Medium); for protected material and indirect attack it is true instances over total, times 100.

**NLP metrics** (math only, need ground truth): F1 (word overlap, precision and recall balance), BLEU (n gram overlap, translation), METEOR (BLEU plus synonyms and stemming), ROUGE (recall focused, summaries), GLEU (sentence level BLEU). Good when there is one right answer, weak for open ended generation.

**Evaluation runs** in the portal: target a model, an agent, or a dataset of pre generated outputs. Inputs come from an uploaded CSV or JSONL, an existing dataset, or a synthetic dataset generated from a topic prompt. Map fields, pick metrics, set the system prompt, run async, then review aggregate and per row scores. The **evaluator library** lists Microsoft and custom evaluators with their prompts, severity definitions and versions.

## Acting on results

- Low quality: prompt engineering, try another model, add RAG, fine tune (rising cost and effort in that order). See `18-optimize-model-performance.md`.
- Safety issues: content filters and guardrails, safety lines in the system message, validate output before showing it.
- Set a baseline early and rerun the same evaluation after every change.

Sources: https://learn.microsoft.com/en-us/training/modules/model-catalog-evaluate/ (units 1-introduction, 2-explore-model-catalog, 3-select-models-benchmarks, 4-deploy-models, 5-evaluate-performance, 6-exercise)
These notes summarize Microsoft Learn content as of December 2026.
