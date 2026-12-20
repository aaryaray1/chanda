# Interplanetary travel and settlement: what physics allows, what it costs, and a research roadmap

**Status.**
- Written 18 December 2026 from five specialist reports: trajectories, nuclear propulsion and shielding, plasma propulsion and space weather, destinations and terraforming, life support and in-situ resources. It also uses this project's own computations: the window map (S0), the cosmic-ray forecast test (S1) and the mission-dose study (S2).
- **Sources:** every paper cited passes `physlib.py verify`. NASA technical reports without DOIs are named with their NTRS numbers.
- **Confidence labels:** *established*, *current research* or *speculative*. Choices this roadmap makes are marked *(plan choice)*.
- **Refereed** 18 December 2026 ("major revision") and **revised** 19 December 2026. The S2 numbers now use the correct cosmic-ray modulation scale; see the referee section at the end.

## The picture on one page
- **Humans can reach Mars with known physics and chemical-class propulsion.**
  - A conjunction-class mission lasts about 900 days and needs about 6–7 km/s beyond low Earth orbit.
  - The binding constraints are not the rocket equation. They are:
    1. landing 20–80 t through Mars's thin atmosphere;
    2. the crew's galactic-cosmic-ray (GCR) dose: about 0.65–1.0 Sv with 150–180-day legs, up to 1.4 Sv with slow transits, against NASA's 600 mSv career limit (GCR-only point dose equivalent; see §4);
    3. keeping people alive for 2.5 years with no resupply.
- **The launch date matters about as much as the hardware.**
  - Mars's eccentric orbit makes fast crossings cheap only around 2033–2035.
  - The solar cycle makes cosmic rays weakest near solar maximum: about 2024–2026 now, then about 2035–2036.
  - The two coincide in **2035**. There, 150-day crossings cost 7.1 km/s and give the lowest GCR dose of the Δv-cheap windows: about 680 mSv, or about 520 mSv with 20 g/cm² of extra polyethylene (5–95% range 370–650).
  - This is not a demonstrated compliance with the limit. These are GCR-only point dose equivalents (about ±30% against NASA effective dose), solar particle events are excluded, and a solar-maximum window needs a storm shelter.
  - **2031 is among the worst windows,** at the expected cosmic-ray peak: about 970 mSv for 180-day legs.
- **Nuclear propulsion is the main lever for going faster.** Nuclear thermal rockets double the exhaust velocity of chemical ones (about 900 s against 450 s). But no flight programme survives: DARPA ended DRACO in 2025, citing falling launch costs and NASA's view that nuclear-electric is the better long-term option ([Breaking Defense, 27 June 2025](https://breakingdefense.com/2025/06/darpas-draco-nuclear-propulsion-project-roars-no-more/)). Fast nuclear-electric trips need power plants 1–2 orders of magnitude lighter per kW than any built.
- **Settlement is a mass-closure and energy problem.** Oxygen can be made from Mars's CO₂ (MOXIE did it) and from water ice. The scarce things are:
  - power, about 7–10 kWe per person for propellant production alone;
  - a closed carbon loop for food;
  - long-term health in 0.38 g, which is unknown.
- **Mars cannot be terraformed with its own CO₂.** Only about 20 mbar can be released, which warms it by less than 10 K.
  - Regional warming with silica aerogel, and planet-wide warming with engineered nanoparticles, are physically plausible on paper and untested.
  - Planetary protection, and the open question of native Martian life, have to be resolved before either.
- **Interstellar travel:** gram-scale laser-sail flybys at about 0.2c look feasible this century. Crewed starships do not.

