# S2 · Cosmic-ray dose for crewed Mars missions, 2026–2043, by launch window and transit time (model study, revision 2)

**Status:**
- **A model study, not a registered test.** No outcome is being forecast.
- **Code:** `../analysis/s_trajectories.py` (windows) and `../analysis/s2_mission_dose.py` (dose, revision 2).
- **Outputs:** `S-mars-windows.json` and `S2-mission-dose.json`.
- **History:**
  - First version 18 December 2026 (`2774002`).
  - Refereed 18 December, verdict "major revision".
  - This revision is dated 19 December 2026 (code `ea287ef`). The referee's points and what changed are listed at the end.

## Headline
- **On GCR dose alone, 2035 is the best window.** Among windows where a conjunction-class mission (about 900 days) can fly 150–180-day legs for ≤ 7.2 km/s, 2035 gives the lowest galactic-cosmic-ray (GCR) dose. The 2035 window falls near the maximum of solar cycle 26, and it is one of the two windows (with 2033) where fast legs are cheap.
- **Dose for 150-day legs in 2035 (7.1 km/s):**
  - **About 680 mSv** with Curiosity-like shielding (central value). The 5–95% range is 490–830 mSv, covering three solar-cycle analogues and the uncertainties in the dose model.
  - **About 520 mSv** (370–650) with 20 g/cm² of extra polyethylene.
- **This is not a demonstration of compliance with NASA's 600 mSv career limit.** The numbers are GCR-only point dose equivalent, which differs from NASA effective dose by about ±30%, and solar particle events (SPEs) are excluded in a solar-maximum window.
- **2033 is a close second** (150-day legs: about 710 mSv at 6.9 km/s).
- **The worst windows are 2029, 2031, 2039 and 2041.** The cosmic-ray peak expected around 2031 makes 2031 bad at every transit cap: 970 mSv for 180-day legs. With long transits (cap 400 days), 2028/29, 2039 and 2041 are worse still (1,250–1,410 mSv).
- **Fast returns are harder than the Δv suggests.** In the poor windows a 150-day return arrives at Earth at 15–16 km/s. The fastest entry flown is 12.9 km/s (Stardust). In 2035 the return enters at 12.7 km/s for 150-day legs and 11.9 km/s for 180-day legs.

## Relation to published work
- **Already published:** that missions near solar maximum receive much less GCR dose, and that ~600 mSv needs solar-maximum timing or faster transfers.
  - Zhang et al. (2026) find 30–55% less GCR effective dose at solar maximum. They used three transfer trajectories under about 60 years of historical modulation, with TGO and CRaTER dose models.
  - Kingdon (2025) argues that window-specific 90–104-day transits are within NASA limits and 180-day transits are not.
  - Dobynde et al. (2021) recommend launching near solar maximum with missions under about 4 years.
- **What this study adds:**
  - an ephemeris-exact, window-by-window Δv–transit-time trade for 2026–2043;
  - combined with forward solar-cycle analogues (not historical replays), with entry speeds and propagated model uncertainty.
- **The result:** the cheap-fast-transit windows (2033–2035) and the cycle-26 low in GCR coincide in 2035. Our conclusions agree with Zhang et al. (2026).
- **Overlap unconfirmed:** we could read only the abstracts of Zhang et al. and Kingdon, so how closely they cover the same window-by-window question is not established.

## Method (revision 2)
1. **Trajectories** (`s_trajectories.py`):
   - Lambert arcs, solved by the universal-variable method, on JPL Horizons heliocentric ephemerides of Earth (399) and Mars (499).
   - Launch grid of 1 day; times of flight 90–450 days.
   - Impulsive Δv: Earth departure from a 400 km circular orbit, capture into and departure from a 250 × 33,793 km one-sol Mars orbit (DRA 5.0), Earth return by direct entry.
   - Conjunction-class pairs, with each leg capped at 150, 180, 210, 240, 270 or 400 days.
   - Entry speeds at 125 km altitude: $v_{\rm entry}=\sqrt{v_\infty^2+2\mu/(R+125\,{\rm km})}$.
   - **Validation:**
     - Minimum C3 agrees with Burke et al. (2010, NASA/TM-2010-216764) to within about 1% for 2028, 2031, 2033 and 2041. The 2026 type-I minimum differs by 3.7% (Burke 11.11, ours 10.70 at a one-day-different date, against the 176.8° transfer-angle ridge).
     - For 2035, 2037 and 2039 our minima fall on 23 June 2035, 8 September 2037 and 26 September 2039. These match the DRA 5.0 Addendum's Table 4-4 (C3 10.189, 14.853 and 12.180) and lie 64–82 days after the dates Burke prints for the same C3, time of flight and v∞. Burke's printed dates therefore appear shifted.
