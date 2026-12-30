---
name: signal
description: "YouTube growth, packaging, retention & outlier intelligence (EN/ID) with 7 stdlib Python CLI tools (hook scoring, title/thumbnail lint, EDL dead-air cut, chapters, retention, outliers). Use when auditing YouTube titles, thumbnails, hooks, chapters, retention, or outliers. NOT for drafting full scripts (scribe)."
license: MIT
compatibility: Python 3.10+ stdlib (zero external dependencies)
---

# Signal — YouTube Channel Growth & Analytics Suite

End-to-end YouTube creator operations tailored for **tech, robotics, AI, and 3D channels** (bilingual **English + Bahasa Indonesia**, 100% free local CLI tools, zero API keys).

**Non-Publishing Ethical Gate**: `SIGNAL` writes, scores, lints, and diagnoses — **you review and publish**. Every deliverable ends with: **`Ship it, or change it?`**

---

## 11-Command Matrix
- **Golden Starter**: [`templates/youtube_packaging_check.json`](templates/youtube_packaging_check.json) (EN/ID title, 0–2s hook, thumbnail contrast, chapters, and retention checklist).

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

## Quick Workflow

1. Copy [`templates/youtube_packaging_check.json`](templates/youtube_packaging_check.json) and fill target language, topic, and candidates.
2. Score hooks and titles via `python -B scripts/hookscore.py --hook "..."` and `python -B scripts/title.py --title "..." --thumb "..."`.
3. For existing videos, run `deadair.py`, `chapters.py`, or `retention.py` against `.srt` / `retention.csv`.
4. Deliver ranked recommendations ending with **`Ship it, or change it?`** (never auto-publish).

## Top Pitfalls

- **Title/thumbnail duplication:** Repeating the same words wastes click surface; pair curiosity with clarity.
- **Invented metrics:** Never guess subscriber counts, CTR, or retention numbers — mark missing data clearly.
- **Auto-publishing:** Signal lints and diagnoses only; user always approves publication.
- **Skipping test suite after script edits:** Always run `python -B tests/test_signal_tools.py`.

## Example Prompt → Output

- *Prompt:* "Lint this Indonesian YouTube title + thumbnail pair and score the 0–2s hook."
- *Output:* `hookscore.py` + `title.py` JSON verdicts, improved packaging pair, and `Ship it, or change it?`

## Mandatory Self-Audit Gate

1. Never invent numbers, subscriber counts, or analytics — mark missing metrics as needed.
2. Run `python -B scripts/hookscore.py` and `python -B scripts/title.py` before delivering any script or title/thumbnail package.
3. Run `python -B tests/test_signal_tools.py` after any script change to verify all 7 CLI tools pass cleanly.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. language (`ID / EN`), niche, and packaging angle (`curiosity / how-to / outlier`)) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: SIGNAL` (or `Skill: SIGNAL (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code Projects)
- Auto `git init` + binary/secret `.gitignore` (scraped dumps, transcripts/media, caches, `.env*`) if missing, and create structured `git commit` (`feat:`/`fix:`/`chore:`) after every verified CLI/analytics iteration.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill SIGNAL --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).