## 1. The constraint chain
| Link | What sets it | Key numbers | Confidence |
|---|---|---|---|
| Launch to LEO | rocket equation, staging | about 9.4 km/s; payload fraction 3–8% for two stages | established |
| LEO → Mars (conjunction) | Kepler and Lambert; 780-day synodic period; 15-yr cycle | minimum C3 7.7–14.8 km² s⁻² by window; total 5.3–6.0 km/s for the cheapest round trips (S0) | established |
| Fast transit | Δv–time trade | 150-day legs: 6.9–7.1 km/s in 2033–35, 10.3–11.4 km/s in 2026, 2028 and 2039 (S0, S2) | established |
| Mars landing | thin atmosphere, ballistic coefficient | about 1 t landed so far (Perseverance rover, 1,025 kg); 40–80 t needed; supersonic retropropulsion 0.6–1.25 km/s | established / current research |
| Crew dose | GCR flux × time; solar modulation | cruise 1.58 ± 0.22 mSv/d (MSL, revised ⟨Q⟩); Mars surface 0.64 ± 0.12 mSv/d with ⟨Q⟩ = 3.05, about 0.5 with the revised ⟨Q⟩ = 2.4; total 0.65–1.4 Sv GCR-only by window and transit time (S2) | established (rates) / current research (risk) |
| Life support | mass balance, loop closure | see §5 | established / current research |
| Surface power | specific mass, sunlight at 1.52 AU, dust | 40 kWe class for 4–6 crew; fission ~150 kg/kWe | established |
| Habitat | pressure, gravity | Armstrong limit 6.3 kPa against 0.6 kPa on Mars; 0.38 g health unknown | established / unknown |

## 2. Hard physical limits, and gaps that are only engineering
- **Hard limits:**
  - **The rocket equation:** a single stage cannot exceed about 2.3–3 v_e. Exhaust velocity is therefore the master variable.
  - **Thermal rockets:** I_sp ∝ √(T/M). Hydrogen at 2700–3000 K gives about 900–960 s. No thermal rocket beats this without fuel that survives higher temperatures.
  - **GCR shielding saturates:** dose flattens beyond about 20–30 g/cm² of aluminium, and even hydrogen-rich shields cut GCR dose by only about 25–40% at 20–30 g/cm². Time in deep space is the quantity that matters.
  - **Active GCR shielding is not viable.** Bending 10 GV particles needs a field–length product of about 33 T·m. A dipole (Störmer) shield that keeps them out of a 4 m radius needs about 50 T there and about 0.5 TJ of stored energy.
  - **Mars's CO₂ inventory:** about 20 mbar can be released. Terraforming would need new volatiles or engineered warming, not just liberation of Mars's own CO₂.
- **Engineering gaps** (the physics allows them; nobody has built them):
  - **MW-class space power:** α ≲ 5 kg/kWe for fast nuclear-electric propulsion. Today's systems are about 150 kg/kWe, and the radiator T⁴ law is the main lever.
  - **Landing 20–80 t on Mars.**
  - **NTP fuel lifetime:** hours at above 2700 K in hot H₂.
  - **Closed-loop food and the carbon loop** (§5).
  - **Fusion propulsion:** no propulsion device has made fusion; it is a physics gap as well.

## 3. Destinations compared
See [Planetary settlement and terraforming](../planetary-settlement-and-terraforming/README.md) for the sourced site table. In short:

| Site | For | Against |
|---|---|---|
| **Mars** | the best resources (ice, CO₂, N₂) and a day close to Earth's | the hardest landing; 0.6 kPa; perchlorate; a third of the deep-space radiation |
| **Moon** | close, polar ice (amount uncertain) | dose about 1.4 mSv/d at solar minimum unless buried; 29.5-day nights away from the poles |
| **Venus clouds (50–55 km)** | Earth-like pressure, temperature and gravity; sea-level-like shielding | no water; acid clouds; nothing solid |
| **Rotating habitats** | chosen gravity, continuous sunlight | every tonne of shielding imported (about 10 t m⁻² for Earth-equivalent) |

## 4. When to go: windows, dose and the solar cycle (S0–S2)
- **Windows (S0):**
  - A Lambert solver on JPL ephemerides reproduces the minimum C3 values in NASA's 2026–2045 handbook (Burke et al. 2010) to within about 1%. The exception is the 2026 type-I minimum, which differs by 3.7% because it sits at a ridge in transfer angle.
  - For 2035–2039 our minima match the dates in the DRA 5.0 Addendum's Table 4-4. The dates printed in the handbook are 64–82 days earlier, so they appear shifted.
  - Minimum C3: 9.2 (2026), 9.0 (2028), 8.2 (2031), 7.7 (2033), 10.3 (2035), 14.8 (2037), 12.2 (2039), 9.8 (2041).
