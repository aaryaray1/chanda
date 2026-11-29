# B12 results · Frozen-rule glitch census of seven faint LAT pulsars since 2019: one new glitch in J1813−1246 (2023), a likely one in J1907+0602 (September 2026), and four pulsars too weak to test

**Tier T** (pre-registered). **Status:** run as registered; not yet refereed. Everything beyond the registered detections and the B12-A1 outputs is post hoc and labelled.
- **Pre-registration:** `../prereg/B12-lat-glitch-census.md`, commit `2e3b10a` (17:29), before any photon of these pulsars was downloaded. Amendment B12-A1 (`44dd924`, 18:02) added output-only checks before any B12 output was read.
- **Code freeze:** `../analysis/b12_census.py` at `1a62281`, with the B10 rule frozen at `c9fa51f`.
- **Numbers:** `B12-<pulsar>.json` (registered), `B12-supplement-<pulsar>.json` (B12-A1), `B12-posthoc-J1813-1246.json` (post hoc).
- **Data:** MJD 58600–61372 (late April 2019 to 28 November 2026), 49 windows of 56 d per pulsar, photons within 2°.

## Answer
**Registered result:** three of the seven pulsars pass the self-test and are searched. One glitch is found.
- **J1813−1246:** one glitch inside MJD 60168–60392 (August 2023 to March 2024). Δν = 23.3 µHz, **Δν/ν = 1.12×10⁻⁶**. It is in neither the Jodrell Bank nor the ATNF table.
- **J1809−2332 and J1907+0602:** no glitch event.
- **The other four** fail the strength-matched self-test and are *not testable*: J0633+0632, J1413−6205, J1732−3131, J1838−0537.

**Likely second glitch** (post hoc; not a registered detection): **J1907+0602 in September 2026** (MJD ≈ 61288–61302).
- Δν ≈ 26.4 µHz, **Δν/ν ≈ 2.8×10⁻⁶**.
- It sits in the rule's end zone, and only one complete window falls after it.

| Pulsar | Photons | Median H | Self-test (of 5) | Verdict | Events |
|---|---|---|---|---|---|
| J0633+0632 | 90 536 | 35.9 | 1 | not testable | — |
| J1413−6205 | 503 038 | 32.0 | 3 | not testable | — |
| J1732−3131 | 402 386 | 32.1 | 1 | not testable | — |
| J1809−2332 | 337 120 | 211.5 | 5 | searched | none; 49 of 49 windows tracked in one chain |
| J1813−1246 | 276 274 | 39.4 | 5 | searched | `glitch_in_gap`, 60168–60392, step 23.31 µHz (step_min 10.4) |
| J1838−0537 | 442 107 | 30.1 | 2 | not testable | — |
| J1907+0602 | 414 948 | 123.1 | 5 | searched | none; 46 of 49 tracked in one chain, to 61260 |

- **Where the self-test stops working:** pulsars with median H 30–36 fail it, and J1813 at 39 passes 5 of 5. No pulsar is below the "too faint" cut of H 30.
- **What a failure looks like:** false glitches (1–3 per seed) or missed injections. That is the noise-band behaviour B8 found for H near 30.

## B12-A1 outputs (registered as output only)
- **Anchor alias check.** Every anchor passes: worst alias ratios are 0.25 (J1809), 0.68 and 0.48 (J1813), and 0.33 (J1907).
- **Anchor persistence.** J1809's and J1907's anchors persist.
  - Both J1813 anchors (58796 and 60364) fail: the next window's global peak is not within tol of the anchor's extrapolation.
  - **By the amendment, both J1813 chains are flagged.** The primary result is unchanged.
  - The post-hoc test below shows the flag is an artefact of J1813's faintness: the next windows' global peaks are noise (58852 is tracked off its global peak, and 60420 is not tracked).
- **End zone.**
  - J1809 and J1813 are tracked to the last window (61316), so they have no end-zone windows.
  - **J1907 has one end-zone window, 61316:** its global peak lies +26.53 µHz from the final chain's extrapolation, at H 73.5.
  - One window is not a candidate; the amendment needs two. So the registered B12-A1 output has **no end-zone candidate**.

