---
name: vox-explainer
description: One idea in → a finished narrated explainer in the "Vox" editorial style (paper collage / diorama look, maps, highlighted documents, kinetic labels), with a researched + fact-checked script, a free local voice and the final cut assembled in-session. Use when the user asks "explica isto como a Vox", "explainer", "vídeo explicativo", "porque é que X acontece" for D'Almeida, Membrane, Earth Berry or Trinity. Written by us (2026-11-17), $0.
---

# Vox-style explainer ($0)

Why it works: a question the viewer wants answered + visible evidence on screen (documents, maps, charts) → people watch to the end.

## Pipeline (all free)
1. **Question** — one curiosity question, not a topic. "Porque é que as casas sobem e as vendas caem?" not "mercado imobiliário".
2. **Research + fact check** — WebSearch (standard) for every number; keep `fonte` per claim; prefer the official source (INE, Banco de Portugal, Stats NZ, MBIE). A number with no source is cut. Write a `factcheck.md` (claim → source URL → date).
3. **Script** — 45–90 s, 6–10 beats: hook question (≤3 s) → context → 2–4 evidence beats (each = one number or one document) → the "so what" → answer → close ("Comente X"). Short sentences, pt-PT for Portugal brands, NZ English for Membrane.
4. **Look (pick one)**
   - *Editorial collage*: cut-out photos with torn-paper edges, newsprint texture, highlighter strokes, red circles/arrows, map pins. Stills from Flow (Nano Banana, 0 credits) / Gemini / ChatGPT: "paper collage, cut-out photo with white torn border, on aged newsprint background, flat lay, no text".
   - *Paper diorama*: layered cardboard scene (houses, cranes, people) shot like a miniature; same tools.
5. **Voice** — OmniVoice local clone (`~/Desktop/posts-novembro-2026/_gerador/mg/omni_say.py`, venv `mg/.venv-omni`, pt-PT reference `mg/voz-teste/ref-raquel.wav` / `ref-duarte.wav`) — human-sounding, free. Fallback edge-tts (`mg/.venv-tts`, pt-PT-RaquelNeural/DuarteNeural). Check with faster-whisper that the voice says the script (≥0.85 match).
6. **Assemble** — HyperFrames (`~/projects/herk-edit-kit`, `npx hyperframes render`). Reuse `_gerador/mg/mg.py` (stat count-ups, lists, bars, word-by-word captions, CTA) and `_gerador/cenas/cenas.py` (one clip per beat). Add collage motion: pieces slide in with slight rotation, paper "pop" (scale 0.9→1, back.out), highlighter wipe (scaleX), pin drop on maps. Effects: `vfx flash`/`vfx film` (skill video-fx). Music at −18 dB under voice.
7. **QA** — frames at each beat (text fits, one logo), whisper check, sources on screen as small "Fonte: …".

## Rules
- Never invent numbers or quotes; say the period ("2.º trimestre de 2026").
- AI images are illustration — never present as a real client/property/job.
- One logo on screen at a time.

## Example (D'Almeida Properties)
Q: "Porque é que as casas sobem e as vendas caem?" → beats: hook · +16,5% (INE Q2 2026) · 40.142 vendas −6,4% · 2.445 €/m² · 3 porquês · "negociar com dados" · Comente CASA.

## Lighting
Never just write "cinematic". Name the light: see `~/.claude/skills/ad-director/references/lighting.md` (33 terms — high key, low key, Rembrandt, rim, golden hour, window light, practical, volumetric, chiaroscuro, teal & orange…). Pick 1–2 per shot.

## Edit mix
Not every video the same: some reels with transitions/effects (`vfx flash`, `vfx hit`, light leaks), some with plain normal cuts. Every post also carries a fact/news angle + a question that invites comments.
