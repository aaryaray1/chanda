# B15 results · Frozen-B10 census of 19 young radio-quiet LAT pulsars (2019–2026): 3 testable, 5 uncatalogued glitches that pass the carrier test (J1418−6058 ×3, J1826−1256, J1044−5737); both registered predictions met

**Tier T** (pre-registered). **Status:** run as registered; referee pass pending (see the end).
- Everything beyond the registered runs and score is post hoc and labelled.

**Provenance:**
- **Pre-registration and code freeze:** `../prereg/B15-lat-radio-quiet-census.md` with `../analysis/b15_census.py`, commit `828c02d` (2026-12-22 10:04 CET), before any photon of these pulsars was downloaded. The B10 rule is unchanged since `c9fa51f`.
- **Numbers:**
  - `B15-<pulsar>.json` (registered runs, 19 files);
  - `B15-score.json` (registered score).
- **Post-hoc numbers:** glitch parameters and fine spectra from `../analysis/b15_posthoc_params.py` and `../analysis/b15_posthoc_fine.py`, quoted below. They read only the registered outputs and the stored windows.
- **Data:** MJD 58600–61372 (27 April 2019 to 28 November 2026), 49 windows of 56 d per pulsar, photons within 2°, three LAT queries per pulsar.
- **Deviation (operational only):** the first launch ran three pulsars at once and filled memory. I stopped it at about 10:13, deleted the three partial window stores, and relaunched two at a time at 10:14. Finished downloads were reused; every run then went through unchanged from start to end. Nothing in the analysis differs from the registration.

## Answer
**H_B15-2 (at least one new glitch confirmed by the carrier test): supported, 5 events.**

**H_B15-1 (rate consistency): consistent.** The expected count over the searched pulsars is μ = 3.48 (central 90% Poisson interval 1–7), and 5 events pass the carrier test.

**Only 3 of 19 pulsars were testable.**
- **Searched (3):** J1418−6058 (median H 150; self-test 5/5), J1826−1256 (142; 5/5) and J1044−5737 (35.8; 4/5).
- **Self-test failed (9):** J0359+5414, J1111−6039, J1208−6238, J1429−5911, J1459−6053, J1714−3830, J1954+2836, J1958+2846 and J2238+5903 (each 0–2/5 at median H 31–37). J1044's neighbour in strength, J1459−6053 (36.7), passed only 2/5.
- **Too faint (median H < 30, 7):** J1135−6055, J1522−5735, J1747−2958, J1803−2149, J1844−0346, J1906+0722 and J1932+1916.

The registered prediction expected about 16 glitches if every target were testable. Most of those expected events belonged to faint pulsars (J1111, J1522, J1747), and those could not be searched.

## The five events (registered measurements)
| Pulsar | Epoch range (MJD) | Dates | Δν (µHz) | Δν/ν | Carrier r_post / r_pre | Catalogued? |
|---|---|---|---|---|---|---|
| J1418−6058 | 58768–58880 | Oct 2019 – Feb 2020 | 17.5–17.6 | 1.94–1.95×10⁻⁶ | 6.1 / 4.0 | no |
| J1044−5737 | 58824–58992 | Dec 2019 – May 2020 | 21.6–21.8 | 3.01–3.03×10⁻⁶ | 2.2 / 2.2 | no |
| J1418−6058 | 59664–59776 (likely 59664–59720) | Mar – Aug 2022 | 19.4–19.9 | 2.14–2.20×10⁻⁶ | 3.3 / 3.9 | no |
| J1826−1256 | 60000–60112 | Feb – Jun 2023 | 21.1–21.2 | 2.33–2.34×10⁻⁶ | 5.9 / 6.7 | no |
| J1418−6058 | 60392–60504 (likely 60392–60448) | Mar – Jul 2024 | 16.5–16.7 | 1.83–1.85×10⁻⁶ | 4.3 / 4.9 | no |

