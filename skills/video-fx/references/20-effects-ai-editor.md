# 20 talking-head effects "made by Claude" (reference, 28 Nov 2026)

- Ref: instagram.com/reel/Det_44sBsPY (@taki.gpt, 19 Oct 2026, 60 s). A comment-for-the-guide lead magnet ("Comment Edit"): drop a raw clip, give one prompt, get it edited.
- Frames grabbed in the browser; no audio checked. Names only; the recipes are ours.
- **Format worth copying:** each effect is labelled on screen as "NN · Effect Name" under a fixed "20 Video Effects Created by Claude" header. Captions are one word at a time, bold white with a dark outline, at chest height. A progress line runs at the top, and the end is a checklist ("12 / 20 effects").

| # | Effect | What it looks like | Ours |
|---|---|---|---|
| 1 | Orbit | camera circles the speaker | `17-effects.md` orbit (trinity-motion orbit on a still / HyperFrames) |
| 2 | **Chat Takeover** (new) | screen becomes a Claude chat window; the speaker's clip plays inside the chat bubble | HyperFrames: chat UI card, clip as `<video>` inside a message, typing dots |
| 3 | **Frame Escape** (new) | the speaker sits in a tilted photo frame and breaks out of it over a dark background | `personfx --fx mask` + frame card behind, matted person in front (`embedded-captions` matte) |
| 4 | **Snap Zoom** (new) | hard 1-frame punch-in on a key word | `vfx closer` with no ease (cut, not a zoom) |
| 5 | Checklist Pop | ticks pop on a list beside the speaker | `17-effects.md` checklist |
| 6 | Headline Storm | news-headline cards fly in around the head | `17-effects.md` headline wall |
| 7 | **Zoom Portal** (new) | a round picture-in-picture of the next shot grows from a corner to full screen | ffmpeg/HyperFrames circle mask scaling 0.2 → 1 |
| 8 | Growth Curve | a grid and rising line chart behind the speaker (matted) | `17-effects.md` chart grow + matte |
| 9 | **Studio Reveal** (new) | lights switch on around the speaker, "ON AIR" sign, soft-box glow | matte + generated studio plate + light-on flicker + SFX |
| 10 | **B-roll Overlay** (new) | a screen recording fills the top half, the speaker framed small | split layout (B-roll top, speaker bottom) like the MuseTalk note |
| 11 | Paper Cutout | speaker cut out with a white sticker border on a bold shapes background | `17-effects.md` paper cut + `paper-cut-motion` |
| 12 | Dolly Zoom | background stretches while the face stays the same size | `17-effects.md` vertigo / trinity-motion dolly zoom |
| 13 | Magazine Cover | the frame becomes a magazine cover with masthead | `17-effects.md` cover story |
| 14 | Liquid Glass | a glass lens or pill refracts part of the frame | `17-effects.md` glass type; `glass-dock-sidebar` recipe |
| 15 | Zoom Through Cut | push into an object and come out in the next shot | `17-effects.md` zoom-through cut |
| 16 | Green Screen | speaker matted onto a city skyline/background | `17-effects.md` green screen (personfx mask) |
| 17 | Frame Break | speaker overlaps the edge of a frame | `17-effects.md` frame break |
| 18 | Digital Zoom | crop-zoom with viewfinder corners | `17-effects.md` digital zoom |
| 19 | Phone Mockup | clip inside a phone | `17-effects.md` phone mockup |
| 20 | Checklist | end recap list with ticks | `17-effects.md` checklist |

**New for us:** 2, 3, 4, 7, 9, 10. Build each the first time a reel needs it, add it to `vfx`, and log it here.
**Use for:** Rafael's personal "AI tools" reels, Trinity, and a Membrane explainer (Studio Reveal for a "meet the roofer" intro, B-roll Overlay for a job time-lapse over the talking head).
