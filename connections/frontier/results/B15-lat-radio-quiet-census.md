# B15 results · Frozen-B10 census of 19 young radio-quiet LAT pulsars (2019–2026): 3 testable, 5 uncatalogued glitches that pass the carrier test (J1418−6058 ×3, J1826−1256, J1044−5737); both registered predictions met

**Tier T** (pre-registered). **Status:** run as registered; refereed 2026-12-22 ("needs revision") and revised here, with B16 results added.
- **What the referee found:**
  - My J1044 calibration statements were wrong and selective.
  - I had missed an independent X-ray frequency for J1418 (Park et al. 2023) and an unreported J1418 spin-up before the search window. B17 later showed that the spin-up was mostly the 3PC model's WAVE terms plus one 13.3 µHz glitch in 2018.
  - I had proposed a forecast window that the data in hand already contradict.
  - Check 5 contained a physics error.
  - Check 1 used a glitch-containing window as its baseline for two events.
  - I had presented a post-hoc expected count as registered.
- **What the referee confirmed:** every registered number, the score code against the registration, and the code freeze.
- Everything beyond the registered runs and score is post hoc and labelled.

**Provenance:**
- **Pre-registration and code freeze:** `../prereg/B15-lat-radio-quiet-census.md` with `../analysis/b15_census.py`, commit `828c02d` (2026-12-22 10:04 CET), before any photon of these pulsars was downloaded.
  - The B10 rule's logic is unchanged since `c9fa51f`. Its output fields `chain_rows` and `anchors`, which the carrier test uses, were added in `efff552`.
- **Numbers:**
  - `B15-<pulsar>.json` (registered runs, 19 files);
  - `B15-score.json` (registered score).
- **Post-hoc scripts:** `../analysis/b15_posthoc_params.py` (glitch parameters), `../analysis/b15_posthoc_fine.py` (fine spectra) and `../analysis/b15_posthoc_carrier_false.py` (carrier test on synthetic events). They read only the registered outputs, the stored windows, or synthetic data.
- **Data:** MJD 58600–61372 (27 April 2019 to 28 November 2026), 49 windows of 56 d per pulsar, photons within 2°, three LAT queries per pulsar.
- **Deviation (operational only):** the first launch ran three pulsars at once and filled memory. I stopped it at about 10:13, deleted the three partial window stores, and relaunched two at a time at 10:14. Finished downloads were reused, and every run then went through unchanged. Nothing in the analysis differs from the registration.

## Answer
**H_B15-2 (at least one new glitch confirmed by the carrier test): supported, 5 events.**

**H_B15-1 (rate consistency): consistent.** The expected count over the searched pulsars is μ = 3.48 (central 90% Poisson interval 1–7), and 5 events pass the carrier test.
- **Post hoc:** the registered formula counts every 3PC glitch term, including tiny ones. J1418's 2009 term is −85 nHz.
- Counting only 3PC glitches at or above step_min gives μ = 2.75 (interval 0–6) for the searched three, and 5 is still consistent.

**Only 3 of 19 pulsars were testable.**
- **Searched (3):** J1418−6058 (median H 150; self-test 5/5), J1826−1256 (142; 5/5) and J1044−5737 (35.8; 4/5).
- **Self-test failed (9):** J0359+5414, J1111−6039, J1208−6238, J1429−5911, J1459−6053, J1714−3830, J1954+2836, J1958+2846 and J2238+5903 (0–2/5, at median H 30.9–36.7).
- **Too faint (median H < 30; 7):** J1135−6055, J1522−5735, J1747−2958, J1803−2149, J1844−0346, J1906+0722 and J1932+1916 (29.4–30.0).
- **What the untested pulsars would have held (post hoc):** the registered formula applied to all 19 gives 15.8. That figure is inflated by tiny 3PC terms: J1522's 3.0 comes entirely from terms of at most 61 nHz, three of them negative. Counting only glitches at or above step_min gives 10.1 in all and 7.4 in the 16 untested pulsars, mostly J1111−6039 (2.7) and J1747−2958 (1.2).

