---
name: vsl
description: Build a complete Video Sales Letter (VSL) — a direct-response sales video script — for any Trinity company or offer, fast. Trigger when the user says "/vsl", "faz uma VSL", "VSL machine", "máquina de VSL", "sales video script", "video sales letter", "roteiro de vendas em vídeo", or wants a video that sells a product/offer. Produces the full narrated script (hook → problem → mechanism → proof → offer → stack → price → guarantee → scarcity → CTA → objections) PLUS a production plan that feeds the existing video tools (content-studio/Remotion, Flow/Veo, CapCut) and a distribution plan (autosocial). Grounded in the vault offer + launch frameworks. Never fabricates proof, numbers, or testimonials.
metadata:
  version: 1.0.0
---

# VSL — Video Sales Letter machine

Turn an offer into a sales video that converts. A VSL is a narrated, direct-response video (2–40 min) whose only job is: hold attention from the first second, build desire for one offer, and drive one action. This skill writes the script and hands it to the production + distribution tools already in the system.

The money is made in the **first 15 seconds** (the hook) and the **offer stack** (why it's worth 10× the price). Everything between keeps attention and removes doubt.

## Hard rules (inherit the house rules — do not break them)
- **No fabricated proof.** Never invent numbers, results, reviews, testimonials, case studies, screenshots, or credentials. Use only what the user confirms is real; otherwise write a `⟦PROOF NEEDED: …⟧` placeholder in the script and list it at the end. This is the same rule as `no-fabricated-numbers` / `no-past-client-records` — a VSL that lies destroys trust and is legally dangerous.
- **Real scarcity only.** No countdown or "only 3 left" unless it is literally true. Fake urgency is a placeholder too.
- **Draft-first.** The script is a draft for the user's review. Nothing gets published, posted, or sent without an explicit go-ahead (and for Membrane/Earth Berry/Trinity/D'Almeida Properties that is per the draft-first rule; D'Almeida Construção autoposting covers posting our own content, not approving ad spend or claims).
- **Right language.** D'Almeida = **pt-PT**. Membrane (NZ audience) = **English (NZ)**. Earth Berry, Trinity, and Rafael's own BR-facing offers = **pt-BR**. Ask if ambiguous; never mix.

## Step 1 — Gather the offer (ask, or read context)
Before writing, pin these down. If the company has a vault/brand file, read it first and only ask what's missing.
1. **Company / brand** (sets language, tone, proof assets) and the **one offer** this VSL sells. One VSL = one offer = one action.
2. **Avatar** — who is watching, their exact pain, what they've already tried and why it failed, what they secretly want.
3. **The mechanism** — the specific reason *this* works when the things they tried didn't (the "unique mechanism"). If there isn't one, help invent an honest one from how the offer actually works.
4. **Proof assets that are REAL** — results, before/afters, credentials (e.g. Membrane: LBP BP177855, SiteWise Gold, PSA128450, $5M PL — all held), demos, named clients who consented. Mark anything not confirmed as `⟦PROOF NEEDED⟧`.
5. **The offer stack** — everything they get (core + bonuses), each with a believable value anchor.
6. **Price + terms** — price, payment options, guarantee/risk-reversal, any real deadline.
7. **The one action** — book a call, buy, start a free check, reply. One CTA, repeated.
8. **Length & placement** — where it runs (paid ad vs sales page vs webinar) → sets length. Ad VSL 2–8 min; sales-page VSL 15–40 min.

Pull offer strength from `[[offer-engine]]` (Value Equation, Grand Slam Offer), sequencing from `[[launch-formula]]`, and the emotional triggers from `[[launch-messaging-guide-framework]]` / `[[marketing-frameworks]]`. Read `references/vsl-structure.md` for the full block-by-block templates and swipe lines.

## Step 2 — Write the VSL (the 14 blocks)
Write the script block by block. Each block has a job; keep the viewer's finger off the back button. Full templates in `references/vsl-structure.md`.

1. **Hook / big promise (0–15s)** — pattern interrupt + the single biggest promise, specific and believable. This is 80% of the result. Write 3 hook options.
2. **Callout + qualify** — name the exact viewer so the right person leans in and the wrong one leaves.
3. **Problem** — name their pain more precisely than they can themselves.
4. **Agitate** — the cost of staying stuck + why the usual fixes fail (not their fault).
5. **Epiphany bridge** — short origin/discovery story that reframes the problem and earns trust.
6. **Mechanism** — the unique reason this works. Make it the hero. This is what makes the offer non-comparable.
7. **Proof** — demonstrations, real results, credentials, consented testimonials. Honest only.
8. **Introduce the offer** — transition from "here's the idea" to "here's how you get it."
9. **Value stack** — each deliverable + anchor value, totaled, so the price feels small.
10. **Price reveal** — anchor high, then reveal; justify with the stack and the cost of inaction.
11. **Guarantee / risk reversal** — remove the risk of saying yes.
12. **Scarcity / urgency** — real reason to act now (real deadline, real capacity).
13. **CTA** — exactly what to do next, said simply, repeated 2–3×.
14. **Objections / FAQ + final CTA** — knock down the top 3–5 objections, then close with the promise + the one action + the consequence of waiting.

Pacing: ~150 words ≈ 1 minute of narration. Short sentences. Spoken rhythm, not written prose. Mark on-screen cues inline: `[B-ROLL: …]`, `[TEXT ON SCREEN: …]`, `[SHOW: real photo/demo]`.

## Step 3 — Produce the output file
Write the deliverable to a file in the current project (or the company's content folder), e.g. `vsl-<company>-<offer>.md`, containing:
- **Hook options (3)** at the top.
- **Full narration script** with the 14 blocks and inline on-screen cues.
- **Teleprompter version** (clean narration only, no cues) for recording.
- **Shot / production plan** — per block: what's on screen (real footage, talking head, Remotion card, Flow/Veo shot, screen capture), so it drops straight into the video tools.
- **`⟦PROOF NEEDED⟧` list** — every claim awaiting a real asset.

## Step 4 — Hand off to the tools (offer, don't auto-run)
- **Production:** talking-head read (teleprompter), or assemble with the video toolchain — `content-studio`/Remotion for branded cards & kinetic text, Flow/Veo for generated B-roll, CapCut (`capcut` CLI) for cuts/subtitles/speed. Match the brand's motion rules (e.g. `[[reel-brand-template]]`, `[[earthberry-motion-rules]]`).
- **Voice:** ElevenLabs for a VO track if no talking head.
- **Distribution:** once approved, `autosocial` / the posting pipeline for TikTok/IG/YouTube; for Membrane follow the content funnel in `[[membrane-content-strategy]]`.
Always present the script for approval first. Offer the production/distribution steps; run them only on an explicit yes.

## Quick start
"/vsl Membrane free roof check" → gather offer → draft the English VSL script + shot plan to `vsl-membrane-roof-check.md` → offer to build it with Remotion/Flow + CapCut.
