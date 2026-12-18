# S2 · Cosmic-ray dose for crewed Mars missions, 2026–2042, by launch window and transit time (model study)

**Status:**
- **A model study, not a registered test.** No outcome is being forecast.
- **Code:** `../analysis/s_trajectories.py` (windows) and `../analysis/s2_mission_dose.py` (dose).
- **Outputs:** `S-mars-windows.json` and `S2-mission-dose.json`.
- **Run:** 18 December 2026. Not yet refereed.

## Headline
For a conjunction-class Mars mission (about 900 days in all), the launch window changes the galactic-cosmic-ray dose by a factor of about 1.7. The windows differ in two ways at once: Mars's eccentric orbit sets how much Δv a fast crossing costs, and the solar cycle sets the cosmic-ray flux.

**2035 is the best window of the next sixteen years.** It falls near the maximum of solar cycle 26, and it is also one of the two windows where 150–180-day crossings cost only 6.2–7.1 km/s.
- With Curiosity-like shielding, a 180-day crossing each way gives **about 690 mSv** (range across three solar-cycle analogues: 603–800).
- With 20 g/cm² of extra polyethylene, 150-day crossings give **420–560 mSv**. That is under NASA's 600 mSv career limit in all three analogues. No other window with Δv ≤ 7.2 km/s achieves this.
- **2031 is the worst window,** at 1.0–1.4 Sv. Its launch sits at the A<0 cosmic-ray maximum expected around 2031–32.

## Method
1. **Trajectories** (`s_trajectories.py`):
   - Lambert arcs solved by the universal-variable method on JPL Horizons heliocentric ephemerides of Earth (399) and Mars (499). Launch dates step by 1 day; times of flight from 90 to 450 days.
   - Δv counts Earth departure from a 400 km circular orbit, plus capture into and departure from a 250 × 33,793 km one-sol Mars orbit (the DRA 5.0 choice). Burns are impulsive. Earth return is by direct entry.
   - Conjunction-class missions pair each outbound window with the next return window; both legs are capped at 150, 180, 210, 240, 270 or 400 days.
   - **Validation:** the solver reproduces the minimum C3 values in Burke et al. (2010, NASA/TM-2010-216764) to within about 1% for 2026, 2028, 2031, 2033 and 2041. For 2035, 2037 and 2039, our minima fall on dates 2–2.7 months later than Burke prints, with matching C3. The trajectory specialist found the same independently, using JPL mean elements, and DRA 5.0 Addendum Table 4-4 agrees with the later dates. So the handbook's printed dates for those three years appear shifted.
2. **Dose rates.**
   - Mars surface, at Gale-crater altitude: H = 2.4 × (19.8 + 118,600/φ) µSv/d. This is Guo et al. (2021) Eq. 1 with their ⟨Q⟩ = 2.4.
   - Cruise: H = a + b/φ, fitted through Guo et al.'s Table 2 values (2.32 mSv/d at 350 MV, 0.97 mSv/d at 1000 MV), giving a = 0.243 and b = 726.9 mSv·MV/d. The functional form is my assumption.
   - **Check:** at the mean φ of MSL's cruise (December 2011–July 2012, 538 MV from the Oulu file), the cruise model gives 1.59 mSv/d. The re-analysed measurement is 1.58 ± 0.22 mSv/d (Zeitlin et al. 2019).
3. **Solar-cycle scenarios.**
   - Monthly φ after 2025 is taken from the three odd cycles whose maxima began A<0 epochs, as cycle 25's did: cycles 19, 21 and 23. Each is aligned on its sunspot maximum (cycle 25: 2024.8).
   - In those analogues φ reached its minimum about 7 years after maximum, at 270–414 MV.
   - A sensitivity run adds an offset that matches each analogue to cycle 25's φ over the 3.2 years around maximum (offsets −141, +135, −69 MV). Its doses come out 6–17% higher.
4. **Shielding variant:** 20 g/cm² of extra polyethylene, with dose factors 0.75 for cruise and 0.80 for the surface (ranges 0.65–0.85 and 0.70–0.90). These follow the nuclear specialist's synthesis: about 25% effective-dose reduction for 20–30 g/cm² (Cucinotta 2005, via Guo et al. 2021) and 34–40% for 30 g/cm² of polyethylene in a JAXA report. They are assumptions; the ±30% spread between transport codes applies.

