---
name: glass-dock-sidebar
description: Pattern reference for a frosted-glass vertical sidebar / dock (slim icon rail floating over a soft background, avatar with online dot on top, sliding active pill, feature card near the bottom, settings + logout last, collapse/expand toggle). Written from scratch after a @code.xr Instagram reel — pattern only, none of their code. Use when building or restyling app navigation for Trinity OS, the MRS roof app web view, dashboards, or when asked for "glass sidebar", "dock menu", "liquid glass nav", "sidebar igual ao reel".
---

# Frosted-glass vertical dock (pattern, our own code)

Source of the idea: a reel by Instagram @code.xr (React `Dashboard.jsx`, `react-icons/fi`). We saw only the look — **nothing here is their code, and it must stay that way**: build from this description, don't go looking for their file.

## Anatomy (top → bottom)
1. **Collapse toggle** — small square button (arrow-to-bar icon). Rail ~64–72 px collapsed, ~240 px expanded with labels.
2. **Avatar** — round, thin light ring, small green status dot bottom-right. Hairline divider below.
3. **Nav icons** — 6–8 max, one per destination, 40–44 px hit area, 12–14 px gap. Outline icons at ~55–65% opacity when idle.
4. **Active item** — a lighter rounded "pill" behind the icon plus a short vertical bar on the left edge. One pill element that **slides** to the new item; don't fade one out and another in.
5. **Feature card** — a rounded tile near the bottom (plan, upgrade, brand mark, 3D gem). Optional; hairline dividers above and below.
6. **Utilities** — settings, then logout, always last.

The rail floats: 12–16 px margin from the screen edge, fully rounded corners (20–28 px), never glued to the edge.

## Glass recipe (CSS)
```css
.dock {
  background: linear-gradient(180deg, rgb(255 255 255 / .16), rgb(255 255 255 / .06));
  backdrop-filter: blur(22px) saturate(160%);
  -webkit-backdrop-filter: blur(22px) saturate(160%);   /* Safari / iPhone */
  border: 1px solid rgb(255 255 255 / .28);
  border-radius: 24px;
  box-shadow: 0 20px 50px rgb(0 0 0 / .35), inset 0 1px 0 rgb(255 255 255 / .35);
}
.dock__pill { background: rgb(255 255 255 / .22); border-radius: 12px; transition: transform .32s cubic-bezier(.2,.8,.2,1); }
@supports not (backdrop-filter: blur(1px)) { .dock { background: rgb(28 28 30 / .92); } }
@media (prefers-reduced-transparency: reduce) { .dock { background: rgb(28 28 30 / .96); backdrop-filter: none; } }
@media (prefers-reduced-motion: reduce) { .dock__pill { transition: none; } }
```
Glass only reads as glass over something with variation — a photo, soft gradient or slow-moving shapes. Over a flat colour it is just a grey box; use a solid surface there instead.

## Behaviour
- Move the pill with `transform: translateY()` to the active item's offset (measure with `offsetTop`); in React, Framer Motion `layoutId` does the same. Spring-like ease, 250–350 ms, interruptible.
- Hover: icon to 100% opacity + a faint pill. Press: scale 0.96. Collapsed: tooltip with the label on hover/focus.
- Expand/collapse animates width; labels fade in after the width starts moving (≈80 ms delay).
- Phone (< 768 px): the same items become a **bottom** dock (4–5 icons, rest under "More") — a tall left rail wastes a small screen. Respect the safe-area inset.

## Accessibility (don't skip)
- `<nav aria-label="Main">`, real `<a>`/`<button>` elements, `aria-current="page"` on the active one, `aria-label` on every icon-only control, `aria-expanded` on the toggle.
- Visible focus ring that shows on glass (2 px, light + dark double ring).
- Contrast: icons/labels ≥ 4.5:1 against the *blurred result* — test over the brightest part of the background. White icons at 55% on pale glass fail; darken the glass or raise opacity.
- Blur is expensive: one blurred layer, never nested blurs, no blur on scrolling lists, avoid animating the blur radius.

## Stack notes
- Icons: any free outline set — `lucide-react` (ISC) or `react-icons/fi` (Feather, MIT). One family only.
- Tailwind: `backdrop-blur-xl backdrop-saturate-150 bg-white/10 border border-white/25 rounded-3xl shadow-2xl`.
- React Native / Expo (mrs-field): `expo-blur` `BlurView` (`intensity` 40–60, `tint="systemThinMaterialDark"`) — on iOS 26+ prefer the native Liquid Glass material via `expo-glass-effect` if the project is on a new enough SDK; check the docs first.
- Brand it: Membrane = dark glass + gold active pill; Earth Berry = purple/berry tint over photo; D'Almeida = navy glass + crest in the feature card; Trinity OS = neutral dark.

Before shipping, run it past `apple-design-review` / `make-interfaces-feel-better`; for the motion, `apple-design` and `emil-design-eng`. More inspiration: `web-taste-references`.
