---
name: trinity-motion
description: Trinity Motion — our own free, local rebuild of what Higgsfield sells (camera-motion presets on one photo, VFX presets, brand presets, batch reels), reverse-engineered from its public features only. Use when someone wants Higgsfield-style moves ("dolly zoom", "crash zoom", "orbit", "drone push"), a 3D/parallax clip from a real photo, cinematic B-roll for Membrane / Earth Berry / D'Almeida / Trinity, or asks "can we do what Higgsfield does without paying". Lives in Trinity Viral Studio (our code, usable in products).
---

# Trinity Motion (Higgsfield features, rebuilt free)

Studied 2026-11-13 from Higgsfield's public pages and reviews only (feature names, what each does).
We copy **ideas and behaviours**, never their code, models, prompts, presets files, UI or assets.

## Where it lives
| Piece | Path |
|---|---|
| Engine (CLI) | `~/projects/trinity-viral-studio/engine/motion.py` |
| Camera presets (Blender) | `engine/motion_shot.py` |
| Depth (Depth Anything V2 Small, Mac GPU/MPS) | `engine/depth_one.py`, run with `~/projects/dalmeida-videos/.venv/bin/python` |
| Studio UI | Viral Studio → page → **4 · Motion** (preview `viral-studio`, http://localhost:8790) |
| Depth cache | `~/.cache/trinity-motion/<sha1>_depth.png` (per photo content) |

CLI: `python3 engine/motion.py --photo x.jpg --preset dolly_zoom --seconds 4 --aspect 9:16 --logo logo.png --out dir`
→ prints `{"video","cover","preset","seconds"}`. ~1–2 min per 4 s clip on this Mac (first run loads the model).

## Feature map: Higgsfield → ours
| Higgsfield | What it does | Ours (free, local) | Status |
|---|---|---|---|
| Camera Motion presets (70+: dolly, crash zoom, FPV, orbit…) | animate one image with a named camera move | photo → depth → displaced plane in Blender → keyframed camera path. Presets: `dolly_in`, `dolly_out`, `crash_zoom`, `dolly_zoom` (vertigo: lens 38→52 while pulling back), `orbit_left/right`, `crane_up/down`, `drone_push`, `parallax_sway` | ✅ 10 built |
| Mix / stacking moves | combine two moves | chain keyframes in `P` (e.g. crane_up + orbit) | next |
| Image → video with AI motion (people move, water flows) | generative video model | **not free on this Mac** (needs NVIDIA). Options: RunComfy (paid, ask first), free HF Spaces quota, Rafael's Google Flow/Veo by hand | ❌ by design |
| VFX presets (flash, glitch, light leaks, disintegrate…) | effects over a clip | ffmpeg / WebGL overlays: flash, light leak, film grain, glitch, speed ramp. No fake explosions on real work | next |
| Soul (realistic image model) | generate photoreal people/scenes | **don't**: brand rule = real photos of real work/people. Free local image gen exists (DiffusionBee, Draw Things) for backgrounds only | ⛔ policy |
| Soul ID (same face across shots) | persistent AI character | not for our brands (fabricated people). Skip | ⛔ policy |
| Speak / lip-sync avatars | talking AI person | skip (no fake spokespeople). Real team video + Studio IA subtitles instead | ⛔ policy |
| Upscale | sharper output | ffmpeg lanczos now; Real-ESRGAN local later | next |
| Presets per brand | one-click look | brand logo + colours + font from `engine/brands.json` | ✅ logo; font/colour next |
| Batch / "make 10 variations" | many clips from one image | loop presets over one photo (CLI) | ✅ via CLI |

## "Open Higgsfield" repos — checked 2026-11-16, none replaces this
| Repo | What it really is | Verdict |
|---|---|---|
| `wide-trace/open-higgsfield` (⭐6k, **no licence**) | A Next.js "studio" screen (one prompt bar, 38 hosted models, gallery). The studio is free; **every generation needs your own paid platform key**. Reel's "US$0" = the screen, not the videos. | Skip. Not $0, no licence (reference only). Same idea as `~/projects/Open-Generative-AI`, which is better for us because it has a free **local** image engine. |
| `D3voz/openjutsu` (⭐2.4k, MIT) | Local character/object swap in video (replace the person, change clothes/background) on ComfyUI + MiniMax H3. | Skip. **NVIDIA GPU only** (won't run on this Mac) and swapping people is against our real-people rule. Only its object remove / background change would be legitimate — on a rented GPU, ask first. |
| `jutsuhq/open-source-higgsfield` (CC0 list) | Index of 119 open Higgsfield-style projects (ComfyUI challenge). | Bookmark for ideas; almost all need NVIDIA. |

Both now have their own skill + clone (added on Rafael's request 2026-11-16): `open-higgsfield` (studio runs locally; generations paid) and `openjutsu` (reference only until an NVIDIA machine exists).

Free on this Mac stays: Trinity Motion (camera moves on real photos) + Open-Generative-AI / DiffusionBee / Draw Things (local images).

## Honesty + brand rules (non-negotiable)
- Only what is in the real photo moves. Never present a parallax clip as drone footage of a job we did unless it is that job's photo.
- No invented numbers/claims on overlays ([[no-fabricated-numbers]]). Earth Berry: logo on every video, futuristic font, real people. Membrane: Playfair two-tone + gold. D'Almeida: crest + AMI 27933 on property reels.
- Draft-first: clips are drafts; posting needs Rafael's go-ahead (D'Almeida Construção is the only autonomous one).
- $0: no credits without asking (RunComfy, Higgsfield, Apify).

## Tuning notes (from building it)
- Plane = photo aspect, 2 units high; displacement strength 0.5; camera distance fills the frame for the output shape (`D`), with margin so orbits/sways never show edges.
- Strong foreground objects (a spoon, a person close to camera) give the best 3D; flat facades give little parallax — use dolly/crash zoom there.
- Phone screenshots with baked-in Instagram text move with the photo — use clean originals.
- Send files to Rafael's phone under 30 MB (re-encode with `-crf 26`).
