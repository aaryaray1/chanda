# S6b results · Sunspot trend against current-sheet tilt as predictors of monthly φ

**Status:**
- **Pre-registered:** `../prereg/S6b-tilt-vs-sunspots.md` (commit `6084066`, 19 December 2026 11:55), before downloading the tilts.
- **Run:** 19 December 2026. **Not yet refereed.**
- **Code:** `../analysis/s6b_tilt.py`. Its tilt parser regex was fixed for the real "CR nnnn yyyy:mm:dd hh" layout, a format-only change.
- **Output:** `S6b-tilt-vs-sunspots.json`.
- **Data:** WSO tilt angles, May 1976 – September 2025 (593 months; classic model `L_av`; the page was last updated October 2025); Oulu `Phi_Table_2017`; SILSO V2.

## Headline
- **Over 1989–2024 (12-month horizon):**
  - the sunspot-trend model is the only one that clearly beats persistence: −9.1 [−20.0, −1.9];
  - the tilt-trend model does not clearly beat persistence: −5.8 [−19.9, +4.4];
  - sunspots edge out tilt directly, but not significantly: −3.3 [−11.7, +4.6].
- **Combining both is worse than sunspots alone** (+5.3), so the extra terms overfit.
- **Reading:** this is consistent with, but does not prove, the idea that the choice of predictor contributes to Mishra & Tyagi's null result with heliospheric predictors.
- **New caveat for S6:** over this shorter, later period, the sunspot model's 24-month advantage (−18.2 [−38.9, +12.8]) is no longer significant. S6's clear 24-month result leans on the 1970s and 1980s.

## Registered results (issue months 1989-02 to 2024-11, n = 430; ΔCRPS in MV; 24-month block bootstrap)
| Horizon | Mean CRPS, MS / MT / MST / P | MS − MT | MST − MS | MT − P | MS − P |
|---|---|---|---|---|---|
| **12 months** | 51.8 / 55.1 / 57.1 / 60.9 | −3.3 [−11.7, +4.6] | +5.3 [−8.8, +17.4] | −5.8 [−19.9, +4.4] | −9.1 [−20.0, −1.9] |
| 6 months (n = 442) | 42.8 / 45.6 / 44.1 / 46.2 | −2.8 [−7.8, +1.7] | +1.3 | −0.7 [−8.2, +3.6] | −3.4 [−9.3, −1.3] |
| 24 months (n = 406) | 76.0 / 75.6 / 80.4 / 94.2 | +0.4 [−12.4, +14.5] | +4.4 | −18.6 [−41.6, +13.2] | −18.2 [−38.9, +12.8] |

**Verdicts at 12 months** (prediction in brackets):
- **H_S6b-1 (sunspots beat tilt):** supported, not clearly (predicted "not clearly either way").
- **H_S6b-2 (tilt adds to sunspots):** **not supported** (predicted supported, not clearly).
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
