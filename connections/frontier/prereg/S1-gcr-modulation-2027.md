# S1 · One-year-ahead forecasts of cosmic-ray modulation, hindcast 1970–2025 and forecast for 2027 (pre-registration)

**Registered:** 18 December 2026. The plan and code (`../analysis/s1_gcr.py`) are committed **before** the modulation-potential file or the sunspot file is downloaded. I have not seen the Oulu φ series. The plasma-physics specialist consulted for the design read published neutron-monitor curves ending in 2014 (Iskra et al. 2019) and the cycle-25 sunspot maximum (smoothed 161, October 2024). From background knowledge I know the qualitative history: the record-high cosmic-ray intensity of 2009, the flat-topped maximum around 2020, and a strong cycle-25 maximum.

**Why.** Galactic cosmic rays set most of the dose on a Mars mission. The Mars-surface dose rate varies roughly as A + B/φ (Guo et al. 2021, A = 19.8 µGy/d, B = 118.6 mGy·MV/d), and cruise dose varies with φ in the same way. Mission planners therefore need φ a year or more ahead.

The physics gives a reason to expect skill:
- the heliosphere takes about a year to carry solar-activity changes out to the modulation boundary;
- in A<0 epochs, the cosmic-ray recovery lags sunspots by about 9–16 months (Iskra et al. 2019).

The specialist found **no published skill score against persistence** for one-year-ahead annual forecasts of φ or neutron-monitor rates. This test supplies one. Its forecast year falls in an A<0 recovery phase: the cycle-25 polar fields reversed in late 2024.

## Data (downloaded after this commit by `s1_gcr.py fetch`, which stores dated copies in `../data/s/`)
- **φ:** monthly force-field modulation potential, from the Oulu Cosmic Ray Station file `https://cosmicrays.oulu.fi/phi/Phi_mon.txt` (Usoskin et al. reconstruction from the neutron-monitor network). Whatever version the file carries is used, and its header is recorded in the results.
- **Sunspots:** monthly mean total sunspot number, SILSO V2 (`https://www.sidc.be/SILSO/INFO/snmtotcsv.php`). Provisional recent months are used as published on the download date.
- **Format:** parser changes needed only to read the files are not deviations if they do not change any value.

## Definitions
- **Target:** φ̄(Y), the mean of the 12 monthly φ values of calendar year Y. A year with any missing month is excluded.
- **Information time:** let (Y_e, m_e) be the latest month present in both files, with Y_e ≤ 2026. For every target Y, the "last year" window W(Y) is the 12 months ending at month m_e of year Y−1. The window W′(Y) is the 12 months ending at m_e of year Y−2. Hindcasts therefore use exactly the information lead of the 2027 forecast.
  - If φ ends before January 2026, the 2027 forecast is void and only the hindcast is reported.
- **Predictors:** Φ₁ = mean φ over W(Y); R₁ = mean sunspot number over W(Y); R₀ = mean sunspot number over W′(Y).
- **Polarity epochs:** each cycle maximum is located on the 13-month smoothed sunspot series, searching ±2 yr around these approximate dates:

  | Cycle | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
  |---|---|---|---|---|---|---|---|---|
  | Approximate maximum | 1947.4 | 1958.2 | 1968.9 | 1979.9 | 1989.6 | 2001.9 | 2014.3 | 2024.8 |

  A window whose end lies after an odd-cycle maximum, and before the next even-cycle maximum, is A<0. Otherwise it is A>0.

## Models
All forecasts are Gaussian. Rolling origin: for target Y, every model is fitted only on targets ≤ Y−2, whose annual outcome is known at the forecast time.

| Model | Mean | σ |
|---|---|---|
| **P (persistence)** | φ̂ = Φ₁ | RMS of past persistence errors |
| **M1 (sunspots only)** | φ̂ = a + b·R₁ | residual SD with a degrees-of-freedom correction |
| **M2 (primary)** | φ̂ = a + c·Φ₁ + b·R₁ + d·R₀ | residual SD with a degrees-of-freedom correction |
| **M3 (polarity)** | M2 fitted only on training targets of the same polarity as the target window | same as M2 |

- M3 falls back to M2 when fewer than 8 training targets of that polarity exist.
- **Hindcast targets:** every year 1970–2025 with complete data and at least 15 training targets.

## Scores and hypotheses
- **Scores:**
  - Gaussian CRPS per year;
  - MAE and RMSE;
  - 95% coverage;
  - MSE skill against persistence, 1 − MSE/MSE_P.