- **Δν ranges:** the two values the rule records, the step between adjacent tracked windows (`d_hz`) and the step between the extrapolated tracks (`step_hz`).
- **Carrier test:** it passes at r ≥ 1.5 on both sides. For comparison, real catalogued glitches gave 23–29 and pseudo-events about 1.
- **Catalogued?:** checked against the Jodrell Bank table (2026-11-28), the ATNF table (2026-11-29) and the 3PC timing models. All three 3PC models end before MJD 58600 (J1418: 58194; J1826: 58600; J1044: 58176), so these epochs lie outside every LAT timing solution I know of.
- **Event type:** every event is the rule's `glitch` type with both sides tracked, not `glitch_in_gap` and not an end-zone or start-zone supplement.

## Post-hoc checks
**1. The pulsar's main signal moves, and the old frequency goes quiet.** I computed fine Z²₂ spectra (0.05 µHz steps) for the four windows each side of every event, relative to the last pre-event window's extrapolation.

| Event | Peak before (offset, Z²₂) | Peak after (offset, Z²₂) | Z²₂ at the old frequency after |
|---|---|---|---|
| J1418 2019 | 0 to −0.35 µHz, 58–104 | +17.4 to +17.6 µHz, 46–114 | 8–13 |
| J1044 2020 | 0, 26–38 | +21.6 to +21.8 µHz, 25–42 | 10–13 |
| J1826 2023 | 0 to +0.2 µHz, 78–164 | +20.3 to +21.1 µHz, 61–106 | 8–11 |
| J1418 2024 | 0 to −0.65 µHz, 57–115 | +16.75 to +16.8 µHz, 47–85 | 10–14 |

- **The old frequency after the event:** Z²₂ of 8–14 is the noise level of a 2-harmonic spectrum. This is not a sideband lock, which would leave the carrier in place.
- **J1418 2022:** the last pre-event window is weak (H 43) and gives a poor single-window baseline. The rule's tracked H-test frequencies are clean instead. Against a 5-window fit before the event, the post-event windows sit at +19.55, +19.29, +19.07, +18.84 and +18.67 µHz (H 78–199), a step followed by a slow decline.
- **J1044 2020:** the window in the gap (mid 58907) already peaks at +21.8 µHz but weakly (Z²₂ 19 against 16 at the old frequency). The window ending at MJD 58880 is wholly pre-event, so the glitch most likely fell between MJD 58880 and about 58934 (February–March 2020).

**2. Not exposure aliases.** The steps are 1.44–1.89 day⁻¹ (16.7–21.8 µHz), far from the ±1, ±2 day⁻¹ (11.57, 23.15 µHz) and orbital (43.6, 87.5 µHz) sidebands. In any case, check 1 shows the carrier itself moving.

**3. Glitch parameters.** Linear fits of ν(t) to K = 4 or 8 tracked windows on each side, extrapolated to the epoch, give:

| Event | Δν/ν (K = 4 / 8) | Δν̇/ν̇ (K = 4 / 8) |
|---|---|---|
| J1418 2019 | 1.95 / 1.94×10⁻⁶ | 2.8 / 2.0×10⁻³ |
| J1044 2020 | 3.02 / 3.02×10⁻⁶ | 6.5 / 4.8×10⁻³ (5 pre windows) |
| J1418 2022 | 2.18 / 2.18×10⁻⁶ | 4.4 / 2.4×10⁻³ |
| J1826 2023 | 2.33 / 2.34×10⁻⁶ | 3.9 / 4.6×10⁻³ |
| J1418 2024 | 1.85 / 1.84×10⁻⁶ | 2.4 / 1.4×10⁻³ |

- These are large, Vela-like glitches. The ν̇ changes are of the usual sign (spin-down increases after the glitch) and have the usual few-×10⁻³ size.
- **Δν̇/ν̇ is uncertain:** its K = 4 and K = 8 values differ by up to a factor of 2. Treat it as an order of magnitude.

**4. Consistency with each pulsar's own history (3PC timing models).**
- **J1418−6058:** two large glitches in 2012 and 2014 (GLF0 16.7 and 25.8 µHz), plus a negligible one in 2009. The three new steps (16.7–19.9 µHz) are the same size, at intervals of 868 and 728 d.
- **J1826−1256:** glitches in 2012 (27.3 µHz) and 2018 (11.2 µHz). The new 21.2 µHz step fits.
- **J1044−5737:** no glitch in 2008–2018, so the 2020 event is its first known glitch.

