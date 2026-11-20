# Practice Datasets

Small CSVs for the exercises, all from the course's running project — the office move — so your practice
connects into one story. Open them in any spreadsheet. (Fictional data; no real company or personal info.)

| File | What's in it | Use it for |
|---|---|---|
| `wbs-tasks.csv` | 7 tasks with duration, predecessor, owner, critical-path flag | Lesson 6 — lay out a **Gantt** and trace the critical path |
| `budget.csv` | Cost lines: estimate vs actual-to-date (baseline 114,400) | Lesson 7 — build a **budget**; compute variance |
| `risk-register.csv` | 7 risks with probability, impact, score, response | Lesson 8 — rank risks and plan responses |

## Try these
1. **Schedule** — from `wbs-tasks.csv`, which tasks form the longest dependent chain (critical path)? Which has float?
2. **Budget** — in `budget.csv`, add a variance column (estimate − actual). Which line overruns? Still within baseline?
3. **Risk** — sort `risk-register.csv` by score (probability × impact). What's the top risk, and is its response right?

**Answer key:** critical path = lease → design → build → IT → move-in (furniture & packing have float);
the fit-out line overruns (+6,000); the top risk is the fit-out delay (score 15), handled by avoid + mitigate.
