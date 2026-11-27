#!/usr/bin/env python3
"""retention.py — Analyze YouTube Studio audience-retention CSV exports (hook leak, cliffs, slide)."""

from __future__ import annotations

import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deadair import load as load_transcript  # noqa: E402


def load_csv(path: str) -> list[tuple[float, float]]:
    rows = []
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
        for r in csv.reader(fh):
            nums = []
            for c in r:
                c = c.strip().replace("%", "").replace(",", "")
                try:
                    nums.append(float(c))
                except ValueError:
                    nums.append(None)
            vals = [n for n in nums if n is not None]
            if len(vals) >= 2:
                rows.append((vals[0], vals[1]))
    return rows


def main() -> None:
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    tr = a[a.index("--transcript") + 1] if "--transcript" in a and a.index("--transcript") + 1 < len(a) else None
    dur = float(a[a.index("--duration") + 1]) if "--duration" in a and a.index("--duration") + 1 < len(a) else None
    skip_vals = {x for x in (tr, str(dur) if dur is not None else None) if x is not None}
    files = [x for x in a if not x.startswith("--") and x not in skip_vals]
    if not files or not os.path.exists(files[0]):
        print(__doc__)
        sys.exit(1)

    rows = load_csv(files[0])
    if len(rows) < 8:
        print("could not read at least 8 data points from CSV")
        sys.exit(1)

    xs = [r[0] for r in rows]
    ys = [r[1] for r in rows]
    pct_axis = max(xs) <= 100.5

    def at(x: float) -> float:
        return (x / 100.0 * dur) if (pct_axis and dur) else x

    start = ys[0] or 100.0
    cutoff = 30.0 if not pct_axis else (30.0 / dur * 100 if dur else 10.0)
    hook_end = min((y for x, y in rows if x <= cutoff), default=start)
    hook_leak = start - hook_end

    drops = []
    for i in range(1, len(rows)):
        d = ys[i - 1] - ys[i]
        span = (xs[i] - xs[i - 1]) or 1.0
        drops.append((d / span, xs[i - 1], xs[i], d))
    drops.sort(reverse=True)
    cliffs = [
        {
            "from": round(a1, 2),
            "to": round(b1, 2),
            "lost": round(d, 2),
            "at_seconds": round(at(a1), 1) if (not pct_axis or dur) else None,
        }
        for _, a1, b1, d in drops[:5]
        if d >= 0.8
    ]

    mid = [(x, y) for x, y in rows if x >= cutoff]
    slide = ((mid[0][1] - mid[-1][1]) / ((mid[-1][0] - mid[0][0]) or 1.0)) if len(mid) >= 2 else 0.0

    said = {}
    if tr and os.path.exists(tr):
        cues = load_transcript(tr)
        for c in cliffs:
            sec = c["at_seconds"]
            if sec is not None:
                near = [t for s, e, t in cues if s <= sec + 4 and e >= sec - 4]
                said[str(c["from"])] = " ".join(near)[:140]

    out = {
        "points": len(rows),
        "start": start,
        "hook_leak": round(hook_leak, 2),
        "end": ys[-1],
        "cliffs": cliffs,
        "slide_per_unit": round(slide, 3),
        "said": said,
    }
    if as_json:
        print(json.dumps(out, indent=2))
        return

    verdict = "healthy" if hook_leak < 25 else "leaking" if hook_leak < 40 else "severe"
    print(f"\n  {files[0]}   {len(rows)} points   {ys[0]:.1f}% -> {ys[-1]:.1f}%\n")
    print(f"  HOOK LEAK   {hook_leak:.1f}% lost in opening [{verdict}]")
    print("  CLIFFS      moments people actually left")
    for c in cliffs:
        where = f"{c['at_seconds']:.0f}s" if c["at_seconds"] is not None else f"{c['from']}"
        line = f'   "{said.get(str(c["from"]), "")}"' if said else ""
        print(f"    -{c['lost']:5.1f}%  at {where:>8}{line}")
    if not cliffs:
        print("    none steeper than 0.8%")
    print(f"\n  SLIDE       {slide:.3f}% per unit across middle\n")


if __name__ == "__main__":
    main()