2. **Modulation scale:**
   - Guo et al.'s dose relations use the Usoskin et al. (2017) PAMELA-calibrated φ. We use that series directly from Oulu (`Phi_Table_2017`, 1951–2025; `../data/s/phi_table_2017-2026-12-19*.txt`).
   - The first version wrongly used the older Burger-LIS series (`Phi_mon.txt`, which Oulu now marks as outdated). That exaggerated the solar-cycle contrast by 30–40% at minimum.
   - Mapping between the scales, fitted on 899 overlapping months: U17 = 190.6 + 0.7965·φ_old − 1.06×10⁻⁴·φ_old² (rms 8.3 MV).
3. **Dose rates (Guo et al. 2021):**
   - **Surface:** H = ⟨Q⟩(A + B/φ) µSv/d with A = 19.8 ± 4.9, B = 118,600 ± 2,500 and ⟨Q⟩ = 2.4 ± 0.3. Liu et al. (2025) find that ⟨Q⟩ depends strongly on shielding but only weakly on φ, which supports holding it constant.
   - **Cruise:** H = a + b/φ, a weighted fit through all three Table 2 points (350 MV: 2.32 ± 0.22; 650 MV: 1.55 ± 0.25; 1000 MV: 0.97 ± 0.47 mSv/d), giving a = 0.491 and b = 645.4 mSv·MV/d.
   - **Extrapolation caveat:** those points are Guo et al.'s extrapolations from seven months of MSL cruise data (December 2011–July 2012, U17 monthly φ 516–662 MV). At their mean φ (580 MV) the fit gives 1.60 mSv/d, against the measured 1.58 ± 0.22 (Zeitlin et al. 2019). This is a consistency check, not an independent test.
4. **Solar-cycle scenarios:**
   - Monthly U17 φ after 2025 is taken from the odd cycles 19, 21 and 23, each aligned on its sunspot maximum. Like cycle 25, those maxima each began an A<0 epoch.
   - In the analogues, φ bottoms out 4–9 years after maximum at 389–466 MV.
   - **Sensitivity:** the same analogues offset to match cycle 25's φ around its maximum (reported in the JSON).
   - **Known bias:** for 2026 the analogues give φ̄ = 855–948 MV, against S1's frozen forecast of 789 MV (U17-equivalent of 847 ± 107 MV). Cycle 25 is decaying faster than the analogues, so doses for the 2026–2029 windows are probably biased low by roughly 5–10%.
5. **Shielding:** 20 g/cm² of extra polyethylene, with dose factors drawn uniformly from 0.65–0.85 (cruise) and 0.70–0.90 (surface).
   - These are assumptions. Guo et al. quote about 25% reduction for *total* shielding of about 20–30 g/cm². Adding hydrogen-rich mass on top of MSL-like shielding should do at least as well, but transport codes disagree by about ±30%.
6. **Monte Carlo:** 4,000 draws over the three analogues, the cruise-point errors (refitted each draw), A, B, ⟨Q⟩ and the shielding factors.

## Results (dose equivalent in mSv; central = mean of the three analogues at central parameters)

