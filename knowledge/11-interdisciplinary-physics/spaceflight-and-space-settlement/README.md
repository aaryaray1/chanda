---
title: Spaceflight and space settlement
summary: The physics of leaving Earth and living elsewhere — rocket propulsion, interplanetary trajectories, space radiation and crew protection, life support and in-situ resources, and settling and terraforming other worlds.
query: spaceflight; space settlement
arxiv: physics.space-ph astro-ph.EP astro-ph.IM physics.app-ph
openalex_filter: primary_topic.field.id:22|19|31
---
# Spaceflight and space settlement

> Part of [Interdisciplinary and Applied Physics](../README.md) · Key reviews: [papers.md](papers.md) · Program: [interplanetary travel and settlement review and roadmap](reviews/interplanetary-travel-and-settlement-roadmap.md)

## Overview
Leaving Earth and living elsewhere is a chain of physical constraints, and each link sets the next:
- the rocket equation and the exhaust velocity of the propulsion fix the mass that can be moved;
- orbital mechanics fixes when and how fast it can travel;
- the transit time and the solar cycle fix the crew's radiation dose;
- the destination's gravity, atmosphere and volatiles fix what must be shipped and what can be made on site;
- planetary protection and the CO₂ inventory limit what can be changed.

The subfield draws on classical mechanics (orbits), plasma physics (thrusters, the heliosphere), nuclear physics (reactors, dosimetry), planetary science (destinations) and climate physics (terraforming).

## Topics
- [Rocket propulsion](rocket-propulsion/README.md): the rocket equation, chemical, nuclear thermal, electric and fusion propulsion, sails.
- [Trajectory design and interplanetary transfers](trajectory-design-and-interplanetary-transfers/README.md): Δv budgets, launch windows, Lambert and porkchops, gravity assists, entry and landing.
- [Space radiation and crew protection](space-radiation-and-crew-protection/README.md): cosmic rays and solar particle events, measured doses, shielding, risk limits, forecasting.
- [Life support and in-situ resources](life-support-and-in-situ-resources/README.md): closed-loop air, water and food; oxygen and propellant from local materials; power; low-gravity physiology.
- [Planetary settlement and terraforming](planetary-settlement-and-terraforming/README.md): the Moon, Mars, Venus's clouds, small bodies and rotating habitats; terraforming limits; planetary protection; interstellar prospects.

## Conceptual spine
1. **Momentum and energy (the rocket equation):** Δv costs propellant exponentially, so exhaust velocity and specific power are the master variables.
2. **Kepler and Lambert:** windows recur every 780 days, with a ~15-year cycle in their cost.
3. **Transit time sets dose,** through cosmic-ray flux modulated by the solar cycle.
4. **Mass balance:** life support, in-situ resources and power decide how much has to come from Earth.
5. **Planetary physics and policy:** atmospheres, volatiles and escape set what terraforming could do; planetary protection sets what it may do.

## Key equations
φ is the force-field modulation potential on the Usoskin et al. (2017) scale, which is the scale Guo et al. (2021) used. ⟨Q⟩ ≈ 2.4 on the Mars surface.
$$\Delta v=v_e\ln\frac{m_0}{m_f},\qquad v_{ch}=\sqrt{\frac{2\eta t}{\alpha}},\qquad \frac1S=\frac1{T_\oplus}-\frac1{T_♂},\qquad \dot H_{\rm Mars}\approx\langle Q\rangle\Big(19.8+\frac{118\,600}{\phi/\mathrm{MV}}\Big)\ \mu\mathrm{Gy\,d^{-1}},\qquad M_{\rm atm}=\frac{P}{g}4\pi R^2$$

