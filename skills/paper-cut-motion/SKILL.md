---
name: paper-cut-motion
description: Turn any image into a stop-motion paper-collage video where the scene builds itself from torn paper, piece by piece — three prompts (paper still, start frame, build video). Two modes - "prompt" (writes the 3 prompts for any image/video tool) and "build" (Claude runs them in the user's Google Flow via Chrome and edits the result). Use for "paper cut", "papel rasgado", "stop motion de papel", handmade-looking ads/reels for D'Almeida, Membrane, Earth Berry, Trinity. Our own write-up (2026-11-17), $0 for images.
---

# Paper-Cut Motion

Why it works: handmade texture never reads as "AI slop"; the build-up keeps eyes on screen.

## The 3 prompts (fill [SUBJECT] from the input image)
1. **Paper still (end state)** — "Recreate this exact scene as a handmade paper-cut collage: every element cut from coloured paper and card with visible torn white edges, layered with slight shadows, paper grain texture, stop-motion craft look, same composition and colours as the reference, vertical 9:16, no text, no letters."
2. **Empty start frame** — "Same paper collage background only, all foreground pieces removed: just the base paper sheets and table, same light and framing, no text."
3. **Build video (start → end)** — "Stop-motion paper animation at 12 fps: torn paper pieces slide in, flip and drop into place one by one until the full collage of [SUBJECT] is built; slight jitter between frames like real stop motion; a hand is not visible; ends on the finished collage; no text appears."
   In Flow: set frame 2 as **Início** and frame 1 as **Fim** (start/end frames), Video 8 s 9:16.

## Modes
- **prompt** — output the 3 prompts + tips; the user runs them anywhere (Flow, Gemini, ChatGPT, Kling, Runway…).
- **build** — Claude in Chrome on the Flow project: Nano Banana images (0 credits) for 1 and 2 → video with start+end frames (**12 credits — ask first, he approved Flow credits for content**) → download via local receiver (`~/Desktop/posts-novembro-2026/_gerador/recetor.py`, port 8765) → edit: caption, voice (OmniVoice), music, one logo, end card (`_gerador/cenas/cenas.py` or ffmpeg). Effects: `vfx film`/`vfx closer` (skill video-fx).

## Ideas per brand
- D'Almeida Properties: a Cascais house assembling from paper, then "Quer vender? Comente CASA".
- D'Almeida Construção: a kitchen building itself layer by layer (pipes → cabinets → countertop).
- Membrane: a flat roof's layers (deck, insulation, membrane) stacking up.
- Earth Berry: açaí bowl toppings dropping in as paper cut-outs.

## Rules
AI illustration only — never claim it's a real project; no fake numbers; one logo; text added by Claude, never asked from the video model.

## Lighting
Never just write "cinematic". Name the light: see `~/.claude/skills/ad-director/references/lighting.md` (33 terms — high key, low key, Rembrandt, rim, golden hour, window light, practical, volumetric, chiaroscuro, teal & orange…). Pick 1–2 per shot.

## Edit mix
Not every video the same: some reels with transitions/effects (`vfx flash`, `vfx hit`, light leaks), some with plain normal cuts. Every post also carries a fact/news angle + a question that invites comments.
