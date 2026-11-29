# B12 results · Frozen-rule glitch census of seven faint LAT pulsars since 2019: a new J1813−1246 glitch (2023), two likely J1907+0602 glitches found post hoc (2019 and 2026), and four pulsars not testable

**Tier T** (pre-registered). **Status:** run as registered; refereed 2026-11-29 ("needs revision") and revised here.
- **What the referee found:**
  - a second likely J1907 glitch in the rule's start-zone blind spot, which contradicted my first null limit;
  - wrong alias and coincidence numbers;
  - selective reporting of J1907's epoch pieces;
  - model-dependent Δν̇ values presented as if fixed.
- Everything beyond the registered detections and the B12-A1 outputs is post hoc and labelled.

**Provenance:**
- **Pre-registration:** `../prereg/B12-lat-glitch-census.md`, commit `2e3b10a` (17:29), before any photon of these pulsars was downloaded. Amendment B12-A1 (`44dd924`, 18:02) added output-only checks before any B12 output was read.
- **Code freeze:** `../analysis/b12_census.py` at `1a62281`, with the B10 rule frozen at `c9fa51f`.
- **Numbers:**
  - `B12-<pulsar>.json` (registered);
  - `B12-supplement-<pulsar>.json` (B12-A1);
  - `B12-posthoc-J1813-1246.json` (post hoc);
  - scripts `../analysis/b12_posthoc.py`, `b12_start_zone.py`, `b12_j1907_endzone.py`, `b12_j1907_tail.py`, `b12_end_control.py`, `b12_smooth.py`, `b12_geometry.py` (post hoc).
- **Data:** MJD 58600–61372 (late April 2019 to 28 November 2026), 49 windows of 56 d per pulsar, photons within 2°.

## Answer
**Registered result:** three of the seven pulsars pass the self-test and are searched. One glitch is found.
- **J1813−1246:** one glitch inside MJD 60168–60392 (August 2023 to March 2024), with Δν = 23.3–23.9 µHz and **Δν/ν = 1.12–1.15×10⁻⁶**.
  - It is in neither the Jodrell Bank nor the ATNF table.
  - It is J1813's third known glitch: the 3PC timing model also has one at MJD 58100 (December 2017).
- **J1809−2332 and J1907+0602:** no glitch event.
- **Not testable:** J0633+0632, J1413−6205, J1732−3131 and J1838−0537 fail the strength-matched self-test.

**Two likely J1907+0602 glitches** (post hoc; not registered detections), both in places where the frozen rule is blind:
- **September 2019** (MJD ≈ 58740–58754): Δν ≈ +31 µHz, **Δν/ν ≈ 3.3×10⁻⁶**. It sits in the start zone, before the rule's anchor.
- **September 2026** (MJD ≈ 61281–61309): Δν ≈ +26.4 µHz, **Δν/ν ≈ 2.8×10⁻⁶**. It sits in the end zone, with one complete registered window after it.

| Pulsar | Photons | Median H | Injected steps (µHz) | Self-test (of 5) | Verdict | Tracking and events |
|---|---|---|---|---|---|---|
| J0633+0632 | 90 536 | 35.9 | 4.2, 2.5 | 1 | not testable (self-test failed) | — |
| J1413−6205 | 503 038 | 32.0 | 11.4, 6.8 | 3 | not testable (self-test failed) | — |
| J1732−3131 | 402 386 | 32.1 | 6.4, 3.8 | 1 | not testable (self-test failed) | — |
| J1809−2332 | 337 120 | 211.5 | 8.5, 5.1 | 5 | searched | 49 of 49 windows in one chain, all on their global peak; no event |
| J1813−1246 | 276 274 | 39.4 | 26.0, 15.6 | 5 | searched | 34 of 49 in chains of 22 and 12, 14 of them off their global peak, none before 58740; `glitch_in_gap` 60168–60392, step 23.31 µHz (step_min 10.4) |
| J1838−0537 | 442 107 | 30.1 | 8.6, 5.1 | 2 | not testable (self-test failed) | — |
| J1907+0602 | 414 948 | 123.1 | 11.7, 7.0 | 5 | searched | 46 of 49 in one chain (58740–61260), 3 off their global peak; no event |

**The self-test outcome depends on step size in Hz, not just on H.**
- The injected steps are 2.5 and 1.5 × step_min, with step_min = 5×10⁻⁷ F0, so they scale with F0. The tolerance and confirmation band do not.
- The synthetic strengths overlap. J1813's seeds have median H 32.0–42.5 and pass 5 of 5. J1838's (34.8–40.1) fail 3 of 5, and J0633's (34.5–42.1) fail 4 of 5.
- J1813 passes because its injected steps (26 and 16 µHz) are large against the 3 µHz tolerance.
- No pulsar is below the "too faint" cut of H 30. Failures are false glitches (1–3 per seed) or missed injections.

