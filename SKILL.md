---
name: signal
description: YouTube Channel Growth, Packaging, Retention Analytics & Outlier Intelligence skill (bilingual EN/ID) with 7 zero-dependency Python 3 CLI tools for hook scoring, title+thumbnail linting, EDL dead-air cutting, chapter validation, retention diagnostics, and outlier mining. Use when auditing YouTube packaging, retention, or outliers. Do NOT use for drafting full scripts (use scribe).
license: MIT
compatibility: Python 3.10+ stdlib (zero external dependencies)
---

# Signal — YouTube Channel Growth & Analytics Suite

End-to-end YouTube creator operations tailored for **tech, robotics, AI, and 3D channels** (bilingual **English + Bahasa Indonesia**, 100% free local CLI tools, zero API keys).

**Non-Publishing Ethical Gate**: `SIGNAL` writes, scores, lints, and diagnoses — **you review and publish**. Every deliverable ends with: **`Ship it, or change it?`**

---

## 11-Command Matrix

| Workflow | Goal | Reference |
| :--- | :--- | :--- |
| `/yt-script` | 5 hooks from 21 EN/ID formulas + scored beats | [`references/packaging-scripting-seo.md`](references/packaging-scripting-seo.md) |
| `/yt-package` | Title + thumbnail paired as 1 click surface | [`references/packaging-scripting-seo.md`](references/packaging-scripting-seo.md) |
| `/yt-seo` | Search-query-first description, above-fold link & tags | [`references/packaging-scripting-seo.md`](references/packaging-scripting-seo.md) |
| `/yt-chapters` | Validated `00:00` chapters (>=3, >=10s each) | [`references/packaging-scripting-seo.md`](references/packaging-scripting-seo.md) |
| `/yt-shorts` | Self-contained 20–55s clips with rewritten hooks | [`references/packaging-scripting-seo.md`](references/packaging-scripting-seo.md) |
| `/yt-viral` | Channel-relative outlier mining (`>= 2.0x` median) | [`references/analytics-outliers-ops.md`](references/analytics-outliers-ops.md) |
| `/yt-retention` | Diagnose Hook Leak, Cliffs, and Middle Slide | [`references/analytics-outliers-ops.md`](references/analytics-outliers-ops.md) |
| `/yt-edit` | EDL for dead air, EN/ID fillers, and retakes | [`references/analytics-outliers-ops.md`](references/analytics-outliers-ops.md) |
| `/yt-comment` | 4-pile comment triage + pin recommendation | [`references/analytics-outliers-ops.md`](references/analytics-outliers-ops.md) |
| `/yt-plan` | Capacity-fit weekly calendar (1 anchor + 1 cheap + 3 Shorts) | [`references/analytics-outliers-ops.md`](references/analytics-outliers-ops.md) |
| `/yt-audit` | Full channel audit ending in ONE highest-leverage fix | [`references/analytics-outliers-ops.md`](references/analytics-outliers-ops.md) |

---

## 7 Zero-Dependency CLI Tools (`scripts/`)

| Script | Usage | Output |
| :--- | :--- | :--- |
| `hookscore.py` | `python -B scripts/hookscore.py --hook "..."` | 5-property EN/ID hook score (`60% mean + 40% min`) |
| `title.py` | `python -B scripts/title.py --title "..." --thumb "..."` | 60/40 char truncation, duplication & vagueness lint |
| `deadair.py` | `python -B scripts/deadair.py transcript.srt --floor 0.45` | EDL (`DEAD`, `FILLER`, `REPEAT` retakes) |
| `chapters.py` | `python -B scripts/chapters.py transcript.srt --target 7` | Validated YouTube chapters (`00:00`, >=3, >=10s) |
| `retention.py` | `python -B scripts/retention.py retention.csv --transcript a.srt` | Hook leak (<25%), cliffs + transcript line, slide |
| `collect_channel.py` | `python -B scripts/collect_channel.py <URL> --max 30 --out c.json` | Public `yt-dlp` listing collector (zero cookies/keys) |
| `swipe.py` | `python -B scripts/swipe.py c.json --min 2.0` | Outlier rank by own-channel median multiple + formula |

---

## Ecosystem Delegation

- **Voice DNA & Anti-AI Polish**: Delegate spoken rhythm, Indonesian/English Voice DNA matching, and Anti-AI slop removal to **`SCRIBE`**.
- **Video, Motion & 3D Production**: Hand approved `[ON SCREEN: ...]` beats to **`STUDIO`**, **`DIRECTOR`**, **`ATELIER`**, and **`KURA`**.
- **Audio & Whisper Transcription**: Generate `.srt` / `.vtt` transcripts and `-14 LUFS` voiceovers via **`SONIC`**.
- **Instagram Companion Ops**: Use **`KITSUNE`** for IG DM/Story/MuMu automation.

---

## Mandatory Self-Audit Gate

1. Never invent numbers, subscriber counts, or analytics — mark missing metrics as needed.
2. Run `python -B scripts/hookscore.py` and `python -B scripts/title.py` before delivering any script or title/thumbnail package.
3. Run `python -B tests/test_signal_tools.py` after any script change to verify all 7 CLI tools pass cleanly.