- **Cosmic-ray forecasting (S1, pre-registered, refereed):**
  - Next year's modulation potential follows last year's value plus the sunspot trend. Over 1970–2025 that beats persistence in 44 of 56 years (skill 0.46), and in 42 of 56 on the recommended Usoskin-2017 series (skill 0.45).
  - **Not the first such test:** Mishra & Tyagi (2026) scored monthly neutron-monitor forecasts against persistence and found no significant skill at 12 months. S1 is a narrower, annual-mean result.
  - **Late frozen prediction for 2026:** 847 ± 107 MV, down from 995 MV in 2025.
  - It forecasts one year ahead only. Planning a 2.5-year mission rests on solar-cycle scenarios (S2), which S1-type forecasts can check year by year.
- **Dose by window (S2, model study, revised):**
  - **Basis:** galactic cosmic rays only; point dose equivalent from Guo et al.'s MSL-calibrated relations on the Usoskin-2017 φ scale; odd-cycle solar analogues; a Monte Carlo over model uncertainties.
  - **180-day legs, MSL-like shielding, central values:**

    | Window | 2026 | 2028/29 | 2031 | 2033 | 2035 | 2037 | 2039 | 2041 |
    |---|---|---|---|---|---|---|---|---|
    | Dose (mSv) | 718 | 875 | 967 | 786 | 747 | 865 | 957 | 978 |

  - **The cheapest option per mSv is 2035 with 150-day legs:** 679 mSv (5–95% range 492–832) at 7.1 km/s and a 12.7 km/s Earth entry. With 20 g/cm² of extra polyethylene it is 522 mSv (373–652), and the shielded dose stays below 600 mSv in 86% of the Monte Carlo draws.
  - **2033 with 150-day legs** is close: 714 mSv at 6.9 km/s.
  - **Opposition-class missions** (S0b, refereed; Venus swing-by home, 30–60 days at Mars), compared like for like at the same 13 km/s Earth-entry cap:
    - in the poor windows (2026, 2028/29, 2039, 2041) they give 20–26% less GCR dose, for 4–11 km/s more Δv and a pass 0.55–0.63 AU from the Sun (2.5–3.3× the 1 AU solar-particle fluence);
    - in 2033 and 2035 they buy almost nothing (−1% to −6%);
    - in 2031 and 2037 there is no practical inbound-swing-by option. An *outbound* Venus swing-by (S0c) serves both: 2031 at 10.1 km/s for 14% less dose, and 2037 at 12.3 km/s for 22% less, both passing 0.51–0.55 AU from the Sun.
  - **Prior art:** Zhang et al. (2026) find, over historical solar cycles, that missions at solar maximum receive 30–55% less GCR dose. What S2 adds is the window-by-window, ephemeris-exact trade and the forward projection.
  - **The solar-particle-event side of the trade (S2b, revised):** mapped onto cycles 21–24, the 2033 and 2035 missions spend their surface stays near the expected cycle-26 maximum and meet the most events there: 2.5–4.3 events ≥1000 pfu, against 0–1.8 in the other windows. In cruise the windows do not separate cleanly (2035: 2 of 3 analogues have a ≥1000 pfu event; 2031: 1 of 4). A storm shelter is required in every window.
  - **Solar particle events are excluded from the dose numbers above.** They are more frequent at solar maximum. NASA's design requirement is the October 1989 events shielded to below 250 mSv; for missions over 6 months OCHMO recommends at least 20 g/cm² of hull plus about 10 cm water-equivalent of storm shelter for a centennial event.
- ***(Plan choice)*:** treat **2035** as the first crewed window. Use 2028/29 and 2031 for cargo and pre-deployed propellant production, then fly crew in 2033 or 2035. The dose argument favours 2035; the schedule argument favours 2033.

