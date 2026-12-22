# B16 results · Phase-coherent fits of the five B15 glitches: 3 connected, and all 3 confirm B15's sizes to ≤ 1.1% (T2 passes); 2 of 3 epochs pass T1. J1418−6058's 2022 epoch (27 May 2022) falls just after B15's "likely window", so that window was biased. 2 events did not connect (void)

**Tier T** (pre-registered). **Status:** run as registered; not yet refereed.
- Everything after the registered run is post hoc and labelled.

**Provenance:**
- **Pre-registration:** `../prereg/B16-phase-coherent-b15-glitches.md`, commit `12d4730` (2026-12-22 14:16 CET), before any coherent fit or template fold.
- **Code:** `../analysis/b16_coherent.py`. It was tested on synthetic photons only, then frozen at commit `536aa46` (14:34) before the real run.
- **Synthetic self-test (registered, before the freeze):**
  - The first version scanned only the straddling 7-d segment and passed 21 of 25 runs. In the four failures the true epoch lay in a neighbouring segment.
  - I widened the scan to the straddling segment and both neighbours. The second version passed 25/25: epochs within the stated range and Δν within 2% in every run (`B16-selftest-<pulsar>.json`).
  - This change was made on synthetic data only, before any real fit, and is the only method detail not spelled out in the registration.
- **Real run:** `B16-run-<pulsar>.json`.
- **Post hoc:** `../analysis/b16_posthoc_diag.py`.

## Answer
| Event | Connected (T3) | t_g (MJD) | Date | Δν (µHz) | B15 step_hz | T2 | T1 | Δν̇/ν̇ |
|---|---|---|---|---|---|---|---|---|
| J1418−6058, 2019 | yes (χ²_red 1.76; 24/19 TOAs) | 58848.11 (58846.11–58848.13) | 31 Dec 2019 | 17.428 | 17.63 (−1.1%) | pass | pass | 4.8×10⁻³ |
| J1044−5737, 2020 | yes (χ²_red 2.09; 11/11 TOAs, 14-d) | 58923.6 (58919.3–58933.2) | 15 Mar 2020 (11–25 Mar) | 21.708 | 21.82 (−0.5%) | pass | pass | 7.0×10⁻³ |
| J1418−6058, 2022 | yes (χ²_red 1.04; 21/21) | 59726.85 (59720.98–59726.86) | 27 May 2022 (22–27 May) | 19.679 | 19.90 (−1.1%) | pass | **fail** | 4.6×10⁻³ |
| J1826−1256, 2023 | **no** (χ²_red 109) | — | — | (21.00) | 21.25 | void | void | — |
| J1418−6058, 2024 | **no** (χ²_red 20) | — | — | (16.62) | 16.71 | void | void | — |

- **T2 (size within 10% of B15):** passes for all three connected events, which agree to 0.5–1.1%. The coherent values are slightly smaller in every case. B15's semi-coherent sizes are therefore not biased beyond about 1%.
- **T1 (epoch inside B15's range and likely window):** passes for J1418 2019 and J1044. For J1418 2022 the epoch is inside B15's range (59664–59776) but outside its "likely window" (59664–59720), by 1 to 7 days.
  - The registered consequence applies: B15's epoch label for that event was biased, and the glitch list carries the B16 epoch.
  - This fits the referee's point and post-hoc check 1 in B15. The likely window had low exposure, and its fine spectrum still peaked at the old frequency.
- **What the epoch ranges mean:** each is the set of points within 2 of the best score. It assumes no phase jump and no recovery faster than the 7-d segments. Under those assumptions the epoch is known to within the 0.66-d comb of phase-continuous solutions (1/Δν), and the range lists the teeth that score about equally. A real fast recovery could move the epoch by more.
- **Δν errors:** the statistical errors are 3–8 nHz. Unmodelled recovery is a larger, systematic error, of order 0.1–0.5 µHz (J1826 below).
- **Δν̇/ν̇ (4.6–7.0×10⁻³):** the coherent values sit at the upper end of B15's semi-coherent range.

**Dates in UT:**
- J1418 2019: 2019-12-29 to 2019-12-31 (best 31 Dec 03:00).
- J1044: 2020-03-11 to 2020-03-25 (best 15 Mar).
- J1418 2022: 2022-05-21 23:30 to 2022-05-27 20:40 (best 27 May 20:24).

## Post hoc: why two events did not connect
- **J1418−6058, 2024: one bad TOA.**
  - The joint fit's failure comes entirely from one 7-d TOA at MJD 60598.5, with a residual of +0.37 cycles. Every other residual is within ±0.05 cycles.
  - Dropping it gives χ²_red 1.87, t_g = 60446.73 (60434.18–60447.44; 4–17 May 2024) and Δν = 16.593 µHz, −0.7% from B15. That epoch lies inside B15's range and likely window.
  - This is post hoc: the registration had no outlier rule, so the registered verdict stays "not phase-connected".
- **J1826−1256, 2023: real post-glitch phase wander.**
  - The pre-event side fits well (χ²_red 1.87), but the post-event side does not (271). After the glitch the residuals wander by ±0.1–0.25 cycles on roughly 50-d timescales.
  - An exponential recovery term helps only partly: the best is τ ≈ 30 d, with Δν_d ≈ 0.5 µHz and χ²_red 59.
  - So the step is real, which the B15 fine spectra show, but the post-glitch rotation of J1826 is more complex than this model. A multi-component recovery or strong timing noise would explain it.
  - The not-connected fit gives Δν ≈ 21.0 µHz and an epoch near MJD 60061 (27 April 2023). These are not reliable and are not quoted as measurements.

## What this changes in the glitch list
- **Epochs:**
  - J1418 2019: 58846–58848;
  - J1044 2020: 58919–58933;
  - J1418 2022: 59721–59727.
- **Δν/ν:** 1.928×10⁻⁶, 3.018×10⁻⁶ and 2.177×10⁻⁶.
- **The other two events** keep B15's ranges. J1418 2024 carries the post-hoc epoch 60434–60447 as a note.

## Caveats
- **No timing package.** The fitter is a numpy implementation with a 10-harmonic template, 7-d TOAs and a cubic-plus-glitch model; it is not PINT or Tempo2.
  - It is validated only on synthetic data whose model matches the fit model exactly, with no timing noise and no recovery.
  - The synthetic fits had χ²_red of 1.0–2.7 even then, so the curvature TOA errors are somewhat small.
- **The epoch ranges are conditional** on no phase jump and no fast recovery, as is standard. They should be read as "if the glitch is a clean step".
- **Same template before and after:** profile changes after the glitch (seen in J0205, Ye et al. 2026) would bias TOAs slightly.
- **Not yet refereed.**

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132)
- Ye et al. (2026). "Discovery of Short-Term γ-Ray Pulsed Radiation Variations Following a Glitch in PSR J0205+6449". [arXiv:2605.25205](https://arxiv.org/abs/2605.25205)
