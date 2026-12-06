#!/usr/bin/env python3
"""Mine the real questions people search in a niche. Free, no API key, no signup.

This is what AnswerThePublic does internally: take a seed phrase, expand it with
question words and the alphabet, and read Google's autocomplete — which is real
search behaviour, not guesses. Also pulls genuine Q&A from Stack Exchange.

  python3 mine.py "membrane roof" --country nz
  python3 mine.py "acai bowl" --country pt --out ~/questions.json
  python3 mine.py "roof leak" --country nz --stack diy

Output: grouped questions, ranked by how often they recur across expansions.
"""
import argparse, json, string, sys, time, urllib.parse, urllib.request
from collections import Counter

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36"
# Question words first — these surface intent, which is what content answers.
QUESTIONS = ["how", "how to", "how much", "how long", "what", "what is", "why", "when",
             "where", "which", "who", "can", "should", "is", "does", "do i need"]
COMPARE = ["vs", "or", "versus", "best", "cheapest", "alternative to"]
COMMERCIAL = ["cost", "cost of", "price", "near me", "installer", "contractor",
              "repair", "replace", "problems", "reviews"]


def get(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def suggest(term, gl, hl="en"):
    """Google autocomplete — the real thing people type."""
    q = urllib.parse.quote_plus(term)
    url = f"https://suggestqueries.google.com/complete/search?client=firefox&hl={hl}&gl={gl}&q={q}"
    try:
        data = json.loads(get(url))
        return [s for s in data[1] if isinstance(s, str)]
    except Exception:
        return []


def stack_questions(seed, site, n=10):
    """Real questions asked on a Stack Exchange site (free, no key, 300/day)."""
    q = urllib.parse.quote_plus(seed)
    url = (f"https://api.stackexchange.com/2.3/search/advanced?order=desc&sort=votes"
           f"&q={q}&site={site}&pagesize={n}&filter=default")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        import gzip, io
        with urllib.request.urlopen(req, timeout=12) as r:
            raw = r.read()
        if raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
        d = json.loads(raw.decode("utf-8", "replace"))
        return [{"title": i["title"], "score": i.get("score", 0),
                 "answers": i.get("answer_count", 0), "url": i.get("link", "")}
                for i in d.get("items", [])]
    except Exception as e:
        print(f"  (stack exchange unavailable: {e})", file=sys.stderr)
        return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seed", help='e.g. "membrane roof"')
    ap.add_argument("--country", default="nz", help="market: nz, pt, au, us …")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--stack", default="", help="Stack Exchange site to also query, e.g. diy")
    ap.add_argument("--alphabet", action="store_true", help="also expand a–z (slower, wider)")
    ap.add_argument("--out", default="", help="write JSON here")
    a = ap.parse_args()

    seed, gl = a.seed.strip(), a.country.lower()
    seen, groups = Counter(), {"questions": set(), "commercial": set(), "compare": set(), "other": set()}

    mods = [("", seed)]
    mods += [("questions", f"{m} {seed}") for m in QUESTIONS]
    mods += [("commercial", f"{seed} {m}") for m in COMMERCIAL]
    mods += [("compare", f"{seed} {m}") for m in COMPARE]
    if a.alphabet:
        mods += [("other", f"{seed} {c}") for c in string.ascii_lowercase]

    print(f"Mining “{seed}” for market {gl.upper()} — {len(mods)} expansions…", file=sys.stderr)
    for bucket, term in mods:
        for s in suggest(term, gl, a.lang):
            s = s.strip().lower()
            if seed.lower() not in s:          # keep it on-topic
                continue
            seen[s] += 1
            if any(s.startswith(q + " ") for q in QUESTIONS) or s.endswith("?"):
                groups["questions"].add(s)
            elif any(m in s for m in COMMERCIAL):
                groups["commercial"].add(s)
            elif any(f" {m} " in f" {s} " for m in COMPARE):
                groups["compare"].add(s)
            else:
                groups[bucket or "other"].add(s)
        time.sleep(0.12)                        # be polite to the endpoint

    LABEL = {"questions": "❓ QUESTIONS (what people actually ask)",
             "commercial": "💰 COMMERCIAL INTENT (cost, near me, repair — closest to a lead)",
             "compare": "⚖️  COMPARISONS", "other": "🔍 RELATED"}
    out = {"seed": seed, "market": gl, "generated": time.strftime("%Y-%m-%d"), "groups": {}}
    for k in ["questions", "commercial", "compare", "other"]:
        items = sorted(groups[k], key=lambda s: (-seen[s], s))
        if not items:
            continue
        out["groups"][k] = [{"query": s, "recurrence": seen[s]} for s in items]
        print(f"\n{LABEL[k]}  ({len(items)})")
        for s in items[:20]:
            print(f"   {seen[s]:>2}×  {s}")

    if a.stack:
        qs = stack_questions(seed, a.stack)
        if qs:
            out["stackexchange"] = qs
            print(f"\n💬 REAL Q&A — stackexchange/{a.stack}  ({len(qs)})")
            for q in qs[:10]:
                print(f"   ↑{q['score']:>3} {q['answers']}a  {q['title'][:70]}")

    total = sum(len(v) for v in out["groups"].values())
    print(f"\n── {total} unique queries. Recurrence = how many expansions surfaced it "
          f"(higher = stronger signal).", file=sys.stderr)
    if a.out:
        with open(a.out, "w") as f:
            json.dump(out, f, indent=2, ensure_ascii=False)
        print(f"── saved {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
