# R1 results · Does Vela's recovery state at a glitch predict the glitch's size?

**Tier T** (pre-registered, on published model fits and the public catalogue). **Status:** run as registered; unrefereed.
- **Pre-registration:** `../prereg/R1-recovery-state-and-glitch-size.md`, commit `298acfb`.
- **Code freeze before scoring:** `8ead185` (`../analysis/r1_size_state.py`).
- **Numbers:** `R1-results.json`.
- **Data:** the 19 Vela intervals in `../data/v1/pairs.json`, with t_th from Akbal et al. (2017), GU22 and Grover et al. (2026), and sizes from the 2026-11-20 Jodrell Bank snapshot.

## Answer
**No.** Glitches that arrive late relative to the vortex-creep recovery time (large r = t_obs/t_th) are not detectably larger.

| Hypothesis | Result | Verdict |
|---|---|---|
| **H_R1**, s_end rises with r | Spearman ρ = +0.30, one-sided p = 0.11 | **not supported** |
| **H_R2**, beyond the wait and the starting glitch | partial ρ = +0.24, p = 0.18 | **not supported** |

**Pre-stated reading:** *no evidence that the recovery state sets the glitch size.*

Every sensitivity run is weaker than the primary:

| Run | n | ρ(r, s_end), p | Partial ρ, p |
|---|---|---|---|
| Earliest t_th (Akbal et al. for 2010, earliest 2016/2019 values) | 19 | +0.07, 0.39 | −0.04, 0.56 |
| Akbal et al.'s homogeneous set, 1969–2010 | 15 | +0.04, 0.45 | +0.22, 0.24 |
| The 1991 interval ending with the doublet's sum | 19 | +0.30, 0.11 | +0.24, 0.18 |

The primary's modest positive ρ comes from the mixed-source t_th values of 2010–2021, and vanishes in Akbal et al.'s homogeneous set.

**Power.** The test detects a true ρ of 0.4 only about half the time (51% by simulation). So a moderate effect is not excluded.

## Context (reported, not tested)
- **ρ(t_obs, s_end) = −0.26.** There is no backward correlation between the wait and the size of the glitch that ends it, as T01 found across pulsars.
- **ρ(s_start, s_end) = −0.49** (two-sided permutation p = 0.034, post hoc). Consecutive large Vela glitches alternate in size, as Grover et al. (2026) note for the large glitches. This is the pattern H_R2 controlled for.

## Reading
- **What it means for the reservoir picture.** The vortex-creep recovery time does not carry detectable information about how big the next glitch will be. Together with B1/B2, the recovery-state variable is a weak predictor of both when Vela glitches and how large the glitch is.
- **What the data do carry.** The two size regularities in this sample are both size–size or size–wait: bigger glitches are followed by longer waits (G2), and consecutive large glitches alternate in size.

## Deviations
- **n = 19, not 20.** The registration miscounted the Vela pairs in `pairs.json`.
- **Epoch offsets.** For the 1978, 1981 and 1988 intervals, Akbal et al.'s t_obs differs from the catalogue epochs by about 31 d, because their 1981 and 1991 glitch epochs differ from the catalogue's. The ending glitch is unambiguous in each case, so the data check uses a 40-d tolerance.
- **Power.** The registration said 60%; the computed power is 51%.

## Sources
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Gügercinoğlu et al. (2022). "Glitches in four gamma-ray pulsars and inferences on the neutron star structure". *MNRAS* 511, 425. [arXiv:2011.14788](https://arxiv.org/abs/2011.14788)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
