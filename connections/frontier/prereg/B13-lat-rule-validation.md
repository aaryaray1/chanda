# B13 · Validation census: the frozen B10 rule against glitch catalogues for ten LAT-timed pulsars since 2019 (pre-registration)

**Registered:** 2026-11-29, before any photon for these pulsars was downloaded.

**Why.** B8–B12 report several glitches that no catalogue lists. They were found by B10, a LAT-only detection rule calibrated on two pulsars. Its completeness (recall) and false-event rate have never been measured on pulsars with independent glitch records. B13 measures both on pulsars that radio telescopes, or 3PC, also time.

## Targets (fixed by rule)
**The rule:** every pulsar that meets all four conditions.
- It has a 3PC timing model whose file name contains `LAT` (Smith et al. 2023; FSSC `3PC_TimingModels_20230725.tgz`), meaning LAT photons were used to time it, so it is bright enough to time.
- It appears in the Jodrell Bank glitch table (copy of 2026-11-28).
- It was not analysed in B1–B12.
- It is not in a binary.

**The ten targets:**
- J0205+6449, J0534+2200 (Crab), J0633+1746 (Geminga);
- J1124−5916, J1341−6220, J1420−6048, J1833−1034;
- J2021+3651, J2111+4606, J2229+6114.

J2032+4127 is excluded as a binary. The par files are copied to `../data/b13/`.

**What I know now:**
- The pulsars' pre-2019 glitch histories (from the par files).
- That J1124−5916's 3PC model has a glitch at MJD 58623.7. It was visible in the par header and falls in the start zone.
- **I have not looked** at any Jodrell Bank or ATNF entry for these targets after MJD 58600. The parsers were tested only on non-targets (J1813−1246, J0835−4510, J1709−4429).

## Data and measurement (fixed now)
- **Photons:** 2° around the 3PC position, 100 MeV–300 GeV, zenith angle < 90°, in three LAT queries over MJD 58600–59525, 59525–60450 and 60450–61372. The spacecraft files are those already downloaded for the same ranges (B8).
- **Reference ephemeris:** the 3PC model evaluated at MJD 58600, with the permanent and decaying terms of glitches before 58600 applied and WAVE terms ignored (`../analysis/b13_ephem.py`).
- **Search:** ±1 mHz in 10⁻⁷ Hz steps; 56-d windows from MJD 58600; B8's coarse FFT Z²₂.
- **Fold ν̇ grid:** ν̇_ref(t) + k·5×10⁻¹⁴ for k = −20…20, where ν̇_ref(t) = f1 + f2·(t − 58600) is evaluated at each window's centre.
  - **This differs from B12,** whose grid was fixed. The Crab's ν̈ alone moves ν̇ by 2.7×10⁻¹² over the span, beyond a fixed ±10⁻¹² grid.

## Detection (fixed now)
- **Rule:** `../analysis/b10_rule.py` `segment`, unchanged since `c9fa51f` (output fields from `efff552`).
- **Parameters, as in B12:**
  - step_min = 5×10⁻⁷ F0;
  - F0 ≥ 6 Hz: tol 3 µHz, confirmation band (−12, +3) µHz;
  - F0 < 6 Hz: tol 1 µHz, confirmation band (−1.5, +1) µHz;
  - guided H ≥ 30, anchor H ≥ 25, ratio 2.