**A caveat on J1813's self-test.** It uses uniform exposure (a B10 limit), so it cannot model off-peak tracking driven by sidelobes. That tracking is common in J1813: at 60196 the global peak is H 44 at −87.6 µHz, and the tracked peak is H 34.

**Grid edges:** none of the tracked windows of the searched pulsars is flagged at a ν or ν̇ grid edge.

## B12-A1 outputs (registered as output only)
- **Anchor alias check.** Every anchor passes: worst alias ratios 0.25 (J1809), 0.68 and 0.48 (J1813), and 0.33 (J1907).
  - These are lower bounds. The check samples ±0.3 µHz around k × 43.6 µHz, while the sidelobes sit near ±87.6 and ±175.3 µHz.
  - The referee's recomputation with ±1.5 µHz gives 0.47, 0.68/0.66 and 0.58. No flag changes.
- **Anchor persistence.** J1809's and J1907's anchors persist.
  - Both J1813 anchors (58796 and 60364) fail: the next window's global peak is not within tol of the anchor's extrapolation.
  - **By the amendment, both J1813 chains are flagged.** The primary result is unchanged.
  - Post hoc, both chains are supported by stacked spectra over all their windows, tracked or not (below). The next windows' global peaks are noise or sidelobes: 58852 is tracked off its global peak, and 60420 is not tracked.
- **End zone.**
  - J1809 and J1813 are tracked to the last window (61316), so they have no end-zone windows.
  - **J1907 has one end-zone window, 61316:** its global peak lies +26.53 µHz from the final chain's extrapolation, at H 73.5.
  - One window is not a candidate, so the registered B12-A1 output has **no end-zone candidate**.
  - The code also requires H ≥ 30 for a candidate window, which the amendment text does not state (see Deviations).

## Post hoc: J1813−1246
**The step is real and is not an alias.**
- **Stacked offset spectrum** (`b12_posthoc.py`). Each window's coarse Z², maximised over the ν̇ grid, is summed along tracks offset by Δ from the pre-gap chain's linear extrapolation.
  - **Scanned:** Δ over ±200 µHz in 0.1 µHz steps, with drift slopes of ±8 µHz per 1000 d (about 68 000 tracks).
  - **All 18 post-gap windows:** S = 465 at Δ = +23.6 µHz, against a background median of 211 and a maximum of 272.
  - **No signal at the old frequency:** S(0) = 207.
- **Independent of the rule's choice of windows.** The 6 post-gap windows the rule did not track also peak at +23.6 µHz on their own: S = 129.5, against a background median of 77 and a maximum of 112. Their S(0) is 83.
- **Orbital sidelobes.** The strongest structure off the peak lies at −87.6 and +87.6 µHz (S 389 and 339, each the maximum within ±3 µHz).
  - They are symmetric about +23.6 µHz and weaker than it, as sidelobes of a real peak at +23.6 should be.
  - At ±43.8 µHz the sums are 230–238, and at ±175 µHz 257–262.
  - My first version said the aliases sat "at background (206–277)". That was wrong: it sampled exactly ±87.2 µHz and missed the sidelobes.
- **Daily aliases.** The step is 0.45 µHz from 2 cycles per day (23.15 µHz), so a daily alias of an unchanged signal is the trap to rule out.
  - Such an alias would require the true signal at Δ = 0 or at +46.75 µHz. S(0) = 207, S(+0.45) = 196 and S(+46.75) = 190 (referee) are all background.
- **The pre-gap chain** (all 29 pre-gap windows against its own fit): S = 853 at −0.1 µHz, against a background maximum of 428 and sidelobes up to 620. That supports the flagged 58796 anchor.
- **Start zone.** The two windows before the first chain (58628 and 58684) are weakly consistent with the back-extrapolated track: H 25 and 21 on it.
  - Their two-window stack has its two highest points at the track (S 45.5) and at its +87.5 µHz orbital sidelobe (47.3).
  - So there is no sign of a step before 58740, but the evidence is weak.
