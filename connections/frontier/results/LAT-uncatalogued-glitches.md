# Glitches found in public Fermi-LAT photons (B8–B13) that the Jodrell Bank and ATNF glitch tables do not list

A consolidated list, compiled 2026-11-30 from the result notes linked below. It adds no new analysis.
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
| J1023−5746 | 59551 ± 28 | Dec 2021 | 3.8×10⁻⁶ | B8 rule, confirmed step | refereed | [B8](B8-j1023-after-2019.md) |
| J0205+6449 | 59800–59832 (split folds) | Aug–Sep 2022 | 3.0–3.3×10⁻⁶ | B10 `glitch_in_gap` 59776–60000; post-hoc checks | refereed; catalogue tension (Jodrell timed it densely to at least 2021) | [B13](B13-lat-rule-validation.md) |
| J1813−1246 | 60168–60392 | Aug 2023 – Mar 2024 | 1.12–1.15×10⁻⁶ | B10 `glitch_in_gap`; post-hoc checks | refereed | [B12](B12-lat-glitch-census.md) |
| J1023−5746 | 60335 ± 28 | Jan 2024 | 3.6×10⁻⁶ | B8 rule, confirmed step | refereed | [B8](B8-j1023-after-2019.md) |
| J1709−4429 | 60504–60616 | Jul–Nov 2024 | 1.18×10⁻⁶ | B10 `glitch` | refereed | [B11](B11-j1709-glitch-census.md) |
| J0007+7303 (CTA 1) | 60872 ± 28 | Jul 2025 | 1.13×10⁻⁶ | B9 rule, confirmed step | refereed | [B9](B9-cta1-glitch-census.md) |
| J0205+6449 | 60938–60982 (split folds) | Sep–Nov 2025 | 1.54–1.61×10⁻⁶ | B10 `glitch_in_gap` 60896–61288; post-hoc checks | refereed; same tension | [B13](B13-lat-rule-validation.md) |

## Likely glitches, post hoc (not registered detections)
| Pulsar | Epoch (MJD) | Date | Δν/ν | Why not registered | Settles | Note |
|---|---|---|---|---|---|---|
| J1907+0602 | 58740–58754 | Sep 2019 | ≈ 3.3×10⁻⁶ | before the rule's anchor (start zone) | — (needs other timing) | [B12](B12-lat-glitch-census.md) |
| J1023−5746 | ≈ 61203 | Jun 2026 | ≈ 2.9×10⁻⁶ | end zone, 1 confirming window | B8 rerun after MJD 61400 | [B8](B8-j1023-after-2019.md) |
| J1709−4429 | 61246–61260 | Jul 2026 | ≈ 3.05×10⁻⁶ | end zone | candidate after 61400; registered after ~61456 | [B11](B11-j1709-glitch-census.md) |
| J1907+0602 | 61281–61309 | Sep 2026 | ≈ 2.8×10⁻⁶ | end zone | candidate after 61400; registered after ~61456 | [B12](B12-lat-glitch-census.md) |

## In other records but not in the two tables
- **J1813−1246:** a glitch at MJD 58100.3 (Dec 2017, Δν/ν = 9.9×10⁻⁷) is in its 3PC timing model (Smith et al. 2023) ([B12](B12-lat-glitch-census.md)).
- **CTA 1:** three glitches before 2025 are published by Yu et al. (2025) but not catalogued ([B9](B9-cta1-glitch-census.md)).

## Caveats
- **Recall is measured only for bright pulsars.** B13 recovered every catalogued glitch ≥ 5×10⁻⁷ in five bright LAT pulsars, with sizes within 10%, and found no false event in the Crab or Geminga. Its primary recall test was inconclusive (2 eligible glitches), and recall in faint pulsars (median H < 50) is unmeasured.
- **Formal false-event rate (B13, registered).** It is 0.38–0.76 per pulsar-decade, driven entirely by the two J0205 events. At face value, 1.4–2.8 of the five earlier registered uncatalogued detections (J1023 ×2, CTA 1, J1709, J1813) could be false.
  - So no entry rests on the rule's event alone; each rests on its note's own checks.
  - If the J0205 events are real, B13 saw no false event in 26 pulsar-years, but that bound (≤ 1.1 per pulsar-decade) is too weak to vouch for the list.
- **Strength:** J1709 (median H 1851), CTA 1 (916), J1907 (123) and J1023 (113) are in the regime B13 tested. J1813 (39.4) is not. The post-hoc and end-zone entries came through routes B13 did not test.
- **Search coverage:**
  - Every entry was name-searched on arXiv, OpenAlex and INSPIRE, plus the web for J0205.
  - ATels were not searched systematically.
  - A glitch reported in a source I did not check would make an entry "published but not catalogued" rather than new.
- **Not a full census:** the list covers only the pulsars analysed in B8–B13.

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132) · [doi:10.3847/1538-4357/acee67](https://doi.org/10.3847/1538-4357/acee67)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
- Yu et al. (2025). "Results of 15 yr Pulsar Timing of PSR J0007+7303 with Fermi-LAT". *ApJ* 991, 70. [arXiv:2507.18187](https://arxiv.org/abs/2507.18187)
