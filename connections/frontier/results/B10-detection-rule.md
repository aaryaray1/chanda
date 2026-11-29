# B10 · A glitch-detection rule for Fermi-LAT pulsars, calibrated on CTA 1 and J1023−5746

**Tier T, calibration only (post hoc by construction).** The rule was designed after B8 and B9 had been scored and their failures diagnosed. It was then tuned on the same stored windows against known answers: Yu et al. (2025) for CTA 1, and B8 for J1023. So it is not a test of anything. It is the rule a future census registration should freeze.
- **Code:** `../analysis/b10_rule.py`.
- **Numbers:** `B10-calibration.json`.
- **Data:** the stored per-window coarse grids from B9 (CTA 1, 95 windows) and B8 (J1023, 51 windows). No new photons were used.

## The rule (changes from B8-A1/B9)
1. **Reject edge peaks.** A peak at an edge of the ν̇ grid, or within 0.3 µHz of a band edge, is rejected.
2. **Prefer a strong glitch peak.** If the glitch-band peak has more than twice the H of the continuation-band peak, it becomes the glitch candidate. B9 missed CTA 1's 59498 glitch because the continuation band always won.
3. **Extrapolate from up to three windows,** using a linear fit instead of two points.
4. **Re-anchor after lost lock.** After two windows with no acceptable peak, a new chain starts at the next good global peak. The offset across the gap is reported:
   - as `glitch_in_gap` if it is at least the threshold;
   - otherwise as `lock_lost`. B9's 1.0–1.6 µHz dead zone becomes, with the edge guard, about 0.7–1.9 µHz for CTA 1. Steps there come out as `lock_lost`, never as glitches.
5. **Conservative epochs.** The range runs from the start of the last pre-glitch window to the end of the first post-glitch window. A low-H window next to the glitch is reported only as the "likely" window.
6. **Steps from the trend.** Each step is measured from linear fits to two clean windows on each side, excluding a straddling window.

## Calibration results
**CTA 1** (93 of 95 windows tracked, no tracked peak off the global peak):

| Yu et al. (2025): epoch, Δν (µHz) | B10: epoch range (MJD) | B10 step (µHz) |
|---|---|---|
| 56080, 0.068 | — | — (below threshold) |
| 56369, 3.92 | 56336–56448 (likely 56336–56392) | 3.91 |
| 57381, 3.37 | 57344–57456 | 3.36 |
| 58771, 1.38 | 58744–58856 (likely 58744–58800) | 2.54. At Yu's published 1.38 µHz this glitch would be below threshold, so counting it as "above threshold, matching" rests on B9's post-hoc reading of Yu's Table 1. |
| 59000, 1.04 | 58968–59192 (`lock_lost`) | 0.94 |
| 59498, 2.59 | 59416–59528 (likely 59472–59528) | 2.59 |
| — | 60816–60928 (new; B9) | 3.59 |

**J1023−5746** (42 of 45 tracked; in windows 60251 and 61147 the tracked peak is not the global peak):
- **59551:** 34.8 µHz;
- **60335:** 32.9 µHz;
- **The 2026 end-zone event:** reported as `glitch_in_gap`, with an offset of 24.6 µHz. Its conservative range (61119–61343) contains the epoch from the B8 referee's split-window fold (61203–61231). The "likely" window from the H dip (61147) does not, so H dips are a weak localiser.

## Use
- **Freeze before reuse.** A census of further radio-quiet LAT pulsars should register this rule frozen, together with a self-test at each target's real strength.
- **Its limits:**
  - the step threshold (Δν/ν ≥ 5×10⁻⁷ by default);
  - epoch ranges of 112–224 d. The H-dip "likely" window was right in all 3 CTA 1 cases with a straddling window, but wrong for J1023's 2026 event;
  - **A silent blind zone in the last two windows** (found by the B11 referee): the glitch band is switched off there, and no event is recorded. J1709's likely 2026 glitch fell in it. B12-A1 adds an end-zone record; a future version should report it as a native event.
  - **A start-zone blind spot** (found by the B12 referee): the anchor is the strongest window near the start, and back-tracking accepts only peaks within tol. So a glitch before the anchor leaves the earlier windows untracked, with no event. J1907+0602's likely September 2019 glitch fell in it. Neither B12-A1 nor the self-test (injections at +500 and +1100 d) covers it; a future version should track the start zone from every strong early window.
  - **Anchors are not screened against orbital aliases.** B12-A1 adds a check; the self-tests use uniform exposure, so they cannot catch alias anchors.
