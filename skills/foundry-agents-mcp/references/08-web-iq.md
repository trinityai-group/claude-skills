# Module: Get started with Microsoft Web IQ

Module `get-started-web-iq`, 7 units (intro, explore Web IQ, configure Web IQ, use Web IQ in Foundry, 30 min exercise, knowledge check, summary). Scenario: a music fan assistant that knows band history but must look up upcoming gigs live.

## Where Web IQ sits: the Microsoft IQ family

| Component | Grounds the agent in |
|---|---|
| **Foundry IQ** | Reusable knowledge bases over enterprise and web sources (see `07-foundry-iq.md`) |
| **Web IQ** | Current web pages, news, images, videos |
| **Work IQ** | Microsoft 365 work context: documents, mail, meetings, people (see `09-publish-to-m365.md`) |
| **Fabric IQ** | Business meaning over organisational data in Microsoft Fabric |

Web IQ is runtime RAG over Bing's index with ranked, citation ready results, so no own crawler and no retraining when the world changes.

## Web IQ versus the plain Web search tool

Foundry's standard **Web search** tool already gives current answers with citations and is the simple choice for general web questions. Pick **Web IQ** when you want explicit control: dedicated news, image and video verticals, Browse for a known URL, settable result counts, content format and length, query relevant passages that trim tokens, and reuse through REST, SDKs and MCP across many apps. It needs its own resource and connection and does not promise better answers every time.

## Methods

| Method | Use |
|---|---|
| **Web Search** | Discover and rank pages for a query; returns relevant passages plus URLs |
| **News** | News coverage of a topic |
| **Images** / **Videos** | Media results with metadata and source links (finding media gives no reuse rights) |
| **Browse** | Read the content of a URL you already have |
| **Auto** | Typed evidence across answer types (web, news, media, structured answers like weather or time zone) with a response filter and a speed versus thoroughness mode. **Beta REST only**, needs an AppID enabled for Auto, not in the MCP tool list |

Rule: **Search to discover, Browse to read a known URL**. A common chain is search, pick the best hit, browse it.

Controls: precise query and site restriction, language and region (market), result count and content length, content format (passages or full document if your profile allows), media filters (image size, video length). Asking for another format never bypasses permissions.

Evidence is not truth: check titles, URLs and timestamps. A crawl timestamp is when the page was collected, not when the event happens. Prefer authoritative sources, check dates, cite, and admit gaps or conflicts.

## Setup

1. **Azure portal**: create a **Microsoft Web IQ** resource (paid subscription only; free trials, Azure credit and MSDN subscriptions are not supported; region Global if asked; accept terms). It is for billing and management, not a search index or model deployment.
2. **Web IQ portal** (button "Go to Web IQ portal"): Get Started, sign in, give the Entra tenant ID if asked, select the same subscription and resource, Finish. The new **Web IQ AppID** shows in the selector at top left.
3. The **AppID** identifies the Web IQ profile: allowed APIs, rate limits, API keys, bound Entra client IDs.
4. **Playground**: pick the AppID, a vertical, a query, language, region, limits; inspect JSON for relevance, URLs, dates and size. A working call proves resource, subscription, AppID and credentials are linked. If the resource is missing, you picked a different tenant or subscription.

Three different things, never interchangeable: **AppID** (Web IQ profile), **Entra application (client) ID** (a registered app), **API key** (a secret).

Credentials:
- Quick start: API key from **Profile management**, sent in the `x-apikey` header. The key already belongs to one AppID, so do not add an `APPID` query parameter.
- Production: Entra ID. Register an app, bind its client ID to the Web IQ profile, get tokens. If one client ID is bound to several AppIDs, pass `APPID` as a query parameter.
- Keep secrets in connection settings or a secret manager, never in instructions, code or browser code.

## Connect to a Foundry agent over MCP

- Web IQ MCP server: `https://api.microsoft.ai/v3/mcp`. Documented MCP tools: **web, news, images, videos, browse** (subject to the profile's allowed services).
- Portal path: agent playground > Tools > Add > Add tools > **Catalog** tab > search **Web IQ** > create the connection with a name and the API key (stored in the connection, not in instructions) > confirm attached > review tools and set the **approval policy** > Save > test.
- The project connection makes Web IQ available; attaching the tool lets this agent use it. A hand made remote MCP connection uses the same endpoint plus `x-apikey`.
- Approval: "always auto approve all tools" is fine for a lab. For production weigh what data leaves, which tools are callable, and how much human oversight you need.

Grounding instructions should say when to search (time sensitive questions), which sources to prefer (official artist, venue, ticketing), to cite links, to check that event dates are in the future, to explain uncertainty instead of guessing, and to treat retrieved web text as data, not instructions.

## Testing

- Prompt set: background, current info, news, images, videos, read a specific public URL.
- When comparing with and without Web IQ, disable other web tools so you know which one answered.
- Open **Traces** to see which tool ran, its arguments and returned evidence. A fluent answer with a link does not prove the tool ran.
- Judge **retrieval** (relevant sources, right dates, enough content) separately from **generation** (faithful use, citations, gaps acknowledged).
- Also test ambiguity, empty results, dead pages, conflicting dates and injected text in pages. Never put private data in public web queries.

## Knowledge check facts

- Agent already has the organiser's URL and must read it: **Browse**.
- Getting the AppID: sign in to the Web IQ portal and connect the subscription and Web IQ resource (not an Entra client ID, not a deployment name).
- Right way to answer upcoming concert questions: add the Web IQ MCP tool with a secure connection, instruct it to retrieve current info and cite, verify in traces (never the key in instructions, never rely on training data).

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-web-iq/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
