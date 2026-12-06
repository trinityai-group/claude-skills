---
name: skill-scout
description: Analyze a tool/skill spotted in an Instagram reel, TikTok, YouTube video or URL — extract what it is, give an honest fit verdict for the user's businesses, write a doc, and register it on the Trinity OS dashboard Skill Radar. Triggers on /skill-scout, "watch this reel", "analyze this tool", "add this skill", a social URL + "can we use this".
---

# /skill-scout

Turn "saw this tool in a reel" into a documented, dashboard-visible decision. Every scouted tool gets: analysis → honest verdict → vault doc → Skill Radar entry.

## Pipeline

1. **Watch/fetch.** For Instagram: the direct page is login-walled — use the EMBED trick: `https://www.instagram.com/reel/<ID>/embed/captioned/` in the browser preview (public, no login). Read the caption via get_page_text; screenshot frames if needed. For YouTube/TikTok/articles: WebFetch or yt-dlp metadata. If truly unreachable, ask the user to describe/screenshot it — never guess.
2. **Identify the tool.** Name, repo/site URL, what it actually does, stack, license, stars/traction. Verify against the real repo/site (WebFetch/WebSearch) — don't trust the reel's claims alone.
3. **Honest fit verdict** against the user's real portfolio (Trinity AI Agency = parent; Membrane Roofing NZ; Earth Berry PT; more coming — see memory `company-structure`). One of:
   - **adopt** — clear win, install/wire it (get user go-ahead for anything paid or that runs servers)
   - **maybe** — useful if X; name the condition
   - **skip** — doesn't fit; say why in one line, and name the better alternative if the *underlying need* is real
   Never adopt something because the reel hyped it. Fit > hype. No fabricated numbers.
4. **Doc it.** Write `vault/notes/skillscout-<tool-slug>.md` in the trinity-dash repo: what it is, source reel/URL, verdict + why, how it would wire into the stack, cost/requirements.
5. **Register on the dashboard.** Append an entry to `data/skill-radar.json` in trinity-dash (schema below). It appears on the Skill Radar view automatically. No server restart needed (data file only).
6. **If verdict = adopt** and the user confirms: install/clone/configure it, then update the entry's `status` to `installed`.

## data/skill-radar.json entry schema

```json
{
  "id": "tool-slug",
  "name": "Tool Name",
  "source": "https://instagram.com/reel/...",
  "repo": "https://github.com/...",
  "what": "one-line what it does",
  "verdict": "adopt | maybe | skip",
  "why": "one-line honest reason tied to the user's businesses",
  "company": "trinity-ai-agency | membrane-roofing | earth-berry | all | none",
  "status": "scouted | installed | rejected",
  "note": "vault/notes/skillscout-<slug>.md",
  "scoutedAt": "YYYY-MM-DD"
}
```

Top-level file shape: `{ "note": "...", "tools": [ <entries> ] }`.

## Rules
- Analysis is free; **installation asks first** if it costs money, needs accounts/keys, or runs a persistent server.
- Keep verdicts blunt. "skip" is a valid, valuable outcome — the radar's job is to stop tool-sprawl, not grow it.
- One vault note per tool; update in place if re-scouted.
