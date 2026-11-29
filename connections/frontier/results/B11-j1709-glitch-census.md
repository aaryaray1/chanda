# B11 results · J1709−4429 since 2019: one unreported glitch in late 2024 (census with the frozen B10 rule)

**Tier T** (pre-registered). **Status:** run as registered. Not refereed.
- **Pre-registration:** `../prereg/B11-j1709-glitch-census.md`, commit `c9fa51f` (16:19). It froze the B10 rule before any photon was downloaded.
- **Code freeze:** `../analysis/b11_j1709.py`, committed before measuring.
- **Self-test:** strength-matched, recorded before detection was run on the real windows.
- **Numbers:** `B11-results.json`.
- **Data:** 369 354 photons within 2°, MJD 58600–61372, in 49 windows of 56 d.
  - J1709 is very bright: median H 1851.
  - 48 of 49 windows are tracked, in two chains of 35 and 13.
  - In one window (61260) the tracked peak is not the global peak; it is far from the event.

## Answer
**J1709−4429 glitched once between May 2019 and November 2026, at MJD 60504–60616 (September 2024 to January 2025).** The step is Δν = 11.5 µHz, Δν/ν = 1.18×10⁻⁶.
- **Quiet before it.** No other step with Δν/ν ≥ 5×10⁻⁷ occurred in 2019–2024: the 35-window chain before the glitch runs unbroken, with no lost-lock event.
- **Size.** Measured from the trend on each side it is 11.6 µHz, consistent with the detection offset of 11.5 µHz. It is at the low end of J1709's earlier glitches (1.17–2.95×10⁻⁶ in the ATNF table).
- **Not reported anywhere checked:**
  - the Jodrell Bank table (copy of 2026-11-28) stops at a small 2018 glitch;
  - the ATNF glitch table stops at MJD 56354, from Lower et al. (2021);
  - a name search of arXiv, OpenAlex and INSPIRE finds no report.
  - **Not checked:** ATel and recent radio timing papers, which may have it. J1709 is also monitored at radio wavelengths.

## What it means for the forecasting work
- **The longest gap on record.** J1709's earlier glitches (1992, 1999, 2003, 2008, 2013) came every 1228–2713 d. From the 2013 glitch to this one is about 4200 d, unless one fell in the uncovered 2013–2019 span. This census started at MJD 58600, so a glitch in 56354–58600 is not excluded. The Jodrell Bank catalogue has only the small 2018 one.
- **Not used for forecasting yet.** It is a new data point for G1/G2-style renewal forecasts, and a candidate input to a future registered test.

## Deviations
- **The measurement started at MJD 58600,** as registered, so 2013–2019 was not searched.
- **Not refereed;** the B10 rule itself was calibrated only post hoc (B10).

## Sources
- Lower et al. (2021). "The impact of glitches on young pulsar rotational evolution". *MNRAS* 508, 3251. [arXiv:2109.07612](https://arxiv.org/abs/2109.07612)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
