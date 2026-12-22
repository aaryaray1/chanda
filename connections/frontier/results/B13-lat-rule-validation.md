# B13 results · Validation census of the frozen B10 rule on ten LAT-timed pulsars with glitch catalogues: primary recall test inconclusive (2 of 2 eligible glitches found, 5 needed); registered purity prediction not met (J0205+6449); post hoc, J0205's two unmatched events are likely uncatalogued glitches (2022, 2025)

**Tier T** (pre-registered). **Status:** run as registered; refereed 2026-11-30 ("needs revision") and revised here.
- **What the referee found:**
  - I had not applied a registered consequence: the false-event rate applied to the earlier claims.
  - I had called three bright earlier targets faint.
  - The self-test lesson was wrong.
  - The Doppler margin for 2025 was overstated.
  - I had misread Liu et al.'s data cut and inferred sparse radio sampling that is not there.
  - The note understated the catalogue tension over J0205.
- **What the referee confirmed:** every registered number, and the frozen code.
- Everything beyond the registered runs and score is post hoc and labelled.

**Provenance:**
- **Pre-registration and code freeze:** `../prereg/B13-lat-rule-validation.md` with `../analysis/b13_validation.py`, `b13_ephem.py` and `b13_calibrate_start.py`, commit `a68c633` (2026-11-29 20:48 CET), before any photon of these pulsars was downloaded. The B10 rule is unchanged since `c9fa51f`; `efff552` changed only its output fields.
- **Numbers:**
  - `B13-<pulsar>.json` (registered runs);
  - `B13-score.json` (registered score);
  - `B13-posthoc-<pulsar>.json` for J0205+6449, J2021+3651 and J2229+6114, from `../analysis/b13_posthoc.py` (post hoc);
  - `B13-split-J0205+6449.json`, from `../analysis/b13_split.py` (post hoc split-window folds);
  - the Doppler bounds from `../analysis/b13_geometry.py` (post hoc).
- **Data:** MJD 58600–61372 (27 April 2019 to 28 November 2026), 49 windows of 56 d per pulsar, photons within 2°.
- **Deviation:** one of the 30 photon queries (J2229+6114, MJD 60450–61372) timed out at the server. It was resubmitted unchanged at 23:58 and J2229 was run on it. Nothing else in the run differs from the registration.

## Answer
**Primary test H_B13 (recall ≥ 0.8): inconclusive.**
- **Not enough eligible glitches:** the catalogues hold only 2 eligible glitches (Δν/ν ≥ 5×10⁻⁷, MJD 58800–61260) in the pulsars that pass the gate, and the test needs 5.
- **Both were matched:** recall 2/2, Wilson 95% interval 0.34–1.
- **Why so few:**
  - Five of the ten pulsars fail the strength-matched self-test (real median H 30–47).
  - Of the five that pass, three (the Crab, Geminga and J0205) have no eligible catalogued glitch.

**Registered purity prediction (zero unmatched B10 events before MJD 61000 in the four Jodrell-timed targets): not met.**
- **The unmatched events:** J0205+6449 has two B10 events with no reference glitch. The 2022 one (59776–60000) is before 61000. The registration does not say which time decides "before 61000" for the 2025 one: its midpoint epoch is 61092, but its range starts at 60896.
- **So the count is 1 or 2 unmatched events in 26.3 pulsar-years:**
  - a formal false-event rate of **0.38–0.76 per pulsar-decade**;
  - one-sided Poisson 95% upper limits of 1.8–2.4 per pulsar-decade.

**The registered consequence, applied to the earlier claims.** The registration requires this rate to be "applied to the earlier claims". At the formal rate, the earlier searches that produced uncatalogued registered detections would be expected to contain these numbers of false events:

