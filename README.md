# Project Management 101 — a self-study course

A practical, beginner-friendly course in running projects the disciplined way — **charter, scope,
schedule, budget, risk, a team and stakeholders** — so your projects land on time and on purpose.
It's a small static website (plus an audio podcast) you open in any browser. Built as a sibling to
the Lean Six Sigma and Systematic Problem Solving courses, in the same style.

> **Start here:** open **`index.html`** in a web browser (double-click it). That's the course home.

**Live site:** https://icechathuranga.github.io/project-management-101/

---

## How the course works

One clear life cycle runs through everything — **Initiate → Plan → Execute → Monitor & Control → Close** —
and every method (waterfall, agile, PMBOK, Scrum) is a flavour of it. **17 short lessons** across
**7 modules**, each with four parts:

1. **Listen / read** — the idea in plain, spoken words (or play the audio episode).
2. **Key terms** — every new word defined the first time.
3. **Do this** — a small exercise with a ready-made template or dataset.
4. **Self-check** — three questions with hidden answers.

One ordinary project — *relocating a company to a new office* — threads through every lesson, so the
tools connect into a single story. Tick each lesson off on the home page; progress saves in the browser.

### The curriculum

| Module | Lessons | Focus |
|---|---|---|
| 0 · Foundations | 1–2 | What a project is; the life cycle & approaches (waterfall/agile/hybrid) |
| 1 · Initiate | 3–4 | Business case & charter; stakeholders & communication |
| 2 · Plan — Scope & Schedule | 5–7 | WBS; **critical path & Gantt**; estimating & budget |
| 3 · Plan — Risk & Quality | 8–9 | Risk register; quality & procurement |
| 4 · Execute & Lead | 10–12 | Kickoff & RACI; status & communication; **agile (Scrum/Kanban)** |
| 5 · Monitor & Control | 13–14 | Baselines & **earned value**; change control |
| 6 · Close & Master It | 15–17 | Handover & lessons learned; choosing your approach; full capstone |

---

## Folder map

- **`index.html`** — the course home page (open this first).
- **`lessons/`** — the 7 lesson pages.
- **`podcast.html`** + **`podcast/`** — the audio version: narration scripts (`*.txt`) and MP3s.
- **`tools/`** — 10 fill-in templates (charter, WBS, Gantt, risk register, RACI, budget…).
- **`reference/`** — roadmap, approaches map, agile cheat sheet, formulas, glossary, resources, datasets.
- **`datasets/`** — small practice CSVs used in the exercises (the office-move data).
- **`content/`** — the editable HTML source fragments for each page.
- **`assets/`** — shared stylesheet and script.
- **`scripts/`** — `build.py` (regenerates the site) and `gen_audio.py` (regenerates the podcast).
- **`progress-tracker.md`**, **`glossary.md`**, **`resources.md`**, **`cheat-sheets/`** — printable companions.

---

## Editing & rebuilding

- **Edit lesson/tool/reference text:** change the fragments in **`content/`**, then rebuild:
  ```bash
  python3 scripts/build.py
  ```
  This regenerates all HTML and `assets/curriculum.js` from the single curriculum in `build.py`.
- **Edit the podcast:** change a script in `podcast/*.txt`, then:
  ```bash
  python3 scripts/gen_audio.py            # only missing/changed files
  python3 scripts/gen_audio.py --force    # all of them
  python3 scripts/gen_audio.py --voice en-US-AndrewNeural   # a different voice
  ```
  Requires [`edge-tts`](https://pypi.org/project/edge-tts/) and `ffmpeg`. Default voice: `en-GB-SoniaNeural`.

`assets/style.css` and `assets/app.js` are hand-written and stable — the build doesn't touch them.

---

## Credits

Built with Claude Code. Tool histories (Gantt, CPM/PERT, PMBOK, the Agile Manifesto, Scrum) were
fact-checked. The running example is fictional and uses no real company or personal data.
