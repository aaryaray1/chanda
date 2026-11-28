# R1 results · Does Vela's recovery state at a glitch predict the glitch's size?

**Tier T** (pre-registered, on published model fits and the public catalogue). **Status:** run as registered; refereed on 2026-11-28 ("needs revision", prose only). The code implements the registration and reproduces byte for byte; both verdicts stand.
- **Pre-registration:** `../prereg/R1-recovery-state-and-glitch-size.md`, commit `298acfb`.
- **Code freeze before scoring:** `8ead185` (`../analysis/r1_size_state.py`).
- **Numbers:** `R1-results.json`. **Post hoc:** `R1-posthoc.json`, from `../analysis/r1_posthoc.py`.
- **Data:** the 19 Vela intervals in `../data/v1/pairs.json`, with sizes from the 2026-11-20 Jodrell Bank snapshot. Their t_th come from:
  - Akbal et al. (2017) Table 1, whose first nine rows come from Alpar et al. (1993) and Chau et al. (1993);
  - Gügercinoğlu et al. (2022), "GU22";
  - Grover et al. (2026).

## Answer
**No detectable link.** Glitches that arrive late relative to the vortex-creep recovery time (large r = t_obs/t_th) are not detectably larger. The test would miss a true ρ of 0.4 about half the time.

| Hypothesis | Result | Verdict |
|---|---|---|
| **H_R1**, s_end rises with r | Spearman ρ = +0.30, one-sided p = 0.11; roughly −0.19 to +0.67 at 95% | **not supported** |
| **H_R2**, beyond the wait and the starting glitch | partial ρ = +0.24, p = 0.18 | **not supported** |

**Pre-stated reading:** *no evidence that the recovery state sets the glitch size.*

| Sensitivity run | n | ρ(r, s_end), p | Partial ρ, p |
|---|---|---|---|
| Earliest t_th (2010: Akbal et al.; 2016: Gügercinoğlu & Alpar 2020; 2019: GU22) | 19 | +0.07, 0.39 | −0.04, 0.56 |
| Akbal et al.'s Table 1 set, 1969–2010 | 15 | +0.04, 0.45 | +0.22, 0.24 |
| The 1991 interval ending with the doublet's sum | 19 | +0.30, 0.11 | +0.24, 0.18 |

The third run is rank-invariant by construction: 835 and 1034 are both the smallest ending size. It differs only through random shuffles.

**The estimates are fragile (post hoc).**
- **Single values move it.** Switching the 2010 t_th to Akbal et al.'s value (984 → 1281 d) gives a raw ρ of +0.16. Switching 2019 to GU22's (921.6 → 769 d) gives +0.18. Both together give +0.07.
- **Leave-one-out** values range from +0.21 to +0.39.
- **Akbal et al.'s set** gives raw ρ = +0.04, but partial ρ = +0.22.
- **None of these is significant.**

**Power.** Simulation gives 51–53% for a true ρ of 0.4 at n = 19 (one-sided α = 0.05). It would have been 53–55% at the registered n = 20, so the registration's 60% was wrong when written, not because a pair was missing. rank(r) shares R² = 0.51 with the two covariates, so H_R2 has less power than H_R1.

## Design caveat (missed at registration)
- **r is not independent of t_obs.** The model fits that give t_th run through the next glitch, and B2 found that t₀ grows with the fit window. So r is pulled toward 1: 8 of 19 values lie within 0.96–1.02, comparable to t_th's errors (for example 781 ± 13 d for 2016). The middle ranks are mostly noise, which weakens any real correlation.
- **t_th depends on the starting glitch.** ρ(t_th, s_start) = 0.74, so part of the raw ρ comes through s_start, which H_R2 controls for.
- **A cleaner state variable.** B2's model-free end state would be one, but it exists for only 5 intervals.

## Context (post hoc, `R1-posthoc.json`)
- **No significant backward correlation among large glitches.** ρ(t_obs, s_end) = −0.26, two-sided p = 0.28. T01, using all of Vela's glitches including the small ones, found a non-significant positive one (r₋ = +0.43, Spearman +0.27).
- **Size alternation, a post-hoc pattern first noted by Grover et al. (2026) in these data.** They describe it as "particularly evident in the last 10 glitches (i.e., after MJD 50000)". Here the pairs are not independent, because each ending size starts the next pair, so the right test is a lag-1 autocorrelation of the size sequence. Its strength depends on how the 1994 doublet is counted:

| Sequence | Lag-1 ρ | Two-sided p |
|---|---|---|
| 20 large glitches, 1994 doublet merged | −0.51 | 0.04 |
| 21 large glitches, doublet counted as two, as Grover et al. count them | −0.32 | 0.22 |
| After MJD 50000, merged (10) | −0.71 | 0.05 |

So the alternation is suggestive, not established. R2-P's forecast rests on the merged version.

## Reading
- **The B1 comparison.** B1 found that Vela's early recovery does not forecast when it glitches better than its average rhythm. R1 finds no detectable link between the recovery state at a glitch and its size, though an effect of ρ ≈ 0.4 would be missed about half the time.
- **The robust size–time relation for Vela** is G2's: bigger glitches are followed by longer waits.

## Deviations
- **n = 19, not 20.** The registration miscounted: `pairs.json` has held 19 Vela pairs since `5c3540f`.
- **Epoch offsets.** The 1978 and 1981 intervals are 31.6 d longer and shorter than the catalogue epochs imply, consistent with a 1981 glitch epoch near MJD 44920 in Akbal et al.'s table. The 1988 interval ends 30.6 d before the catalogue's 1991 glitch, while the 1991 row (from Chau et al.) matches the catalogue to 0.4 d. So this is an inconsistency between rows of Akbal et al.'s Table 1. The ending glitch is unambiguous in each case, and selection uses the registered rule, so the 40-d tolerance is only an assertion. Using catalogue t_obs changes nothing (raw ρ = +0.297).
- **Before the freeze.** The data build ran before the code freeze, 52 s after registration: that is how n = 19 and the offsets were found. `run()`, the scoring, had not been executed.
- **The "earliest" run** omits Akbal et al.'s 2013 t_g of 1553 d, which predates GU22's 1862 because `pairs.json` has no earliest entry for 2013. Including it gives ρ = +0.04, a negligible change.

## Sources
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Gügercinoğlu et al. (2022). "Glitches in four gamma-ray pulsars and inferences on the neutron star structure". *MNRAS* 511, 425. [arXiv:2011.14788](https://arxiv.org/abs/2011.14788)
- Gügercinoğlu & Alpar (2020). "The 2016 Vela glitch: a key to neutron star internal structure and dynamics". *MNRAS* 496, 2506. [arXiv:2003.08724](https://arxiv.org/abs/2003.08724)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
