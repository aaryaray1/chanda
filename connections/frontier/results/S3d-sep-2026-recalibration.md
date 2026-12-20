# S3d results · SWPC day-1 proton probabilities in 2026, and old against recent recalibration

**Status:**
- **Pre-registered:** `../prereg/S3d-sep-2026-recalibration.md` (commit `ae7ca7d`, 20 December 2026 02:48), before any 2026 report was downloaded.
- **Run:** 20 December 2026. **Refereed:** same day, verdict "major revision" of the text; the verdicts, the numbers and R2's coefficients were reproduced exactly. **Revised:** same day.
- **Code:** `../analysis/s3d_2026.py`. **Output:** `S3d-sep-2026-recalibration.json`.
- **Data:** 352 SWPC RSGA daily reports for 2026 (`../data/s3/rsga-2026-partial.tar.gz`), giving 350 summaries and 347 day-1 forecasts. Period 1 January – 19 December 2026.
  - **Late reports excluded:** 9 in all, of which 5 are from 2026 (issued 15 March, 8 April, 4 September, 20 November and 1 December) and 4 from the 2025 archive.
  - **Gaps:** the 25 April report is missing, and 7 March, 25 April and 8 September have no summary.
  - **Parsing:** all 21 proton sentences of 2026 use one wording, and the parser caught all of them (referee check).
- **Events:**
  - 9 event days: 19–22 January, 26 May, 30–31 July, 5–6 September;
  - 4 new onsets after a quiet day.
  - That meets the registered minimum of 3, so all verdicts are conclusive.

## Headline
- **New onsets in 2026 were over-forecast 4.4× [2.2, 17.7],** clearly more than 1.5×.
  - That is consistent with both 2020–2025 (2.8×) and 2013–2019 (3.4–4.6×); four onsets cannot separate them.
  - SWPC's onset probabilities did not indicate which day an event would start (ROC area 0.51). The four onsets (19 January, 26 May, 30 July, 5 September) had day-1 forecasts of 10%, 5%, 1% and 1%.
- **Recalibration still helps a lot,** but the *older* fit wins.
  - The 2020–2025 refit (R2) raises the onset BSS by +0.56 [0.18, 2.38] over the raw forecasts.
  - The 2013–2019 fit (R1) does slightly but clearly better than R2: −0.037 [−0.18, −0.01] for R2 − R1.
    - R1 lowers every probability more than R2 does (a quoted 5% becomes 1.3% against 1.7%).
    - That pays in a year with no discrimination and few events, whatever the bias does. So this result does **not** show that the bias moved.
  - Even recalibrated, the onset forecasts stay below climatology: R1 −0.04 [−0.14, −0.015], R2 −0.08 [−0.33, −0.03]. That follows from their lack of discrimination in 2026.
- **Events in progress:**
  - SWPC's raw day-1 skill is positive but not clear: +0.11 [−1.08, +0.41], biased high 2.4×.
  - **The sign is fragile.** Two event days rest on peaks quoted within 20 minutes of the 21Z window boundary:
    - 31 July: 17 pfu at 30/2120Z, forecast 1%;
    - 6 September: 12 pfu at 05/2050Z, a time before its own window starts, forecast 99%.
    - Treating both as non-events gives −0.11 [−1.85, +0.33].
  - Either recalibration lifts it to about +0.32 (R1 +0.32 [−0.05, +0.53]; R2 +0.32 [−0.09, +0.52]).
- **A hypothesis, not a finding:** the onset bias may grow as event rates fall.
  - The period ratios fit that: 0.9–1.4× (2010–2012), 2.8× (2020–2025), 3.4–4.6× (2013–2019) and 4.4× (2026).
  - But their intervals overlap.
  - Single years in cycle 24 do not follow the solar-cycle phase: about 1.8× in 2013 and 2017, against 4–6× in 2014–2016.
  - The event records also differ: GOES for 2010–2012, report text elsewhere.
  - A registered 2027 test should regress the ratio on the event rate, not on phase labels.
  - **Done (exploratory, S3e):** a monthly Poisson model over 2013–2026 (62 onsets) finds no dependence.
    - On activity level: slope +0.18 ± 0.19, the wrong sign.
    - On phase: 3.7× against 2.8×, likelihood-ratio statistic 1.0.
    - A constant factor of about 3.07 describes 2013–2026. That factor and both alternatives are frozen for a registered test on 2027 (`../prereg/S3e-onset-bias-2027.md`).

