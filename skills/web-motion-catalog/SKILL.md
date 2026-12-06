---
name: web-motion-catalog
description: The big list of every website motion, 3D, scroll, shader, transition and design-polish skill we have, sorted by job, with which one to pick. Load FIRST when building or upgrading any site, landing page, hero, web app screen or client site ("make it move", "add animation", "3D", "scroll effect", "WebGL", "video slider", "premium feel", "upgrade the design"). Routes to the right skill(s) instead of hand-writing effects.
---

# Web motion catalog

Pick by the **job**, load that skill, then finish with the polish + checks rows. Every skill below is installed in `~/.claude/skills/`. Add new ones here the same day they are installed (rule: the user 2026-12-05).

## 1. Start here (direction + taste)

| Skill | Use for |
|---|---|
| `hallmark` + `taste-skill` | **Mandatory for every new site/page** — anti-slop floor, layouts, finish gates (`sloplint.mjs`, `gate.mjs`) |
| `impeccable`, `anti-ui-slop`, `unslop` | Audit/polish an existing UI, remove "AI look" |
| `frontend-design` | Distinct visual direction, type, palette |
| `web-taste-references` | 5 award sites → which pattern to borrow |
| `motionsites-web-builder` | Cinematic landing designs + 76 free hero videos + 55 technique recipes |
| `extract-design-system` | Pull tokens from a reference site |
| `modern-web-guidance` | Chrome team guidance (performance, a11y, modern CSS) |

## 2. Whole scroll experiences

| Skill | What it makes | Stack |
|---|---|---|
| `scrollcraft` | **Default for any new brand site**: video scrubbed by scroll, pinned chapters, rails, colour shifts | HTML/GSAP |
| `scroll-world` | One continuous 3D world you travel through by scrolling | three.js |
| `gsap-scrolltrigger` | Reveals, scrub, pinning, horizontal rails, image-sequence scrub, parallax — on any site | GSAP |
| `webgl-scroll-sync` | WebGL effects glued to DOM images/cards during native scroll (Lusion) | three.js |
| `shaders-on-scroll` | Glowing noise sphere that morphs top → bottom, progress bar | three.js, 1 HTML |
| Lenis (npm `lenis`) | Smooth scroll — only if the design needs it; respect reduced motion | JS |

## 3. Video, image and media effects on the page

| Skill | What it makes |
|---|---|
| `video-transitions-webgl` | Video/photo slider with shader transitions: circle, stripes, spin (+2 more) |
| `motion-primitives` → `image-comparison` | Before/after slider (roof jobs, renovations) |
| `motion-primitives` → `infinite-slider`, `carousel` | Logo/photo marquee, carousels |
| `motionsites-web-builder` | Hero video backgrounds and layouts |

## 4. 3D

| Skill | Use for |
|---|---|
| `threejs-skills` | Base three.js scenes, lights, raycasting, particles |
| `img2threejs` | Rebuild an object/character from a photo as a code-built 3D model |
| `scan-to-threejs` | iPhone room scans / RoomPlan / GLB → editable 3D rooms |
| `threert` | Movie-quality path-traced stills/clips (not for live websites) |
| `dream-loop` | Build-render-critique loop toward a target image (hero 3D scenes) |
| `web-ar-measure` | Measuring in the phone browser (roof app) |
| MCP `threejs-resources` | Up-to-date three.js guides, GLSL → TSL conversion |

## 5. React components (React + Tailwind sites)

| Skill | Gives you |
|---|---|
| `motion-primitives` | 33 animated components: text effects, animated numbers, dock, morphing dialog, spotlight, tilt, magnetic, scroll progress, accordion, toolbar… |
| `glass-dock-sidebar` | Frosted-glass sidebar/dock nav + mobile bottom dock |
| `ask-sonner` | Toasts |
| `pick-ui-library` | Which library for charts, OTP, command menu, drag & drop, etc. |
| `react-ui-patterns`, `tailwind-design-system` | Loading/error states, tokens, component systems |
| `vercel-react-best-practices`, `vercel-composition-patterns` | Next.js/React performance and structure |

