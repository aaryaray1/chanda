# B2 results · Does the vortex-creep recovery time depend on where the data end?

**Tier T** (pre-registered, on public Fermi-LAT photons). **Status:** run as registered; refereed on 2026-11-28 ("minor revision") and revised here. Its post-hoc additions were refereed again the same evening, with B4's addendum ("needs revision"), and revised. The registered verdicts stand. The prose was narrowed, and post-hoc checks were added.
- **Pre-registration:** `../prereg/B2-recovery-convergence.md`, commit `5edb1c0`. The first extension query was submitted 4 s later. It came after B1's results.
- **Freeze before scoring:** `7b0466b`. It holds `../analysis/b2_convergence.py`, which reuses B1's frozen pipeline unchanged, and the extension measurements `../data/b1/nu_ext_*.json`. Scoring reproduces byte for byte.
- **Numbers:** `B2-results.json`. **Post-hoc checks:** `B2-posthoc.json`, from `b2_convergence.py posthoc` on the corrected pipeline in `b1_systematics.py`.
- **Data:**
  - Five more LAT queries extend each Vela interval to t_{g+1} − 7 d. That adds 206 fourteen-day windows, with H between 921 and 23 367 and no search-edge hits.
  - Fermi's March 2018 safe mode removes the 2016 interval's windows at +469 d and +651 d. Its +511 d window has only 561 photons (the H = 921 window). Weighting by H, or dropping that window, moves the 2016 t₀ by at most 11 d.

## Answer
**The linear-recovery estimate t₀ grows as the fit includes more of the interval.** The registered test finds this in all five intervals:

| Glitch | t₀ (d) at D = 300 | 400 | 500 | 700 | Full interval | Observed |
|---|---|---|---|---|---|---|
| 2010 | 764 | 854 | 1002 | 1055 | 1050 | 1147 |
| 2013 | 783 | 950 | 1100 | 1370 | 1749 | 1178 |
| 2016 | 652 | 690 | 648 | 661 | 674 | 781 |
| 2019 | 663 | 813 | 850 | 924 | 922 | 902 |
| 2021 | 514 | 518 | 544 | 603 | 658 | 1013 |

Registered verdicts:

| Hypothesis | Result | Verdict |
|---|---|---|
| **H_B2a**, drift: t₀ at the full window > t₀ at 300 d | 5 of 5 (one-sided sign test p = 0.031) | **supported** |
| **H_B2b**, agreement only at the end: full window closer than 400 d in at least 4 of 5, with median error ≤ 0.10 | closer in 3 of 5; median \|ln(t₀/t_obs)\| = 0.148 | **not supported** |

**Pre-stated reading for this combination:** *"the recovery slows, but even full-window fits do not reproduce the intervals."*

**How strong the drift is.** Clear in four intervals: the rise is 286 ± 67, 966 ± 127, 259 ± 41 and 144 ± 18 d (white-noise OLS errors). In 2016 it is flat within noise: +22 d against ±37 d, and not monotone. A cubic fit gives a negative third derivative of ν, a slowing recovery, in 4 of 5 intervals. The rise is not an estimator artefact: the noisy ratio estimator biases t₀(300) upward, which works against it.

## Post-hoc checks (after the referee)
**Where did Vela glitch, relative to full recovery?** This check needs no recovery model. It compares the spin-down rate in the last 150 d before each next glitch with its pre-glitch value, as a share of the glitch's step in ν̇:

| Interval | ν̇ before the next glitch, relative to pre-glitch, share of the step |
|---|---|
| 2010 | −1% |
| 2013 | **−28%** (glitched with the recovery incomplete) |
| 2016 | −2% |
| 2019 | −9% |
| 2021 | **+25%** (glitched long after full recovery) |

The referee's independent version gives +6, −30, +7, −2 and +45%: the same pattern, with different details.

