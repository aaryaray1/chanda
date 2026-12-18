---
title: Space radiation and crew protection
summary: The radiation hazard beyond Earth's magnetosphere — galactic cosmic rays and solar particle events, doses measured in cruise and on Mars and the Moon, shielding physics, risk limits and space-weather forecasting.
query: space radiation dosimetry; galactic cosmic ray shielding; solar particle event; astronaut radiation risk
---
# Space radiation and crew protection
> [Interdisciplinary and Applied Physics](../../README.md) › [Spaceflight and space settlement](../README.md) · Literature: [papers.md](papers.md)

**Scope.**
- **The radiation environments:** galactic cosmic rays (GCR) and their solar modulation; solar particle events (SPEs); trapped radiation belts.
- **Measured doses:** MSL/RAD in cruise and on Mars, and Chang'e-4 on the Moon.
- **Dosimetry:** absorbed dose, quality factor, dose equivalent, effective dose.
- **Shielding physics:** fragmentation, secondaries, hydrogenous materials, regolith, storm shelters; active magnetic shielding.
- **Risk limits:** NASA's career limit and the cancer, CNS and cardiovascular uncertainties.
- **Forecasting:** cosmic-ray modulation and SPE forecasts.

**Core ideas.**
- **GCR dominate a Mars mission's dose. They are hard to shield; SPEs are easy to shield.**
  - **Measured rates:**

    | Where | Dose-equivalent rate |
    |---|---|
    | MSL cruise, 2011–12 | 1.84 mSv/d (re-analysed: 1.58 ± 0.22) |
    | Mars surface (Gale crater) | 0.64 ± 0.12 mSv/d |
    | Lunar surface, deep solar minimum 2019 | 1.37 mSv/d |

  - **The limit:** NASA's career limit is 600 mSv effective dose (2022), and a ~900-day conjunction mission comes to about 0.5–1.3 Sv. Where in the solar cycle the mission flies matters as much as shielding.
- **Why GCR shielding saturates.**
  - Shielding first fragments the heavy (HZE) ions, which carry most of the dose equivalent (Fe has Q ≈ 25). It cannot range out GeV protons, whose range exceeds their nuclear interaction length (52 g cm⁻² in H₂, 107 in Al). Instead it converts them to neutrons and light ions.
  - So aluminium's dose curve flattens beyond about 20–30 g cm⁻² and then rises. 20–30 g cm⁻² cuts GCR effective dose by only about 25%.
  - Hydrogen is the best shield per gram: it has the most nuclei, no target fragments and no evaporation neutrons. For iron ions crossing 20 g cm⁻², about 8% survive in polyethylene against about 45% in aluminium.
- **SPE protons are soft.** A 100 MeV proton's range in water is about 8 g cm⁻². A ≥20 g cm⁻² hull plus about 10 g cm⁻² of water-equivalent shelter keeps a once-a-century event under the 250 mSv per-event limit.
  - Forecasting is the weak point. NOAA's ≥100 MeV warnings have a 53% probability of detection and a median lead time of 10 minutes.
- **Active magnetic shielding does not work for GCR.**
  - Deflecting 10 GV particles from a 4 m radius needs about 50 T and about 0.5 TJ of stored field energy.
  - It is feasible in principle against SEP protons (about 2 T·m), but water already does that job cheaply.
- **Solar modulation is forecastable a year ahead, and mission timing should use it.**
  - The force-field potential φ ranges from about 270 MV (2009) to about 1200 MV (1990–91). Mars-surface dose goes as (19.8 + 118,600/φ) µGy/d.
  - **This project's S1 test:** next year's φ follows last year's φ plus the sunspot trend. Forecasts beat persistence in 44 of 56 years, with 46% lower mean squared error (`connections/frontier/results/S1-gcr-modulation.md`).
  - **S2 study:** the 2035 Mars window, near the cycle-26 maximum, is the first window in which a ~900-day mission fits 600 mSv with modest added shielding. The 2031 window, at the expected A<0 cosmic-ray peak, is the worst (`connections/frontier/results/S2-mars-mission-dose.md`).

**Key equations.**
- ICRP-60 quality factor, as a function of LET L in keV/µm, and the dose equivalent H from absorbed dose D:
$$Q(L)=\begin{cases}1 & L<10\\ 0.32L-2.2 & 10\le L\le100\\ 300/\sqrt L & L>100\end{cases},\qquad H=\int Q(L)\,\frac{dD}{dL}\,dL$$
- Force-field modulation (Gleeson & Axford), with E_r the rest energy and J_LIS the local interstellar spectrum, and the rigidity cutoff for active shielding:
$$J(E)=J_{\rm LIS}(E+\Phi)\,\frac{E(E+2E_r)}{(E+\Phi)(E+\Phi+2E_r)},\quad \Phi=\frac{Ze}{A}\phi,\qquad BL\approx\frac{R}{c}=\frac{pc}{Zec}$$
- Bradt–Peters fragmentation cross-section, with r₀ = 1.3 fm and b ≈ 1:
$$\sigma\approx\pi r_0^2\,(A_p^{1/3}+A_t^{1/3}-b)^2$$

