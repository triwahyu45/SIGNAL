#!/usr/bin/env python3
"""swipe.py — Rank niche outlier videos by multiple over their OWN channel's median."""

from __future__ import annotations

import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json"), encoding="utf-8"))["hooks"]


def classify(title: str) -> str:
    scored = []
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, title, re.I))
        if n:
            scored.append((n, f["name"]))
    scored.sort(reverse=True)
    return scored[0][1] if scored else "Unclassified"


def main() -> None:
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    lo = float(a[a.index("--min") + 1]) if "--min" in a and a.index("--min") + 1 < len(a) else 1.5
    files = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not files or not os.path.exists(files[0]):
        print(__doc__)
        sys.exit(1)

    rows = json.load(open(files[0], encoding="utf-8", errors="replace"))
    if isinstance(rows, dict):
        rows = rows.get("videos", [])

    by: dict[str, list[dict]] = {}
    for r in rows:
        by.setdefault(r.get("channel", "?"), []).append(r)

    out, thin = [], []
    for ch, vids in by.items():
        views = [float(v.get("views", 0) or 0) for v in vids]
        med = statistics.median(views) if views else 0
        if len(vids) < 4:
            thin.append((ch, len(vids)))
            continue
        for v in vids:
            m = (float(v.get("views", 0) or 0) / med) if med else 0
            out.append({
                "channel": ch,
                "title": v.get("title", ""),
                "views": int(v.get("views", 0) or 0),
                "median": int(med),
                "multiple": round(m, 2),
                "formula": classify(v.get("title", "")),
                "url": v.get("url", ""),
            })

    out = [r for r in out if r["multiple"] >= lo]
    out.sort(key=lambda r: -r["multiple"])
    if as_json:
        print(json.dumps({"outliers": out, "skipped_thin_channels": thin}, indent=2))
        return

    print(f"\n  {len(rows)} videos across {len(by)} channels, outliers >= {lo}x\n")
    for r in out[:25]:
        print(f"    {r['multiple']:5.2f}x  {r['views']:>9,}  vs {r['median']:>9,} median   {r['channel'][:22]:<22} {r['title'][:52]}")
        print(f"            {r['formula']}")
    if thin:
        print("\n  skipped thin channel(s) (<4 videos): " + ", ".join(f"{c} ({n})" for c, n in thin[:6]))
    print()


if __name__ == "__main__":
    main()
