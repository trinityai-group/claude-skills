# 11 · Advanced RAG: hybrid search, reranking, routing, chunking

What this module is about: turning a basic vector-search RAG into a production knowledge layer: hybrid keyword plus vector retrieval fused with RRF, a cost cascade of rerankers, intent-based routing across several indexes, and chunking and embedding choices that set the ceiling on what can be found.

Case: a health provider's clinical agents retrieving from three indexes (drug formulary, clinical practice guidelines, lab reference ranges); staff complain the basic RAG returns off-topic documents and misses critical medication facts.

Course order note: retrieval and ranking come first, chunking last, because you must know what search and reranking need before optimising what goes into the index.

## 1. Hybrid search: BM25 plus vectors with RRF

| Approach | Strength | Weakness |
|---|---|---|
| Vector only | meaning across different wording (dyspnea vs shortness of breath) | misses exact drug names, codes, dosages; rare terms and ids embed poorly |
| Keyword (BM25) only | exact identifiers (brand, generic, national drug code, ICD codes) | vocabulary mismatch ("MI" vs "myocardial infarction") |
| Hybrid | both | needs per-source tuning |

- BM25 scores by term frequency in the document and rarity of the term across the corpus (IDF). Vector search compares query and document embeddings.
- Hybrid runs both queries at once and merges the two ranked lists with **Reciprocal Rank Fusion**.
- **RRF in one line** (general formula, the course explains it in words): each document gets the sum over lists of 1 / (k + rank), with k a smoothing constant, commonly 60. It uses rank positions only, so incompatible score scales (BM25 vs cosine) never need normalising. A document ranked 1st in both lists beats one that is 1st in one list and 50th in the other; a document found by only one list still gets in.
- Per-list weights multiply each list's contribution. Course setting: formulary favours keyword (roughly 0.7 keyword / 0.3 vector, i.e. vector weight 0.3), guidelines favour semantics (0.3 / 0.7, vector weight 0.7). Default weight is 1.0.
- The vector k-nearest-neighbours count (course: 50) controls how many vector candidates enter the fusion pool, i.e. recall breadth, not the balance.
- Tune weights per source on 50 to 100 labelled queries, maximising precision at 5 (share of the top 5 that are truly relevant).
- Schema: searchable text fields for BM25 plus vector fields; pure codes (drug codes, ICD) get keyword only; narrative fields get both. **Composite fields**: embed sections separately (indications, contraindications, dosing) instead of one vector per whole monograph so the match lands on the right section.

## 2. Reranking cascade: cheap to expensive

| Stage | Speed | Accuracy | Course funnel |
|---|---|---|---|
| Hybrid retrieval | fast | good | top 50 to 100 candidates |
| Built-in semantic ranker | medium | better | top 50 to 10 |
| Cross-encoder | slow | high | top 20 to 5 (domain refinement) |
| LLM as reranker | very slow | highest | top 10 to 3 (final pick) |

- The principle is a **cost cascade**: each stage is costlier per document, so it sees fewer documents. Later stages only reorder; they cannot rescue a document the first stage missed (the semantic ranker only sees the first 50). Retrieval recall is the real ceiling.
- Semantic ranker extras: extractive captions (best passage) and answers (a direct answer from one document). Optional query rewrite expands the query into several variants for recall ("blood thinners" vs "anticoagulation therapy"); **do not use it on exact-identifier queries**, rewrites may drop the code.
- **Cross-encoder**: reads query and document together in one forward pass, unlike a bi-encoder (embeddings) that encodes them separately. Catches domain relations with little word overlap (anticoagulation reversal vs prothrombin complex concentrate). Must run per pair at query time, so only on small candidate sets; adds about 50 to 200 ms. Worth it for specialist vocabulary, often not for plain-language content.
- **LLM as reranker**: prompt per candidate for a numeric score with a precise relevance criterion ("does this give actionable guidance for this exact scenario", not "is it relevant"), temperature 0, truncated document text. Best for multi-part questions; one call per candidate, so final stage only (3 to 5 survivors).
- **Diversity after relevance**: Maximal Marginal Relevance picks the top document, then each next one by relevance minus similarity to those already chosen, so three chunks of the same guideline do not fill the context. A penalty weight sets the precision vs diversity trade-off.
- Measure: offline nDCG (rewards relevant docs near the top) and MRR (position of the first relevant doc) per stage against the hybrid baseline; course bar is at least 5 points of nDCG to justify a stage. Online: does agent answer accuracy rise? If retrieval metrics improve but answers do not, the right content is not in the index at all. Course result: adding a cross-encoder raised drug-interaction answer accuracy 78 to 91 percent on 50 queries by lifting contraindication sections above general pharmacology pages.
- Implicit signals: which citations users open, time spent reading, rephrase-and-retry rate.

