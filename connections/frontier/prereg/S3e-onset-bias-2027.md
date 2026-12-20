# S3e · Is SWPC's over-forecast of new proton events a stable factor of about 3? A registered test on 2027 (pre-registration)

**Registered:** 20 December 2026, before any 2027 report exists. Code: `../analysis/s3e_bias_rate.py` (`score` and `fetch` subcommands; frozen models in `FROZEN`).

## Background, and what the exploration showed (post hoc, labelled)
- **Prior results:** S3, S3c and S3d found SWPC's day-1 probabilities for a new proton event after a quiet day too high by about 3×. The size varied between periods: 0.9–1.4× in 2010–2012 on GOES, about 3–4.6× later.
- **The referee's hypothesis:** the bias grows as event rates fall.
- **Exploratory fit** (`explore`, output `../results/S3e-bias-rate-explore.json`):
  - **Data:** 2013–2026, 168 months, 62 onsets.
  - **Model:** onsets per month are Poisson with mean ΣSWPC p / B, where p is summed over the month's scored quiet days.
  - **Models fitted:**

    | Model | Bias | Likelihood-ratio statistic against constant |
    |---|---|---|
    | **M0, constant bias** | **B = 3.07** | — |
    | **M_SN, B depending on log of the trailing 12-month sunspot number** | slope +0.18 ± 0.19, i.e. *less* bias at low activity; year-bootstrap interval [−0.21, +0.68] | 1.0 |
    | **M_phase, declining (trailing 12-month mean below the previous 12 months) against rising or flat** | 3.70× against 2.81× | 1.0 |

  - **So the event-rate hypothesis is not supported even on the data that suggested it.** The simplest description is a constant factor of about 3.
- **Not blind for 2013–2026:** the year ratios had been seen (1.6× to 6.1×; no onsets in 2018–2020).

## Test (2027, scored after the full year's reports are archived, expected January 2028)
- **Data:**
  - SWPC RSGA daily reports for 2027, fetched with `s3e_bias_rate.py fetch --year 2027`;
  - the 2026 reports, for the 1 January state;
  - a SILSO monthly sunspot file downloaded at scoring time.
- **Method:** event days and onsets exactly as in S3, S3c and S3d. Months with fewer than 15 scored days are dropped.
- **Frozen models** (fitted on 2013–2026, in the code):
  - M0: log-multiplier −1.12099 (B = 3.068);
  - M_SN: −1.24746 + 0.17558·(ln SN12 − 3.73934);
  - M_phase: −1.03246 − 0.27678·[declining].

**Hypotheses:**
- **H_S3e-1 (the factor of about 3 holds):** the 2027 onset count lies inside M0's central 90% Poisson interval, given SWPC's 2027 probabilities (expected count ΣP/3.068).
  - Supported if inside.
  - If below, SWPC over-forecast even more; if above, less. Either way, not supported.
- **H_S3e-2 (a phase-dependent bias):** M_phase's 2027 monthly log-likelihood exceeds M0's.
  - "Clearly supported" if the Monte Carlo p-value under M0 (20,000 simulations) is < 0.05.
  - "Supported, not clearly" if the difference is > 0 but p ≥ 0.05.
  - "Not supported" if the difference is ≤ 0.
- **H_S3e-3 (an activity-level bias):** the same rules, for M_SN against M0.

**Predictions:**
- H_S3e-1: supported.
- H_S3e-2: not supported or not clearly. 2027 will be mostly "declining", so M_phase predicts more bias than M0 (3.7 against 3.07). One year cannot separate them.
- H_S3e-3: not supported.

**Small-sample rule:** if the 2027 expected count under M0 is below 2, H_S3e-2 and H_S3e-3 are inconclusive.

**Smoke test:** the scoring code was run once on 2026 (in sample) to check formats:
- 4 onsets against M0's expected 5.7, inside the interval [2, 10];
- phase ΔLL +0.23 (p = 0.25); level ΔLL −0.07.
- These numbers are not evidence; 2026 is part of the fit.

## Limitations
- **One year:** a few onsets. This is a check that the factor-of-3 rule does not break, not a sharp test between models.
- **Event record:** SWPC's own report text, with 21Z–21Z windows.
- **Different record for 2010–2012:** the 2010–2012 GOES-based contrast (bias about 1×) uses another record and is not part of the fit.
