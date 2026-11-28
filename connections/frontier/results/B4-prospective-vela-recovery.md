# B4 · Registered forecasts of Vela's next glitch from its post-2024 recovery

**Tier T, prospective** (registered before the outcome). **Status:** forecasts committed and open.
- **Registration:** `../prereg/B4-prospective-vela-recovery.md`, commit `3918d50`, made before any photon after MJD 60270 was downloaded.
- **Forecasts:** `B4-forecasts.json`, commit `c62eac3`, computed by `../analysis/b4_prospective.py`.
- **Scoring:** `../analysis/score_registered.py run` scores them automatically once the next Vela glitch is catalogued.

## Data
- **Photons:** LAT photons within 1° of Vela from MJD 60270 to 61372 (2026-11-28).
- **Coverage:** 78 fourteen-day windows: 11 before the 2024-04-29 glitch (MJD 60429.9) and 67 after, up to 931 d post-glitch. The pulse is detected in every window, with H ≥ 5880.
- **Pipeline:** the corrected one (`b1_systematics.py`): true position with proper motion, centroid epochs, duplicate photons removed.

## The forecasts
| Forecast | t₀ (d after the glitch) | Predicted epoch |
|---|---|---|
| **F_B1**, linear recovery from the first 400 d | 945 | MJD 61375 (**2026-12-01**) |
| **F_full**, linear recovery from all 931 d | 1203 | MJD 61633 (**2027-08-16**) |
| **F_cal**, 1.24 × F_B1, corrected by B1's historical lag | 1172 (range 1049–1853) | MJD 61602 (**2027-07-16**); range 2027-03-15 to 2029-05-27 |
| Baseline: geometric mean of earlier intervals | 847 | MJD 61277 (2026-08-25), **already passed** |
| Baseline: arithmetic mean | 1007.5 | MJD 61437 (2027-02-01) |
| Grover et al. (2025), Bayesian (registered in G2-P) | — | centre MJD 61377.7 (2026-12-03); 68% interval 61249–61506 |

The estimate grows with the fit window here too, as B2 found for the past intervals: t₀ = 821, 945, 1056, 1133, 1230, 1255 and 1219 d at D = 300–900.

## What the outcome will say
- **Two camps.** F_B1 and Grover et al. point to this winter, around 2026-12-01. F_full and F_cal point to mid-2027.
- **If Vela glitches this winter:** the raw early-recovery estimate and the Bayesian interval forecast win. B1's early bias would then not apply to this interval.
- **If it glitches around mid-2027:** the forecasts that allow for the slowing recovery win.
- **If it glitches well after 2027:** all recovery-based forecasts lose to a renewal reading. The registered statistical models give a median of 2028-12 (G2-P).

A single interval has no statistical power alone. It is the first genuinely prospective test of the recovery relation with the bias found in B1/B2 in view, and it adds a sixth interval to B1.

## Sources
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
