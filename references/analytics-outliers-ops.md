# Analytics, Outliers, EDL, Comments, Planning & Audits

> Playbooks for `/yt-viral`, `/yt-retention`, `/yt-edit`, `/yt-comment`, `/yt-plan`, and `/yt-audit`. Read public listings only (never private account scraping) and end every run with: **Ship it, or change it?**

---

## 1. `/yt-viral` — Channel-Relative Outlier Engine

Raw view counts measure channel size, not idea strength. Measure each video as a **multiple of its own channel's median** (minimum **4 videos/channel**).

```bash
python -B scripts/collect_channel.py https://www.youtube.com/@handle --max 30 --out collected.json
python -B scripts/swipe.py collected.json --min 2.0
```

- Present the **top 5 outliers**, their multiple (`e.g., 4.2x`), matched `hooks.json` title formula (remembering it classifies title words, not full video causation), and the **1 repeatable structural pattern** the creator can adapt in their own voice this week.

---

## 2. `/yt-retention` — Retention Leak Diagnosis

Export CSV from YouTube Studio (`Analytics -> Engagement -> Audience retention -> Download`).

```bash
python -B scripts/retention.py retention.csv --duration 600 --transcript transcript.srt
```

Three distinct problems, three distinct fixes:
- **HOOK LEAK (0–30s)**: `< 25%` drop is healthy. Fixes live in the **first 15 seconds of script**, not editing.
- **CLIFFS (steep drops >= 0.8%)**: Pinpoint exact seconds and spoken words via `--transcript` (un-signposted topic switch, slow setup, early payoff).
- **SLIDE (steady middle bleed)**: Pacing issue — tighten/cut dead sections, don't rewrite.
- If hook & slide are healthy, the bottleneck is CTR/packaging -> hand off to `/yt-package`.

---

## 3. `/yt-edit` — Edit Decision List (EDL)

```bash
python -B scripts/deadair.py transcript.srt --floor 0.45
```

Generates timecoded cuts without touching media:
- **DEAD**: Silences > floor, trimmed from the **middle** so speech keeps natural breath.
- **FILLER**: Pure filler cues (EN + ID: `um`, `uh`, `eee`, `anu`, `kayak`, `gitu`, `basically`).
- **REPEAT**: Restarted sentences (compares against last non-filler speech cue to catch retakes separated by `"um"`/`"eee"`).

---

## 4. `/yt-comment` — 4-Pile Comment Triage

Sort pasted comments into 4 piles with counts first:
1. **Questions** (answer in first sentence; harvest repeats for future videos)
2. **Corrections** (acknowledge plainly and thank them)
3. **Praise** (brief, specific replies — avoid robotic copy-paste)
4. **Bait** (skip, zero comebacks)
Keep replies `< 30 words`, pick **1 high-value question to Pin**, and heart generously.

---

## 5. `/yt-plan` — Capacity-Fit Weekly Schedule

Use known weekly capacity and existing drafts. If unknown, provide the adjustable default schedule below. Ask only when a fixed commitment depends on missing availability.
Default sustainable week (3 uploads, 4 empty buffer days):
- **1 Anchor** (deepest value, published on analytics' best day)
- **1 Cheap Win** (comment follow-up, clip breakdown, or quick demo)
- **3 Shorts** (extracted from the Anchor via `/yt-shorts`)
Always note total hours and what to drop first if the week slips.

---

## 6. `/yt-audit` — One-Fix Channel Audit

Review in order: (1) last 10 titles via `title.py`, (2) thumbnails shrunk to mobile feed size, (3) first 15s of last 3 videos via `hookscore.py`, (4) upload consistency, (5) retention CSV if available.
Deliver: **1 highest-leverage fix for this week**, **3 concrete things already working**, and **what NOT to touch yet**. Never dump a 20-item checklist.
