# B11 · Census with the frozen B10 rule: glitches of J1709−4429 since 2019 (pre-registration)

**Registered:** 2026-11-29, before any photon for this pulsar was downloaded.

**What is known now:**
- The Jodrell Bank catalogue (copy of 2026-11-28) lists J1709−4429 glitches at MJD 52716, 54710, 56339 (Δν/ν = 2.9, 2.7, 2.7×10⁻⁶) and 58176 (52×10⁻⁹), and none later.
- The ATNF ephemeris (query of 2026-11-29): RA 257.428033°, Dec −44.485622°, F0 = 9.75293608435 Hz, F1 = −8.852373×10⁻¹² Hz s⁻¹, F2 = 1.731×10⁻²² Hz s⁻² at MJD 59400.
- I know of no published glitch after 2018. Radio timing (e.g. Parkes) may have one that is not catalogued.

## Data and measurement (fixed now)
- **Photons:** LAT data server, 2° around the ATNF position, 100 MeV–300 GeV, MJD 58600 to the end of available data, zenith angle < 90°. Barycentring and weights as in B6/B8.
- **Reference:** ν_ref(t) = F0 + F1Δt + ½F2Δt², with Δt = t − 59400.
- **Search:** ±300 µHz in 10⁻⁷ Hz steps.
- **Fold ν̇ grid:** F1 + k·5×10⁻¹⁴ for k = −20…20.
- **Windows:** 56 d from MJD 58600. The coarse statistic is B8's FFT Z²₂.

## Detection (fixed now)
`analysis/b10_rule.py` `segment`, frozen at commit `c9fa51f` (this registration's commit), with:
- tol = 3 µHz;
- step_min = 4.9 µHz, i.e. Δν/ν ≥ 5×10⁻⁷;
- confirmation band (−12, +3) µHz;
- guided H ≥ 30 and anchor H ≥ 25;
- glitch-priority ratio 2.

## Validation (fixed now)
1. Measure all windows and store their coarse grids.
2. Compute only the median global-peak H. No frequencies are looked at.
3. Run a synthetic self-test at that strength: the signal rate is scaled so that the synthetic median H matches within 20%. It injects a J1709-like ν̇ offset of −2×10⁻¹³ and glitches of 25 µHz (Δν̇ = −9×10⁻¹⁴) and 6 µHz (Δν̇ = −2×10⁻¹⁴), placed away from the data end, over 1700 d.
4. Pass means: on at least 4 of 5 seeds, both glitches are inside their ranges, with no false glitch.
5. Only then run `segment` on the real windows.

## Outcomes reported
- Every `glitch`, `glitch_in_gap` and `lock_lost` event, with its epoch range and step.
- For each, whether it is in the Jodrell Bank or ATNF glitch tables, or in papers found by a name search.
- **No forecast test.**

## Caveats known now
- **Censoring.** The last ~2 windows of data are a blind zone.
- **Background.** J1709 lies at low Galactic latitude, so the background is higher than for CTA 1.
- **Earlier reports.** Parkes or other radio timing may already report any glitch found.

## Validation result (2026-11-29 17:05 CET, before `segment` was run on the real windows)
- **Real data:** 49 windows, 369 354 photons, median global H 1851. That median was the only quantity computed from the real windows.
- **Self-test at a matched rate** (44 signal photons/day, synthetic median H 1892–1919): passes on 5 of 5 seeds.
  - Both injected glitches were found in their ranges, at 24.8 and 5.9 µHz against 25 and 6 injected.
  - There were no false events.

## Erratum (2026-11-29 18:20 CET, after scoring)
"What is known now" gave the 2018 glitch as 52×10⁻⁹, the superseded Jodrell Bank value. Dunn et al. (2021) revised it to 2432.2×10⁻⁹, and the ATNF table lists 2432.8×10⁻⁹. Detection is unaffected; only the interpretation in the results note changes.
