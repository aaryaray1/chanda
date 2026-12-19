# S6b · Sunspot trend against heliospheric current-sheet tilt as 12-month predictors of monthly φ (pre-registration)

**Registered:** 19 December 2026, before downloading the tilt series. The code (`../analysis/s6b_tilt.py`) is committed with this file.

**What I have seen:** S6's results (the sunspot-trend model beats persistence at 6, 12 and 24 months) and Mishra & Tyagi's (2026) abstract (no significant skill with heliospheric predictors, including tilt, for monthly neutron-monitor rates). I have not seen the WSO tilt data.

**Why.** S6 left open whether the difference from Mishra & Tyagi comes from the predictors. The current-sheet tilt is the classic driver of drift-dominated modulation. If it forecasts φ 12 months ahead as well as the sunspot trend does, the predictors are not the explanation.

## Data
- **Tilt:** Wilcox Solar Observatory tilt angles per Carrington rotation (`http://wso.stanford.edu/Tilts.html`, saved to `../data/s/` by `s6b_tilt.py fetch`).
  - Primary: the "classic" line-of-sight model, average of north and south (`L_av`). Secondary: the radial model (`R_av`), via `--tilt R_av`.
  - Each rotation is assigned to the month of its start date; months with two rotations average them.
- **φ:** Oulu `Phi_Table_2017`. **Sunspots:** SILSO V2. The same as S6.

## Models (all S6 conventions: issue month t, target φ(t+h), rolling origin with u + h ≤ t, at least 120 training pairs, Gaussian σ = residual SD)
| Model | Predictors |
|---|---|
| MS | φ̄₃(t), R₁₂(t), R₁₂(t−12) (S6's model) |
| MT | φ̄₃(t), T₁₂(t), T₁₂(t−12), where T₁₂ is the mean tilt over the 12 months ending at t |
| MST | φ̄₃(t) plus both pairs |
| P | persistence φ(t), as in S6 |

- All four models are scored on the same issue months: those where the tilt history (24 months) and the training minimum are satisfied, so roughly from the late 1980s.
- **Primary horizon:** 12 months. Secondary: 6 and 24 months.

## Hypotheses (h = 12; 24-month block bootstrap, 10,000 resamples, seed 20261219)
- **H_S6b-1:** sunspots beat tilt: mean ΔCRPS(MS − MT) < 0. *Clearly* if the interval lies below 0.
- **H_S6b-2:** tilt adds to sunspots: ΔCRPS(MST − MS) < 0.
- **H_S6b-3:** tilt alone beats persistence: ΔCRPS(MT − P) < 0.

**Predictions (stated now):**
- H_S6b-1: not clearly either way, since both track the solar cycle.
- H_S6b-2: supported but not clearly.
- H_S6b-3: clearly supported. If so, the difference from Mishra & Tyagi would lie in the target (φ against count rate) or the method rather than in the predictor.

## Limitations
- **Coverage:** the tilt series starts in 1976, so the scored period (about 1988–2024) is shorter than S6's.
- **Tilt model:** classic and radial tilts differ, and the radial one is secondary only.
- **Hindsight:** the model forms are fixed from S6, which was known.