- **Paired comparison:** ΔCRPS per year, with a bootstrap 95% interval over years (10,000 resamples, seed 20261218) and a win count.
- **Hypotheses:**
  - **H_S1-1 (main):** M2 beats persistence: mean ΔCRPS(M2 − P) < 0. *Clearly supported* if the bootstrap interval lies below 0; *not supported* if the mean is ≥ 0.
  - **H_S1-2 (drift):** M2's advantage over persistence is larger in A<0 windows than in A>0 windows (mean ΔCRPS more negative for A<0). This is reported with both groups' intervals and is *supported* only if the A<0 interval lies below 0.
  - **H_S1-3:** the polarity-split model M3 beats M2: mean ΔCRPS(M3 − M2) < 0.
  - **H_S1-4:** sunspots alone do not beat persistence: mean ΔCRPS(M1 − P) ≥ 0.
- **Calibration:** 95% coverage between 85% and 100% counts as calibrated.
- **Predictions (stated now):**
  - H_S1-1: supported.
  - H_S1-2: supported.
  - H_S1-3: not supported; the polarity split halves the training data.
  - H_S1-4: supported; sunspots alone miss the hysteresis.
  - The M2 forecast for 2027 lies below the last-window mean Φ₁, i.e. cosmic rays keep recovering.

## Forecast for 2027 and its scoring
- **The forecast:** the M2 forecast (mean, σ) for φ̄(2027), computed from data through (Y_e, m_e). P, M1 and M3 are recorded alongside it.
- **Scoring:** after 1 March 2028, run `s1_gcr.py score` on a fresh copy of the Oulu file. If the file does not yet cover all of 2027, wait; if it still does not by 31 December 2028, the forecast is void. If the φ reconstruction has been re-versioned, score against the new version and report the change.
- **Weight of the result:** a single year is one case in a running scorecard, not a skill claim.

## Known limitations (to be repeated in the results)
- **Model form:** chosen from domain knowledge with the qualitative history in mind. It was not fitted to these data before registration.
- **Revisions:** φ is a reconstruction that is occasionally revised, and SILSO V2 replaced the old sunspot series in 2015. The hindcast therefore uses data versions that were not available in real time.
- **Small sample:** about 56 annual targets spanning five cycles, with strong serial correlation. Bootstrap intervals over years are optimistic.
- **Dose translation is illustrative only:** turning φ into crew dose (Guo et al. 2021) is not part of the score.

## Addendum 1 (18 December 2026, committed 18:51 CET as `fc509fb`; the time first written here, 19:00, was a typo): after the download, before the hindcast run
- **What the download showed:**
  - The Oulu file (`../data/s/phi-2026-12-18.txt`) runs from July 1936 to **December 2025**, with one row per year of 12 monthly values (`-` for missing months). The φ reconstruction is from Usoskin et al. 2005/2011, with the LIS of Burger et al. 2000.
  - The parser was extended to read this layout. That is a format-only change; no values change.
  - Under the registered rule (φ ends before January 2026), **the 2027 forecast is void**. All windows end in December (m_e = 12).
- **Exposure (deviation):** checking the file format printed its last rows. I saw the annual φ for 2022–2025 (469, 727, 894, 995 MV) before running the hindcast. Those are four of the hindcast targets. The models and code were committed before the download (`0d92847`) and are unchanged.
- **Two forecasts added. Both apply the frozen models with no other change, and both are fixed now, before any hindcast output exists:**
  - **A1, 2026:** the M2 forecast (with P, M1 and M3 alongside) of φ̄(2026), from data through December 2025, trained on targets ≤ 2024. The 2026 φ values are not yet published, so the outcome is unseen. Scored when the Oulu file first contains all of 2026.
    - The forecast is late, being issued in December 2026. It uses no 2026 data, but I know the 2026 sunspot numbers, which the model does not use. Hindcast-type information only.
  - **A2, 2027 (deferred):** when the Oulu file first contains all of 2026, the frozen M2 is run with windows ending December 2026 and the result is committed before any 2027 φ value is published. It is scored when 2027 is complete.
- **Code:** `s1_gcr.py run --target 2026` (A1) and `--target 2027` (A2). The hindcast (1970–2025) is unaffected by the target year.

## Note added 19 December 2026 (11:13 CET), after the referee; the registration above is unchanged
- **Correction:** the "Why" section says the specialist found no published skill score against persistence. That is wrong. Mishra & Tyagi (2026, Research Square preprint, posted 6 November 2026, [doi:10.21203/rs.3.rs-11453123/v1](https://doi.org/10.21203/rs.3.rs-11453123/v1)) scored monthly neutron-monitor forecasts against persistence under a rolling origin.
- **What S1 adds:** a pre-registered annual-φ skill score with sunspot predictors.
- **The φ series:** Oulu marks the registered series (`Phi_mon.txt`) as outdated and recommends the Usoskin et al. (2017) series. A post-hoc rerun on that series is reported in `../results/S1-gcr-modulation.md`.
