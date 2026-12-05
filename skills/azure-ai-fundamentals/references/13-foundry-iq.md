# Module: Get started with Foundry IQ (get-started-foundry-iq)

## Microsoft IQ family
- **Foundry IQ**: managed knowledge layer; reusable knowledge bases with agentic, permission-aware retrieval and citations.
- **Web IQ**: current web pages, news, images, video.
- **Work IQ**: Microsoft 365 work context (documents, communications, who works with whom).
- **Fabric IQ**: business meaning over data in Microsoft Fabric.

## Why Foundry IQ
Building a separate RAG pipeline for every agent duplicates work and gives inconsistent answers. Foundry IQ lets you build knowledge bases per business domain (Finance policies, Workplace and facilities) and share them across agents; improve once, every agent benefits. It handles chunking, embeddings, metadata, keyword, vector or hybrid search, multi-source planning, citations and user permissions (including Purview sensitivity labels for supported sources).

## Components (it runs on Azure AI Search)
| Component | Role |
|---|---|
| Knowledge base | Top-level resource grouping related sources and controlling retrieval; includes a generative model and an optional prompt that says which source to prefer for what |
| Knowledge source | Connection to content: existing Azure AI Search indexes, Azure Blob Storage, SharePoint, OneLake, public web (also Azure SQL and Work IQ mentioned); options change over time |
| Agentic retrieval | Plans searches, splits complex questions into subqueries, searches sources in parallel, reranks, returns evidence with references |

Setup tip: after creating the Foundry IQ resource, give the Foundry project's managed identity (and any production agent identities) the **Search Index Data Reader** role on the Azure AI Search resource.

## Designing a knowledge base
Scope (which questions), authority (where the source of truth lives), freshness, useful metadata, content quality (complete, current, no duplicates), access. Do not dump every source into one base; unrelated or contradictory content lowers precision.

## Connecting an agent
- Knowledge bases expose an **MCP tool**. Usable from Foundry Agent Service, Microsoft Agent Framework, or custom apps via the Azure AI Search knowledge base APIs.
- Steps: Azure AI Search with agentic retrieval > knowledge base + sources > agent with a deployed model > add the knowledge base as an MCP tool > write instructions > test in the playground (answers, citations, tool activity). Least-privilege identity.
- Instructions should say when to retrieve, to stay grounded, how to cite, and what to do when evidence is missing (say so, or refer to a person).
- Test: single-source, multi-source, ambiguous, no-answer, different user permissions, and documents containing injected instructions. Evaluate retrieval first, then the response.

## Knowledge-check facts
- Purpose: managed knowledge layer for permission-aware enterprise retrieval by agents.
- A knowledge base contains one or more knowledge sources plus retrieval settings.
- Agentic retrieval decomposes questions, searches in parallel, reranks and returns cited evidence.
- Citations let users trace and verify evidence.
- Protect data with identities and access controls so callers only get what they may see; never treat retrieved text as instructions.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-foundry-iq/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