## The five events (registered measurements)
| Pulsar | Epoch range (MJD) | Dates | Δν (µHz) | Δν/ν | Carrier r_post / r_pre |
|---|---|---|---|---|---|
| J1418−6058 | 58768–58880 | Oct 2019 – Feb 2020 | 17.5–17.6 | 1.94–1.95×10⁻⁶ | 6.1 / 4.0 |
| J1044−5737 | 58824–58992 | Dec 2019 – May 2020 | 21.6–21.8 | 3.01–3.03×10⁻⁶ | 2.2 / 2.2 |
| J1418−6058 | 59664–59776 | Mar – Jul 2022 | 19.4–19.9 | 2.14–2.20×10⁻⁶ | 3.3 / 3.9 |
| J1826−1256 | 60000–60112 | Feb – Jun 2023 | 21.1–21.2 | 2.33–2.34×10⁻⁶ | 5.9 / 6.7 |
| J1418−6058 | 60392–60504 | Mar – Jul 2024 | 16.5–16.7 | 1.83–1.85×10⁻⁶ | 4.3 / 4.9 |

- **Δν ranges:** the two values the rule records, the step between adjacent tracked windows (`d_hz`) and the step between the extrapolated tracks (`step_hz`).
- **Every event is the rule's `glitch` type**, with both sides tracked, and none is a zone supplement.
- **J1418's likely windows:** the rule names one for each 2022 and 2024 event (59664–59720, 60392–60448). Those windows have only about 0.7 of the median exposure, so the label may reflect exposure rather than the glitch (post-hoc check 1).
- **Carrier test calibration (registered, development pulsars).** The test passes at r ≥ 1.5 on both sides.

  | Calibration case | r_post / r_pre |
  |---|---|
  | Real catalogued glitches | 23.6–29.4 |
  | Faint uncatalogued glitch J1813−1246 | 2.3 / 2.3 |
  | Pseudo-events without a step | about 1.0 |
  | Pseudo-events inside J0205's curving track | 1.75 / 1.83 |

  The J0205 pseudo-events would pass the cut and are excluded only by step_min. So J1044's 2.2/2.2 is not far above pseudo-event values.

**Catalogued?** None of the five is in the Jodrell Bank table (2026-11-28), the ATNF table (2026-11-29) or the 3PC timing models. That says little:
- the ATNF copy has no entry at all for J1418−6058 or J1826−1256, not even their published 2012–2018 3PC glitches;
- the Jodrell table has no rows for any of the three pulsars;
- all three 3PC models end at or before MJD 58600 (J1418 at 58194, J1826 at 58600, J1044 at 58176).

So novelty rests on the literature search below.

## Post-hoc checks
**1. The pulsar's main signal moves, and the old frequency goes quiet.** I computed fine Z²₂ spectra (0.05 µHz steps) for the four windows on each side of every event, relative to a pre-event baseline.
- **Baselines:** for J1418 2022 and 2024, a 4-window linear fit before the epoch range. The rule's last pre-event window is the straddling window there, and using it skewed an earlier version of this check. For the other events, the last pre-event window.
- **"Old frequency":** the maximum Z²₂ within ±1 µHz of the baseline's extrapolation. That is about 10 independent frequencies of a χ²₄ variable. Its noise median is about 9 and its 90th percentile about 13.

| Event | Before: offset, Z²₂ | After: offset, Z²₂ | After: Z²₂ at the old frequency |
|---|---|---|---|
| J1418 2019 | 0 to −0.35 µHz, 58–104 | +17.4 to +17.6 µHz, 46–114 | 8–13 |
| J1044 2020 | 0, 26–38 | +21.6 to +21.8 µHz, 25–42 | 10–13 |
| J1418 2022 | 0, 69–123 | +19.65 to +19.05 µHz, 41–63 | 7–15 |
| J1826 2023 | 0 to +0.2 µHz, 78–164 | +20.3 to +21.1 µHz, 61–106 | 8–11 |
| J1418 2024 | 0, 86–140 | +16.55 to +16.1 µHz, 45–90 | 11 |

