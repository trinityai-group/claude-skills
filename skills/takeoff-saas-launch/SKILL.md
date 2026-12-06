---
name: takeoff-saas-launch
description: Checklist to publish the takeoff app as a paid product (web + iPad/Android) without store rejection, licence trouble or legal exposure in NZ. Use before any release, store submission, pricing change or open-source import.
---
# Launch checklist
1. Licences: only Apache/MIT/BSD in the codebase; NOTICE file; run `npx license-checker`; AGPL (YOLOplan, OpenConstructionERP, Ultralytics) never imported. pdf.js + OpenTakeoff = Apache-2.0 with attribution.
2. Stores: web-first SaaS; iPad/Android app = sign in with existing company account, no purchase inside (Apple 3.1.1/3.1.3(b) B2B path; Google Play 10 % fee on subs from Jun 2026 even via links). Provide a demo account, privacy policy URL, privacy labels, real screenshots, iPad-native layout, no web-wrapper.
3. Legal NZ: IPONZ + domain + store name check; T&Cs, Privacy Policy (Privacy Act 2020: privacy officer, breach notice), GST 15 % via Stripe Tax, disclaimer "quantities from drawings are estimates, subject to site measurement", limitation of liability, no QS-certification claims, manufacturer written permission per price book, PI insurance before third parties rely on outputs.
4. Money: Stripe NZD, 14-day trial, Solo NZ$79 · Crew NZ$199 · Enterprise; annual −20 %; cap AI reads per tier (≈US$0.30–1.50 per 40-page set).
5. Proof before launch: Membrane's real quotes from the tool; accuracy benchmark (opentakeoff-academy); 5-applicator beta.
6. Roadmap: `vault/notes/takeoff-saas-roadmap-2026-09-15.md`.
