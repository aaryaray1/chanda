# B12 · Census with the frozen B10 rule: seven radio-quiet or radio-faint LAT pulsars since 2019 (pre-registration)

**Registered:** 2026-11-29, before any photon for these pulsars was downloaded.

**What is known now:** the catalogued glitches and ATNF ephemerides (query of 2026-11-29). I know of no published glitch for any target after 2019.

| Pulsar | Jodrell Bank glitches (MJD) | ATNF glitch table | F0 (Hz) | F1 (Hz s⁻¹) | F2 | PEPOCH | RA, Dec (°) |
|---|---|---|---|---|---|---|---|
| J0633+0632 | none | none | 3.3625291588 | −8.9991×10⁻¹³ | −2.0×10⁻²³ | 54945 | 98.43421, 6.5430 |
| J1413−6205 | 54735 | 54735 | 9.112389504 | −2.2984×10⁻¹² | 0 | 54800 | 213.3746, −62.0939 |
| J1732−3131 | none | none | 5.0879411200 | −7.2609×10⁻¹³ | 0 | 54933 | 263.13975, −31.5231 |
| J1809−2332 | none | none | 6.8125205463 | −1.597480×10⁻¹² | 0 | 54935 | 272.45937, −23.53963 |
| J1813−1246 | none | 55094 | 20.802023359 | −7.60023×10⁻¹² | 0 | 54954 | 273.34904, −12.7664 |
| J1838−0537 | 55100 | none | 6.86085228094 | −2.12156957×10⁻¹¹ | 0 | 56251 | 279.73342, −5.6192 |
| J1907+0602 | 55422, 55866 | none | 9.3779822336 | −7.63559×10⁻¹² | 1.88×10⁻²² | 54935 | 286.97808, 6.03803 |

## Data and measurement (fixed now)
- **Photons:** for each pulsar, 2° around the ATNF position, 100 MeV–300 GeV, zenith angle < 90°, in three LAT queries over MJD 58600–59525, 59525–60450 and 60450–61372. The spacecraft files are the ones already downloaded for the same three ranges (B8).
- **Reference:** ATNF F0, F1, F2 at PEPOCH.
- **Search:** ±1 mHz in 10⁻⁷ Hz steps, because the ephemerides are 10–17 years old.
- **Fold ν̇ grid:** F1 + k·5×10⁻¹⁴ for k = −20…20.
- **Windows:** 56 d from MJD 58600. The coarse statistic is B8's FFT Z²₂.

## Detection (fixed now)
`analysis/b10_rule.py` `segment`, frozen at commit `c9fa51f`. Parameters per pulsar:
- step_min = 5×10⁻⁷ F0.
- If F0 ≥ 6 Hz: tol = 3 µHz, confirmation band (−12, +3) µHz, as in B11.
- If F0 < 6 Hz: tol = 1 µHz, confirmation band (−1.5, +1) µHz, as in B9.
- Guided H ≥ 30, anchor H ≥ 25, glitch-priority ratio 2.

## Validation (per pulsar, fixed now)
1. Measure all windows, then compute only the median global-peak H.
2. Run a synthetic self-test at that strength (signal rate matched, with B11's method). It injects the pulsar's own F0 and F1, a ν̇ offset of −2×10⁻¹³, and glitches of 2.5·step_min at +500 d (Δν̇ = −10⁻³|F1|) and 1.5·step_min at +1100 d (Δν̇ = −5×10⁻⁴|F1|), over 1700 d.
3. **Pass** means both glitches inside their ranges with no false glitch, on at least 4 of 5 seeds.
4. Only a pulsar that passes has `segment` run on its real windows. A pulsar that fails is reported as *not testable*.
5. **Too faint:** a pulsar with median H < 30 is reported as too faint, with no self-test.

## Outcomes reported
- For each pulsar: every `glitch`, `glitch_in_gap` and `lock_lost` event, with its epoch range and step.
- For each event: whether it is in the Jodrell Bank or ATNF tables, or in papers found by a name search.
- **No forecast test.**

## Caveats known now
- **Blind zone:** the last ~2 windows of data.
- **Grid edges:** a pulsar with ν̇ far outside the ±10⁻¹² grid will show grid-edge hits; these are reported.
- **Earlier reports:** published LAT timing (e.g. 3PC or single-pulsar papers) may already include events found here.

## Amendment B12-A1 (2026-11-29 18:02 CET; the per-target runs had started, but no B12 output had been read)
**Why.** The B10/B11 referee found two weaknesses in the frozen B10 rule.
- **A silent blind zone.** A glitch in the last two windows produces no event at all, and J1709 has one there.
- **Unscreened anchors.** The anchor and re-anchor take the global peak without checking it against Fermi's orbital aliases. Sidelobes at ±87.5 and ±175 µHz can reach 0.5–0.95 of the main peak.

**Change: output only. B12's primary detections, from the frozen code, are unchanged.** A supplementary script re-measures each target's windows (the measurement is deterministic), stores them, and reports two things:
1. **End zone.** For every window after the last tracked window of the final chain, report:
   - its global-peak offset from the final chain's extrapolation;
   - its H;
   - whether it is tracked, and whether its tracked peak differs from its global peak.
   An end-zone *candidate* is two or more such windows whose offsets agree within 3 µHz and lie at or above step_min. It is reported as post-hoc evidence, never as a registered detection.
2. **Anchor check.** For each anchor and re-anchor window, report:
   - whether a second peak with at least 0.9 of its H lies at k × 43.6 µHz (k = 1–4) from it;
   - whether the next window's global peak lies within tol of the anchor's extrapolation.
   A failed check flags the chain; it does not change the primary result.

To support this, `b10_rule.segment` gains output-only fields (`chains` and `anchors`). Its detection logic is unchanged.