- **Noise at the old frequency:** after every event the old frequency is at the noise level. A sideband lock would instead leave the true carrier where it was.
- **J1418 likely windows:** in 2022 and 2024 the rule's straddling window still peaks at the old frequency (Z²₂ 56 and 61). Most of its photons therefore predate the glitch, which probably fell late in that window or just after it.
- **J1044 gap window:** the window in the gap (mid 58907) shows no significant peak (Z²₂ 19 at +21.8 µHz against 16 at the old frequency; p ≈ 0.17 after trials). The windows ending at MJD 58880 (wholly pre-event) and starting at 58936 (wholly post-event) put the glitch between about MJD 58880 and 58936 (February–March 2020).

**2. Not exposure aliases, on the evidence of check 1 and the carrier test rather than the step sizes.**
- **Where the steps sit:** 16.5–21.8 µHz (1.43–1.88 day⁻¹). J1044's step is 1.3 µHz from the 2 day⁻¹ alias (23.15 µHz).
- **Which aliases the rule removes:** it vetoes B6's measured exposure aliases at 43.6 and 87.2 µHz (B13 adds 130.8 µHz).
- **A near-miss product:** the intermodulation product 43.6 − 23.15 = 20.45 µHz is within about 1 µHz of the J1418 2022 and J1826 steps.
- **So the sizes alone do not rule aliasing out.** What does is that the carrier itself moves and the old frequency falls to noise.

**3. Glitch parameters.** Linear fits of ν(t) to K = 4 or 8 tracked windows on each side, extrapolated to the epoch, give:

| Event | Δν/ν (K = 4 / 8) | Δν̇/ν̇ (K = 4 / 8) |
|---|---|---|
| J1418 2019 | 1.95 / 1.94×10⁻⁶ | 2.8 / 2.0×10⁻³ (only 4 pre-event windows exist, so K = 8 uses 4) |
| J1044 2020 | 3.02 / 3.02×10⁻⁶ | 6.5 / 4.8×10⁻³ (5 pre-event windows) |
| J1418 2022 | 2.18 / 2.18×10⁻⁶ | 4.4 / 2.4×10⁻³ |
| J1826 2023 | 2.33 / 2.34×10⁻⁶ | 3.9 / 4.6×10⁻³ |
| J1418 2024 | 1.85 / 1.84×10⁻⁶ | 2.4 / 1.4×10⁻³ |

- **Sign:** Δν̇/ν̇ > 0 means |ν̇| increased after the glitch. These are large, Vela-like glitches.
- **Uncertainty:** Δν̇/ν̇ is good only to a factor of about 2. For the straddling events the pre-event fit includes the straddling window, unlike the rule's step_hz.
- B16 measured these phase-coherently: Δν agrees with B15 to within about 1%, and Δν̇/ν̇ is 4.6–7.0×10⁻³.

**4. Independent corroboration of the J1418 track.**
- **Park et al. (2023)** detected J1418−6058 in NuSTAR X-rays at 9.03863 Hz on MJD 59328 (April 2021; H = 33, p = 4×10⁻⁵ after trials). Their LAT-extrapolated value was 9.03857 Hz, and they attribute the difference to "large timing noise and (undetected) glitches".
- **B15's chain gives 9.0386305 Hz** on that date, between the 2019 and 2022 events. That agrees within the NuSTAR resolution and supports the track independently.
- Park et al. are also the first published notice that J1418 had spun up relative to the LAT extrapolation. They did not identify a glitch or an epoch.

