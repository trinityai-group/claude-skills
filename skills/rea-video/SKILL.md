---
name: rea-video
description: Reverse-engineer any video shot by shot — was each shot filmed, AI-generated, 3D, coded/template or a screen recording — plus captions, stickers, cuts, voice/music/sound effects and a plan to remake it. Free and local (JuneYaooo/rea-video, Apache-2.0); writes a report and an open VIDEO.md pack. Use when the user sends a reference reel/ad and asks "how was this made", "is this AI", "como fizeram este vídeo", "quero um igual", "remake this for Membrane / Earth Berry / D'Almeida". Deeper than `watch` (which is pacing + hook); feed the result into trinity-motion, remotion, capcut, herk-edit-kit.
---

# rea-video (video reverse-engineering, $0)

Upstream: github.com/JuneYaooo/rea-video · ⭐9.1k · **Apache-2.0** (free to use, also commercially).
Installed 2026-11-16: repo `~/projects/rea-video`, own Python env `.venv`, global command `/opt/homebrew/bin/rea-video`.
Tested here: a 19 s sample → 10 shots in ~75 s, no key, no cost.

**Full workflow = the upstream skill. Read it before a real breakdown:**
`~/projects/rea-video/skills/rea-video/SKILL.md` (Chinese; its `references/*.md` cover review, taxonomy, audio, remake, output template). English docs: `~/projects/rea-video/docs/cli.md`, `docs/decompose.md`, `docs/videomd.md`; Portuguese readme: `i18n/README_pt.md`.

## Quick use
```bash
rea-video memory                                        # saved preferences
rea-video decompose ref.mp4 -o out/ref --lang en        # no key needed (pt not supported: en or zh)
rea-video summary out/ref/breakdown.json                # note: the json file, not the folder
rea-video review out/ref/breakdown.json                 # then look at each uncertain shot yourself and `apply-review`
```
Outputs in `out/ref/`: `report.html` / `report.md` (for the user), `VIDEO.md` + `video/` (for agents — read this, not the raw json), `storyboard.jpg`, `shots/`, `stems/` (voice / music split), `breakdown.json`.

Getting the video: a local file. For a reel link use the existing free tools (yt-dlp / `watch` skill) to download first.

## Our rules on top of upstream
- **$0 only.** Run **without** `--vlm` and without an `--env-file`: Claude looks at the shot images itself (`review` → `apply-review`), which upstream measured as *more* accurate than a paid vision model. Never set `REA_VLM_*` keys without asking.
- ⚠️ **`remake-run`, `remake-plan` → capsule-cinema, and ChatCut are paid generation** (upstream says "会计费" = it bills). Do not run them. Remake with our own free stack instead: real photos + `trinity-motion`, `remotion` / `hyperframes-media` for coded shots, `capcut` / `herk-edit-kit` for the edit, VoiceStudio / edge-tts for voice.
- First run of some features downloads models to `~/.cache/rea-video/models` (voice/music split ~215 MB; optional speech-to-text `sherpa-onnx` ~160 MB — not installed; add with `uv pip install --python ~/projects/rea-video/.venv/bin/python sherpa-onnx` if needed).
- **Honesty:** every verdict needs evidence; without a vision pass confidence is low — say "to confirm (leans AI 70%)" rather than a firm answer. Tell the user in plain words.
- **Learn the pattern, don't clone the video.** Copy structure (hook, pacing, shot types, caption style) — never someone's footage, music, face, logo or script. Brand rules still apply: real photos of real work, no invented numbers, draft-first posting.

## Update
```bash
git -C ~/projects/rea-video pull
```
Editable install, so the command updates with the repo; if dependencies change: `cd ~/projects/rea-video && uv pip install --python .venv/bin/python -e ".[ocr]"`.
