# B4 · Registered forecasts of Vela's next glitch from its post-2024 recovery

**Tier T, prospective** (registered before the outcome). **Status:** forecasts committed and open.
- **Registration:** `../prereg/B4-prospective-vela-recovery.md`, commit `3918d50`, made before any photon after MJD 60270 was downloaded.
- **Forecasts:** `B4-forecasts.json`, commit `c62eac3`, computed by `../analysis/b4_prospective.py`.
- **Scoring:** `../analysis/score_registered.py run` scores them automatically once the next Vela glitch is catalogued.

## Data
- **Photons:** LAT photons within 1° of Vela from MJD 60270 to 61372 (2026-11-28).
- **Coverage:** 78 fourteen-day windows: 11 before the 2024-04-29 glitch (MJD 60429.9) and 67 after, up to 931 d post-glitch. The pulse is detected in every window, with H ≥ 5880.
- **Pipeline:** the corrected one (`b1_systematics.py`): true position with proper motion, centroid epochs, duplicate photons removed.

## The forecasts
| Forecast | t₀ (d after the glitch) | Predicted epoch |
|---|---|---|
| **F_B1**, linear recovery from the first 400 d | 945 | MJD 61375 (**2026-12-01**) |
| **F_full**, linear recovery from all 931 d | 1203 | MJD 61633 (**2027-08-16**) |
| **F_cal**, 1.24 × F_B1, corrected by B1's historical lag | 1172 (range 1049–1853) | MJD 61602 (**2027-07-16**); range 2027-03-15 to 2029-05-27 |
| Baseline: geometric mean of earlier intervals | 847 | MJD 61277 (2026-08-25), **already passed** |
| Baseline: arithmetic mean | 1007.5 | MJD 61437 (2027-02-01) |
| Grover et al. (2026), Bayesian (registered in G2-P) | — | centre MJD 61377.7 (2026-12-03); 68% interval 61249–61506 |

The estimate grows with the fit window here too, as B2 found for the past intervals: t₀ = 821, 945, 1056, 1133, 1230, 1255 and 1219 d at D = 300–900.

## What the outcome will say
- **Two camps.** F_B1 and Grover et al. point to this winter, around 2026-12-01. F_full and F_cal point to mid-2027.
- **If Vela glitches this winter:** the raw early-recovery estimate and the Bayesian interval forecast win. B1's early bias would then not apply to this interval.
- **If it glitches around mid-2027:** the forecasts that allow for the slowing recovery win.
- **If it glitches well after 2027:** all recovery-based forecasts lose to a renewal reading. The registered statistical models give a median of 2028-12 (G2-P).

A single interval has no statistical power alone. It is the first genuinely prospective test of the recovery relation with the bias found in B1/B2 in view, and it adds a sixth interval to B1.

## Addendum: the current recovery state (2026-11-28, after registration, before the outcome)
Added after B2's post-hoc checks, so the method was chosen with the past intervals in view. It is not part of the registered set. Code: `../analysis/b4_addendum.py`. Numbers: `B4-addendum.json`. **Refereed the same day ("needs revision") and revised here.** The numbers committed in `8a8a0f3` and `dd669e9` stand as recorded, but the referee showed they are fragile, and the reading below replaces the first one.

**Where Vela's recovery stands.** Over the last 150 days of data (781–931 d, centred near 861 d), Vela's spin-down rate is 23% of the glitch step short of its pre-glitch value. The fitted model gives −19% at 931 d. Past intervals, measured the same way (local slope over the last 150 d before each next glitch):

| Interval | State at the next glitch (B2) | Same statistic at 931 d, if the interval lasted that long |
|---|---|---|
| 2010 | −1% | −18% (glitched 216 d later) |
| 2013 | −28% | −42% (glitched 247 d later) |
| 2016 | −2% | — |
| 2019 | −9% to −10% | — |
| 2021 | +25% | +20% (glitched 82 d later) |

