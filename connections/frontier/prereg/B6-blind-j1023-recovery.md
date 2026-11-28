# B6 · Can J1023−5746's early post-glitch recovery forecast its next glitch? A second-pulsar blind test (pre-registration)

**Registered:** 2026-11-28, before the photon data for this test were downloaded.
- **Disclosed probe.** A 56-day feasibility probe (MJD 56200–56256, 2° radius) was downloaded and folded to check pulse detection: weighted H of 10–47 in 14-d windows, and about 30 in one 28-d window. It also showed frequency offsets of about −7.5×10⁻⁷ Hz relative to the 3PC model. Those photons fall inside interval I2 at +189 to +245 d. No recovery fit was made.
- **Why J1023−5746.** B1 tested Vela only, and its write-up called a second pulsar infeasible in 14-d unweighted windows. J1023−5746 glitches about every 400–1100 d with steps of Δν/ν ≈ 3×10⁻⁶, and has published vortex-creep fits (GU22). Photon weighting and 28-d windows make it measurable.

## The relation tested
Akbal et al.'s Model 1, as in B1: t₀ = (ν̇_pre − ν̇_post)/ν̈.
- **ν̇_pre:** the slope of a **linear** fit to the pre-glitch windows over [−150, −7] d. This differs from B1's quadratic: with 28-d windows there are only 5 points.
- **ν̇_post and ν̈:** the linear term at t_g and twice the quadratic term, from a quadratic fit to the post-glitch windows over **[60, 300] d**. This differs from B1's [100, 400] d because J1023's intervals are as short as 415 d.

## Data and pipeline (fixed now)
- **Photons:** LAT data-server queries within 2° of the 3PC position (RA 155.754500°, Dec −57.771891°, no proper motion), 100 MeV–300 GeV, MJD 54860–58830, with zenith angle < 90°.
- **Barycentring:** as in B1 (`b1_vela.barycentre`), with the direction set to this position.
- **Weights:** w = exp(−θ²/2σ²), with σ = θ₆₈(E)/1.51 and θ₆₈ = √[(0.8°(E/1 GeV)^−0.8)² + (0.07°)²].
- **Glitches:** 3PC epochs: 55024.1, 56011.5, 56648.5, 57726.9, 58141.7, 58216.6. The Jodrell Bank catalogue adds 58823.
  - The 2018 pair (58141.7 and 58216.6, 75 d apart) is treated as a doublet. The interval before it ends at 58141.7. The interval after it starts at 58216.6. The pre-glitch window for that interval is taken before 58141.7.
  - The small 2015 glitch (Δν/ν = 22×10⁻⁹) is ignored, as were Vela's.
- **Reference frequency for the search:** ν_ref(t) = F0 + F1(t − PEPOCH) + Σ GLF0_i over earlier glitches, from 3PC. It includes the permanent Δν steps only: no F2, no GLF1 and no transients, so no recovery information.
- **Windows:** 28-d windows tiled from each glitch, forwards [t_g + 28k, t_g + 28(k+1)) and backwards. Post windows stop 7 d before the next glitch.
- **Per window:**
  1. A coarse weighted Z²₂ search over ν_ref ± 1.5×10⁻⁴ Hz in 10⁻⁷ Hz steps, at each of three ν̇ values: F1, F1 − 2×10⁻¹³ and F1 − 4×10⁻¹³.
  2. A fine weighted H-test (20 harmonics) over ±3×10⁻⁷ Hz in 2×10⁻⁹ Hz steps around the best coarse peak, at its ν̇.
  3. The epoch is the photons' weighted centroid.
- **Detection:** windows with fine H < 25 are dropped. An interval is scored only if at least 3 pre windows and 6 post windows in [60, 300] d survive.

## Intervals scored
| Label | Glitch → next glitch | Approximate t_obs | Baseline |
|---|---|---|---|
| I2 | 56011.5 → 56648.5 | 637 d | I1 (56011.5 − 55024.1 = 987 d) |
| I3 | 56648.5 → 57726.9 | 1078 d | geometric mean of I1, I2 |
| I4 | 57726.9 → 58141.7 | 415 d | geometric mean of I1–I3 |
| I5 | 58216.6 → 58823 | 606 d | geometric mean of I1–I4 |

I1 (55024.1 → 56011.5) has no baseline and is measured but not scored. The interval after 58823 has no catalogued end.

## Hypotheses and decision rule
| Name | Statement | Rule |
|---|---|---|
| **H_B6** | blind skill | supported if the model beats the baseline (e_m < e_b, with e = \|ln(t_pred/t_obs)\|) in at least 3 of 4 intervals **and** median e_m < 0.10. Not supported if it wins at most 1 of 4. Otherwise inconclusive. |
| **H_B6e** (secondary) | B1's early bias recurs | t₀ < t_obs in at least 3 of 4 |
| **Combined** (secondary) | early bias across both pulsars | Vela's 5 intervals plus these 4: a one-sided sign test of t₀ < t_obs, reported with its p-value |

## Sensitivity runs (declared; none changes a verdict)
- Fit window [60, 250] d and [100, 300] d.
- Detection threshold H ≥ 20 and H ≥ 35.
- 1.5° radius.
- 56-d windows, fit window [60, 400] d where the interval allows.

## Validation before scoring
A synthetic-photon self-test injects a pulsar with a known ν(t) (step, ν̇ step, ν̈) at J1023's count rate and background. It must recover ν in each window to within 3×10⁻⁸ Hz in at least 90% of detected windows.

