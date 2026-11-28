# R2-P · Will Vela's next large glitch be smaller? A prospective test of size alternation (pre-registration)

**Registered:** 2026-11-28, before the forecast numbers below were computed. **Motivation, post hoc:** R1 found that consecutive large Vela glitches alternate in size (ρ = −0.49, two-sided p = 0.034 on 19 pairs), as Grover et al. (2026) note. That was found after looking. This turns it into a forecast that the next glitch can check.

## Data (fixed now)
- **Glitches:** all Vela glitches with Δν/ν ≥ 10⁻⁷ in the 2026-11-20 Jodrell Bank snapshot (`data/t01/gTable.html`), through the 2024-04-29 glitch (MJD 60429.9).
- **Doublet rule:** events less than 40 d apart merge into one, at the first epoch, with their sizes summed (the 1994 doublet becomes 1034×10⁻⁹).
- **Pairs:** consecutive pairs (s_k, s_k+1) in log size.

## Forecasts (computed by `analysis/r2p_size_forecast.py` in the next commit)
| Name | Forecast for the next large glitch |
|---|---|
| **F_alt** | P(s_next < the median of all past sizes), estimated as (m + 1)/(n + 2). Here n counts past pairs whose first size is on the same side of the median as the 2024 glitch, and m counts those whose second size fell below the median. |
| **F_reg** | Point forecast: OLS of ln s_k+1 on ln s_k, evaluated at the 2024 size. |
| **Baseline B_med** | Point forecast: the median past size. P(below median) is the past fraction below it (about 0.5). |

## Scoring (when the next Vela glitch with Δν/ν ≥ 10⁻⁷ is catalogued; the same trigger as B4)
- **Binary:** log score of F_alt against B_med's probability, for whether s_next < the median.
- **Point:** |ln(F_reg / s_next)| against |ln(B_med / s_next)|.
- **One event has no power on its own.** The result is recorded as a single scored outcome and adds one pair to the alternation sample.
