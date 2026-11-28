# B7 · Does J1023−5746's recovery time also depend on where the data end? (pre-registration)

**Registered:** 2026-11-28 (23:55 CET), before B6 was scored and before any of J1023−5746's measured frequencies was inspected or fitted.
- **What exists now.** B6's frozen pipeline (`analysis/b6_j1023.py`, freeze `74da9c8`) has measured, or is finishing measuring, every 56-d window of every J1023 interval, through 7 d before each next glitch. The files are `data/b6/nu_*.json`.
- **What has been seen.** Only detection statistics: per-interval window counts, post-glitch H medians and minima, and search-edge counts. No ν value, residual, fit or t₀ has been looked at.

## Why
For Vela, B2 found that the linear-recovery estimate t₀ = (ν̇_pre − ν̇_post)/ν̈ grows as the post-glitch fit window extends (5 of 5 intervals). That means the recovery slows. It explains much of B1's early bias, and it implies that in-sample t_th agreement is partly set by where the data stop. B7 asks whether the same holds in a second pulsar. Unlike B6, it needs no baseline, so it can also use the first interval.

## Data and pipeline (fixed)
- **Frequencies:** B6's primary ν(t) series (56-d windows, 2° radius, H ≥ 25), unchanged.
- **Fit:** B6's `t0()` function, unchanged: linear pre-glitch fit over [−150, −7] d, quadratic post-glitch fit over [60, D] d (windows whose nominal centre lies in that range), and the 10⁻⁶ Hz outlier rule.
- **D grid:** D = 300, 400, 500, … in 100-d steps while windows remain, plus D_last, which takes every post window (the last ends at least 7 d before the next glitch). A fit needs at least 4 post windows after pruning; D = 300 has 4 nominal windows (centres 84, 140, 196 and 252 d).
- **t₀(D) undefined** (too few windows, or ν̈ ≤ 0) counts against drift in that interval, and is reported.

## Intervals
| Label | Glitch → next glitch | t_obs (d) | Role |
|---|---|---|---|
| I1 | 55024.1 → 56011.5 | 987 | primary |
| I2 | 56011.5 → 56648.5 | 637 | primary |
| I3 | 56648.5 → 57726.9 | 1078 | primary |
| I5 | 58216.6 → 58823 | 606 | primary (pre-glitch fit before 58141.7, as in B6) |
| I4 | 57726.9 → 58141.7 | 415 | secondary only: its last window is centred at +364 d, so D_last adds only the windows at +308 and +364 d to D = 300 |

## Hypotheses and decision rule
| Name | Statement | Rule |
|---|---|---|
| **H_B7a**, drift | t₀(D_last) > t₀(300) | *supported* in 4 of 4 primary intervals (one-sided sign test p = 0.0625, stated now as the best four intervals can give); *refuted* if at most 1 of 4; otherwise inconclusive |
| **Combined**, drift across both pulsars | Vela's B2 result (5 of 5) plus these 4 | one-sided sign test over 9 intervals, reported with its p. Below 0.05 needs at least 8 of 9, so at least 3 of J1023's 4 |
| **H_B7b**, agreement only at the end | \|ln(t₀(D_last)/t_obs)\| < \|ln(t₀(400)/t_obs)\| | *supported* in at least 3 of 4 **and** median \|ln(t₀(D_last)/t_obs)\| ≤ 0.10; otherwise not supported |

**Pre-stated readings (as in B2):**

| H_B7a | H_B7b | Reading |
|---|---|---|
| supported | supported | the in-sample agreement is largely a data-window effect, in J1023 as in Vela |
| supported | not supported | the recovery slows, but even full-window fits do not reproduce the intervals |
| refuted | — | t₀ is stable in J1023, so Vela's drift is not general |
| inconclusive | — | no conclusion from J1023 alone; the combined test is reported |

## Also reported (descriptive, no verdict)
- The curve t₀(D) for every interval, including I4, and the full-window t₀ next to GU22's in-sample t_th.
- **End state:** the local ν̇ (linear fit to windows centred in the last 150 d before the next glitch) minus ν̇_pre, as a share of the glitch's step in ν̇ (ν̇_post(D_last) − ν̇_pre), with its OLS error. This is the statistic of B2's post-hoc check and B4.
- **Sensitivity:** the same tests with H ≥ 35, and with the 1.5° radius series.

## Limitations, known now
- **Four intervals.** Even a clean result is p = 0.0625 alone; the combined test is the informative one.
- **Coarser sampling than Vela.** 56-d windows give 4 points at D = 300 against Vela's 15, so t₀(300) is noisy. The ratio estimator's noise biases t₀(300) upward (B2), which works against finding drift.
- **The same data as B6.** B7 is not independent of B6; it reuses the same windows over a longer span.
- **One model form**, as in B2.
