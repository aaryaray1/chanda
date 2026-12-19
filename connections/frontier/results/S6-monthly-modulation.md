# S6 results · Monthly-resolution forecasts of the cosmic-ray modulation potential at 6, 12 and 24 months

**Status:**
- **Pre-registered:** `../prereg/S6-monthly-modulation.md` (commit `e37ea7d`, 19 December 2026 11:52), before any monthly-horizon run.
- **Run:** 19 December 2026. **Refereed:** same day, verdict "major revision" of the interpretation; the numbers reproduced exactly. **Revised:** same day.
- **Code:** `../analysis/s6_monthly.py` (registered); `../analysis/s6_posthoc.py` and `../analysis/s6_posthoc2.py` (post hoc).
- **Outputs:** `S6-monthly-modulation.json`, `S6-posthoc.json` and `S6-posthoc2.json`.
- **Data:** Oulu `Phi_Table_2017` (Usoskin et al. 2017), monthly 1951–2025; SILSO V2. Both are retrospective reconstructions, so this is hindcast skill, not real-time skill.

## Headline
- **Over 1970–2025, S6's model beats persistence at all three registered horizons.** The model is S1's form: last-3-month φ plus the sunspot means of the last two 12-month periods. MSE skill against persistence is 0.24, 0.36 and 0.50 at 6, 12 and 24 months, with every interval excluding zero.
- **Against climatology the picture is different.** The model's skill falls with horizon (0.80, 0.70, 0.48), and persistence collapses (0.73, 0.52, −0.02).
  - So the large 24-month skill against persistence mostly reflects persistence having no skill at 24 months.
  - The first draft's "skill grows with horizon" is withdrawn.
- **Over Mishra & Tyagi's span and statistic** (targets 1996–2025, MSE skill, 24-month block bootstrap), S6's model gives:

  | Horizon | S6 skill [95%] | Mishra & Tyagi (monthly neutron monitors, heliospheric predictors; their Table 12, as read by our referee) |
  |---|---|---|
  | 6 months | 0.28 [0.05, 0.46] | −0.26 |
  | 12 months | 0.41 [−0.01, 0.62] | +0.11 |
  | 24 months | 0.35 [−0.34, 0.65] | +0.36, interval spanning 0 |

  - At 24 months S6 reproduces their result.
  - The difference is at 6–12 months. There S6 is positive and at least borderline significant, while they are negative or near zero.
  - Possible reasons, none tested: target (φ against count rate), predictors (sunspot trend against tilt, IMF, solar-wind speed, aa) and inference.
  - The first draft's "the difference is not averaging; it is the target or the predictors" ignored the span and inference differences, and is withdrawn.
- **The gain is larger when sunspots are rising, but not clearly:** the rising-minus-falling difference is −10.4, with interval [−25.4, +4.6] under the referee's block bootstrap. The falling-phase gain is significant on its own.

## Registered results (issue months January 1970 onward; rolling origin; Gaussian CRPS in MV; 24-month block bootstrap)
| Horizon | Issue months | CRPS, M / P / P3 | ΔCRPS(M − P) [95%] | Wins | MSE skill against P | Coverage of M's 95% interval |
|---|---|---|---|---|---|---|
| 6 months | 666 (to 2025-06) | 40.7 / 46.7 / 48.7 | **−6.0 [−10.2, −2.7]** | 416 | 0.24 | 91% |
| 12 months | 660 (to 2024-12) | 52.7 / 65.2 / 66.6 | **−12.6 [−20.6, −6.0]** | 406 | 0.36 | 91% |
| 24 months | 648 (to 2023-12) | 71.7 / 100.4 / 102.5 | **−28.7 [−48.0, −9.8]** | 429 | 0.50 | 92% |

**Verdicts** (prediction in brackets):
- **H_S6-1 (h = 12):** clearly supported (predicted clearly).
- **H_S6-2 (h = 6):** clearly supported (predicted clearly).
- **H_S6-3 (h = 24):** clearly supported (predicted "supported but not clearly").
- **H_S6-4 (larger gain when sunspots rise, h = 12):** **supported, not clearly.** Rising −18.9 [−32.2, −10.8], n = 258; falling −8.5 [−17.9, −1.5], n = 402. Difference −10.4 [−25.4, +4.6] (block) or [−18.0, −2.9] (iid).
- **H_S6-5 (M beats P3, h = 12):** clearly supported: −13.9 [−22.3, −6.9].

**Deviation (documented):**
- The registration says training uses issue months "from 1953 on". The code trains from the first available month (March 1951).
- Training from 1953 gives −5.5 [−10.0, −1.8], −11.5 [−20.4, −4.5] and −25.3 [−46.4, −5.2] at 6/12/24 months. The verdicts are unchanged.

## Post-hoc checks (labelled)
| Variant | ΔCRPS(M − P) at 6 / 12 / 24 months | MSE skill |
|---|---|---|
| Issue months from 1976 (24-month blocks) | −7.4 [−11.4, −4.0] / −15.0 [−23.3, −7.8] / −32.8 [−53.2, −11.7] | 0.27 / 0.40 / 0.53 |
| 48-month blocks | all three intervals stay below 0 | |
| S6's model, issue months February 1989 – December 2023 (S6b's period) | −6.5 [−10.5, −2.7] / −12.7 [−22.4, −3.4] / −25.5 [−50.8, +0.8] | |

- **Climatology benchmark** (expanding mean of past φ): model skill 0.80 / 0.70 / 0.48; persistence skill 0.73 / 0.52 / −0.02.
- **The 24-month result is fragile.** Over S6b's later period, S6's own model is not quite significant at 24 months. In the referee's decade breakdown at 24 months, the 2010s average is +16 MV, so the model did worse than persistence in that decade. The full-period result rests on about five cycle rises.
- **Note on the first draft:** it quoted S6b's model (trained on tilt-era data only) as if it were S6's. That is corrected here; the conclusion survives, just.

## Limitations
- **Hindsight:** the model form is S1's, and S1's annual results on this series were known.
- **Serial correlation:** overlapping targets are autocorrelated. The referee found the 24-month intervals stable for blocks of 24–132 months and with Newey–West errors (effective n ≈ 35–50).
- **Non-stationarity across decades** is the larger fragility.
- **Retrospective data:** both series are reconstructions, not real-time products.

## Referee round (19 December 2026) and what changed
- **Mishra & Tyagi comparison:** redone on their span and statistic.
- **Climatology benchmark added;** "grows with horizon" withdrawn.
- **S6b-period note:** corrected to S6's own model.
- **H_S6-4:** downgraded to "not clearly".
- **Training-start deviation:** documented.
- **Untested claim removed:** "better near-term input than the S2 analogues" (no comparison was made).

## Sources
- Usoskin et al. (2017). "Heliospheric modulation of cosmic rays during the neutron monitor era: Calibration using PAMELA data for 2006–2010". *J. Geophys. Res. Space Phys.* 122, 3875. [arXiv:1705.07197](https://arxiv.org/abs/1705.07197)
- Mishra & Tyagi (2026). "Cycle-Scale Forecasting of Galactic Cosmic Ray Intensity: A Skill Assessment and The Role of Recurrent Solar Wind Structure". Research Square preprint. [doi:10.21203/rs.3.rs-11453123/v1](https://doi.org/10.21203/rs.3.rs-11453123/v1)