## 5. Living there: life support, resources and power
Details and sources are in [Life support and in-situ resources](../life-support-and-in-situ-resources/README.md).

- **Daily needs per person:** 0.9 kg of O₂, 0.8 kg of dry food (12.8 MJ) and 3–9 kg of water; about 1.1 kg of CO₂ produced (NASA BVAD Rev2, 2022). With nothing recycled, a four-person, 900-day mission needs about 26 t. Of that, food is 8.6 t, at 2.4 kg per person-day packaged. *Established.*
- **Closure:**
  - **Water:** ISS reached 98% recovery.
  - **Oxygen:** a Sabatier reactor that gets its hydrogen only from the electrolyser recovers at most about 50% of the O₂ (own stoichiometry). Bosch reactors or methane pyrolysis could approach 75–100%.
  - **Food:** cannot be closed without photosynthesis. Lunar Palace 1 regenerated 55% of its food over 105 days.
  - **The failure mode:** Biosphere 2 lost a third of its O₂ to an unplanned carbon sink.
- **Oxygen and propellant from Mars's air:** demonstrated at small scale.
  - MOXIE made 122 g of O₂ at up to about 12 g/h and ≥98% purity, over 16 runs and across seasons (Hoffman et al. 2022, 2023).
  - An ascent vehicle needs about 31 t of O₂, so the plant must be about 200× MOXIE and run for about 500 days at roughly 25 kW.
  - Real plants need about 10 kWh/kg O₂, against a thermodynamic minimum of about 5. *Established (demonstration) / current research (scale).*
- **Power is the binding resource.**
  - NASA's Mars studies settled on about 40 kWe for 4–6 crew, roughly 7–10 kWe per person, mostly for propellant production.
  - Growing a full diet under LEDs needs another 11–37 kWe per person (own calculation from BVAD yields).
  - Fission surface power today is about 150 kg/kWe (Kilopower and Fission Surface Power class), so a 100-person settlement growing its own food would need several MWe.
  - *(Plan choice):* early missions carry their food and fly fission units for in-situ propellant; settlements need sunlit greenhouses, buried or under aerogel.
- **What a base must import (S8, model study; plant mass only, greenhouse structure excluded):**
  - Shipping everything costs about 1.2 t per person-year.
  - With 98% water recovery and in-situ O₂ (about 0.2–0.4 kWe per person), food is about 96% of the remainder (~0.9 t).
  - Growing all food under LEDs (11 kWe per person) cuts imports to about 0.2 t per person-year with today's reactors and about 0.09 t at 50 kg/kWe. The lighting plant pays for itself in reactor mass after 1.9–6.4 years.
  - The open variable is greenhouse structural mass (`connections/frontier/results/S8-settlement-mass.md`).
- **Health:**
  - Microgravity costs about 1–1.5% of hip bone per month.
  - Nobody knows what 0.38 g does over years. The only orbital partial-gravity data are mice at 1/6 g.
  - Spin gravity at 2 rpm needs a 224 m radius for 1 g, or 85 m for 0.38 g.
  - *(Plan choice):* make a multi-year partial-gravity study (centrifuge in orbit or on the Moon) a gate for permanent settlement.

## 6. Terraforming and planetary protection
- **CO₂ inventory:** about 20 mbar can be released, warming Mars by less than 10 K. 1 bar and about 60 K would be needed (Jakosky & Edwards 2018). *Established.*
- **Engineered warming:**
  - silica aerogel: regional, about 50 K under 2–3 cm (Wordsworth et al. 2019);
  - nanorods: at least about 30 K globally from about 30 L/s of release (Ansari et al. 2024).
  - Both are *current research* (models and laboratory only).
- **Energy is not the limit:** subliming 1 bar of CO₂ takes about 4 years of the sunlight Mars absorbs. **Oxygen is:** 0.2 bar of O₂ needs about 10²⁵ J and burial of about 3×10¹⁷ kg of carbon. That is the same budget as Earth's own O₂ (see the [oxygen budget note](../../earth-atmosphere-and-climate-physics/oxygen-budget-and-deoxygenation/README.md)).
- **Planetary protection:** a warmed Mars is a planet-wide Special Region. *(Plan choice)*: native-life searches and Special-Region mapping come before any planet-scale experiment.