## 3. Dynamic knowledge source routing

| Query type | Route to |
|---|---|
| side effects of a named drug | formulary only |
| first-line treatment of a disease | guidelines only |
| lab threshold for a condition | lab references only |
| managing a disease while starting a drug | all three |

- Classify intent before any search: a small supervised classifier (cheaper, stable latency, needs labelled data and retraining) or a fast LLM call with JSON output (adapts to new query types, costs more, variable latency). Adds about 50 to 200 ms.
- Give the classifier concrete criteria per source (names a specific drug, asks about diagnosis or treatment approach, asks about test values or interpretation) plus a few labelled examples.
- Execute only the selected sources, **in parallel**, each with its own hybrid plus rerank settings. Normalise scores within each source (min-max or z-score) before merging, then rerank the merged list across sources (LLM reranker).
- **Confidence fallback** (course thresholds): per-source probability; above 0.7 = search it; if the best source is below 0.7, also search everything above 0.4; if all are below 0.4, search all sources and log the query as a classifier gap.
- Measure routing recall (relevant sources selected) and precision (selected sources that were relevant); log confidences, sources hit and result counts per query. Course economics: if most queries need one source, average sources per query falling 3.0 to 1.4 is a 53 percent saving in search operations.
- Single index vs routing: start with one index if knowledge is one source type; split into routed indexes once query types need different settings (formulary wants heavy BM25, guidelines heavy semantic), so one index's tuning stops hurting another's recall.
- Source availability is separate from intent: health-check each index, skip unavailable ones, fall back to remaining sources; during planned rebuilds route to a secondary source and flag the answer as degraded.

## 4. Chunking strategies

| Strategy | Best for | Trade-off |
|---|---|---|
| Fixed size (course example 1,000 tokens) | uniform content | cheap, cuts across meaning |
| Structural (headers, sections) | formatted docs: guidelines, monographs | complete units, variable sizes |
| Semantic (topic-shift detection) | unstructured narratives, case notes | coherent, expensive to ingest |
| Hierarchical parent-child | long protocols needing context | best context, bigger index |

- **Structural**: split on headers or layout roles from a PDF layout parser; store section name, position and page numbers as metadata. A 2,000-token adverse-effects section and a 300-token mechanism section are both fine: each is a whole thought.
- **Semantic**: embed each sentence, cut where adjacent-sentence similarity drops below a threshold. Higher threshold gives more, smaller chunks. Course example: 0.4 split a diabetes note correctly into history, tolerability and cost concerns. Tune on real queries.
- **Parent-child**: index small children (course: 500 to 1,000 tokens, e.g. subsections) for precise matching, each with a parent id; parents are the full section or protocol (5,000+ tokens). Search children only (filter on doc type), then fetch each hit's parent and give the agent both. Up to about 2x index content; justify by answer quality with vs without parent context.
- Course defaults by content: structural for formularies, guidelines and protocols; semantic for physician notes and case summaries; parent-child when both precision and full context matter (it also avoids forcing one strategy on mixed content).
- Parent-child is the fix when fixed chunks cut diagnostic criteria in half: precise child match, complete parent context. Bigger fixed chunks dilute matches; semantic chunking alone still separates related criteria.

## 5. Embedding choice and migration