## 6. Micro-interactions and motion craft

| Skill | Use for |
|---|---|
| `animate` | Build one animation right: should it move, why, which tool, which values |
| `animation-vocabulary` | "the bouncy thing when…" → exact term |
| `apple-design` | Springs, gestures, sheets, drag — iOS-feel on the web |
| `emil-design-eng`, `make-interfaces-feel-better` | The small details that make UI feel great |
| `feedback-states` | Hover/press/loading/success/error states |
| `motion-system`, `motion-spec`, `motion-reference` | Define a site-wide motion system (durations, easings, tokens) |
| `find-animation-opportunities` | Where a site should move and where it shouldn't (read-only) |
| `improve-animations`, `review-animations` | Audit existing motion and get fix plans |
| `prototype` | Several versions of a UI piece behind a picker, choose live |

## 7. Motion for video, not websites

`hyperframes*`, `remotion`, `animejs`, `waapi`, `css-animations` (HyperFrames adapters), `trinity-motion`, `video-fx`, `open-motion` — these render MP4s for reels/ads. Don't confuse them with site animation.

## 8. Build team — a specialist agent for every stage

Subagents in `~/.claude/agents/` (Agent tool, `subagent_type`). 15 stages from davila7/claude-code-templates (MIT), added 2026-12-05.

| # | Stage | Agent | Job |
|---|---|---|---|
| 01 | Plan | `task-decomposition-expert` | Goal → clear tasks + roadmap |
| 02 | Design | `ui-ux-designer` (also `ui-designer`) | Review UX and layout |
| 03 | Frontend | `frontend-developer` | Responsive interfaces |
| 04 | Backend | `backend-architect` | APIs and services |
| 05 | Database | `database-architect` | Schemas and migrations |
| 06 | AI systems | `ai-engineer` | RAG and AI workflows |
| 07 | Prompts | `prompt-engineer` | Design and test prompts (A/B, evals) |
| 08 | Context | `context-manager` | Focused briefs for handoffs between agents |
| 09 | Debugging | `debugger` | Trace bugs to root cause |
| 10 | Testing | `test-engineer` | Unit, API and E2E tests |
| 11 | Review | `code-reviewer` | Review diffs for bugs |
| 12 | Performance | `performance-engineer` | Profile and fix bottlenecks |
| 13 | Security | `security-auditor` (+ `security-reviewer`, skill `security-audit`) | Security gaps with priorities |
| 14 | Release | `devops-engineer` | Build → test → ship automation |
| 15 | Docs | `documentation-expert` (also `documentation-engineer`) | Clear project docs |

Use them in order for a real build: plan → design → build → test → review → secure → ship → document. Agents report back; nothing goes live or gets deployed without the user's yes.

## How to pick fast

- New brand site → `hallmark` + `taste-skill` → `scrollcraft` (or `scroll-world` for 3D) → polish with section 6.
- Existing React site needs life → `find-animation-opportunities` → `motion-primitives` / `gsap-scrolltrigger`.
- Tech/AI hero → `shaders-on-scroll` or `webgl-scroll-sync`.
- Showing real work (Membrane jobs, D'Almeida homes) → `video-transitions-webgl`, before/after slider, real photos. Never AI images shown as real work.
- Plain HTML page → the self-contained templates (`shaders-on-scroll`, `video-transitions-webgl`, `scrollcraft`). React → `motion-primitives`.

## Rules for all of them

- Respect `prefers-reduced-motion`; native scroll unless the design truly needs smoothing.
- One signature moment per page beats effects everywhere.
- Check on a phone and with throttled network; cap WebGL pixel ratio at 1.5.
- Keep licence credits (Codrops MIT, Lusion MIT, motion-primitives MIT) in shipped files. No-licence repos are reference only.
- Finish: `node ~/.claude/skills/hallmark/scripts/sloplint.mjs <file> --render` and taste-skill `gate.mjs`, then screenshot and look.
