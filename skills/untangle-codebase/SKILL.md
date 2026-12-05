---
name: untangle-codebase
description: Organize a messy codebase safely. Maps the project, finds the tangles (import cycles, giant files, dead files and exports, duplicated code, stray junk files, misplaced code), writes a ranked plan, then fixes them in small verified steps with typecheck/lint/tests after each. Trigger "/untangle-codebase", "organize this codebase", "clean up the code", "untangle this project".
---

# /untangle-codebase — organize a codebase without breaking it

Our own skill (written 2026-12-03, $0, no network). Works on any JS/TS project (React, Expo, Next, Node);
the method works on any language, the scan script is JS/TS only.

## Rules (they win over everything below)
1. **Report first, change second.** Step 1–3 are read-only. Show the plan; change code only after the user says yes (or the request already said "fix it").
2. **Behaviour stays the same.** Untangling moves, renames, splits and deletes; it never adds features or changes what screens show.
3. **Small steps, each verified.** One kind of change per step; after each: typecheck + lint (+ tests if any). Red → undo that step only.
4. **Never** `git stash`, `git reset`, switch branches, or delete untracked files you didn't create. Junk files are *listed*; deleting them needs the user's OK.
5. **Never touch** secrets/.env, generated folders (`ios/`, `android/` in Expo CNG, `dist/`, `.next/`, `node_modules/`), lockfiles, or another session's files.
6. Framework routes are not dead code: `src/app/**` (expo-router / Next app router), `pages/**`, config files, `*.web.tsx`/`*.native.tsx` platform twins.

## Step 1 — map it
```bash
node ~/.claude/skills/untangle-codebase/scripts/scan.mjs <project-dir> [--src src] [--out untangle-report.md]
```
Prints and writes a report: file count/lines by folder, the 15 biggest files, import cycles, files nothing imports
(minus routes/entry points), exports nothing uses, duplicate blocks (8+ identical lines across files), junk in the
repo root (odd names like `&1`, `.!123!file.tsx`, `*.bak`, stray `.html`), and `TODO/FIXME` counts.
If graphify is set up for the project (`graphify-out/graph.json`), also use `graphify query` for "what depends on X".

## Step 2 — read the hot spots
Open the top 3–5 biggest files and every cycle. Note *why* each is tangled (screen doing data + UI + maths; two copies of a helper; lib importing a component).

## Step 3 — the plan (show it to the user)
Ranked table: tangle · where · fix · risk (low/med/high) · files touched. Order:
1. Junk files (list; delete only on OK)
2. Dead files / dead exports (low risk)
3. Duplicates → one shared helper
4. Import cycles → move the shared piece down a layer
5. Giant files → split by job (data hook · pure logic · view · styles), same folder, same public exports
6. Misplaced code → layers: `app/`(routes) → `components/` → `lib/` (pure, no React Native imports where avoidable). Lower layers never import upper.
Skip anything high-risk without a test path; say so.

## Step 4 — fix, one step at a time
For each item: make the change → run the project's checks (find them in package.json / AGENTS.md; Expo: `npx tsc --noEmit` and `npx expo lint`) → if green, next; if red, revert that file set and note it.
Keep re-exports when moving a module so outside imports keep working, then update imports and remove the re-export at the end.
Commit only if the user asked, one commit per kind of change.

## Step 5 — report
Before/after numbers from a second scan (files, biggest file, cycles, dead files), what was skipped and why, and anything that needs a human (e.g. "two price helpers disagree on rounding — which is right?").
