# Packaging, Scripting, SEO, Chapters & Shorts

> Playbooks for `/yt-script`, `/yt-package`, `/yt-seo`, `/yt-chapters`, and `/yt-shorts`. Every workflow delegates Voice DNA & Anti-AI polish to `SCRIBE` and ends with: **Ship it, or change it?**

---

## 1. `/yt-script` — 21 Formulas & Scored Beats

**First 15 seconds = the whole job**: confirm the title's click promise, open a curiosity gap, and prove the payoff exists.

1. Write **5 hook candidates** from `scripts/hooks.json` (bilingual EN/ID).
2. Score all 5 via `python -B scripts/hookscore.py hooks.txt`; present the **top 2** with their 5-property breakdown (`SPECIFICITY`, `ADDRESS`, `STAKES`, `CURIOSITY`, `BREVITY`).
3. **The Turn (0:15–0:45)**: State what the video delivers in 1 sentence and start immediately — zero channel intro, zero early subscribe pitch.
4. **The Body**: One idea per beat, each marked with `[ON SCREEN: ...]` (ready for `STUDIO` / `ATELIER` / `KURA` or screen recording).
5. **The Payoff & Close**: Deliver the exact promised artifact, then **one clear ask**.

---

## 2. `/yt-package` — Paired Title + Thumbnail Linter

Title and thumbnail are **one click surface**. Never repeat thumbnail text inside the title.

- Run `python -B scripts/title.py --title "..." --thumb "..."` across **10 candidates**; present the **top 3**.
- **Desktop cut**: `<= 60 chars`. **Mobile feed cut**: subject must survive inside **40 chars**.
- **All-caps ceiling**: max `2` ALL-CAPS words.
- **Thumbnail text ceiling**: max `3–4` bold words that complement (not duplicate) the title.
- Include a visual thumbnail brief for the winner: subject/expression, framing, 3-word text, and high-contrast background.

---

## 3. `/yt-seo` — Search-Query-First Metadata

Tags are weak disambiguation signals (`<= 15` max: tool names, spellings, abbreviations). Put real effort into:
1. **3 Target Search Queries** the video should win — verify those exact words appear in the title + first 2 description lines.
2. **Above-the-Fold Hook (Lines 1–2)** + primary resource/repo link before the "Show more" fold.
3. **Validated Chapters** from `/yt-chapters` + concise breakdown of who it's for and what tools/specs are covered.

---

## 4. `/yt-chapters` — Validated Timestamps

Run `python -B scripts/chapters.py transcript.srt --target 7`.
YouTube silently ignores chapter blocks that violate any rule:
- First entry MUST be `00:00` (or `0:00`).
- Minimum **3 chapters**.
- Each chapter MUST be **>= 10 seconds**.
Retitle generated topic-word drafts into 3–5 word curiosity/promise labels in the creator's voice.

---

## 5. `/yt-shorts` — Self-Contained Clip Extraction

A Short is NOT "the best moment" — it is a **20–55s moment that survives without surrounding context**:
1. Opens on a complete thought, contains a turn/proof, and ends on a punchy line.
2. **Rewrite the first line** for cold Shorts viewers and score it via `scripts/hookscore.py`.
3. Add **on-screen text (0–2s)** using different words from the spoken hook, a **loop point** back to line 1, and 9:16 crop notes.
