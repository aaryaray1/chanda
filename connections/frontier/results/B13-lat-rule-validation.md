# B13 results · Validation census of the frozen B10 rule on ten LAT-timed pulsars with glitch catalogues: primary test inconclusive (2 of 2 eligible glitches found, 5 needed); every catalogued step above threshold recovered, with sizes within 10%; no false events in the Crab or Geminga; two uncatalogued J0205+6449 glitches (2022, 2025)

**Tier T** (pre-registered). **Status:** run as registered; not yet refereed. Everything beyond the registered runs and score is post hoc and labelled.

**Provenance:**
- **Pre-registration and code freeze:** `../prereg/B13-lat-rule-validation.md` with `../analysis/b13_validation.py`, `b13_ephem.py` and `b13_calibrate_start.py`, commit `a68c633` (2026-11-29 20:48 CET), before any photon of these pulsars was downloaded. The B10 rule is unchanged since `c9fa51f`.
- **Numbers:**
  - `B13-<pulsar>.json` (registered runs);
  - `B13-score.json` (registered score);
  - `B13-posthoc-<pulsar>.json` for J0205+6449, J2021+3651 and J2229+6114, from `../analysis/b13_posthoc.py`, and the Doppler bound from `../analysis/b13_geometry.py` (post hoc).
- **Data:** MJD 58600–61372 (27 April 2019 to 28 November 2026), 49 windows of 56 d per pulsar, photons within 2°.
- **Deviations:**
  - One of the 30 photon queries (J2229+6114, MJD 60450–61372) timed out at the server. It was resubmitted unchanged at 23:58 and J2229 was run on it. Nothing else in the run differs from the registration.
  - The purity set was wrong for one pulsar (see *Purity*). I took "Jodrell-timed" from the 3PC model's TOA source and did not check that Jodrell's catalogue coverage of each pulsar continues after 2019.

## Answer
**Primary test H_B13 (recall ≥ 0.8): inconclusive.**
- **Not enough eligible glitches:** the catalogues hold only 2 eligible glitches (Δν/ν ≥ 5×10⁻⁷, MJD 58800–61260) in the pulsars that pass the gate, and the test needs 5.
- **Both were matched:** recall 2/2, Wilson 95% interval 0.34–1.
- **Why so few:** five of the ten pulsars fail the strength-matched self-test (median H 30–47). Of the five that pass, the Crab and Geminga had no catalogued glitch of that size in the span.

**What B13 does show, in the five bright pulsars** (median H 98–7080):
- **Recall:** every catalogued glitch of Δν/ν ≥ 5×10⁻⁷ at any epoch is matched by a registered event (3 of 3). One sub-threshold glitch (J2229+6114, 2021) is also matched, as a `lock_lost`.
- **Sizes:** B10's step is 0.9998 and 0.909 of the catalogue Δν for the two eligible glitches.
  - The post-hoc local fit gives 1.001 for J2021's.
  - For J2229 it gives 0.906, 1.6σ below Jodrell's preliminary (870 ± 50)×10⁻⁹.
- **Epochs:** the rule's ranges are much narrower than the catalogue's epoch errors.
  - J2021's 2019 glitch: Jodrell gives 58668 ± 114, B10 58600–58712.
  - J2229's 2026 glitch: Jodrell gives 61071 ± 76, B10 61064–61176.
- **False events:** none in the Crab or Geminga, each tracked in one chain through all 49 windows.
- **Unmatched events:** J0205+6449 has the only two. Post hoc, both look like real glitches that the catalogues miss. Neither table lists a J0205 glitch after 2018, although Jodrell's table does list 2023 and 2026 glitches for J2021 and J2229. Why is unknown.
  - **2022:** MJD 59776–59944 (July–December 2022), Δν = 46–48 µHz, **Δν/ν ≈ 3.1×10⁻⁶**, Δν̇/ν̇ ≈ 1.4×10⁻².
  - **2025:** MJD 60896–61008 (August–November 2025), Δν = 24.1 ± 0.2 µHz, **Δν/ν = 1.58×10⁻⁶**, Δν̇/ν̇ ≈ 6×10⁻³.

**Registered purity prediction:** zero unmatched B10 events before MJD 61000 in the four Jodrell-timed targets. **Formally not met:** J0205's 2022 event is unmatched. The post-hoc evidence below says it is a real glitch and not a false detection, so the formal miss most likely reflects an incomplete reference rather than the rule. That reading is post hoc.