**5. The pulsars' histories, and an unreported earlier glitch in J1418.**
- **J1418's head start, corrected by B17.** Its first tracked window (58628) sits +43.4 µHz above the 3PC Taylor extrapolation, and this note first read that as one or two glitches in the unsearched gap 2018–19. [B17](B17-j1418-gap-2018-19.md) found instead one 13.3 µHz glitch (MJD 58208–58320). The B15 reference (Taylor terms only) was already 25.4 µHz below the full 3PC model at its FINISH, because it ignores the model's WAVE terms. Those terms match the tracked offsets at the seven in-span windows to ≤ 0.03 µHz. The budget closes: 25.4 at FINISH, about 6 µHz of ν̇ drift to 58628, the 13.3 µHz glitch, and minus about 2 µHz from the glitch's Δν̇. The referee's ν̇ bound was right; what both of us missed was the offset at FINISH.
- **J1418 is not quasi-regular.** With the 3PC glitches of 2012 and 2014 (16.7 and 25.8 µHz) and B17's 2018 glitch, the intervals are 501, 1500, 584, 879 and about 715 d. It glitches often (at least four large glitches in 2018–2024), and the new steps are the same size as the old ones.
- **J1826:** its 3PC glitches were in 2012 (27.3 µHz) and 2018 (11.2 µHz), and the new 21.2 µHz step fits that history. Its pre-event chain starts +0.23 µHz from the 3PC extrapolation.
- **J1044:** no glitch in 2008–2018, so the 2020 event is its first known glitch.

**6. Not a clock, ephemeris or pipeline artefact.** A clock-rate or velocity error would produce a fractional frequency offset directly; at 3×10⁻⁶ such an error would move the Crab by 89 µHz (B13). The controls rule that out here:
- J1826 is tracked unbroken across the J1418 2022 and 2024 epochs, and J1418 across the J1826 2023 epoch.
- B13's Crab and Geminga runs show no step at any epoch.
- The fractional sizes differ (1.8–3.0×10⁻⁶).
- The J1418 2019 and J1044 epoch ranges overlap, but J1826 is tracked unbroken through both (58628–60028).

**7. Neighbours cannot imitate a step.** Each target has a bright pulsar within the 2° query radius: J1420−6048 (14.66 Hz), J1826−1334 (9.85 Hz) and J1048−5832 (8.08 Hz). They sit 0.8–5.6 Hz from the targets, about 10⁴–10⁵ times the step sizes, so a neighbour's photons only dilute the weights.

**8. J1044−5737, the faint case.** The evidence on each side:
- **Strength:** median H 35.8, only modestly above the noise floor of about 30 that the "too faint" cluster (29.4–30.0) marks for this search.
- **Tracking:** 39 of 49 windows were tracked, and 19 tracked rows are not the window's global peak. One window was lost at the event.
- **Registered self-test (synthetic, matched to H 35.8):** both injected steps were found in all 5 seeds. Seed 2 failed on a false event.
- **Similar-strength pulsars:** their self-tests (J1044, J1459, J1958 and J2238; median H 33–37) gave 11 false events in 20 runs. At this strength the rule makes false steps often, and B13's bright-pulsar false-event rate does not apply.
- **For the event being real:**
  - J1044's pre-event chain sits within +0.1 to +0.2 µHz of the 3PC extrapolation, 1.2 yr after the model ends;
  - its post-event chain is coherent over 34 windows (+21.9 to +21.05 µHz);
  - the fine spectra are clear.

  A noise track could do neither of the first two.
- **Carrier test on synthetic false events:** I reran the registered self-test generator at J1044's strength and at that of three similar pulsars (J1459, J1958, J2238; 25 runs; `B15-posthoc-carrier-falsepass.json`), and applied the carrier test to every event.
  - **At this strength the carrier test hardly discriminates.** It passes 23 of 42 testable true events (55%) and 4 of 9 testable false events (44%). The false passes have r of 1.9–2.4, comparable to J1044's 2.2.
  - **But the false events look different from J1044's.** 12 of the 13 false events are `glitch_in_gap` tracker jumps, often of an implausible 100–900 µHz, and the one false `glitch` failed the carrier test. J1044's event is a `glitch` of 21.7 µHz with both sides tracked.
  - **J1044's standing therefore rests on its tracks and on B16, not on the carrier test.** B16 phase-connected the event: 11 + 11 TOAs at H ≥ 9 against the pre-event template, χ²_red 2.09, Δν 21.71 µHz. A noise lock cannot be phase-connected over 168 d after the event.

