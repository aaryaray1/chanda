# B9 results · Census pilot for uncatalogued glitches in CTA 1 (J0007+7303): one new glitch, and a detection rule that needs fixing for bright pulsars

**Tier T** (pre-registered pilot). **Status:** run as registered. Refereed on 2026-11-29 ("needs revision") and revised here.
- **What was registered:** the detections, the fold-ν̇ changes and the catalogue checks.
- **What is post hoc:** everything else. That covers the comparison with Yu et al. (2025), the step and persistence checks, the comparison of tracked with global peaks, the epoch localisation from the H dip, the diagnosis of the miss, and the band-edge rescoring.
- **Pre-registration:** `../prereg/B9-cta1-glitch-census.md`, commit `056279a` (15:02), before any photon was downloaded.
- **Code freeze:** `../analysis/b9_census.py`, frozen after the synthetic self-test passed 5 of 5 and before any real window was measured. The self-test ran at median H ≈ 56, about half J1023's strength.
- **Numbers:** `B9-results.json` (registered) and `B9-posthoc.json`.
- **Data:** 277 688 photons within 2°, MJD 56000–61372. The 95 windows of 56 d hold 275 043 photons and end at MJD 61320.
  - All 95 windows lie on a tracked chain, and the median H is 916, about 8 times J1023's.
  - In 4 windows the tracked peak is not the global peak: 59108, 59500, 59612 and 59668.

## Answer
**The registered rule found four glitches after MJD 56000. None is in the Jodrell Bank catalogue, and none is in the ATNF glitch table, which lists only CTA 1's 2009 glitch.**
- **Three were already published.** They are among the nine CTA 1 glitches in Yu et al. (2025), whose LAT timing runs to MJD 60241. Yu et al. say four of those nine were already in 3PC (Smith et al. 2023).
- **The fourth is new, as far as checked.** It is at MJD 60872 ± 28 (July 2025), after Yu et al.'s data end.
- **The rule missed one published glitch above its threshold.** The cause is a flaw in the rule that shows up in bright pulsars (below).

## Detections against Yu et al. (2025, Table 2)
| Yu et al.: epoch (MJD), Δν (µHz) | B9 registered: epoch (MJD), Δν (µHz) | Step from the trend on each side (post hoc, µHz) | Notes |
|---|---|---|---|
| 56080(2), 0.068 | — | — | below the 1.6 µHz threshold |
| 56369(2), 3.92 | 56392 ± 28, 4.17 | 3.9–4.0 | same event. The registered step is inflated: the last pre-glitch window straddles the glitch, and the rule extrapolates from it. |
| 57381(3), 3.37 | 57400 ± 28, 3.36 | 3.36 | match |
| 58771(3), 1.38 | 58800 ± 28, 2.65 | 2.5–2.6 | same event, but Yu's epoch is 1 d outside the registered half-width (see "Epochs") |
| 59000(3), 1.04 | — | — | below threshold. It was absorbed into the chain (accepted at +0.98 µHz inside the ±1 µHz band) |
| **59498(2), 2.59** | — | — | **missed** (below) |
| (after their data end) | **60872 ± 28, 3.58** | 3.57–3.59 | **new as far as checked** |

**The new 2025 glitch** (the checks are post hoc):
- **Unambiguous peaks.** In every window from 59724 to 61292, the tracked peak is also the global peak.
- **A persistent step.** Fitting the windows from 59724 to 60844 gives a step of +3.58 µHz at 60900 and +3.57 µHz at 60956.
- **A clean chain afterwards:** 8 windows (including the two confirming ones), H 930–1379, rms 1.7 nHz about a cubic.
- **Not reported anywhere checked.** It is not in the Jodrell Bank table (2026-11-28 copy) or the ATNF glitch table, and it falls after Yu et al.'s data. A name search of arXiv, OpenAlex and INSPIRE finds Yu et al. and four papers that are not timing papers. ATel was not searched.

**The 2019 size disagreement looks like an inconsistency inside Yu et al.** (post hoc; found by the referee and checked here):
- **Where B9 and Yu agree.** B9's window frequencies agree with five of Yu's six post-2012 Table 1 timing solutions, to within 0.06 µHz on average.
- **Where they don't.** Against Yu's 57387–58492 solution, they sit a constant 1.45 µHz low (range 1.43–1.46, over 20 windows).
- **What Yu's own Table 1 implies.** Taken at face value, it gives Δν ≈ 4.9 µHz at 57381, against 3.37 in their Table 2, and ≈ 1.1 µHz at 58771. Removing the constant offset gives ≈ 2.5 µHz at 58771, which matches B9.
- **So the 2019 glitch is probably about 2.5 µHz** (Δν/ν ≈ 8×10⁻⁷), not 1.38 µHz. This has not been confirmed with Yu et al.

