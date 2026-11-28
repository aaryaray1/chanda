# R1 · Does Vela's recovery state at a glitch predict the glitch's size? (pre-registration)

**Registered:** 2026-11-28, before the relation below was computed. The inputs have been seen in other contexts: the t_th and t_obs pairs in V1, and the catalogue sizes in T01 and G2. Their joint relation has not been computed or plotted. Code comes after this commit and implements exactly these rules.

## Question
In the vortex-creep picture, a glitch resets a reservoir that the post-glitch recovery refills. If the next glitch arrives before the recovery is complete, the reservoir should be less full, so the glitch should be **smaller**. If it arrives after, the glitch should be larger. Does the size of the glitch ending each interval rise with r = t_obs/t_th, the observed interval over the model's recovery time?

## Data (fixed now)
- **Pairs:** the 20 Vela intervals in `data/v1/pairs.json` (commit `5c3540f` and the V1 referee revisions), with each pair's primary `t_th` and `t_obs`.
- **Sizes:** from the 2026-11-20 Jodrell Bank snapshot (`data/t01/gTable.html`).
  - **s_end:** Δν/ν of the first catalogued glitch with Δν/ν ≥ 10⁻⁷ more than 2 d after the interval's epoch (`epoch_mjd`).
  - **s_start:** the size of the glitch at the interval's epoch. For the 1994 interval, which starts at the second event of the 1994 doublet, s_start is the doublet's sum (835 + 199)×10⁻⁹, as in V1.

## Hypotheses
| Name | Statement | Test | Supported if |
|---|---|---|---|
| **H_R1** | s_end rises with r | Spearman ρ(r, s_end), one-sided permutation (10⁵ shuffles of s_end) | ρ > 0 and p < 0.05 |
| **H_R2** | r carries size information beyond the wait and the starting glitch | Partial Spearman of s_end on r, controlling for rank(t_obs) and rank(s_start); Freedman–Lane permutation of the residuals of rank(s_end) | partial ρ > 0 and p < 0.05 |

Pre-stated readings:
- **H_R1 and H_R2 both supported:** the recovery state at a glitch predicts its size. This is a state-dependent reservoir signature.
- **H_R1 supported, H_R2 not:** the raw relation is explained by the wait or by the alternating sizes of consecutive large Vela glitches. Grover et al. (2026) note the alternation, and t_th correlates with s_start at 0.74 (V1).
- **H_R1 not supported:** no evidence that the recovery state sets the glitch size.

## Sensitivity runs (declared now; none can change a verdict)
1. **Earliest t_th:** use each pair's `earliest.t_th` where one is given (2010: Akbal et al. 1281; 2016: 781; 2019: GU22 769).
2. **Akbal et al.'s homogeneous set:** only the 15 intervals 1969–2010 from Akbal et al. (2017) Table 1, using their t_th for 2010.
3. **Ending size for the 1991 interval:** the doublet's sum (1034×10⁻⁹) instead of 835×10⁻⁹.
4. **Within-sample reference:** ρ(t_obs, s_end) and ρ(s_start, s_end), reported for context.

## Caveats known now
- The model fits that give t_th use data up to the next glitch, but not the next glitch's size, so the test is not circular.
- t_th comes from three papers with different fitting choices.
- With n = 20, power is modest. A true ρ of 0.4 is detected at one-sided α = 0.05 about 60% of the time.
- Post hoc, after B2/B4: the Fermi-era states (2013 early, 2021 late) motivated asking this.
