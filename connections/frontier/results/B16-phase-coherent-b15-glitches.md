# B16 results · Phase-coherent fits of the five B15 glitches: 3 connected; all 3 confirm B15's sizes (T2 passes; the 0.5–1.1% offsets come mostly from B15's reference epochs); epochs 31 Dec 2019 ± 1.3 d (J1418), 15 Mar 2020 ± 3 d (J1044) and 27 May 2022 ± 2.5 d (J1418), with 68% errors calibrated at the real signal-to-noise. B15's likely window for J1418 2022 is missed by 1–7 d, a registered T1 failure but weak evidence; 2 events did not connect (void)

**Tier T** (pre-registered). **Status:** run as registered; refereed 2026-12-22 ("needs revision") and revised here.
- **What the referee found:**
  - The registered synthetic self-test ran at about 100 times the real signal-to-noise, so its 25/25 did not validate the real-data epochs. This was critical.
  - T1's "inside the B15 range" clause cannot fail by construction.
  - The scan window departs from the registered wording.
  - The epoch ranges are not profile-likelihood intervals.
  - Δν errors were understated, and the systematic was taken from the wrong event.
  - The B15 offset has a simple explanation.
  - "Real phase wander" in J1826 was an unsupported label.
- **What the referee confirmed:**
  - All five registered fits reproduce exactly.
  - The phase bookkeeping, template estimator, likelihood, sign conventions and unit conversions are correct.
  - T1, T2 and T3 are coded as registered.
- Everything after the registered run is post hoc and labelled.

**Provenance:**
- **Pre-registration:** `../prereg/B16-phase-coherent-b15-glitches.md`, commit `12d4730` (2026-12-22 14:16 CET), before any coherent fit or template fold.
- **Code:** `../analysis/b16_coherent.py`. It was tested on synthetic photons only, then frozen at `536aa46` (14:34) before the real run at 14:35.
- **Real run:** `B16-run-<pulsar>.json`.
- **Post hoc:**
  - `../analysis/b16_posthoc_diag.py` (connection failures);
  - `../analysis/b16_posthoc_matched.py`, with `B16-posthoc-matched-<pulsar>.json` (self-test at the real signal-to-noise).
