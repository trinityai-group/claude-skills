# Module: Get started with information extraction in Microsoft Foundry (get-started-information-extraction)

## Azure Content Understanding in Foundry Tools
Extracts structured data (JSON) from documents and images (PDFs, forms, invoices, receipts, contracts), audio (calls, voicemail) and video (meetings, footage). Examples: expense receipts, analysing support calls, estimating visitor numbers from video.

## How it works
1. Ingest content.
2. Analyse with OCR, speech recognition, language understanding and multimodal models.
3. Return structured results matching your schema.

## Schema: the key difference from plain OCR
- Plain OCR reads text but does not understand meaning or relationships.
- A **schema** lists the fields you want and their structure, including nested collections (an invoice's Items, each with description, unit price, quantity, line total).
- Applied semantically: "Invoice No.", "Invoice #" or an unlabeled number can all map to InvoiceNumber; fields are found even when labels differ or are missing.

## Analyzers
- An **analyzer** = input + AI analysis + schema -> consistent, predictable JSON every time.
- Prebuilt: `prebuilt-invoice`, `prebuilt-imageSearch`, `prebuilt-audioSearch`, `prebuilt-videoSearch`; or build custom ones.
- Analysis is **asynchronous**: start it, poll the Operation-Location until it succeeds (the SDK poller does this).

## Try and build
- New Foundry portal: upload a sample, see text, layout, fields and raw JSON; for audio see the transcript and extracted insights.
- Python: `pip install azure-ai-contentunderstanding`; `ContentUnderstandingClient(endpoint=https://<resource>.services.ai.azure.com/, credential=AzureKeyCredential(key))`; `poller = client.begin_analyze(analyzer_id=..., inputs=[{"url": ...}])`; `result = poller.result()`; read `content.markdown` and `content.fields` (each field has type, value and confidence).

## Audio and video schemas, examples
- Voicemail: caller, message summary, requested actions, callback number, other contact details.
- Meeting video or camera frame: location, in-person, remote and total attendees; for full video add attendance over time, who said what, summary, action items.

## Knowledge-check facts
- Advantage over OCR: understands structure and maps data to a defined schema.
- Analyzer = defines how content is processed and what structured data comes back.
- After submitting content with the SDK you poll until the job completes; results are not immediate and nothing retrains.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-information-extraction/ (units 1 to 6)
These notes summarize Microsoft Learn content as of December 2026.
