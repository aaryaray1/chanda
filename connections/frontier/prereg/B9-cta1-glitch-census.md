# B9 · Uncatalogued glitches in a radio-quiet LAT pulsar: pilot on J0007+7303 (CTA 1) (pre-registration)

**Registered:** 2026-11-29 (15:02 CET, commit `056279a`), before any photon for this pulsar was downloaded.

**What is known now:**
- The Jodrell Bank catalogue (copy of 2026-11-28) lists two CTA 1 glitches, MJD 54953 (Δν/ν = 5.5×10⁻⁷) and 55466 (1.26×10⁻⁶), and none later.
- The ATNF ephemeris (2026-11-29 query) is RA 1.7571°, Dec 73.0521°, F0 = 3.165827392 Hz, F1 = −3.612×10⁻¹² Hz s⁻¹ and F2 = 4.1×10⁻²³ Hz s⁻² at MJD 54952.
- I know of no report of a later glitch.

## Why
B8 found two J1023−5746 glitches that no catalogue lists, because radio-quiet pulsars are timed only by the LAT and their glitches are published irregularly. B9 asks whether the same holds for the brightest radio-quiet glitching LAT pulsar, using B8's frozen method adapted only where CTA 1's parameters require it. It is a pilot: if it works, the same rule can be run on further pulsars.

## Data and measurement (fixed now)
- **Photons:** LAT data server, within 2° of the ATNF position, 100 MeV–300 GeV, MJD 56000 to the end of available data, zenith angle < 90°. Barycentring and PSF weights as in B6 and B8.
- **Reference:** ν_ref(t) = F0 + F1Δt + ½F2Δt² + 1.75 µHz [t > 54953] + 3.99 µHz [t > 55466], with Δt = t − 54952.
- **Search:** ±1 mHz in 10⁻⁷ Hz steps, wider than B8's ±300 µHz because the ephemeris is 7–19 years old.
- **Fold ν̇ grid:** F1 + k·5×10⁻¹⁴ for k = −10…10.
- **Windows:** 56 d, tiled forwards from MJD 56000 to the end of the data.
- **Coarse statistic:** B8's FFT coarse Z²₂, followed by a fine H-test.

## Glitch detection (fixed now)
B8-A1's guided-band rule, with three tolerances rescaled for CTA 1's lower frequency (3.17 Hz against 8.96 Hz) and small glitches (Δν ≈ 2–4 µHz):
- **Chain tolerance:** ±1 µHz instead of ±3 µHz.
- **Glitch band:** [+1.6, +60] µHz, i.e. Δν/ν ≥ 5×10⁻⁷.
- **Confirmation band:** [d − 1.5, d + 1] µHz instead of [d − 12, d + 3]. CTA 1's ν̇ steps change ν by under 0.1 µHz over 112 d.

Unchanged from B8-A1:
- guided peaks need H ≥ 30;
- the anchor is the highest-H window in the first 200 d (global peak, H ≥ 25);
- two confirming windows are needed;
- aliases at multiples of f_orb/4 (43.6, 87.2, 130.8 µHz; ±3 µHz) are vetoed;
- the epoch is the midpoint between the bracketing windows, with that half-width.

## Outcomes reported
- **Glitches detected after MJD 56000:** epochs, Δν, Δν/ν, and the fold-ν̇ change across each.
- **For each one:** whether it is in the Jodrell Bank or ATNF glitch tables.
- **No forecast test.** There are too few known intervals, and no published forecast.

## Validation before any real window is measured
- **Synthetic CTA 1.** At 6 signal photons per day and B6's background, with:
  - ν̇ offset from F1 by +2×10⁻¹⁴;
  - glitches of 3 µHz at +500 d and 6 µHz at +1200 d, each with Δν̇ = −4×10⁻¹⁵;
  - data to +1700 d.
- **It must:** detect both glitches inside their half-widths, with no false glitch, on at least 4 of 5 seeds.
- **If it fails,** the design is amended before real data are measured.

## Caveats known now
- **Brightness is unknown here.** If CTA 1 is too faint for 56-d windows at H ≥ 30, the pilot reports that and stops.
- **The size limit.** Glitches with Δν/ν < 5×10⁻⁷ are not looked for.
- **Literature.** Earlier or contemporary reports (ATel, Fermi-LAT papers) may exist and will be searched by name only.

## Validation result and code freeze (2026-11-29 15:18 CET, before any real window was measured)
The self-test passes on 5 of 5 seeds:
- both synthetic glitches are detected inside their half-widths;
- the steps come back as 2.98–3.03 and 5.92–6.05 µHz, against 3 and 6 injected;
- no false glitch is declared.

The code is `analysis/b9_census.py`. It reuses B8's frozen classes, with B9's constants and its own copy of the segmenter for the rescaled bands. The real photons were downloaded (4 queries) but not barycentred or inspected.
