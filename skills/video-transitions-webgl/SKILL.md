---
name: video-transitions-webgl
description: Shader transitions between videos (or images) on a website — circle reveal, diagonal stripes, rotating wipe — on a full-screen WebGL stage with buttons or autoplay. One self-contained HTML template (three.js from CDN, cover-fit, iOS-safe muted autoplay, reduced motion = straight cut). Use for a hero video carousel, project/listing showcases (real job clips, property walkthroughs), "video slider with cool transitions", "WebGL video transition". Based on akella/videoTransitions (Codrops, MIT).
---

# Video transitions (WebGL)

Two textures on one full-screen plane: `uFrom` (playing clip) and `uTo` (next clip). A transition shader blends them as `uProgress` goes 0 → 1.

Template: `templates/video-transitions.html` — tested 2026-12-05, all three effects, no console errors.

## Use it
1. Copy the template; put clips in `videos/` and edit the `<video>` tags (2+ clips; buttons use `data-go="<index>"`).
2. **Tune here** block: `EFFECT` = `'circle' | 'stripes' | 'spin'`, `DURATION` seconds, `AUTOPLAY` seconds between switches (0 = click only).
3. Images work too: replace `VideoTexture` with `new THREE.TextureLoader().load(src)` and drop the play/pause calls.

| Effect | Look | Good for |
|---|---|---|
| `circle` | Circle grows from the centre, next clip zooms out of it | Hero, premium/real estate |
| `stripes` | Thin slices slide diagonally while cross-fading | Energetic, fashion, surf/skate |
| `spin` | Soft edge rotates and sweeps the next clip in | Before/after, project reveals |

More effects (zoom-blur, sliding blocks) are in `references/shaders/variant2.frag.glsl`, `variant4.frag.glsl` — port them into the `EFFECTS` object with the same `vec4 transition(vec2 uv, vec2 screen)` signature, reading `uFrom`, `uTo`, `uProgress`.

## Rules
- **Clips:** muted, `playsinline`, H.264 MP4, ~1080p, under ~5 MB each, 5–15 s loops. Self-host; give each a poster frame for slow connections.
- **Real footage only** for brand pages (Membrane jobs, D'Almeida properties, Earth Berry people). Never AI clips presented as real work.
- **Reduced motion:** transition becomes a straight cut. Buttons have `aria-pressed` and visible focus.
- **Mobile:** iOS only autoplays muted + playsinline video. Only the visible clip plays; the previous one is paused after each transition.
- Cover-fit is computed from the first clip's aspect ratio — keep all clips the same ratio (16:9 or 9:16).
- In React/Next.js: client component, `useEffect`, dispose renderer + textures and cancel the frame on unmount.

## Files
- `templates/video-transitions.html` — our rewrite on current three.js (original used Curtains.js + 3 fixed samplers).
- `references/shaders/variant1–5.frag.glsl` — the five original fragment shaders (Curtains.js uniforms).
- `references/LICENSE-codrops-MIT` — keep the credit comment when shipping.

Source: github.com/akella/videoTransitions (clone at `~/projects/videoTransitions`), article tympanus.net/codrops/?p=51333. MIT © Codrops. Demo clips in the clone are from Mixkit/Coverr — don't reuse them on client sites; use our own footage.
