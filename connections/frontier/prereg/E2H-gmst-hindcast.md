# E2-H · Hindcast of the frozen E2 model, 2000–2025 (pre-registration)

**Registered:** 6 December 2026, before running the model on any past year and before reading any table of past Met Office annual forecasts.

**Why.** The research program (`knowledge/11-interdisciplinary-physics/earth-atmosphere-and-climate-physics/oxygen-budget-and-deoxygenation/reviews/oxygen-and-climate-action-plan.md`, §9) allows a skill claim for a forecast only after a pre-registered hindcast plus forecast years. E2 (`E2-gmst-2027.md`, frozen 2 Dec 2026) is a single year. This test asks whether the same model would have matched the official forecasts over the past 26 years.

## The model (unchanged from E2)
$T(y)=a+b\,x+c\,x^2+\beta\,N_{\rm ASO}(y-1)$, $x=(y-2000)/10$, same data copies, same volcanic exclusions (1982, 1983, 1991–1993), same Gaussian predictive distribution.

**Rolling origin (deviation from the plan's wording, chosen now):** for each target year Y = 2000…2025, the model is fitted only to 1970…Y−1 and then forecasts Y. The plan says "leave-one-out", which would let later years inform earlier forecasts; rolling origin is stricter and matches real forecasting. 2026 is excluded (incomplete in the file).

## Comparators
1. **Met Office annual forecasts** (primary benchmark) for every target year 2000–2025 for which a published central value and range can be found. They are transcribed into `../data/e/metoffice-annual-forecasts.csv` with the source of each row.
   - **Range to σ:** half-width / 1.645 for a stated 90% range, / 1.96 for 95%, / 1.0 for "likely". If a release does not state the level, it is treated as a **90%** range, and the row is flagged.
   - **Primary frame, each scored against its own target:** the Met Office forecast against the observed value **the Met Office itself published as a number** for that year, in the same dataset and baseline (from its verification statements or later releases); E2 against HadCRUT 5.2 (1850–1900 baseline). The Met Office's real-time targets were HadCRUT3, then HadCRUT4, then a blend of datasets, and converting them to HadCRUT5 would penalise it for coverage changes it could not forecast.
   - **Secondary frame, both against HadCRUT 5.2:** the Met Office central value is shifted by HadCRUT5's mean over the forecast's stated baseline period (relative to 1850–1900). This frame is biased against the Met Office in the HadCRUT3/4 years; it is reported, not used for the verdict.
   - Years with no published numerical outcome are scored only in the secondary frame.
2. **Persistence:** forecast Y equals the observed Y−1; σ is the RMS of year-to-year changes over 1971…Y−1 (pairs touching volcanic years excluded).
3. **Trend only:** E2 without the Niño term, fitted the same way. This measures what the ENSO term adds.

## Scores and hypotheses
Gaussian CRPS (continuous ranked probability score) per year, 95% interval coverage, PIT values. Paired differences ΔCRPS = CRPS(E2) − CRPS(comparator), with a bootstrap 95% interval over years (10,000 resamples, seed 20261206) and the count of years E2 wins. Code: `../analysis/e2_hindcast.py` (output `../results/E2H-hindcast.json`).

- **H_E2H-1 (main):** E2's mean CRPS is no worse than the Met Office's in the primary frame. Supported if mean ΔCRPS ≤ 0; clearly supported if the bootstrap interval lies below 0; not supported if mean ΔCRPS > 0. Needs at least 10 years with a Met Office forecast and published outcome; with fewer, the result is inconclusive.
- **H_E2H-2:** E2 beats persistence (mean ΔCRPS < 0).
- **H_E2H-3:** the ENSO term helps (E2 beats trend-only, mean ΔCRPS < 0).
- **Calibration:** E2's 95% coverage between 85% and 100% counts as calibrated.

**Predictions (stated now):** H_E2H-1 not supported (the Met Office uses dynamical ENSO forecasts and current-year data); H_E2H-2 and H_E2H-3 supported.

**Consequence for E2:** under the program's rule, E2 may be described as skilful only if H_E2H-1 is supported here *and* its forecast years later beat the Met Office. If H_E2H-1 fails, E2 is reported as a transparent reference model, not a competitor.

## Known advantages the hindcast gives E2 (all go in the results)
- The model form (quadratic trend, ENSO lag, volcanic exclusions) was chosen with the full record in view.
- HadCRUT 5.2 and ERSSTv6 are modern reanalyses not available in real time; the Met Office forecast earlier, noisier data versions.
- The volcanic exclusion uses hindsight, though no excluded year is a target year.
