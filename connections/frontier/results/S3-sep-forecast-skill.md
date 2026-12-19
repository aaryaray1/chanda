# S3 results · NOAA SWPC day-1 proton-event probability forecasts in solar cycles 24 and 25

**Status:**
- **Pre-registered:** `../prereg/S3-sep-forecast-skill.md` (commit `c147187`, 19 December 2026 11:22), before any archive download.
- **Run:** 19 December 2026.
- **Code:** `../analysis/s3_sep.py` (registered; its event-list parser was extended for the real year-block layout, a format-only change) and `../analysis/s3_posthoc.py` (post hoc).
- **Outputs:** `S3-sep-forecast-skill.json` and `S3-posthoc.json`.
- **Data** (copies in `../data/s3/`):
  - SWPC RSGA archives 2008–2025: 6,556 daily forecasts with "Proton" probabilities, 362–366 per year;
  - NOAA's "Solar Proton Events Affecting the Earth Environment" list (281 onset days, 1976 – 12 November 2025).
- **Not yet refereed.**

## Headline
- **Over-forecasting, not lack of discrimination.** In solar cycle 25 (January 2020 – October 2025), NOAA's day-1 proton-event probabilities separate risky days from quiet ones well: ROC area 0.87 for days with an event in progress and 0.72 for new event onsets. But they are much too high. The mean day-1 probability was 3.8× the observed frequency of event-in-progress days and 8× the frequency of new onsets on quiet days.
- **So their Brier skill against climatology is negative** under every event definition tried here. The over-forecasting is worse than in cycle 24.
- **What recalibration does:** a logistic recalibration fitted only on cycle 24 and applied unchanged to cycle 25 removes the negative skill. It brings Brier skill to about zero (+0.04 [−0.31, +0.22] for in-progress days; −0.02 [−0.10, +0.03] for new onsets). It does not make the forecasts clearly skilful.
- **For crews:** read SWPC's probabilities as a ranking of risk, not as calibrated odds. New-onset odds should be divided down several-fold.
- **The registered (onset-day) analysis** gives strongly negative skill. The main reason is a definition mismatch I flagged in advance: SWPC issues high probabilities while an event is already under way.

