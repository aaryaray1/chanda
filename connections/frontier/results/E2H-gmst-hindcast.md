# E2-H · Hindcast of the E2 temperature model, 2000–2025: results

**Registered:** `prereg/E2H-gmst-hindcast.md` (`40e347f`, 6 Dec 2026), before the model was run on any past year and before any past Met Office forecast was read. **Run:** 6 Dec 2026. Code `analysis/e2_hindcast.py`; Met Office transcription `data/e/metoffice-annual-forecasts.csv` (every row carries its source); outputs `results/E2H-hindcast.json` (registered), `results/E2H-hindcast-assumed-sd.json` and `results/E2H-posthoc.json` (post hoc, `analysis/e2h_posthoc.py`). Refereed 6 Dec 2026 (minor revision); all points applied.

## Headline
- **Registered main test (H_E2H-1): inconclusive.** The Met Office published both a forecast range and an annual outcome for only 4 target years (2021, 2023–2025), short of the 10 the registration requires. In those 4 years the Met Office had the lower CRPS every time (mean ΔCRPS +0.017 °C). One of the four, 2025, is itself a deviation (below); without it, n = 3, with the same direction.
- **Registered secondary tests: both supported, as predicted.** E2 beats persistence and beats the same model without its ENSO term (below). Its 95% intervals held in 25 of 26 years.
- **Post hoc, labelled:** on central values over 25 years, E2 and the Met Office are **tied**: mean absolute error 0.059 °C against 0.061 °C, both biased cold by about 0.03 °C, with errors correlated at 0.74. The tie survives refitting only on data the forecaster would have had (0.061 against 0.061 °C). E2's hindsight advantages (below) mean this is not evidence that it is as good *prospectively*; its forecast years decide that.

## Registered results (rolling origin: fitted on 1970…Y−1, forecasting Y)
| Comparison (2000–2025 unless stated) | n | Mean CRPS, E2 | Mean CRPS, comparator | ΔCRPS (95% bootstrap) | E2 wins | Verdict |
|---|---|---|---|---|---|---|
| H_E2H-2: vs persistence | 26 | 0.042 | 0.064 | −0.022 (−0.032, −0.011) | 20 | **supported** |
| H_E2H-3: vs trend only (no ENSO term) | 26 | 0.042 | 0.060 | −0.018 (−0.034, −0.003) | 20 | **supported** |
| H_E2H-1: vs Met Office, own-target frame | 4 (2021, 2023–25) | 0.092 | 0.075 | +0.017 (a bootstrap with n = 4 is not informative) | 0 | **inconclusive** (n < 10) |
| Secondary: vs Met Office, both on HadCRUT5 | 5 (2021–25) | 0.078 | 0.077 | +0.001 (−0.015, +0.014) | 1 | reported only |

- **Calibration:** E2's 95% interval covered 25 of 26 years (96%), which counts as calibrated. Its PIT values have mean 0.60, with quartile counts 2/8/8/8: few forecasts were too warm, consistent with the cold bias below. The trend-only model covered 88%. The Met Office's 95% intervals (built from its ranges read as 90%) covered 3 of 4 years in its own frame and 4 of 5 on HadCRUT5.
- **The one big miss is shared.** For 2023, E2 forecast 1.195 °C and the Met Office 1.20 °C; HadCRUT5 recorded 1.48 °C and the Met Office's series 1.45 °C. For E2 that is a 4.0σ miss, the only year outside its 95% interval. The causes of 2023's excess warmth are still debated, and neither method saw it coming.

## Post-hoc comparisons (not registered; added because ranges for 2000–2020 could not be found)
The Met Office table of its past forecasts (Table 1 of its 20 Dec 2022 release) gives central values and its own observed values for 2000–2021, all relative to 1850–1900. It gives no ranges.

**What the table's "observed" column is (corrected after review):** a later combined series, not the real-time verification target.
- Over 2000–2010 the table's forecast-minus-observed bias is +0.005 °C (RMSE 0.067 °C). Folland et al. (2013) report a significant warm bias of 0.06 °C against the contemporary HadCRUT3.
- The 2000 row agrees (forecast 0.41 °C and outcome 0.29 °C in HadCRUT3, error −0.12 °C; the table has −0.13 °C). That is probably because 2000 predates the Arctic coverage gap that Folland et al. date from about 2004. One matching row does not show that the table keeps the original errors.
- So for 2000–2020 the "own frame" compares the issued forecasts with *modern* data. That is fair to the Met Office in the sense that matters here: both forecasters are judged against modern estimates of the truth.

| Post-hoc comparison | n | E2 | Met Office | Difference (95% bootstrap) | E2 wins |
|---|---|---|---|---|---|
| Mean absolute error, own-target frame | 25 | 0.059 °C | 0.061 °C | −0.002 (−0.018, +0.014) | 15 |
| Mean absolute error, both on HadCRUT5 | 25 | 0.059 °C | 0.076 °C | −0.017 (−0.035, +0.002) | 15 |
| CRPS, own frame, Met Office σ assumed 0.073 °C (its ±0.12 °C range of 2021–26, read as 90%) for 2000–2020 | 25 | 0.0431 | 0.0428 | +0.0002 (−0.009, +0.009) | 15 |