## Literature and telegram search (after the run)
- **Searches:** arXiv, OpenAlex and INSPIRE for each pulsar name and for LAT glitch timing since 2019; web searches for each name with "glitch" and with ATel terms.
- **Results:**
  - No report of any of the five events was found.
  - Cozzolongo et al. (2025) study only 3PC glitches; their Table 1 covers J0835, J1028, J1341, J1833, J2111 and J0742.
  - Park et al. (2023) give the J1418 X-ray frequency above (no glitch identified).
- **Not reachable:**
  - The ATel site refuses automated fetches (HTTP 403 to the referee), so it was not searched directly.
  - The LAT team's timing pages, which might hold solutions past 3PC, could not be read. The SLAC page Park et al. cite now says its content has moved. The FSSC ephemeris page's link leads to a SLAC Confluence page that returned no content. The FSSC's own par files for these pulsars come from the 2010–2011 discovery and timing papers.
- **So:** a report in any of these would make an event "published but not catalogued" rather than new.

## Caveats
- **False events in faint pulsars** (check 8). J1044 is listed but flagged. Its standing rests on the post-hoc checks, not on the rule's event alone.
- **False events in bright pulsars.** B13's formal rate for the B10 rule was 0.38–0.76 per pulsar-decade, driven entirely by J0205+6449's two events, which are now more likely real (Liu et al. 2024 data end in 2021). At that rate, 0.8–1.6 of the events in the 2.1 pulsar-decades searched could be false.
  - The carrier test does not lower that figure, since J0205's events passed it too.
  - Checks 1, 4 and 5 are what make a false event implausible for J1418 and J1826.
- **Timing noise is not the cause.** The chain residuals have an rms of 6–80 nHz, three orders of magnitude below the steps (Kerr et al. 2015 discuss LAT timing noise).
  - The measured ν̇ of all three searched pulsars lies within about 1.5×10⁻¹³ of the ν̇-grid centre, so centring the grid on the 3PC extrapolation did not affect them.
  - It may have cost H in the untestable pulsars (B13 lesson 2).
- **Epoch precision:** B15 gives epochs only to one or two windows (56–112 d). B16 narrows three of them to a few days.
- **The census is incomplete:** 16 of 19 pulsars were not testable, and they would hold about 7 glitches at the 3PC rates.

## What next
- **B16, done** ([B16](B16-phase-coherent-b15-glitches.md)): three events phase-connect, and their sizes agree with B15 to within about 1%. The calibrated epochs are 31 Dec 2019 ± 1.3 d (J1418), mid-March 2020 ± 3 d (J1044) and late May 2022 ± 2.5 d (J1418). J1826 2023 and J1418 2024 did not connect, which is common at this signal-to-noise.
- **The J1418 gap, 2018–19:** done in B17 (one glitch, 13.3 µHz, spring 2018).
- **No J1418 forecast from a pattern.** J1418 glitches often but not regularly. Any forecast must cover only data after MJD 61372 and be rate-based.
- **Report the events:** an ATel or a short note is the normal route. That is the user's decision.

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
- Park et al. (2023). "A Broadband X-Ray Study of the Rabbit Pulsar Wind Nebula Powered by PSR J1418-6058". *ApJ* 945, 66. [arXiv:2302.03277](https://arxiv.org/abs/2302.03277) · [doi:10.3847/1538-4357/acba0e](https://doi.org/10.3847/1538-4357/acba0e)
- Cozzolongo et al. (2025). "Search for gamma-ray variability around Fermi-LAT pulsar glitches". *A&A* 702, A60. [arXiv:2601.03939](https://arxiv.org/abs/2601.03939) · [doi:10.1051/0004-6361/202555331](https://doi.org/10.1051/0004-6361/202555331)
- Kerr et al. (2015). "Timing Gamma-ray Pulsars with the Fermi Large Area Telescope: Timing Noise and Astrometry". *ApJ* 814, 128. [arXiv:1510.05099](https://arxiv.org/abs/1510.05099)
- Liu et al. (2024). "Measuring glitch recoveries and braking indices with Bayesian model selection". *MNRAS* 532, 859. [arXiv:2406.09219](https://arxiv.org/abs/2406.09219) · [doi:10.1093/mnras/stae1499](https://doi.org/10.1093/mnras/stae1499)