## Results: GCR dose equivalent (mSv), mean of the three analogues, with the analogue range

| Window (departure) | Transit cap (each leg) | Out / stay / back (days) | Total Δv (km/s) | Dose, MSL-like shielding | With +20 g/cm² CH₂ |
|---|---|---|---|---|---|
| 2026-12-23 | 150 | 150/552/150 | 11.40 | 609 [519–742] | 468 [399–570] |
| 2026-12-13 | 180 | 180/513/180 | 8.74 | 665 [567–810] | 510 |
| 2026-11-13 | 270 | 270/398/265 | 5.53 | 827 [708–1005] | 628 |
| 2029-01-18 | 180 | 180/519/180 | 7.99 | 949 [820–1166] | 728 |
| 2031-02-28 | 180 | 180/542/180 | 6.81 | 1136 [997–1379] | 875 |
| 2031-03-13 | 150 | 150/576/150 | 8.37 | 1046 [917–1272] | 809 |
| 2033-05-04 | 150 | 150/607/150 | 6.91 | 698 [504–928] | 538 [386–716] |
| 2033-04-22 | 180 | 180/576/180 | 6.05 | 767 [558–1018] | 589 |
| **2035-07-14** | **150** | **150/596/150** | **7.12** | **628 [548–732]** | **483 [421–564]** |
| **2035-07-04** | **180** | **180/563/180** | **6.22** | **689 [603–800]** | **528 [461–614]** |
| 2037-09-07 | 180 | 180/534/180 | 7.24 | 898 [857–935] | 689 |
| 2039-10-22 | 180 | 180/520/180 | 8.35 | 1105 [976–1299] | 847 |

The full table, with every transit cap and every analogue, is in `S2-mission-dose.json`.

- **Shorter transits help in every window.** In 2026, going from 270 to 150 days saves about 220 mSv. That is more than the 20 g/cm² of polyethylene saves on the 180-day mission (155 mSv), and it is consistent with the nuclear specialist's point that time beats mass.
- **The cost of speed depends on the window.** In 2026 and 2039 a 150-day mission needs 10.7–11.4 km/s. In 2033 and 2035 it needs 6.9–7.1 km/s.
- **On Mars the planet's atmosphere does the shielding:** in the 180-day missions the surface stay contributes 32–40% of the total, at about a third of the cruise rate (0.32–0.44). Covering the habitat with regolith (0.8–2.5 m to get below 100 mSv/yr; Röstel et al. 2020) is the cheapest further reduction.

## Caveats (all lower confidence than the trajectories)
- **Only one cycle-26 analogue per past cycle.** Cycle 26's amplitude is unknown; the first projections of 100–120 are not peer-reviewed. A weak cycle like cycle 24 corresponds to the high end of each 2035 range (cycle-23 analogue: 800 mSv at 180 days, 614 shielded).
- **Not NASA's dose quantity.** RAD's point dose equivalent (ICRP-60 Q) is not NASA effective dose with NASA Q, so comparing with the 600 mSv limit carries about ±30%.
- **Solar particle events are excluded.** They are more frequent near maximum, which is exactly the 2035 window. A sheltered once-a-century event is designed to stay under 250 mSv (OCHMO-TB-020): about 20 g/cm² of hull plus about 10 g/cm² of water-equivalent storm shelter.
- **Extrapolation:** the cruise relation is fitted to two points from Guo et al. (2021), who in turn rest on cycle-24 data spanning 370–710 MV. Values at φ > 1000 MV are extrapolations.
- **Missing pieces:** no opposition-class (Venus swing-by) missions; no gravity losses; no plane-change optimisation beyond Lambert. Δv values are impulsive.

## What this adds
- **Prior work** treated the solar-cycle dose question (Dobynde et al. 2021: launch near solar maximum and keep the mission under about 4 years) and the ephemeris Δv cycle (Burke et al. 2010; DRA 5.0) separately.
- **This study joins them window by window.** The result is that **2035 is where the cheap fast transit and the low cosmic-ray flux coincide**. It is the first window where a ~900-day mission fits the 600 mSv limit with modest added shielding and chemical-class Δv.
- **Novelty is unchecked;** the referee should search for prior window-by-window studies.
- **Forecast check:** the scenario φ values for 2027–2028 can be compared with S1's annual forecasts as they are scored.