- **Validation gate, as in B12:** median H < 30 means *too faint*. Otherwise a strength-matched synthetic self-test (B12's `selftest`) must pass on at least 4 of 5 seeds, or the pulsar is *not testable*.
- **Zone checks:** reported as zone events, never as B10 events.
  - **End zone:** B12-A1, `b12_supplement.supplement`. Its candidate needs two agreeing end-zone windows with offset ≥ step_min and H ≥ 30.
  - **Start zone (new):** `b13_validation.start_zone`.
    - **Input:** the windows before the first tracked window, if there are at least two.
    - **Method:** stack their Z² on offsets from the first chain's back-extrapolated linear track (a fit to its first ≤ 6 windows within 400 d).
    - **An event** needs all four:
      - a peak offset ≤ −step_min;
      - S(0) < 0.5 S(peak);
      - S(peak) ≥ 1.3 × the largest value outside ±5 µHz of the peak, ±5 µHz of 0, and ±3 µHz of the peak's ±k·43.8 µHz sidelobes;
      - at least two pre-windows with H ≥ 25 in the peak band.
    - **Event range:** [last pre-window centre − 28, first tracked centre + 28].
    - **Calibration** (post hoc by construction, `b13_calibrate_start.py`, on the stored B12 windows): it fires for J1907+0602 (−32.5 µHz, range 58656–58768, which contains the September 2019 glitch) and not for J1813−1246. It has not been tested on anything else.

## Reference glitches (fixed now)
**Sources:**
- the Jodrell Bank table copy `../data/scoring/gTable-2026-11-28.html`;
- the ATNF glitch table copy `../data/b13/atnf-glitchTbl-2026-11-29.html`;
- 3PC glitch epochs at or after 58600 in the par files.

**Rules:**
- **Epochs:** 58600–61372.
- **Duplicates:** entries within 40 d are merged, keeping the larger Δν/ν.
- **Eligible (primary):** Δν/ν ≥ 5×10⁻⁷ and 58800 ≤ epoch ≤ 61260. This excludes the B10 anchor zone (first 200 d) and the last two windows.
- **Matched:** an event's range contains the reference epoch.

## Tests
**Primary, H_B13: B10's recall is at least 0.8.** Recall is the fraction of eligible reference glitches, in pulsars that pass the gate, matched by a registered B10 event (`glitch`, `glitch_in_gap` or `lock_lost`).
- **Supported** if there are at least 5 eligible glitches and recall ≥ 0.8.
- **Not supported** if there are at least 5 and recall < 0.8.
- **Inconclusive** if fewer than 5.
- A Wilson 95% interval is reported.

**Prediction: supported.** B10 recovered every CTA 1 glitch above threshold in calibration, and every strength-matched self-test so far found both injected glitches.

**Secondary:**
1. **Recall over all epochs,** with zone events counted.
2. **Purity.** Every B10 or zone event with no reference glitch (of any size) inside its range is listed and name-searched.
   - The purity statement is made only for the Jodrell-timed targets, those whose 3PC model uses JBO TOAs: J0205+6449, J0534+2200, J2021+3651, J2229+6114.
   - **Prediction:** zero unmatched B10 events there before MJD 61000. Later events may simply not be catalogued yet.
3. **Sizes:** the ratio of the B10 step to the reference Δν, for matched events.

**What follows from the result:**
- **If H_B13 is not supported,** the uncatalogued glitches of B8, B9, B11 and B12 are flagged as found by a rule of unproven completeness. Their own evidence (stacked spectra, split windows) still stands.
- **If there are unmatched B10 events** in the Jodrell-timed targets before 61000, B10 has a measurable false-event rate, which is reported per pulsar-decade and applied to the earlier claims.

## Caveats known now
- **The Crab** has many glitches below step_min (about 15 µHz) and strong timing noise. Its contribution to the primary sample may be small.
- **Geminga and J2111+4606 are radio-quiet,** so their references come only from 3PC and the literature.
- **J1124−5916, J1341−6220 and J1420−6048 are southern and not timed by Jodrell Bank.** Their reference lists may be incomplete, so unmatched events there are not evidence of false detections.
- **Glitches larger than 60 µHz** fall outside B10's glitch band and can only appear as `glitch_in_gap`.
- **Catalogue lag:** 2026 glitches may not be catalogued yet.

## Code freeze
`../analysis/b13_validation.py`, `../analysis/b13_ephem.py` and `../analysis/b13_calibrate_start.py`, committed with this file. Run per target:

`python3 -I analysis/b13_validation.py run --target T --query q1 q2 q3 --store T.pkl`

then `python3 -I analysis/b13_validation.py score`.

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132) · [doi:10.3847/1538-4357/acee67](https://doi.org/10.3847/1538-4357/acee67)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
