# 12 · Memory architectures for multi-agent systems

What this module is about: giving agents continuity across sessions by splitting memory into working, episodic and semantic tiers, retrieving and injecting only the memories that earn their tokens, managing their lifecycle (decay, pruning, consolidation, archive, deletion), and keeping every memory operation tenant-scoped and audited.

Case: clinical agents at a health provider that forget every returning patient, so clinicians re-brief the agent each visit; patient memories are regulated health data, so cross-patient leakage and missing deletion are the worst-case failures.

## 1. Why memory, and who owns it (intro)

- Memory is the fourth capability layer next to reasoning, tools and knowledge (RAG); without it every session starts from zero.
- Three persistence scopes in a multi-agent system:
  - Session state: the live context window of one conversation; dies when the session ends.
  - Shared team state: context several agents read and write in one workflow (e.g. appointment status for scheduling and billing agents), kept consistent with pub/sub invalidation instead of every agent re-querying the source.
  - Long-term semantic memory: cross-session knowledge stored as embeddings and retrieved by similarity.
- Stateless model APIs mean the application owns all tiers: on every call you assemble recent turns, relevant episodes and semantic memories yourself. Server-managed threads only take over session history; episodic and semantic memory are always yours to build.

## 2. Memory taxonomy

| Tier | Retention | Query pattern | Store | Example question |
|---|---|---|---|---|
| Working | current session | sequential | in-process or cache | the last few messages |
| Episodic | weeks to months | exact match, time-based | document DB | what did we decide on 15 March? |
| Semantic | months to years | similarity search | vector store | any earlier worries about side effects? |

- Working memory: system prompt, recent turns, retrieved docs, tool results. Size management is the only real decision. Course example: start trimming once you pass about 60 percent of the window; trim by keeping last N, summarising older turns, or moving them into episodic memory.
- Episodic memory: one structured record per interaction (entity id, timestamp, summary, decisions, items discussed, follow-ups). Doubles as the audit trail and supports compliance reports ("all sessions where drug X was prescribed").
- Semantic memory: generalised facts across episodes ("prefers written summaries", "anxious about new medication"); retrieved by meaning so "drug adverse reactions" finds a memory about "medication side effects".
- Scope choice: per-entity semantic memory is the default for private data; population-level memory only on de-identified data.
- Pick tiers per agent, do not over-build:

| Agent | Working | Episodic | Semantic |
|---|---|---|---|
| Dictation / documentation | yes | optional | no |
| Scheduling | yes | yes | optional |
| Medication review | yes | yes | yes |
| Diagnostic support | yes | yes | yes |

- Design questions: needs specific past events? episodic. Benefits from cross-session patterns? semantic. Single-shot? working only.
- Privacy must be in the first design: encryption at rest (customer-managed keys for regulated data), entity id as partition key, audit of every access, cascading deletion that also removes derived embeddings. These cannot be retrofitted.

## 3. Semantic memory with vectors

- Encoding policy: do not store every exchange. After each response a cheap model extracts 0 to 3 observations worth keeping, each with a 1 to 2 sentence statement, an importance score 1 to 10 and a type (preference, clinical pattern, concern, decision, context). Ask "what new information about this person came up?", not "what should be remembered?". Empty list when nothing new.
- Keep: preferences, recurring patterns, persistent concerns, care context (who the caregiver is). Skip: acknowledgements, routine process chatter.
- Memory record fields: id, entity id (partition key), content, importance, type, timestamp, embedding, access_count, last_accessed, plus critical flag and contradicted_by later.
- Course platform gotcha: vector indexing must be enabled on the account and the vector policy can only be set when the container is created, not added later. Same lesson elsewhere: pick embedding dimension and index type up front, changing them means re-embedding.
- Retrieval at session start: embed the session context, search only inside this entity's partition, cosine similarity, course cut-off of about 0.7 to drop weak matches, top k around 5 to 10. Increment access_count on every hit.

## 4. Importance decay, contradiction and injection

