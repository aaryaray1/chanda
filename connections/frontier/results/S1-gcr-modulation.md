# S1 results · One-year-ahead forecasts of the cosmic-ray modulation potential (hindcast 1970–2025, late prediction for 2026)

**Status:**
- **Pre-registered:** `../prereg/S1-gcr-modulation-2027.md` (commit `0d92847`), before any data download. Addendum 1 (`fc509fb`) was written after the download but before the run.
- **Run:** 18 December 2026. **Refereed:** 18 December, verdict "major revision of the text; numbers stand". **Revised:** 19 December 2026; changes listed at the end.
- **Code:** `../analysis/s1_gcr.py` (registered) and `../analysis/s1_posthoc.py` (post hoc).
- **Outputs:** `S1-gcr-hindcast-A1.json` and `S1-posthoc.json`.
- **Data:**
  - **Registered:** Oulu `Phi_mon.txt`, the Usoskin et al. 2005/2011 reconstruction with the Burger et al. 2000 LIS, July 1936–December 2025. Oulu now marks this series as outdated.
  - **Robustness check:** Oulu `Phi_Table_2017`, the recommended Usoskin et al. 2017 series, 1951–2025.
  - **Sunspots:** SILSO V2 monthly sunspot number to November 2026.
  - Copies are in `../data/s/`.

## Headline
- **A four-term regression beat persistence in 44 of 56 years (1970–2025),** forecasting next year's mean modulation potential with 46% lower mean squared error. The terms are last year's φ and the mean sunspot numbers of the last two years. This was the registered main hypothesis, and it is clearly supported.
- **It holds on the recommended series:** the same frozen models rerun on Oulu's recommended Usoskin-2017 φ give skill 0.45 and 42/56 wins (post hoc).
- **Mean reversion contributes nothing:** an AR(1) model ties persistence.
- **The skill comes from the recent sunspot trend.** It is concentrated in the rising phase of cycles, in both magnetic polarities.
- **Three hypotheses were not supported:**
  - the drift hypothesis (larger gain in A<0 epochs);
  - the polarity-split model;
  - the prediction that sunspot level alone would not beat persistence. It tied (H_S1-4 is formally not supported, contrary to prediction).
- **Late prediction for 2026, frozen before the outcome is published:** φ̄ = 847 ± 107 MV on the registered scale, against 995 MV in 2025. Galactic cosmic rays keep recovering.

## Relation to published work (narrowed after the referee)
- **Mishra & Tyagi (2026, preprint, posted 6 November 2026)** already scored cycle-scale forecasts of neutron-monitor intensity against persistence.
  - **Their set-up:** monthly Oulu and Moscow rates, 1976–2025; heliospheric predictors (current-sheet tilt, IMF strength, solar-wind speed, the aa index); strict rolling origin.
  - **Level regressions** never beat persistence, despite correlations up to 0.91.
  - **Forecasting the change** removed a bias. Point skill was negative at 6 months and positive from 12 months (0.36 at 24 months), but all 95% intervals included zero.
- **S1 is therefore not the first persistence-benchmarked skill score.** Its contribution is narrower: a **pre-registered** skill score for **annual-mean φ** one year ahead, with **sunspot** predictors.
- **Why S1 finds significant one-year skill where they found none at 12 months.** Four differences may explain it; none is tested here:
  1. Annual means average out the month-to-month noise in a monthly target.
  2. S1's predictor is the year-on-year sunspot change, which carries the cycle's own trend.
  3. S1 adds 1970–1975, a rapid cycle-20 decline.
  4. The target is a reconstruction (φ) rather than a count rate.
- **Related:**
  - Tomassetti et al. (2017) built a predictive modulation model from sunspots and current-sheet tilt, with a lag of months.
  - Koldobskiy et al. (2022) measured a GCR lag behind sunspots of about eight 27-day rotations on average, longer in A− epochs.
- **Checked and not prior art,** because they forecast without a persistence skill score: Yanke et al. 2024; Pelosi et al. 2025, 2026; and the Badhwar–O'Neill 2020 model's sunspot fallback.

## What the download changed (Addendum 1)
- **The 2027 forecast is void.** The Oulu file ends in December 2025, so under the registered rule there is no 2027 forecast. All windows end in December.
- **Exposure (deviation):** the format check printed the 2022–2025 annual values (469, 727, 894, 995 MV) before the run. The models were frozen beforehand.
- **Added under the frozen models:**
  - **A1:** a 2026 forecast from data through 2025.
  - **A2:** a deferred 2027 forecast, once Oulu adds 2026.
- **A1 is a late, frozen prediction, not a forecast.**
  - It was issued in December 2026, and 2026 neutron-monitor rates are public, though I have not looked at them.
  - It uses only data through 2025, and the 2026 φ is unpublished.
  - It carries hindcast-level weight.
  - The registered prediction "below the last-window mean Φ₁" was written for 2027; the addendum applied it to 2026.