## Post hoc: J1813−1246
**The step is real and is not an alias.**
- **Stacked offset spectrum.** I summed each window's coarse Z² along tracks offset by Δ from the pre-gap chain's linear extrapolation.
  - **Scanned:** Δ over ±200 µHz in 0.1 µHz steps, with drift slopes of ±8 µHz per 1000 d. That is about 68 000 tracks.
  - **Windows:** all 18 post-gap windows, tracked or not.
  - **Result:** the sum peaks at **Δ = +23.6 µHz, S = 465**, against a background median of 211 (σ 11, maximum 272). That is 23σ.
  - **At Δ = 0 (no glitch), S = 207,** which is background: no signal is left at the old frequency.
  - **Aliases of the peak** (±43.6 and ±87.2 µHz) are at background (206–277).
- **Fits on each side.**
  - Linear fits to the 22 pre-gap and 12 post-gap tracked windows have rms 0.10 and 0.05 µHz.
  - The step at mid-gap is 23.9 µHz. Spin-down changes by Δν̇ = (−5.3 ± 0.9)×10⁻¹⁵ Hz s⁻¹, so **Δν̇/ν̇ ≈ 7×10⁻⁴** averaged over about 1000 d.
- **Epoch.**
  - Window 60196 (60168–60224) favours the old frequency (H 34 against 15).
  - Window 60252 (60224–60280) favours the new one (H 29 against 15).
  - **The glitch most likely fell near MJD 60200–60250** (mid-September to early November 2023). The registered range stays 60168–60392.
- **History.**
  - J1813's only catalogued glitch is MJD 55094 (September 2009), with Δν/ν = 1.166×10⁻⁶ and Δν̇/ν̇ = 6.4×10⁻³ (Ray et al. 2011, the ATNF entry).
  - **The 2023 glitch is almost the same size.** These data begin in 2019, so the 2009–2019 interval may hold glitches not seen here, and no glitch interval is claimed.

## Post hoc: J1907+0602
**Evidence, all from data after the registered rule's last tracked window:**
- **Window 61232–61288** is at the old frequency (H 69.2 at the extrapolation; 21.6 in the +26.5 µHz band).
- **Window 61288–61344** is at +26.53 µHz (H 73.5; only 24.4 at the old frequency).
- **Extra windows outside the registered grid:**
  - the 28-d tail 61344–61372 gives H 42.5 at +26.28 µHz and 14.6 at the old frequency;
  - a 72-d window, 61300–61372, gives H 108.4 at +26.41 µHz and 19.2 at the old frequency.
- **14-d pieces** (`../analysis/b12_j1907_endzone.py`), coarse Z² at the old frequency against the new one:
  - 61274–61288: 25.3 against 3.1;
  - 61288–61302: 15.9 against 20.9 (mixed);
  - 61302–61372: 4.9–7.0 against 16.0–34.1 in every piece.
  - A control frequency at −26.4 µHz stays at 2–8 throughout.
- **Size and date:** epoch ≈ MJD 61288–61302 (5–19 September 2026); Δν ≈ 26.4 µHz, Δν/ν ≈ 2.8×10⁻⁶.
- **History:** J1907's catalogued glitches are MJD 55422 (Δν/ν = 4.66×10⁻⁶) and 55866 (1.5×10⁻⁹) in the Jodrell Bank table. If confirmed, this would be its second-largest known glitch.
- **When it will be settled:** the next complete registered window (61344–61400), after MJD 61400 (late December 2026).

## Post hoc: a common systematic?
**The concern.** Three likely glitches now sit in the last 200 days of data, all of Δν/ν ≈ 3×10⁻⁶ and positive:
- J1023−5746 at about 61203 (B8, 2.9×10⁻⁶);
- J1709−4429 at about 61250 (B11, 3.05×10⁻⁶);
- J1907+0602 at about 61295 (here, 2.8×10⁻⁶).

A barycentring or spacecraft-file error would give a common fractional frequency offset, so this needs checking.

