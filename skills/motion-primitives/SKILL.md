---
name: motion-primitives
description: Drop-in animated React components (text effects, morphing dialog, dock, carousel, infinite logo slider, spotlight, tilt, animated numbers, scroll progress...) from ibelick/motion-primitives, MIT, $0. Use when a React + Tailwind site or app (Trinity AI site, roof app web, client sites) needs tasteful motion without writing it from scratch. Copies source from the local clone, no paid service.
---

# Motion Primitives

Source: github ibelick/motion-primitives, **MIT** (keep the licence notice if a component file is copied as is). Local clone: `~/projects/motion-primitives` (update: `git -C ~/projects/motion-primitives pull`). Docs per component: `~/projects/motion-primitives/app/docs/<name>/page.mdx` (props + examples), live demos at motion-primitives.com/docs.

Stack it needs: React + Tailwind + `motion` (import from `motion/react`) + a `cn()` helper. Some components also need `react-use-measure` or the small hooks in `hooks/` (useClickOutside, usePreventScroll).

## Components (components/core/)

Text: text-effect (per word/char reveal), text-loop, text-morph, text-roll, text-scramble, text-shimmer, text-shimmer-wave, spinning-text.
Numbers: animated-number, sliding-number.
Layout and reveal: in-view, animated-group, transition-panel, accordion, disclosure, progressive-blur, scroll-progress.
Surfaces: spotlight, glow-effect, border-trail, tilt, magnetic, cursor, image-comparison (before and after slider, good for roof jobs and renovations).
Navigation and overlays: dock, toolbar-dynamic, toolbar-expandable, dialog, morphing-dialog, morphing-popover, animated-background (sliding active pill), carousel, infinite-slider (logo or photo marquee).

## How to add one to a project

1. Read the component's doc page in the clone to see props and an example.
2. Copy `components/core/<name>.tsx` into the project's components folder (Trinity AI site: `src/components/ui/`).
3. Fix imports: `@/lib/utils` must export `cn` (clsx + tailwind-merge). If the project has no tailwind-merge, `cn` can just be clsx. Copy any hook it imports from `hooks/`.
4. Install what is missing: `motion` (already in the Trinity AI site), `react-use-measure` only if used.
5. Respect `prefers-reduced-motion`: use motion's `useReducedMotion` or the project's own hook and fall back to a static state.
6. Build and look at it in the browser before calling it done.

Alternative install (needs network): `npx shadcn@latest add "https://motion-primitives.com/c/<name>.json"`.

## Brand rules

One motion idea per section, never decoration on everything. animated-number and sliding-number only with real numbers (never invented metrics). image-comparison only with real before and after photos of our own jobs. Pairs with `hallmark`, `taste-skill`, `impeccable`, `scrollcraft`, `gsap-scrolltrigger`.