**5. Nothing simultaneous.** The five epochs differ (2019.9, 2020.2, 2022.3, 2023.3, 2024.3), and a clock or ephemeris fault would shift phase rather than step the frequency. Earlier runs on the same pipeline (B13: Crab and Geminga) showed no false event.

**6. Neighbours cannot imitate a step.** Each target has a bright pulsar within the 2° query radius: J1420−6048 (14.66 Hz) for J1418, J1826−1334 (9.85 Hz) for J1826, and J1048−5832 (8.08 Hz) for J1044. Their frequencies differ from the targets' by 0.8–5.6 Hz, about 10⁴–10⁵ times the step sizes, so they cannot enter a search centred on the target. A neighbour's photons only dilute the weights.

## Literature and telegram search (after the run)
- **Searches:** arXiv, OpenAlex and INSPIRE for each pulsar name and for LAT glitch timing since 2019 or 2020; web searches for each name with "glitch" and for ATels.
- **Results:**
  - No report of any of the five events was found.
  - The most relevant recent paper, Cozzolongo et al. (2025), studies only 3PC glitches, and none of these three pulsars appears in it.
  - The web search turned up ATel #16580 (April 2024), about J1048−5832, a different pulsar 1° from J1044−5737. It is unrelated to the J1044 event (2020).
- **Coverage gap:** the ATel site's own search was not used. A report there or in an unindexed source would make an event "published but not catalogued" rather than new.

## Caveats
- **False-event rate.** B13's formal false-event rate for the B10 rule was 0.38–0.76 per pulsar-decade, driven entirely by J0205+6449's two events, which are now more likely real (Liu et al. 2024 data end in 2021; see the glitch list). At that rate, 0.8–1.6 of the 5 events could be false over the 2.1 pulsar-decades searched.
  - The carrier test does not lower this, because J0205's events also passed it.
  - The fine spectra are what make a false event implausible here. The carrier moves by the full step and stays there for at least four windows, while the old frequency drops to noise.
- **J1044−5737 is the weakest:**
  - median H 35.8 and self-test 4/5 (the gate is ≥ 4);
  - carrier r 2.2, close to J1813−1246's 2.3;
  - a window lost at the event.

  Its fine spectra are clear, but recall at this strength is unmeasured. It is listed with the others but flagged.
- **Epoch precision:** epochs are known only to one or two windows (56–112 d). Phase-coherent timing would narrow them.
- **The census is incomplete:** 16 of 19 pulsars were not testable, so glitches in them (about 12 expected from 3PC rates) are unconstrained.

## What next
- **Phase-coherent timing** of J1418−6058, J1826−1256 and J1044−5737 across 2019–2026, to fit GLEP, GLF0, GLF1 and recoveries. This needs a timing package, which this repository cannot install, or a collaborator.
- **A blind forecast for J1418−6058**, which glitches quasi-regularly (intervals 868 and 728 d, sizes 17–20 µHz). Its next glitch would fall around MJD 61150–61300 if the pattern holds, and the tracked frequencies through MJD 61316 show no step yet. A forecast should be registered before the post-61400 data are read, as B14 did for J2021 and CTA 1.
- **Report the events:** an ATel or a short note is the normal route. That is the user's decision.

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
- Cozzolongo et al. (2025). "Search for gamma-ray variability around Fermi-LAT pulsar glitches". *A&A* 702, A60. [arXiv:2601.03939](https://arxiv.org/abs/2601.03939) · [doi:10.1051/0004-6361/202555331](https://doi.org/10.1051/0004-6361/202555331)
- Liu et al. (2024). "Measuring glitch recoveries and braking indices with Bayesian model selection". *MNRAS* 532, 859. [arXiv:2406.09219](https://arxiv.org/abs/2406.09219) · [doi:10.1093/mnras/stae1499](https://doi.org/10.1093/mnras/stae1499)
