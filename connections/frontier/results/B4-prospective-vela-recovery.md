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
| Grover et al. (2026), Bayesian (registered in G2-P) | — | centre MJD 61377.7 (2026-12-03); 68% interval 61249–61506 |

The estimate grows with the fit window here too, as B2 found for the past intervals: t₀ = 821, 945, 1056, 1133, 1230, 1255 and 1219 d at D = 300–900.

## What the outcome will say
- **Two camps.** F_B1 and Grover et al. point to this winter, around 2026-12-01. F_full and F_cal point to mid-2027.
- **If Vela glitches this winter:** the raw early-recovery estimate and the Bayesian interval forecast win. B1's early bias would then not apply to this interval.
- **If it glitches around mid-2027:** the forecasts that allow for the slowing recovery win.
- **If it glitches well after 2027:** all recovery-based forecasts lose to a renewal reading. The registered statistical models give a median of 2028-12 (G2-P).

A single interval has no statistical power alone. It is the first genuinely prospective test of the recovery relation with the bias found in B1/B2 in view, and it adds a sixth interval to B1.

## Addendum: the current recovery state (2026-11-28, after registration, before the outcome)
Added after B2's post-hoc checks, so this method was chosen with the past intervals in view. It is not part of the registered set, but the forecast below is committed before the outcome. Code: `../analysis/b4_addendum.py`. Numbers: `B4-addendum.json`.

**Where Vela is now.** Over the last 150 days of data, Vela's spin-down rate is still **23% of the glitch step short** of its pre-glitch value. Past intervals, at their next glitch, stood at:

| Interval | State at the next glitch | State at 931 d (if the interval lasted that long) |
|---|---|---|
| 2010 | −1% | −18% (glitched 216 d later) |
| 2013 | −28% | −42% (glitched 247 d later) |
| 2016 | −2% | — |
| 2019 | −9% | — |
| 2021 | +25% | +20% (glitched 82 d later) |

Three of five past glitches came within about 10% of full recovery, as Akbal et al. (2017) found for all intervals up to 2013. Only 2013 came with more unrecovered than Vela has now. So by the vortex-creep criterion the glitch is not yet due. A glitch this winter would repeat the 2013 pattern.

**F_explin, the decelerating-recovery forecast.** An exponential-plus-linear fit to the 931 days of post-glitch data (decay time at the 3000-d grid edge, so effectively a slow, nearly quadratic slowing) regains the pre-glitch spin-down at **1147 d: MJD 61577, 2027-06-20**. A moving-block bootstrap gives 2027-05-28 to 2027-08-14 (16th–84th percentile). That range is too narrow, because the residuals are correlated.

**Backtest at the same data length (post hoc).** The same method applied to past intervals, using at most 931 days of each:
- the three intervals that lasted longer than 931 d give errors of 0.12 (2010), 0.73 (2013) and 0.49 (2021); only 2010 beats the baseline;
- 2016 and 2019 ended before 931 d, so their fits use the whole interval (errors 0.08 and 0.02) and are not forecasts.

So F_explin is weak evidence. It is recorded because it can be scored, and the scorer reports its error alongside the registered forecasts.

**A pattern worth testing: mini-glitches (post hoc, exploratory).** The catalogue lists two tiny Vela glitches since 2010: MJD 56922 (Δν/ν = 0.4×10⁻⁹) in the 2013 interval and MJD 59479 (0.2×10⁻⁹) in the 2021 interval. Those are exactly the two intervals that broke the full-recovery pattern (−28% and +25%). The three intervals without one glitched within 10% of full recovery.
- **Chance:** one in ten (two intervals picked from five), and the pattern was noticed after seeing the data.
- **Completeness:** Vela never rises at Jodrell Bank, so its catalogue entries come from other observatories' reports. Tiny glitches in the other intervals may simply be unreported. These LAT data cannot check that. A step search on the 14-day frequencies (`../analysis/b4_stepscan.py`) does not see the catalogued 4.5 nHz step at MJD 56922 (fitted −1.6 nHz, z = −0.3), while noise makes apparent steps of 7–20 nHz in every interval. Checking completeness needs phase-coherent radio timing.
- **Direction:** one interval glitched early, the other late, so a mini-glitch does not set the direction.
- **Are they glitches?** Grover et al. (2026) caution that some reported small Vela glitches may be timing noise. They also find that Vela's size–interval correlation for large glitches breaks when small glitches are included.
- **An alternative for 2013:** Akbal et al. (2017) explain the early 2016 glitch by a persistent spin-down shift at the 2013 glitch, with no mini-glitch needed.

**The falsifiable statement.** No mini-glitch is catalogued in the current interval. If Vela behaves as it did in the three clean intervals, its next large glitch comes while the fitted recovery is within 10% of complete: **2027-03-02 to 2027-10-06** (bootstrap edges 2027-02-13 to 2027-04-07 and 2027-09-06 to 2027-12-21). A glitch before March 2027, which F_B1 and Grover et al. favour, would contradict it, unless an unreported mini-glitch came first. The scorer reports whether the glitch fell in this window.

## Sources
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
