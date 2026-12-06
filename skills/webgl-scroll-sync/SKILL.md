---
name: webgl-scroll-sync
description: Keep WebGL / three.js effects glued to page elements (images, cards, headings) while the user scrolls natively — no scroll-jacking, no drift on mobile. Lusion's technique (lusionltd/WebGL-Scroll-Sync, MIT): ONE canvas for the whole page that scrolls WITH the page and is re-offset every frame, plus padding so fast scrolls don't clip. Use when building a site with shader images, hover/scroll distortion, 3D objects inside DOM sections, or "award-site" WebGL for Membrane, D'Almeida, Earth Berry, Trinity — or when WebGL visuals lag behind/jitter on scroll.
---

# WebGL Scroll Sync (no scroll-jacking)

Source: `~/projects/WebGL-Scroll-Sync` (github lusionltd/WebGL-Scroll-Sync, ⭐384, **MIT, © 2025 Lusion Ltd** — keep the credit if we copy code). Live demo: https://webgl-scroll-sync.lusion.co/ . Installed + built 2026-11-30 (`npm install`, `npm run build` OK, 0 vulnerabilities). Run demo: `cd ~/projects/WebGL-Scroll-Sync && npm run dev`.

## The problem it solves
- Many WebGL canvases (one per image) → browsers cap contexts, no shared textures, no effects outside each box.
- One `position: fixed` fullscreen canvas → native scroll runs on another thread than `requestAnimationFrame`, so between frames the page moves but the canvas doesn't → **visuals drift/lag**, worst on phones. Award sites hide this with scroll-jacking (smooth-scroll libraries) — which hurts accessibility and feel.

## The trick
1. One canvas, `position: absolute` at the top of the page (NOT fixed). It scrolls with the page for free.
2. Every rAF: `canvas.style.transform = translate(scrollX, scrollY - pad*vh)` so it sits over the viewport again.
3. Between two frames the canvas is physically carried by the native scroll → no drift.
4. Cost: on fast scrolls the edges can show empty → make the canvas **taller than the viewport** (Lusion uses 25 % extra top and bottom) or render to a full-screen framebuffer and fade the edges.
5. Each DOM element = one mesh. Cache its page position (`rect.top + scrollY`) on resize only (not every frame), pass `u_domXY`, `u_domWH`, `u_resolution`, `u_scrollOffset` to the shader, and hide meshes outside the canvas band.
6. Bonus from the demo: scroll speed → `u_strength` (decays with `exp(-dt*10)`) drives a glitch/blur on the images while scrolling.

## Minimal recipe (our own wording of the pattern)
```css
#gl { position:absolute; top:0; left:0; pointer-events:none; z-index:0 }
```
```js
const PAD = 0.25;                                   // extra canvas above + below
function resize(){ const h = innerHeight*(1+2*PAD);
  renderer.setSize(innerWidth, h, false); canvas.style.width = innerWidth+'px'; canvas.style.height = h+'px';
  items.forEach(it => { const r = it.el.getBoundingClientRect(); it.x = r.left+scrollX; it.y = r.top+scrollY; it.w = r.width; it.h = r.height; }); }
function frame(){ requestAnimationFrame(frame);
  const top = scrollY - innerHeight*PAD;
  canvas.style.transform = `translate(${scrollX}px, ${top}px)`;
  uniforms.u_scrollOffset.value.set(scrollX, top);   // vertex shader: place quad at (domXY - scrollOffset) in canvas pixels
  items.forEach(it => it.mesh.visible = it.y < top + canvas.clientHeight && it.y + it.h > top);
  renderer.render(scene, camera); }
```
Vertex shader idea: map the unit plane to `u_domXY + position.xy * u_domWH`, subtract `u_scrollOffset`, divide by `u_resolution`, convert to clip space (flip Y). See `src/shaders/img.vert` and `src/js/main.js` (313 lines) for the full version.

## Rules for our sites
- Default for any NEW WebGL site section; pairs with `scrollcraft` (page structure), `gsap-scrolltrigger`, `threejs-skills`. Do **not** add Lenis/scroll-jacking just to fix drift — this replaces that need.
- Text and buttons stay real DOM (SEO, accessibility); WebGL only draws images/effects behind or on them. Keep the real `<img>` in the DOM (alt text) and hide it visually when the shader version is ready — fallback if WebGL fails.
- `prefers-reduced-motion`: switch off the scroll-speed glitch (`u_strength = 0`).
- Phones: cap DPR at 2, keep PAD at 0.25 or lower, check on the iPhone (Simulator) — that's where drift showed before.
- Real photos only on brand sites (never AI images presented as our work); textures as WebP.
- Verify with eyes: scroll fast in the preview on desktop + mobile size, screenshot, look for drift or clipped edges.