## Registered results (56 targets, 1970–2025, rolling origin, training on targets ≤ Y−2)

| Model | Mean CRPS (MV) | MAE | RMSE | 95% coverage |
|---|---|---|---|---|
| P, persistence (last year's φ) | 84.6 | 113.1 | 155.8 | 95% |
| M1, a + b·SN(Y−1) | 84.5 | 109.6 | 155.0 | 95% |
| **M2, a + c·φ(Y−1) + b·SN(Y−1) + d·SN(Y−2)** | **61.6** | **82.2** | **114.9** | 93% |
| M3, M2 split by polarity | 64.2 | 84.6 | 120.4 | 89% |

| Hypothesis | Mean ΔCRPS (MV) [bootstrap 95%] | Wins | Verdict (prediction) |
|---|---|---|---|
| **H_S1-1:** M2 beats persistence | **−23.0 [−34.7, −11.7]** | 44/56 | **Clearly supported** (predicted supported). MSE skill 0.46. |
| **H_S1-2:** M2's gain is larger in A<0 windows | A<0: −21.1 [−42.0, −1.2], n = 24<br>A>0: −24.3 [−37.3, −12.0], n = 32 | | **Not supported** (predicted supported). The A<0 interval is below zero, but the gain is not larger there. |
| **H_S1-3:** M3 beats M2 | +2.6 [−8.3, +14.3] | 26/56 | **Not supported** (predicted not supported) |
| **H_S1-4:** M1 does not beat persistence (ΔCRPS ≥ 0) | −0.06 [−22.6, +22.8] | 24/56 | **Formally not supported, contrary to prediction.** M1 ties persistence. |

- **Calibration:** all models fall in the registered 85–100% band.
- **Cycle maxima found on the smoothed sunspot series:**

  | Cycle | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
  |---|---|---|---|---|---|---|---|---|
  | Maximum | 1947.4 | 1958.2 | 1968.9 | 1980.0 | 1989.9 | 2001.9 | 2014.3 | 2024.8 |

## A1, late prediction for 2026 (frozen models, data through December 2025, trained on targets ≤ 2024)

| Model | φ̄(2026), MV |
|---|---|
| **M2 (the prediction)** | **847 ± 107** |
| P | 995 ± 152 |
| M1 | 682 ± 163 |
| M3 | 857 ± 99 |

- **Inputs:** φ̄(2025) = 995 MV; mean sunspot number 123.5 in 2025 and 154.5 in 2024; A<0 polarity.
- **Score** when the Oulu file contains all of 2026.

## Post-hoc checks (labelled; not registered)
- **AR(1) alone ties persistence:** ΔCRPS +0.2 [−5.6, +5.8]. The skill is not mean reversion.
- **Adding the sunspot terms:**
  - AR(1) + SN(Y−1) against AR(1): −9.3 [−14.2, −4.6].
  - Full M2 against AR(1): −23.2 [−33.6, −13.7], with 46 wins.
- **What the fitted coefficients say** (fit through 2024: φ(Y) = 122 + 0.77·φ(Y−1) + 2.42·SN(Y−1) − 2.19·SN(Y−2)):
  - The forecast responds to the year-on-year sunspot change, at about +2.3 MV per unit, plus a weak level term.
  - That is partly the solar cycle's own trend persistence and partly a real lag. Over 1953–2025, the annual change in φ correlates 0.73 with the same-year sunspot change and 0.71 with the previous year's. Sunspot changes are themselves autocorrelated (0.57). The partial correlation of the previous year's change, given the same year's, is 0.53.
  - The published GCR lag is about 8 months on average (Koldobskiy et al. 2022; Tomassetti et al. 2017).
  - **Not a physical law:** the fit's implied steady state, φ* ≈ 528 + 0.97·SN MV, is about 540 MV at SN ≈ 10, far above the observed minima of 270–420 MV. The model is a short-horizon predictor.
- **Serial correlation:** a 3-year block bootstrap gives M2 − P of [−33.9, −12.6]. Leave-one-cycle-out over 1953–2025: −28.2 [−42.0, −16.1], with 59/73 wins.
- **Phase × polarity** (M2 − P, mean ΔCRPS in MV):

  | | A<0 | A>0 |
  |---|---|---|
  | Rising sunspots | −37.7 (n = 9) | −41.5 (n = 14) |
  | Falling sunspots | −11.2 (n = 15) | −11.0 (n = 18) |

  - The edge is large in the rise and small in the decline, and it is the same in both polarities.
  - The first draft's explanation, that the long A<0 lag blurs the declining phase, is contradicted by this table and is withdrawn.
  - The table also shows that H_S1-2's null result is not an artefact of how phases fall within each polarity.
- **Robustness on the recommended series** (Oulu `Phi_Table_2017`, Usoskin et al. 2017 with the Vos & Potgieter 2015 LIS):

  | Model | Mean CRPS (MV) |
  |---|---|
  | P | 53.3 |
  | M1 | 46.3 |
  | M2 | 39.7 |
  | M3 | 42.0 |

  - M2 − P = −13.6 [−22.1, −5.5], with 42/56 wins and MSE skill 0.45.
  - Sunspots alone beat persistence on this series. So the H_S1-4 tie on the registered series is not robust to the choice of φ reconstruction.
- **Dose translation** (illustrative, on Guo et al.'s scale). Guo et al. (2021) use the Usoskin-2017 φ.
  - The mapping from the registered scale, fitted on 899 months: U17 = 190.6 + 0.7965·φ − 1.06×10⁻⁴·φ².
  - 847 → 789 MV and 995 → 878 MV.
  - Mars-surface dose rates: 0.41 and 0.37 mSv/d (⟨Q⟩ = 2.4), a change of about 10%.
  - The first draft applied Guo's formula to the wrong scale and quoted 15%.

## Caveats
- **Hindsight in the model:** the model form was chosen with the qualitative history in mind.
- **Hindsight in the polarity epochs:** they use cycle maxima found on the full smoothed series. This affects only M3 and the H_S1-2 split.
- **Data versions:** φ is a modern reconstruction, and SILSO V2 is a 2015 recalibration. Training rows before 1951 come from ionisation-chamber data (pseudo-Climax).
- **Information time:** December is included in the windows, so a real forecast issued in mid-December has one month less.
- **Small sample:** 56 strongly autocorrelated annual targets over five cycles.
- **Iskra lag figures:** the 9–16-month A<0 lags of Iskra et al. (2019) are in their Tables 2–3.

## Referee round (18 December 2026) and what changed
- **Novelty claim:** narrowed. Mishra & Tyagi 2026, Tomassetti et al. 2017 and Koldobskiy et al. 2022 added.
- **Coefficient interpretation:** tempered, now presenting trend persistence plus lag.
- **Falling-phase explanation:** replaced by the phase × polarity table.
- **H_S1-4:** reworded as "formally not supported, contrary to prediction".
- **A1:** relabelled a late frozen prediction.
- **Dose illustration:** moved to Guo's φ scale.
- **Caveats added:** hindsight maxima, pre-1951 data, Iskra tables.
- **Robustness rerun** on the recommended Usoskin-2017 series added (post hoc).
- **Unchanged:** the registered numbers and verdicts, which the referee reproduced bit for bit.

## Next
- **A1:** score when the Oulu file contains all of 2026: `s1_gcr.py score --phi <new file> --forecast results/S1-gcr-hindcast-A1.json`.
- **A2:** then issue the 2027 forecast with `--target 2027` and commit it before any 2027 value appears.
- **Any successor test** should be registered on the Usoskin-2017 series (or Väisänen et al. 2023) and compared directly with Mishra & Tyagi's monthly, multi-horizon design.

## Sources
- Iskra et al. (2019). "Experimental Investigation of the Delay Time in Galactic Cosmic Ray Flux in Different Epochs of Solar Magnetic Cycles: 1959 – 2014". *Solar Phys.* 294, 115. [doi:10.1007/s11207-019-1509-4](https://doi.org/10.1007/s11207-019-1509-4)
- Tomassetti et al. (2017). "Evidence for a Time Lag in Solar Modulation of Galactic Cosmic Rays". *Astrophys. J. Lett.* 849, L32. [doi:10.3847/2041-8213/aa9373](https://doi.org/10.3847/2041-8213/aa9373)
- Usoskin et al. (2017). "Heliospheric modulation of cosmic rays during the neutron monitor era: Calibration using PAMELA data for 2006–2010". *J. Geophys. Res. Space Phys.* 122, 3875. [arXiv:1705.07197](https://arxiv.org/abs/1705.07197)
- Guo et al. (2021). "Radiation environment for future human exploration on the surface of Mars: the current understanding based on MSL/RAD dose measurements". *Astron. Astrophys. Rev.* 29, 8. [doi:10.1007/s00159-021-00136-5](https://doi.org/10.1007/s00159-021-00136-5)
- Koldobskiy et al. (2022). "Time Lag Between Cosmic-Ray and Solar Variability: Sunspot Numbers and Open Solar Magnetic Flux". *Solar Phys.* 297, 38. [doi:10.1007/s11207-022-01970-1](https://doi.org/10.1007/s11207-022-01970-1)
- Mishra & Tyagi (2026). "Cycle-Scale Forecasting of Galactic Cosmic Ray Intensity: A Skill Assessment and The Role of Recurrent Solar Wind Structure". Research Square preprint. [doi:10.21203/rs.3.rs-11453123/v1](https://doi.org/10.21203/rs.3.rs-11453123/v1)