**A decelerating model fitted to the full interval.** Exponential plus linear recovery, with the decay time chosen by fit from 20 to 3000 d. ν̇ regains its pre-glitch value at 1070, 1873, 723, 924 and 623 d, against observed 1147, 1178, 781, 902 and 1013 d. The errors are 0.07, 0.46, 0.08, 0.02 and 0.49, a median of 0.077. The fitted decay times sit at both edges of the grid. Two fits reach the 3000-d upper edge, a slow, nearly quadratic slowing; extending the grid to 10⁵ d moves the crossings by at most 5 d. The 2019 fit sits at 26 d, effectively constant ν̈ from +100 d. So "exponential plus linear" stands for different models in different intervals. The 2013 crossing is an extrapolation about 700 d past the data.

**A hindsight benchmark for recovery-based forecasts.** Score hindsight estimates of recovery completion, made with data through the next glitch, by B1's rule against the same geometric-mean baseline:

| Estimator of recovery completion | Wins of 5 | Median error | B1 verdict it would get |
|---|---|---|---|
| Exponential plus linear, full interval | 2 (2010, 2019) | 0.077 | not supported |
| Cubic, full interval | 2 | 0.072 (four intervals; 2013 has no crossing) | not supported |
| Constant ν̈ over the last 300 d | 3 (2010, 2013, 2019) | 0.088 | inconclusive |

- **None reaches B1's "supported" bar** of 4 of 5 with a median below 0.10.
- **2016 is a near tie.** Every estimator puts completion at 715–724 d, against the 727 d needed to win, so each loses by 0.005–0.017.
- **2013 depends on the estimator,** because its completion was never observed.
- **So the win count was a hard bar.** Even hindsight completion times score 2–3 of 5 on these intervals. The blind estimate's median (0.216) is worse than the baseline's (0.188), while the hindsight medians (0.07–0.09) are much better.

**Robust to B1's systematics.** The corrected pipeline uses the true position with proper motion, centroid epochs and duplicates removed (`B1-systematics-posthoc.json`). With it:
- t₀ still rises in 5 of 5: 781→1044, 819→1738, 598→687, 585→917 and 535→647 d;
- the full-interval estimate is closer than the 400-d one in 4 of 5 (2016 flips: 0.187 at 400 d against 0.129 at the full interval), but the median error is 0.129, still above the registered 0.10. So H_B2b stays not supported.

## Reading
- **Part of B1's early bias is the slowing recovery.** For Vela, the constant-ν̈ assumption fails in at least four of five intervals. That accounts for B1's early predictions in 2010 and 2019, and overshoots in 2013. It does not account for 2016 or 2021, where even the full-interval estimate stays early.
- **Vela often glitches near full recovery, but not always.** In 3 of 5 intervals the next glitch came when the spin-down rate was within about 10% of its pre-glitch value. That is 3 of 5 with no secular correction and 2 of 5 for n = 1.4–2.9 (B5 moves 2019 to −12% to −15%). It is in-sample: it uses data through the next glitch. B2's reference is itself the previous interval's end state, so this measures the change in end state between glitches, not an absolute recovery level (B5). Robust in every variant: 2013 early, 2021 late.
  - **Prior art.** Akbal et al. (2017) write, "We confirm, model independently, that the recovery is completed at about the time of arrival of the next glitch", for every interval of their sample, which ends with 2010–2013. Their own Table 1 (model-based t_g against t_obs) nonetheless puts 9 of 15 intervals from 1969 to 2010 beyond 10%. Four are off by 344–712 d, which they attribute to persistent shifts. Our 2010 interval agrees (−1%).
  - **Neither exception is new.** GU22 already note that "the 2016 glitch arrived at before the recovery of the 2013 glitch had been fully completed". For 2021, Grover et al. (2026) say their t₀ of 469 d "deviates significantly from the observed inter-glitch time". A late glitch also has a precedent: 1985 in Akbal et al.'s table, with t_g = 972 d against t_obs = 1261 d.
  - **What this adds:** a model-free measurement of the end state for the three Fermi-era intervals after 2013, in one consistent pipeline.