**Landmarks.**
- Gleeson & Axford (1968). "Solar Modulation of Galactic Cosmic Rays". *Astrophys. J.* 154, 1011. [doi:10.1086/149822](https://doi.org/10.1086/149822)
- Durante & Cucinotta (2011). "Physical basis of radiation protection in space travel". *Rev. Mod. Phys.* 83, 1245. [doi:10.1103/RevModPhys.83.1245](https://doi.org/10.1103/RevModPhys.83.1245)
- Zeitlin et al. (2013). "Measurements of Energetic Particle Radiation in Transit to Mars on the Mars Science Laboratory". *Science* 340, 1080. [doi:10.1126/science.1235989](https://doi.org/10.1126/science.1235989)
- Hassler et al. (2014). "Mars' Surface Radiation Environment Measured with the Mars Science Laboratory's Curiosity Rover". *Science* 343, 1244797. [doi:10.1126/science.1244797](https://doi.org/10.1126/science.1244797)
- Slaba et al. (2017). "Optimal shielding thickness for galactic cosmic ray environments". *Life Sci. Space Res.* 12, 1. [doi:10.1016/j.lssr.2016.12.003](https://doi.org/10.1016/j.lssr.2016.12.003)
- Iskra et al. (2019). "Experimental Investigation of the Delay Time in Galactic Cosmic Ray Flux in Different Epochs of Solar Magnetic Cycles: 1959 – 2014". *Solar Phys.* 294, 115. [doi:10.1007/s11207-019-1509-4](https://doi.org/10.1007/s11207-019-1509-4)
- Zhang et al. (2020). "First measurements of the radiation dose on the lunar surface". *Sci. Adv.* 6, eaaz1334. [doi:10.1126/sciadv.aaz1334](https://doi.org/10.1126/sciadv.aaz1334)
- Bain et al. (2021). "A Summary of National Oceanic and Atmospheric Administration Space Weather Prediction Center Proton Event Forecast Performance and Skill". *Space Weather* 19, e2020SW002670. [doi:10.1029/2020SW002670](https://doi.org/10.1029/2020SW002670)
- Guo et al. (2021). "Radiation environment for future human exploration on the surface of Mars: the current understanding based on MSL/RAD dose measurements". *Astron. Astrophys. Rev.* 29, 8. [doi:10.1007/s00159-021-00136-5](https://doi.org/10.1007/s00159-021-00136-5)
- Dobynde et al. (2021). "Beating 1 Sievert: Optimal Radiation Shielding of Astronauts on a Mission to Mars". *Space Weather* 19, e2021SW002749. [doi:10.1029/2021SW002749](https://doi.org/10.1029/2021SW002749)

**Open questions.**
- **The biological weight of HZE ions:** their RBE and quality factor, and hence the cancer risk itself. The central risk of exposure-induced death for a Mars mission may exceed 5%, with a large uncertainty.
- **Non-cancer risks:** CNS effects come from acute, high-dose-rate rodent studies. Cardiovascular risk is contested: Delp et al. 2016 against Elgart et al. 2018.
- **Cycle 26 and the next cosmic-ray maximum:** the amplitude of cycle 26, and how high GCR intensity will peak at the ~2031 A<0 minimum.
- **SEP forecasting:** days-ahead skill for ≥100 MeV events.
- **Shielding-code spread:** transport codes disagree by about 30% on dose behind thick hydrogenous and regolith shields, mostly over secondary neutrons.

**See also.**
- [Radiation detection and dosimetry](../../../07-nuclear-physics/applied-nuclear-physics/radiation-detection-and-dosimetry/README.md)
- [Cosmic rays](../../../09-astrophysics-and-cosmology/high-energy-astrophysics-and-astroparticle/cosmic-rays/README.md)
- [Solar wind and heliosphere](../../../10-plasma-physics/space-and-astrophysical-plasmas/solar-wind-and-heliosphere/README.md)
- [Magnetospheres and space weather](../../../10-plasma-physics/space-and-astrophysical-plasmas/magnetospheres-and-space-weather/README.md)
- [Radiation therapy](../../medical-physics/radiation-therapy/README.md): the same fragmentation tails and RBE questions arise in carbon-ion therapy.
- [Trajectory design and interplanetary transfers](../trajectory-design-and-interplanetary-transfers/README.md)
