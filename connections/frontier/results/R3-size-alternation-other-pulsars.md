# R3 results · Do large glitches alternate in size in pulsars other than Vela?

**Tier T** (pre-registered, out of sample for the Vela pattern). **Status:** run as registered; refereed on 2026-11-28 ("needs revision", prose only). The frozen code reproduces byte for byte, and the verdict stands.
- **Pre-registration:** `../prereg/R3-size-alternation-other-pulsars.md`, commit `024fe0a`.
- **Code freeze:** `35812ba` (`../analysis/r3_alternation.py`). **Numbers:** `R3-results.json`. **Post hoc:** `R3-posthoc.json`, from `../analysis/r3_posthoc.py`.
- **Data:** the 2026-11-20 Jodrell Bank snapshot. Large glitches have Δν/ν ≥ 10⁻⁷, and events less than 40 d apart merge. Six pulsars besides Vela have at least 8 large glitches.
- **Statistic:** the lag-1 Spearman correlation of a pulsar's size sequence, ranked once over the whole sequence. The pooled value weights pulsars by their number of pairs; J0537−6910 carries 52% of the weight.

## Answer
**Not established.** The pooled lag-1 rank autocorrelation is **−0.18**, against a shuffle null of −0.05, one-sided **p = 0.08**.

| Pulsar | Large glitches | Lag-1 ρ | Null mean | One-sided p |
|---|---|---|---|---|
| J0537−6910 | 59 | −0.14 | −0.02 | 0.18 |
| J1341−6220 | 20 | −0.11 | −0.05 | 0.40 |
| J1413−6141 | 10 | +0.20 | −0.11 | 0.82 |
| J1420−6048 | 8 | −0.42 | −0.14 | 0.24 |
| J1740−3015 | 13 | −0.48 | −0.08 | 0.08 |
| J2229+6114 | 8 | −0.48 | −0.14 | 0.19 |

**Registered verdict: H_R3 not supported.** No individual pulsar is significant, as expected: at n = 8 a pulsar needs ρ ≤ −0.72 for p < 0.05.

| Secondary run | Pooled ρ (null) | p |
|---|---|---|
| Vela included | −0.23 (−0.05) | 0.02 |
| No doublet merging | identical to the primary: no merges occur outside Vela | 0.08 |
| All glitches, at least 10, excluding Vela (no merging) | −0.09 (−0.04) | 0.21 |

- **Vela included.** Vela generated the hypothesis, so that run is not a test.
- **All glitches.** The Crab is the most negative pulsar: −0.34, one-sided p = 0.04, not corrected for nine pulsars. That matches Carlin & Melatos's like-for-like all-glitch value of −0.35 (p = 0.11). Their −0.46 excludes the four pre-1982 glitches. In this run, 3 of 9 pulsars are positive.

## Robustness (post hoc)
The p = 0.08 sits in a range that nearby analyst choices span from 0.03 to 0.73. The data cannot decide.

| Size cut (×10⁻⁹) | 50 | 80 | 90 | **100** | 110 | 120 | 150 | 200 | 300 |
|---|---|---|---|---|---|---|---|---|---|
| Pooled p | 0.11 | 0.14 | 0.12 | **0.08** | 0.05 | 0.03 | 0.11 | 0.73 | 0.17 |

One J0537−6910 pair sits exactly on the 40-d merge boundary: MJD 54538 and 54578, with epoch errors of ±4–5 d. The registered rule is "less than 40 d", so the pair stays separate. Merging it would give a pooled ρ of −0.23 and p = 0.03.

## Prior art (added after registration)
- **Carlin & Melatos (2019),** all glitches, five pulsars. Only the Crab was significant. For the pulsars shared here they found no negative lean:

| Pulsar | ρ, all glitches |
|---|---|
| J0537−6910 | +0.08 (p = 0.51) |
| J1740−3015 | +0.02 (p = 0.75) |
| J1341−6220 | +0.06 (p = 0.62) |
| Vela | −0.16 (p = 0.64) |

  J0537−6910's all-glitch ρ has since moved to −0.15, with 26 more glitches.
- **Fuentes et al. (2019),** eight prolific pulsars with at least 10 glitches each, already reported the "mostly negative" pattern. Their correlation between successive glitch sizes is negative in Pearson r for all 8 and in Spearman ρ for 5. They concluded that these are "generally not significant in individual pulsars, but they are negative for most cases, suggesting some (weaker) relation". They did not correct for the null's negative bias of about −1/(n − 1).
- **What R3 adds.** A pooled test that does correct for that bias. It shows the "mostly negative" pattern is largely that bias plus a modest excess of about −0.13.
- **The Vela motivation.** Grover et al. (2026) describe the alternation only qualitatively, as "particularly evident in the last 10 glitches", and count the 1994 doublet as two. The −0.51 is R1's figure, with the doublet merged.

## Reading
- **Registered reading:** *the Vela pattern does not generalise in this sample, and R2-P's premise is Vela-specific at best.*
- **Post hoc: the five negative pulsars add no new evidence.** Five of six pulsars fall below their null means. That happens by chance with probability 0.12, and it is the pooled test seen again, not separate evidence.
- **Post hoc: what reservoir models allow.** State-dependent Poisson reservoir models allow only a weak negative size autocorrelation, |ρ| ≲ 0.1 (Carlin & Melatos 2019). So a weak lean would fit them, but nothing here requires one.
- **What would settle it: decades of data.** J0537−6910 adds about 2.8 large glitches a year. At its observed excess, 80% power needs roughly 400 of them. The six-pulsar pool reaches 80% power in about 50 years.

## Data notes
- **J0537−6910** has an RXTE-to-NICER gap that is counted as one consecutive pair. Cutting it moves ρ from −0.139 to −0.138.
- **J2229+6114**'s last glitch (MJD 61071) is an unpublished catalogue measurement. Dropping it gives −0.40, and a pooled ρ of −0.175.
- **J1341−6220**'s last two catalogue glitches have no size and are dropped.
- **Ties:** at n = 8, exact ties at the observed value move p by at most 0.002.

## Sources
- Carlin & Melatos (2019). "Autocorrelations in pulsar glitch waiting times and sizes". *MNRAS* 488, 4890. [arXiv:1907.09143](https://arxiv.org/abs/1907.09143)
- Fuentes et al. (2019). "Glitch time series and size distributions in eight prolific pulsars". *A&A* 630, A115. [arXiv:1907.09887](https://arxiv.org/abs/1907.09887)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