**Against it:**
- **The control pulsar.** J1809−2332 shares the spacecraft files and the code, and sits on the sky almost exactly between J1709 and J1907.
  - Its windows 61204, 61260 and 61316 lie −0.004, −0.011 and −0.013 µHz from its track, at H 168–380. That is |Δν/ν| < 2×10⁻⁹.
  - A Doppler-type error (a velocity error projected on the line of sight) is linear in direction. It cannot be +3×10⁻⁶ at both J1709 and J1907 and under 2×10⁻⁹ between them.
- **J1813−1246** is tracked to 61316 with rms 0.05 µHz in its post-gap chain (|Δν/ν| < 10⁻⁸).
- **The onsets differ:** J1023 changes in 61175–61231, J1709 in 61246–61260, and J1907 in 61288–61302. Each split-window fold shows an abrupt change, at a different time.
- **No file boundary nearby:** the last spacecraft file and Earth-ephemeris tables run from MJD 60447 or later to 61375, with no boundary near these dates.
- **No clock-rate error:** a clock-rate error shifts every pulsar by the same Δν/ν, and J1809 excludes it at 2×10⁻⁹.

**So a pipeline artefact is unlikely, but the cluster is still improbable.**
- **The rate estimate.** The six pulsars searched in B8–B12 give a combined rate of glitches with Δν/ν ≥ 2×10⁻⁶ of about 0.8 per year: about 0.5 (J1023), 0.2 (J1709) and 0.1 (J1907). Over the last 200 d that is λ ≈ 0.46, and **P(≥3) ≈ 1%.**
- **The window was chosen after seeing the events.** About 14 disjoint 200-d spans fit in the data, so the chance that *some* span holds three is closer to 15%.
- **One of the three was due anyway.** J1023's 2026 glitch is roughly on time for its quasi-periodic glitching: 868 d after the last, against 784 d before.
- **Confirming windows will settle it.** These are the B8 rerun after MJD 61400, J1709 after about 61430, and J1907 after 61400.

## Post hoc: limits for the null results
- **J1809−2332:** all 49 windows fit a cubic in time with rms 0.02 µHz (maximum 0.11). **No step above about 0.2 µHz (Δν/ν ≈ 3×10⁻⁸) in 2019–2026.**
- **J1907+0602:** windows 58797–61260 fit a cubic with rms under 0.2 µHz, apart from the first window (58740, +0.9 µHz, tracked off its global peak). **No step above about 0.5 µHz (Δν/ν ≈ 5×10⁻⁸) before the September 2026 event.**

## Not reported, as far as checked
- **Catalogues:** neither event is in the Jodrell Bank table (copy of 2026-11-28) or the ATNF glitch table (query of 2026-11-29).
- **Name search** (arXiv, OpenAlex, INSPIRE; "PSR J1813-1246", "PSR J1907+0602", "PSR J1809-2332", "gamma-ray pulsar glitches"): no glitch report after 2019.
  - Cozzolongo et al. (2025) study gamma-ray variability around LAT pulsar glitches; their sample contains none of these pulsars.
- **J1813−1246 is radio-quiet,** so its glitches can only be timed in gamma or X-rays.
- **Not checked:** ATels, the LAT collaboration's unpublished timing, and the 3PC timing solutions.

## Deviations
- **J1809's run started before B12-A1's output-only fields existed** (it imported `b10_rule` before `efff552`). Its registered JSON therefore has no `chains` or `chain_rows`; the B12-A1 supplement supplies them.
  - The detection logic is identical: the amendment changed outputs only. The J1813, J1838 and J1907 runs imported the amended file.
- **The post-hoc checks use windows outside the registered grid** (the 28-d tail, the 72-d window and the 14-d pieces). They are evidence, not detections.

## Sources
- Ray et al. (2011). "Precise Gamma-Ray Timing and Radio Observations of 17 Fermi Gamma-Ray Pulsars". *ApJS* 194, 17. [arXiv:1011.2468](https://arxiv.org/abs/1011.2468) · [doi:10.1088/0067-0049/194/2/17](https://doi.org/10.1088/0067-0049/194/2/17)
- Cozzolongo et al. (2025). "Search for gamma-ray variability around Fermi-LAT pulsar glitches". *A&A* 702, A60. [arXiv:2601.03939](https://arxiv.org/abs/2601.03939) · [doi:10.1051/0004-6361/202555331](https://doi.org/10.1051/0004-6361/202555331)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
