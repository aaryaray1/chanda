# R3 results · Do large glitches alternate in size in pulsars other than Vela?

**Tier T** (pre-registered, out of sample for the Vela pattern). **Status:** run as registered; unrefereed.
- **Pre-registration:** `../prereg/R3-size-alternation-other-pulsars.md`, commit `024fe0a`.
- **Code freeze:** `35812ba` (`../analysis/r3_alternation.py`). **Numbers:** `R3-results.json`.
- **Data:** the 2026-11-20 Jodrell Bank snapshot; large glitches have Δν/ν ≥ 10⁻⁷, with events less than 40 d apart merged. Six pulsars besides Vela have at least 8 large glitches.

## Answer
**Not established.** Large glitches lean towards alternating in size outside Vela, but not significantly. The pooled lag-1 rank autocorrelation is **−0.18**, against a shuffle null of −0.05, one-sided **p = 0.08**.

| Pulsar | Large glitches | Lag-1 ρ | Null mean | One-sided p |
|---|---|---|---|---|
| J0537−6910 | 59 | −0.14 | −0.02 | 0.18 |
| J1341−6220 | 20 | −0.11 | −0.05 | 0.40 |
| J1413−6141 | 10 | +0.20 | −0.11 | 0.82 |
| J1420−6048 | 8 | −0.42 | −0.14 | 0.24 |
| J1740−3015 | 13 | −0.48 | −0.08 | 0.08 |
| J2229+6114 | 8 | −0.48 | −0.14 | 0.19 |

**Registered verdict: H_R3 not supported.** Five of six pulsars lean negative, but none individually reaches p < 0.05, and the pooled test misses.

| Secondary run | Pooled ρ (null) | p |
|---|---|---|
| Vela included | −0.23 (−0.05) | 0.02 |
| No doublet merging | −0.18 (−0.05) | 0.08 |
| All glitches, at least 10, excluding Vela (an update of Carlin & Melatos 2019) | −0.09 (−0.04) | 0.21 |

- **Vela included.** The pooled test is significant only with Vela, which generated the hypothesis, so that run is not a test.
- **All glitches.** With small glitches included, only the Crab stands out: −0.34, p = 0.04, as Carlin & Melatos found (−0.46).

## Reading
- **Suggestive, not established.** Five of the six pulsars lean negative, as do Vela and, with small glitches included, the Crab. That hints at a weak tendency for large glitches to alternate in size, as a reservoir that a large glitch over-drains would produce.
- **Too weak to show.** Out of sample, the effect is not significant with these catalogues.
- **What it means for R2-P.** R2-P's forecast for Vela's next glitch size rests on a pattern that does not reach significance elsewhere. Its 0.64 should be read as optimistic.
- **What would settle it:** more large glitches. J0537−6910 adds several a year, so its lag-1 ρ of −0.14 (n = 59) will tighten fastest.

## Sources
- Carlin & Melatos (2019). "Autocorrelations in pulsar glitch waiting times and sizes". *MNRAS* 488, 4890. [arXiv:1907.09143](https://arxiv.org/abs/1907.09143)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
