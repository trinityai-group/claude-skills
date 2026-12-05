---
name: visual-style-builder
description: Drop in a reference reel or video and get its visual style as a style card - pace (cuts per minute, shot length), layout, framing, text colour and type, subtitles, B-roll, transitions, lighting, colour grade and sound - then a "we copy" column for one of our brands. Use when Rafael sends a reel and says "make ours look like this", "copy this style", "visual style builder", "analisa o estilo", "quero esse estilo", or before editing a reel from a reference. Our own code, $0, local.
---

# Visual Style Builder

Drop a reel and get its layout, pace, text colour, B-roll, transitions, lighting, subtitles, framing and grade.

**Two ways:**
- **Full app (best):** KallawayContent/visual-style-builder (MIT). It is cloned at `~/projects/visual-style-builder` and runs locally with Apple Vision, Robust Video Matting and faster-whisper. It measures 11 style parts and exports a style guide.
  - **Installed 2026-11-28** (Rafael ran `./setup.sh`; full version with PyTorch). Start: `~/projects/visual-style-builder/start.sh` (or the Desktop icon) → http://127.0.0.1:5190.
  - Use it when it is set up. Check with `ls ~/projects/visual-style-builder/.venv`.
- **Quick version (this skill, works now):** `style_scan.py` plus Claude reading the frames.
  - This is our own code. The idea of a short, saved style note per reference also comes from niravjadatiya/ai-video-editor-claude-skill and nopefallacy/vertical-video-editing-skills (both MIT). We used ideas only, no code.

## Steps

1. **Get the video.**
   - It may be a local file, or a link that `yt-dlp` can download: `yt-dlp -o ref.mp4 <url>`.
   - Instagram usually needs a login. If yt-dlp is refused, ask Rafael for the MP4 (save from the app or screen-record it).
   - Or read frames in the in-app browser: seek the `<video>` with `currentTime`, then `zoom` screenshots. That is how `Det_44sBsPY` was read.
   - Never sign in for him.
2. **Measure:**
   ```bash
   python3 -I ~/.claude/skills/visual-style-builder/scripts/style_scan.py ref.mp4 <out_dir>
   ```
   It writes:
   - `scan.json`: cuts, cuts per minute, shot lengths, cuts in the first 3 s, brightness, contrast, saturation, warm or cool, and the 5 main colours.
   - `shots/`: one frame per shot.
   - `sheet.jpg`: all the shot frames on one page.
   - `STYLE-CARD.md`: a draft card with the measured lines filled in.

   Lower `--scene` (for example 0.2) for soft cuts. Cuts count hard changes only, so punch-ins on one take don't count. Look at the sheet for those.
3. **Look.** Read `sheet.jpg`, plus 2 or 3 shot frames at full size, and fill the rest of the card yourself: layout, framing, type, subtitles, B-roll, transitions, lighting.
   - For words, voice and hook detail, also run `rea-video` or `watch` (frame-level, transcript).
   - Write only what you see. If something can't be seen, write "not visible".
4. **Map it to the brand.** Fill the "We copy for <brand>" column with our tools. Drop anything that breaks a brand rule:
   - Membrane: one job per post, real footage, gold accents, no wood.
   - D'Almeida: crest only.
   - Never present AI as real work.
5. **Save** the card where it will be used again:
   - Talking-head caption styles: `~/.claude/skills/caption-reel-style/brand-styles/<brand>.md`.
   - Other styles: `<project>/styles/<name>.md`, next to the reel plan.

   A card is a draft until Rafael approves a cut made with it.

## Rules
- Copy the **principles**, never their footage, logos, music, words or numbers.
- No paid tools. Shorty (shortyedit.com) does this for money, and we don't use it.
- Score the final edit with `content-psychology` (needs 8/10 or more) before posting. Nothing is posted without Rafael's yes.