- Decay: importance shrinks with age. Course formula is compound monthly decay, base x (1 - rate) ^ months; examples quoted are 2 percent per month in the code and a 9 dropping to about 7.2 after 6 months at a 20 percent rate.
- Access boost: +0.5 per retrieval, capped at +3; final score clamped to 1..10. Frequently used memories stay alive.
- Contradiction detection: when a new memory of the same type is very similar (course threshold 0.85) to an older one, treat the older as superseded, set its importance to the floor and record contradicted_by. Clinical example: "tolerates drug X well" from January must not reach the next clinician after a March note says the patient was switched because of side effects.
- Injection: a separate labelled block ("Context from previous interactions") ahead of the current conversation, clearly apart from RAG documents. Only the statement plus an importance marker, no metadata. Sort by similarity x (current importance / 10), cap at 5. Safety-critical facts first so they survive truncation.

## 5. Context window budgeting and memory selection

Course budget table (tokens, teaching values):

| Slot | Typical size | Priority |
|---|---|---|
| System prompt | 500 to 1,500 | fixed |
| Memories | 2,000 to 6,000 | high for follow-ups |
| Retrieved documents | 10,000 to 30,000 | high for knowledge questions |
| Conversation history | 5,000 to 20,000 | sliding window |
| Tool results | 1,000 to 5,000 | required |
| Response buffer | 4,000 to 16,000 | always reserved |

- Classify the query first (simple factual, history-dependent, complex) with a cheap model, then pick a budget profile. Course shares: memories 5 to 10 percent of context for simple, 20 to 30 for history-dependent, 15 to 25 for complex; documents 30 to 50 percent for knowledge-heavy queries, 10 to 20 when history dominates. Scale all slots down proportionally if the sum exceeds the window.
- Compress before injecting: group by type, summarise related memories into one line, distil away hedging ("the patient mentioned during the March visit that...") to the bare fact.
- Ranking formula (course default): score = 0.5 x similarity + 0.3 x (decayed importance / 10) + 0.2 x recency, recency falling linearly to 0 over 180 days. Tune per use: decision support weights importance up (0.4) and similarity down (0.3); preference tracking weights recency up (0.3).
- Budget to count: memories allowed = memory budget / average tokens per memory (course: 3,000 / 250 = 12).
- Hybrid selection: 70 percent of slots to top-ranked, 30 percent reserved for the most recent not already chosen, then present chronologically. Prevents last week's change being crowded out by old high-importance facts.
- Measure, do not guess: run a labelled query set with 0, 3, 5, 10, 15 memories and record accuracy, tokens and latency. Course illustration: 5 memories 92 percent accuracy, 10 memories 93 percent for 40 percent more tokens and 2.3 s vs 3.1 s latency, so 5 wins.
- Named failure modes and their fix:

| Failure | Symptom | Fix |
|---|---|---|
| Sliding-window amnesia | early facts fall out of a long session | importance-aware retention, critical facts exempt from the window |
| Summary drift | summaries of summaries invent errors | contradiction checks during consolidation, prefer raw recent episodes |
| Vector-only recall | exact ids, drug names, doses missed | hybrid vector + keyword search plus re-ranking |
| Entity continuity | memory attached to the wrong patient or case | entity-id tagged episodic records that survive session resets |

## 6. Retention and consolidation

Course lifecycle (two slightly different tier tables are given; both shown):

| Stage | Trigger | Action |
|---|---|---|
| Active | visit within 6 months (12 in the summary table) | keep everything at full detail |
| Semi-active / consolidation | 6 to 24 months idle | consolidate low-importance episodes into semantic summaries, keep high-importance at full detail |
| Inactive / archive | 24+ months idle | move to cold storage, restore to hot if the person returns |
| Expired / expunge | retention period over (6 to 10 years by jurisdiction) or deletion request | flag for human deletion review unless a legal hold applies, delete with audit entry |

- Automated pruning: scheduled weekly or monthly batch, deletes memories whose decayed importance is below a threshold (course: 3), logs every deletion to the audit store. Example: a 2-year-old importance-2 question about vitamin D is pruned.
- Critical flag: allergies, adverse reactions, major diagnoses, documented refusals are tagged critical at creation and excluded from pruning forever (a 4-year-old penicillin allergy survives).
- Consolidation: cluster episodes by embedding similarity (course 0.85), only clusters of 3 or more, let an LLM write the shared pattern, store it as a semantic memory with importance = max of the cluster and a consolidated_from list, then delete or archive the originals. Course example: 7 diabetes episodes become 2 pattern statements.

