# Module: Retrieval-augmented generation fundamentals (rag-fundamentals)

## The problem RAG solves
A model does not know your private documents, its knowledge goes stale, and it can sound sure while being wrong. RAG searches your approved content first and puts the relevant passages into the prompt, so the answer is **grounded** and can carry citations. The model itself is not retrained; update the documents and the index instead.

## Part 1: prepare the data (indexing pipeline)
1. **Load and extract** text and structure from PDFs, slides, web pages, tables.
2. **Clean** repeated headers and navigation; add **metadata** (title, URL, category, permissions, last updated).
3. **Chunk** into focused passages, often with a small overlap. Too big wastes the context window and adds noise; too small loses headings and definitions.
4. **Embed** each chunk with an embedding model (similar meaning -> nearby vectors even with different words).
5. **Index** chunks, vectors and metadata. Search modes: keyword (exact codes and names), vector (meaning), hybrid (both).
6. Keep it running: add, update and remove content so the index matches the source of truth. Duplicate or contradictory sources hurt answers. Enforce access control.

## Part 2: answer a question (run time)
1. Turn the question into a query; for vector search embed it with the same model used at indexing.
2. Retrieve the closest chunks; refine with metadata filters, hybrid search, reranking, and a cap on results. Goal: the smallest set that is enough.
3. Build the prompt: system instructions, the question, the chunks, and rules (answer only from the excerpts, say when it is not there, cite sources).
4. Treat retrieved text as **data, not instructions** (prompt injection risk).
5. Generate and return the answer with citations. RAG reduces but does not remove wrong answers; keep human review for high-impact uses.

## Part 3: evaluate
- **Retrieval**: relevance, coverage, ranking, security and freshness. If the right passage was not retrieved, prompt tweaks will not fix it.
- **Generation**: groundedness, relevance, completeness, citation quality, saying "I don't know" when evidence is thin.
- Test set: realistic questions with expected passages, plus hard cases (ambiguous, no answer in the data, outdated docs, unauthorized requests).
- Trade-off: more chunks = better coverage but more tokens, slower, costlier, and can distract the model. Monitor real usage and re-evaluate after any change.

## Knowledge-check facts
- Main purpose: ground responses in relevant retrieved information (not retraining, not replacing the model with search).
- Chunking lets you retrieve focused passages that fit efficiently in a prompt.
- An embedding is a numeric vector capturing the meaning of content.
- Finding "company travel costs" for a "business trip expenses" query = semantic vector search.
- Fluent answer with a wrong policy limit -> first check whether the correct, current passage was retrieved.

Sources: https://learn.microsoft.com/en-us/training/modules/rag-fundamentals/ (units 1 to 8)
These notes summarize Microsoft Learn content as of December 2026.
