---
name: shaders-on-scroll
description: A WebGL shape (noise-displaced wireframe sphere) that morphs as the page scrolls — calm at the top, a living blob at the bottom, with a scroll progress bar. One self-contained HTML template (three.js from CDN, no build step, native scroll, reduced motion, brand colours as uniforms). Use for a hero/background on Trinity AI, tech/AI landing pages, client sites that want a "premium tech" feel, or when asked for "shader on scroll", "3D blob that changes on scroll", "WebGL background". Based on Faboolea/shaders-on-scroll (Codrops, MIT).
---

# Shaders on scroll

A fixed full-screen canvas behind the page. Every shader setting has a **start** (top of page) and **end** (bottom) value; scroll position blends between them with easing.

Template: `templates/shader-scroll.html` — tested 2026-12-05 (sphere at top, blob at bottom, no console errors).

## Use it
1. Copy `templates/shader-scroll.html` into the site (or move the `<script type="module">` into a component).
2. Edit the **tune here** block only:
   - `BRAND.a` = palette brightness (0–1 RGB), `BRAND.tint` = colour that fades out on scroll.
   - `SETTINGS` = `[start, end]` per uniform: `uFrequency` twists, `uAmplitude` twist strength, `uDensity` noise scale, `uStrength` displacement, `uTint`, `uOpacity`.
   - `EASE` 0.03 floaty … 0.15 snappy.
3. Replace the four `<section>`s with real content. The canvas has `pointer-events: none`, so links and forms keep working.

In React/Next.js: install `three`, put the script body in a `useEffect` in a client component, return a cleanup that cancels the animation frame, removes listeners and calls `renderer.dispose()`.

## Rules
- **Native scroll only.** The original fakes scroll (fixed body height + `translateY`), which breaks anchors, find-in-page, screen readers and mobile. The template reads `window.scrollY`. Pair with Lenis only if the site already uses it.
- **Reduced motion:** no idle spin, no easing — values jump with scroll.
- **Performance:** pixel ratio capped at 1.5, `IcosahedronGeometry(1, 64)`. On weak phones lower detail to 32. One canvas per page.
- **Contrast:** additive blending glows — keep text on a dark ground and check contrast over the brightest part of the blob.
- **Brand fit:** good for Trinity AI and tech clients. Not for Membrane/D'Almeida pages that must show real work — use real photos there.
- Change shape: swap `IcosahedronGeometry` for `TorusKnotGeometry(0.7, 0.25, 256, 64)` etc. `wireframe: false` gives a solid glossy look.

## Files
- `templates/shader-scroll.html` — our rewrite (current three.js, importmap, native scroll).
- `references/original-*.glsl`, `original-index.js` — the original demo, for reference.
- `references/LICENSE-codrops-MIT` — keep the credit comment in the template when shipping.

Source: github.com/Faboolea/shaders-on-scroll (clone at `~/projects/shaders-on-scroll`), article tympanus.net/codrops/?p=55223. MIT © Codrops; noise by Stefan Gustavson (MIT).
