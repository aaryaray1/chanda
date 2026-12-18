# S1 results · One-year-ahead forecasts of the cosmic-ray modulation potential (hindcast 1970–2025, forecast for 2026)

**Status:**
- **Pre-registered:** `../prereg/S1-gcr-modulation-2027.md`, commit `0d92847`, before any data download. Addendum 1 (`fc509fb`) was written after the download but before the run.
- **Run:** 18 December 2026.
- **Code:** `../analysis/s1_gcr.py` (registered) and `../analysis/s1_posthoc.py` (post hoc).
- **Outputs:** `S1-gcr-hindcast-A1.json` and `S1-posthoc.json`.
- **Data:** Oulu φ (Usoskin et al. 2005/2011 reconstruction, Burger et al. 2000 LIS), July 1936–December 2025; SILSO V2 monthly sunspot number to November 2026. Copies are in `../data/s/`.
- **Not yet refereed.**

## Headline
A four-term regression forecasts next year's mean modulation potential better than persistence in 44 of 56 years (1970–2025), cutting mean squared error by 46%. It uses only last year's φ and the last two years' sunspot numbers.
- The skill comes from the **year-on-year change in sunspot number**. Mean reversion contributes nothing: an AR(1) model ties persistence.
- The skill is largest in the rising phase of cycles.
- Sunspot level alone is no better than persistence.
- For 2026 the model forecasts **φ̄ = 847 ± 107 MV**, down from 995 MV in 2025, so galactic cosmic rays keep recovering. It will be scored when Oulu publishes 2026.

## What the download changed (Addendum 1)
- The Oulu file ends in December 2025, so **the registered 2027 forecast is void** under the registered rule. Every window ends in December.
- The format check printed the 2022–2025 annual values (469, 727, 894, 995 MV) before the run. The models were frozen beforehand, but this is a deviation and is reported.
- Two forecasts were added under the frozen models:
  - **A1:** a 2026 forecast from data through 2025. The 2026 φ is unpublished, but I know the 2026 sunspot numbers, which the model does not use.
  - **A2:** a deferred 2027 forecast, to be made when Oulu adds 2026.

## Registered results (56 targets, 1970–2025, rolling origin, training on targets ≤ Y−2)