**What this means for B8–B12:**
- **Bright pulsars:** B13 supports B10 there. It found all catalogued glitches, measured sizes to within 10%, and gave no false event in two very bright pulsars.
- **Faint pulsars:** B13 is silent where most of the earlier uncatalogued glitches sit. All five faint targets failed the self-test, so B10's recall there is still unmeasured. The faint-pulsar claims (J1813−1246, J1907+0602, J1709−4429, J1023−5746) still rest on their own evidence: stacked spectra, split windows and self-tests.
- **The registered consequence does not trigger:** "if H_B13 is not supported, flag the earlier glitches" applies only to a "not supported" verdict, and this one is inconclusive.

## Per pulsar (registered runs)
| Pulsar | Photons | Median H | Injected steps (µHz) | Self-test (of 5) | Verdict | Tracking and events |
|---|---|---|---|---|---|---|
| J0205+6449 | 145 385 | 97.8 | 19.0, 11.4 | 5 | searched | 39 of 49 windows in chains of 19, 18, 2; `glitch_in_gap` 59776–60000 (d 41.5 µHz) and 60896–61288 (d 15.6 µHz) |
| J0534+2200 (Crab) | 265 346 | 5017 | 37.0, 22.2 | 5 | searched | 49 of 49 in one chain; no event |
| J0633+1746 (Geminga) | 525 423 | 7080 | 5.3, 3.2 | 5 | searched | 49 of 49 in one chain; no event |
| J1124−5916 | 164 235 | 46.8 | 9.2, 5.5 | 3 | not testable (self-test failed) | — |
| J1341−6220 | 342 540 | 31.3 | 6.5, 3.9 | 0 | not testable (self-test failed) | — |
| J1420−6048 | 499 755 | 41.5 | 18.3, 11.0 | 1 | not testable (self-test failed) | — |
| J1833−1034 | 407 883 | 30.7 | 20.2, 12.1 | 0 | not testable (self-test failed) | — |
| J2021+3651 | 461 814 | 1167 | 12.0, 7.2 | 5 | searched | 49 of 49 in chains of 1, 29, 19; `glitch` 58600–58712 (d 11.40 µHz) and 60224–60336 (step 24.31 µHz) |
| J2111+4606 | 171 141 | 30.5 | 7.9, 4.8 | 0 | not testable (self-test failed) | — |
| J2229+6114 | 251 152 | 503 | 24.2, 14.5 | 5 | searched | 47 of 49 in chains of 12, 31, 4; `lock_lost` 59216–59440 (d 3.37 µHz) and `glitch` 61064–61176 (step 15.31 µHz) |

- The injected steps are 2.5 and 1.5 × step_min, where step_min = 5×10⁻⁷ F0.
- The start-zone check had no input in any searched pulsar, because every first chain starts at the first window. The end-zone check found nothing.

## Reference glitches and matches (registered score)
| Pulsar | Reference (MJD, Δν/ν, source) | Eligible | B10 event | B10 / reference Δν |
|---|---|---|---|---|
| J0534+2200 | 58687.6, 3.2×10⁻⁸, Jodrell | no (below 5×10⁻⁷) | — (0.94 µHz, below step_min 14.8) | — |
| J0534+2200 | 60872.9, 4.5×10⁻⁹, Jodrell | no | — | — |
| J2021+3651 | 58668 ± 114, 1.19×10⁻⁶, Jodrell | no (anchor zone) | `glitch` 58600–58712 | 0.997 (d) |
| J2021+3651 | 60289 ± 8, 2.52×10⁻⁶, Jodrell | **yes** | `glitch` 60224–60336 | **0.9998** |
| J2229+6114 | 59262 ± 6, 2.8×10⁻⁷, Jodrell | no (below 5×10⁻⁷) | `lock_lost` 59216–59440 | 0.72 (step) |
| J2229+6114 | 61071 ± 76, 8.7×10⁻⁷, Jodrell | **yes** | `glitch` 61064–61176 | **0.909** |
| J1124−5916 | 58623.7, 3.2×10⁻⁷, 3PC | (not testable) | — | — |

- **Other pulsars:** J0205+6449, Geminga and J1341−6220, J1420−6048, J1833−1034 and J2111+4606 have no reference glitch in 58600–61372 in either table or in 3PC.
- **Secondary 1** (all epochs, zone events counted): 3 of 3 glitches of Δν/ν ≥ 5×10⁻⁷ were matched.
- **Secondary 3** (sizes): the median B10/reference step ratio over the eligible glitches is 0.95.

## Purity
**Registered.** The purity statement covers the four Jodrell-timed targets.
- **Prediction:** zero unmatched B10 events before MJD 61000.
- **Events:** J0205+6449 2 (both unmatched), the Crab 0, J2021+3651 2 (both matched), J2229+6114 2 (both matched).
- **Verdict: not met.** J0205's `glitch_in_gap` 59776–60000 has no reference glitch. Its other event (epoch 61092, range 60896–61288) falls after 61000, so it is outside the prediction.
- **Rate:** the registration asks for a per-pulsar-decade false-event rate when unmatched events appear. Formally it is 1 event in 4 × 6.6 = 26 pulsar-years, or 0.38 per pulsar-decade (one-sided Poisson 95% upper limit 1.8).

