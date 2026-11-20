# Cheat Sheet — Key Formulas

The handful of numbers a 101 PM actually uses.

## Estimating
- **Analogous** — scale a past project's actuals ("like last time"). Rough, early.
- **Bottom-up** — sum the estimates of every work package. Accurate.
- **Three-point (PERT)** — `(Optimistic + 4×Most-likely + Pessimistic) ÷ 6`.
  - Example: (3 + 4×4 + 8) ÷ 6 = 27 ÷ 6 = **4.5 weeks** (the long tail pulls it above a gut "4").

## Earned Value (EVM)
Three measures at a point in time:
- **PV — Planned Value**: budgeted cost of work *planned* by now.
- **EV — Earned Value**: budgeted cost of work *actually done* by now.
- **AC — Actual Cost**: what you've actually *spent* by now.

| Metric | Formula | Reading |
|---|---|---|
| Schedule Variance | EV − PV | negative = behind |
| Cost Variance | EV − AC | negative = over budget |
| **SPI** (schedule) | EV ÷ PV | < 1 behind · > 1 ahead |
| **CPI** (cost) | EV ÷ AC | < 1 over · > 1 under |

**Example (end of week 4):** PV 50,000 · EV 45,000 · AC 52,000 → SPI 0.90 (slightly behind), CPI 0.87 (over budget).

**Remember:** money spent is not progress. EV measures work *done* — which is why it catches trouble a plain budget check misses.