| Model | Mean CRPS (MV) | MAE | RMSE | 95% coverage |
|---|---|---|---|---|
| P, persistence (last year's φ) | 84.6 | 113.1 | 155.8 | 95% |
| M1, a + b·SN(Y−1) | 84.5 | 109.6 | 155.0 | 95% |
| **M2, a + c·φ(Y−1) + b·SN(Y−1) + d·SN(Y−2)** | **61.6** | **82.2** | **114.9** | 93% |
| M3, M2 split by polarity | 64.2 | 84.6 | 120.4 | 89% |

| Hypothesis | Mean ΔCRPS (MV) | Bootstrap 95% | Wins | Verdict (prediction) |
|---|---|---|---|---|
| **H_S1-1:** M2 beats persistence | **−23.0** | **[−34.7, −11.7]** | 44/56 | **Clearly supported** (predicted). MSE skill 0.46. |
| **H_S1-2:** M2's gain is larger in A<0 windows | A<0 −21.1 [−42.0, −1.2], n = 24; A>0 −24.3 [−37.3, −12.0], n = 32 | | | **Not supported.** The gain is no larger in A<0 (predicted supported). |
| **H_S1-3:** M3 beats M2 | +2.6 | [−8.3, +14.3] | 26/56 | **Not supported** (predicted) |
| **H_S1-4:** M1 does not beat persistence (ΔCRPS ≥ 0) | −0.06 | [−22.6, +22.8] | 24/56 | **Formally not supported.** A tie: the mean is 0.06 MV below the bar. |

- **Calibration:** all models fall in the registered 85–100% band.
- **Cycle maxima found on the smoothed series:**

  | Cycle | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
  |---|---|---|---|---|---|---|---|---|
  | Maximum | 1947.4 | 1958.2 | 1968.9 | 1980.0 | 1989.9 | 2001.9 | 2014.3 | 2024.8 |

## A1 forecast for 2026 (frozen models, data through December 2025, trained on targets ≤ 2024)

| Model | φ̄(2026), MV |
|---|---|
| **M2 (the forecast)** | **847 ± 107** |
| P | 995 ± 152 |
| M1 | 682 ± 163 |
| M3 | 857 ± 99 |

- **Inputs:** φ̄(2025) = 995 MV; mean sunspot number 123.5 in 2025 and 154.5 in 2024; A<0 polarity.
- **Registered prediction about the forecast:** that it would lie below the last-window mean, i.e. continued recovery. It does.
- **Caveat:** the falling-sunspot years are exactly the phase where post hoc the model's edge over persistence is smallest (below).

## Post-hoc checks (labelled; not registered)
- **AR(1) alone ties persistence:** φ̂ = a + c·φ(Y−1) gives ΔCRPS +0.2 [−5.6, +5.8]. The skill is not mean reversion.
- **The sunspot trend carries the skill:**
  - Adding SN(Y−1) to AR(1) gives −9.3 [−14.2, −4.6].
  - Full M2 against AR(1) gives −23.2 [−33.6, −13.7], with 46 wins.
  - Fitted through 2024: φ(Y) = 122 + 0.77·φ(Y−1) + 2.42·SN(Y−1) − 2.19·SN(Y−2). That is, about **+2.3 MV per unit of year-on-year sunspot change**, plus a weak level term of +0.22 MV per sunspot.
  - Physically, the modulation keeps following the solar-activity trend for about a year. This matches the ~1-yr propagation of solar-wind changes to the modulation boundary.
- **Serial correlation:** a 3-year block bootstrap gives M2 − P of [−33.9, −12.6]. The interval is essentially unchanged.
- **Leave-one-cycle-out** (each maximum-to-maximum cycle predicted from the others, 1953–2025): −28.2 [−42.0, −16.1], with 59/73 wins.
- **Phase split:**
  - Rising-sunspot years: −40.0 [−55.4, −26.1], n = 23.
  - Falling-sunspot years: −11.1 [−26.8, +4.1], n = 33.
  - The skill is mostly in the rise to maximum, where φ climbs steeply after the sunspot trend. In the declining phase, the long and variable lag (9–16 months in A<0 epochs; Iskra et al. 2019) blurs the signal at annual resolution.
  - So the drift expectation in H_S1-2 is not visible at this resolution.
- **Dose translation (illustrative):** Guo et al. (2021) give a Mars-surface rate of (19.8 + 118,600/φ) µGy/d with ⟨Q⟩ = 2.4.

  | φ (MV) | 400 | 600 | 847 | 995 | 1200 |
  |---|---|---|---|---|---|
  | Mars-surface dose (mSv/d) | 0.76 | 0.52 | 0.38 | 0.33 | 0.29 |

  The forecast φ decline from 995 to 847 MV raises the Mars-surface rate by about 15%.

## What this does and does not show
- It **fills the gap the specialist found**: no published skill score for one-year-ahead annual φ against persistence. A simple, transparent benchmark now exists, with MSE skill 0.46 over five cycles.
- Novelty is **not yet checked** against the forecasting literature (Yanke et al. 2024; Pelosi et al. 2025, 2026; BON2020's sunspot fallback). The referee should search it.
- **Advantages the hindcast gives the model:**
  - the model form was chosen with the qualitative history in mind;
  - φ is a modern reconstruction, and SILSO V2 is a 2015 recalibration;
  - December is included in the windows, so a real forecast issued in mid-December has one month less.
- **Not a mission-planning tool on its own.** It forecasts annual means one year ahead. Mission planning needs a decade, and solar-cycle analogues cover that (`S2`).

## Next
- **A1:** score when the Oulu file contains all of 2026: `s1_gcr.py score --phi <new file> --forecast results/S1-gcr-hindcast-A1.json`.
- **A2:** then issue the 2027 forecast with `--target 2027` and commit it before any 2027 value appears.
- **Referee pass,** including the novelty search.