**Post hoc: why the formal rate is probably misleading.** For J0205 after 2018 there is no glitch on record, and no evidence that the record is complete.
- **Jodrell's table** ends with a glitch at 58320 ± 97. The ±97 d epoch error suggests the radio sampling of this faint pulsar was already sparse then.
- **ATNF's J0205 entries** end at the same glitch (Basu et al. 2022).
- **Liu et al. (2024)**, the latest Jodrell glitch analysis that includes J0205, uses its TOAs to MJD 59241. That cut is common to their whole sample (59236–59720), so it does not show that Jodrell stopped timing J0205.
- **Ye et al. (2026)** analyse LAT data to MJD 60000. Their Figure 2 marks only the catalogued glitches, the last at 58320. Their profile series ends near 59700, so it is neutral on the 2022 event.
- **A literature search** (`physlib search` and web searches) found no report of a later J0205 glitch.

Whether Jodrell's J0205 coverage continued, and why the catalogues lack these steps, is not known to me. But the evidence below makes a false detection very unlikely, so the unmatched events say more about the reference than about purity.
- **Without J0205:** the Crab, J2021 and J2229 give 0 unmatched events in about 20 pulsar-years. Geminga, which is radio-quiet and outside the registered purity set, adds another 7 pulsar-years with no events at all.

## J0205+6449: two likely uncatalogued glitches (post hoc)
Both events are registered B10 detections (`glitch_in_gap`). What follows tests whether they are real glitches or tracking artefacts. It uses the stacked spectrum, the windows around each gap and local step fits, as in B12.

**The 2022 event (gap 59804 → 59972).**
- **No power is left on the old track.** The six post-gap windows, stacked on offsets from the pre-chain's linear extrapolation (last 6 windows, rms 0.12 µHz), peak at +40.4 µHz.
  - The peak: S = 179 at 12σ, against a background maximum of 136.
  - Within ±3 µHz of zero, S = 96, at the background median (84).
  - The ±43.8 and ±87.6 µHz sidelobes of the peak (94–123) are background, and so are the daily-alias offsets (87–118).
  - So the post-gap track is the main signal, not a sidelobe of an unchanged pulsar. The pre-chain windows on their own fit peak at 0 (S = 277).
