---
name: local-video-mac
description: Make real AI video (people move, flames flicker, camera flies) LOCALLY on Rafael's Mac for $0 — Phosphene (mrbizarro/Phosphene, MIT Mac app) running Lightricks LTX-2.5 on Apple Silicon, text-to-video and image-to-video with sound. Use when Rafael wants "videos with life", "make this photo move", "create the video on my Mac", "free Higgsfield/Veo", or asks which local AI can make video. Also records what does NOT work here (Qwen 3.6 too big, WanGP/Openjutsu need NVIDIA) so nobody retries it.
---

# Local AI video on this Mac ($0)

Checked 2026-11-16 on Rafael's Mac: **Apple M5, 24 GB memory, ~220 GB free disk.**

## The tool: Phosphene (recommended)
- github.com/mrbizarro/Phosphene · ⭐411 · **MIT** · free Mac app (or one click via Pinokio). Site: phosphene.video.
- Engine: **LTX-2.5** (Lightricks). Text-to-video and **image-to-video with sound**, start & end frame, extend, lip-sync to your own voice. Runs M1–M5 from 16 GB; a video on a 16 GB Mac peaks at ~5.7 GB memory.
- On **24 GB** it makes LTX-2.5 video at the smaller sizes (full size needs 48 GB+), plus image editing and character training. Exact clip times per chip: phosphene.video/mac-requirements.
- Disk: setup 18 GB free, **LTX-2.5 ≈ 27.5 GB** download (once). Other models optional.
- Status: installed 2026-11-16 (see "Status" below).
- ⚠️ Skip **MiniMax H3** inside it: ~75 GB, and its licence excludes the EU, UK, South Korea and US (Portugal brands are EU).

## Status (2026-11-16): INSTALLED and working
Phosphene 5.0.28 (Mac app, Free plan) is installed; LTX-2.5 is downloaded ("Can make: ltx, image"). The studio runs a local HTTP API on a port in 8930–8999 (it was 8930); app code at `~/Library/Application Support/Phosphene/app/v5.0.28/`.

## Automating it (no clicks)
- CLI (stdlib Python, read and safe): `python3 "$HOME/Library/Application Support/Phosphene/app/v5.0.28/agents/phosphene_cli.py" status | jobs | video "<prompt>" --image photo.jpg --quality quick --seconds 5 [--wait --out DIR] | wait JOB | fetch JOB --out DIR`. Exit 3 = app not open. Path changes with each version — use `phosphene_cli.py servers` / `~/.phosphene/servers/*.json` to find it.
- MCP for Claude Code also exists (`agents/phosphene_mcp.py`; `phosphene_cli.py mcp-config` prints the line) — not added yet; adding it changes Claude Code's config, so ask first.
- Batch script for the D'Almeida posts: `~/Desktop/posts-novembro-2026/_gerador/videos.py` — crops each post's background photo to 9:16, queues an image-to-video job with a "camera and light only, add nothing" prompt, and `--recolher` saves finished clips as `video-5s.mp4` in each post folder. Options `--only DATE`, `--pagina properties|construcao`, `--qualidade`, `--dry-run`.
- Jobs run one at a time in Phosphene's queue and keep going if the script exits. No model-licence acceptance by tools: the person accepts in the app.
- iPhone "Phosphene Remote" is a **Pro (paid)** feature — skip.
- Settings: Hugging Face token / CivitAI key are optional (gated LoRAs only); Rafael pastes them himself. Recommended: turn off anonymous analytics (sends country/city).

## Licence of the video model (checked)
LTX-2.x Community License: free for any use **while the whole group's annual revenue is under US$10 million** (all Trinity companies counted together). Above that a paid licence is needed. Gemma text encoder stays under Google's licence.

## How we use it (brand rules still apply)
- Best honest use: **image-to-video from a real job photo** — the crew, the torch, the roof — so the place and people are real; the motion is AI. Prompt only small, true-to-life motion ("slow push-in, flame flickers, worker rolls membrane").
- Label AI-made clips as illustration when it matters; never present an AI clip as footage of a specific job, client or property, never invent results. No AI people standing in for real staff/clients. Drafts until Rafael approves.
- Finish with `capcut` / `herk-edit-kit` / Studio IA (captions, logo, music); camera moves on stills stay `trinity-motion`; study a reference with `rea-video`.

## Alternatives checked (same day)
| Option | Verdict |
|---|---|
| `dgrauet/ltx-2-mlx` (MIT, command line, same LTX-2.5) | Works on Mac and scriptable, but packs are big: 2.5 q4 ≈ 51 GB, q8 ≈ 75 GB. Use only if we need automation and Phosphene can't. |
| `james-see/ltx-video-mac` (MIT app) | Says **32 GB minimum** → not this Mac. |
| Qwen 3.6 (already in Ollama, 23 GB) | Reads text + pictures, **cannot make video**; on 24 GB it runs at 1.8 tok/s (too slow). |
| Gemma 4 (Ollama, 9.6 GB) | Fast here (≈23 tok/s) and can see pictures — fine as a free local "describer" (e.g. `rea-video` VLM via `http://localhost:11434/v1`). Not a video maker. |
| WanGP / Openjutsu / FramePack | NVIDIA only. |
| Open Higgsfield | Free screen, paid generations. |