- **Size, and the model behind it.**
  - The registered step is 23.31 µHz.
  - Linear fits on each side give 23.9 µHz at mid-gap.
  - A joint fit with a common ν̈ (+1.29 ± 0.18 ×10⁻²² Hz s⁻²; both chains are curved) gives 23.81 ± 0.05 µHz, with rms 0.053 µHz.
  - **Δν̇/ν̇ is model-dependent:** 0.7×10⁻³ from separate straight lines, 2.7×10⁻³ (Δν̇ = −2.1 ± 0.2 ×10⁻¹⁴ Hz s⁻¹) from the joint fit.
- **Epoch.**
  - Window 60196 (60168–60224) favours the old frequency (H 34 against 15).
  - Window 60252 (60224–60280) favours the new one (H 29 against 15).
  - **The glitch most likely fell near MJD 60200–60250** (mid-September to early November 2023). The registered range stays 60168–60392.
- **History.**
  - The ATNF table has one J1813 glitch, at MJD 55094 (September 2009): Δν/ν = 1.166×10⁻⁶, Δν̇/ν̇ = 6.4×10⁻³ (Ray et al. 2011). The Jodrell Bank table has none.
  - **The 3PC timing model** (Smith et al. 2023; `J1813-1246_LAT.par`, ending at MJD 58651.7) adds a second one at **MJD 58100.3** (December 2017): GLF0 = 2.067×10⁻⁵ Hz, so Δν/ν = 9.9×10⁻⁷, with GLF1 = −3.9×10⁻¹⁴ Hz s⁻¹.
  - **So the 2023 glitch is the third of three similar ones** (1.15, 0.99 and 1.12–1.15×10⁻⁶), separated by 3006 d and about 2100–2150 d.
  - Between 58651.7 (where 3PC ends) and 58740, the coverage here is weak (see Start zone).

## Post hoc: J1907+0602 in September 2019 (start zone)
- **The first three windows sit about 31 µHz below the back-extrapolated post-2019 track.** The track is a linear fit to 58796–59300, rms 0.03 µHz.

| Window | H at −31 µHz | H on the track | Note |
|---|---|---|---|
| 58628 | 73.3 (global peak, −31.3) | 14.5 | |
| 58684 | 104.6 (−31.1) | 19.4 | global peak elsewhere, at H 32 |
| 58740 | 55.8 (global peak, −30.7) | 35.8 (+1.34) | the rule's first tracked window straddles the glitch |

- The stack of the two windows before 58740 peaks at −31.4 µHz (S 82.5), against S(0) 21.2 and 53.4 elsewhere.
- **14-d pieces** (`b12_j1907_endzone.py --pieces 58600 58824 --offset -31.1`; coarse Z² at −31.1 µHz against the track):
  - 58614–58740 is mostly at −31.1 (13.0–40.7 against 3.0–17.1);
  - 58726–58740: 30.0 against 3.7;
  - 58740–58754: 12.3 against 6.6 (weak, mixed);
  - 58754–58768: 3.8 against 49.1, and every piece after that is on the track.
- **Size and date:** epoch ≈ MJD 58740–58754 (14–28 September 2019; bounded by clean pieces, 58733–58761). Δν ≈ +31 µHz, Δν/ν ≈ 3.3×10⁻⁶.
- **Not catalogued:**
  - It is in neither the Jodrell Bank nor the ATNF table.
  - The 3PC timing model of J1907 ends at MJD 58488 (January 2019) and has only the 55422 glitch.
- **Why the frozen rule misses it: a start-zone blind spot.**
  - The anchor is the highest-H window near the start (58796, after the glitch). Back-tracking only accepts peaks within tol of the extrapolation, so the earlier windows are left untracked with no event.
  - Neither B12-A1 (end zone and anchor checks) nor the self-test covers this. The self-test injects at +500 and +1100 d.
  - The same blind spot applies to B10 and B11.
- **My first version claimed "no step above about 0.5 µHz before the September 2026 event".** That was wrong, and the number came from a scratch fit that my committed script did not reproduce. The corrected limit is in the null-results section.

## Post hoc: J1907+0602 in September 2026 (end zone)
- **Registered-grid windows:**
  - 61232–61288 is at the old frequency (H 69.2 at the extrapolation; 21.6 in the +26.5 µHz band);
  - 61288–61344 is at +26.53 µHz (H 73.5; 24.4 at the old frequency).
- **Windows outside the registered grid:**
  - the 28-d tail 61344–61372 gives H 42.5 at +26.28 µHz and 14.6 at the old frequency;
  - a 72-d window, 61300–61372, gives H 108.4 at +26.41 µHz and 19.2 at the old frequency.
- **All 14-d pieces** (`b12_j1907_endzone.py --pieces 61204 61372 --offset 26.4`), coarse Z² on the track / at +26.4 / at the −26.4 control:

