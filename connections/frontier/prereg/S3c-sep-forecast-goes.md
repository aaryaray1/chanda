# S3c · NOAA SWPC proton-event probabilities scored against GOES proton flux, May 2010 – December 2019 (pre-registration)

**Registered:** 20 December 2026, before downloading the GOES data used here. The code (`../analysis/s3c_goes.py`) is committed with this file.

**Why.** S3's registered analysis used NOAA's event list, which turned out to be incomplete after 2013. Its post-hoc rescue (`../results/S3-sep-forecast-skill.md`) took event days from the peak fluxes quoted in SWPC's own daily report text. The referee and I both named the cleaner test: define event days from the measured GOES ≥10 MeV integral proton flux.
- NCEI serves the GOES-13 and GOES-15 EPEAD corrected integral fluxes as monthly CSV files, so no netCDF reader is needed.
- They cover May 2010 – March 2020, nearly all of cycle 24.
- This test does two things:
  - it checks the report-text proxy against the instrument for 2013–2019;
  - it scores 2010–2012, a period the proxy could not cover (the report wording differs there).
- Cycle 25 (GOES-16/18, netCDF only) remains out of reach.

## What I have seen and know
- **GOES data:**
  - directory listings showing which months have files: GOES-13 May 2010 – December 2017; GOES-15 March 2010, then January 2011 – March 2020;
  - one file (`g15_epead_cpflux_5m_20120301_20120331.csv`), downloaded to learn the format. I viewed only its metadata header, the column names and the first two data rows (1 March 2012, 00:00 and 00:05 UT, about 0.2 pfu). A parser test printed only the row count, the first two values and the fraction of flagged rows (2.8%).
- **Forecasts:** RSGA day-1 forecasts parsed for 2010–2012: 361, 359 and 364 per year, with 11 late reports.
- **Prior results that inform the predictions:**
  - S3's post-hoc analysis on the report-text proxy, 2013–2019:
    - event in progress (definition (a)): BSS against climatology +0.52 [0.26, 0.66], against persistence +0.32, ROC area 0.94;
    - new onset after a quiet day (definition (b)): −0.16 [−0.61, +0.12], forecasts 3.4× too high;
    - so H1, H3 and H6 for 2013–2019 are replications, not blind tests.
  - S3's registered cycle-24 scores (2009–2019, onset days from NOAA's list) include 2010–2012 in aggregate. 2010–2012 has never been scored under definitions (a) and (b).
- **General knowledge:** I know the large cycle-24 events (for example 7 March 2012, 17 May 2012 and 10 September 2017).

## Data and event definitions
- **Flux:** `ZPGT10E` and `ZPGT10W` (≥10 MeV integral proton flux, east- and west-facing) at 5-minute resolution.
  - Rows with a non-zero quality flag or a negative value are missing.
  - **Primary series:** the mean of east and west when both are valid, otherwise the valid one.
  - SWPC's operational choice of detector is not known to me.
- **Run level of a point:** the largest value m such that the point lies in a run of 3 consecutive 5-minute points (no gaps), all ≥ m. This is NOAA's three-point event criterion.
- **Daily peak:** the maximum run level within the UT day.
  - A day counts only if the satellite has ≥ 240 valid points that day (of 288).
  - Each satellite's series is continuous across days, so runs cross midnight.
- **Satellite choice:** GOES-15 if it meets the 240-point rule, otherwise GOES-13, otherwise the day is missing.
- **(a) Event in progress:** the daily peak is ≥ 10 pfu.
- **(b) New onset after a quiet day:** (a) holds and the previous day is not (a). It is scored only on days whose previous day(s) up to the lead are present and quiet, exactly as in S3's post-hoc analysis.
- **Forecasts:** the RSGA "Proton" day-1/2/3 probabilities, parsed by `s3_posthoc2.parse`. Late reports (issued after 00 UT of their own day 1) are excluded.

## Periods, baselines and scores
- **New period:** 1 May 2010 – 31 December 2012.
- **Replication period:** 1 January 2013 – 31 December 2019.
- **Climatology:** each period's own event frequency (in sample, so the baseline is favoured).
- **Persistence:** the issue day's event state.
- **Scores:** the same as S3:
  - Brier skill score (BSS) against climatology and persistence;
  - ROC area;
  - 95% intervals by a moving-block bootstrap (27-day blocks, 10,000 resamples, seed 20261219).
- **Frozen recalibration:** S3's post-hoc logistic fits on the report-text proxy (2013–2019), applied unchanged to 2010–2012 GOES events:
  - (a) q = σ(−0.99902 + 1.11108·logit p);
  - (b) q = σ(−1.64162 + 0.90938·logit p);
  - with p clipped to [0.001, 0.999].
- **Proxy agreement, 2013–2019:**
  - Cohen's κ between "report-text peak ≥ 10 pfu" and "GOES daily peak ≥ 10 pfu", computed over the same 21Z–21Z window as the report;
  - with a block-bootstrap interval and the full 2×2 table.

## Hypotheses and decision rules (day 1 unless stated)
- **Decision rules:**
  - "Clearly supported": the point estimate is in the predicted direction and the 95% interval excludes the null.
  - "Supported, not clearly": the point estimate is in the predicted direction and the interval includes the null.
  - "Not supported": the point estimate is not in the predicted direction.
- **H_S3c-1 (replication):** in 2013–2019 under (a), BSS against climatology > 0.
- **H_S3c-2 (new period):** in 2010–2012 under (a), BSS against climatology > 0.
- **H_S3c-3 (over-forecasting of onsets):** under (b), the mean probability is > 1.5 × the event frequency, in **both** periods. Supported if both point ratios exceed 1.5; not supported otherwise.
- **H_S3c-4 (no clear onset skill, raw forecasts):** under (b), the BSS interval against climatology does not lie entirely above 0, in **both** periods. Supported if neither interval is entirely above 0; not supported if either is.
- **H_S3c-5 (frozen recalibration transfers):** in 2010–2012 under (b), the frozen recalibration's BSS minus the raw BSS is > 0 (block-bootstrap interval on the difference).
- **H_S3c-6 (the proxy is sound):** κ ≥ 0.8 in 2013–2019.
  - Supported if the point κ ≥ 0.8; "partly" if 0.6 ≤ κ < 0.8; not supported if κ < 0.6.
  - If not supported, S3's cycle-25 proxy results are flagged as unreliable.

**Predictions (stated now):**
- H_S3c-1: clearly supported.
- H_S3c-2: clearly supported.
- H_S3c-3: supported.
- H_S3c-4: supported.
- H_S3c-5: supported, probably not clearly; the recalibrated onset BSS itself may not be clearly positive (2010–2012 has few onsets).
- H_S3c-6: supported.

## Secondary analyses (reported, no verdicts)
- Days 2 and 3 under (a) and (b).
- A recalibration refitted on GOES 2013–2019 events and applied to 2010–2012.
- **Sensitivity of the day-1 BSS against climatology to:**
  - GOES-13 first instead of GOES-15;
  - east-only or west-only flux;
  - the raw 5-minute maximum instead of the three-point run level.
- **Coverage:** days and satellite used per period. The days where the proxy and GOES disagree are listed.

## Known limitations (to be repeated in the results)
- **Not SWPC's verification record:**
  - satellite and detector choice may differ from SWPC's operational primary;
  - corrected (NCEI) fluxes differ from real-time ones.
- **Missing days are dropped,** which may remove days with an event in progress.
- **Small samples:** 2010–2012 has few onsets.
- **Not blind for 2013–2019:** the proxy results were known.
- **Format changes:** parser changes needed only to read the real files are not deviations if they change no values.
