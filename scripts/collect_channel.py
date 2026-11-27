#!/usr/bin/env python3
"""collect_channel.py — Collect public YouTube channel video listings via local yt-dlp (zero API keys/cookies)."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def parse_ytdlp_lines(raw_text: str, fallback_channel: str = "Unknown") -> list[dict]:
    """Parse newline-delimited JSON output from `yt-dlp --flat-playlist --dump-json`."""
    rows: list[dict] = []
    for line in raw_text.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        vid_id = d.get("id") or ""
        url = d.get("url") or (f"https://www.youtube.com/watch?v={vid_id}" if vid_id else "")
        if vid_id and not url.startswith("http"):
            url = f"https://www.youtube.com/watch?v={vid_id}"
        rows.append({
            "channel": d.get("channel") or d.get("uploader") or fallback_channel,
            "title": d.get("title") or "",
            "views": int(d.get("view_count") or 0),
            "url": url,
            "duration": int(d.get("duration") or 0),
        })
    return rows


def collect_url(url: str, max_items: int) -> list[dict]:
    cmd = [
        "yt-dlp",
        "--flat-playlist",
        "--dump-json",
        "--playlist-end",
        str(max_items),
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or f"yt-dlp exited with code {res.returncode}")
    return parse_ytdlp_lines(res.stdout, fallback_channel=url)


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect public YouTube channel listings for swipe.py.")
    parser.add_argument("urls", nargs="+", help="One or more public YouTube channel/videos URLs")
    parser.add_argument("--max", type=int, default=30, help="Max videos per channel (default: 30)")
    parser.add_argument("--out", default="collected.json", help="Output JSON path (default: collected.json)")
    args = parser.parse_args()

    all_rows: list[dict] = []
    for u in args.urls:
        all_rows.extend(collect_url(u, max(4, args.max)))

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(all_rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Collected {len(all_rows)} videos -> {out_path}")


if __name__ == "__main__":
    main()
