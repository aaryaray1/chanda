# S3 · Skill of NOAA SWPC day-1 proton-event probability forecasts in solar cycle 25, against cycle 24 (pre-registration)

**Registered:** 19 December 2026, before downloading any forecast archive or the event list. The code (`../analysis/s3_sep.py`) is committed with this file.

**What I have seen and know:**
- **Files:** only directory listings of `ftp://ftp.swpc.noaa.gov/pub/warehouse/` and `pub/indices/`. These showed yearly `YYYY_RSGA.tar.gz` archives, and that `SPE.txt` was last modified on 13 November 2025.
- **Prior results:**
  - Bain et al. (2021, *Space Weather*, doi:10.1029/2020SW002670) report a day-1 Brier skill of 0.25 over persistence for cycle 24. I know this only from a search-result summary of its key points.
  - Cycle 25 has had several ground-level enhancements (GLE 73–77, 2021–2025).
  - A web search found no published verification of SWPC proton forecasts for cycle 25.

**Why.** Solar particle events (SPEs) are the acute radiation hazard for crews beyond Earth's magnetosphere. Storm-shelter use depends on these forecasts and warnings. SWPC's daily probabilities are a published, falsifiable forecast product. Scoring them for cycle 25 is the kind of test the frontier's "test track" looks for. It also answers a planning question for the roadmap: how much warning will crews get?

## Data (fetched after this commit by `s3_sep.py fetch`, into `../data/s3/`)
- **Forecasts:** the Report of Solar-Geophysical Activity (RSGA), issued daily at 2200 UTC, from `pub/warehouse/YYYY/YYYY_RSGA.tar.gz` for 2008–2025.
  - From each report: the "Event probabilities" date range and the "Proton" line (day 1/day 2/day 3, in %).
  - The forecast for day 1 is attached to the first date of the range.
- **Events:** NOAA's list "Solar Proton Events Affecting the Earth Environment" (`pub/indices/SPE.txt`), as downloaded. A day is an **event day** if an event (≥10 MeV flux ≥ 10 pfu) **starts** on it (UT).
- **Format:** parser changes needed only to read the real files are not deviations if they change no values. Missing reports are skipped.

## Periods and baselines
| Period | Dates | Climatology probability |
|---|---|---|
| Cycle 24 | 1 January 2009 – 31 December 2019 | event-day frequency of cycle 23 (1 August 1996 – 31 December 2008) |
| **Cycle 25** | **1 January 2020 – 31 October 2025** | event-day frequency of cycle 24 |

- **Why cycle 25 ends on 31 October 2025:** that is the last full month before the list's modification date.
- **Climatology** uses only the *previous* cycle's frequency, so it is known at forecast time.
- **Persistence:** the probability is 1 if an event started on the issue day (day 0), else 0.

## Scores
- Brier score (BS).
- Brier skill score against climatology and against persistence, BSS = 1 − BS/BS_ref.
- 95% intervals by a moving-block bootstrap: 27-day blocks (one solar rotation), 10,000 resamples, seed 20261219.
- ROC area.
- Reliability in probability bins [0, 0.05), [0.05, 0.15), [0.15, 0.35), [0.35, 0.65), [0.65, 1].

**Primary analysis:** day-1 forecasts, all days.

**Secondary analyses:**
- days 2 and 3;
- excluding days that follow an event-start day. While an event is in progress, "occurrence" is ambiguous, because the list gives only start times.

## Hypotheses (day 1, cycle 25 unless stated)
- **H_S3-1 (main):** SWPC beats climatology: BSS_clim > 0. *Clearly supported* if the 95% interval lies above 0; *not supported* if the point estimate is ≤ 0.
- **H_S3-2:** SWPC beats persistence: BSS_pers > 0 (same rules).
- **H_S3-3:** skill has not degraded since cycle 24: BSS_clim(cycle 25) − BSS_clim(cycle 24) ≥ −0.05.
  - Reported with both intervals.
  - *Not supported* if the difference is below −0.05.
  - *Inconclusive* if either interval is wider than 0.4.
- **H_S3-4 (calibration in the large):** SWPC over-forecasts. The mean day-1 probability exceeds the observed event-day frequency.

**Predictions (stated now):**
- H_S3-1 supported, though perhaps not clearly, because events are rare (a few dozen in cycle 25).
- H_S3-2 supported.
- H_S3-3 supported.
- H_S3-4 supported, since SWPC's 1% floor and elevated probabilities after active regions appear should lift the mean.

## Known limitations (to be repeated in the results)
- **Onset-only definition:** events are defined by start time only, while SWPC may intend "an event in progress during the day" as the event. The secondary analysis that drops days after an onset addresses part of this.
- **Base-rate drift:** the climatology changes between cycles.
- **Small samples:** event days are rare, so skill scores have wide intervals.
- **Archive reliability:** SWPC's archive may have gaps or format changes, which are reported.
- **No scientific novelty claim beyond the scoring.** This is a verification of an operational product for a new cycle.