- **How far this goes.** By the criterion that held in 2–3 of these 5 intervals (2 or 3 depending on the braking index; see B5), the glitch is not yet due.
- **It is a weak statement.** The difference from 2013 (−23% against −28%) is within the noise of this statistic. An independent version of it differed by up to 20 points. The pre-glitch reference drifts by 4–10% of the step over the fit window. With B5's secular correction for n ≈ 3, Vela now sits level with 2013.
- **The criterion fails often in the longer record.** Akbal et al. (2017) write that "the recovery is completed at about the time of arrival of the next glitch", but their own Table 1 (model-based t_g against t_obs) puts 9 of 15 intervals between 1969 and 2010 beyond 10%. Four of them are off by 344–712 d, which they attribute to persistent shifts.

**F_explin, the decelerating-recovery forecast: fragile.** The recorded value comes from an exponential-plus-linear fit to 100–931 d: 1147 d, MJD 61577, 2027-06-20.
- **It depends on the fit span.** Starting the fit at 150, 200 or 300 d gives 1099, 1073 and 1034 d. Ending it 28 or 56 d earlier gives 1227 and 1249 d, with the decay time jumping to the other edge of its grid.
- **Other estimators.** A cubic gives 1142 d. A constant ν̈ over the last 300 d gives 1067 d.
- **The honest range** is about 1034–1249 d: 2027-02-27 to 2027-09-30.
- **The block bootstrap's 2027-05-28 to 2027-08-14 is far too narrow.** It leaves out the model and span choice. Residual autocorrelation is 0.87 at lag 1 and stays positive to lag 6, longer than its 70-d blocks.
- **Grid edges.** Extending the decay-time grid upward to 10⁵ d moves the crossings by at most 5 d. At the lower edge, two past fits (2010 in the backtest, 2019) have decay times of 20–26 d. Since the fit starts at 100 d, those are effectively constant-ν̈ fits, so "exponential plus linear" stands for different models in different intervals.

**Backtest at the same data length (post hoc).** The same method, using at most 931 days of each past interval:
- **Longer intervals:** the three that lasted longer than 931 d give errors of 0.12 (2010), 0.73 (2013) and 0.49 (2021). Only 2010 beats the baseline, and its fit is effectively constant ν̈.
- **Shorter intervals:** 2016 and 2019 ended before 931 d, so their fits use the whole interval (errors 0.08 and 0.02) and are not forecasts.

**The within-10% calendar window: withdrawn as a test.** The committed window, 2027-03-02 to 2027-10-06, uses the fitted model's instantaneous ν̇. The past states it is compared with are local slopes over the last 150 d, so the two are defined differently.
- **Like-for-like window.** The local-slope definition on the same fit gives 2027-05-28 to 2028-01-01 instead.
- **It fails its own backtest.** At 931 d, the instantaneous window misses all three longer intervals, including the clean 2010 one: 914–1128 d against a glitch at 1147 d. The local-slope window catches 2010 only.
- **It moves with the fit span.** Starting the fit at 300 d opens the window in December 2026.
- **It carries little information.** Without any mini-glitch effect, the window would still be hit at about the clean-interval rate: 3 of 5 here, about 6 of 15 in Akbal et al.'s table. So a hit has a likelihood ratio of at most about 1.7.

Both windows stay in `B4-addendum.json` as weak calendar forecasts.

**The test that replaces it.** This is decided now, before the outcome:
1. After the next large glitch, extend the photon data to t_next − 7 d.
2. Measure the end state both ways: the B2 local slope over the last 150 d, and the full-interval exponential-plus-linear fit's ν̇ at t_next. Report each with and without B5's secular correction (n = 0 and n = 2.9).
3. The full-recovery criterion holds for this interval if both measures lie within ±10% of the step.

This tests the physical claim directly, and needs no calendar.

**How to run the follow-up** (code committed before the outcome). The photons used here were not kept: about 2.9 GB, re-downloadable.
1. **Score the forecasts** once the glitch is in the Jodrell Bank catalogue: `python3 -I analysis/score_registered.py run`.
2. **Download LAT photons** for MJD 60270 to the glitch, one query at a time. The server splits large queries into PH00, PH01 and so on:
   ```
   python3 -I analysis/lat_fetch.py --mjd 60270 <t_next> --out <empty folder>
   ```