## Landmark papers
- McKay, Toon & Kasting (1991). "Making Mars habitable". *Nature* 352, 489. [doi:10.1038/352489a0](https://doi.org/10.1038/352489a0)
- Braun & Manning (2007). "Mars Exploration Entry, Descent, and Landing Challenges". *J. Spacecraft Rockets* 44, 310. [doi:10.2514/1.25116](https://doi.org/10.2514/1.25116)
- Durante & Cucinotta (2011). "Physical basis of radiation protection in space travel". *Rev. Mod. Phys.* 83, 1245. [doi:10.1103/RevModPhys.83.1245](https://doi.org/10.1103/RevModPhys.83.1245)
- Zeitlin et al. (2013). "Measurements of Energetic Particle Radiation in Transit to Mars on the Mars Science Laboratory". *Science* 340, 1080. [doi:10.1126/science.1235989](https://doi.org/10.1126/science.1235989)
- Jakosky & Edwards (2018). "Inventory of CO2 available for terraforming Mars". *Nature Astronomy* 2, 634. [doi:10.1038/s41550-018-0529-6](https://doi.org/10.1038/s41550-018-0529-6)
- Levchenko et al. (2020). "Perspectives, frontiers, and new horizons for plasma-based space electric propulsion". *Phys. Plasmas* 27, 020601. [doi:10.1063/1.5109141](https://doi.org/10.1063/1.5109141)
- National Academies of Sciences, Engineering, and Medicine (2021). "Space Nuclear Propulsion for Human Mars Exploration". [doi:10.17226/25977](https://doi.org/10.17226/25977)
- Guo et al. (2021). "Radiation environment for future human exploration on the surface of Mars: the current understanding based on MSL/RAD dose measurements". *Astron. Astrophys. Rev.* 29, 8. [doi:10.1007/s00159-021-00136-5](https://doi.org/10.1007/s00159-021-00136-5)

## Open problems
- **Power and propulsion:** MW-class space power at α ≲ 5 kg/kWe, which would make fast nuclear-electric transits possible.
- **Mars landing:** putting 20–80 t on the surface (supersonic retropropulsion at human scale).
- **Radiation:** the cancer and non-cancer risk of HZE ions, which sets how much dose is acceptable.
- **Long-term health in partial gravity:** at 0.38 g and 0.17 g the effects are unknown.
- **Water on Mars and the Moon:** how much is accessible and in what form (ice table, mid-crust water, lunar cold traps).
- **Whether Mars has native life,** which must be settled before any planet-scale change.

## Connections
- **Classical mechanics:** [Central forces and orbits](../../01-classical-mechanics/newtonian-mechanics/central-forces-and-orbits/README.md) · [Few-body and celestial mechanics](../../01-classical-mechanics/newtonian-mechanics/few-body-and-celestial-mechanics/README.md)
- **Plasma physics:** [Solar wind and heliosphere](../../10-plasma-physics/space-and-astrophysical-plasmas/solar-wind-and-heliosphere/README.md) · [Plasma discharges and processing](../../10-plasma-physics/low-temperature-and-applied-plasmas/plasma-discharges-and-processing/README.md)
- **Nuclear physics:** [Radiation detection and dosimetry](../../07-nuclear-physics/applied-nuclear-physics/radiation-detection-and-dosimetry/README.md) · [Nuclear reactors and energy](../../07-nuclear-physics/applied-nuclear-physics/nuclear-reactors-and-energy/README.md)
- **Astrophysics:** [Astrobiology and habitability](../../09-astrophysics-and-cosmology/planetary-science-and-exoplanets/astrobiology-and-habitability/README.md) · [Cosmic rays](../../09-astrophysics-and-cosmology/high-energy-astrophysics-and-astroparticle/cosmic-rays/README.md)
- **Elsewhere in this field:**
  - [Oxygen budget and deoxygenation](../earth-atmosphere-and-climate-physics/oxygen-budget-and-deoxygenation/README.md): O₂ budgets in closed habitats and on terraformed Mars.
  - [Climate physics and radiative forcing](../earth-atmosphere-and-climate-physics/climate-physics-and-radiative-forcing/README.md): greenhouse and aerosol warming.
  - [Radiation therapy](../medical-physics/radiation-therapy/README.md): heavy-ion RBE.