- **The misses look physical.** 2013 glitched with about 28% of the recovery unfinished, and 2021 long after recovery was complete.
  - **Akbal et al. on the 2013 interval.** Their first version (arXiv v1, posted about 6 h after the December 2016 glitch) gave three scenarios, all anchored on the 2014 event as "the last observed glitch". The primary scenario missed at z = −3.36. The large persistent-shift scenario landed within 1σ (T04 entries AK17a, AK17b and AK17m). The revised version's "July 27, 2016 ± 152 days, … 138 days after our prediction" was written after the glitch, so it is not a forecast.
  - **The recovery shape.** Akbal et al. describe Vela's interglitch ν̈ as constant, which this result contradicts. Others had already found a decelerating recovery. Shannon et al. (2016) model Vela's transients as exponentials on a common ≈1300 d timescale, with "no step changes in frequency derivative". Grover et al. (2026) conclude that the recovery "is well described by a hybrid model combining exponential and linear relaxations".
- **Mini-glitches (post hoc): not supported.** The two Fermi-era intervals that broke the pattern, 2013 and 2021, are the two containing catalogued mini-glitches (MJD 56922 and 59479). Chance alone gives that overlap about 1 time in 10. The longer record reverses it: the 1971, 1991 and 1996 intervals contain small glitches and sit near full recovery in Akbal et al.'s table, while 8 of the 12 intervals without one do not. Espinoza et al. (2021) find that events below 10⁻⁹ are numerous and part of Vela's timing noise. Details in B4's addendum.
- **Why this matters for forecasting.** The recovery slows, and the late recovery rate cannot be seen in early data. So the time of full recovery cannot be forecast from the early recovery, even in the intervals where it matches the glitch. That is what B1 found.
- **Comparison with published values.** The full-interval median error, 0.148, is similar to the median of the published Vela values on these intervals (0.15–0.16). But the estimators differ (multi-component fits there, one quadratic here), and so does the per-interval pattern:

  | Source | Errors, 2010 / 2013 / 2016 / 2019 / 2021 |
  |---|---|
  | This fit | 0.09, 0.39, 0.15, 0.02, 0.43 |
  | Published | 0.15, 0.46, 0.01, 0.02, 0.77 |

  GU22's 769 d for 2019 is a clean forecast made before the outcome, not an in-sample fit.
- **What is tested.** Only the constant-ν̈ form, from +100 d, with no persistent shift. The conclusions about the forecast and about the 2013 and 2021 misses survive the exponential-plus-linear form.

## Deviations
- **Photons counted twice.** For 2010 and 2013 the B1 query and the extension overlap by one day, so 251 and 372 photons are counted twice in the [406, 420] d window. The effect on ν is at most 2 nHz, and on t₀ under 0.5 d. The post-hoc code (`b1_systematics.py`, `b4_prospective.py`) now removes duplicates.
- **Registration wording.** The registration says no photon later than t_g + 410 d had been downloaded. B1's queries ran to whole-MJD stop times, so photons up to t_g + 410.2–410.9 d had been downloaded but were unused.
- **Small glitches.**
  - Removing the 2014 mini-glitch's 4.5 nHz step (MJD 56922, at +366 d) changes the 2013 t₀ from 950 to 968 d at D = 400, and from 1749 to 1745 d at the full window. It does not drive the rise.
  - The 2021 interval's mini-glitch (MJD 59479, at +62 d) falls before the fit window.
- **Residuals are correlated.** Residuals of the full-window quadratic have lag-1 autocorrelation of 0.44–0.98, and still 0.06–0.83 with the exponential term. So formal t₀ errors understate the real ones, and red noise or unmodelled structure remains.
- **Post hoc:** the post-hoc checks and their numbers.

## Sources
- Espinoza et al. (2021). "Small glitches and other rotational irregularities of the Vela pulsar". *A&A* 647, A25. [arXiv:2007.02921](https://arxiv.org/abs/2007.02921)
- Shannon et al. (2016). "Characterising the rotational irregularities of the Vela pulsar from 21 yr of phase-coherent timing". *MNRAS* 459, 3104. [arXiv:1604.02661](https://arxiv.org/abs/1604.02661)
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Gügercinoğlu et al. (2022). "Glitches in four gamma-ray pulsars and inferences on the neutron star structure". *MNRAS* 511, 425. [arXiv:2011.14788](https://arxiv.org/abs/2011.14788)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
