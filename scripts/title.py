#!/usr/bin/env python3
"""title.py — Lint a YouTube title + thumbnail pairing (bilingual EN + ID)."""

from __future__ import annotations

import json
import os
import re
import sys

DESKTOP, MOBILE, HARD = 60, 40, 100
VAGUE = {
    "amazing", "incredible", "insane", "crazy", "huge", "massive", "ultimate", "best", "powerful",
    "secret", "revolutionary", "mindblowing", "epic", "perfect", "complete", "everything",
    "keren", "gila", "dahsyat", "terbaik", "hebat", "rahasia", "sempurna", "lengkap",
}
STOP = {
    "the", "a", "an", "of", "for", "to", "in", "on", "and", "or", "is", "are", "with", "your",
    "you", "my", "i", "this", "that", "it", "how", "what", "why",
    "yang", "dan", "di", "ke", "dari", "untuk", "dengan", "ini", "itu", "kamu", "saya", "aku",
    "cara", "apa", "kenapa", "gimana", "buat", "pada",
}


def words(t: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", t.lower())


def check(title: str, thumb: str | None = None) -> dict:
    t = title.strip()
    n = len(t)
    issues, good = [], []
    if n > HARD:
        issues.append(("length", f"{n} chars — exceeds YouTube's {HARD}-char limit"))
    elif n > DESKTOP:
        issues.append(("length", f"{n} chars — desktop search cuts near {DESKTOP}"))
    else:
        good.append(f"{n} chars, fits inside {DESKTOP}-char desktop cut")

    if n > MOBILE:
        head = t[:MOBILE].rsplit(" ", 1)[0]
        issues.append(("mobile", f'mobile feed shows ~"{head}..." — check subject survives'))

    caps = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if len(caps) > 2:
        issues.append(("shouting", f"{len(caps)} ALL-CAPS words — keep <= 2"))
    elif caps:
        good.append(f"{len(caps)} ALL-CAPS word for emphasis")

    v = [w for w in words(t) if w in VAGUE]
    if v:
        issues.append(("vague", f"{', '.join(sorted(set(v)))} — swap for a number, tool, or name"))

    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums:
        good.append(f"concrete figure ({', '.join(nums[:3])})")
    else:
        issues.append(("no-number", "no number or concrete figure"))

    if t.endswith("?"):
        good.append("open question in title")

    front = [w for w in words(t)[:3] if w not in STOP]
    if not front:
        issues.append(("front-load", "first 3 words are filler — move the subject forward"))

    if thumb:
        tw, hw = set(words(t)) - STOP, set(words(thumb)) - STOP
        shared = tw & hw
        if shared:
            issues.append(("duplicate", f"thumbnail repeats title on {', '.join(sorted(shared))}"))
        else:
            good.append("thumbnail and title use distinct words")
        if len(words(thumb)) > 4:
            issues.append(("thumb-length", f"{len(words(thumb))} words on thumbnail — aim for <= 3-4"))

    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "chars": n, "score": score, "issues": issues, "good": good}


def show(r: dict) -> None:
    print(f'\n  "{r["title"]}"')
    print(f"  {r['chars']} chars   score {r['score']}/100")
    for k, m in r["issues"]:
        print(f"    x  {k:<12} {m}")
    for m in r["good"]:
        print(f"    ok              {m}")


def main() -> None:
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a and a.index("--thumb") + 1 < len(a) else None
    if "--title" in a and a.index("--title") + 1 < len(a):
        rows = [check(a[a.index("--title") + 1], thumb)]
    elif a and os.path.exists(a[0]):
        rows = [check(l, thumb) for l in open(a[0], encoding="utf-8", errors="replace").read().splitlines() if l.strip()]
    else:
        print(__doc__)
        sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json:
        print(json.dumps(rows, indent=2))
        return
    for r in rows:
        show(r)
    print()


if __name__ == "__main__":
    main()