| Search | Rule | Span searched (yr) | Uncatalogued registered detections | Expected false events (formal rate 0.38–0.76/decade) | 95% upper (1.8–2.4/decade) |
|---|---|---|---|---|---|
| B8, J1023−5746 | B8 rule | 6.9 | 2 (2021, 2024) | 0.26–0.52 | 1.2–1.7 |
| B9, CTA 1 | B9 rule | 14.6 | 1 (2025) | 0.55–1.1 | 2.6–3.5 |
| B11, J1709−4429 | B10 | 7.5 | 1 (2024) | 0.29–0.57 | 1.4–1.8 |
| B12, J1813−1246 | B10 | 7.5 | 1 (2023) | 0.29–0.57 | 1.4–1.8 |
| **Total** | | 36.5 | **5** | **1.4–2.8** | 6.6–8.7 |

- **The rule alone is not enough.** Taken at face value, 1–3 of the five earlier uncatalogued registered detections could be false, so the rule's event alone does not establish any of them.
- **Each claim rests on its own checks,** done in its note:
  - persistent multi-window chains;
  - split-window folds;
  - stacked spectra;
  - J1023's glitch-like Δν̇ steps.
- **Two qualifications** (post hoc):
  - B8 and B9 used earlier rules, not B10, so the rate is borrowed for them.
  - The formal rate is driven entirely by J0205's events, which the checks below suggest are real glitches. If they are, B13 observed no false event in 26.3 pulsar-years: an upper limit of 1.1 per pulsar-decade, or ≤ 4.2 expected over the same 36.5 yr. That bound is still too weak to vouch for the earlier claims.

**What B13 does show in the five pulsars that pass** (real median H 98–7080):
- **Recall:** every catalogued glitch of Δν/ν ≥ 5×10⁻⁷ at any epoch is matched by a registered event (3 of 3). One sub-threshold glitch (J2229+6114, 2021) is also matched, as a `lock_lost`.
- **Sizes:**
  - B10's step is 0.9998 and 0.909 of the catalogue Δν for the two eligible glitches.
  - The post-hoc local fit gives 1.001 for J2021's.
  - For J2229 it gives 0.906, 1.6σ below Jodrell's preliminary (870 ± 50)×10⁻⁹.
- **Epochs:** B10's 112-d ranges are narrower than the catalogue's epoch error for J2021's 2019 glitch (±114 d) and J2229's 2026 glitch (±76 d). They are much wider than it for the other two (±8 d and ±6 d).
- **False events:** none in the Crab or Geminga, each tracked in one chain through all 49 windows.

**What it means for B8–B12, by strength and by detection route.**
- **Same regime as B13's searched pulsars:** most earlier claims sit there, not in the faint regime. Real median H:
  - J1709 1851 (B11);
  - CTA 1 916 (B9);
  - J1907 123 (B12);
  - J1023 113 (B8);
  - only J1813, at 39.4, is faint.
