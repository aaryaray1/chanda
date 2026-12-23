# DRAFT (not submitted) · Six previously unreported glitches in three radio-quiet γ-ray pulsars, found in public Fermi-LAT data (2018–2024)

*Status: internal draft for the user's decision. Nothing has been sent to ATel, a journal or anyone else. It summarises B15–B17, all pre-registered and refereed internally.*

## Summary
We searched public Fermi-LAT photon data for rotational glitches in young radio-quiet γ-ray pulsars with no published timing after 2019. A detection rule was frozen before any photon of these pulsars was downloaded. It found six glitches in three pulsars, none of which appears in the Jodrell Bank or ATNF glitch tables, the 3PC timing models or any paper we could find:
- four in PSR J1418−6058, the pulsar in the "Rabbit" nebula;
- one in PSR J1826−1256, the "Eel";
- one in PSR J1044−5737.

## Events
| Pulsar | Epoch (MJD) | Date (UT) | Δν/ν | Δν̇/ν̇ | Basis |
|---|---|---|---|---|---|
| J1418−6058 | 58208–58320 | 31 Mar – 21 Jul 2018 | 1.46×10⁻⁶ | ≈ 4.5×10⁻³ | registered detection; window-limited epoch |
| J1418−6058 | 58848.1 ± 1.3 | 31 Dec 2019 | 1.93×10⁻⁶ | 4.8×10⁻³ | registered detection; phase-coherent epoch |
| J1044−5737 | 58923.6 ± 3 | 15 Mar 2020 | 3.02×10⁻⁶ | 7.0×10⁻³ | registered detection; phase-coherent; faint pulsar |
| J1418−6058 | 59726.9 ± 2.5 | 27 May 2022 | 2.18×10⁻⁶ | 4.6×10⁻³ | registered detection; phase-coherent epoch |
| J1826−1256 | 60000–60112 | 25 Feb – 17 Jun 2023 | 2.33×10⁻⁶ | ≈ 4×10⁻³ | registered detection; window-limited epoch |
| J1418−6058 | 60392–60504 (coherent fit, post hoc: ≈ 60447) | Mar – Jul 2024 | 1.83×10⁻⁶ | ≈ 2×10⁻³ | registered detection; window-limited epoch |

- **Errors:** epoch errors are 68%, calibrated on synthetic data at the real signal-to-noise. Δν/ν values carry about 1% errors.
- **Δν̇/ν̇** comes from phase-coherent fits where they exist. Otherwise it is from semi-coherent window tracks and good only to a factor of about 2.

## Method (short)
- **Data:** Fermi-LAT photons within 2° of each pulsar, weighted by an energy-dependent model of the LAT point-spread function, and barycentred with JPL Horizons ephemerides.
- **Detection:** semi-coherent tracking in 56-day windows with a frozen step-detection rule.
  - On ten LAT pulsars with glitch records it recovered both eligible catalogued glitches (too few for a conclusive recall test), with no false events in the Crab and Geminga.
  - A strength-matched synthetic self-test was required before any pulsar was searched.
- **Carrier test:** every step must show the pulse power itself moving to the new frequency, which rules out exposure-sideband locks.
- **Coherent timing:** phase-coherent fits used 7-d TOAs and a glitch model with no phase jump.

## Supporting evidence
- **Independent X-ray frequency:** NuSTAR detected J1418−6058 at 9.03863 Hz on MJD 59328 (Park et al. 2023). Our track gives 9.0386305 Hz on that date.
- **The tracker reproduces the 3PC timing models within their spans** to 0.03 µHz, including their WAVE timing-noise terms, in four pulsars.
- **J1418−6058's earlier 3PC glitches** (2012, 2014) are the same size as the new ones.

## Caveats
- **J1044−5737 is faint** (median H ≈ 36 per 56 d). At that strength the detection rule makes false steps in synthetic data, and the carrier test barely discriminates. Its case rests on:
  - the pre-event track matching the 3PC extrapolation;
  - a 34-window coherent post-event track;
  - a phase-connected fit across the event.
- **Three events did not phase-connect**, so their epochs are known only to 112 d.
- **Unchecked sources:** the ATel archive and the LAT team's timing pages could not be checked by automated access. A report there would make an event "published but not catalogued".
- **Analysis tools:** the timing used our own numpy code, not PINT or Tempo2. A confirmation with standard tools would be the natural next step before any submission.

## Files
- `results/B15-lat-radio-quiet-census.md`
- `results/B16-phase-coherent-b15-glitches.md`
- `results/B17-j1418-gap-2018-19.md`
- `results/LAT-uncatalogued-glitches.md`

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132)
- Park et al. (2023). "A Broadband X-Ray Study of the Rabbit Pulsar Wind Nebula Powered by PSR J1418-6058". *ApJ* 945, 66. [arXiv:2302.03277](https://arxiv.org/abs/2302.03277) · [doi:10.3847/1538-4357/acba0e](https://doi.org/10.3847/1538-4357/acba0e)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