- **Bias and RMSE (own frame, 25 years):** E2 +0.035 °C bias, RMSE 0.081 °C; Met Office +0.031 °C, RMSE 0.079 °C. Both under-forecast. Without 2023: +0.024 and +0.022 °C.
- **Shared errors:** the correlation of the two error series is 0.74 (0.55 without 2023). Averaging the two forecasts, scored on HadCRUT5 alone, gives a mean absolute error of 0.061 °C, no better than either. They miss the same years, so combining them gains nothing.
- **The HadCRUT5 frame adds a near-constant offset.** HadCRUT5 runs about 0.03 °C above the Met Office's combined series in every period (0.028 °C in 2000–03, 0.034 in 2004–12, 0.026 in 2013–20, 0.019 in 2021–25). That offset alone explains most of the Met Office's worse score in that frame. That frame is reported, not used.

## Why this is not yet a skill claim (E2's hindsight advantages)
- **Model form chosen with the whole record in view:** the quadratic trend, the August–October Niño3.4 lag and the volcanic exclusions were picked in 2026.
- **Modern data:** HadCRUT 5.2 and ERSSTv6 are reanalyses. The Met Office forecast in real time from earlier, noisier versions and from forcing estimates later revised.
- **Rolling refits use the complete year Y−1,** which neither the Met Office (issuing in December) nor the frozen E2 had. Refitting only through Y−2 (post hoc) leaves the result unchanged:
  - mean absolute error 0.061 °C, the same as the Met Office (14 wins of 25);
  - CRPS with the assumed Met Office σ 0.0465 against 0.0428 (interval −0.007 to +0.014);
  - the ENSO term still helps (−0.020; −0.038 to −0.004);
  - coverage 96%.

Under the registered consequence, E2 is described as a **transparent reference model**, not as a skilful competitor. The prospective years (2027 onward, starting with E2) are the real test.

## Deviations and data notes
1. **Ranges for 2000–2020 not found.** Neither the Met Office tables nor Folland et al. (2013) list per-year ranges; the paper says only that all 2000–2011 forecasts fell within the 95% limits of the observations. The post-hoc rows exist because of this. The code gained the post-hoc options after registration; the registered numbers were unchanged by the edit (same output before and after).
2. **2022 has no own-frame outcome.** The Met Office published only a January–October preliminary value (1.16 °C), so 2022 is excluded from the own-frame comparisons and enters only the HadCRUT5 frame.
3. **2023 and 2024 outcomes** come from Met Office prose (1.45 °C and 1.55 °C) without a named dataset; they match the WMO six-dataset values.
4. **2025's outcome** is the only value the Met Office published, 1.41 ± 0.09 °C from HadCRUT5, a different series from the combined target. **This breaks the registered rule** ("in the same dataset"), so 2025 should not count in the primary frame. Without it, n = 3, the Met Office is still better in all three years, and H_E2H-1 is still inconclusive. The HadCRUT5 file used here has 1.43 °C (later revision).
5. **Range levels** are never stated in the releases. They were read as 90% by the registered rule (flagged in each row).
6. **The plan's "leave-one-out"** was replaced, at registration, by the stricter rolling origin.

## What would make the hindcast leg decisive
Per-year Met Office ranges for 2000–2020, from the Folland et al. (2013) Supporting Information or the archived releases. With them, H_E2H-1 can be scored by the registered rule on about 24 years. This is queued.

## Sources
- Folland et al. (2013). "High predictive skill of global surface temperature a year ahead". *Geophys. Res. Lett.* 40, 761. [doi:10.1002/grl.50169](https://doi.org/10.1002/grl.50169)
- Met Office releases (forecasts, ranges, own observed values):
  - [2022 forecast, 21 Dec 2021](https://www.metoffice.gov.uk/about-us/news-and-media/media-centre/weather-and-climate-news/2021/2022-global-temperature-forecast)
  - [2023 forecast with Table 1, 20 Dec 2022](https://www.metoffice.gov.uk/about-us/news-and-media/media-centre/weather-and-climate-news/2022/2023-global-temperature-forecast)
  - [2024 forecast, 8 Dec 2023](https://www.metoffice.gov.uk/about-us/news-and-media/media-centre/weather-and-climate-news/2023/2024-first-chance-of-year-above-1.5-c-say-climate-scientists)
  - [2025 outlook, 12 Dec 2024](https://www.metoffice.gov.uk/about-us/news-and-media/media-centre/weather-and-climate-news/2024/2025-global-temperature-outlook)
  - [2025 review, 14 Jan 2026](https://www.metoffice.gov.uk/about-us/news-and-media/media-centre/weather-and-climate-news/2026/2025-continues-series-of-worlds-three-warmest-years)
  - [2026 outlook, 18 Dec 2025](https://www.metoffice.gov.uk/about-us/news-and-media/media-centre/weather-and-climate-news/2025/2026-outlook-likely-another-year-above-1.4c)
