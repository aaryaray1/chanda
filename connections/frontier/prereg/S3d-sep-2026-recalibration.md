# S3d · SWPC day-1 proton probabilities in 2026, and whether a recent recalibration beats an old one (pre-registration)

**Registered:** 20 December 2026, before downloading any 2026 SWPC report. The code (`../analysis/s3d_2026.py`) is committed with this file.

**Why.** S3 found that SWPC's day-1 probabilities over-forecast new proton events about 3×. A logistic recalibration fitted on 2013–2019 fixed that out of sample in 2020–2025. S3c then found the bias was much weaker in 2010–2012, so a recalibration is only as good as the stability of the bias.
- The operational question is whether a *recent* refit (2020–2025) beats the *old* one (2013–2019) on new data.
- The 2026 reports are new data I have not seen. SWPC's warehouse lists 352 daily `YYYYMMDDRSGA.txt` files for 2026; I have seen only the directory listing.
- This is a forward test in the useful sense: the models are frozen now, and the outcomes are unseen.

## What I have seen and know
- **2026 data:** no 2026 report text and no 2026 GOES data. My general knowledge ends before most of 2026, and I recall no specific 2026 proton event.
- **Prior results that inform the predictions:**
  - S3 (2020–2025, report-text proxy):
    - in-progress BSS +0.44 against climatology;
    - onsets about 2.8× over-forecast, raw BSS −0.05;
    - the 2013–2019 recalibration gave +0.09.
  - S3c: the proxy's event days are SWPC's own sensor readings, and the onset bias varied between periods.
- **Recalibration fitted now** on 2020–2025 (already-seen data), identical in method to S3's.

## Data
- **2026 reports:** RSGA daily reports from `ftp://ftp.swpc.noaa.gov/pub/warehouse/2026/RSGA/`, all files present at download time, stored as `../data/s3/rsga-2026-partial.tar.gz`.
- **Forecasts and event days:** parsed exactly as in S3's post-hoc analysis (`s3_posthoc2.parse`, the section IIA ≥10 MeV peak):
  - **(a) event in progress:** a daily peak ≥ 10 pfu;
  - **(b) new onset after a quiet day:** scored on days whose preceding day(s) are present and quiet.
- **Exclusions:** late reports (issued after 00 UT of their own day 1) are excluded.
- **Period:** 1 January 2026 to the last 2026 day with a summary.
- **2025 archive:** the 2025 archive is read as well, only to supply the forecast for 1 January 2026 and the event state of 31 December 2025.
- **Format:** parser changes needed only to read the real files are not deviations if they change no values.

## Models (frozen in the code)
- **Raw:** SWPC's probability p.
- **R1** (S3's fit, on 2013–2019):
  - (a) σ(−0.99902 + 1.11108·logit p);
  - (b) σ(−1.64162 + 0.90938·logit p).
- **R2** (refit now on 2020–2025):
  - (a) σ(−0.96945 + 1.01023·logit p);
  - (b) σ(−1.29341 + 0.93881·logit p).
- p is clipped to [0.001, 0.999].
- **Climatology** is the 2020–2025 frequency, known before 2026: (a) 0.04430, (b) 0.01835.
- **Scores:** BSS against that climatology. 95% intervals by a 27-day moving-block bootstrap (10,000 resamples, seed 20261219), as in S3.

## Hypotheses and decision rules (day 1)
- **Decision rules:**
  - "Clearly supported": the point estimate is in the predicted direction and the 95% interval excludes the null.
  - "Supported, not clearly": the point estimate is in the predicted direction and the interval includes the null.
  - "Not supported": the point estimate is not in the predicted direction.
- **Small-sample rule:** if 2026 has fewer than 3 new onsets under (b), H_S3d-2 to H_S3d-4 are *inconclusive (too few events)*.
- **H_S3d-1:** (a) raw BSS against climatology > 0.
- **H_S3d-2:** (b) raw mean probability / frequency > 1.5. The null is 1.5, judged on the block-bootstrap interval of the ratio.
- **H_S3d-3:** (b) R2's BSS minus raw BSS > 0.
- **H_S3d-4:** (b) R2's BSS minus R1's BSS > 0. That is, the recent refit beats the old one.

**Predictions (stated now):**
- H_S3d-1: supported, probably not clearly. 2026 is past the cycle-25 maximum, so events are fewer.
- H_S3d-2: supported, not clearly.
- H_S3d-3: supported, not clearly.
- H_S3d-4: supported, not clearly. R2's intercept is less negative, so it predicts higher probabilities than R1. That is better if the 2026 bias is nearer cycle 25's 2.8× than 2013–2019's 3.4×.

## Secondary (reported, no verdicts)
- (a) with R1 and R2; days 2 and 3 raw; the 2026 event days and onset count; the number of reports parsed and excluded.

## Known limitations (to be repeated in the results)
- **Small sample:** one year, past the cycle maximum, so few events and wide intervals.
- **Event record:** SWPC's own report text (the proxy validated in S3c) with 21Z–21Z windows. Since 2025 SWPC's primary sensor is a newer GOES. That is acceptable because the forecasts are verified against SWPC's own record.
- **Incomplete year:** the last days of December 2026 are missing at download time.
