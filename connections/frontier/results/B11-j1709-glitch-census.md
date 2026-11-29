# B11 results · J1709−4429 since 2019: a glitch in mid-2024 missing from both glitch tables, and a likely second one in July 2026

**Tier T** (pre-registered). **Status:** run as registered. Refereed on 2026-11-29 ("needs revision") and revised here. The referee found that a likely second glitch sits in the rule's blind zone, and that the 2018 glitch is large (the catalogue entry I used was superseded). Everything beyond the registered detection is post hoc and labelled.
- **Pre-registration:** `../prereg/B11-j1709-glitch-census.md`, commit `c9fa51f` (16:19). It froze the B10 rule at that commit before any photon was downloaded.
- **Code freeze:** `../analysis/b11_j1709.py`, committed before measuring.
- **Self-test:** strength-matched, appended to the pre-registration with a timestamp before detection was run.
- **Numbers:** `B11-results.json`. The end-zone and anchor checks (B12-A1 supplement, post hoc for B11) are in `B12-supplement-J1709-4429.json`.
- **Data:** 369 354 photons within 2°, MJD 58600–61372 (late April 2019 to November 2026), in 49 windows of 56 d.
  - J1709 is very bright: median H 1851.
  - 48 of 49 windows are tracked, in two chains of 35 and 13.
  - The anchor passes the alias check (worst alias ratio 0.3) and persists.

## Answer
**Registered result: one glitch, inside MJD 60504–60616 (13 July to 2 November 2024), with Δν = 11.5 µHz, Δν/ν = 1.18×10⁻⁶.** It is in neither the Jodrell Bank nor the ATNF glitch table.
- **Persistent and not an alias** (post hoc, checked by the referee):
  - before it, every window sits within −0.03 to +0.25 µHz of the ATNF ephemeris;
  - after it, every window sits at +11.7 to +10.2 µHz, with Δν̇/ν̇ ≈ 3×10⁻³;
  - the step measured from the window frequencies is 11.58 µHz.
- **Why the alias check matters here:** the step is close to 1 cycle per day (11.57 µHz), the classic aliasing trap. But the ±11.6 µHz sidelobes are only 2–7% of the main peak.
- **Epoch:** split-window folds put it at about MJD 60550–60565 (early September 2024).
- **No other step of Δν/ν ≥ 5×10⁻⁷ in 2019–2024** (post hoc). The ATNF ephemeris fits all 35 pre-glitch windows to 0.25 µHz, drifting by at most 0.03 µHz from window to window. An unbroken chain on its own would only rule out jumps above about 2.7 µHz.

**Likely second glitch in the blind zone** (post hoc; not a registered detection):
- **Strong evidence, from the last two windows:**
  - Window 61316 lies entirely at +29.7 µHz from the chain's extrapolation, with H 2550.
  - Window 61260 straddles the change. Folded in quarters, it is at the old frequency in 61232–61246 (Z² 429 against 10), mixed in 61246–61260 (90 against 115), and at the new frequency after that (683 and 488).
- **Size and date:** MJD ≈ 61246–61260 (late July 2026), Δν ≈ 29.8 µHz, Δν/ν ≈ 3.05×10⁻⁶, with Δν̇/ν̇ of order 10⁻².
- **If real,** it would be J1709's largest recorded glitch, about 700 d after the 2024 one, the shortest interval on record.
- **Why the registered rule missed it:** it neither detects nor reports a glitch in the last two windows (see B12-A1).
- **When it will be settled** (corrected after the B12 referee): the next registered window (61344–61400) completes after MJD 61400 (26 December 2026). With 61316 it gives a B12-A1 end-zone candidate. A registered `glitch` from the frozen rule needs a second confirmation window, so data to about MJD 61456 (20 February 2027).

## History (corrected)
The ATNF glitch table lists J1709 glitches at MJD 48775, 51488, 52716, 54711, 56354 and **58178** (Δν/ν = 2.06, 1.17, 2.87, 2.74, 2.95 and **2.43**×10⁻⁶).
- **The 2018 glitch is large.** Lower et al. (2018) first reported it from UTMOST as 54.6×10⁻⁹. Dunn et al. (2021) revised it to 2432.2×10⁻⁹, tracing the small value to the degeneracy of near-daily observing. The Jodrell Bank table still lists the superseded 52.4×10⁻⁹, and the pre-registration copied it: an erratum to its "What is known now".
- **What that means for the intervals.** Intervals run 1228–2713 d. The 2018-to-2024 gap, about 2380 d, is ordinary, not the "4200 d" this note first claimed. The 2024 glitch is at the low end of the sizes.
- **Liu et al. (2024)** studied J1709's glitches with LAT and Parkes data over about 14 years, reporting recovery terms for its fourth glitch. Their data appear to end before 2024.

## Not reported, as far as checked
- **Absent from:** the Jodrell Bank table (copy of 2026-11-28) and the ATNF glitch table.
- **Name search:** arXiv, OpenAlex and INSPIRE return nothing.
- **Not ruled out:** ATel (not checked) and unpublished radio timing. J1709 is monitored by radio telescopes, and the ATNF ephemeris covers 2019–2024, so a radio team may well have the 2024 glitch.

## Deviations
- **"What is known now" in the pre-registration was wrong about 2018** (see History).
- **The registered output missed the end zone.** B12-A1 now adds an end-zone record; for B11 it is applied post hoc.
- **The first version of this note** said "glitched once", gave wrong calendar dates, and called the 2019–2024 span the longest gap. All three are corrected here.

## Sources
- Dunn et al. (2021). "Effects of periodicity in observation scheduling on parameter estimation of pulsar glitches". *MNRAS*. [arXiv:2104.07363](https://arxiv.org/abs/2104.07363) · [doi:10.1093/mnras/stab1097](https://doi.org/10.1093/mnras/stab1097)
- Lower et al. (2018). "Detection of a glitch in the pulsar J1709-4429". *RNAAS*. [arXiv:1808.02580](https://arxiv.org/abs/1808.02580) · [doi:10.3847/2515-5172/aad7bc](https://doi.org/10.3847/2515-5172/aad7bc)
- Lower et al. (2021). "The impact of glitches on young pulsar rotational evolution". *MNRAS* 508, 3251. [arXiv:2109.07612](https://arxiv.org/abs/2109.07612)
- Liu et al. (2024). "A multi-band study of pulsar glitches with Fermi-LAT and Parkes". [arXiv:2408.15022](https://arxiv.org/abs/2408.15022)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
