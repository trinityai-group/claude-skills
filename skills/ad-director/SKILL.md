---
name: ad-director
description: Two-step ad pipeline - /ad-assets locks the character, the scene and the product (reference sheets reused in every shot), then /ad-director breaks the ad into timecoded shots with a ready-to-generate image prompt + motion prompt per shot, plus the end card - so the same character, scene and product hold across every shot. the user never writes a prompt. Use for "/ad-assets", "/ad-director", "faz um anúncio de cinema", "anúncio com a mesma personagem", product/brand films for D'Almeida, Membrane, Earth Berry, Trinity. Our own write-up (2026-11-17) of the workflow we already run.
---

# Ad Director (+ Ad Assets)

## Step 1 — /ad-assets (lock)
Write and generate 3 reference sheets (Flow Nano Banana 0 cr, or Gemini/ChatGPT):
- **Character sheet** — one person/mascot: age, clothes, hair, colours; "character turnaround: front, 3/4, side, neutral background, same outfit, photoreal, no text". Real staff only with their consent and real photos — never an AI person presented as staff.
- **Scene sheet** — the location: "establishing shot of [PLACE], time of day, palette, lens".
- **Product sheet** — exact product/service look (real product photo preferred).
Save the exact descriptor sentences in `assets.md`; paste them into every shot prompt (consistency).

## Step 2 — /ad-director (shots)
Produce `shots.json`/table: `#, timecode, beat (hook/problem/proof/solution/CTA), on-screen text (pt-PT/NZ English), voice line, image prompt (= style + character + scene + action), motion prompt (camera + one real action, "no text appears"), effect (vfx flash/closer/hit)`. 15–30 s → 5–7 shots of 3–5 s. End card: crest + question + "Comente X" + contact (only one logo).

## Production (what Claude runs)
1. Flow image mode: one image per shot (0 credits).
2. Flow "Animar" each image (12 cr each, 8 s) — ask before spending; animate oldest image first; in JS the tile list excludes generating tiles (lesson 2026-11-17: compute indices from `__tiles()` and decrement, never reuse one index).
3. Download through `~/Desktop/posts-novembro-2026/_gerador/recetor.py` (127.0.0.1:8765).
4. Edit with `_gerador/cenas/cenas.py` (clip per beat, numbered titles, ✕/✓ chips for "replace vs new", voice OmniVoice, music, flash cuts, single logo, CTA). Converter example: `_gerador/cenas/montar.py` + `shots.json`.
5. QA: first-frame contact sheet (right order), whisper voice check, frames per beat.

## Rules
AI scenes are illustration; never show fake results/reviews/numbers; every claim needs a source; keep brand colours (D'Almeida gold #C9A45C on near-black).

## Lighting
Never just write "cinematic". Name the light: see `~/.claude/skills/ad-director/references/lighting.md` (33 terms — high key, low key, Rembrandt, rim, golden hour, window light, practical, volumetric, chiaroscuro, teal & orange…). Pick 1–2 per shot.

## Edit mix
Not every video the same: some reels with transitions/effects (`vfx flash`, `vfx hit`, light leaks), some with plain normal cuts. Every post also carries a fact/news angle + a question that invites comments.
