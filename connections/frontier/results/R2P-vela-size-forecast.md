# R2-P · Registered forecast of the size of Vela's next large glitch

**Tier T, prospective.** **Status:** forecast committed, open.
- **Registration:** `../prereg/R2P-vela-size-alternation.md`, commit `6f290dd`.
- **Forecast:** `R2P-forecast.json`, from `../analysis/r2p_size_forecast.py`.
- **Scoring:** `../analysis/score_registered.py run` scores it once the next large Vela glitch is catalogued (the same trigger as B4).

## The forecast
- **Inputs.** There are 20 large Vela glitches from 1969 to 2024, with the 1994 doublet merged. Their median size is Δν/ν = 2075×10⁻⁹, and the 2024 glitch (2396×10⁻⁹) is above it.
- **The alternation.** Of the 9 past glitches that followed an above-median glitch, 6 were below the median.

| Forecast | Value |
|---|---|
| **F_alt**, P(next size < 2075×10⁻⁹) | **0.64** (7/11 with the registered smoothing) |
| **B_med**, baseline probability | 0.50 |
| **F_reg**, point forecast from ln s_k+1 on ln s_k (slope −0.45) | **1851×10⁻⁹** |
| **B_med**, baseline point forecast | 2075×10⁻⁹ |

**Reading.** The alternation is a post-hoc pattern, first noted by Grover et al. (2026) in these same data. One outcome cannot confirm or refute it. This forecast fixes the claim before the outcome, so the next glitch scores it fairly.

**Caveat, added after the R1 referee.** The registration quotes R1's pair correlation, ρ = −0.49 with p = 0.034. The pairs share sizes, so the right statistic is the sequence's lag-1 autocorrelation, and its strength depends on the 1994 doublet (R1, `R1-posthoc.json`):
- merged, as registered here: −0.51, p = 0.04;
- counted as two events, as Grover et al. count them: −0.32, p = 0.22.

So the forecast's premise rests on the doublet rule, which this registration fixed in advance. The forecast itself is unchanged.

**Out of sample (R3).** In the six other pulsars with at least 8 large glitches, the pooled lag-1 ρ is −0.18 against a null of −0.05 (p = 0.08): a weaker lean, and not significant. The excess over the null is −0.13, against Vela's −0.46. So 0.64 is likely optimistic: Vela's alternation was picked out from the same data that suggested it, and the out-of-sample lean is about half as strong. Post hoc: in the six pulsars, 32 of 54 above-median glitches were followed by a below-median one, 0.59 against 0.52 under shuffling, and the lean vanishes at a 2×10⁻⁷ cut. The registered forecast is unchanged.

## Sources
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