## Registered results (day 1; event day = a day on which an event *starts*)
| | Cycle 24 (2009–2019) | Cycle 25 (2020 – October 2025) |
|---|---|---|
| Days scored / event days | 4,006 / 35 | 2,124 / 20 |
| Mean forecast probability / event-day frequency | 0.044 / 0.009 | 0.076 / 0.009 |
| Climatology used (previous cycle's frequency) | 0.0205 (cycle 23) | 0.0087 (cycle 24) |
| BSS against climatology [95%, 27-day blocks] | −2.20 [−2.99, −1.59] | −2.77 [−4.88, −1.73] |
| BSS against persistence | −0.61 [−1.02, −0.32] | −0.87 [−1.91, −0.36] |
| ROC area | 0.69 | 0.75 |

**Verdicts** (prediction in brackets):
- **H_S3-1 (beats climatology):** **not supported** (predicted supported).
- **H_S3-2 (beats persistence):** **not supported** (predicted supported).
- **H_S3-3 (no degradation, Δ ≥ −0.05):** **not supported.** Δ = −0.57, cycle 25 worse (predicted supported).
- **H_S3-4 (over-forecasting):** **supported**: mean probability 0.076 against 0.009 (predicted supported).

**Secondary analyses:** dropping the day after each onset, and days 2–3 (in `S3-sep-forecast-skill.json`), stay negative against climatology. Against persistence, days 2–3 are near zero to slightly positive.

**Why the registered definition misleads:** the reliability table shows it.
- In cycle 24, 79 forecasts had probability ≥ 0.65 (mean 0.93), and not one of those days had a new onset.
- These are forecasts issued *during* events, when SWPC is plainly forecasting "an event will be in progress".
- The onset-only list gives start and maximum times but no end times, so the registered definition counts all of them as false alarms.
- This was listed as a known limitation in the registration. My predictions did not anticipate how large its effect would be.

## Post-hoc analyses (labelled; not registered)
**Two event definitions closer to the product** (`S3-posthoc.json`):
- **(a) "In progress" proxy:** a day counts as an event day from the onset to the day after the maximum. The list has no end times, so this undercounts long events.
- **(b) "New onsets on quiet days":** an onset counts as an event, scored only on days with no event in progress (onset to maximum + 2 days) on the issue day or the target day.

| Day 1 | (a), cycle 24 | (a), cycle 25 | (b), cycle 24 | (b), cycle 25 |
|---|---|---|---|---|
| Event days / days | 93 / 4,006 | 42 / 2,124 | 34 / 3,878 | 17 / 2,064 |
| Mean probability / event frequency | 0.044 / 0.023 | 0.076 / 0.020 | 0.028 / 0.009 | 0.065 / 0.008 |
| BSS against climatology | +0.12 [−0.14, +0.31] | −0.52 [−1.54, −0.03] | −0.62 [−1.30, −0.21] | −2.18 [−4.47, −1.11] |
| BSS against persistence | −0.18 [−0.53, +0.05] | −0.74 [−1.96, −0.19] | −0.63 | −1.98 |
| ROC area | 0.85 | 0.87 | 0.70 | 0.72 |

- **Days 2 and 3** under (a) beat persistence: cycle 24 +0.24 and +0.38; cycle 25 +0.23 and +0.35. Persistence decays fast.
- **Recalibration, out of sample:** logistic regression of outcome on logit(p), fitted on cycle 24 and applied to cycle 25.

  | Definition | Coefficients | Mean probability | BSS against climatology |
  |---|---|---|---|
  | (a) | −1.95 + 0.62·logit p | 0.076 → 0.034 (frequency 0.020) | −0.52 → **+0.04 [−0.31, +0.22]** |
  | (b) | −3.15 + 0.40·logit p | 0.065 → 0.014 (frequency 0.008) | −2.18 → **−0.02 [−0.10, +0.03]** |

  Slopes below 1 mean the forecasts are over-confident as well as biased high.
- **Why cycle 25 is worse than cycle 24:**
  - Forecasters issued more elevated probabilities: 664 days in the 0.05–0.15 bin, against 343 in a cycle twice as long.
  - That did not produce more onsets per day: the frequency was 0.009 in both cycles.
  - One explanation (*speculative*): cycle 25 had many large flaring regions, while most produced no ≥10 MeV event at Earth (magnetic connection, CME speed).

## How this compares with Bain et al. (2021)
- **Their cycle-24 result:** a day-1 Brier skill of 0.25 over persistence. I know this only from a search-result summary of their key points; their full text was not accessible (HTTP 403).
- **Our nearest analysis, (a) for cycle 24,** gives −0.18 against persistence and +0.12 against climatology.
- **The difference most likely comes from definitions:**
  - their event-in-progress days use the full flux record, ours a maximum + 1 day proxy;
  - their persistence forecast is probably defined differently from ours;
  - their period is 1996–2019, ours 2009–2019.
- So our cycle-24 numbers are not a replication of theirs. The cycle-24/cycle-25 contrast within our own consistent definitions is the robust part.

## Limitations
- **Event definitions are proxies:** NOAA's list lacks end times, so neither definition reproduces SWPC's own verification definition.
- **Event-list completeness:** the list has 22 onset days in 2020 – October 2025 (20 of them on days with a forecast), and has not been checked against GOES flux data.
- **Small samples:** 17–42 event days in cycle 25 give wide intervals.
- **Bootstrap:** 27-day blocks assume one-rotation dependence.
- **Archive:** a few missing reports (0–4 per year).

## Next
- Repeat with a GOES ≥10 MeV flux series, defining event days by whether the flux reaches ≥10 pfu during the day. This is the definition that most likely matches SWPC's verification.
- Ask the referee whether any SWPC or academic cycle-25 verification exists. A web search on 19 December 2026 found none.
- For the roadmap: crew storm-shelter rules should rest on real-time particle measurements and calibrated warnings, not on raw day-ahead probabilities.

## Sources
- Bain et al. (2021). "A Summary of National Oceanic and Atmospheric Administration Space Weather Prediction Center Proton Event Forecast Performance and Skill". *Space Weather* 19, e2020SW002670. [doi:10.1029/2020SW002670](https://doi.org/10.1029/2020SW002670)
- Whitman et al. (2023). "Review of Solar Energetic Particle Prediction Models". *Adv. Space Res.* 72, 5161. [doi:10.1016/j.asr.2022.08.006](https://doi.org/10.1016/j.asr.2022.08.006)
- **Data:** NOAA SWPC, RSGA archives (`ftp://ftp.swpc.noaa.gov/pub/warehouse/`), and "Solar Proton Events Affecting the Earth Environment" (`pub/indices/SPE.txt`), both fetched 19 December 2026.
