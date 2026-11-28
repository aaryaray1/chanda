# R3 · Do large glitches alternate in size in pulsars other than Vela? (pre-registration)

**Registered:** 2026-11-28, before any size autocorrelation was computed for these pulsars. **Motivation (post hoc):** in Vela, consecutive large glitches anti-correlate in size: lag-1 ρ = −0.51 with the 1994 doublet merged (R1 post hoc), as Grover et al. (2026) note. Vela generated the hypothesis, so it is excluded from the primary test.

**Prior art.** Carlin & Melatos (2019) tested consecutive-size autocorrelation in the five pulsars with the most glitches, using all glitches. Only the Crab differed significantly from zero (ρ = −0.46, p = 0.046). Here the test is restricted to large glitches, uses the 2026 catalogue, and pools across pulsars.

## Data (fixed now)
- **Catalogue:** the 2026-11-20 Jodrell Bank snapshot (`data/t01/gTable.html`), parsed by `t01_glitches.parse_jbo`.
- **Large glitches:** Δν/ν ≥ 10⁻⁷. Events less than 40 d apart merge into one, with their sizes summed (the R2-P rule).
- **Pulsars:** every pulsar except Vela (J0835−4510) with at least 8 large glitches after merging.

## Test
- **Statistic:** for each pulsar, the lag-1 Spearman correlation of the size sequence in time order. The pooled statistic is their mean, weighted by the number of consecutive pairs (n − 1).
- **Null:** shuffle each pulsar's sequence independently, 10⁵ times. This gives the null's own negative bias, about −1/(n − 1).
- **H_R3:** the pooled lag-1 ρ is below its null, one-sided p < 0.05. Supported if so; otherwise not supported.

## Declared secondary runs (cannot change the verdict)
1. Vela included.
2. No doublet merging.
3. All glitches, no size cut, in pulsars with at least 10 glitches excluding Vela: an update of Carlin & Melatos with the newer catalogue.
4. Per-pulsar lag-1 ρ with its own permutation p, reported for every pulsar.

## Reading, stated now
- **Supported:** alternation of large-glitch sizes is a general property, not a Vela quirk. That would favour reservoir models in which a large glitch drains more than the recovery refills before the next one.
- **Not supported:** the Vela pattern does not generalise in this sample, and R2-P's premise is Vela-specific at best.
