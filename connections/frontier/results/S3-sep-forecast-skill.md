# S3 results · NOAA SWPC day-1 proton-event probability forecasts, solar cycles 24 and 25

**Status:**
- **Pre-registered:** `../prereg/S3-sep-forecast-skill.md` (commit `c147187`, 19 December 2026 11:22), before any archive download.
- **Run:** 19 December 2026. **Refereed:** same day, verdict "major revision". **Revised:** same day; changes listed at the end.
- **Code:**
  - `../analysis/s3_sep.py` (registered; its event-list parser was extended for the real year-block layout, which the referee confirmed is format-only);
  - `../analysis/s3_posthoc.py` (first post hoc, superseded);
  - `../analysis/s3_posthoc2.py` (post hoc on the corrected event record).
- **Outputs:** `S3-sep-forecast-skill.json`, `S3-posthoc.json` (superseded) and `S3-posthoc2.json`.
- **Data** (copies in `../data/s3/`): SWPC RSGA archives 2008–2025 (6,556 daily forecasts), and NOAA's list "Solar Proton Events Affecting the Earth Environment".

## Headline
- **The registered analysis used a defective event record.** NOAA's downloaded list is badly incomplete from 2014 onward.
  - SWPC's own daily reports record a ≥10 MeV peak of ≥10 pfu on many days the list misses: 39 episodes in 2020–2025 against 23 list onsets.
  - Examples: 2021-10-28 (GLE 73), 2024-03-23 (955 pfu), 2024-06-08 (1,028 pfu), 2025-06-01 (666 pfu).
  - NASA's mirror of the list has six 2014–2017 events the file lacks, including 2017-09-10 at 1,490 pfu.
  - The file's header still says "January 1976 – March 2011".
