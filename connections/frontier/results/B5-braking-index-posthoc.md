# B5 · Vela's braking index from its pre-glitch spin-down, 2010–2024 (post hoc)

**Tier T, post-hoc measurement** (not registered; a by-product of B1/B2/B4). **Status:** unrefereed.
- **Code:** `../analysis/b5_braking.py`. **Numbers:** `B5-braking-index-posthoc.json`.
- **Data:** the corrected LAT pipeline (`b1_systematics.py`). The pre-glitch spin-down rate ν̇_pre at each glitch comes from a quadratic fit to the 14-day frequencies over [−150, −7] d, evaluated at the glitch epoch. Errors are white-noise residual bootstraps.

## Answer
**Over 2010–2024, Vela's pre-glitch spin-down rates do not constrain its braking index.** They scatter by 1.3×10⁻¹⁴ Hz s⁻¹ about a straight line, about 17 times their measurement errors. That is as large as fourteen years of secular change for n ≈ 3. A positive braking index appears only when the 2024 point is included.

| Glitch | ν̇_pre (10⁻¹¹ Hz s⁻¹), this work | Grover et al. (2026), Table 1 | Difference |
|---|---|---|---|
| 2010 | −1.554624 ± 0.000034 | — | — |
| 2013 | −1.554035 ± 0.000075 | — | — |
| 2016 | −1.556362 ± 0.000110 | −1.556383(8) | +0.2×10⁻¹⁵ |
| 2019 | −1.556082 ± 0.000140 | −1.555659(4) | −4.2×10⁻¹⁵ |
| 2021 | −1.556486 ± 0.000065 | −1.5550(8) | −15×10⁻¹⁵ |
| 2024 | −1.554111 ± 0.000069 | −1.5530(8) | −11×10⁻¹⁵ |

The 2016 values agree to 2×10⁻¹⁶. The 2021 and 2024 differences are within 2σ of Grover et al.'s quoted errors.

| Epochs | Braking index n = νν̈/ν̇² |
|---|---|
| All six, 2010–2024 | −0.8 ± 1.6 |
| Grover et al.'s four epochs, 2016–2024 | 3.9 ± 2.3 |
| 2016–2021, without 2024 | −0.4 ± 1.2 |
| 2010–2021, without 2024 | −3.2 ± 1.2 |
| Grover et al.'s four table values, unweighted | 6.5 ± 1.1 |

Errors come from the scatter about the fit. Published values for comparison: 2.81 ± 0.12 (Akbal et al. 2017, from model-extrapolated pre-glitch rates since 1994); 2.94 ± 0.55 (Grover et al. 2026); 1.4 ± 0.2 and 1.7 ± 0.2 from earlier fiducial-epoch choices, as quoted by Akbal et al. We could not reproduce 2.94 from Grover et al.'s four table values alone. Their text does not list the epochs used.

## Reading
- **Why the scatter.** A braking index from pre-glitch rates assumes each recovery is complete at the next glitch. Akbal et al. say so explicitly, and Grover et al. note that their estimate "assumes almost a full recovery". B2's model-free check finds end states from −28% to +25% of the glitch step, −3.3 to +1.9×10⁻¹⁴ Hz s⁻¹. That matches the scatter seen here.
- **Where a positive n comes from.** On our values, the 2024 point alone turns n positive. The 2024 glitch ended the 2021 interval, whose recovery overshot by 25%.
- **What it means for the published values.** Akbal et al. extrapolate a fitted recovery model to each glitch epoch over a longer baseline, which can average this scatter. A short-baseline direct estimate cannot, and the agreement with 2.9 on 2016–2024 is driven by one overshooting interval.

## A consequence for B2's model-free check
B2 judges full recovery against the previous glitch's ν̇_pre, which ignores secular spin-down evolution within an interval. With n = 1.4 to 2.9 the reference moves by 2.4–7.3% of the step per interval:

| Interval | B2 state | Corrected, n = 1.4 | Corrected, n = 2.9 |
|---|---|---|---|
| 2010 | −1% | −3% | −7% |
| 2013 | −28% | −30% | −33% |
| 2016 | −2% | −4% | −7% |
| 2019 | −9% | −12% | −16% |
| 2021 | +25% | +22% | +18% |

The pattern survives: 2013 early, 2021 late, the others near full recovery. "Within about 10%" holds in 2 or 3 of 5, depending on n.

## Sources
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