## 7. Beyond the Solar System
- **Laser-sail probes:** about 0.2c with a 4 m sail. The beam needs at least about 9×10¹² J per gram of probe. Arrival at Proxima Centauri takes about 21 years; flyby only (Parkin 2018). *Current research.*
- **Crewed ships at 0.1c:** a 10¹⁰ kg ship at 0.1c carries about 4.5×10²⁴ J of kinetic energy. That is several thousand years of today's world primary energy use, before the rocket-equation penalty. It also needs closed ecologies that work for centuries; Biosphere 2 lost a third of its O₂ in 16 months. *Speculative.*

## 8. Roadmap 2026–2050 *(plan choices, each gated on a physics result)*
| Phase | Years | Goal | Physics gate before the next phase |
|---|---|---|---|
| 1 | 2026–2030 | Robotic precursors: map Mars near-surface ice; demonstrate oxygen production at scale; first space fission, namely NASA's SR-1 Freedom (20 kWe closed-Brayton, HALEU, 12 kW Hall thruster, launch targeted late 2028 for a Mars flyby; [NASA mission page](https://www.nasa.gov/mission/space-reactor-1-freedom/)); lunar surface power, LR-1 (20 kWe, launch-ready December 2030; [ANS, 24 November 2026](https://www.ans.org/news/2026-11-24/article-8617/nasa-solicits-lunar-reactor-proposals/)) | ice table depth and purity at candidate sites; in-situ propellant plant at ≥ 1/10 scale; ≥ 1 year of reactor operation |
| 2 | 2028–2033 | Cargo windows (2028/29, 2031): land ≥ 20 t; pre-deploy propellant production and power | a ≥ 20 t landing with supersonic retropropulsion |
| 3 | 2033–2037 | First crews (2033 or 2035) on conjunction-class missions, with 150–180-day legs, storm shelters and regolith-covered habitats | projected GCR plus SPE effective dose within the career limit, using solar-cycle projections updated yearly (checked against S1-type annual forecasts) |
| 4 | 2037–2050 | Permanent base: ≥ 90% loop closure, local food, fission power at 100 kW+; health studies in 0.38 g | measured bone, muscle and eye outcomes in 0.38 g; no growing net import per person |
| — | ongoing | Planetary protection: search for native life; Special-Region maps | before any engineered warming experiment |

