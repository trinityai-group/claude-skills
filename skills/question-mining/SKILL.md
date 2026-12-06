---
name: question-mining
description: Find the real questions people search in a market — free, no API key, no signup. Use for content planning, SEO, FAQ pages, LLM-citation plays, or spotting commercial intent. Triggers on "what do people ask about X", "question mining", "keyword research", "content ideas for X", "answerthepublic", "what should we write about".
---

# /question-mining

Real search behaviour, not guesses. Google autocomplete is what people **actually type**; this expands a seed phrase across question words, commercial modifiers and comparisons, then ranks results by how often they recur. Free, unlimited, nothing to sign up for — this is the same mechanism AnswerThePublic sells, without the rate limit.

## Run it

```bash
python3 ~/.claude/skills/question-mining/scripts/mine.py "membrane roof" --country nz --stack diy
python3 ~/.claude/skills/question-mining/scripts/mine.py "acai bowl" --country pt
python3 ~/.claude/skills/question-mining/scripts/mine.py "roof leak" --country nz --alphabet --out ~/questions.json
```

| Flag | Meaning |
|---|---|
| `--country` | Market: `nz`, `pt`, `au`, `us` … **Always set this** — results differ sharply by country |
| `--lang` | Language code (default `en`) |
| `--stack` | Also pull real Q&A from a Stack Exchange site (`diy`, `webmasters`…) — free, 300/day |
| `--alphabet` | Also expand a–z: wider net, slower |
| `--out` | Save JSON |

## Reading the output

- **❓ Questions** — content and FAQ material. These are the ones LLMs cite when someone asks the same thing.
- **💰 Commercial intent** — `cost`, `near me`, `repair`, `contractor`. **Closest to a lead.** Someone searching "membrane roof repair near me" is in-market today.
- **⚖️ Comparisons** — where you win or lose against alternatives.
- **Recurrence** = how many expansions surfaced that query. Higher = stronger signal, not raw volume.

## How to use it

1. Mine the seed for the right market.
2. Take the top **questions** → one piece of content each (short, post, or FAQ entry). Answer the question in its own words — that is what gets cited.
3. Take the **commercial-intent** terms → landing page and Google Business Profile copy; pair with [[gbp-photo-geotagging]].
4. Feed the shorts pipeline: one question per short.

## Honest limits

- Autocomplete shows **relative** interest, not search volume. Never present recurrence as a traffic number — it isn't one (see the no-fabricated-numbers rule).
- Results are localised and change over time; re-run rather than trusting an old file.
- It reflects what people search, not what converts. Judgement still required.
- It's an unofficial endpoint: keep the built-in delay, don't hammer it.

Related: `crawl4ai` for scraping pages · `seo-specialist` agent for strategy.
