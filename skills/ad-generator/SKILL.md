---
name: ad-generator
description: Static ads like big brands run - 40 proven templates (headline, offer, testimonial, us-vs-them, before/after, press editorial, stat, checklist, FAQ, myth vs fact…) filled with the brand's real colours, voice and product facts. Give it the website once → it builds a brand profile (colours, fonts, tone, facts with sources) and every prompt comes out pre-filled; attach one clean product photo in the image tool, paste, generate - or Claude renders it in HTML. Use for "anúncio estático", "static ad", "/ad-generator", "post de anúncio", "ideias de ads". Our own write-up (2026-11-17), $0.
---

# Ad Generator (40 templates)

## Step 1 — brand profile (once per brand, ~2 min)
Crawl the site (WebFetch / crawl4ai skill): logo colours (hex), fonts, tagline, services, prices only if published, real proof (reviews with names+permission, licences e.g. AMI 27933, years in business). Save `brand-profiles/<brand>.md` with a source next to every fact. Unknown → leave `⚠️ precisa de prova`.

## Step 2 — pick a template → prompt or HTML
Each template = layout + copy slots. Output either (a) an image prompt for Flow/Gemini/ChatGPT with the product photo attached, or (b) Claude renders it as HTML → PNG (1080×1350 / 1080×1920) with headless Chrome, text added by us (never ask the image model for text).

1 Headline-only · 2 Big number/stat (sourced) · 3 Offer/price (only real offers) · 4 Testimonial ⚠️ real only · 5 Review stars ⚠️ · 6 Us vs Them (no naming competitors falsely) · 7 Before/After ⚠️ real same-angle photos · 8 Press/editorial ("news" layout, real news only) · 9 Checklist · 10 3 reasons why · 11 Myth vs fact · 12 FAQ · 13 Problem→solution · 14 Question hook · 15 Countdown/deadline (only real deadlines) · 16 Product hero · 17 Feature callouts (arrows on photo) · 18 How it works (3 steps) · 19 Process timeline · 20 Comparison table · 21 Guarantee (only if real) · 22 Founder note (real person) · 23 Behind the scenes (real) · 24 Local pride (place) · 25 Seasonal · 26 Educational tip · 27 Stat + source card · 28 Quote card (real quote, attributed) · 29 Notes-app style · 30 Tweet/post style · 31 Chat bubble · 32 Receipt/quote breakdown (illustrative, labelled) · 33 Map/area served · 34 Team/crew (real, consent) · 35 Certificates/licences (real) · 36 UGC-style (real customer only) · 37 Minimal luxury · 38 Bold colour block · 39 Meme-light (brand-safe) · 40 Carousel cover.

Cross-ref: skill `ad-angles` (the job of the ad), `ad-formats` (42 per-company angles), `copywriting`, `humanizer`.

## Rules
No invented reviews, numbers, awards, before/after or deadlines — templates marked ⚠️ need real proof; keep legal lines (D'Almeida Properties: AMBRA, Unipessoal Lda · AMI 27933); one logo; Portuguese of Portugal for D'Almeida/Earth Berry, NZ English for Membrane.