## Caveats known now
- Four intervals give very little power. The combined test is the informative one for the early bias.
- 3PC and the Jodrell Bank catalogue disagree on the 2018 glitch (two events against one at 58202); 3PC is used.
- The 3PC timing model was fitted to all the data. Only its F0, F1, permanent Δν steps and position are used.

## Amendment A1 (2026-11-28, before any real-data frequency was measured or fitted)
**Why.** The registered self-test passes only at a signal stronger than J1023's: 9 signal photons a day gives 28-d H of 22–105. At a realistic 6 a day, with median 28-d H of 26–30 matching the probe's ≈ 30, the registered design fails:
- only 9 of 12 detected windows land within 3×10⁻⁸ Hz;
- in 4 simulated intervals, three had too few detected windows and one gave t₀ = 33 d against a true 1042 d.

Only the 56-d probe photons have been examined. The full data were downloaded after the registration, but no window has been measured.

**New primary design:**
- **Windows:** 56 d, tiled from each glitch as before.
- **ν̇ grid:** nine values in the fold, F1 − k·5×10⁻¹⁴ s⁻² for k = 0…8.
- **Fits:** post-glitch quadratic over [60, 400] d; pre-glitch linear over [−150, −7] d, which leaves 3 windows.
- **Detection:** H ≥ 25, as before.
- **Outlier rule.** Within each fit, repeatedly drop the window with the largest |residual| while it exceeds 10⁻⁶ Hz. Real windows scatter by about 10⁻⁸ Hz, and false peaks lie 10⁻⁵–10⁻⁴ Hz away. One simulated window locked onto a false peak 1.07×10⁻⁴ Hz off.
- **Minimum:** at least 3 pre windows and 5 post windows after pruning.

**Validation at realistic strength.** At 6 signal photons a day, over 8 new seeds, the 56-d median H is 56–82:
- t₀ is within 10% of the truth in 7 of 8 seeds, with a median error of 0.024;
- 1 of 8 gives no t₀, so the interval goes unscored.

**Consequences, stated now:**
- **I4 is barely a forecast.** Its interval is 415 d, and the fit window ends at the window centred on +364 d. So I4 is scored as registered but flagged, and a score without I4 is also reported.
- **Unchanged:** the hypotheses, decision rule, baselines and intervals.
- **The registered 28-d design** is reported as a secondary run.
- **Secondary runs, replacing the old list:**
  - the registered 28-d design;
  - fit window [60, 350] d;
  - H ≥ 20 and H ≥ 35;
  - 1.5° radius.

## Amendment A2 (2026-11-29 00:34 CET, after the A1 measurement failed and before any I2–I5 frequency was inspected)
**What happened under A1** (committed as `eb3f54d`). No interval could be scored: after the H ≥ 25 cut and the outlier rule, only 2–3 post windows remained in [60, 400] d where 5 were needed. B7 failed the same way.

**The diagnosis, made on I1 only.** I1 is not scored in B6.
- In I1, the strong windows (H 50–170: pre-glitch, and post-glitch from +644 d) all chose the most negative ν̇ in the fold grid, or near it. The early post-glitch windows had H 21–28 and scattered by ±100 µHz, so they were noise peaks.
- Re-measuring I1 with a grid running to F1 − 1.5×10⁻¹² recovered every post window: H 33–186, with a smooth ν(t). The best ν̇ index is 15 just after the glitch, relaxing to 6. Only the +140 d window remains an outlier.
- **Cause:** the 3PC F1 is a global average, and the pipeline ignores F2 and the permanent ν̇ steps. The local ν̇ already sits about 4×10⁻¹³ below F1 before the glitch, and about 7.5×10⁻¹³ below it just after. A1's self-test injected the pre-glitch ν̇ at F1 exactly, so it missed this.

**What else has been seen.** For I2–I5, only the A1 detection list: each window's nominal centre, H and the index of the ν̇ it chose on the A1 grid. No ν value, residual or fit.

**New design.** Only the fold grid changes: ν̇ = F1 − k·5×10⁻¹⁴ for k = −10…40, which is 51 values from F1 + 5×10⁻¹³ to F1 − 2×10⁻¹². A window whose best ν̇ lies on either end of the grid is flagged. Everything else stays as in A1: windows, search, detection, fits, outlier rule, hypotheses, baselines and decision rule.

**Two rules, added so a measurement failure cannot read as a verdict:**
- **B6:** if fewer than 3 of the 4 intervals can be scored, H_B6 is reported as *not testable*, not *not supported*.
- **B7:** if t₀(300) or t₀(D_last) is undefined in more than one confirmatory interval, H_B7a is reported as *not testable*, not *refuted*.

**B7's confirmatory set becomes I2, I3 and I5.** I1's full ν(t) has now been inspected, so it moves to the secondary set beside I4.
- H_B7a is *supported* at 3 of 3 (p = 0.125 alone) and *refuted* at 1 or fewer.
- The combined test with Vela becomes 5 + 3 = 8 intervals; p < 0.05 needs at least 7 of 8.
- H_B7b needs at least 2 of 3 closer at the end, with a median of 0.10 or less.

**Runs.**
- **Primary:** 2° radius, measured first.
- **Secondary:** the 1.5° radius series, if time allows.
- **Dropped:** the 28-d design, which failed both its self-test and the real data.

**Deviation to report.** No synthetic self-test was re-run with an offset pre-glitch ν̇. The evidence for A2 is I1's real-data recovery, and I1 is not scored in B6.
