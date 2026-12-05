# Module: Optimize generative AI model performance with Microsoft Foundry

Module `optimize-generative-ai-model-performance`, 8 units (intro, prompt engineering, RAG, fine tuning, compare and combine, exercise, assessment, summary). Scenario: a travel agency chat app that must keep a brand voice, quote the real hotel catalog and keep a fixed format. The lab fine tunes a model (about 90 minutes, mostly waiting on training).

## Three levers

| Lever | Fixes | Time and complexity | Cost |
|---|---|---|---|
| Prompt engineering (system message, examples, parameters) | Tone, format, behaviour, instructions | Low | Tokens only |
| RAG (retrieve, augment, generate) | Missing, private or changing knowledge; factual accuracy | Medium | Search service, storage, embeddings, tokens |
| Fine tuning | Consistent style and format the prompt cannot hold; shorter prompts; distillation; better tool selection | High | Training compute, hourly hosting, tokens |

Mental model: RAG optimises **context** (what the model knows), fine tuning optimises the **model** (how it behaves), prompt engineering underpins both.

## Prompt engineering

- Prompt parts: system message, user message, assistant messages (history), examples.
- System message checklist: role and expected outcome, boundaries (topics and actions to avoid), output format, and a **"when unsure" rule** (ask a clarifying question, say what is missing). A system message influences but does not guarantee; still test it and layer filters and evaluation on top.
- Patterns: **persona**, **format template**, **chain of thought** (ask for step by step reasoning, or split into sub prompts such as extract facts then answer; only for non reasoning models, reasoning models do this internally), **few shot** (zero, one, few examples).
- Separate instructions, source text and examples with delimiters (`---`, headings, XML tags). Models show **recency bias**: if an instruction is ignored, repeat it at the end.
- **Temperature** about 0.2 for factual answers, about 0.7 for creative ones. **top_p** limits sampling to the most probable tokens. Tune one of the two, not both.
- Enough when the model already has the knowledge and just needs direction. Not enough when it lacks your data or keeps drifting from a behaviour.

## RAG

- Ungrounded answers can invent plausible details (fake hotel names); grounding passes trusted data with the question.
- Embeddings turn text into vectors; similar meaning sits close together; **cosine similarity** near 1 means similar.
- Azure AI Search is the retriever: add data (Blob, ADLS Gen2, OneLake or upload), build an index with an embedding model, query it per question. Search modes: keyword, semantic, vector, and **hybrid** (all combined, recommended for generative AI).
- Simplest code path: query the index, put the results into the system message, call `responses.create` through `project.get_openai_client()`.
- Use when data is private, changes often, accuracy is critical, or postdates the training cutoff. For agents without running your own search stack, Foundry IQ (`07-foundry-iq.md`).

## Fine tuning

- Further training of a pretrained model on a small task dataset. Foundry uses **LoRA** (updates a low rank slice of weights), so it is faster and cheaper than full retraining.
- Methods: **SFT** (prompt and response pairs, clear right answers), **RFT** (a grader rewards better answers over iterations; complex tasks with many valid solutions, better reasoning), **DPO** (preferred vs rejected answer pairs; lighter than classic RL). Can chain SFT then DPO.
- Data: JSONL, one `{"messages": [system, user, assistant]}` conversation per line; same system message on every line and again at inference (a blank one lowers accuracy); hundreds of examples at least; assistant turns must be exactly the target style.
- Always measure a baseline first, otherwise you cannot tell if tuning helped or hurt.
- Costs and risks: training plus hosting fees, bad data causes over or underfitting and bias, retraining when data or base model changes, hyperparameter search (epochs, batch size, learning rate), and narrowing that weakens general ability.

## Combining

- Prompt + RAG: the most common pair (how to act plus what to know).
- Prompt + fine tune: tuned model carries the house style, system message adds session specifics (this week's promotion).
- RAG + fine tune: reliable style plus current facts.
- All three: tuning for style, RAG for facts, prompt for per conversation rules and guardrails.

Decision order: start with prompts and evaluate; add RAG if accuracy suffers; add fine tuning only if consistency still fails; combine only what the app needs.

Sources: https://learn.microsoft.com/en-us/training/modules/optimize-generative-ai-model-performance/ (units 1-introduction, 2-prompt-engineering, 3-retrieval-augmented-generation, 4-fine-tune-model, 5-compare-combine-strategies, 6-exercise)
These notes summarize Microsoft Learn content as of December 2026.