## 9. Research programme (S-series: this project's own tests, scored on public data)
| Test | Question | Status | Data |
|---|---|---|---|
| **S0** | Earth–Mars windows 2026–2042 and the Δv–transit-time trade | done; validated against Burke et al. 2010 | JPL Horizons |
| **S1** | Can annual cosmic-ray modulation be forecast a year ahead better than persistence? | **registered, run and refereed:** yes (skill 0.46; 0.45 on the recommended series). A monthly-resolution study found no significant 12-month skill (Mishra & Tyagi 2026). A1 (2026) late prediction frozen; A2 (2027) waits for Oulu's 2026 data | Oulu φ, SILSO |
| **S2** | Crew GCR dose by window and transit time | model study, revised after the referee (U17 φ scale, Monte Carlo, entry speeds) | S0, Guo et al. 2021, Oulu `Phi_Table_2017` |
| **S3** | How skilful are NOAA SWPC's day-1 proton-event probabilities in cycle 25? | **registered, run, refereed.** NOAA's event list is incomplete after 2013, so the forecasts were rescored on SWPC's own summaries. Event in progress: skill +0.44, ROC area 0.90, about 1.7× too high. New onsets: about 3× too high and about zero skill, rising to +0.09 after recalibration. **S3c** (registered, GOES-13/15 flux, refereed): proxy confirmed (κ = 0.86); in-progress skill +0.56 in 2010–2012. Post hoc, the proxy is SWPC's GOES-13 east sensor, and onset over-forecasting was much weaker in 2010–2012 than in 2013–2019. **S3d** (registered, 2026 out of sample, refereed): onsets 4.4× too high and not discriminated (ROC area 0.51); recalibration helps, and the older, more deflating fit beats a recent refit. **S3e:** over 2013–2026 the onset bias is about 3.07× with no detectable dependence on activity or phase; that rule is registered for a 2027 test | RSGA archives, SPE list, NCEI GOES |
| S4 *(proposed)* | Do SWIM ice-consistency maps predict where TGO-FREND neutron data and HiRISE fresh-crater ice show shallow ice? | to register | PDS/PSA |
| S5 *(proposed)* | Can a Mars general-circulation model's aerosol heating reproduce the 2018 global dust storm? This is the physics test behind nanoparticle warming. | to register | MCS, EMIRS, REMS |
| **S6** | Does S1's skill hold for monthly φ at 6, 12 and 24 months? | **registered, run, refereed:** yes over 1970–2025 (skill against persistence 0.24 / 0.36 / 0.50). Against climatology, skill falls with horizon (0.80 / 0.70 / 0.48). Over Mishra & Tyagi's span (targets 1996–2025) the 24-month skill is not significant (0.35 [−0.34, 0.65]), matching theirs; at 6–12 months S6 stays positive (0.28, 0.41) where theirs does not. S6b: tilt alone does not clearly beat persistence. A1 and A2 of S1 still pending | Oulu `Phi_Table_2017`, SILSO |
| **S0b / S2b** | Opposition-class missions; solar-particle-event exposure by window | model studies, both refereed and revised. Opposition class: 20–26% less GCR dose in poor windows for 4–11 km/s more and a 0.55–0.63 AU perihelion; no gain in 2033/35. **S0c** (refereed): an outbound Venus swing-by serves 2031 (10.1 km/s, −14%) and 2037 (12.3 km/s, −22%), where inbound swing-bys fail. SPEs: the surface stays of 2033/35 meet the most; a shelter is needed in every window | S0, SWPC |
| S7 *(proposed)* | Does MOXIE's O₂ output follow Faraday's law (ṅ = NI/4F) and the seasonal CO₂ density across all 16 runs? This calibrates scale-up. | to register | MOXIE telemetry on PDS |

## 10. Open problems the programme cannot settle
- **The cancer and non-cancer risk of HZE ions,** which decides how much dose is acceptable.
- **Long-term human health at 0.38 g.**
- **Whether Mars has native life.**
- **Cycle 26's amplitude**, which sets the 2035 dose; the analogue spread is about 30%.

