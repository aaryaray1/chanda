# S6 · Monthly-resolution forecasts of the cosmic-ray modulation potential at 6, 12 and 24 months (pre-registration)

**Registered:** 19 December 2026, before running any monthly-horizon forecast. The code (`../analysis/s6_monthly.py`) is committed with this file.

**What I have already seen:**
- the Usoskin et al. 2017 series' annual means, through S1's robustness rerun;
- a few 2023–2025 monthly values, during a format check;
- S1's results;
- Mishra & Tyagi's (2026) abstract: monthly neutron-monitor forecasts against persistence, with point skill negative at 6 months, positive from 12 months (0.36 at 24 months), and every 95% interval including 0.

No monthly-horizon score has been computed.

**Why.** S1 found clear one-year skill for *annual-mean* φ from persistence plus the sunspot trend. Mishra & Tyagi found no significant skill for *monthly* count rates with heliospheric predictors. S6 asks whether S1's model form keeps its skill at monthly resolution and fixed horizons, and so whether the difference comes from averaging or from the predictors.

## Data (already on disk)
- **φ:** Oulu `Phi_Table_2017` (Usoskin et al. 2017; `../data/s/phi_table_2017-2026-12-19.utf8.txt`), monthly, February 1951 – December 2025.
- **Sunspots:** SILSO V2 monthly (`../data/s/silso-2026-12-18.txt`).

## Model and benchmarks
- **Issue month t:** data through month t are known. The target is φ at month t+h, for h = 6, 12 and 24.
- **Model M:** φ̂(t+h) = a + c·φ̄₃(t) + b·R₁₂(t) + d·R₁₂(t−12).
  - φ̄₃ is the mean of the last 3 months of φ.
  - R₁₂(t) is the mean sunspot number over the 12 months ending at t.
  - **Rolling origin:** fitted on all issue months u with u + h ≤ t, from 1953 on. At least 120 training pairs are required.
  - Gaussian forecast, with σ the residual SD.
- **Benchmarks:**
  - **P** (primary): the last month, φ(t), with σ the RMS of past persistence errors at that horizon.
  - **P3** (secondary): the last 3-month mean, φ̄₃(t).
- **Issue months:** January 1970 to December 2025 − h.

## Scores and hypotheses
- **Scores:** mean Gaussian CRPS; paired ΔCRPS(M − P) with a moving-block bootstrap over issue months (24-month blocks, 10,000 resamples, seed 20261219); MSE skill; 95% coverage.
- **H_S6-1 (main), h = 12:** M beats P (mean ΔCRPS < 0). *Clearly supported* if the bootstrap interval lies below 0; *not supported* if the mean is ≥ 0.
- **H_S6-2:** the same at h = 6.
- **H_S6-3:** the same at h = 24.
- **H_S6-4:** at h = 12, M's gain over P is larger when sunspots are rising (R₁₂(t) > R₁₂(t−12)) than when they are falling, as in S1.
- **H_S6-5:** at h = 12, M also beats P3.

**Predictions (stated now):**
- H_S6-1, H_S6-2 and H_S6-5: clearly supported. Persistence of a single month is noisy, and the sunspot trend carries the lag.
- H_S6-3: supported but not clearly. Errors grow at 24 months, and the trend term loses relevance.
- H_S6-4: supported.

## Known limitations (to be repeated in the results)
- **Model form:** the model is S1's form, chosen with hindsight. The φ series is a modern reconstruction.
- **Serial correlation:** overlapping monthly targets are strongly autocorrelated. The 24-month block bootstrap treats this only partly, so intervals are optimistic.
- **Not a replication of Mishra & Tyagi:** the target (φ, not count rate), the predictors (sunspots, not heliospheric parameters) and the span (1970 onward, not 1976) all differ.
