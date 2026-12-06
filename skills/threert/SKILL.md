---
name: threert
description: ThreeRT — free, MIT real-time path tracer ("hardware ray-traced three.js") with a three.js-style API (meshy-dev/ThreeRT). Use when someone wants movie-quality lighting for a 3D scene, product/interior/roof render stills or clips with real bounce light and reflections, "ray tracing in three.js", or asks about ThreeRT. Know the catch first - the ray tracing runs in the ThreeRT Mac/iPhone app or its native renderer, NOT in a normal website; in a browser the same scene falls back to plain three.js.
---

# ThreeRT (ray-traced three.js, $0)

Upstream: github.com/meshy-dev/ThreeRT · ⭐412 (229 when the reel was made) · **MIT** · site threert.dev · docs threert.dev/docs.
Shallow-cloned 2026-11-16 to `~/projects/ThreeRT` (source + docs only — **engine not built, Mac app not installed**).

## What it is, honestly
- You write a scene almost exactly like three.js (`import { Scene, Mesh, MeshStandardMaterial, DirectionalLight, SkyAtmosphere } from "@threert/scene"`). Every light is traced: real shadows, bounce light, reflections, glowing surfaces. Light is in physical units (sun ≈ 90,000 lux).
- **Where the ray tracing actually runs:** the ThreeRT client app (macOS 14+ Apple silicon, iOS 17+) or the native renderer `threert-render` (Rust + wgpu, Metal on this Mac). The reel's "for 3D on the web" is loose: **opened in a normal browser, the same file renders as ordinary three.js** — no ray tracing for a website visitor.
- So for us it is a **render tool**, not a website feature: produce stills/clips, then put those on the site; or ship an experience inside the ThreeRT app.

## When to use / not
| Want | Use |
|---|---|
| Photoreal still or short clip of a 3D scene (roof build-up, interior, product) | ThreeRT `threert-render render scene.js -o out.png --spp 32` — or Blender Cycles, which we already have and know (`trinity-motion`) |
| 3D that every visitor sees on a website | plain three.js / R3F (`threejs-skills`, `scroll-world`, `scan-to-threejs`) — optionally bake the look from a ThreeRT/Blender render |
| A small game / interactive demo with great lighting | ThreeRT app + `@threert/gameplay` |

## How to start (nothing here costs money)
1. Types / scene code only: `npm install @threert/scene @threert/gameplay`.
2. Easiest runtime: the ThreeRT Mac app from threert.dev/download — it ships a `threert` command (`threert create my-game`, `threert dev`). **the user downloads/installs apps himself** — ask, don't download it for him.
3. From source (heavy; needs Rust, Node 24, Bun — read `~/projects/ThreeRT/README.md` § "Build the engine from source" first, it also fetches demo assets): `npm install && bun scripts/setup.ts` → `node tools/build-scenes.ts` → `bun renderer/build.ts`. Not done yet; do it only when a real job needs it.
4. Scene-quality method (worth reading even for plain three.js): `~/projects/ThreeRT/.claude/skills/threert-scene-authoring/SKILL.md` — references first, blockout + camera at real scale, a material system, many small lights, review loop. Its paths are relative to the repo, so run Claude inside `~/projects/ThreeRT` to use it fully.
5. Docs in the clone: `docs/ARCHITECTURE.md`, `MATERIAL_FUNCTIONS.md`, `RUNTIME.md`, `WORKFLOW.md`, `ROADMAP.md`.

## Rules
- Young project (hundreds of stars, API still moving) — check the docs/clone, don't answer from memory; don't make a client site depend on it.
- Demo scenes (Bistro, Zero-Day) are CC BY 4.0 third-party assets — not ours to reuse in brand content.
- A render is an illustration: never present it as a photo of a real job or property.

Pairs with: `dream-loop` (target-image build loop), `threejs-skills`, `img2threejs`, `scan-to-threejs`, `trinity-motion`.