3. **Measure the end state:**
   ```
   python3 -I analysis/b4_followup.py --query <folder> [<folder> ...] --next-glitch <t_next>
   ```
   This writes `B4-followup.json`. A dry run on the data held at registration (hypothetical t_next = 61367.9) reproduces the addendum: local-slope state −22.6%, fitted −18.7%.
4. **Leave the registered forecasts alone.** `b4_prospective.py` now refuses to overwrite `B4-forecasts.json`.

**Mini-glitches: the pattern is not supported by the longer record.** The first version noted that the two Fermi-era intervals breaking the full-recovery pattern (2013, 2021) are the two containing catalogued mini-glitches (MJD 56922, Δν/ν = 0.4×10⁻⁹; MJD 59479, 0.2×10⁻⁹). Chance alone gives this overlap about 1 time in 10. Four checks undo it:
- **The older record reverses it.** The catalogue lists three earlier small Vela glitches, in the 1971, 1991 and 1996 intervals. In Akbal et al.'s Table 1 those intervals sit at −8%, +4% and −11% (unrecovered fraction (t_g − t_obs)/t_g, a different metric), near full recovery. Of the twelve intervals without one, eight sit beyond 10%.
- **Such events are everywhere.** Espinoza et al. (2021) searched Mount Pleasant data from 1981 to 2005 and found "numerous events of all possible signatures … all of them small with |Δν|/ν < 10⁻⁹, which contribute to the Vela timing noise". Both post-2010 events are in that regime, so most intervals probably contain such events, and calling these two glitches is ambiguous. Grover et al. (2026) likewise caution that some reported small glitches may be timing noise, though "it is unlikely that all small glitches are timing noise, especially those accompanied by exponential recoveries".
- **B5 breaks it in sample.** With the secular correction, 2019 moves to −12% to −16%. The misses become 2013, 2019 and 2021, and the chance overlap rises to 3 in 10.
- **The 2014 event already has a reading.** Akbal et al.'s first version, posted about 6 h after the December 2016 glitch, anchors on the 2014 event as "the last observed glitch" and conditions its persistent-shift scenario on it (T04 entries AK17a/b). So the 2013 anomaly and the 2014 event were already linked through a persistent shift, not through a mini-glitch trigger.

**The step scan** (`../analysis/b4_stepscan.py`):
- **What it shows.** 14-day incoherent LAT frequencies cannot detect the catalogued 4.5 nHz step at MJD 56922: fitted −1.6 nHz, z = −0.3. The implied step error is about 6 nHz, and the practical threshold about 20 nHz (Δν/ν ≈ 2×10⁻⁹). Unmodelled structure or timing noise produces apparent steps of 7–20 nHz with |z| up to 5 in every interval.
- **What it lacks.** The calibration rests on one event, with no injection–recovery test, and the 2.2 nHz MJD 59479 step was not tested.
- **What would do better.** Checking completeness needs phase-coherent timing, from radio or from LAT times of arrival as in GU22. Below 10⁻⁹, even phase-coherent timing struggles to tell steps from red noise (Espinoza et al. 2021).

## Sources
- Espinoza et al. (2021). "Small glitches and other rotational irregularities of the Vela pulsar". *A&A* 647, A25. [arXiv:2007.02921](https://arxiv.org/abs/2007.02921)
- Gügercinoğlu et al. (2022). "Glitches in four gamma-ray pulsars and inferences on the neutron star structure". *MNRAS* 511, 425. [arXiv:2011.14788](https://arxiv.org/abs/2011.14788)
- Akbal et al. (2017). "Nonlinear interglitch dynamics, the braking index of the Vela pulsar and the time to the next glitch". *MNRAS* 469, 4183. [arXiv:1612.03805](https://arxiv.org/abs/1612.03805)
- Grover et al. (2026). "Post-glitch Recovery and the Neutron Star Structure: The Vela Pulsar". *PASA*. [arXiv:2506.02100](https://arxiv.org/abs/2506.02100)
