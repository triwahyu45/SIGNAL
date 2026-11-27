#!/usr/bin/env python3
"""chapters.py — Generate and validate YouTube chapters (00:00 start, >=3 entries, >=10s each)."""

from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deadair import load  # noqa: E402

STOP = set(
    "the a an of for to in on and or is are was were be been with this that it as at by from "
    "you your i my we our they them he she but so if then than there here what which who how "
    "when where why not no yes do does did just really very like about into over out up down "
    "can could will would should have has had get got make made go going went one two "
    "yang dan di ke dari untuk dengan ini itu kamu saya aku mereka kita pada juga sudah belum "
    "bisa akan kalau karena jadi tapi atau ada tidak bukan buat lagi saja cuma".split()
)


def keywords(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z']{4,}", text.lower()) if w not in STOP}


def mmss(t: float) -> str:
    sec = int(t)
    h, m, s = sec // 3600, (sec % 3600) // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def main() -> None:
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    target = int(a[a.index("--target") + 1]) if "--target" in a and a.index("--target") + 1 < len(a) else 7
    files = [x for x in a if not x.startswith("--") and not x.isdigit()]
    if not files or not os.path.exists(files[0]):
        print(__doc__)
        sys.exit(1)

    cues = load(files[0])
    if len(cues) < 6:
        print("too few cues to chapter")
        sys.exit(1)

    dur = cues[-1][1]
    cand = []
    for i in range(1, len(cues)):
        gap = cues[i][0] - cues[i - 1][1]
        before = " ".join(c[2] for c in cues[max(0, i - 12):i])
        after = " ".join(c[2] for c in cues[i:i + 12])
        kb, ka = keywords(before), keywords(after)
        shift = 1 - (len(kb & ka) / len(kb | ka)) if (kb | ka) else 0
        cand.append((gap * 1.6 + shift * 3.2, cues[i][0], i))
    cand.sort(reverse=True)

    picked, min_len = [0.0], 10.0
    for _, t, _ in cand:
        if len(picked) >= target:
            break
        if all(abs(t - p) >= min_len for p in picked) and dur - t >= min_len:
            picked.append(t)
    picked.sort()

    chapters = []
    for n, t in enumerate(picked):
        end = picked[n + 1] if n + 1 < len(picked) else dur
        text = " ".join(c[2] for c in cues if c[0] >= t and c[1] <= end)
        kw = list(keywords(text))
        kw.sort(key=lambda w: -text.lower().count(w))
        title = " ".join(w.capitalize() for w in kw[:3]) or f"Section {n + 1}"
        chapters.append({
            "start": round(t, 2),
            "label": mmss(t),
            "draft_title": title,
            "seconds": round(end - t, 2),
        })

    ok = len(chapters) >= 3 and chapters[0]["start"] == 0 and all(c["seconds"] >= min_len for c in chapters)
    if as_json:
        print(json.dumps({"valid": ok, "chapters": chapters}, indent=2))
        return
    print()
    for c in chapters:
        print(f"  {c['label']} {c['draft_title']}")
    note = "" if ok else "  -- INVALID: YouTube needs 3+ chapters, 00:00 start, and >=10s each"
    print(f"\n  {len(chapters)} chapters{note}\n")


if __name__ == "__main__":
    main()