## Registered verdicts (day 1; climatology is the 2020–2025 frequency)
| Hypothesis | Result | Verdict (prediction) |
|---|---|---|
| **H_S3d-1:** (a) raw BSS > 0 | +0.114 [−1.078, +0.405]; 9 event days in 342 (sign fragile, see above) | **supported, not clearly** (predicted "not clearly") |
| **H_S3d-2:** (b) ratio > 1.5 | 4.39 [2.16, 17.73]; mean p 0.053, frequency 0.012 | **clearly supported** (predicted "not clearly") |
| **H_S3d-3:** (b) R2 − raw > 0 | +0.555 [+0.183, +2.376]; raw −0.635 → R2 −0.080 | **clearly supported** (predicted "not clearly") |
| **H_S3d-4:** (b) R2 − R1 > 0 | −0.037 [−0.177, −0.009]; R1 −0.043, R2 −0.080 | **not supported**; R1 is better (predicted "supported, not clearly") |

## Secondary (registered, no verdicts)
- **(a) recalibrated:**
  - R1 +0.323 [−0.053, +0.526] and R2 +0.316 [−0.085, +0.517];
  - R2 − raw +0.201 [+0.05, +1.04];
  - mean probability 0.063 raw, 0.027 (R1), 0.031 (R2), against a frequency of 0.026.
- **Days 2 and 3, (a), raw, against climatology:** −0.18 [−1.91, +0.15] and −0.07 [−0.84, +0.08]. Against persistence (not registered, shown for comparison): +0.22 and +0.39.
- **(b) days 2 and 3:** −0.75 and −0.42, with ratios 5.4× and 3.7×.
- **ROC area:** (a) 0.70 on day 1; (b) 0.51.

## What this changes
- **The recalibration advice in S3 stands in direction:** shrink SWPC's onset probabilities by about 3–4×.
- **The "refit on the most recent years" refinement suggested in S3c did not win here.** The older, more deflating fit won. With four onsets and no discrimination, that does not show which window is better in general.
  - A correction that depends on the recent event rate is the next thing to test.
- **For crews:** in 2026 the quoted onset probability did not indicate which day an event would start (ROC area 0.51).
  - On quiet days SWPC averaged 5.3%, against an observed 1.2%.
  - R1 turns a quoted 5% into 1.3% and 10% into 2.6%.
  - "Event in progress" probabilities were the useful part of the product in 2013–2025. In 2026 their skill was not clear (+0.11 [−1.08, +0.41], ROC area 0.70).

## Limitations
- **One year:** 4 onsets and 9 event days.
  - The ratio interval is wide and skewed. Its upper end (17.7×) is what a resample containing a single onset gives (about 4 × 4.4). Resamples with no onset have no defined ratio and are dropped.
  - Two of the 9 event days sit at the 21Z window boundary (see the headline).
- **Event record:** SWPC's own report text (validated against GOES-13 in S3c). The 2026 sensor is a newer GOES, which is acceptable because the forecasts are verified against SWPC's own record.
- **Missing days:** 20–31 December 2026 are not included.
## Referee round (20 December 2026) and what changed
- **"Higher than 2020–2025" and "the bias moved":** withdrawn. 2.8× lies inside 2026's interval, and R1 wins because it deflates more.
- **H1's fragility added:** two boundary days decide its sign.
- **"Pattern to test":** recast as an event-rate hypothesis, with the evidence against it.
- **"For crews":** corrected. SWPC uses levels of 1, 5, 10%…, not 3%, and the mapping of each level is untested.
- **Smaller fixes:** the ratio-interval explanation; late-report and missing-day counts; persistence marked as not registered.
