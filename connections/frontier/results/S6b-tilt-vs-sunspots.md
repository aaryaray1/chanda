# S6b results · Sunspot trend against current-sheet tilt as predictors of monthly φ

**Status:**
- **Pre-registered:** `../prereg/S6b-tilt-vs-sunspots.md` (commit `6084066`, 19 December 2026 11:55), before downloading the tilts.
- **Run:** 19 December 2026. **Not yet refereed.**
- **Code:** `../analysis/s6b_tilt.py`. Its tilt parser regex was fixed for the real "CR nnnn yyyy:mm:dd hh" layout, a format-only change.
- **Output:** `S6b-tilt-vs-sunspots.json`.
- **Data:** WSO tilt angles, May 1976 – September 2025 (593 months; classic model `L_av`; the page was last updated October 2025); Oulu `Phi_Table_2017`; SILSO V2.

## Headline
- **Over 1989–2024 at 12 months:**
  - the sunspot-trend model clearly beats persistence: −9.1 [−20.0, −1.9];
  - the classic tilt-trend model does not clearly beat persistence: −5.8 [−19.9, +4.4];
  - the direct comparison favours sunspots, but not significantly: −3.3 [−11.7, +4.6].
- **"One significant, one not" is not itself a test.** Sunspots against tilt is not significant at any horizon, and at 24 months the two are level (+0.4). So S6b gives at most weak support to the idea that predictor choice explains Mishra & Tyagi's null result.
- **Their predictor set** (tilt plus IMF, solar-wind speed, aa and polarity) is also richer than the tilt-only model here.
- **Adding tilt to sunspots does not improve the forecast:** +5.3 [−8.8, +17.4], so it is not shown to be worse either.
- **Training span:** MS here is trained on tilt-era data only (from 1978), unlike S6's model, which is trained from 1951. For S6's own model over this period, see the S6 note.

## Registered results (issue months 1989-02 to 2024-11, n = 430; ΔCRPS in MV; 24-month block bootstrap)
| Horizon | Mean CRPS, MS / MT / MST / P | MS − MT | MST − MS | MT − P | MS − P |
|---|---|---|---|---|---|
| **12 months** | 51.8 / 55.1 / 57.1 / 60.9 | −3.3 [−11.7, +4.6] | +5.3 [−8.8, +17.4] | −5.8 [−19.9, +4.4] | −9.1 [−20.0, −1.9] |
| 6 months (n = 442) | 42.8 / 45.6 / 44.1 / 46.2 | −2.8 [−7.8, +1.7] | +1.3 | −0.7 [−8.2, +3.6] | −3.4 [−9.3, −1.3] |
| 24 months (n = 406) | 76.0 / 75.6 / 80.4 / 94.2 | +0.4 [−12.4, +14.5] | +4.4 | −18.6 [−41.6, +13.2] | −18.2 [−38.9, +12.8] |

**Verdicts at 12 months** (prediction in brackets):
- **H_S6b-1 (sunspots beat tilt):** supported, not clearly (predicted "not clearly either way").
- **H_S6b-2 (tilt adds to sunspots):** **not supported** (predicted supported, not clearly). The combination is not better than sunspots alone; that it is worse is not shown.
- **H_S6b-3 (tilt beats persistence):** supported, **not clearly** (predicted clearly).

## Limitations
- **Shorter period:** about 35 years against S6's 55, so the intervals are wider.
- **Tilt model:** only the classic model was run. The radial model (`--tilt R_av`) is registered as secondary and not yet run.
- **The predictors are collinear:** both trace the solar cycle, so separating them needs longer records.
- **Hindsight:** the model forms are fixed from S6.

## Registered secondary: radial-model tilt (`R_av`, `S6b-tilt-vs-sunspots-radial.json`)
| Horizon | MS − MT | MST − MS | MT − P |
|---|---|---|---|
| 12 months | −7.4 [−15.9, +2.4] | +6.3 [−4.9, +15.3] | −1.8 [−17.5, +8.6] |
| 6 months | −4.7 [−9.3, −0.0] | — | +1.3 |
| 24 months | −7.1 [−21.9, +7.3] | — | — |

The radial tilt is a weaker predictor than the classic one. Sunspots beat it by more, and at 6 months the interval just reaches zero. Neither tilt model adds anything to the sunspot model.

## Post hoc: rotations assigned to their end month (after the referee)
- **Why:** assigning each Carrington rotation to the month it *starts* lets a rotation starting late in month t use magnetograms from up to about 27 days into month t+1, a small look-ahead.
- **Result** with rotations assigned to their end month (`S6b-tilt-vs-sunspots-endmonth.json`), at 12 months:
  - MS − MT −4.0 [−12.0, +4.0];
  - MT − P −5.6 [−19.7, +4.8];
  - MS − P −9.5 [−20.1, −2.1].
- The changes are ≤ 0.7 MV and no conclusion changes. Future registrations should use the end-month convention.

## Referee round (19 December 2026) and what changed
- The headline is reframed: "one significant, the other not" is not a test, and Mishra & Tyagi's predictor set is richer.
- "Worse / overfits" becomes "does not improve".
- The tilt-era training span is noted.
- The end-month mapping is added (no change to the conclusions).
- A sources section is added.
- **Suggested for any successor:** a polarity-by-tilt interaction, and noting that the classic tilt saturates near 70° at solar maximum.

## Sources
- Mishra & Tyagi (2026). "Cycle-Scale Forecasting of Galactic Cosmic Ray Intensity: A Skill Assessment and The Role of Recurrent Solar Wind Structure". Research Square preprint. [doi:10.21203/rs.3.rs-11453123/v1](https://doi.org/10.21203/rs.3.rs-11453123/v1)
- Hoeksema (1995). "The large-scale structure of the heliospheric current sheet during the ULYSSES epoch". *Space Sci. Rev.* 72, 137. [doi:10.1007/BF00768770](https://doi.org/10.1007/BF00768770)
- **Data:** Wilcox Solar Observatory, computed tilt angle of the heliospheric current sheet (`http://wso.stanford.edu/Tilts.html`, fetched 19 December 2026; page updated October 2025).