- **Deviations from the registered wording.** All were made before the freeze, on synthetic data only:
  1. **The epoch scan spans three 7-d segments.** It covers the straddling segment and both neighbours, and the likelihood uses the photons of all three. The registration says the scan runs "across the gap between the last wholly pre-event and first wholly post-event TOA segment", using "photons in the straddling segment".
     - The first version followed that wording literally. It failed the registered self-test criterion (≥ 4/5 per event) for J1418 2024 (3/5), and passed 21/25 overall. In each failure the true epoch lay in a neighbouring segment.
     - That version's outputs were overwritten and are not in the repository; only the final code is.
  2. **The grid is clipped to those three segments**, even where a neighbouring segment had no TOA (H < 9). The registration-literal gap can be wider.
     - **Sensitivity (referee's recomputation):** with the literal gap the best epochs are unchanged (58848.10, 58923.61). J1418 2019's envelope widens from 58846.11–58848.13 to 58846.11–58854.05.
- **The registered self-test's signal-to-noise.** It drew pulsed photons with probability w, the B15 weight, which is about 100 times the real pulsed signal.
  - Synthetic segments had H ≈ 1800–2100 and TOA σ ≈ 0.0013 cycles; real segments have H ≈ 17–22 and σ ≈ 0.007–0.018.
  - So the registered 25/25 tests the bookkeeping, not the real regime. The registration did not fix the pulsed fraction, so this is a validity gap, not a breach.

## Answer
| Event | Connected (T3) | Best t_g (MJD) | Calibrated epoch uncertainty | Δν (µHz) | B15 step_hz | T2 | T1 |
|---|---|---|---|---|---|---|---|
| J1418−6058, 2019 | yes (χ²_red 1.76; 24/19 TOAs) | 58848.11 (31 Dec 2019) | ±1.3 d (68%), ±2.4 d (90%) | 17.43 ± 0.02 | 17.63 | pass | pass (uninformative) |
| J1044−5737, 2020 | yes (χ²_red 2.09; 11/11 TOAs, 14 d each) | 58923.6 (15 Mar 2020) | ±3 d (68%), ±4 d (90%); only 5 synthetic runs connected | 21.71 ± 0.03 | 21.82 | pass | pass (uninformative) |
| J1418−6058, 2022 | yes (χ²_red 1.04; 21/21) | 59726.85 (27 May 2022) | ±2.5 d (68%); the 90% tail reaches ±15 d | 19.68 ± 0.04 | 19.90 | pass | fail (likely window; weak) |
| J1826−1256, 2023 | no (χ²_red 109) | — | — | (21.00) | 21.25 | void | void |
| J1418−6058, 2024 | no (χ²_red 20) | — | — | (16.62) | 16.71 | void | void |

**T2 (size within 10% of B15): passes for all three connected events.**
- **Agreement:** B16 is 0.5–1.1% below B15 in every case. Most of that comes from the reference epoch, not from a semi-coherent bias.
- **Why:** B15's `step_hz` is the difference of the two tracks extrapolated to B15's own epoch (58824, 59692, 58908), 15–35 d before t_g. With Δν̇ < 0, the step at that earlier epoch is larger by |Δν̇|(t_g − t_B15).
- **Corrected comparison:** after that correction the predictions are 17.57, 19.87 and 21.74 µHz, against B15's 17.63, 19.90 and 21.82. The residuals are 0.1–0.4%.

**Δν errors:**
- **Statistical:** 0.02–0.04 µHz. This includes the spread of Δν across the epoch envelope, since Δν(t) = Δν + Δν̇(t − t_g).
- **Recovery:** adding an exponential recovery term (τ = 10–100 d) to the connected fits barely changes χ²_red and moves the total Δν by at most 0.06 µHz, about 0.3% (referee's check).
- **Δν/ν:** 1.928×10⁻⁶, 3.018×10⁻⁶ and 2.177×10⁻⁶. B16's Δν̇/ν̇ values (4.8, 7.0 and 4.6×10⁻³) are above B15's semi-coherent K = 4/8 values for each event, though within their factor-2 uncertainty.

**T1 (epoch):**
- **"Inside the B15 range" cannot fail:** the scan grid lies inside the B15 range by construction. T1 is informative only through its likely-window clause, which exists only for J1418 2022 and 2024.
- **J1418 2022:**
  - The best epoch, 59726.85, is 7 d after B15's likely window (59664–59720). The best point inside the window, 59719.22, scores 2.3 lower, a likelihood ratio of about 10.
  - The registered consequence applies: B15's epoch label for that event is called biased, and the list carries the B16 epoch.
  - The evidence is weak, though. At the real signal-to-noise this event's epoch error is ±2.5 d at 68% but ±15 d at 90%, so a 1–7 d miss is within the method's demonstrated error.
  - B15's own post-hoc check had already said that this glitch "probably fell late in that window or just after it".
- **Applying the consequence clauses:** the registered consequence for passing events ("if every connected event passes") did not trigger, since one event failed T1. Carrying the B16 epochs for J1418 2019 and J1044 as well is my interpretation.

**Epoch envelopes:**
- **What they are:** the "score within 2 of best" ranges are uncalibrated envelopes, not likelihood intervals:
  - J1418 2019: 58846.11–58848.13;
  - J1044: 58919.33–58933.22;
  - J1418 2022: 59720.98–59726.86.
- **Why they are not intervals:**
  - The TOA χ² is exactly degenerate across the comb of phase-continuous solutions (spacing 1/Δν: 0.664 d for J1418 2019, 0.588 d for J1418 2022, 0.533 d for J1044).
  - The score is not a profile likelihood: the parameters are fitted to the TOAs only.
  - Off-tooth grid points act as small phase jumps that the gap photons reward.
  - The envelopes also change with the χ² weighting.
- **Use the calibrated uncertainties** in the table, from the matched self-test below.

## Post hoc: self-test at the real signal-to-noise
**Method.** I reran the frozen code with the pulsed probability diluted to 0.1·w, while the fit still used the B15 weights w.
- At that dilution the referee measured median segment H of 15–21, against 17–22 in the real data.
- There were 20 runs per event, with the epoch placed independently in each.
- Fitter crashes (too few pre-event TOAs, an unguarded case in the frozen code) were caught and counted as failed fits.
- "Connected" uses T3's criterion.
- "Covered" means the truth lies inside the run's own score envelope.

| Event | Connected | |error| median / 68% / 90% / max (d) | Envelope covers truth | Δν/Δν_true |
|---|---|---|---|---|
| J1418 2019 | 15/20 | 0.65 / 1.3 / 2.4 / 5.9 | 12/15 | 0.9985–1.0009 |
| J1044 2020 (14-d) | 5/20 | 1.6 / 3.1 / 4.0 / 4.2 | 4/5 | 0.9999–1.0001 |
| J1418 2022 | 16/20 | 1.2 / 2.5 / 14.5 / 25.7 | 9/16 | 0.994–1.0045 |
| J1826 2023 | 12/20 | 0.28 / 0.8 / 1.6 / 1.6 | 9/12 | 0.9995–1.0002 |
| J1418 2024 | 12/20 | 0.35 / 0.7 / 2.7 / 4.2 | 8/12 | 0.9989–1.0009 |

**What it shows:**
- **Sizes are reliable at the real signal-to-noise.** Δν is within 0.6% in every connected run, so T2 stands.
- **Epochs are good to a few days, not to the comb.**
  - About a third of connected runs land on the right comb tooth (|error| ≤ 0.01 d).
  - The rest are off by 1–4 teeth, and for J1418 2022 a few runs are off by 10–26 d, where the truth fell outside the scanned window.
  - The score envelopes cover the truth in only 56–80% of runs, so the calibrated errors replace them.
- **Failure to connect is common even with an exact model.** 25–75% of runs fail at the real signal-to-noise, many with χ²_red 20–80, like the two real failures.
  - So the real J1826 and J1418 2024 failures need no physical explanation; this fitter at this signal-to-noise is enough.
- **J1044 is poorly calibrated:** only 5 of its 20 runs connected, most of the rest having fewer than 10 TOAs a side.

## Post hoc: why two events did not connect
- **J1418−6058, 2024:**
  - The joint fit fails on one 7-d TOA at MJD 60598.5, with a residual of +0.37 cycles. It is a 26σ outlier with H = 10.4, just above the cut, which shows that curvature errors fail at low H. All other residuals are within ±0.05 cycles, though the pre-event side alone has χ²_red 3.04.
  - **Without it:** χ²_red 1.87, t_g 60446.73 (envelope 60434.18–60447.44) and Δν 16.593 µHz.
  - The 0.25-cycle threshold was chosen after seeing the residuals. The registered verdict stays "not phase-connected".
  - The epoch's position inside B15's likely window is not evidence: the scanned gap (60427–60448) lies inside that window anyway.
- **J1826−1256, 2023:**
  - The pre-event side fits (χ²_red 1.87). The post-event TOAs are inconsistent with any smooth model:
    - adjacent 7-d points jump by 0.1–0.2 cycles against σ ≈ 0.01;
    - even a quintic in the post side alone leaves χ²_red 43;
    - an exponential recovery term (best τ ≈ 30 d) reaches only χ²_red 59.
  - **Possible causes, which I cannot distinguish:**
    - a post-glitch profile change against the fixed pre-glitch template (as Ye et al. 2026 saw in J0205);
    - unreliable low-H TOAs;
    - a fitter failure;
    - rotational irregularity.
  - The matched self-test shows that fitter failures of this size are common at this signal-to-noise (unconnected synthetic runs reach χ²_red 35–81).
  - The B15 step itself is not in question (B15 checks 1–3).

## What this changes in the glitch list
- **Epochs (best value and calibrated uncertainty):**
  - J1418 2019: 58848.1, ±1.3 d (68%), ±2.4 d (90%);
  - J1044 2020: 58923.6, ±3 d (68%), ±4 d (90%); only 5 synthetic runs connected;
  - J1418 2022: 59726.9, ±2.5 d (68%); the 90% tail reaches ±15 d.
- **Sizes:** the B16 values above.
- **J1826 2023 and J1418 2024** keep B15's ranges. J1418 2024 carries the post-hoc epoch as a note.

## Caveats
- **No standard timing package:** this is a numpy fitter, not PINT or Tempo2.
- **Asymmetric templates:** pre-event TOAs are measured against a template built from the same photons, while post-event TOAs use that fixed template. The two sides are treated asymmetrically, and a post-glitch profile change would bias the post-event TOAs.
- **Model-conditional epochs:** they assume no phase jump and no recovery faster than 7 d.
- **Registered self-test:**
  - synthetic χ²_red 0.78–2.27;
  - the four 112-d events reuse the same five epoch placements;
  - the synthetic ν̇ perturbation (2×10⁻¹⁶ Hz s⁻¹) was about 15 times smaller than the corrections the real fits needed;
  - no timing noise or ν̈.

## Sources
- Ye et al. (2026). "Discovery of Short-Term γ-Ray Pulsed Radiation Variations Following a Glitch in PSR J0205+6449". [arXiv:2605.25205](https://arxiv.org/abs/2605.25205)