## Sources (all verified)
- Gleeson & Axford (1968). "Solar Modulation of Galactic Cosmic Rays". *Astrophys. J.* 154, 1011. [doi:10.1086/149822](https://doi.org/10.1086/149822)
- McKay, Toon & Kasting (1991). "Making Mars habitable". *Nature* 352, 489. [doi:10.1038/352489a0](https://doi.org/10.1038/352489a0)
- Braun & Manning (2007). "Mars Exploration Entry, Descent, and Landing Challenges". *J. Spacecraft Rockets* 44, 310. [doi:10.2514/1.25116](https://doi.org/10.2514/1.25116)
- Durante & Cucinotta (2011). "Physical basis of radiation protection in space travel". *Rev. Mod. Phys.* 83, 1245. [doi:10.1103/RevModPhys.83.1245](https://doi.org/10.1103/RevModPhys.83.1245)
- Zeitlin et al. (2013). "Measurements of Energetic Particle Radiation in Transit to Mars on the Mars Science Laboratory". *Science* 340, 1080. [doi:10.1126/science.1235989](https://doi.org/10.1126/science.1235989)
- Hassler et al. (2014). "Mars' Surface Radiation Environment Measured with the Mars Science Laboratory's Curiosity Rover". *Science* 343, 1244797. [doi:10.1126/science.1244797](https://doi.org/10.1126/science.1244797)
- Slaba et al. (2017). "Optimal shielding thickness for galactic cosmic ray environments". *Life Sci. Space Res.* 12, 1. [doi:10.1016/j.lssr.2016.12.003](https://doi.org/10.1016/j.lssr.2016.12.003)
- Jakosky & Edwards (2018). "Inventory of CO2 available for terraforming Mars". *Nature Astronomy* 2, 634. [doi:10.1038/s41550-018-0529-6](https://doi.org/10.1038/s41550-018-0529-6)
- Parkin (2018). "The Breakthrough Starshot System Model". [arXiv:1805.01306](https://arxiv.org/abs/1805.01306)
- Iskra et al. (2019). "Experimental Investigation of the Delay Time in Galactic Cosmic Ray Flux in Different Epochs of Solar Magnetic Cycles: 1959 – 2014". *Solar Phys.* 294, 115. [doi:10.1007/s11207-019-1509-4](https://doi.org/10.1007/s11207-019-1509-4)
- Wordsworth, Kerber & Cockell (2019). "Enabling Martian habitability with silica aerogel via the solid-state greenhouse effect". *Nature Astronomy* 3, 898. [arXiv:1907.09089](https://arxiv.org/abs/1907.09089)
- Zeitlin et al. (2019). "Measurements of radiation quality factor on Mars with the Mars Science Laboratory Radiation Assessment Detector". *Life Sci. Space Res.* 22, 89. [doi:10.1016/j.lssr.2019.07.010](https://doi.org/10.1016/j.lssr.2019.07.010)
- Poston et al. (2020). "Results of the KRUSTY Nuclear System Test". *Nucl. Technol.* 206, S89. [doi:10.1080/00295450.2020.1730673](https://doi.org/10.1080/00295450.2020.1730673)
- Levchenko et al. (2020). "Perspectives, frontiers, and new horizons for plasma-based space electric propulsion". *Phys. Plasmas* 27, 020601. [doi:10.1063/1.5109141](https://doi.org/10.1063/1.5109141)
- Röstel et al. (2020). "Subsurface Radiation Environment of Mars and Its Implication for Shielding Protection of Future Habitats". *JGR Planets* 125, e2019JE006246. [doi:10.1029/2019JE006246](https://doi.org/10.1029/2019JE006246)
- Zhang et al. (2020). "First measurements of the radiation dose on the lunar surface". *Sci. Adv.* 6, eaaz1334. [doi:10.1126/sciadv.aaz1334](https://doi.org/10.1126/sciadv.aaz1334)
- Bain et al. (2021). "A Summary of National Oceanic and Atmospheric Administration Space Weather Prediction Center Proton Event Forecast Performance and Skill". *Space Weather* 19, e2020SW002670. [doi:10.1029/2020SW002670](https://doi.org/10.1029/2020SW002670)
- Dobynde et al. (2021). "Beating 1 Sievert: Optimal Radiation Shielding of Astronauts on a Mission to Mars". *Space Weather* 19, e2021SW002749. [doi:10.1029/2021SW002749](https://doi.org/10.1029/2021SW002749)
- Guo et al. (2021). "Radiation environment for future human exploration on the surface of Mars: the current understanding based on MSL/RAD dose measurements". *Astron. Astrophys. Rev.* 29, 8. [doi:10.1007/s00159-021-00136-5](https://doi.org/10.1007/s00159-021-00136-5)
- National Academies of Sciences, Engineering, and Medicine (2021). "Space Nuclear Propulsion for Human Mars Exploration". [doi:10.17226/25977](https://doi.org/10.17226/25977)
- National Academies of Sciences, Engineering, and Medicine (2021). "Space Radiation and Astronaut Health: Managing and Communicating Cancer Risks". [doi:10.17226/26155](https://doi.org/10.17226/26155)
- Usoskin et al. (2017). "Heliospheric modulation of cosmic rays during the neutron monitor era: Calibration using PAMELA data for 2006–2010". *J. Geophys. Res. Space Phys.* 122, 3875. [arXiv:1705.07197](https://arxiv.org/abs/1705.07197)
- Kingdon (2025). "3 months transit time to Mars for human missions using SpaceX Starship". *Sci. Rep.* 15, 17764. [doi:10.1038/s41598-025-00565-7](https://doi.org/10.1038/s41598-025-00565-7)
- Zhang et al. (2026). "The Constraint of Crewed Mars Missions Based on Current Radiation Dose Measurements". *Space Weather* 24, e2025SW004724. [doi:10.1029/2025SW004724](https://doi.org/10.1029/2025SW004724)
- Mishra & Tyagi (2026). "Cycle-Scale Forecasting of Galactic Cosmic Ray Intensity: A Skill Assessment and The Role of Recurrent Solar Wind Structure". Research Square preprint. [doi:10.21203/rs.3.rs-11453123/v1](https://doi.org/10.21203/rs.3.rs-11453123/v1)
- Ansari et al. (2024). "Feasibility of keeping Mars warm with nanoparticles". *Sci. Adv.* 10, eadn4650. [arXiv:2409.03925](https://arxiv.org/abs/2409.03925)
- Severinghaus et al. (1994). "Oxygen loss in Biosphere 2". *Eos* 75, 33. [doi:10.1029/94EO00285](https://doi.org/10.1029/94EO00285)
- Fu et al. (2016). "How to Establish a Bioregenerative Life Support System for Long-Term Crewed Missions to the Moon or Mars". *Astrobiology* 16, 925. [doi:10.1089/ast.2016.1477](https://doi.org/10.1089/ast.2016.1477)
- Hoffman et al. (2022). "Mars Oxygen ISRU Experiment (MOXIE)—Preparing for human Mars exploration". *Sci. Adv.* 8, eabp8636. [doi:10.1126/sciadv.abp8636](https://doi.org/10.1126/sciadv.abp8636)
- Hoffman et al. (2023). "18 Months of MOXIE (Mars oxygen ISRU experiment) operations on the surface of Mars - Preparing for human Mars exploration". *Acta Astronaut.* 210, 547. [doi:10.1016/j.actaastro.2023.04.045](https://doi.org/10.1016/j.actaastro.2023.04.045)
- **NASA reports without DOIs:**
  - Burke, Falck & McGuire (2010), NASA/TM-2010-216764, NTRS 20100037210.
  - Drake (ed.) (2009), *Human Exploration of Mars Design Reference Architecture 5.0*, NASA/SP-2009-566 and Addendum.
  - Robbins & Finger (1991), NASA CR-187154, NTRS 19910017902 (Rover/NERVA).
  - NASA OCHMO-TB-020 Rev E (2022), radiation protection technical brief.
  - NASA/TP-2015-218570/REV2 (2022), Life Support Baseline Values and Assumptions Document (BVAD), NTRS 20210024855.
- **News and agency pages** (fetched 19 December 2026):
  - Breaking Defense, "DARPA's DRACO nuclear propulsion project ROARs no more", 27 June 2025.
  - NASA, "Space Reactor-1 Freedom" mission page (updated 10 November 2026).
  - ANS Nuclear Newswire, "NASA solicits lunar reactor proposals", 24 November 2026.

## Referee round (18 December 2026) and what changed
- **Verdict:** "major revision". All fixes were applied on 19 December 2026.
- **S2 numbers:** recomputed on the correct φ scale (Usoskin et al. 2017, as used by Guo et al. 2021), with a three-point cruise fit, a Monte Carlo, entry speeds and the 2041 window. The headline is reframed from "within the limit" to "lowest GCR dose among Δv-cheap windows".
- **S1:** the novelty claim is narrowed (Mishra & Tyagi 2026), and the result is confirmed on the recommended φ series.
- **Current-events claims** are sourced to fetched pages (DRACO, SR-1 Freedom, LR-1).
- **Smaller fixes:**
  - Perseverance's landed mass;
  - round-trip Δv;
  - the surface dose rate on Guo's ⟨Q⟩;
  - the food-mass basis;
  - the assumptions behind the active-shield and interstellar figures;
  - the Phase-3 gate wording.

