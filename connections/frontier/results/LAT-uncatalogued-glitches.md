# Glitches found in public Fermi-LAT photons (B8–B15) that the Jodrell Bank and ATNF glitch tables do not list

A consolidated list, compiled 2026-11-30 from the result notes linked below and updated 2026-12-22 with B15. It adds no new analysis.
- **Catalogue copies checked:** Jodrell Bank table of 2026-11-28; ATNF glitch table of 2026-11-29.
- **Data:** all detections use LAT photons within 2° of the pulsar, MJD 58600–61372 (B8: 57500–61372), in 56-d windows.
- **Evidence classes:**
  - *registered*: an event of a rule frozen before the data were downloaded;
  - *post hoc*: found or characterised after looking, and not a registered detection;
  - *end zone*: within the last ~200 d, where the rules cannot yet confirm.
- **Δν/ν:** measured from the LAT frequency track. Ranges show the dependence on the assumed epoch.

## Registered detections
| Pulsar | Epoch (MJD) | Date | Δν/ν | Rule and event | Status | Note |
|---|---|---|---|---|---|---|
| J1418−6058 | 58848.1 ± 1.3 (B16, 68%; B15 range 58768–58880) | 31 Dec 2019 | 1.93×10⁻⁶ | B10 `glitch`, carrier test passed; B16 phase-connected | B15 refereed; B16 not yet | [B15](B15-lat-radio-quiet-census.md), [B16](B16-phase-coherent-b15-glitches.md) |
| J1044−5737 | 58923.6 ± 3 (B16, 68%, weakly calibrated; B15 range 58824–58992) | mid-Mar 2020 | 3.02×10⁻⁶ | B10 `glitch`, carrier test passed (r 2.2); B16 phase-connected | B15 refereed; faint (median H 35.8), flagged | [B15](B15-lat-radio-quiet-census.md), [B16](B16-phase-coherent-b15-glitches.md) |
| J1023−5746 | 59551 ± 28 | Dec 2021 | 3.8×10⁻⁶ | B8 rule, confirmed step | refereed | [B8](B8-j1023-after-2019.md) |
| J1418−6058 | 59726.9 ± 2.5 (B16, 68%; 90% ± 15; B15 range 59664–59776) | late May 2022 | 2.18×10⁻⁶ | B10 `glitch`, carrier test passed; B16 phase-connected (falls just after B15's likely window; weak) | B15 refereed; B16 not yet | [B15](B15-lat-radio-quiet-census.md), [B16](B16-phase-coherent-b15-glitches.md) |
| J0205+6449 | 59800–59832 (split folds) | Aug–Sep 2022 | 3.0–3.3×10⁻⁶ | B10 `glitch_in_gap` 59776–60000; post-hoc checks | refereed; catalogue tension (Jodrell timed it densely to at least 2021) | [B13](B13-lat-rule-validation.md) |
| J1826−1256 | 60000–60112 | Feb – Jun 2023 | 2.33–2.34×10⁻⁶ | B10 `glitch`, carrier test passed; B16 did not connect (common at this signal-to-noise) | refereed | [B15](B15-lat-radio-quiet-census.md), [B16](B16-phase-coherent-b15-glitches.md) |
| J1813−1246 | 60168–60392 | Aug 2023 – Mar 2024 | 1.12–1.15×10⁻⁶ | B10 `glitch_in_gap`; post-hoc checks | refereed | [B12](B12-lat-glitch-census.md) |
| J1023−5746 | 60335 ± 28 | Jan 2024 | 3.6×10⁻⁶ | B8 rule, confirmed step | refereed | [B8](B8-j1023-after-2019.md) |
| J1418−6058 | 60392–60504 (post-hoc B16 epoch ≈ 60447) | Mar – Jul 2024 | 1.83–1.85×10⁻⁶ | B10 `glitch`, carrier test passed; B16 did not connect (one bad TOA) | refereed | [B15](B15-lat-radio-quiet-census.md), [B16](B16-phase-coherent-b15-glitches.md) |
| J1709−4429 | 60504–60616 | Jul–Nov 2024 | 1.18×10⁻⁶ | B10 `glitch` | refereed | [B11](B11-j1709-glitch-census.md) |
| J0007+7303 (CTA 1) | 60872 ± 28 | Jul 2025 | 1.13×10⁻⁶ | B9 rule, confirmed step | refereed | [B9](B9-cta1-glitch-census.md) |
| J0205+6449 | 60938–60982 (split folds) | Sep–Nov 2025 | 1.54–1.61×10⁻⁶ | B10 `glitch_in_gap` 60896–61288; post-hoc checks | refereed; same tension | [B13](B13-lat-rule-validation.md) |

## Likely glitches, post hoc (not registered detections)
| Pulsar | Epoch (MJD) | Date | Δν/ν | Why not registered | Settles | Note |
|---|---|---|---|---|---|---|
| J1418−6058 | 58194–58600 | 2018–19 | ≈ 4.8×10⁻⁶ in total (one or two glitches) | before the search window; inferred from the +43.4 µHz offset of the first tracked window from the 3PC extrapolation | needs photons before MJD 58600 | [B15](B15-lat-radio-quiet-census.md) |
| J1907+0602 | 58740–58754 | Sep 2019 | ≈ 3.3×10⁻⁶ | before the rule's anchor (start zone) | — (needs other timing) | [B12](B12-lat-glitch-census.md) |
| J1023−5746 | ≈ 61203 | Jun 2026 | ≈ 2.9×10⁻⁶ | end zone, 1 confirming window | B8 rerun after MJD 61400 | [B8](B8-j1023-after-2019.md) |
| J1709−4429 | 61246–61260 | Jul 2026 | ≈ 3.05×10⁻⁶ | end zone | candidate after 61400; registered after ~61456 | [B11](B11-j1709-glitch-census.md) |
| J1907+0602 | 61281–61309 | Sep 2026 | ≈ 2.8×10⁻⁶ | end zone | candidate after 61400; registered after ~61456 | [B12](B12-lat-glitch-census.md) |

## In other records but not in the two tables
- **J1813−1246:** a glitch at MJD 58100.3 (Dec 2017, Δν/ν = 9.9×10⁻⁷) is in its 3PC timing model (Smith et al. 2023) ([B12](B12-lat-glitch-census.md)).
- **CTA 1:** three glitches before 2025 are published by Yu et al. (2025) but not catalogued ([B9](B9-cta1-glitch-census.md)).
- **J1418−6058:** Park et al. (2023) detected it in NuSTAR X-rays at 9.03863 Hz on MJD 59328, above the LAT extrapolation. They attribute the difference to timing noise and "(undetected) glitches" but identify none. The B15 track gives 9.0386305 Hz on that date ([B15](B15-lat-radio-quiet-census.md)).
- **The catalogues are silent about these pulsars, not just these events.** The ATNF copy has no glitch entry for J1418−6058 or J1826−1256, not even their 3PC glitches, and Jodrell has no rows for J1418, J1826 or J1044.

## Caveats
- **Recall is measured only for bright pulsars.** B13 recovered every catalogued glitch ≥ 5×10⁻⁷ in five bright LAT pulsars, with sizes within 10%, and found no false event in the Crab or Geminga. Its primary recall test was inconclusive (2 eligible glitches), and recall in faint pulsars (median H < 50) is unmeasured. B15's synthetic self-tests show that at median H 33–37 the rule makes false steps often (11 in 20 runs), which is why J1044−5737 is flagged. At that strength the carrier test hardly discriminates either (synthetic: 55% of true and 44% of false events pass; B15 check 8). The faint entries (J1813, J1044) therefore rest on their own post-hoc checks, and for J1044 on B16's phase connection.
- **Formal false-event rate (B13, registered).** It is 0.38–0.76 per pulsar-decade, driven entirely by the two J0205 events. At face value, 1.4–2.8 of the five earlier registered uncatalogued detections (J1023 ×2, CTA 1, J1709, J1813) could be false.
  - So no entry rests on the rule's event alone; each rests on its note's own checks.
  - If the J0205 events are real, B13 saw no false event in 26 pulsar-years, but that bound (≤ 1.1 per pulsar-decade) is too weak to vouch for the list.
- **Strength:** J1709 (median H 1851), CTA 1 (916), J1907 (123) and J1023 (113) are in the regime B13 tested. J1418 (150) and J1826 (142) are close to that regime; J1813 (39.4) and J1044 (35.8) are not. The post-hoc and end-zone entries came through routes B13 did not test.
- **Search coverage:**
  - Every entry was name-searched on arXiv, OpenAlex and INSPIRE, plus the web for J0205 and the B15 pulsars.
  - ATels were not searched systematically: the ATel site refuses automated fetches.
  - The LAT team's own timing pages could not be read (B15).
  - A glitch reported in a source I did not check would make an entry "published but not catalogued" rather than new.
- **Not a full census:** the list covers only the pulsars analysed in B8–B15, and only 3 of B15's 19 pulsars were testable.

## Addendum (2026-12-22): alias check and literature update (post hoc)
**Near-daily step sizes are not exposure aliases.**
- **The worry.** Two registered steps are close to whole multiples of 1/day (11.574 µHz):
  - J1709−4429: 11.58 µHz (k = 1.000);
  - J1813−1246: 23.20 µHz (k = 2.005).
  LAT exposure to a source is modulated daily by South Atlantic Anomaly passages, which puts weaker copies of the pulse signal at ν ± k/day. A tracker that hopped onto one would fake a step of k/day.
- **J1709 (bright):** checked in the per-window Z² spectra.
  - Up to MJD 60535 the main component (Z² ≈ 900–2500) is at the model frequency, with symmetric ±1/day sidebands of Z² ≈ 40–100.
  - From 60587 the main component itself is 11.7 µHz higher, again with symmetric sidebands. Only sideband-level power (Z² ≈ 50) stays at the old frequency.
  - The offset then decays from 11.72 to 10.18 µHz over two years (Δν̇/ν̇ ≈ 4×10⁻³), as after a glitch.
- **J1813 (faint, Z² ≈ 40–65):** a sideband would sit near Z² ≈ 1.5, far below the noise, so its step cannot be a sideband.
- **The other tracks** are each smooth over 8–13 consecutive windows of global maxima within ±0.3–1 mHz: J1023 (2021, 2024), J0205 (2022, 2025) and J1813 (post-2023).
- **Conclusion:** the near-integer sizes are coincidences (about 3% for two of eight events).
- **A carrier test** that compares power on the new and old tracks is now registered for B15. On these events, post hoc, it gives r = 2.3/2.3 (J1813) and 1.9/3.4 (J0205-2022), against 23–29 for catalogued bright glitches.
- Scripts: session scratchpad `alias/` (`spec.py`, `coarse.py`, `carrier2.py`).

**Literature.**
- **Liu et al. (2024)**, Jodrell Bank, 157 glitches in 35 pulsars: their J0205+6449 data end at MJD 59241 (January 2021). This removes the "catalogue tension" noted for J0205: Jodrell's published J0205 timing stops before both LAT events.
- **Ye et al. (2026)** time J0205 with the LAT over MJD 54700 to about 59800. They mark no glitch after about 58400, so neither J0205 event is reported there.
- **ATel:** web searches on each pulsar name with "glitch" and "ATel" found no ATel. The ATel site's own search was not used.

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132) · [doi:10.3847/1538-4357/acee67](https://doi.org/10.3847/1538-4357/acee67)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
- Yu et al. (2025). "Results of 15 yr Pulsar Timing of PSR J0007+7303 with Fermi-LAT". *ApJ* 991, 70. [arXiv:2507.18187](https://arxiv.org/abs/2507.18187)
- Liu et al. (2024). "Measuring glitch recoveries and braking indices with Bayesian model selection". *MNRAS* 532, 859. [arXiv:2406.09219](https://arxiv.org/abs/2406.09219) · [doi:10.1093/mnras/stae1499](https://doi.org/10.1093/mnras/stae1499)
- Ye et al. (2026). "Discovery of Short-Term γ-Ray Pulsed Radiation Variations Following a Glitch in PSR J0205+6449". [arXiv:2605.25205](https://arxiv.org/abs/2605.25205)
- Park et al. (2023). "A Broadband X-Ray Study of the Rabbit Pulsar Wind Nebula Powered by PSR J1418-6058". *ApJ* 945, 66. [arXiv:2302.03277](https://arxiv.org/abs/2302.03277) · [doi:10.3847/1538-4357/acba0e](https://doi.org/10.3847/1538-4357/acba0e)