- **For registered B10 events in bright pulsars** (J1709's 2024 glitch): B13's recall and size results apply directly. Its purity result is mixed, because the only unmatched events are in a pulsar of similar strength (J0205, H 98).
- **The faint regime is untested** (J1813's 2023 glitch). Every B13 target with real median H < 50 failed the self-test, and the pass/fail boundary there is fragile (lesson 3).
- **The zone routes are untested.** B13's start-zone check never had input, and its end-zone check never fired. J1907's 2019 and 2026 glitches, J1709's ~61250 glitch and J1023's ~61203 glitch all came through those routes, or post hoc. B13 says nothing about them.
- **Different rules:** B8 and B9 used earlier rules, so B13 informs them only by analogy.
- **H_B13's own consequence does not trigger:** "if H_B13 is not supported, flag the earlier glitches" applies only to a "not supported" verdict, and this one is inconclusive.

## Per pulsar (registered runs)
| Pulsar | Photons | Median H (real) | Median H (synthetic seeds) | Injected steps (µHz) | Self-test (of 5) | Verdict | Tracking and events |
|---|---|---|---|---|---|---|---|
| J0205+6449 | 145 385 | 97.8 | 86–105 | 19.0, 11.4 | 5 | searched | 39 of 49 windows in chains of 19, 18, 2; `glitch_in_gap` 59776–60000 (d 41.5 µHz) and 60896–61288 (d 15.6 µHz) |
| J0534+2200 (Crab) | 265 346 | 5017 | 4706–4783 | 37.0, 22.2 | 5 | searched | 49 of 49 in one chain; no event |
| J0633+1746 (Geminga) | 525 423 | 7080 | 6946–7052 | 5.3, 3.2 | 5 | searched | 49 of 49 in one chain; no event |
| J1124−5916 | 164 235 | 46.8 | 33.6–43.7 | 9.2, 5.5 | 3 | not testable (self-test failed) | — |
| J1341−6220 | 342 540 | 31.3 | 28.9–31.6 | 6.5, 3.9 | 0 | not testable (self-test failed) | — |
| J1420−6048 | 499 755 | 41.5 | 29.4–34.7 | 18.3, 11.0 | 1 | not testable (self-test failed) | — |
| J1833−1034 | 407 883 | 30.7 | 31.1–32.3 | 20.2, 12.1 | 0 | not testable (self-test failed) | — |
| J2021+3651 | 461 814 | 1167 | 1048–1094 | 12.0, 7.2 | 5 | searched | 49 of 49 in chains of 1, 29, 19; `glitch` 58600–58712 (d 11.40 µHz) and 60224–60336 (step 24.31 µHz) |
| J2111+4606 | 171 141 | 30.5 | 30.9–33.8 | 7.9, 4.8 | 0 | not testable (self-test failed) | — |
| J2229+6114 | 251 152 | 503 | 428–448 | 24.2, 14.5 | 5 | searched | 47 of 49 in chains of 12, 31, 4; `lock_lost` 59216–59440 (d 3.37 µHz) and `glitch` 61064–61176 (step 15.31 µHz) |

- The injected steps are 2.5 and 1.5 × step_min, where step_min = 5×10⁻⁷ F0.
- The start-zone check had no input in any searched pulsar, because every first chain starts at the first window. The end-zone check found nothing.

## Reference glitches and matches (registered score)
| Pulsar | Reference (MJD, Δν/ν, source) | Eligible | B10 event | B10 / reference Δν |
|---|---|---|---|---|
| J0534+2200 | 58687.565, 3.2×10⁻⁸, Jodrell | no (below 5×10⁻⁷) | — (0.94 µHz, below step_min 14.8) | — |
| J0534+2200 | 60872.9 and 60893.9 (2.3 and 4.5×10⁻⁹), Jodrell; merged by the 40-d rule | no | — | — |
| J2021+3651 | 58668 ± 114, 1.19×10⁻⁶, Jodrell | no (anchor zone) | `glitch` 58600–58712 | 0.997 (d) |
| J2021+3651 | 60289 ± 8, 2.52×10⁻⁶, Jodrell | **yes** | `glitch` 60224–60336 | **0.9998** |
| J2229+6114 | 59262 ± 6, 2.8×10⁻⁷, Jodrell | no (below 5×10⁻⁷) | `lock_lost` 59216–59440 | 0.72 (step) |
| J2229+6114 | 61071 ± 76, 8.7×10⁻⁷, Jodrell | **yes** | `glitch` 61064–61176 | **0.909** |
| J1124−5916 | 58623.7, 3.2×10⁻⁷, 3PC | (not testable) | — | — |

**Notes:**
- **Pulsars with no reference glitch in 58600–61372** in either table or in 3PC: J0205+6449, Geminga, J1341−6220, J1420−6048, J1833−1034 and J2111+4606.
- **The ATNF copy adds nothing for this period.** It lists no glitch after 58600 for any of the ten targets, not even the Crab's 58687.565 or J2229's 59262. In practice the reference is Jodrell plus 3PC.
- **For the southern targets an empty reference means no coverage, not no glitches.** J1341−6220 has 35 Jodrell entries, the last at 58214.
- **J2021's 2019 glitch** (post hoc):
  - **The two catalogue entries disagree.** Liu et al. (2024) date it 58245(5) with 1.34×10⁻⁶; Jodrell's table gives 58668 ± 114 with 1.19×10⁻⁶.
  - **The LAT data side with the table.** The 3PC model, fitted to data up to 58678 with no glitch after 57209, matches the 58628 window to 0.11 µHz, and the step falls between the 58628 and 58684 windows.
  - **The daily-alias check cannot separate it.** The step (11.40 µHz) lies within 0.17 µHz of the daily alias (11.574 µHz). The catalogue confirms the glitch, so the match stands.
- **Secondary 1** (all epochs, zone events counted): 3 of 3 glitches of Δν/ν ≥ 5×10⁻⁷ were matched.
- **Secondary 3** (sizes): the median B10/reference step ratio over the eligible glitches is 0.95.

## Purity
**Registered.**
- **Events in the four Jodrell-timed targets:** J0205+6449 2 (both unmatched), the Crab 0, J2021+3651 2 (both matched), J2229+6114 2 (both matched).
- **Verdict: not met,** with 1–2 unmatched events depending on which time decides "before 61000". The rates and their application are given in the Answer.

**Post hoc: is the J0205 reference incomplete, or are the events false?** Both readings have evidence.
- **For an incomplete reference:**
  - The LAT evidence below for two real steps is strong. The pulsed signal sits at persistent offsets for 18 and 7 windows, and no power is left on the old track.
  - Neither catalogue lists a J0205 glitch after 58320.
  - Ye et al. (2026) analyse LAT data to MJD 60000. Their Figure 2 marks only the catalogued glitches, the last at 58320. Their profile series ends near 59660, before the 2022 event, so it is neutral.
  - A literature search (`physlib search` and web searches) found no report of a later J0205 glitch.
- **Against it:** Jodrell was timing J0205 densely and is still updating its table for other LAT pulsars.
  - Liu et al. (2024) list 778 J0205 ToAs over 53725–59241, about one every 7 d. They date the 58320 glitch to 58320.8(4), from 165 ToAs over 57358–59241.
  - Their 59241 data end is shared by a cluster of 11 pulsars ending 59221–59248. That cluster includes J2021 (59243), which Jodrell kept timing: its table lists J2021's 2023 glitch. So 59241 is a data freeze, not the end of monitoring.
  - Jodrell's table is updated for J2021 (2023) and J2229 (2026). If J0205's monitoring continued at that cadence, a 3×10⁻⁶ glitch would hardly be missed.
- **Possible explanations:** catalogue lag for this pulsar, a lapse in its monitoring, or a problem in the LAT analysis that the checks below do not reveal.
- **Status of the purity set:** I took "Jodrell-timed" from the 3PC model's TOA source. Whether J0205 belonged in the purity set for 2022–2026 is unknown, so it is *possibly* mis-specified. I did not check coverage before registering.

## J0205+6449: two likely uncatalogued glitches (post hoc)
Both events are registered B10 detections (`glitch_in_gap`). What follows tests whether they are real glitches or tracking artefacts.

**The 2022 event (gap 59804 → 59972), at MJD 59800–59832.** The per-window offsets show it best (`band_offsets` in `B13-posthoc-J0205+6449.json`).
- **The offsets.** Each window's strongest peak in the glitch band, measured from the pre-chain's linear extrapolation (last 6 windows, rms 0.12 µHz), is:

  | Window | 59860 | 59916 | 59972 | 60028 | 60084 | 60140 | 60196 | 60252 |
  |---|---|---|---|---|---|---|---|---|
  | Offset (µHz) | 49.4 | 45.3 | 41.8 | 38.5 | 35.2 | 32.2 | 29.8 | 27.5 |
  | H | 28 | 108 | 66 | 40 | 147 | 96 | 72 | 100 |

  - On the pre track the same windows give H = 14–29.
  - An 18-window chain then follows at offsets far from any alias.
- **Not an alias.**
  - The offset drifts steadily, by about −3.3 µHz per window, out of the 40.6–46.6 µHz band around the 43.6 µHz exposure alias, and keeps going.
  - A sidelobe of an unchanged pulsar would stay at a fixed offset, and would leave the main peak at zero. In the six post-gap windows, stacked, the zero offset is at the background level.
- **The stacked spectrum.** Over those six windows it peaks at +40.4 µHz. Its height is 1.32 times the background maximum (179 against 136), with the best of 61 trial slopes (−46 µHz per 1000 d) chosen. The background is heavy-tailed, so I quote the ratio to its maximum, not a σ.
- **Epoch, from split-window folds** (`b13_split.py`). Each half- or quarter-window is folded on the pre-glitch line and on the fitted post-glitch track (both ±3 µHz, each with its own ν̇):
  - The first half of the 59804 window (59776–59800) is on the pre track: H 65.7 against 11.4.
  - Its last quarter (59815–59832) is on the post track: H 34.1 against 13.7.
  - The quarter between (59800–59815) leans to the pre track (19.7 against 9.3).
  - The first half of 59860 is on the post track (28.4 against 10.3).
  - The 59748 window shows no post-track power at all (H ≤ 17).

  So the pulsar switches tracks inside one window: the glitch is at **MJD 59800–59832 (9 August – 10 September 2022)**, probably near 59815.
- **Size** from a local step fit (6 pre + 6 post windows, linear ν with steps in ν and ν̇):
  - Δν = 45.7 ± 0.5 µHz with the step at 59888;
  - 48.2 ± 0.4 µHz with the step at 59860.
  - Evaluated at the split-window epoch (≈ 59816), the same post-glitch track gives Δν ≈ 50.6 µHz.
  - So **Δν/ν = 3.0–3.3×10⁻⁶** and Δν̇/ν̇ = 1.3–1.5×10⁻². The epoch dominates the error, and 3.3×10⁻⁶ is the value at the split-window epoch.

**The 2025 event (gap 60924 → 61260), at MJD 60938–60982.**
- **The untracked windows all sit on one track.** The five untracked gap windows (60980–61204) and the two registered post windows peak on one smoothly drifting post-glitch track:

  | Window | 60980 | 61036 | 61092 | 61148 | 61204 | 61260 | 61316 |
  |---|---|---|---|---|---|---|---|
  | Offset (µHz) | 23.3 | 22.3 | 20.8 | 19.4 | 18.0 | 17.0 | 16.3 |
  | H | 41 | 80 | 185 | 102 | 141 | 183 | 91 |

  On the pre track the same windows give H = 14–22.
- **The stacks** peak at +24.7 µHz for the gap windows (1.46 × the background maximum) and at +17.1 µHz for the two post windows (1.97 ×).
- **Epoch:** 60924 is on the pre track (H 79), and 60980 is already on the post track.
  - **Split-window folds:**
    - 60924–60938 is still on the pre track (H 30.4).
    - 60938–60952 is weak on both tracks.
    - The 60980 window, which has low exposure, is weak in its halves, but its 60969–60982 quarter is on the post track (21.0 against 11.7).
    - From 61008 on, the post track dominates (H 35–39 in the halves of 61036).
    - The 60868 window shows no post-track power.
  - So the glitch is in **60938–60982 (20 September – 3 November 2025)**.
- **Size:** a step fit using these six band windows gives Δν = 24.1 µHz with the step at 60952. Over the epoch range 60938–60982 the step is 24.4–23.4 µHz, so **Δν/ν = 1.54–1.61×10⁻⁶** (1.58×10⁻⁶ at 60952), with Δν̇/ν̇ = 6×10⁻³.

**Why the rule recorded wide gaps instead of confirmed glitches.**
- **2022:** the offsets at 59916 (45.3 µHz) and 59972 (41.8 µHz) lie inside the alias-veto band, so B10's glitch band could not take them. The rule lost lock and recovered the event as a `glitch_in_gap` at 59972.
- **2025:** B13's fold grid is the 3PC ν̇ extrapolation ±10⁻¹². J0205's ν̇ before the glitch was already about 5×10⁻¹³ below that extrapolation, which projects 3PC's F2 (fitted to data ending 59104) about 6 years ahead. The extrapolation also ignores the model's 120 WAVE terms, which carry +2.0×10⁻¹³ of ν̇ at FINISH (B17 post hoc).
  - After the glitch, the peaks in 61036–61204 sit at the grid's lower edge (k = −20), where B10 rejects them.
  - The rule regained lock at 61260.

**Not a pipeline artefact.**
- **Four controls.** Four other pulsars are timed with the same spacecraft files, code and windows, and each is on a tracked chain through each J0205 epoch: the Crab, Geminga, J2021+3651 and J2229+6114.
- **Clock-rate error:** Δν/ν = 3×10⁻⁶ would move the Crab by 89 µHz.
- **Doppler (velocity) error:** it would have to project 900 m/s (2022) or 474 m/s (2025) onto J0205's direction (`b13_geometry.py`).
  - **From the controls' tracking tolerances** (30–93 m/s each), the largest possible projection is 65 m/s. That is 14× and 7× smaller than needed.
  - **From the controls' actual residuals,** each window measured against a linear prediction from its previous three, at the J0205 epochs, the bound is 3.2 m/s (Δν/ν ≈ 1×10⁻⁸), far smaller than needed.
    - The residual limits are: Crab 5.4 m/s, Geminga 0.8 m/s, J2021 1.9 m/s.
    - J2229 glitched itself at 61064–61176, inside that span, so it is loose (224 m/s), and the bound rests on the other three.
    - It applies to an error that switches on within a window or two, as the J0205 steps do. A slow ramp over several windows would be partly absorbed by the prediction.
- **A coincidence, reported but not common-mode.** J2229, the closest control (24°), has its weakest window at 59860 (H 0.37 × its median, with a normal 4677 photons), and a one-window excursion of +2.3 µHz at 59916. This coincides with J0205's weak 59860 window. It is not common-mode: the Crab and Geminga sit at 1.67× and 1.4× their median H at 59860, and do not move. It is also transient and about 35 m/s, far from the persistent 900 m/s needed.
- **Timing noise:** the pre-chain rms is 0.12 µHz, and J0205 wanders only about 10 µHz against 3PC over 1175 d. Neither is near a 24–48 µHz step within one or two windows.

**In context.**
- **J0205's earlier large glitches** (≥ 10⁻⁶) are at 52920 (Livingstone et al. 2009), 54907, 55836 and 58320 (Jodrell; Basu et al. 2022; Liu et al. 2024), with intervals of 930–2480 d.
- **The new steps fit that pattern:** a 3.1×10⁻⁶ glitch about 1500 d after 58320, then a 1.6×10⁻⁶ one about 1100 d later.
- **Δν̇:**
  - The 2022 Δν̇/ν̇ (1.3–1.5×10⁻²) lies in the range of those large glitches (1.2–5.2×10⁻²).
  - The 2025 value (6×10⁻³) is below it, though in the range of J0205's smaller glitches.

**Status.**
- These are registered B10 events with strong post-hoc support, but no independent confirmation, and a catalogue tension remains unresolved.
- A LAT phase-coherent timing solution across both events, Jodrell's own data after 2021, or NICER would settle them.
- I count them as likely glitches, with the same standing as B12's J1813 detection.

## What B13 taught about the rule (post hoc)
1. **The alias veto costs epoch precision.**
   - B10's glitch band excludes ±3 µHz around 43.6, 87.2 and 130.8 µHz (B6's measured exposure alias). The post-hoc and start-zone code uses 43.8 µHz, B12's sidelobe measurement; the ±3 µHz bands cover both.
   - A young pulsar's large Δν̇ makes the post-glitch offset drift, and it can sit in a vetoed band for several windows (J0205, 2022).
   - The step is still reported, as `glitch_in_gap`, but its range widens from 112 d to 224 d.
2. **A fold grid tied to an extrapolated reference model loses post-glitch windows.** Here 3PC's F2 was projected about 6 years beyond its data. A future rule should centre each window's ν̇ grid on the tracked chain's ν̇.
3. **The faint end of the self-test is fragile, and it does not test these failure modes.**
   - **B12's only pass below real median H 50** was J1813 (synthetic H 32–42.5, steps 26 and 16 µHz).
   - **In B13:**
     - J1420 ran at synthetic H 29–35 against a real 41.5, with steps of 18 and 11 µHz, and failed 4 of 5.
     - J1124 ran at synthetic 34–44 against a real 46.8, and passed 3 of 5.
   - **Why the strength match is loose:** `match_rate` calibrates the photon rate on only 3 synthetic windows, so it is good only to about 20% at the faint end.
   - **Conclusion:** around synthetic H 30–45, pass or fail depends on chance and on step size, and J1813's pass sits in that regime.
   - **The self-test cannot catch the B13 failure modes.** It injects Δν̇/ν̇ of only 10⁻³ and 5×10⁻⁴, with uniform exposure, and never places a step near 43.6 µHz.
   - **J1420's reference model lacks a glitch.** Jodrell's 58555 glitch (2.78×10⁻⁶, Δν̇/ν̇ 6.4×10⁻²) is missing from its 3PC model (data to 58533). So the reference ν̇ was about 1.1×10⁻¹² off at the start, beyond the fold grid, which may have pulled J1420's real median H down.
4. **Bright-pulsar step sizes are accurate.** For J2021 the error is 0.02–0.1%. For J2229 it is 9%, against a catalogue value that is itself uncertain by 6%.

## Limits
- **Two eligible glitches cannot measure a recall of 0.8.** The Wilson interval 0.34–1 includes rules that miss most glitches.
- **Recall in faint pulsars** (real median H < 50) is not measured.
- **Purity is weak in either reading:**
  - formally 0.38–0.76 per pulsar-decade;
  - with J0205's events treated as real, 0 events in 26 pulsar-years (upper limit 1.1 per pulsar-decade);
  - from only the Crab, J2021 and J2229 (20 pulsar-years), upper limit 1.5.
- **Catalogue lag:** 2026 glitches may not be catalogued yet.
- **Unknown catalogue coverage:** the ATNF table had nothing after 58600 for these targets, and Jodrell's coverage of individual pulsars is not published with the table.
- **The J0205 glitches and the rule lessons are post hoc.** The registered statements are the score, the purity verdict and the rate applied to earlier claims.

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132) · [doi:10.3847/1538-4357/acee67](https://doi.org/10.3847/1538-4357/acee67)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
- Liu et al. (2024). "Measuring glitch recoveries and braking indices with Bayesian model selection". *MNRAS* 532, 859. [arXiv:2406.09219](https://arxiv.org/abs/2406.09219) · [doi:10.1093/mnras/stae1499](https://doi.org/10.1093/mnras/stae1499)
- Livingstone et al. (2009). "X-ray and Radio Timing of the Pulsar in 3C 58". *ApJ* 706, 1163. [arXiv:0901.2119](https://arxiv.org/abs/0901.2119) · [doi:10.1088/0004-637x/706/2/1163](https://doi.org/10.1088/0004-637x/706/2/1163)
- Ye et al. (2026). "Discovery of Short-term γ-Ray Pulsed Radiation Variations Following a Glitch in PSR J0205+6449". *ApJL* 1003, L49. [arXiv:2605.25205](https://arxiv.org/abs/2605.25205) · [doi:10.3847/2041-8213/ae6b6b](https://doi.org/10.3847/2041-8213/ae6b6b)
