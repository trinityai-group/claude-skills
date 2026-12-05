# Module: Introduction to AI information extraction concepts (introduction-information-extraction)

## What it is
Turning unstructured content (scans, photos, PDFs, increasingly audio and video) into named fields a system can store. Two halves: **OCR** reads the text; **field mapping** decides what each value means.

## Typical business uses
Invoices (vendor, number, dates, line items, tax), receipts and expense claims, bank statements, contracts (parties, dates, renewal and termination, payment terms), tax and insurance forms, medical records, shipping documents and purchase orders.

## Choosing an approach
- Same layout every time -> templates are fine. Many layouts -> machine learning or generative AI.
- High volume -> automated models on good hardware. High stakes -> human review in the loop.
- Also weigh security and compliance of sensitive documents, compute cost, latency, scalability (cloud helps with spikes) and integration format.
- Managed services (Azure Document Intelligence, Azure Content Understanding) save most of the build effort.

## OCR pipeline (five stages)
1. Acquire the image (phone photo, scan, video frame, PDF page). Quality here decides accuracy later.
2. Pre-process: denoise, boost contrast, fix skew, adjust resolution (classical maths or ML, including super-resolution).
3. Detect text regions: layout analysis, group characters into words and lines, reading order, classify regions (header, body, table).
4. Recognize characters: features, pattern matching, context from dictionaries and language models, confidence per character.
5. Output: assemble text, keep layout, record coordinates of every word, quality checks.

## Field extraction pipeline (five stages)
1. Take in OCR text plus positions, confidence and layout. Position matters: where "12345" sits tells you if it is an invoice number or a phone number.
2. Find candidates: **templates** (anchor words like "Total:", regex; accurate, explainable, brittle), **ML models** trained on examples (layout-aware transformers, graph networks), or **generative AI** (give an LLM the text plus a schema; few-shot examples for custom fields).
3. Map to fields: key-value pairing by proximity and language cues; table detection with row and column mapping; confidence and cross-checks such as line items adding up to the total.
4. Normalize: one date format, currency and decimals, units, casing; validate formats, ranges, required fields, outliers.
5. Integrate: map to database columns, API payloads or queues; report field and document confidence and error types.

## Knowledge-check facts
- Information extraction = analysing unstructured content to find and pull out relevant fields and values.
- OCR = optical character recognition, converting images of text into machine-readable text.
- Generative AI helps by using semantic models to match extracted values to the right fields.

Sources: https://learn.microsoft.com/en-us/training/modules/introduction-information-extraction/ (units 1, 2, 3, 4, 6b, 7, 8)
These notes summarize Microsoft Learn content as of December 2026.