| Piece | Track | +26.4 | −26.4 control |
|---|---|---|---|
| 61204–61218 | 11.6 | 11.3 | 7.2 |
| 61218–61232 | 19.0 | 20.5 | 11.8 |
| 61232–61246 | 25.4 | 4.3 | 6.2 |
| 61246–61260 | 13.5 | 11.6 | 3.4 |
| 61260–61274 | 9.5 | 11.9 | 7.7 |
| 61274–61288 | 25.3 | 3.6 | 2.9 |
| 61288–61302 | 15.9 | 20.9 | 2.3 |
| 61302–61316 | 6.8 | 34.1 | 3.3 |
| 61316–61330 | 6.9 | 25.5 | 6.9 |
| 61330–61344 | 4.9 | 16.5 | 7.2 |
| 61344–61358 | 7.0 | 16.0 | 4.9 |
| 61358–61372 | 6.1 | 17.7 | 4.7 |

- **Reading the table:**
  - Short pieces are noisy. 61218–61232 and 61260–61274 show both frequencies near 10–20, as large as the "mixed" 61288–61302.
  - The epoch is therefore bounded by the clean pieces 61274–61288 (old) and 61302–61316 (new): **MJD ≈ 61281–61309** (29 August to 26 September 2026).
  - From 61302 on, every piece favours the new frequency.
- **Size:** Δν ≈ +26.4 µHz, Δν/ν ≈ 2.8×10⁻⁶.
- **History:** the Jodrell Bank table lists J1907 glitches at MJD 55422 (4.66×10⁻⁶) and 55866 (1.5×10⁻⁹); 3PC has only 55422. If both are confirmed, the 2019 and 2026 events would be J1907's second- and third-largest known glitches.
- **When it will be settled:**
  - The registered window 61344–61400 completes after MJD 61400 (26 December 2026). With 61316 it gives a B12-A1 end-zone candidate.
  - A registered `glitch` from the frozen rule needs two confirmation windows after 61316, so data to about MJD 61456 (20 February 2027).
  - The same holds for J1709 (B11, same window grid).

## Post hoc: a common systematic?
**The concern.** Three likely glitches now sit in the last 200 days of data, all of Δν/ν ≈ 3×10⁻⁶ and positive:
- J1023−5746 at about 61203 (B8, 2.9×10⁻⁶);
- J1709−4429 at 61246–61260 (B11, 3.05×10⁻⁶);
- J1907+0602 at 61281–61309 (here, 2.8×10⁻⁶).

**A Doppler error is ruled out.** Such an error (a velocity error projected on the line of sight) would shift these pulsars by direction-dependent amounts.
- **The control pulsar, J1809−2332,** shares the spacecraft files and code. Its windows 61204, 61260 and 61316 sit −0.004, −0.011 and −0.013 µHz from its track (`b12_end_control.py`), at H 168–380. That is |Δν/ν| < 2×10⁻⁹.
- **Its line of sight** is n̂₁₈₀₉ = 0.645 n̂₁₇₀₉ + 0.490 n̂₁₉₀₇ + 0.003 n̂⊥ (`b12_geometry.py`).
  - A velocity error giving +3.05 and +2.8×10⁻⁶ at J1709 and J1907 would give about +3.3×10⁻⁶ at J1809.
  - Cancelling that would need |δv| ≈ 330 km/s along n̂⊥, which would shift J1813 (0.075 along n̂⊥) by about −8×10⁻⁵.
- **J1813−1246** is tracked to 61316 with rms 0.05 µHz in its post-gap chain (|Δν/ν| < 10⁻⁸).

**A clock-rate error is ruled out.** It would shift every pulsar by the same Δν/ν. J1809 excludes that at 2×10⁻⁹, and the three sizes (2.8, 2.9, 3.05×10⁻⁶) are not equal.

**Other checks:**
- **Different onsets:** each split-window fold shows an abrupt change at a different time: J1023 in 61175–61231, J1709 in 61246–61260, J1907 in 61281–61309.
- **No data-file boundary:** the last spacecraft file and Earth-ephemeris tables run from MJD 60447 or later to 61375, with no boundary near these dates. The referee checked that the J1709 (B11) spacecraft positions over 61150–61372 match the B12 file, and that the file has no gap longer than 0.8 d after 60661.