| Departure | Legs (cap) | Δv (km/s) | Earth entry (km/s) | Central [analogues 19, 21, 23] | MC 5–95% | +20 g/cm² CH₂: central (MC 5–95%) | P(shielded < 600) | Mass ratio at I_sp 450 s |
|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 150 | 11.40 | 16.2 | 653 [632, 600, 726] | 462–806 | 501 (351–628) | 0.91 | 13.2 |
| 2026-12-13 | 180 | 8.74 | 14.6 | 718 [694, 661, 798] | 497–890 | 549 (376–693) | 0.75 | 7.3 |
| 2026-11-01 | 400 | 5.28 | 11.9 | 1055 | 676–1332 | 799 | 0.14 | 3.3 |
| 2029-01-18 | 180 | 7.99 | 13.8 | 875 [836, 802, 986] | 673–1060 | 670 (504–826) | 0.29 | 6.1 |
| 2031-02-28 | 180 | 6.81 | 12.3 | 967 [924, 894, 1082] | 770–1166 | 743 (577–911) | 0.09 | 4.7 |
| 2033-05-04 | 150 | 6.91 | 11.9 | 714 [703, 590, 848] | 469–917 | 549 (361–716) | 0.69 | 4.8 |
| 2033-04-22 | 180 | 6.05 | 11.6 | 786 [772, 655, 932] | 510–1007 | 603 (389–785) | 0.52 | 3.9 |
| **2035-07-14** | **150** | **7.12** | **12.7** | **679 [663, 619, 754]** | **492–832** | **522 (373–652)** | **0.86** | **5.0** |
| **2035-07-04** | **180** | **6.22** | **11.9** | **747 [731, 684, 827]** | **534–921** | **572 (402–718)** | **0.67** | **4.1** |
| 2037-09-07 | 180 | 7.24 | 13.0 | 865 [874, 838, 882] | 705–997 | 663 (527–780) | 0.25 | 5.2 |
| 2039-10-22 | 180 | 8.35 | 14.1 | 957 [895, 929, 1046] | 784–1124 | 733 (586–879) | 0.08 | 6.6 |
| 2041-11-28 | 180 | 8.80 | 14.7 | 978 [938, 901, 1095] | 790–1179 | 750 (590–919) | 0.07 | 7.4 |

The full table, with every cap, the matched-offset sensitivity and the surface shares, is in `S2-mission-dose.json`.

- **The 2026 window is effectively closed:** its departures fall in November–December 2026.
- **Its numbers are not usable anyway:** the low 2026 dose needs 11.4 km/s and a 16 km/s Earth entry.
- **Time against mass.**
  - Within a window, shorter legs always lower the dose, but the cost depends strongly on the window:
    - **2026:** going from 400-day to 150-day caps saves about 400 mSv but multiplies the initial mass by about 4.0 (mass ratio 3.3 → 13.2, all-propulsive, one stage, I_sp 450 s).
    - **2035:** going from 180-day to 150-day legs saves about 70 mSv for a 1.23× mass increase.
  - For comparison, 20 g/cm² of polyethylene over a crew volume of about 125 m² is about 25 t, and saves about 150–230 mSv (central values).
- **Where the dose comes from:** the surface stay contributes 15–42% of the total depending on its length (31–42% with 150–180-day legs), at about a third of the cruise rate, because Mars's atmosphere shields it. Regolith cover is the cheapest further reduction on the surface.

## Caveats
- **Not NASA's quantity.** These are GCR-only point dose equivalents with ICRP-60 Q, from RAD-calibrated relations, not NASA effective dose. The two differ by about ±30%.
- **SPEs are excluded.** That matters most near solar maximum, which is the 2035 window. NASA's design requirement is to shield the design SPE (the sum of the October 1989 events) to below 250 mSv effective dose. For missions over 6 months, OCHMO-TB-020 recommends at least 20 g/cm² of vehicle shielding plus a storm shelter of about 10 cm water-equivalent for a centennial event.
- **Cycle 26's amplitude is unknown.** Using the three odd-cycle analogues spans only the variety of past cycles. The analogue spread for 2035 is about 20%.
- **No opposition-class missions** (Venus swing-by), **no gravity losses, impulsive burns only.** Mass ratios are single-stage, all-propulsive, and indicative only.

## Referee round (18 December 2026) and what changed
- **φ scale (critical):** fixed as described above. Every dose changed. The 2031/2035 contrast fell from about 1.6 to about 1.3.
- **Cruise model:**
  - now a three-point fit with propagated errors;
  - the data-range statement is corrected;
  - the MSL comparison is relabelled a consistency check.
- **Headline:**
  - reframed from "under 600 mSv in all three analogues" to the lowest dose among Δv-cheap windows, with the quantity, the SPE exclusion and ±30% stated;
  - P(shielded < 600) is now reported rather than a pass/fail.
- **Entry speeds:** added. Time against mass is now restated as a mass ratio.
- **Prior art:** Zhang et al. 2026 and Kingdon 2025 added, and the claim narrowed.
- **Minors:**
  - the 2041 window added;
  - "2031 is worst" qualified by cap;
  - the analogue/S1 disagreement for 2026 stated;
  - shielding sources restated;
  - the uncited JAXA figure, the unsourced cycle-26 projection and the "once-a-century" wording removed (OCHMO says "centennial");
  - the 3.7% type-I difference noted;
  - DRA Table 4-4 cited as the evidence for Burke's date shift.

