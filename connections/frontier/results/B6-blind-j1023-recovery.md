# B6 and B7 results · Does the vortex-creep recovery relation work blind on a second pulsar, J1023−5746?

**Tier T as registered, but the registered tests could not be run.** Every J1023 number below is **post hoc**. **Status:** refereed on 2026-11-29 ("needs revision") and revised here. The revision fixes an end-state code error that had reversed a headline claim, and adds disclosures and narrower conclusions.
- **Pre-registrations:** B6 tests blind skill (`../prereg/B6-blind-j1023-recovery.md`, registered `9a99b65`, amendments A1 `74da9c8` and A2 `16afdae`). B7 tests whether t₀ drifts with the fit window, as Vela's did in B2 (`../prereg/B7-j1023-recovery-convergence.md`, `369f99c`, code freeze `84f97a9`).
- **Code:** `../analysis/b6_j1023.py` (A1), `../analysis/b6_a2.py` (A2), `../analysis/b7_convergence.py` and `../analysis/b6_posthoc.py`.
- **Numbers:**
  - as registered: `B6-results.json` and `B7-results.json` (A1), `B6-results-A2.json` and `B7-results-A2.json`;
  - post hoc: `B6-B7-posthoc.json`.
- **Frequencies:** `../data/b6/` (A1) and `../data/b6/a2/`.
- **Data:** three LAT data-server queries within 2° of the 3PC position, 100 MeV–300 GeV, MJD 54860–58830, zenith angle < 90°. That leaves 503 964 photons, weighted by a PSF-only simplification of Kerr's (2011) photon weighting. The timing model is 3PC's F0, F1 and permanent Δν steps only (Smith et al. 2023). Intervals and epochs follow 3PC; GU22 date the 2018 glitch at MJD 58202 instead.

## Answer
**As registered, B6 and B7 are not testable: the pipeline failed twice, for two different reasons, before any forecast could be made.**

A post-hoc repair gives an answer with clear limits:
- **No blind skill.** The constant-ν̈ relation t₀ = (ν̇_pre − ν̇_post)/ν̈, measured from the first ~400 days, has no blind skill for J1023−5746: 1 win of 3, median error 0.58.
- **No sign of Vela's pattern, but no proof it is Vela-specific.** J1023 does not reproduce Vela's early bias (1 of 3 early) or its drift (1 of 3). Three post-hoc intervals cannot show that those patterns are specific to Vela.
- **Full recovery in hindsight.** A model-free check finds that J1023's spin-down had reached or passed its pre-glitch value by the next glitch in all three intervals where it can be measured. That fits the vortex-creep picture in hindsight, as for Vela. The early-data extrapolation cannot see it.

## What happened to the registered tests
1. **Amendment A1: the fold grid missed J1023's spin-down.** The 56-d windows folded at nine ν̇ values, from the 3PC F1 down to F1 − 4×10⁻¹³ Hz s⁻¹.
   - The 3PC F1 is a long-term average, and the pipeline ignores F2 and the permanent ν̇ steps. J1023's local ν̇ is 2.3–5.5×10⁻¹³ below F1 before each glitch and 6.3–7.8×10⁻¹³ below just after it.
   - So the early post-glitch folds smeared (H 21–28), and noise peaks scattered by ±100 µHz won the search. No interval kept the 5 post windows it needed. A1's self-test had injected the pre-glitch ν̇ at F1 exactly, so it could not catch this.
2. **Amendment A2 fixed the grid but not the fits.** A2 widened the grid to 51 values (F1 + 5×10⁻¹³ to F1 − 2×10⁻¹²). The grid was diagnosed on I1, which B6 does not score, and I1 was then moved out of B7's confirmatory set.
   - **Detection now works:** 89 of 91 windows are detected, the post-glitch median H is 80–107, and no window hits either grid edge.
   - **But a few windows are still false peaks:** H 24–53, lying 5–168 µHz off the trend.
     - **The registered outlier rule masks.** It drops the largest least-squares residual while that exceeds 1 µHz. In I4, one false peak 91 µHz off pulled the quadratic so far that the rule dropped three good windows (+308, +252 and +140 d) and kept the false one.
     - **The pre-glitch fit dies on one false peak.** It needs all 3 of its nominal 56-d windows, so a single false peak kills an interval, as in I2 and I5.
   - **So B6 is not testable,** with 0 intervals scored. **B7 is also not testable,** with t₀(300) or t₀(D_last) undefined in all three confirmatory intervals.
   - A2's added rules stopped these failures from reading as "not supported" or "refuted", which the A1 rules would have reported (B7 read "refuted").
   - **The false peaks look like aliases, not noise.** About half sit at 43–44 or 87–91 µHz from the trend, near multiples of 43.6 µHz, a quarter of Fermi's orbital frequency (≈174.6 µHz). That points to aliases from the orbital exposure modulation rather than pure noise; the cause is not established. *(The clustering was found by the referee and checked here.)*