**Epochs.** In 3 of the 4 detections, the last window accepted before the glitch has low H, which means it straddles the glitch. So the registered midpoint ± 28 d is not a conservative bound; Yu's 58771 lies 1 d outside B9's 58800 ± 28. The low-H window (58772, H 217 against about 1100 for its neighbours) places the glitch in [58744, 58800), consistent with Yu. That localisation is post hoc.

**Fold-ν̇ changes (registered output; uninformative).** Across the four glitches, the fold ν̇ moves −3.762 → −3.612, none, −3.662 → −3.612, and none (units of 10⁻¹² Hz s⁻¹). The grid step, 5×10⁻¹⁴, is 7–25 times Yu's Δν̇, so these changes say nothing about the glitches.

## How 59498 was missed
- **The rule tries the continuation band first.** Any peak with H ≥ 30 within ±1 µHz of the extrapolation wins, even when a far stronger peak sits in the glitch band.
- **At 59500**, the window straddling the glitch, the accepted peak lay +0.85 µHz from the prediction, at the edge of the ν̇ grid (k = +10). The global peak (H 479) lay +2.57 µHz from the prediction, inside the glitch band.
- **The two-point extrapolation then amplified the error.** Window 59556 was accepted at +0.90 µHz, and 59612 (again at the ν̇-grid edge) and 59668 were mis-tracked. The chain recovered at 59724.
- **No glitch was declared.** The 2019–2025 chain carries the scar: rms 504 nHz about a cubic, against 2–17 nHz in the other chains.
- **A dead zone.** Steps of 1.0–1.6 µHz are neither absorbed by the ±1 µHz band nor eligible as glitches.
- **The self-test could not catch this.** It ran at about 1/16 of CTA 1's strength.

**Post-hoc rescoring with a band-edge guard** (`../analysis/b9_posthoc.py`, `B9-posthoc.json`). Guided peaks within 0.3 µHz of a band edge were rejected, and the stored windows rescored.
- **59498 is now detected,** at 59528 ± 28. That is 30 d from Yu's epoch, again because of a straddling window.
- **But the step is 3.34 µHz.** The chain had already lost lock after the 1.04 µHz glitch at 59000, so eight windows go untracked and the two steps merge into one.
- **The other detections are unchanged.**

**What the next registration needs** (now implemented and calibrated as B10, `B10-detection-rule.md`):
- reject peaks at the edge of either the ν or the ν̇ grid;
- prefer a much stronger global peak inside the glitch band over a weak continuation peak;
- extrapolate from at least three windows, and skip windows that straddle a glitch;
- re-anchor after a loss of lock;
- run the self-test at the target's real strength.

## What B9 shows
- **The catalogues miss CTA 1's recent glitches.** The Jodrell Bank catalogue lacks 7 of Yu et al.'s published glitches after 2010 (one of them, 55419, is only 1.4σ), and the ATNF glitch table lacks 8. With B8's two J1023 glitches, this shows radio-quiet LAT pulsars can be poorly covered. Two pulsars do not establish how general that is.
- **The method works only with fixes.** B8's frozen rule found the large CTA 1 glitches it was built for, but its step sizes and epochs carry a straddling-window bias. In a bright pulsar it can miss a glitch.
- **One new glitch,** in July 2025, extends CTA 1's record beyond the published span.

## Deviations
- **The Yu et al. comparison is post hoc.** The paper was found by the registered name search after scoring. It changes the framing from "uncatalogued" to "published but not catalogued" for three of the four detections.
- **"Run as registered" applies to the detections, the fold-ν̇ output and the catalogue checks only.** The rest is post hoc, as listed in the header.
- **No forecast test was run,** as registered.

## Sources
- Yu et al. (2025). "Results of 15 yr Pulsar Timing of PSR J0007+7303 with Fermi-LAT". *ApJ* 991, 70. [arXiv:2507.18187](https://arxiv.org/abs/2507.18187)
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
