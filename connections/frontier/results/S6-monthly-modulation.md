# S6 results · Monthly-resolution forecasts of the cosmic-ray modulation potential at 6, 12 and 24 months

**Status:**
- **Pre-registered:** `../prereg/S6-monthly-modulation.md` (commit `e37ea7d`, 19 December 2026 11:52), before any monthly-horizon run.
- **Run:** 19 December 2026. **Not yet refereed.**
- **Code:** `../analysis/s6_monthly.py` (registered) and `../analysis/s6_posthoc.py` (post hoc).
- **Outputs:** `S6-monthly-modulation.json` and `S6-posthoc.json`.
- **Data:** Oulu `Phi_Table_2017` (Usoskin et al. 2017), monthly 1951–2025; SILSO V2.

## Headline
- **S1's annual result holds at monthly resolution.** S1's model form forecasts monthly φ better than persistence at all three registered horizons, every interval excluding zero. The form is last-3-month φ plus the sunspot means of the last two 12-month periods.
- **Skill grows with horizon:** MSE skill 0.24 at 6 months, 0.36 at 12 and 0.50 at 24. Persistence decays as the solar cycle moves on, and the sunspot trend tracks it.
- **As in S1, the gain is concentrated where sunspots are rising.**
- **Contrast with Mishra & Tyagi (2026):** they found no significant skill at any horizon for monthly neutron-monitor rates with heliospheric predictors. The difference is therefore not averaging, since S6 is monthly. It is the target, the predictors, or both: φ against count rate, sunspot trend against tilt, IMF, solar-wind speed and aa. This is not tested here.

## Registered results (issue months January 1970 onward; rolling origin; Gaussian CRPS in MV; 24-month block bootstrap)
| Horizon | Issue months | CRPS, M / P / P3 | ΔCRPS(M − P) [95%] | Wins | MSE skill against P | Coverage of M's 95% interval |
|---|---|---|---|---|---|---|
| 6 months | 666 (to 2025-06) | 40.7 / 46.7 / 48.7 | **−6.0 [−10.2, −2.7]** | 416 | 0.24 | 91% |
| 12 months | 660 (to 2024-12) | 52.7 / 65.2 / 66.6 | **−12.6 [−20.6, −6.0]** | 406 | 0.36 | 91% |
| 24 months | 648 (to 2023-12) | 71.7 / 100.4 / 102.5 | **−28.7 [−48.0, −9.8]** | 429 | 0.50 | 92% |

**Verdicts** (prediction in brackets):
- **H_S6-1 (h = 12):** clearly supported (predicted clearly).
- **H_S6-2 (h = 6):** clearly supported (predicted clearly).
- **H_S6-3 (h = 24):** **clearly supported** (predicted "supported but not clearly").
- **H_S6-4 (larger gain when sunspots rise, h = 12):** supported. Rising −18.9 [−32.2, −10.8], n = 258; falling −8.5 [−17.9, −1.5], n = 402.
- **H_S6-5 (M beats P3, h = 12):** clearly supported: −13.9 [−22.3, −6.9].
- **Calibration:** coverage is 91–92%, slightly below nominal, so the intervals are a little narrow.

## Post-hoc checks (labelled)
| Variant | ΔCRPS at 6 / 12 / 24 months | MSE skill |
|---|---|---|
| Issue months from 1976 (Mishra & Tyagi's start), 24-month blocks | −7.4 [−11.4, −4.0] / −15.0 [−23.3, −7.8] / −32.8 [−53.2, −11.7] | 0.27 / 0.40 / 0.53 |
| From 1970, 48-month blocks | intervals [−10.2, −3.1] / [−20.3, −6.1] / [−46.8, −7.9] | |
| From 1976, 48-month blocks | intervals [−10.9, −3.9] / [−21.8, −7.1] / [−51.0, −8.0] | |

The result does not depend on the start year or on doubling the block length.

## Limitations
- **Hindsight:** the model form is S1's, and S1's annual results on this series were known before registration.
- **Optimistic intervals:** overlapping targets make errors autocorrelated over the horizon. Block bootstraps of 24–48 months address this only partly.
- **Not a replication of Mishra & Tyagi:** the series, predictors and target all differ. A direct comparison would run both predictor sets on the same target.

## What it means for mission planning
- The S2 dose study's 2026–2029 analogues already disagree with S1's 2026 prediction (see the S2 note).
- A monthly forecaster with 0.36–0.50 skill at 12–24 months is a better near-term input than solar-cycle analogues for missions launching within about two years. A natural next step is to feed it into S2 for the 2028/29 window.

## Sources
- Usoskin et al. (2017). "Heliospheric modulation of cosmic rays during the neutron monitor era: Calibration using PAMELA data for 2006–2010". *J. Geophys. Res. Space Phys.* 122, 3875. [arXiv:1705.07197](https://arxiv.org/abs/1705.07197)
- Mishra & Tyagi (2026). "Cycle-Scale Forecasting of Galactic Cosmic Ray Intensity: A Skill Assessment and The Role of Recurrent Solar Wind Structure". Research Square preprint. [doi:10.21203/rs.3.rs-11453123/v1](https://doi.org/10.21203/rs.3.rs-11453123/v1)

## Note added after S6b (19 December 2026)
Over 1990–2023 only, the period where WSO tilts exist, the sunspot model's 24-month advantage over persistence is −18.2 [−38.9, +12.8] MV. That is not significant. The 12-month result stays significant (−9.1 [−20.0, −1.9]). S6's clear 24-month verdict therefore leans on the 1970s and 1980s. See `S6b-tilt-vs-sunspots.md`.
