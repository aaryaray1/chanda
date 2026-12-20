# S3c results · NOAA SWPC proton-event probabilities scored against GOES proton flux, May 2010 – December 2019

**Status:**
- **Pre-registered:** `../prereg/S3c-sep-forecast-goes.md` (commit `9ad8712`, 20 December 2026 02:01), before the GOES download.
- **Run:** 20 December 2026.
- **Code:**
  - `../analysis/s3c_goes.py` (registered). After the run started, the download loop gained a back-off for HTTP 429 rate limits; this changes no values.
  - `../analysis/s3c_posthoc.py` (post hoc, labelled).
- **Outputs:** `S3c-sep-forecast-goes.json` and `S3c-posthoc.json`.
- **Data:**
  - NCEI GOES-13 and GOES-15 EPEAD corrected integral proton flux (`*_epead_cpflux_5m_*.csv`), 200 monthly files;
  - daily summaries kept in `../data/s3/goes-p10-daily.csv`;
  - SWPC RSGA forecasts as in S3.
- **Coverage:** 976 days in 2010–2012 (726 from GOES-15) and 2,548 in 2013–2019 (2,543 from GOES-15).

## Headline
- **SWPC's day-1 probabilities are clearly skilful for events in progress in the newly scored period.**
  - May 2010 – 2012: Brier skill against climatology +0.56 [0.35, 0.70], ROC area 0.91.
  - The same holds on every detector choice tried (+0.51 to +0.57).
- **In 2013–2019 the registered score is weaker: +0.39 [−0.04, 0.56], not clearly positive.** The reason is the reference sensor, not the forecasts:
  - SWPC's quoted daily peaks are exactly the GOES-13 *east-facing* 5-minute maxima (post hoc: κ = 1.00, 63 of 63 event days).
  - My registered series, the GOES-15 east–west mean, reads 1.6–3.1× lower (median 2.0×) on the days that matter. It misses 15 of SWPC's 63 event days and adds none.
  - Scored on SWPC's operational sensor (post hoc), 2013–2019 gives +0.48 [0.19, 0.61], in line with S3's report-text proxy (+0.52).
  - **Lesson:** near threshold, "an event" depends on the detector, by enough to move a verification score across zero.
- **The over-forecasting of new onsets starts in 2013.**
  - In 2010–2012, onset forecasts were about calibrated:
    - 0.92× on SWPC's sensor (post hoc);
    - 1.44× on the registered series, just missing the registered 1.5× threshold, so H_S3c-3 fails.
  - In 2013–2019 they were 3.6–4.6× too high, and in cycle 25 about 2.8× (S3).
  - **Consequence:** S3's recalibration, fitted on 2013–2019, does not carry back to 2010–2012.
    - On the registered series it helps a little but not clearly: +0.06 [−0.05, +0.26].
    - On SWPC's sensor it hurts slightly: −0.04 [−0.10, +0.05].
  - A recalibration is only as good as the stability of the bias it corrects. The bias was stable from 2013–2019 into 2020–2025, which is why S3's forward test worked.
- **S3's report-text proxy is validated:** its event days are SWPC's own sensor readings (with the 21Z–21Z window offset). That supports S3's cycle-25 numbers, provided SWPC kept the same reporting practice after moving to GOES-16/18, which this test cannot check.

## Registered results (day 1; GOES-15 first, east–west mean, three-point criterion)
| Day 1 | 1 May 2010 – 2012 | 2013–2019 |
|---|---|---|
| **(a) Event in progress:** event days / days | 49 / 964 | 48 / 2,523 |
| Mean probability / frequency (ratio) | 0.059 / 0.051 (1.16×) | 0.044 / 0.019 (2.31×) |
| BSS against climatology (in sample) | **+0.555 [0.35, 0.70]** | **+0.389 [−0.04, 0.56]** |
| BSS against persistence | +0.33 [0.21, 0.41] | +0.10 [−0.40, 0.31] |
| ROC area | 0.91 | 0.92 |
| **(b) New onset after a quiet day:** events / days | 16 / 916 | 16 / 2,475 |
| Mean probability / frequency (ratio) | 0.025 / 0.017 (1.44×) | 0.030 / 0.0065 (4.62×) |
| BSS against climatology | −0.004 [−0.21, +0.10] | −0.53 [−1.53, −0.11] |
| ROC area | 0.73 | 0.77 |

**Verdicts** (prediction in brackets):
- **H_S3c-1** (2013–2019, (a), BSS > 0): **supported, not clearly** (predicted clearly).
- **H_S3c-2** (2010–2012, (a)): **clearly supported** (predicted clearly).
- **H_S3c-3** (onset over-forecast > 1.5× in both periods): **not supported**, since 2010–2012 gives 1.44× (predicted supported).
- **H_S3c-4** (no clear raw onset skill in either period): **supported** (predicted supported). In 2013–2019 the onset skill is clearly *negative*.
- **H_S3c-5** (frozen recalibration improves 2010–2012 onsets): **supported, not clearly**: +0.058 [−0.046, +0.258]. The recalibrated BSS is +0.054 [−0.017, +0.160] (predicted "supported, probably not clearly").
- **H_S3c-6** (κ ≥ 0.8 between proxy and GOES, 2013–2019): **supported**: κ = 0.862 [0.743, 0.929]. Table: 48 both, 15 proxy only, 0 GOES only, 2,474 neither.

