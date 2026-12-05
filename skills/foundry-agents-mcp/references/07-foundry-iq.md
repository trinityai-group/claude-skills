# Module: Integrate an AI agent with Foundry IQ (knowledge bases)

Module `introduction-foundry-iq`, 8 units (intro, RAG for agents, Foundry IQ, data sources, configure retrieval, knowledge check, exercise, summary). Theme: stop rebuilding a private RAG pipeline per agent; build shared knowledge bases once.

## Why RAG

Plain agents suffer from: knowledge cutoff, no access to private data, missing business context, fabricated but confident answers, and every team rebuilding the same retrieval stack.

RAG = **retrieve** relevant content, **augment** the prompt with it, **generate** the answer. Payoffs: current information without retraining, source transparency (citations users can check), factual grounding.

## What Foundry IQ is

- A managed knowledge layer for agents **built on Azure AI Search**, offered as a shared service.
- **Knowledge bases** are organised by business domain ("Product docs", "HR policies"), not by storage location. One knowledge base can merge SharePoint, Blob, OneLake and an existing index; the agent sees one source.
- Adding a data source: discovery (scan) > processing (chunk and embed) > indexing > monitoring (document changes trigger reindex). Set up once; every connected agent benefits.
- Retrieval smarts with no custom code: analyses the question, picks a strategy (keyword for simple facts, semantic plus query expansion for complex ones), ranks by relevance (fewer tokens), returns citations.
- Many agents can share one knowledge base (support and developer agents share Product docs; only the HR assistant gets HR policies). Improve the base once, all agents improve.
- Agents reach a knowledge base over **MCP**:

```python
kb = MCPTool(server_label="product-docs",
             server_url=f"{search_endpoint}/knowledgebases/product-documentation/mcp")
agent = project_client.agents.create_version(agent_name="product-support-agent",
    definition=PromptAgentDefinition(model=deployment,
        instructions="Answer product questions from the knowledge base. Always cite sources.",
        tools=[kb]))
```

## Data source types

| Source | Access | Best for |
|---|---|---|
| Azure AI Search index | Indexed | You already own indexes; need semantic ranking, filters, facets, scoring profiles, multi language |
| Azure Blob Storage | Direct | PDF, docx, txt, md, HTML files in containers; no index to build yourself |
| Web | Real time | Current public info through Bing; less control over sources |
| SharePoint (Remote) | Real time | Simplest path, always current, respects SharePoint permissions, Microsoft 365 governance |
| SharePoint (Indexed) | Indexed | Faster answers and full Azure AI Search features: custom analyzers, AI enrichment, merge with other sources |
| OneLake | Direct | Unstructured files in a Microsoft Fabric lakehouse (BI reports, data docs, research) |

**SharePoint Remote versus Indexed**: Remote queries live, no index upkeep, freshness always current, response time depends on SharePoint, limited advanced search, permissions inherited automatically. Indexed is preprocessed, faster, full search features, freshness depends on the indexing schedule, permissions set up during indexing.

You can mix sources in one knowledge base, for example SharePoint as the main source plus web grounding as a fallback for current events. When accuracy and verifiable sources matter, prefer indexed, controlled sources over web.

## Improving retrieval quality

- **Scoring profiles** boost chosen fields or attributes so the most important results rank first.
- **Semantic ranking** uses models to rank by meaning, not just keywords.
- **Custom analyzers** handle special content such as HTML, product codes, jargon.

## Retrieval instructions (where most builds fail)

Three possible behaviours: answers from training data (wrong), searches but no citation (unverifiable), searches, cites and stays grounded (the only acceptable one). "Use the knowledge base" is too vague. Good instructions state:

1. **When to retrieve**: always search before answering, never answer from own knowledge.
2. **How to cite**: an exact citation format (the module shows the `【doc_id:search_id†source_name】` style).
3. **What to do when nothing is found**: a fixed fallback line that points to a human or team.

Tune per agent type: customer support (cite every technical answer, hand off to a specialist instead of guessing), internal research (synthesise across sources, cite all, state confidence, suggest related topics), domain expert such as compliance (stay in scope, cite document and section, note effective dates, send interpretation questions to the team).

## Testing and production

- Test via a conversation plus agent reference (`openai_client.conversations.create()`, then `responses.create(conversation=..., input=..., extra_body={...agent reference...})`). Note: this module writes the key as `"agent"` while other Foundry samples use `"agent_reference"`; check the current SDK docs.
- Query mix: plain facts (direct cite), synthesis questions (several citations), out of scope (graceful fallback), ambiguous (clarify or focus).
- Judge on grounding, citation, relevance, completeness. Tighten instructions until consistent.
- In production watch citation frequency, fallback frequency, query categories, and whether retrieved docs really hold the answer. Use that to fix instructions, content and search settings.

## Knowledge check facts

- RAG's main advantage: grounding in current organisational data with source transparency (it does not replace the LLM and does not retrain it).
- Real time SharePoint with Microsoft 365 governance: **SharePoint Remote**.
- Scoring profiles: boost specific fields so important results surface first (not encryption, not chunking).
- Retrieval behaviour must be in the instructions because otherwise the agent may answer from training data, skip citations or give unverifiable answers.

Sources: https://learn.microsoft.com/en-us/training/modules/introduction-foundry-iq/ (units 1 to 8)
These notes summarize Microsoft Learn content as of December 2026.