**How improbable is the cluster?**
- **Estimate.** Treat each pulsar's glitches of Δν/ν ≥ 2×10⁻⁶ as Poisson at its catalogue rate:
  - J1023 about 0.55 per year (one per ~660 d);
  - J1709 about 0.19 per year;
  - J1907 about 0.16 per year (3 in 18 yr, counting the two found here).
- **Result.** The chance that all three glitch in a given 200-d span is 0.26 × 0.10 × 0.08 ≈ 0.2%.
- **The span was chosen after seeing the events.** About 14 disjoint 200-d spans fit in the data, so the chance that *some* span holds such a triple is about 3%.
- **Correction:** my first version pooled the rates (λ ≈ 0.46, P ≈ 1%, "about 15%"). That allowed one pulsar to glitch 2–3 times in 200 d, which J1023's 475–1080 d intervals exclude.

**Reading.** A pipeline artefact is excluded at the levels above. A 3% coincidence is unusual but not compelling, and nothing here argues for a physical link. Confirming windows will settle the individual events:
- the B8 rerun after MJD 61400;
- J1709 and J1907 as above.

## Post hoc: limits for the null results
- **J1809−2332:**
  - All 49 windows fit a cubic in time with rms 0.019 µHz. The largest residual is 0.091 µHz, at the first window (H 49).
  - A step of 0.2 µHz at any epoch would leave a jump of at least 0.18 µHz between adjacent residuals; the largest seen is 0.12 µHz, at the first window.
  - **No step above about 0.2 µHz (Δν/ν ≈ 3×10⁻⁸) in 2019–2026.**
- **J1907+0602:**
  - The 45 tracked windows in MJD 58768–61288 fit a cubic with rms 0.024 µHz (maximum 0.057; largest adjacent jump 0.053 µHz).
  - **No step above about 0.2 µHz (Δν/ν ≈ 2×10⁻⁸) between the two likely glitches.**
- **Caveat for both:** a glitch component that recovers within one window (≲ 56 d) is not constrained.

## Not reported, as far as checked
- **Catalogues:** none of the three events (J1813 2023, J1907 2019, J1907 2026) is in the Jodrell Bank table (copy of 2026-11-28) or the ATNF glitch table (query of 2026-11-29).
- **3PC timing models** (FSSC `3PC_TimingModels_20230725.tgz`) end before all three: J1813 at 58651.7, J1907 at 58488.
- **Name search** (arXiv, OpenAlex, INSPIRE; "PSR J1813-1246", "PSR J1907+0602", "PSR J1809-2332", "gamma-ray pulsar glitches"): no glitch report after 2019.
  - Cozzolongo et al. (2025) study gamma-ray variability around LAT pulsar glitches; their sample contains none of these pulsars.
- **J1813−1246 is radio-quiet:** the GBT searches compiled by Ray et al. (2011) give upper limits of 28–42 µJy. Its glitches can only be timed in gamma or X-rays.
- **Not checked:** ATels and the LAT collaboration's unpublished timing.

## Deviations
- **The pre-amendment `b10_rule` file.** J0633, J1413, J1732 and J1809 ran on it; their runs started before `efff552`.
  - Their registered JSONs lack the output-only `chains`, `chain_rows` and `anchors` fields.
  - The B12-A1 supplement supplies `chains` for the searched one (J1809), and `b12_smooth.py` rebuilds its rows from the stored windows.
  - The detection logic is identical; the referee checked `git diff c9fa51f efff552`.
- **End-zone candidate rule.** The B12-A1 code requires H ≥ 30 for each window, which the amendment text does not state. It makes no difference here, since J1907 has only one end-zone window.
- **The post-hoc checks use windows outside the registered grid** (the 28-d tail, the 72-d window and the 14-d pieces). They are evidence, not detections.
- **Corrected after the referee:** the alias statement, the coincidence estimate, the J1907 limit and epoch, and the settlement dates.

## Sources
- Ray et al. (2011). "Precise Gamma-Ray Timing and Radio Observations of 17 Fermi Gamma-Ray Pulsars". *ApJS* 194, 17. [arXiv:1011.2468](https://arxiv.org/abs/1011.2468) · [doi:10.1088/0067-0049/194/2/17](https://doi.org/10.1088/0067-0049/194/2/17)
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132) · [doi:10.3847/1538-4357/acee67](https://doi.org/10.3847/1538-4357/acee67)
- Cozzolongo et al. (2025). "Search for gamma-ray variability around Fermi-LAT pulsar glitches". *A&A* 702, A60. [arXiv:2601.03939](https://arxiv.org/abs/2601.03939) · [doi:10.1051/0004-6361/202555331](https://doi.org/10.1051/0004-6361/202555331)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