**Secondary results (registered):**
- **Days 2 and 3, (a), BSS against climatology:**
  - 2010–2012: +0.28 [0.05, 0.49] and +0.14 [0.00, 0.27];
  - 2013–2019: +0.16 [−0.20, 0.32] and +0.07 [−0.25, 0.20];
  - against persistence: +0.27 to +0.39 in both periods.
- **Refitted recalibration** (fitted on GOES 2013–2019, applied to 2010–2012): (a) +0.51, (b) +0.06 [−0.00, +0.20].
- **Sensitivity of day-1 BSS against climatology,** shown as (a) 2010–12 / (a) 2013–19 / (b) 2010–12 / (b) 2013–19:

  | Variant | (a) 2010–12 | (a) 2013–19 | (b) 2010–12 | (b) 2013–19 |
  |---|---|---|---|---|
  | GOES-13 first | +0.56 | +0.43 | +0.06 | −0.32 |
  | East only | +0.57 | +0.35 | +0.20 | −0.64 |
  | West only | +0.51 | +0.33 | +0.01 | −0.59 |
  | Raw 5-minute maximum | +0.55 | +0.39 | +0.06 | −0.47 |

  - The in-progress skill is positive under every variant.
  - The onset scores swing with the detector because there are only 15–21 onsets.

## Post hoc (labelled): which sensor SWPC reports, and the scores on it (`S3c-posthoc.json`)
- **Diagnosis:**
  - On the 15 days the registered series missed, GOES-13's east-facing maximum is always at or just above SWPC's quoted peak, by 0.0–0.9 pfu. That is consistent with SWPC quoting whole numbers rounded down. Examples: 12.0 against 12.3, 21.0 against 21.5, 22.0 against 22.4.
  - On the same days the registered series' three-point level was 4.8–9.0 pfu, 1.6–3.1× below SWPC's peak. GOES-13 west and either GOES-15 detector alone also read lower.
- **Agreement with SWPC's reports (2013–2019, 21Z windows):**

  | Series | κ | Proxy only | GOES only |
  |---|---|---|---|
  | GOES-13 east, maximum | **1.000** | 0 | 0 |
  | GOES-13 east, three-point | 0.975 | 3 | 0 |
  | GOES-13 first, mean | 0.921 | 9 | 0 |
  | GOES-15 east or west (registered family) | 0.84–0.86 | 15–17 | 0 |

- **Choice of series:** the variant was chosen because it reproduces SWPC's own readings, before looking at its forecast scores. It is still a post-hoc choice.
- **Scores on GOES-13 east first (three-point criterion):**

  | Day 1 | 1 May 2010 – 2012 | 2013–2019 |
  |---|---|---|
  | (a) event days, ratio, BSS against climatology | 60, 0.95×, **+0.56 [0.38, 0.69]** | 58, 1.91×, **+0.48 [0.19, 0.61]** |
  | (a) BSS against persistence, ROC area | +0.41, 0.90 | +0.22, 0.92 |
  | (b) onsets, ratio, BSS against climatology | 21, **0.92×**, +0.06 [−0.05, +0.13] | 19, **3.60×**, −0.30 [−0.92, +0.02] |
  | Frozen recalibration on (b), 2010–2012 | +0.06 → +0.02; difference −0.04 [−0.10, +0.05] | |

- **Days 2 and 3, (a):** 2010–2012 +0.27 [0.09, 0.44] and +0.13 [0.02, 0.24]; 2013–2019 +0.20 [−0.10, 0.36] and +0.13 [−0.14, 0.27].

## What this changes in S3
- **Confirmed:**
  - The cycle-25 in-progress skill (+0.44) rests on event days that are SWPC's own sensor readings.
  - The same skill holds in 2010–2012 (+0.56) and 2013–2019 (+0.48 on that sensor).
- **Qualified:**
  - The onset over-forecasting is not a fixed property of the product. It was absent in 2010–2012 (0.9–1.4×) and present from 2013 (2.8–4.6×).
  - The recalibration recipe therefore needs re-fitting whenever the bias shifts. A rolling refit would be the operational form; that is untested here.
- **Not explained:** why the bias changed around 2013. Candidates, none tested:
  - forecaster practice;
  - the change from the rising to the declining phase of cycle 24;
  - the drop in event rate (in-progress frequency 0.062 against 0.023 on SWPC's sensor).

## Limitations
- **2010–2012 is short:** 16–21 onsets.
- **Satellite switches:** 2010 uses GOES-13 only; 2018–2019 use GOES-15 only, with GOES-13 retired.
- **Corrected fluxes:** NCEI's archival "corrected" fluxes are not the real-time values SWPC saw. The exact match of SWPC's peaks to GOES-13 east maxima suggests the difference is small for this channel.
- **Cycle 25** (GOES-16/18) remains out of reach without a netCDF reader.
- **Not blind:** the 2013–2019 replication was not blind (S3's proxy results were known). The 2010–2012 scores were blind to me under these definitions.

## Sources
- Bain et al. (2021). "A Summary of National Oceanic and Atmospheric Administration Space Weather Prediction Center Proton Event Forecast Performance and Skill". *Space Weather* 19, e2020SW002670. [doi:10.1029/2020SW002670](https://doi.org/10.1029/2020SW002670)
- **Data:**
  - NOAA NCEI GOES Space Environment Monitor archive, `https://www.ncei.noaa.gov/data/goes-space-environment-monitor/access/avg/` (GOES-13 and GOES-15 `epead_cpflux_5m`), fetched 20 December 2026;
  - NOAA SWPC RSGA archives as in S3.
