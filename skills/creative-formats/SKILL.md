---
name: creative-formats
description: Five scroll-stopping ad formats with ONE locked style and ONE locked character across every beat - Claymation, Paper Animation, Song-Style Ad (micro music video with an original song), Talking Object (a product, ingredient, tool or organ with a face and voice) and Skeleton Ads ("what happens if you ___" progression with a recurring 3D skeleton). Each gives a numbered style menu + ready prompts + edit plan. Use for "/claymation", "/paper-animation", "/song-style-ad", "/talking-object", "/skeleton-ads", "anúncio criativo", "formato diferente". Our own write-up (2026-11-17), $0 for images.
---

# Creative Formats (5)

Common rules: lock **style sheet** + **character sheet** first (one image each, reused as reference in every shot) → 4–8 shots → text, voice, music added by Claude in the edit (never ask the video model for text) → one logo → CTA "Comente X". AI = illustration; no fake claims. Shot images: Flow Nano Banana (0 cr) / Gemini / ChatGPT; motion: Flow "Animar" (12 cr per 8 s, ask before). Edit with `~/Desktop/posts-novembro-2026/_gerador/cenas/cenas.py` (one clip per beat, captions, chips, voice, CTA).

## 1 · Claymation (/claymation)
Style menu: 1) Aardman plasticine, matte, thumbprints 2) Glossy toy-clay, pastel 3) Dark moody stop-motion 4) Chunky kids-TV clay 5) Mixed clay + real background.
Prompt core: "stop-motion claymation, handmade plasticine with visible fingerprints, miniature set, soft studio light, [CHARACTER] doing [ACTION], 9:16, no text".
Idea: Membrane — a clay roofer patching a leaking clay roof; D'Almeida — clay house getting keys.

## 2 · Paper Animation (/paper-animation)
Style menu: 1) Torn-paper collage 2) Layered cut-paper diorama 3) Origami 4) Newsprint editorial 5) Kraft-paper craft. See skill `paper-cut-motion` for the build-yourself version.

## 3 · Song-Style Ad (/song-style-ad)
Micro music video (15–30 s): we write an **original** short song (hook line ×2, 2 short verses, product name in the hook). Music: only licensed tracks (Pixabay/YouTube Audio Library/FMA CC-BY) or a song we generate with a tool whose licence allows commercial use — ask before any paid generator. Never imitate a real artist's voice or melody. Cut on beats with `vfx beats` (skill video-fx); lyrics as kinetic captions.
Example hook (Earth Berry): "Açaí na Caparica, sol no prato, Earth Berry!"

## 4 · Talking Object (/talking-object)
Give the object a face (eyes + mouth on the product, Pixar-like) and a first-person voice (OmniVoice clone or edge-tts). Structure: "Olá, sou o [OBJETO]…" → problem from its point of view → tip → CTA.
Ideas: a leaking terrace drain complaining (D'Almeida Construção); a membrane roll bragging about 20 years in NZ sun (Membrane — only claims we can prove); a façade insulation board.

## 5 · Skeleton Ads (/skeleton-ads)
One recurring stylised 3D skeleton (same look every shot) in a "what happens if you ___" progression: day 1 → week 1 → month 1 → year 1, each a shot with a counter label added in edit. Pair with the X-ray hit (skill video-fx) for the reveal.
Ideas: "O que acontece se ignorares uma infiltração" (stain → mould → rotten beam → big bill) — consequences must be generally true, no invented costs.

## Output each time
`formato.md`: style pick, character sheet prompt, shot list (timecode, prompt image, prompt motion, on-screen text, voice line), music note, CTA.

## Lighting
Never just write "cinematic". Name the light: see `~/.claude/skills/ad-director/references/lighting.md` (33 terms — high key, low key, Rembrandt, rim, golden hour, window light, practical, volumetric, chiaroscuro, teal & orange…). Pick 1–2 per shot.

## Edit mix
Not every video the same: some reels with transitions/effects (`vfx flash`, `vfx hit`, light leaks), some with plain normal cuts. Every post also carries a fact/news angle + a question that invites comments.
