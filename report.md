# Data Center Lab 4 — PuE and Energy Cost Analysis

**Objective:** PuE calculation and its effect on data center operating costs.

**Data source:** NordPool aggregate electricity price for Lithuania, 2024-03-01: **€52.47/MWh** (energyineu.com).

---

## Task 1: Annual savings (6 MW IT, PuE 1.8 → 1.3)

| Parameter | Value |
|-----------|-------|
| IT power | 6 MW |
| PuE (old → new) | 1.8 → 1.3 |
| Power saved | 3.0 MW |
| Energy saved | 26,280 MWh/year |

**Annual savings: €1,378,911.60**

---

## Task 2: Investment payback (4 MW IT, €500k, PuE 1.6 → 1.3)

| Parameter | Value |
|-----------|-------|
| Investment | €500,000 |
| Annual savings | €551,564.64 |
| Payback period | **0.91 years** (~11 months) |

---

## Task 3: Seasonal model (half winter, half summer)

| Scenario | Winter (€/MWh) | Summer (€/MWh) | Annual cost |
|----------|---------------|----------------|-------------|
| Seasonal | 70 | 35 | €3,587,220 |
| Uniform (03-01) | 52.47 | 52.47 | €3,585,170 |

**Difference:** €2,050 (+0.1%). Seasonal variation slightly increases cost vs. a flat 03-01 price because the winter premium outweighs the summer discount.

---

## Summary

- **PuE reduction** yields large savings: ~€1.4M/year for a 6 MW DC improving from 1.8 to 1.3.
- **€500k investment** in efficiency (PuE 1.6 → 1.3) pays back in under one year.
- **Seasonal pricing** (winter/summer) has a small effect on annual cost when the yearly average is close to the 03-01 reference price.
