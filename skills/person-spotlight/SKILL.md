---
name: person-spotlight
description: Person Spotlight — our own free, local video effect for real clips - finds the people in every frame and keeps them in colour while the rest goes black & white (spotlight), or blurs the background (blur), or exports a mask video for an editor (mask). Runs on this Mac's Apple GPU, no key, no cost, nothing in the picture is invented. Use when Rafael asks for "people in colour, rest black and white", "destacar o trabalhador / a equipa", "spotlight effect", "blur the background of a video", a person mask for CapCut, or a hero look for job/team/lifestyle reels for Membrane, D'Almeida, Earth Berry, Trinity.
---

# Person Spotlight (our code, $0, runs on this Mac)

Built 2026-11-16 as the Mac-friendly piece of what Openjutsu does (follow people in a video) — without generating or replacing anything. Our own script, so it can be used in our products.

## Use
```bash
personfx in.mp4 out.mp4 --fx spotlight                      # whole clip
personfx in.mp4 out.mp4 --fx blur --start 3 --seconds 8     # part of a clip
personfx in.mp4 mask.mp4 --fx mask                          # white = person, for an editor
```
`personfx` = `/opt/homebrew/bin/personfx` → `~/.claude/skills/person-spotlight/person_fx.py`, run with the Python that already has torch (`~/projects/dalmeida-videos/.venv`, shared with Trinity Motion). Model: torchvision DeepLabV3-ResNet101 (BSD; weights download once from pytorch.org, ~240 MB). Audio is copied from the original. Output: H.264 MP4, same size and frame rate.

Speed measured on this Mac (Apple M5): 1080×1920 clip ≈ 15 s of work per 1 s of video (6 s test → ~90 s; a 40 s clip ≈ 10 min). Run long clips in the background.

## What it's good for (per brand)
- **Membrane / D'Almeida Construção:** the crew in hi-vis colour against a grey site — "real people, real work" hero shot for intros, S3/S4 story posts (`brand-story-content`), credibility creatives (`ad-angles` #2).
- **Earth Berry:** the surfer/skater/customer in colour, beach desaturated; or `blur` for a portrait look on counter clips.
- **D'Almeida Properties / Trinity:** `blur` for talking-head clips shot in a busy room; `mask` to put captions *behind* the person in CapCut / Studio IA / Remotion.

## Limits (say them plainly)
- Finds **people only** — not tools, vans, bowls or roofs.
- Edges are soft; small or far-away people can flicker; a person half hidden may drop out for a few frames. Always watch the result before posting.
- Very dark or already black & white footage shows little difference.
- It does not remove, replace or relight anything (that is Openjutsu on an NVIDIA machine — see `openjutsu`).

## Rules
- Real clips of our own work/people only; people shown have agreed to be in brand content.
- The effect is a look, not a claim — it never changes what the work is. Drafts until Rafael approves.
- Finish: logo/captions/music with `capcut`, `herk-edit-kit`, Studio IA; camera moves on photos with `trinity-motion`; keep files for phone under 30 MB (`ffmpeg -crf 26`).

## Ideas for next versions (not built)
Colour-pop for one chosen colour (brand gold / berry purple) · sharper edges with a matting model · captions-behind-person preset · a button in Viral Studio.