- **On the corrected record** (event days taken from SWPC's daily summaries, 2013–2025, post hoc):
  - **Event in progress:** SWPC's day-1 forecasts are clearly skilful. Brier skill against climatology is +0.44 [0.30, 0.54] in cycle 25 (2020–2025) and +0.52 [0.26, 0.66] in 2013–2019. Against persistence it is +0.32 in both periods. ROC area is 0.90–0.94.
  - **Calibration:** the forecasts are biased high by about 1.7–1.8×, about the same in both cycles. Cycle 25 is not worse.
  - **Comparison:** consistent with Bain et al.'s cycle-24 key point of 0.25 against persistence.
- **New events starting after a quiet day are the weak point.**
  - Day-1 forecasts discriminate (ROC area 0.79–0.81) but are about 3× too high. Their Brier skill is about zero (cycle 25: −0.05 [−0.24, +0.09]).
  - A logistic recalibration fitted only on 2013–2019 and applied unchanged to cycle 25 gives **modest real skill: +0.09 [0.03, 0.15]**.
  - It also lifts the in-progress skill from 0.44 to 0.49 [0.38, 0.59].
- **For crews:** SWPC's probabilities track an ongoing event well. The odds of a *new* event tomorrow are about three times too high, and a simple recalibration fixes that out of sample.
- **Earlier claims withdrawn:** this note first claimed negative skill under every definition, 4–8× over-forecasting and worse performance in cycle 25. Those came from the incomplete list and are withdrawn.

## Follow-up: S3c on GOES proton flux (pre-registered, 20 December 2026, refereed; see `S3c-sep-forecast-goes.md`)
- **Registered:**
  - the report-text proxy agrees with GOES-derived event days (κ = 0.86, 2013–2019);
  - the in-progress skill holds in the newly scored 2010–2012 (+0.56 [0.35, 0.70]).
  - On the registered GOES-15 east–west mean, 2013–2019 gives +0.39 [−0.04, 0.56]. That series reads a median 1.6–1.8× below SWPC's peaks and misses 15 of 63 event days.
- **Post hoc:**
  - SWPC's quoted peaks match the GOES-13 east-facing maxima to within 1 pfu, and GOES-15 west during the May 2013 GOES-13 outage. So the event days below are SWPC's own sensor readings, shifted to the 21Z–21Z window.
  - On that sensor 2013–2019 gives +0.48 [0.19, 0.61]. This restates the proxy result rather than replicating it independently.
- **Onset over-forecasting was much weaker in 2010–2012** (0.92× [0.62, 1.58] post hoc; 1.44× [0.94, 2.64] registered) than in 2013–2019 (3.6–4.6×). Year by year the excess is concentrated in 2014–2016.
- **Recalibration:** there is no clear evidence that the 2013–2019 recalibration below carries back to 2010–2012. Its forward success depended on the bias staying stable.

## Follow-up: S3d on 2026 (pre-registered, out of sample; see `S3d-sep-2026-recalibration.md`)
- **Onsets:** in 2026 (4 onsets, 9 event days) onsets were over-forecast 4.4× [2.2, 17.7], consistent with earlier periods.
- **Recalibration:** the 2020–2025 refit lifts the onset BSS by +0.56 [0.18, 2.38].
  - The older 2013–2019 fit below does slightly but clearly better (R2 − R1 = −0.037 [−0.18, −0.01]), because it deflates every probability more. Neither reaches climatology: SWPC's onset probabilities did not discriminate in 2026 (ROC area 0.51).
- **In progress:** raw skill +0.11 [−1.08, +0.41], a sign that two boundary days decide (−0.11 without them); recalibrated about +0.32. Refereed and revised.

## Registered results (day 1; event day = a list onset)
| | Cycle 24 (2009–2019) | Cycle 25 (2020 – October 2025) |
|---|---|---|
| Days scored / list-onset days | 4,006 / 35 | 2,124 / 20 |
| BSS against previous-cycle climatology | −2.20 [−2.99, −1.59] | −2.77 [−4.88, −1.73] |
| BSS against persistence | −0.61 | −0.87 |
| Mean probability / onset frequency | 0.044 / 0.009 | 0.076 / 0.009 |

**Verdicts under the registered rules** (prediction in brackets):
- **H_S3-1:** not supported (predicted supported).
- **H_S3-2:** not supported (predicted supported).
- **H_S3-3:** **inconclusive.** Both intervals are wider than the registered 0.4 (widths 1.40 and 3.15), and that clause takes precedence. The first draft said "not supported".
- **H_S3-4 (over-forecasting):** supported (predicted supported).

**These verdicts do not measure SWPC's skill**, for two reasons:
- **The registered event source is defective:** from 2014 the list misses about half the episodes.
- **The definition does not fit the product:** an onset-only event cannot score forecasts issued during ongoing events. I flagged that as a limitation in advance, but not its size.

## Post-hoc rescoring on SWPC's own daily summaries (`S3-posthoc2.json`)
- **Event record:** each RSGA report's section IIA gives the ≥10 MeV proton peak of the previous 24 hours ("Protons greater than 10 MeV … reached a peak level of X pfu"). An event day is X ≥ 10 pfu. This wording exists from 2013 onward.
- **Day-ahead only:** 38 reports issued after 00 UT of their own day 1 (late reports during events) are excluded.
- **Window mismatch:** summaries cover 21Z–21Z, three hours off the forecast's UT day.
- **Climatology:** 2020–2025 uses the 2013–2019 frequency. 2013–2019 uses its own in-sample frequency, which favours the baseline.
- **Episodes:** 22 in 2013–2019 and 39 in 2020–2025.

| Day 1 | 2013–2019 | 2020–2025 (cycle 25) |
|---|---|---|
| **(a) Event in progress:** event days / days | 60 / 2,523 | 96 / 2,167 |
| Mean probability / frequency (ratio) | 0.044 / 0.024 (1.8×) | 0.077 / 0.044 (1.7×) |
| BSS against climatology | **+0.52 [0.26, 0.66]** | **+0.44 [0.30, 0.54]** |
| BSS against persistence | +0.32 | +0.32 |
| ROC area | 0.94 | 0.90 |
| **(b) New onset after a quiet day:** events / days | 20 / 2,462 | 38 / 2,071 |
| Mean probability / frequency (ratio) | 0.028 / 0.008 (3.4×) | 0.051 / 0.018 (2.8×) |
| BSS against climatology | −0.16 [−0.61, +0.12] | −0.05 [−0.24, +0.09] |
| ROC area | 0.81 | 0.79 |

- **Days 2 and 3** (definition (a)) are skilful against persistence: +0.33/+0.35 in 2013–2019 and +0.38/+0.41 in 2020–2025. Their skill against climatology fades to about zero by day 3 (+0.13 and +0.04).
- **Under (b)** persistence is identically zero (the issue day is quiet), so the "persistence" score there is against never forecasting an event.
- **Recalibration, out of sample** (logistic on logit p, fitted on 2013–2019, applied to 2020–2025):

  | Definition | Coefficients | BSS against climatology | Mean probability (frequency) |
  |---|---|---|---|
  | (a) | −1.00 + 1.11·logit p | 0.44 → **0.49 [0.38, 0.59]** | 0.077 → 0.041 (0.044) |
  | (b) | −1.64 + 0.91·logit p | −0.05 → **+0.09 [0.03, 0.15]** | 0.051 → 0.014 (0.018) |

## Comparison with Bain et al. (2021)
- Their cycle-24 key point is a day-1 Brier skill of 0.25 against persistence. I know it only from a search-result summary of their key points; the abstract lacks the number and the full text returned 403.
- On SWPC's own reported fluxes our values are +0.32 (2013–2019) and +0.32 (cycle 25).
- **Consistent, once the event record is corrected.**
- A related result: SWPC's *flare* forecasts were found poorly calibrated and not better than simple baselines (Camporeale & Berger 2025). Our proton result is more favourable for in-progress events and similar for new onsets.

## Limitations
- **The event record is a proxy.** Single daily peaks from report text are not SWPC's three-consecutive-point event criterion, and the 21Z–21Z windows misalign by three hours. The referee notes that any extraction error would *undercount* events and so make SWPC look worse, which means the sign of the correction is robust. The 1,028 pfu value on 2024-06-08 still needs a GOES check.
- **2009–2012 is not rescored:** the summaries use other wording there.
- **The cycle-24 comparison** covers 2013–2019, the decline from maximum, not the whole cycle.
- **Block bootstrap:** 27-day blocks.
- **The cleanest repeat,** event days from GOES ≥10 MeV flux, is done for 2010–2019 in S3c (NCEI serves GOES-13/15 as CSV). Cycle 25 (GOES-16/18) needs netCDF reading, which is not available here.

## Referee round (19 December 2026) and what changed
- **Critical:** the list is incomplete after 2013. The post-hoc headline, the "for crews" advice and the recalibration were all redone on SWPC's own daily summaries, and the registered section now says the event source was defective.
- **H_S3-3:** corrected to "inconclusive" by the rule's precedence.
- **Bain comparison:** now "consistent once corrected".
- **Minor fixes:**
  - late (non-day-ahead) reports excluded;
  - the onset count corrected (20 list onsets in the cycle-25 window, all with forecasts);
  - persistence under (b) labelled as a never-forecast;
  - the overstated "days 2–3 slightly positive" wording removed;
  - a list typo (a maximum dated before its start) clamped;
  - Camporeale & Berger 2025 added.

## Sources
- Bain et al. (2021). "A Summary of National Oceanic and Atmospheric Administration Space Weather Prediction Center Proton Event Forecast Performance and Skill". *Space Weather* 19, e2020SW002670. [doi:10.1029/2020SW002670](https://doi.org/10.1029/2020SW002670)
- Whitman et al. (2023). "Review of Solar Energetic Particle Prediction Models". *Adv. Space Res.* 72, 5161. [doi:10.1016/j.asr.2022.08.006](https://doi.org/10.1016/j.asr.2022.08.006)
- Camporeale & Berger (2025). "Verification of the NOAA Space Weather Prediction Center Solar Flare Forecast (1998–2024)". *Space Weather* 23, e2025SW004546. [doi:10.1029/2025SW004546](https://doi.org/10.1029/2025SW004546)
- **Data:** NOAA SWPC RSGA archives (`ftp://ftp.swpc.noaa.gov/pub/warehouse/`) and `pub/indices/SPE.txt`, fetched 19 December 2026. NASA's mirror of the event list is at umbra.nascom.nasa.gov/SEP (to 2017).
