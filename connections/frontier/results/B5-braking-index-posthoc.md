# B5 · Vela's braking index from its pre-glitch spin-down, 2010–2024 (post hoc)

**Tier T, post-hoc measurement** (not registered; a by-product of B1/B2/B4). **Status:** refereed on 2026-11-28 ("needs revision"; every number reproduced, the prose overstated) and revised here.
- **Code:** `../analysis/b5_braking.py`. **Numbers:** `B5-braking-index-posthoc.json`.
- **Data:** the corrected Fermi-LAT pipeline (`b1_systematics.py`), LAT only. The pre-glitch spin-down rate ν̇_pre at each glitch comes from a quadratic fit to the 14-day frequencies over [−150, −7] d, evaluated at the glitch epoch.
- **Errors:** white-noise residual bootstraps, 3–14×10⁻¹⁶ Hz s⁻¹. Changing the fit window or estimator moves each value by 1–6×10⁻¹⁵ (the referee's seven variants), so that is the real per-point uncertainty.

## Answer
**Over 2010–2024, Vela's pre-glitch spin-down rates do not constrain its braking index, and we claim no tension with the published n ≈ 2.8–2.9.**
- **The scatter.** About a straight line, the six values scatter with an rms of 1.25×10⁻¹⁴ Hz s⁻¹. That is about 17 times the white-noise errors, and 2–10 times the window-to-window systematics. It equals about six years of secular change for n ≈ 3. The whole 2010–2024 secular change at n ≈ 3 is 2.8×10⁻¹⁴, about the peak-to-peak spread of the residuals.
- **The fits.** With four to six points and non-random residuals, the formal errors are rough. The table gives degrees of freedom and Student-t 68% errors.

| Glitch | ν̇_pre (10⁻¹¹ Hz s⁻¹), this work | Grover et al. (2026), Table 2 (radio) | Difference (10⁻¹⁵) |
|---|---|---|---|
| 2010 | −1.554624 ± 0.000034 | — | — |
| 2013 | −1.554035 ± 0.000075 | — | — |
| 2016 | −1.556362 ± 0.000113 | −1.556383(8) | +0.2 |
| 2019 | −1.556082 ± 0.000144 | −1.555659(4) | −4.2 |
| 2021 | −1.556486 ± 0.000065 | −1.5550(8) | −15 |
| 2024 | −1.554111 ± 0.000069 | −1.5530(8) | −11 |

**How the two datasets compare.**
- **Agreement.** 2016 agrees to 2×10⁻¹⁶. Both datasets show the 2021→2024 rise (+2.4 here, +2.0×10⁻¹⁴ in Grover et al.), the one independent confirmation of the point that drives a positive n.
- **Disagreement.** The other differences are large against our white-noise errors (3σ in 2019, 16–23σ in 2021 and 2024), but within the window systematics and within 2σ of Grover et al.'s quoted errors for 2021 and 2024. Their 2019 value has a quoted error of 4×10⁻¹⁷, which our value misses by far more.
- **Shape.** Grover et al.'s values rise monotonically from 2016 to 2024. Ours dip in 2021.

| Epochs | n = νν̈/ν̇² | Degrees of freedom | Student-t 68% error |
|---|---|---|---|
| All six, 2010–2024 | −0.8 ± 1.6 | 4 | ± 1.8 |
| The four glitches in Grover et al.'s Table 2 (2016–2024) | 3.9 ± 2.3 | 2 | ± 3.1 |
| 2016–2021, without 2024 | −0.4 ± 1.2 | 1 | ± 2.3 |
| 2010–2021, without 2024 | −3.1 ± 1.2 | 3 | ± 1.4 |
| Grover et al.'s four Table 2 values, unweighted | 6.5 ± 1.1 | 2 | — |

**Robustness.**
- **Fit window.** Quadratic windows of [−150, −21], [−100, −7] and [−60, −7] d give −0.7 to −1.3 for all six, +2.3 to +4.5 for 2016–2024, and −3.1 to −3.3 for 2010–2021. The referee's seven variants, including linear and longer fits, give −0.4 to −1.3, +2.3 to +4.6 and −2.7 to −3.3.
- **Leave one out.** Dropping 2024 moves the all-six value from −0.8 to −3.1. Dropping any other epoch gives −0.1 to −0.9.
- **Where a positive n comes from.** For the primary estimator, every subset of three or more epochs with n > 0 includes 2024. Some pairs without 2024 are positive: 2010→2013 gives 2.7, 2016→2019 gives 1.9. The [−100, −7] d window also gives +0.4 for 2016–2021.

## Comparison with published values
- **Akbal et al. (2017): 2.81 ± 0.12.** They fit a straight line to the spin-down rates at the end of each interval, "between the years 1969-2013". The rates are observed where timing reaches the next glitch, and extrapolated with constant Ω̈ only across data gaps. Their error is "propagated from the errors in our long term fit".
  - **Why theirs is tighter (a conjecture).** Their lever arm is about four times ours. With our scatter, their sample would give an error of about ±0.4. Their tighter ±0.12 suggests a smaller scatter in their points, or errors that are not scatter-based, or both.
- **Grover et al. (2026): 2.94 ± 0.55.** Their method is "linear fitting of frequency first derivative measurements just before glitch epochs".
  - **What we could check.** Their four Table 2 values give 6.5 unweighted and about 5.0 weighted by the quoted errors. Pairs of them give 3.9–10.6.
  - **So their 2.94 must use other points.** Perhaps their local-timing ν̇ measurements, or more glitches; three of their Table 2 values come from earlier papers. We do not suggest an error, only that we cannot reproduce the number from the table alone.
- **Earlier values.** Lyne et al. (1996) found 1.4 ± 0.2, and Espinoza et al. (2017) found 1.7 ± 0.2 with a glitch-template method. Akbal et al. attribute the difference from theirs to the choice of fiducial epoch.

## Reading
- **Pre-glitch rates assume relaxed ends.** Akbal et al. take each recovery to be complete just before the next glitch, and Grover et al. note that their estimate "assumes almost a full recovery". If the end states vary, the pre-glitch rates scatter.
- **This is not an independent confirmation of B2.** B2's end state for an interval is the local ν̇ slope over its last 150 d minus the previous ν̇_pre. B5's next ν̇_pre comes from a quadratic fit to the same windows. So "B2's end states match B5's scatter" is close to an identity.
- **The data cannot separate the possible causes.** Besides incomplete or overshooting recovery:
  - **Persistent shifts.** Akbal et al.'s Models 2 and 3 propose them for some Vela glitches. A Crab-like persistent shift at every glitch would lower the apparent n by about 2.
  - **Red timing noise.**
  - **Estimator systematics,** at the 1–6×10⁻¹⁵ level.

## Consequences for B2's model-free check
- **B2's reference is itself an end state.** B2 judges full recovery against the previous glitch's ν̇_pre, which was measured at the end of the previous interval, inside its own slowing recovery. So B2's state measures the change in end state between consecutive glitches, not an absolute recovery level.
  - **No absolute version.** The secular line's intercept is unknown, so an absolute version is not model-free. Against an n = 2.81 line with a free intercept, ν̇_pre sits at +20, +17, −11, −14, −26 and −1% of each step at the 2010 … 2024 glitches.
- **Secular drift.** Allowing for secular spin-down moves the reference within each interval. Evaluated at the centre of B2's end windows, 76–86 d before each next glitch:

| Interval | B2 state | Corrected, n = 1.4 | Corrected, n = 2.9 | End state from B5's estimator (n = 0) |
|---|---|---|---|---|
| 2010 | −1% | −3% | −6% | +6% |
| 2013 | −28% | −30% | −33% | −20% |
| 2016 | −2% | −4% | −6% | +3% |
| 2019 | −9% | −12% | −15% | −5% |
| 2021 | +25% | +22% | +19% | +32% |

- **What is robust:** 2013 glitched early and 2021 late, in every variant.
- **What is not:** "within about 10%". It holds in 3 of 5 with no secular correction and in 2 of 5 for n = 1.4–2.9. The estimator moves the states by 3–9 points, as much as the drift.

## Sources
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
- Lyne et al. (1996). "Very low braking index for the Vela pulsar". *Nature* 381, 497. [doi:10.1038/381497a0](https://doi.org/10.1038/381497a0)
- Espinoza et al. (2017). "New long-term braking index measurements for glitching pulsars using a glitch-template method". *MNRAS* 466, 147. [arXiv:1611.08314](https://arxiv.org/abs/1611.08314)