- Start with a strong general embedding model. Move to a domain model (biomedical BERT variants in the course) only if a labelled eval shows about **10+ points** better precision or recall at 10, since self-hosting adds versioning, scaling and monitoring work. Domain models resolve abbreviations a general model confuses (CAD as coronary disease, not computer-aided design).
- Changing the embedding model invalidates every stored vector (different vector spaces). Use **blue-green indexes**: build a new index with the new model, keep serving the old, run parallel queries to compare, switch config, then delete the old.
- Test first on a sample (course: 1,000 representative documents); full re-embed only if the sample improves.
- Store the embedding model version on every document; mixed versions in one index degrade retrieval unpredictably.

## Generic / Claude equivalent

| Azure piece | Use instead |
|---|---|
| Azure AI Search hybrid index | Postgres with pgvector plus full-text (tsvector, or BM25 via ParadeDB pg_search); or Qdrant with sparse plus dense vectors; Meilisearch hybrid; OpenSearch |
| Built-in RRF with weights | RRF in SQL or app code over the two ranked lists (k about 60, per-list weights) |
| Semantic ranker | local bge-reranker or another cross-encoder via sentence-transformers or Ollama on the Mac; hosted Cohere or Voyage rerank only if the cost is accepted |
| Medical cross-encoder on Azure ML | open cross-encoder from Hugging Face run locally or on the VPS (CPU fine for 20 to 50 pairs) |
| LLM-as-reranker (small GPT model) | Claude Haiku scoring the final 10 with a precise rubric; prompt caching on the fixed rubric |
| Query rewrite | Haiku generating 3 to 5 paraphrases for conceptual queries only; skip for codes and ids |
| Intent router (small LLM, JSON) | Haiku with a forced tool call returning per-source confidences, or a local classifier; Redis cache of recent routings |
| Multiple indexes | separate Postgres tables or schemas, Qdrant collections, or Meilisearch indexes per source |
| Document Intelligence layout parsing | Docling, Unstructured, Marker or PyMuPDF for headings and sections; Claude PDF input for hard layouts |
| Managed embeddings, biomedical models | local embeddings via Ollama (nomic, bge-m3, mxbai) or sentence-transformers; Voyage embeddings if hosted is fine; record model name per row |
| Blue-green index swap | new table or collection plus a view or alias switch; Qdrant collection aliases |
| Offline nDCG and MRR eval | ranx, pytrec_eval or Ragas on a labelled query set; promptfoo for end-to-end answer accuracy |

Own pseudo-sketch of the pipeline:
```
srcs = route(q); cands = parallel(hybrid_rrf(q, s) for s in srcs); cands = norm_merge(cands)
top = llm_rerank(cross_encode(q, cands)[:10])[:3]; ctx = mmr(top) + parents_of(top)
```

## Knowledge-check facts

1. Agent must match exact drug codes and also synonyms like heart attack for myocardial infarction. Correct: hybrid BM25 plus vector fused with RRF, weighted toward BM25 for formulary queries and toward vector for guideline queries. Why: pure vector misses exact codes, keyword-only misses synonyms.
2. Best precision for the final 3 of 50 candidates. Correct: cross-encoder from 50 to 10, then an LLM reranker from 10 to 3. Why: the built-in semantic ranker alone is a middle stage, not the most precise; raising a vector similarity threshold only re-filters on the same bi-encoder signal that produced the ranking.
3. Fixed 512-token chunks split diagnostic criteria across boundaries. Correct: hierarchical parent-child chunking, matching small children and returning the parent section. Why: bigger fixed chunks dilute relevance and still cut somewhere; semantic chunking finds topic shifts but does not guarantee related criteria land together, and gives no surrounding context.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-implement-advanced-rag-azure-ai-search/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-advanced-rag-azure-ai-search/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-advanced-rag-azure-ai-search/2-design-hybrid-search-architectures/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-advanced-rag-azure-ai-search/3-implement-rerank-context-rank/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-advanced-rag-azure-ai-search/4-design-dynamic-knowledge-source-route/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-advanced-rag-azure-ai-search/5-optimize-chunk-embed-strategies/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-advanced-rag-azure-ai-search/6-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-implement-advanced-rag-azure-ai-search/7-summary/
These notes summarize Microsoft Learn content as of December 2026.