- **The step is localised by the windows around the gap.**
  - 59804 is on the pre track (H 65).
  - 59860 is weak on both tracks (H 17.6 / 27.9, below the rule's H ≥ 30).
  - 59916 is strongly on the post track (H 108 against 22 on the pre track).
  - So the glitch is in 59776–59944, probably inside the 59860 window (59832–59888, September–November 2022).
- **Size.** A local step fit (6 pre + 6 post windows, linear ν with a step in ν and ν̇) gives:
  - Δν = 45.7 ± 0.5 µHz with the step at mid-gap (59888);
  - 48.2 ± 0.4 µHz with the step at 59860.
  - So Δν/ν = 3.0–3.2×10⁻⁶ and Δν̇/ν̇ = 1.3–1.5×10⁻². These are model errors; the epoch dominates.
- **Why the rule did not confirm it as a `glitch`.**
  - The post-glitch offset drifts down by about 3 µHz per window (from the Δν̇) and passes through 40.6–46.6 µHz.
  - That is B10's veto band around the 43.6 µHz alias, so the glitch band could not take it.
  - The rule lost lock and recovered it as `glitch_in_gap`.

**The 2025 event (gap 60924 → 61260).**
- **The five untracked gap windows (60980–61204) all peak on the post track.**
  - Their global peaks have H = 41, 80, 185, 102 and 141.
  - Their offsets from the pre extrapolation fall smoothly: 23.3, 22.3, 20.8, 19.4, 18.0, then 17.0 µHz at 61260.
  - On the pre track the same windows give only H = 14–22.
  - Stacked, they peak at +24.7 µHz (S = 206 against a background maximum of 141). The two registered post windows give +17.1 µHz (S = 100 against 51).
- **Epoch:** 60924 is on the pre track (H 79), and 60980 is already on the post track. So the glitch is in 60896–61008, most likely 60924–60980 (September–October 2025).
- **Size:** a step fit using the six band windows gives Δν = 24.09 ± 0.23 µHz, so **Δν/ν = 1.58×10⁻⁶** and Δν̇/ν̇ = 6.1×10⁻³ (step at 60952).
- **Why the rule lost these windows.**
  - The post-glitch ν̇ falls to the lower edge of B13's per-window fold grid, which is the 3PC ν̇ extrapolation ±10⁻¹². J0205's ν̇ before the glitch was already about 5×10⁻¹³ below that extrapolation.
  - So in 61036–61204 the strongest peaks sit at the grid edge, and B10 rejects edge peaks.
  - The rule regained lock only at 61260, which is why its range is 336 d wide.

**Not a pipeline artefact.** Four other pulsars are timed with the same spacecraft files, code and windows, and each stays on one chain through both J0205 epochs:
- the Crab, inside ±3 µHz;
- Geminga, inside ±1 µHz;
- J2021+3651 (chain 58684–60252 and 60308–61316);
- J2229+6114 (chain 59412–61092).

What they rule out:
- **A clock-rate error** of Δν/ν = 3×10⁻⁶ would move the Crab by 89 µHz.
- **A Doppler (velocity) error** would have to project 900 m/s (2022) or 474 m/s (2025) onto J0205's direction. The four controls lie 24–64° from J0205 and each bounds the error's projection onto its own direction (30–93 m/s). The largest projection onto J0205 that any velocity error can have under those four bounds is 65 m/s, which could fake at most Δν/ν = 2.2×10⁻⁷. That is more than ten times smaller than either step.

**In context.** J0205's known large glitches (≥ 10⁻⁶) are at 52920, 54907, 55836 and 58320 (Jodrell; Basu et al. 2022), with intervals of 930–2480 d. A 3.1×10⁻⁶ glitch about 1500 d after 58320 and a 1.6×10⁻⁶ one about 1100 d later fit that pattern. Δν̇/ν̇ ≈ 10⁻² also matches J0205's earlier large glitches (1.2–5.2×10⁻² in ATNF).

**Status.**
- These are registered B10 events with post-hoc support, not catalogue matches.
- Jodrell's own data after 2021, NICER, or a LAT phase-coherent timing solution could confirm them.
- I count them as likely glitches, with the same standing as B12's J1813 detection, not as established.

## What B13 taught about the rule (post hoc)
1. **The alias veto removes real steps.**
   - B10's glitch band excludes ±3 µHz around 43.6, 87.2 and 130.8 µHz, to avoid exposure sidelobes.
   - A young pulsar's large Δν̇ makes the post-glitch offset drift, and it can sit in a vetoed band for several windows (J0205, 2022).
   - The rule then still reports a `glitch_in_gap`, but with a wide range.
2. **A fold grid tied to the reference model loses post-glitch windows.** The fix for a future rule is to centre each window's ν̇ grid on the tracked chain's ν̇, not on the reference model.
3. **The self-test failed in every pulsar with median H < 50:**
   - J1124 (46.8) passed 3 of 5;
   - J1420 (41.5) passed 1 of 5;
   - J1341, J1833 and J2111 (30–31) passed none.

   B12's two passes at median H < 50 (J1813 at 39.4 and J1907) had large steps in Hz (F0 = 20.8 and 9.4 Hz). Here J1420 (F0 = 14.7 Hz, steps 18 and 11 µHz) still failed at 41.5. So the faint-pulsar regime remains the rule's weak point.
4. **Bright-pulsar step sizes are accurate.** For J2021 the error is 0.02–0.1%. For J2229 it is 9%, against a catalogue value that is itself uncertain by 6%.

## Limits
- **Two eligible glitches cannot measure a recall of 0.8.** The Wilson interval 0.34–1 includes rules that miss most glitches.
- **No faint-pulsar recall:** recall for pulsars as faint as most of B8–B12's targets is not measured at all.
- **Purity is weak as well:** about 20 pulsar-years with a reference known to be active (the Crab, J2021, J2229), giving a one-sided 95% upper limit of 1.5 false events per pulsar-decade.
- **Catalogue lag:** 2026 glitches may not be catalogued yet.
- **Unquantified catalogue incompleteness:** the J0205 case suggests that a catalogue's coverage of a pulsar can lapse without notice.
- **The J0205 glitches and the rule lessons above are post hoc.** The registered statements are the score and the purity verdict.

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132) · [doi:10.3847/1538-4357/acee67](https://doi.org/10.3847/1538-4357/acee67)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
- Liu et al. (2024). "Measuring glitch recoveries and braking indices with Bayesian model selection". *MNRAS* 532, 859. [arXiv:2406.09219](https://arxiv.org/abs/2406.09219) · [doi:10.1093/mnras/stae1499](https://doi.org/10.1093/mnras/stae1499)
- Ye et al. (2026). "Discovery of Short-term γ-Ray Pulsed Radiation Variations Following a Glitch in PSR J0205+6449". *ApJL* 1003, L49. [arXiv:2605.25205](https://arxiv.org/abs/2605.25205) · [doi:10.3847/2041-8213/ae6b6b](https://doi.org/10.3847/2041-8213/ae6b6b)
