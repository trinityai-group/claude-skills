# Module: Get started with text analysis in Microsoft Foundry (get-started-text-analysis-azure)

## Two ways to analyse text in Foundry
| | General-purpose model (an LLM) | Azure Language in Foundry Tools |
|---|---|---|
| How | Natural language prompt in the playground or Responses API | Purpose-built analyzers via SDK, REST or MCP |
| Output | Flexible prose; wording can vary call to call | Structured, deterministic (codes, scores, redacted text) |
| Good for | Key phrases, entity linking, sentiment and opinion, summaries, translation, Q&A, custom categories, chained tasks | Language detection with ISO code and confidence, PII and PHI detection and redaction, NER, sentiment, automated pipelines |

Rule of thumb: if the same input must always give the same structured answer, use Azure Language. If you want flexible analysis or a conversation, use the model.

## Where to try it
New Foundry portal > Build > Models > AI services tab: Azure Language features run in the playground. A Foundry resource already includes Language; no separate Language resource is needed.

## Code shapes (Python)
- Model route: `pip install openai`, `OpenAI(base_url=<resource>.openai.azure.com/openai/v1/, api_key=...)`, `client.responses.create(model=<deployment name>, input=...)`. Keep endpoint, key and deployment name in a `.env` file loaded with python-dotenv.
- Language route: `pip install azure-ai-textanalytics`, `TextAnalyticsClient(endpoint, AzureKeyCredential(key))`, then `detect_language([...])` (name, ISO 639-1 code, confidence 0 to 1) or `recognize_pii_entities([...])` (redacted text plus entities with category and confidence).
- The **client object** is the authenticated helper your code uses to talk to the service.

## Azure Language MCP server
- **MCP (Model Context Protocol)**: open standard that lets agents discover and call tools on an MCP server, like a universal adapter. Client = the agent or its host; server = exposes tools, data or actions.
- The **Azure Language MCP server** is managed and exposes NER, sentiment, language detection, PII and more to any MCP-capable agent, without your agent code handling the REST API or tokens.
- In Foundry: deploy a model, save it as an agent, add the tool "Azure Language in Foundry Tools", connect with your Foundry resource name, then prompt the agent to use it. Good for routing tickets by language or redacting PII inside an agent workflow.

## Knowledge-check facts
- Same input must return structured statistical results -> Azure Language SDK (deterministic).
- SDK client object = lets application code communicate with the service.
- Azure Language MCP server = exposes Azure Language capabilities to agents through MCP.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-text-analysis-azure/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
