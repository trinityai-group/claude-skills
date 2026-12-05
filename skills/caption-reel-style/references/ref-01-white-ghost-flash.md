# Reference 01: "white ghost flash" + neon tutorial captions

- Source: instagram.com/reel/De4T_bWJX4k by @seezeeand_ (24 Oct 2026, 38 s, CapCut tutorial; a commenter says the original edit is @fynnhieber's). Sent by Rafael on 28 Nov 2026 ("nice one for we start").
- We could not download it: Instagram asked for a login and rate-limited us. Frames were grabbed from the player in the browser, without sound, so the music and SFX were not checked.
- Pattern only: we never reuse its footage or audio.

## What the edit does (0–7 s is the finished result, then a tutorial)
1. **Grade:** almost black-and-white, cool grey and slightly washed out. One small colour accent survives (the green goggle lens). Everything else is grey.
2. **Cuts:** very fast, about 0.5–0.6 s per clip (cuts at ~0.7, 1.3, 1.8, 2.4, 2.9 s …), with whip/motion-blur pushes between clips. Cut to the music beat.
3. **The trick, "white ghost flash":** for a few frames at the start of a clip, the person is cut out (CapCut *Remove BG → Auto removal*) on an overlay copy. The cut-out is pushed to almost pure white with Adjust (brightness/exposure way up, curves). The person glows white over the grey scene (4.9 s, 35.5 s), then the normal clip continues.
   CapCut steps shown: two clips → copy the clip → place it on the overlay at the same position → Remove BG (auto) → Adjust → copy the settings to the other clips.
4. **Captions (the tutorial text):** 2 short lines, max ~3–4 words a line, bold condensed UPPERCASE with a **neon glow**. One keyword per line in a strong colour (green / red / cyan); the rest is white. Small, centred, under the subject's face, never across it. They change every ~1 s, in time with the voice/beat.

## How we make it ($0, our tools)
| Piece | Our way |
|---|---|
| B&W grade + one accent | `vfx bw` (or ffmpeg `hue=s=0` + curves); keep the accent with a colour key only if it's real in the shot |
| Whip / blur pushes | `vfx closer`, `vfx distortion`, or HyperFrames transitions (`video-fx/references/17-effects.md`: zoom-through, whip) |
| Cut on the beat | `vfx beats musica.mp3` → cut list |
| Person cut-out | `personfx in.mp4 mask.mp4 --fx mask` (person-spotlight) or `embedded-captions` matte |
| White ghost flash | **not in `vfx` yet.** Today's `vfx silhouette` makes people *black* on a light background, and this needs the opposite. Build: overlay = mask × (frame with exposure +2 / curves to white) + soft glow, shown for 3–6 frames at each chosen cut, + a quiet whoosh (`real-sfx`). Add it as `vfx ghost` the first time we use it. |
| Neon captions | `embedded-captions` identity `neon` / `velocity`, or our caption layer: white bold condensed caps + coloured keyword + outer glow, 2 lines max, 15–65 % frame height |

## Where it fits us
- **Membrane / D'Almeida Construção:** crew on a real job, grey site, the worker flashes white on the cut that shows the finished roof. Real footage only, one job per post.
- **Earth Berry:** surf/skate clips; the surfer flashes white on the beat; accent colour = the açaí purple.
- **Rafael personal:** a calm version. One ghost flash on the hook, not on every cut.

## Rules it adds to our style
- The ghost flash is the "earned peak": 1–3 times in a reel, never on every cut.
- Grey world, one colour: the accent colour only on the keyword and, if real, one object in shot.
- Captions short and loud (2 lines max), and never on the face.
