# B6 and B7 results · Does the vortex-creep recovery relation work blind on a second pulsar, J1023−5746?

**Tier T as registered, but the registered tests could not be run.** Every J1023 number below is **post hoc**. B6 tests blind skill (`../prereg/B6-blind-j1023-recovery.md`, registered `9a99b65`, amendments A1 `74da9c8` and A2 `16afdae`). B7 tests whether t₀ drifts with the fit window, as Vela's did in B2 (`../prereg/B7-j1023-recovery-convergence.md`, `369f99c`, code freeze `84f97a9`).
- **Code:** `../analysis/b6_j1023.py` (A1), `../analysis/b6_a2.py` (A2), `../analysis/b7_convergence.py` and `../analysis/b6_posthoc.py`.
- **Numbers:**
  - as registered: `B6-results.json`, `B7-results.json` (A1), `B6-results-A2.json` and `B7-results-A2.json`;
  - post hoc: `B6-B7-posthoc.json`.
- **Frequencies:** `../data/b6/` (A1) and `../data/b6/a2/`.
- **Data:** three LAT data-server queries within 2° of the 3PC position, 100 MeV–300 GeV, MJD 54860–58830, zenith angle < 90°. That leaves 503 964 photons, weighted by a PSF-only simplification of Kerr's (2011) photon weighting. The timing model is 3PC's F0, F1 and permanent Δν steps only (Smith et al. 2023).

## Answer
**As registered, B6 and B7 are not testable: the pipeline failed twice, for two different reasons, before any forecast could be made.** A post-hoc repair, fixed before any t₀ was computed with it, gives a clear answer:
- **No skill.** The constant-ν̈ relation t₀ = (ν̇_pre − ν̇_post)/ν̈ has no blind skill for J1023−5746.
- **No consistent direction.** Its errors run both ways, so Vela's early bias does not recur.
- **No drift.** t₀ does not grow with the fit window, so Vela's slowing recovery is not general either.

## What happened to the registered tests
1. **Amendment A1: the fold grid missed J1023's spin-down.** The 56-d windows folded at nine ν̇ values from the 3PC F1 down to F1 − 4×10⁻¹³ Hz s⁻¹.
   - The 3PC F1 is a long-term average, and the pipeline ignores F2 and the permanent ν̇ steps. J1023's local ν̇ is about 4×10⁻¹³ below F1 before a glitch and about 7.5×10⁻¹³ below just after it.
   - So the early post-glitch folds smeared (H 21–28), and noise peaks scattered by ±100 µHz won the search. No interval kept the 5 post windows it needed. A1's self-test had injected the pre-glitch ν̇ at F1 exactly, so it could not catch this.
2. **Amendment A2 fixed the grid but not the fits.** A2 widened the grid to 51 values (F1 + 5×10⁻¹³ to F1 − 2×10⁻¹²). The grid was diagnosed on I1, which B6 does not score, and I1 was then moved out of B7's confirmatory set.
   - **Detection now works:** 89 of 91 windows are detected, the post-glitch median H is 80–107, and no window hits either grid edge.
   - **But nothing could be scored.** A few windows are still noise peaks, at H 24–40 and 10–150 µHz off the trend.
     - **The registered outlier rule masks.** It drops the largest least-squares residual while that exceeds 1 µHz. In I4, one false peak 88 µHz off pulled the quadratic so far that the rule dropped two good windows first.
     - **The pre-glitch fit dies on one false peak.** It needs all 3 of its nominal 56-d windows, so a single false peak kills an interval, as in I2 and I5.
   - **So B6 is not testable,** with 0 intervals scored. **B7 is also not testable,** with t₀(300) or t₀(D_last) undefined in all three confirmatory intervals.
   - A2's added rules stopped these failures from reading as "not supported" or "refuted", which the A1 rules would have reported (B7 read "refuted").

## Post hoc: a tracking rule for false peaks
**The rule**, committed in `a171e04` after the A2 frequencies had been seen and before any t₀ was computed with it:
- Track windows outward from the strongest (highest-H) window on each side of the glitch.
- Accept a window if its ν lies within 3 µHz of the linear extrapolation from the two nearest accepted windows; for the first step, use the anchor's fold ν̇.
- The pre-glitch fit needs 2 tracked windows.
- Everything else is as registered.

**What it rejects:** 2, 2, 1, 1 and 5 windows in I1–I5. Each was checked by eye to be a visible false peak.

**Robustness:** tolerances of 2 µHz and 5 µHz give identical B6 results. Requiring 3 pre-glitch windows leaves only I4.

**B6, blind skill:**

| Interval | t₀ (d), 16–84% | Observed (d) | Baseline (d) | Model error | Baseline error | Win | Direction |
|---|---|---|---|---|---|---|---|
| I2 (2012) | 823 (803–844) | 637 | 987 | 0.257 | 0.438 | yes | late |
| I3 (2013) | — (only 3 tracked windows in [60, 400] d) | 1078 | 793 | — | 0.307 | — | — |
| I4 (2016) | 1032 (999–1070) | 415 | 879 | 0.912 | 0.750 | no | late |
| I5 (2018) | 338 (308–383) | 606 | 728 | 0.584 | 0.183 | no | early |