## Sources
- Dobynde et al. (2021). "Beating 1 Sievert: Optimal Radiation Shielding of Astronauts on a Mission to Mars". *Space Weather* 19, e2021SW002749. [doi:10.1029/2021SW002749](https://doi.org/10.1029/2021SW002749)
- Guo et al. (2021). "Radiation environment for future human exploration on the surface of Mars: the current understanding based on MSL/RAD dose measurements". *Astron. Astrophys. Rev.* 29, 8. [doi:10.1007/s00159-021-00136-5](https://doi.org/10.1007/s00159-021-00136-5)
- Usoskin et al. (2017). "Heliospheric modulation of cosmic rays during the neutron monitor era: Calibration using PAMELA data for 2006–2010". *J. Geophys. Res. Space Phys.* 122, 3875. [arXiv:1705.07197](https://arxiv.org/abs/1705.07197)
- Zeitlin et al. (2019). "Measurements of radiation quality factor on Mars with the Mars Science Laboratory Radiation Assessment Detector". *Life Sci. Space Res.* 22, 89. [doi:10.1016/j.lssr.2019.07.010](https://doi.org/10.1016/j.lssr.2019.07.010)
- Kingdon (2025). "3 months transit time to Mars for human missions using SpaceX Starship". *Sci. Rep.* 15, 17764. [doi:10.1038/s41598-025-00565-7](https://doi.org/10.1038/s41598-025-00565-7)
- Liu et al. (2025). "Time-Dependent Radiation Quality Factor of Galactic Cosmic Rays in Deep Space and Shielding Environments: Modeling and Measurements". [arXiv:2511.09040](https://arxiv.org/abs/2511.09040)
- Zhang et al. (2026). "The Constraint of Crewed Mars Missions Based on Current Radiation Dose Measurements". *Space Weather* 24, e2025SW004724. [doi:10.1029/2025SW004724](https://doi.org/10.1029/2025SW004724)
- **NASA reports:**
  - Burke, Falck & McGuire (2010), NASA/TM-2010-216764.
  - Drake (ed.) (2009), DRA 5.0 Addendum, NASA/SP-2009-566-ADD, Table 4-4.
  - OCHMO-TB-020 Rev E (2022).

## Addendum (19 December 2026, revised after the S3/S2b referee): solar-particle-event exposure by window (S2b, model study)
- **Method** (`../analysis/s2b_spe_exposure.py`, output `S2b-spe-exposure.json`):
  - Each mission's cruise and surface phases are mapped onto cycles 21–24, aligned on their sunspot maxima (1980.0, 1989.9, 2001.9, 2014.3).
  - Events (≥10 MeV, ≥10 pfu at GOES, near Earth) are counted by peak flux, one per start day with the largest peak:
    - **before 2013:** from NOAA's proton-event list;
    - **2013–2025:** episodes from SWPC's daily RSGA summaries, because the list is badly incomplete after 2013 (see S3). An episode is consecutive summary days with a peak ≥10 pfu. Overlapping events merge into one episode, so episode counts are conservative.
  - We report the mean count and the number of analogues with at least one ≥1000 pfu event in cruise. Analogues: k of n, where n is 3–4.
  - The GCR part of S2 uses analogues 19, 21 and 23. The event list starts in 1976, so this part uses 21–24; the two ensembles differ.

| Window, legs | Cruise: mean events ≥10 / ≥100 / ≥1000 pfu | Analogues with ≥1 event ≥1000 pfu in cruise (counts) | Surface stay: ≥10 / ≥1000 pfu |
|---|---|---|---|
| 2026, 180 d | 4.2 / 2.0 / 1.0 | 2/4 (2, 2, 0, 0) | 6.8 / 1.8 |
| 2029, 180 d | 1.5 / 0.5 / 0.5 | 2/4 (1, 1, 0, 0) | 2.2 / 0.2 |
| 2031, 180 d | 2.5 / 1.0 / 0.2 | 1/4 (0, 1, 0, 0) | 3.0 / 0.0 |
| 2033, 180 d | 8.8 / 2.8 / 0.8 | 1/4 (0, 3, 0, 0) | 19.2 / 2.5 |
| **2035, 150 d** | **4.7 / 2.7 / 0.7** | **2/3 (1, 1, 0)** | **23.3 / 4.3** |
| 2035, 180 d | 7.0 / 3.0 / 0.7 | 2/3 (1, 1, 0) | 22.0 / 4.3 |
| 2037, 180 d | 2.7 / 1.0 / 0.3 | 1/3 (0, 1, 0) | 7.0 / 1.3 |
| 2039, 180 d | 1.3 / 1.3 / 1.0 | 1/3 (0, 3, 0) | 2.7 / 0.7 |
| 2041, 180 d | 1.7 / 0.0 / 0.0 | 0/3 (0, 0, 0) | 3.3 / 0.7 |

- **What the table supports:**
  - **On the Martian surface,** the 2033 and 2035 missions, whose stays span the expected cycle-26 rise and maximum, meet by far the most events: about 19–23 events ≥10 pfu and 2.5–4.3 events ≥1000 pfu, against 2–7 and 0–1.8 in the other windows.
  - **In cruise the windows do not separate cleanly.** 2033 has the most ≥10 pfu events. 2026 and 2039 have as many ≥1000 pfu events as 2035. In 2035, 2 of 3 analogues have a large cruise event.
  - **2041 shows no large cruise event in 0 of 3 analogues.** With n = 3, the 95% upper bound on that probability is still about 0.7.
- **The surface is partly protected:** Mars's atmosphere (about 20 g/cm² at Gale crater) stops most protons below ~150 MeV (Guo et al. 2021). Its storms therefore matter much less there than in cruise.
- **A storm shelter is needed in every window.** NASA's design requirement (the October 1989 events shielded to below 250 mSv effective dose) applies to all of them. These counts do not single out 2035.
- **Assumption:** "2035 is near the cycle-26 maximum" assumes cycle 26 starts and peaks like the analogues. The 2033–2037 windows sample the *following* cycle at offsets set by past cycle lengths (9.7–12.3 years).
- **Caveats:**
  - Near-Earth counts only.
  - 3–4 analogues; single great cycles dominate.
  - Peak flux is not dose.
  - The episode record after 2013 rests on report text (see S3 limitations).

## Addendum (19 December 2026, revision 2 after the referee): opposition-class missions with an inbound Venus swing-by (S0b, model study)
- **Method** (`../analysis/s_opposition.py`, output `S0b-opposition-class.json`):
  - Earth→Mars direct (100–300 days), a 30- or 60-day stay, then Mars→Venus→Earth.
  - Lambert legs on JPL Horizons ephemerides (Venus, 299, added). Departures from 420 days before to 120 days after the window's minimum-C3 date, on a 4-day grid; legs on a 5-day grid.
  - **Flyby:** a burn at Venus periapsis, with the periapsis solved so that the hyperbolic turn asin(1/e_in) + asin(1/e_out) equals the required turn, at ≥ 300 km altitude.
  - Earth entry speed capped at 13 km/s. The return is chosen *within* the total-duration cap.
  - **Perihelion** is the true minimum heliocentric distance along the arcs.
  - **Comparison:** each window is set against the fastest conjunction mission from S2 that also enters Earth at ≤ 13 km/s. Δv and dose are both taken from that same option.
  - Dose: the S2 central model (U17 φ scale, three analogues, MSL-like shielding).

| Window | Conjunction, entry ≤ 13 km/s: legs, Δv, dose | Opposition, 500 days, 30-day stay: Δv, perihelion, dose | Dose change | Extra Δv |
|---|---|---|---|---|
| 2026 | 240 d, 6.08 km/s, 848 mSv | 10.02 km/s, 0.55 AU, 629 mSv | −26% | +3.9 km/s |
| 2028/29 | 210 d, 6.63, 952 | 12.98, 0.55 AU, 732 | −23% | +6.4 |
| 2031 | 180 d, 6.81, 967 | 35.8 (impractical) | — | — |
| 2033 | 150 d, 6.91, 714 | 9.59, 0.61 AU, 707 | −1% | +2.7 |
| 2035 | 150 d, 7.12, 679 | 11.09, 0.63 AU, 635 | −6% | +4.0 |
| 2037 | 180 d, 7.24, 865 | none at 500 d; ≥ 19 km/s at 600–700 d | — | — |
| 2039 | 210 d, 6.96, 1040 | 10.91, 0.58 AU, 837 | −20% | +4.0 |
| 2041 | 240 d, 6.15, 1146 | 17.49, 0.62 AU, 880 | −23% | +11.3 |

- **Other durations:**
  - 600-day caps cost 0.3–2.8 km/s less but add 60–170 mSv.
  - 60-day stays add 0.8–3.8 km/s for 27–36 mSv less, because more of the time is spent on the shielded surface.
  - See the JSON.
- **The windows split two ways.**
  - **Poor windows (2026, 2028/29, 2039, 2041):** the entry cap forces the conjunction mission onto slow 210–240-day legs. Here a 500-day opposition mission gives about 20–26% less GCR dose, for 4–11 km/s more Δv.
  - **Good windows (2033, 2035):** opposition class buys almost nothing (−1% to −6%) for 3–4 km/s more.
  - **2031 and 2037:** no practical *inbound*-swing-by opposition mission exists (ballistic arcs with a powered flyby). Outbound swing-bys do serve these two windows; see the S0c addendum below. Deep-space manoeuvres were not searched.
- **The cost is closeness to the Sun.**
  - Every practical opposition arc passes 0.55–0.63 AU from the Sun, inside Venus's orbit.
  - Under rough inverse-square scaling, solar-particle fluence there is 2.5–3.3× the 1 AU value.
  - Only 30–60 days are spent at Mars, against about 500–600 on a conjunction mission.
- **Comparison with DRA 5.0:**
  - Our opposition Δv values (7.9–17.5 km/s for practical cases with 30-day stays) fall within the NASA Mars Design Reference Architecture 5.0 range for opposition class (10 ± 3.7 km/s; NASA/SP-2009-566, §6). The Δv definitions and allowed manoeuvres differ.
  - DRA found a slight radiation preference for the long-stay mission. Our result agrees for the good windows and differs in the poor ones, where the entry-speed cap lengthens the conjunction legs.
- **Corrections in this revision** (the first version was wrong on):
  - its "closest to Sun 0.72–0.73 AU", which was Venus's distance at the flyby, not the trajectory's perihelion;
  - comparing Δv with the cheapest conjunction mission but dose with the fastest;
  - choosing the return before applying the duration cap;
  - an over-strict turn-angle limit.
- **Caveats:**
  - Impulsive burns; 4–5-day grids; ballistic legs only.
  - The dose caveats of S2 apply.
  - The doses exclude solar-particle events, which weigh more heavily against opposition class because of its perihelion.

## Addendum (20 December 2026, refereed the same day, verdict "minor revision", revised): opposition-class missions with an *outbound* Venus swing-by (S0c, model study)
- **Method** (`../analysis/s_opposition_out.py`, output `S0c-opposition-outbound.json`):
  - S0b's rules, with the swing-by moved to the way out: Earth→Venus (60–250 days), Venus→Mars (60–300 days), a 30- or 60-day stay, then Mars→Earth direct (60–300 days).
  - Departures from 500 days before to 200 days after the window's minimum-C3 date, on a 4-day grid. The Mars-Earth leg is chosen within the duration cap, again with Earth entry ≤ 13 km/s.
  - Same flyby model, perihelion, dose model and conjunction reference as S0b.
  - **Check** (`../analysis/s_opposition_out_check.py`): the 16 reported options at 500 and 600 days (30-day stay; 48 arcs) were propagated with RK4 under solar gravity from the Lambert velocities. They reach the target body's position to within 1 km, and the minimum heliocentric distance along each matches the reported perihelion. The referee repeated this for 2031, 2035, 2037 and 2041.

| Window | Conjunction, entry ≤ 13 km/s: Δv, dose | Inbound swing-by (S0b), 500 days, 30-day stay: Δv, perihelion, dose | **Outbound swing-by (S0c)**, same: departure, Δv, perihelion, dose | Better direction |
|---|---|---|---|---|
| 2026 | 6.08 km/s, 848 mSv | 10.02, 0.55 AU, 629 | 20 Jan 2026, 30.2 (impractical) | inbound |
| 2028/29 | 6.63, 952 | 12.98, 0.55 AU, 732 | 31 Mar 2028, 16.7, 0.48 AU, 687 | inbound on Δv and perihelion; outbound on dose |
| **2031** | 6.81, 967 | 35.8 (impractical) | **16 Feb 2030, 10.08, 0.55 AU, 827 (−14%, +3.3 km/s)** | **outbound** |
| 2033 | 6.91, 714 | 9.59, 0.61 AU, 707 | 21 Mar 2032, 21.3, 0.26 AU (impractical) | inbound |
| 2035 | 7.12, 679 | 11.09, 0.63 AU, 635 | 26 Jul 2034, 9.90, 0.71 AU, 653 (−4%, +2.8 km/s) | outbound on Δv and perihelion; inbound on dose |
| **2037** | 7.24, 865 | none at 500 days | **31 Jul 2036, 12.31, 0.51 AU, 671 (−22%, +5.1 km/s)** | **outbound** |
| 2039 | 6.96, 1040 | 10.91, 0.58 AU, 837 | 30 Nov 2038, 24.4 (impractical) | inbound |
| 2041 | 6.15, 1146 | 17.49, 0.62 AU, 880 | 26 Jan 2041, 14.75, 0.70 AU, 865 (−25%, +8.6 km/s) | outbound |

- **The gap closes.** With the swing-by direction chosen per window, every window from 2026 to 2041 has a 500-day opposition mission on ballistic arcs with a powered Venus flyby. Seven of the eight need ≤ 13 km/s (2028/29 only just, at 12.98); 2041 needs 14.8.
  - Some flybys need a substantial burn: 1.31 km/s for the 2028/29 inbound option and 0.67 km/s for the 2041 outbound one.
  - The 2026 inbound option departs 14 December 2026, so it has already passed.
  - **2037:** 12.3 km/s and 22% less GCR dose than the conjunction reference. At 600 days, 9.4 km/s and 10% less.
  - **2031:** 10.1 km/s and 14% less. At 600 days the Δv falls to 8.9 km/s, but the dose (988 mSv) is no better than the conjunction reference.
  - **2035:** the outbound option is 1.2 km/s cheaper than the inbound one and stays outside 0.7 AU. It gives 18 mSv more dose.
- **The better direction follows the Earth–Venus–Mars geometry, which recurs about every three Mars windows** (3 × 2.135 yr ≈ 4 × 1.599 yr ≈ 6.4 yr).
  - 2026, 2033 and 2039 favour inbound.
  - 2031 and 2037 favour outbound.
  - 2028/29, 2035 and 2041 are mixed.
- **The "impractical" cases:** Venus is badly placed for the requested direction.
  - At 500 days, Earth-departure v∞ is 15.8–18.4 km/s and the arcs dive to 0.26–0.44 AU.
  - The 600-day outbound options for 2026 and 2039 depart more gently (v∞ 13.2 and 12.3 km/s), but still need 18.5 and 19.4 km/s in total and pass 0.29–0.30 AU from the Sun.
  - The 2033 600-day outbound option needs 21.2 km/s and passes 0.26 AU.
- **What changes in the S0b conclusion:**
  - S0b's "no practical option in 2031 and 2037" holds only for inbound swing-bys.
  - In the two windows where the conjunction mission is fast anyway (2033, 2035), opposition class still buys little (−1% to −6%).
  - In 2031 and 2037 it buys 14–22% for 3–5 km/s.
- **Caveats:** as for S0b.
  - Impulsive burns, 4–5-day grids and ballistic legs only.
  - SPEs are excluded, and they weigh against arcs inside 0.6 AU.
  - The two swing-by directions were searched separately; a double (outbound and inbound) swing-by was not.
- **Grid bounds:** the JSON now flags options with a leg at its grid limit (`leg_at_bound`).
  - None of the headline options is flagged.
  - Flagged options: the 2028/29 options (Earth→Venus at the 60-day floor), 2035 and 2041 with 60-day stays (the same floor), and the impractical 600–700-day 2033/2039 options (Mars→Earth at 300 days).
  - The referee extended the 2028/29 Earth→Venus grid down to 30 days. The 30-day-stay option was unchanged at 16.70 km/s; the 60-day stay improved from 19.11 to 18.98 km/s. No conclusion changes.
- **Referee round (20 December 2026):**
  - "alternates with Venus's phase" replaced by the three-window recurrence;
  - 2028/29 labelled mixed;
  - "ballistic" qualified (powered flybys); the past 2026 departure noted;
  - impractical cases described for both durations;
  - leg-bound flags and the RK4 check script added.

## Sources for the addenda
- Drake (ed.) (2009). *Human Exploration of Mars Design Reference Architecture 5.0*, NASA/SP-2009-566, §6. Includes the opposition-class Δv of 10 ± 3.7 km/s and the slight radiation preference for long stays.