## Post hoc: a tracking rule for false peaks
**The rule**, in `../analysis/b6_posthoc.py`:
- Track windows outward from the strongest (highest-H) window on each side of the glitch.
- Accept a window if its ν lies within 3 µHz of the linear extrapolation from the two nearest accepted windows; for the first step, use the anchor's fold ν̇.
- The pre-glitch fit needs 2 tracked windows.
- Everything else is as registered.

**What had been seen when the rule was written.** The rule was committed in `a171e04`, together with the A2 scoring outputs, and the post-hoc results followed 55 s later in `0e2faac`. The A2 scoring had already printed some t₀ values:
- I4's t₀: 1032 d in two sensitivity runs, and t₀(300) = 1041 d;
- the whole I3 curve (754–747 d);
- I1's full-window t₀ (701–702 d).

So the rule was fixed blind only to I2 and I5. It cannot have been tuned to I4 or I3: it gives the same values for them as the registered fits did.

**What it rejects:** 2, 2, 1, 1 and 5 windows in I1–I5. Every accepted window lies within 0.2 µHz of a smooth fit, and every rejected one is at least 5 µHz off. One rejection (I5, +532 d, 4.9 µHz off) is doubtful; it lies outside the B6 fit window.

**Robustness:**
- **B6** is identical at tolerances of 2 and 5 µHz; the referee reports it unchanged from 0.5 to 20 µHz.
- **B7 is not robust:** at 5 µHz the doubtful I5 window is accepted, I5's full-window t₀ falls from 404 to 254 d, and drift goes to 0 of 3.
- Requiring 3 pre-glitch windows leaves only I4.

**B6, blind skill:**

| Interval | t₀ (d), 16–84% | Observed (d) | Baseline (d) | Model error | Baseline error | Win | Direction |
|---|---|---|---|---|---|---|---|
| I2 (2012) | 823 (803–844) | 637 | 987 | 0.257 | 0.438 | yes | late |
| I3 (2013) | — (only 3 tracked windows in [60, 400] d) | 1078 | 793 | — | 0.307 | — | — |
| I4 (2016) | 1032 (999–1070) | 415 | 879 | 0.912 | 0.750 | no | late |
| I5 (2018) | 338 (308–383) | 606 | 728 | 0.584 | 0.183 | no | early |

- **Under the registered rule:** 1 win of 3 scored, median error 0.58, so **not supported** (it needs at least 3 of 4 wins and a median below 0.10).
- **Without I4,** whose last fit window is centred at +308 d (data to +336 d) of a 415-d interval: 1 of 2.
- **The misses are not measurement error.** The ranges above are white-noise Monte Carlo errors, which underestimate the noise by about 1.5×, since the residual rms is uncorrected for the 3 fitted parameters. Even scaled up, they are far below the misses of 190–620 d. Each quadratic fits its own window well (rms ≤ 3×10⁻⁸ Hz). The misses come from extrapolating that quadratic.
- **Early bias:** 1 of 3 early, so H_B6e is not met. Combined with Vela's 5 of 5: 6 of 8, one-sided p = 0.14.
- **The one early forecast depends on its reference.** I5's ν̇_pre comes from 2 windows at the end of the unrecovered, 415-d I4. It lies 5.5×10⁻¹³ below F1, against 2.3–4.0×10⁻¹³ in the other intervals, and its ν̇ step is 4–5 times smaller. Taking I4's pre-glitch ν̇ as the reference instead gives t₀ = 1383 d, which is late.
- **For comparison:** GU22's in-sample t_th (620, 1102, 484 and 548 d), fitted with data through each next glitch, would score 4 of 4 under the same rule, with median error 0.064. This uses our 3PC epochs; GU22 quote t_obs = 475 d for I4 by their own epochs. J1023's intervals vary so much (415–1078 d) that its baseline misses by 20–112%, a lower bar than Vela's. The blind form still fails to clear it.

**B7, drift of t₀ with the fit window** (t₀ in days, fit over [60, D] d):

| Interval | D = 300 | 400 | 500 | 600–1000 | Full interval | Observed |
|---|---|---|---|---|---|---|
| I2 | 701 | 823 | 669 | — | 599 | 637 |
| I3 | — | — | 754 | 732, 696, 696, 715, 737 | 747 | 1078 |
| I5 | 271 | 338 | 404 | — | 404 (254 at 5 µHz) | 606 |
| I1 (inspected; secondary) | — | 937 | 739 | 709, 714, 710, 701 | 702 | 987 |
| I4 (secondary) | 1041 | — | — | — | 1032 | 415 |

- **Drift:** t₀ grows only in I5, 1 of 3 confirmatory intervals, so **H_B7a reads "refuted"**. The reading has three limits:
  - it rests on 2 measurable intervals, since I3's t₀(300) is undefined and counts against drift;
  - I5's drift disappears at 5 µHz tolerance;
  - the pre-stated reading for "refuted" assumed a stable t₀, and t₀ is not stable. It moves by 224 d in I2 and 236 d in I1, though only 58 d in I3.
