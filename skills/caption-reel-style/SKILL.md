---
name: caption-reel-style
description: Guideline for talking-head reels where the captions ARE the edit — a big word behind the speaker's head, small word-by-word captions in front, words landing on the exact frame of the voice, a slow virtual camera, a sound on every move, and a style file that grows after every round of notes. Use for any talking-head / face-to-camera reel for Membrane, D'Almeida, Earth Berry, Trinity or Rafael's personal pages, for "word behind my head", "captions like that reel", "caption style", "legendas atrás da cabeça", or when Rafael sends a reference reel with fancy captions. Idea from Shaan Johari's (@viashaan) Notion guide "How I edited my captions reel with AI" (read 2026-11-28); rules rewritten in our own words, built on our free tools.
---

# caption-reel-style — the captions are the edit

Source idea: Shaan Johari, @viashaan, "How I edited my captions reel with AI" (Notion, read 28 Nov 2026). He filmed a few takes; Claude Code built the whole reel as code: the cut, every caption, the sound. We keep the method and use our own $0 tools. His exact prompt is his; below is our own version.

## Our toolchain ($0, all on this Mac)

| Job | His tool | Ours |
|---|---|---|
| Whole edit as code | Claude Code + Remotion | Claude Code + **`embedded-captions`** (HyperFrames engine, matte occlusion built in) or `remotion` |
| Cut the person out of every frame | BiRefNet (rembg) | `embedded-captions` `prepare.sh` matting (rembg/u2net) · or `personfx in.mp4 mask.mp4 --fx mask` (`person-spotlight`) · rembg `birefnet-portrait` if edges look chopped |
| Every word + its time | Whisper | faster-whisper / local Whisper (inside `embedded-captions` `transcribe.cjs`) |
| Word lands on the voice | waveform check | snap each word start to where the audio gets loud (Whisper starts words ~0.1 s early) · `earshot` to score sync |
| Sound on every move | his own SFX libraries | **`real-sfx`** + our library `~/projects/trinity-dash/assets/sfx` (CC0/MIT) |
| Clean voice | Adobe Podcast | ffmpeg `afftdn` + `loudnorm` (−14 LUFS, as in `house-style-editor`); Adobe Podcast free tier only if Rafael wants |
| Swap the room | Beeble (paid) | ❌ **Don't.** Paid, and our brand rule: never change how real work or real places look. Use `personfx --fx blur` or the real location. |

## The recipe (one reel)

1. **Film right.** Vertical, 5–30 s, face to camera, **space above the head**, light on face and hair (a clean edge round the head is what sells it).
2. **Words first, then check.** Transcribe with word times, show Rafael the line in one go, fix brand names (Membrane Roofing Systems, D'Almeida, Earth Berry, Trinity), flag anything that looks misheard. **Wait for his OK.** A fixed word keeps the time of the word it replaces.
3. **Snap timing.** Move each word start to the audio onset. 3 frames late is felt even if nobody can say why.
4. **Cut-out.** Soft alpha mask of the person on every frame from the big word on (keep hair edges soft).
5. **Stack every frame, back to front:** background → **big word** → person → **small captions** in front. Optional: a gentle virtual camera move (slow push or drift) through the whole stack so text sits in depth, not flat on the glass.
6. **Big word** (one per line, the word that carries it — a number, the product, the problem): heavy condensed capitals (e.g. Anton), ~85% of frame width; the top of the head covers a bit over half the letter height and at least ~15% of the letters, but stays readable. Pops in on the spoken frame: 80% → 100% over ~6 frames with a ~5% overshoot. Never wider than the frame. Not captioned twice.
7. **Small captions:** clean bold sans (e.g. Inter Bold), ~7% of frame width, soft dark shadow, max 3 words at a time, split at natural breaks, each word appears on its start time, group stays until the next starts. Above the big word, never on it.
8. **Sound:** a quiet tick/whoosh on each word or move that animates, placed on its frame, under the voice and music (`real-sfx`).
9. **Export** H.264, same size/fps/colour as the original, original audio back on. Save one PNG still with the big word showing for a quick check.
10. **Storyboard → render → notes.** For longer reels: one still per line first, then the full render (long renders in the background), then notes.

## Style rules (the part that takes time)

- **Steal from 3–5 reels you love.** Screen-record them, drop them in the project folder, break each one down (fonts, sizes, how words enter/leave, placement, what moves) with `watch` / `rea-video`, then take one bit from each.
- **Two fonts, not ten.** One clean font for most words, one bold/expressive for the word that matters.
- **Colour means something.** Most words one colour (white); the brand accent only on the one word per line we want remembered.
- **Depth beats flat.** Some words behind, some in front, a little camera movement.
- **Stay out of Instagram's way.** Text between ~15% and 65% of frame height; nothing in the bottom third (caption area) or on the right-side buttons.
- **Embed is scarce.** One big word behind the head per line or per beat, not every word (same rule as `embedded-captions`).
- **True words only.** Captions show what was actually said; no invented numbers or claims (see `content-psychology`, `ad-angles`).

## Reference reels (read before planning)
- `references/ref-01-white-ghost-flash.md`: B&W fast cuts + a white glowing cut-out of the person flashed on a cut + 2-line neon caps captions with one coloured word (Rafael's pick, 28 Nov 2026: "nice one for we start").
- Membrane reel ideas (layer-by-layer cutaway explainer, robot "met this guy on site" joke, ghost flash): `~/Desktop/membrane roofing system- plan /MEMBRANE-IDEIAS-REELS.md`.
Add each new reference Rafael sends as `references/ref-NN-<name>.md` (what it does, how we make it at $0, which rules it adds).

## Notes loop (how the style grows)

1. Watch each version with sound on. Give notes like to an editor, on the exact moment: "0:04 'roof' comes in late", "make 'leak' bigger and behind the head".
2. Change only what the note asks; re-export + new still.
3. **When something lands, write it down** as a rule in `brand-styles/<brand>.md` (in this skill folder). Read that file before every new caption reel for that brand, so the style builds up instead of starting from zero.
4. He took 5 rounds of notes to reach his style; expect the same.

Optional note tool: his free "Cut Notes" page for leaving notes on exact frames — https://claude.ai/artifact/MT1f2EmNmXK4tVbbg7ickQ (his artifact; reference only).

## Per brand (starting points — confirm with Rafael, then save in brand-styles/)
- **Membrane Roofing Systems (NZ):** big word = the problem or the result (LEAK, 20 YEARS, FLAT ROOF); real job footage only (one job per post, no AI images as our work).
- **D'Almeida (PT):** captions in Portuguese; big word in PT; follow `house-style-editor` for the rest of the chain.
- **Earth Berry:** playful, accent colour from the brand; big word = the product (AÇAÍ).
- **Rafael personal (LinkedIn/X):** English, calm, white + one accent; never mention Trinity.

## Checks before handing over
- [ ] Words checked by Rafael before render
- [ ] Every caption on its spoken frame (watched with sound)
- [ ] Big word readable, head overlaps it, not wider than frame
- [ ] Nothing in bottom third / right buttons
- [ ] SFX quiet, under the voice; voice ~−14 LUFS
- [ ] Colours match the original; still PNG saved
- [ ] New rules saved to `brand-styles/<brand>.md`
- [ ] Nothing posted without Rafael's yes
