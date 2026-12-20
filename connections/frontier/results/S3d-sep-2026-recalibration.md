# S3d results · SWPC day-1 proton probabilities in 2026, and old against recent recalibration

**Status:**
- **Pre-registered:** `../prereg/S3d-sep-2026-recalibration.md` (commit `ae7ca7d`, 20 December 2026 02:48), before any 2026 report was downloaded.
- **Run:** 20 December 2026. Not yet refereed.
- **Code:** `../analysis/s3d_2026.py`. **Output:** `S3d-sep-2026-recalibration.json`.
- **Data:** 352 SWPC RSGA daily reports for 2026 (`../data/s3/rsga-2026-partial.tar.gz`), giving 350 summaries and 347 day-1 forecasts. 9 late reports were excluded. Period 1 January – 19 December 2026.
- **Events:**
  - 9 event days: 19–22 January, 26 May, 30–31 July, 5–6 September;
  - 4 new onsets after a quiet day.
  - That meets the registered minimum of 3, so all verdicts are conclusive.

## Headline
- **New onsets in 2026 were over-forecast 4.4× [2.2, 17.7],** clearly more than 1.5×.
  - That is higher than in 2020–2025 (2.8×) and close to 2013–2019 (3.4–4.6×, report-text proxy and GOES).
  - SWPC's onset probabilities also failed to discriminate in 2026 (ROC area 0.51 over 4 onsets).
- **Recalibration still helps a lot,** but the *older* fit wins.
  - The 2020–2025 refit (R2) raises the onset BSS by +0.56 [0.18, 2.38] over the raw forecasts.
  - The 2013–2019 fit (R1) does slightly but clearly better than R2: −0.037 [−0.18, −0.01] for R2 − R1. R1 corrects downward more strongly, which suited a year with a larger bias.
  - Even recalibrated, the onset forecasts stay below climatology: R1 −0.04 [−0.14, −0.015], R2 −0.08 [−0.33, −0.03]. That follows from their lack of discrimination in 2026.
- **Events in progress:**
  - SWPC's raw day-1 skill is positive but not clear: +0.11 [−1.08, +0.41], biased high 2.4×.
  - Either recalibration lifts it to about +0.32 (R1 +0.32 [−0.05, +0.53]; R2 +0.32 [−0.09, +0.52]).
- **A pattern to test, not a finding:** across S3, S3c and S3d, the onset bias is smallest early in a cycle's rise and largest from the maximum through the decline:
  - 2010–2012, early rise: 0.9–1.4×;
  - 2020–2025, rise to maximum: 2.8×;
  - 2013–2019, maximum and decline: 3.4–4.6×;
  - 2026, decline: 4.4×.
  - That fits forecasters keeping probabilities up as events become rarer. It rests on four periods, and it is a candidate for a registered test on 2027.

## Registered verdicts (day 1; climatology is the 2020–2025 frequency)
| Hypothesis | Result | Verdict (prediction) |
|---|---|---|
| **H_S3d-1:** (a) raw BSS > 0 | +0.114 [−1.078, +0.405]; 9 event days in 342 | **supported, not clearly** (predicted "not clearly") |
| **H_S3d-2:** (b) ratio > 1.5 | 4.39 [2.16, 17.73]; mean p 0.053, frequency 0.012 | **clearly supported** (predicted "not clearly") |
| **H_S3d-3:** (b) R2 − raw > 0 | +0.555 [+0.183, +2.376]; raw −0.635 → R2 −0.080 | **clearly supported** (predicted "not clearly") |
| **H_S3d-4:** (b) R2 − R1 > 0 | −0.037 [−0.177, −0.009]; R1 −0.043, R2 −0.080 | **not supported**; R1 is better (predicted "supported, not clearly") |

## Secondary (registered, no verdicts)
- **(a) recalibrated:**
  - R1 +0.323 [−0.053, +0.526] and R2 +0.316 [−0.085, +0.517];
  - R2 − raw +0.201 [+0.05, +1.04];
  - mean probability 0.063 raw, 0.027 (R1), 0.031 (R2), against a frequency of 0.026.
- **Days 2 and 3, (a), raw, against climatology:** −0.18 [−1.91, +0.15] and −0.07 [−0.84, +0.08]. Against persistence: +0.22 and +0.39.
- **(b) days 2 and 3:** −0.75 and −0.42, with ratios 5.4× and 3.7×.
- **ROC area:** (a) 0.70 on day 1; (b) 0.51.

## What this changes
- **The recalibration advice in S3 stands in direction:** shrink SWPC's onset probabilities by about 3–4×.
- **The "refit on the most recent years" refinement suggested in S3c did not win here.** The bias moved again, toward the older and more aggressive correction.
  - With bias shifts of this size, a fixed recent window is not obviously better than a long one.
  - A phase-aware correction (larger in declining phases) is the next thing to test.
- **For crews:** in a declining-phase year, a quoted SWPC day-1 onset probability of 3–5% corresponds to about 1% in practice (R1 maps 3% to 0.8% and 5% to 1.3%). "Event in progress" probabilities remain the useful part of the product.

## Limitations
- **One year:** 4 onsets and 9 event days. The intervals are wide and sometimes asymmetric (the ratio interval runs to 17.7×), because resamples that contain only one or two events give very large ratios.
- **Event record:** SWPC's own report text (validated against GOES-13 in S3c). The 2026 sensor is a newer GOES, which is acceptable because the forecasts are verified against SWPC's own record.
- **Missing days:** 20–31 December 2026 are not included.
- **Not yet refereed.**