- **Combined with Vela's 5 of 5:** 6 of 8, p = 0.14 (5 of 8, p = 0.36, at 5 µHz).
- **H_B7b, not supported.** The full-window t₀ is closer to the outcome than the 400-d estimate in I2 and I5, but its median error is 0.37, well above 0.10.

**End state, descriptive.** This is the spin-down rate in the last 150 d before the next glitch, minus ν̇_pre, as a share of the glitch's ν̇ step from the full-interval fit (negative means incomplete recovery).
- **Values:** +24% in I1, −2% in I2, +24% in I3. Each is a slope between the 2 windows in that span, with white-noise errors of about 1%. Secular spin-down at n = 3 contributes about +2–8%.
- **I4 and I5 cannot be measured:** only 1 and 0 tracked windows fall in their last 150 d.
- **So in all three measurable intervals J1023 glitched at or after full recovery.** That matches GU22's in-sample t_th ≈ t_obs, and is like Vela in 2010, 2016 and 2021 (−1%, −2%, +25%; B2).
- *The first version of this note reported −28% to −84% in every interval. That came from a code error in `b7_convergence.end_state`, found by the referee and fixed after the freeze: it compared an MJD with a day count, so it used every post window.*

## Reading
- **What fails is the early-data constant-ν̈ form, and the model form explains why.** GU22 fitted J1023's 2009, 2012 and 2013 glitches (our I1–I3) with a delayed relaxation (their Eq. 6, with τ_s and t_s), adding exponentials (Eq. 3; τ_exp = 112 and 37 d) for 2012 and 2013, and no Model 1 t₀. For 2016 (I4) their in-sample t₀ is 484 d. Their t_th = max(t₀, t_single), where t_single (their Eq. 7) marks the end of the delayed relaxation. For J1023 their tabulated values match t_single ≈ t_s + 3τ_s, which gives every t_th except 2016's (1110, 620, 1102 and 548 d). For 2018 (I5), t₀ is only 117 d, so t_th = 548 d comes entirely from the delayed term. Their delay times t_s = 422–550 d lie at or beyond the end of our 400-d fit window. So a constant ν̈ fitted early cannot see the main part of J1023's recovery. Its failure here says nothing either way about the direction of Vela's errors.
- **The in-sample relation is known to hold widely.** Lower et al. (2021) found the interglitch braking index nearly proportional to the previous glitch's Δν̇ divided by the interval, across 33 young pulsars. That is the in-sample relation V1 measured. B1 and B6 ask a different question: do early data predict the interval?
- **Together with B1.** In both pulsars the glitch came close to or after full spin-down recovery in most intervals, a hindsight consistency with vortex creep. In neither did the first ~400 days of recovery forecast the next glitch better than a simple average. J1023 shows neither of Vela's two patterns. Whether those are specific to Vela needs a third pulsar.

## Deviations and lessons
- **Two registered designs failed.** Every t₀ is post hoc. The registered verdicts are "not testable".
- **The tracking rule was not fully blind.** It was fixed after I1, I3 and I4 values had been printed (see above), and only I2 and I5 were unseen. The results commit follows the rule commit by 55 s, so git cannot show more than that order.
- **I1 was inspected for the A2 diagnosis.** It is not scored in B6 and was moved to B7's secondary set. Before A2, the A1 detection list (each window's H and ν̇ index) had been seen for I2–I5, but no frequencies.
- **A code error was found after the freeze.** `b7_convergence.end_state` selected every post window, not the last 150 d. It is fixed, and all outputs are regenerated; only the end-state fields changed.
- **Not done.** No synthetic self-test was re-run with an offset pre-glitch ν̇, and the 1.5° radius series was not measured under A2.
- **Thin fits.** The pre-glitch ν̇ comes from 2 windows in I2 and I5. Their noise is about 1.5×10⁻¹⁵ Hz s⁻¹, under 0.5% of the step; how representative they are is the real issue (see I5 above).
- **Lessons for future registrations:**
  - inject the self-test's parameters from the pulsar's local values, not from the catalogue average;
  - reject false peaks by tracking or by a robust fit, never by iterative least-squares residuals, and veto peaks at multiples of f_orb/4 from the trend;
  - never let one window decide whether an interval can be scored;
  - test every descriptive statistic on synthetic input, as the end-state error shows.

## Sources
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Gügercinoğlu et al. (2022). "Glitches in four gamma-ray pulsars and inferences on the neutron star structure". *MNRAS* 511, 425. [arXiv:2011.14788](https://arxiv.org/abs/2011.14788)
- Lower et al. (2021). "The impact of glitches on young pulsar rotational evolution". *MNRAS* 508, 3251. [arXiv:2109.07612](https://arxiv.org/abs/2109.07612)
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132)
- Kerr (2011). "Improving Sensitivity to Weak Pulsations with Photon Probability Weighting". *ApJ* 732, 38. [arXiv:1103.2128](https://arxiv.org/abs/1103.2128)