- **Under the registered rule:** 1 win of 3 scored, median error 0.58, so **not supported** (it needs at least 3 of 4 wins and a median below 0.10).
- **Without I4,** whose fit ends at +308 d of a 415-d interval: 1 of 2.
- **The errors are not noise.** The ranges above are white-noise Monte Carlo errors of 20–45 d; the misses are 190–620 d. Timing noise would widen the ranges, but not by this much.
- **Early bias:** 1 of 3 early, so H_B6e is not met. Combined with Vela's 5 of 5: 6 of 8, one-sided p = 0.14. B1's early bias is not a general property of the relation.
- **For comparison:** GU22's in-sample t_th, fitted with data through each next glitch (620, 1102, 484 and 548 d), would score 4 of 4 under the same rule, with median error 0.064. J1023's intervals vary so much (415–1078 d) that its baseline misses by 20–110%, a lower bar than Vela's. The blind form still fails to clear it.

**B7, drift of t₀ with the fit window** (t₀ in days, fit over [60, D] d):

| Interval | D = 300 | 400 | 500 | 600–1000 | Full interval | Observed |
|---|---|---|---|---|---|---|
| I2 | 701 | 823 | 669 | — | 599 | 637 |
| I3 | — | — | 754 | 732, 696, 696, 715, 737 | 747 | 1078 |
| I5 | 271 | 338 | 404 | — | 404 | 606 |
| I1 (inspected; secondary) | — | 937 | 739 | 709, 714, 710, 701 | 702 | 987 |
| I4 (secondary) | 1041 | — | — | — | 1032 | 415 |

- **Drift:** t₀ grows only in I5, 1 of 3 confirmatory intervals, so **H_B7a: refuted**. I3's t₀(300) is undefined and counts against drift; one undefined interval is allowed.
- **Shape:** I2 rises and then falls; I3 and I1 are flat or falling after 500 d.
- **Combined with Vela's 5 of 5:** 6 of 8, p = 0.14.
- **H_B7b, not supported.** The full-window t₀ is closer to the outcome than the 400-d estimate in I2 and I5, but its median error is 0.37, well above 0.10.
- **Reading.** The pre-stated reading for "refuted" is that Vela's drift is not general. J1023's t₀ is not stable either; it wanders by 100–250 d with no common direction. The slowing found for Vela is not a property shared by J1023.

**End state, descriptive.** This is the spin-down rate in the last 150 d before the next glitch, minus ν̇_pre, as a share of the glitch's ν̇ step (negative means incomplete recovery). It is −28%, −48%, −28%, −84% and −52% in I1–I5, with OLS errors of ±2–10%.
- **J1023 glitched with its spin-down still well short of recovery in every interval.** Secular spin-down at n = 3 accounts for 2–8% of the step over one interval in I1–I4, and 19% in I5, whose step is small (8.5×10⁻¹⁴ Hz s⁻¹, after the 2018 doublet).
- **Fragile in I5:** at 5 µHz tolerance, one doubtful window at +532 d is accepted, and I5 becomes +13 ± 12%.
- **Contrast with Vela:** 3 of 5 Vela intervals ended within about 10% of recovery, or 2 of 5 with B5's secular correction (B2).
- **A moving reference.** ν̇_pre is itself measured at the end of an incompletely recovered interval.

## Reading
- **What fails is the blind constant-ν̈ form.** GU22 did not use it for J1023's first three intervals. They fitted the 2009, 2012 and 2013 glitches (our I1–I3) with a different response (their Eq. 6: a delayed relaxation with τ_s and t_s), with no Model 1 t₀. For 2016 (I4) their in-sample t₀ is 484 d. For 2018 (I5) it is 117 d, combined with a delayed term to give t_th = 548 d. B6 shows that the simple form, measured from the first ~400 days, does not time J1023's glitches. It does not test GU22's full model.
- **In-sample relations are known to hold broadly.** Lower et al. (2021) found the interglitch braking index nearly proportional to the previous glitch's Δν̇ divided by the interval, across 33 young pulsars. That is the in-sample relation V1 measured. B1 and B6 ask whether early data predict the interval. For Vela they do so with a bias; for J1023 they do not.
- **Together with B1:** in neither pulsar does the early recovery forecast the next glitch better than, or as well as, a simple average, and the bias in the blind estimate is not shared. The early-bias and drift findings from Vela should be treated as Vela-specific until a third pulsar is checked.

## Deviations and lessons
- **Two registered designs failed.** Every t₀ is post hoc, from a rule fixed after the frequencies were seen. The registered verdicts are "not testable".
- **I1 was inspected for the diagnosis.** It was not scored in B6 and was moved to B7's secondary set.
- **The A2 window list was seen.** Before A2, the detection list from A1 had been seen (each window's H and ν̇ index), but no frequencies.
- **No new self-test.** No synthetic self-test was re-run with an offset pre-glitch ν̇. The 1.5° radius series was not measured under A2.
- **Thin fits.** The pre-glitch ν̇ comes from 2 windows in I2 and I5, and the I4 forecast is made at +308 d.
- **Lessons for future registrations:**
  - inject the self-test's parameters from the real pulsar's local values, not from the catalogue average;
  - reject false peaks by tracking or by a robust fit, never by iterative least-squares residuals;
  - never let one window decide whether an interval can be scored.

## Sources
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Gügercinoğlu et al. (2022). "Glitches in four gamma-ray pulsars and inferences on the neutron star structure". *MNRAS* 511, 425. [arXiv:2011.14788](https://arxiv.org/abs/2011.14788)
- Lower et al. (2021). "The impact of glitches on young pulsar rotational evolution". *MNRAS* 508, 3251. [arXiv:2109.07612](https://arxiv.org/abs/2109.07612)
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132)
- Kerr (2011). "Improving Sensitivity to Weak Pulsations with Photon Probability Weighting". *ApJ* 732, 38. [arXiv:1103.2128](https://arxiv.org/abs/1103.2128)
