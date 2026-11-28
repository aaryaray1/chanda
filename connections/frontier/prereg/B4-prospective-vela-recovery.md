# Registration B4 · A prospective forecast of Vela's next glitch from its post-2024 recovery

**Registered:** 2026-11-28, before any LAT photon after MJD 60270 was downloaded. The forecasts are computed by `analysis/b4_prospective.py` and committed in the commit after this one. No Vela glitch after MJD 60429.9 is catalogued as of 2026-11-28; the scorer run is in `results/scoring-2026-11-28.json`.

## Why
B1 and B2 found two things about Vela's linear-recovery relation, t₀ = (ν̇_pre − ν̇_post)/ν̈:
- Measured from the first 400 days of recovery, it predicted each of five past glitches too early, with t_obs/t₀ between 1.11 and 1.96.
- Its estimate grows as the fit window extends.

Both results are retrospective. The 2024-04-29 glitch (MJD 60429.9) has not yet been followed by another, so its recovery gives a **genuine forecast**.

## Measurement (fixed)
- **Data:** LAT photons within 1° of Vela, 100 MeV–300 GeV, zenith angle < 90°, with spacecraft files. The range is MJD 60270 to the latest data the server holds.
- **Pipeline:** the post-hoc-corrected one in `analysis/b1_systematics.py`. That is B1's frozen measurement with the true Vela position and proper motion and photon-centroid window epochs.
- **Fits:**
  - ν̇_pre: a quadratic over [t_g − 150, t_g − 7] d.
  - Post-glitch: quadratics over [t_g + 100, t_g + D] d.

## Forecasts registered (fixed)
| Name | Definition |
|---|---|
| **F_B1** | t₀ at D = 400 d (B1's form) |
| **F_full** | t₀ at D = the last full 14-day window before the end of the data |
| **F_cal** | 1.24 × t₀(400). 1.24 is the median of B1's five historical ratios t_obs/t₀(400) (1.34, 1.24, 1.13, 1.11, 1.96); the range uses their minimum and maximum, 1.11 to 1.96 |

Each forecast is stated as an epoch, MJD t_g + t₀. A forecast whose epoch is already past is recorded as "already late".

## Baselines and scoring
- **Baselines:**
  - the geometric mean of Vela's earlier large-glitch intervals, as in B1;
  - their arithmetic mean;
  - the registered G2-P forecasts and the Grover et al. window (Vela head-to-head, `G2P-large-glitch-forecasts.md`).
- **When:** once the next Vela glitch with Δν/ν ≥ 10⁻⁷ is catalogued.
- **Score:** |ln(t_pred/t_obs)| for each forecast and baseline.
- **Pre-stated expectation from B1 and B2:** F_B1 is too early. F_cal and F_full test whether the bias, once corrected, leaves a usable forecast.

## Limitations
- **One interval.** This is a single forecast with no statistical power on its own. It adds a sixth interval to B1/B2 when it resolves.
- **Data latency.** The LAT data server had an outage in November 2026; data after early November 2026 may not yet be available, which sets D for F_full.