## 7. Privacy, isolation and audit

- Two layers of isolation, both required:
  - Storage layer: entity id as partition key and every query passes the partition explicitly, so a query physically cannot span entities.
  - Application layer: a memory service bound at session start to the one entity the authenticated user may see; every read, write and delete first checks requested id == session id, else raise a permission error. Catches the copy-pasted wrong id that a WHERE filter alone would happily execute.
- Right to deletion: one cascading call removes working, episodic, semantic records and embeddings for the entity, then a verification query confirms nothing is left, then an audit entry.
- Audit middleware wraps every memory operation (not optional per call site): timestamp, user or agent id, entity id, operation, memory ids touched, session purpose, client address, agent version. Stored separately with longer retention than the data itself (course: 7 to 10 years vs about 6 years for records). Course example: audit answers "all retrievals for patient X in Q1" as 47 retrievals across 12 sessions.

## Generic / Claude equivalent

| Azure piece | Use instead (Claude + local + EU VPS) |
|---|---|
| Cosmos DB NoSQL (episodic store) | Postgres table with jsonb payload on the VPS; SQLite for local or single-user agents |
| Cosmos DB vector search, VectorDistance | pgvector (HNSW, cosine) in the same Postgres; Qdrant in Docker if vectors grow large |
| Partition key per patient | Postgres row-level security keyed on a per-session tenant setting, plus tenant_id in every index; schema or DB per tenant for sensitive clients |
| PatientMemoryService validator | your own memory service class or MCP memory server that binds tenant id at session start and rejects any mismatch |
| Embeddings endpoint | local nomic-embed-text or bge-m3 via Ollama (free, data stays on the Mac or VPS) |
| gpt-4o-mini extraction, compression, consolidation | Claude Haiku via Messages API with a forced JSON tool output, or a local Qwen or Llama via Ollama for regulated data |
| Server-managed threads | Claude Agent SDK sessions or Claude Code compaction for working memory; episodic and semantic still in Postgres |
| Session cache | Redis with TTL for working memory and shared team state (pub/sub for invalidation) |
| Hot, warm, cold tiers | Postgres hot table, compressed partition or archive table, cold dumps to a MinIO bucket or a VPS storage volume |
| Audit container | append-only Postgres audit table (insert-only role) or Loki stream with long retention |
| Customer-managed keys | per-tenant data keys via age or Vault transit; delete the key to crypto-shred backups |

Pseudo-sketch, own wording: `score = 0.5*sim + 0.3*decayed_imp/10 + 0.2*recency; take 70% by score + 30% newest; inject statements only`. Cache the stable system prompt with prompt caching and put the per-session memory block after the cache breakpoint.

## Knowledge-check facts

1. Agent must recall that one patient reported breathlessness three months ago and also know that this drug class often causes respiratory symptoms. Correct: episodic memory for the specific visit, semantic memory for the general pattern. Why: working memory dies with the session so it cannot hold a 3-month-old visit, and semantic memory alone loses the exact dated event.
2. 16K window, 20 stored memories, room for 5, routine refill. Course answer (inferred from the unit): importance-based selection, the five with the best combined importance and recency score. Why: pure recency ignores clinically important older facts; the 3 recent + 2 important hybrid is the tool for history-heavy cases and adds complexity a routine refill does not need. Moderately confident: the hybrid option is also defensible from unit 5, but the question stresses "most efficient" for a simple case.
3. A query returned another patient's memories because the session carried the wrong id. Correct: patient id as partition key plus a tenant-boundary validator that checks the session's authorised patient before any query. Why: per-patient encryption keys do not stop a query from reading data the service can decrypt, and a WHERE filter just runs with whatever wrong id it is given.

Sources: https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/1-introduction/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/2-examine-memory-architecture-patterns/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/3-implement-semantic-memory-vector-storage/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/4-optimize-memory-retrieval-context-injection/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/5-configure-context-window-optimization/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/6-design-memory-retention-consolidation/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/7-enforce-memory-privacy-audit-compliance/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/8-knowledge-check/ · https://learn.microsoft.com/en-us/training/modules/aaai-design-multi-agent-memory-azure-cosmos-db/9-summary/
These notes summarize Microsoft Learn content as of December 2026.
