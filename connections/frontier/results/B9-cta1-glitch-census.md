# B9 results · Census pilot for uncatalogued glitches in CTA 1 (J0007+7303): one new glitch, one design flaw for bright pulsars

**Tier T** (pre-registered pilot). **Status:** run as registered. Not refereed. The comparison with Yu et al. (2025) was made after scoring.
- **Pre-registration:** `../prereg/B9-cta1-glitch-census.md`, commit `056279a` (15:02), before any photon was downloaded.
- **Code freeze:** `../analysis/b9_census.py`, frozen after the synthetic self-test passed 5 of 5 and before any real window was measured.
- **Numbers:** `B9-results.json`.
- **Data:** 277 688 photons within 2°, MJD 56000–61372, in 95 windows of 56 d. All 95 windows are tracked, with median H 916, so CTA 1 is about 8 times stronger per window than J1023.

## Answer
**The registered rule found four glitches after MJD 56000, none of them in the Jodrell Bank catalogue.**
- **Three were already published.** They match glitches in Yu et al. (2025), whose 15-year LAT timing reports nine CTA 1 glitches up to MJD 60230. The catalogue simply has not added them.
- **The fourth is new, as far as checked.** It is at MJD 60872 ± 28 (July 2025), after Yu et al.'s data end.
- **The rule missed one published glitch it should have caught.** That exposes a flaw for bright pulsars, explained below.

## Detections against Yu et al. (2025, Table 2)
| Yu et al.: epoch (MJD), Δν/ν (10⁻⁹) | B9: epoch (MJD), Δν/ν | Agreement |
|---|---|---|
| 56080(2), 21.5 | — | below B9's 5×10⁻⁷ threshold, as expected |
| 56369(2), 1239 | 56392 ± 28, 1317×10⁻⁹ | match |
| 57381(3), 1065 | 57400 ± 28, 1061×10⁻⁹ | match |
| 58771(3), 435 (1.38 µHz) | 58800 ± 28, 838×10⁻⁹ (2.65 µHz) | same event. B9's window centred at 58772 has H 217 against about 1100 for its neighbours, so it straddles the glitch, which places it in [58744, 58800) as Yu et al. find. The sizes disagree by a factor of 2 (see below). |
| 59000(3), 328 (1.04 µHz) | — | below the 1.6 µHz threshold, as expected |
| **59498(2), 819 (2.59 µHz)** | — | **missed**: a flaw in the rule (below) |
| (after their data end, 60230) | **60872 ± 28, 1132×10⁻⁹ (3.58 µHz)** | **new as far as checked** |

**The new 2025 glitch.**
- **Detected under the registered rule:** two confirming windows, then an 8-window chain with H 930–1379.
- **Clean:** the chain's rms about a cubic is 1.7 nHz.
- **Unambiguous:** in every window near it, the tracked peak is also the global peak.
- **Persistent:** the step measured from the windows on either side is +3.59 µHz and +3.62 µHz one window later.
- **Not reported anywhere checked:** not in the Jodrell Bank table (2026-11-28 copy) and not in Yu et al. A name search of arXiv, OpenAlex and INSPIRE finds only Yu et al. ATel was not searched.

**The 2019 size disagreement, not resolved.**
- **From our windows:** about +3.3 µHz in the first clean post-glitch window, relative to the pre-glitch trend.
- **From Yu et al.:** Δν = 1.38 µHz, with Δν̇/ν̇ = 2.1×10⁻³.
- **A possible cause:** their pre-glitch timing solution ends at MJD 58492, about 280 d before the glitch, so their Δν depends on extrapolating across that gap. That is a possibility only; it has not been checked.

## The flaw: band-edge creep in bright pulsars
The guided band accepts the best peak within ±1 µHz of the extrapolation if its H ≥ 30. For a pulsar with H ≈ 1000, spectral leakage from the true peak just outside the band easily exceeds H = 30 at the band edge.
- **What happened at 59498.** In the window straddling it (centred 59500), the global peak (H 479) lies 1.72 µHz above the accepted band-edge peak (H 128).
- **Creep.** The chain's extrapolation then crept upward, and within two windows it reached the new level, so no glitch was declared. The chain from 2019 to 2025 shows the scar: rms 504 nHz about a cubic, against 2–17 nHz in the other chains. In two more windows (59612, 59668) the tracked peak again differs from the global peak.
- **The effect is one-sided.** Creep can hide a glitch but cannot create one, so the detections stand.
- **The self-test could not catch it.** It ran at J1023-like strength (H ≈ 60), where leakage stays below threshold.

**Fix for the next registration:**
- accept a guided peak only if it is a local maximum inside the band, not on its edge;
- or require it to reach at least half of the global peak's H whenever the global peak lies outside the band;
- run the self-test at the target's real strength.

## What B9 shows
- **Catalogue gap.** The Jodrell Bank catalogue's coverage of radio-quiet LAT pulsars is incomplete. CTA 1 has 7 published glitches after 2010 that it lacks, and J1023 has 2 unpublished ones (B8).
- **Method.** For moderate-strength pulsars, B8's frozen detection rule recovers published glitches above its threshold. For very bright ones it needs the band-edge fix above.
- **Reach.** One new glitch (2025-07) extends the CTA 1 record past the published span.

## Deviations
- **The comparison with Yu et al. is post hoc.** The paper was found by the pre-registered name search after scoring. Its existence changes the framing from "uncatalogued" to "published but not catalogued" for three of the four detections.
- **No forecast test was run,** as registered.

## Sources
- Yu et al. (2025). "Results of 15 yr Pulsar Timing of PSR J0007+7303 with Fermi-LAT". *ApJ* 991, 70. [arXiv:2507.18187](https://arxiv.org/abs/2507.18187)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
