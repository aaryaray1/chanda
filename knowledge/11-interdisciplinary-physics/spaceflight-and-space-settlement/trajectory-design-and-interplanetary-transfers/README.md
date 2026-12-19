---
title: Trajectory design and interplanetary transfers
summary: Getting between worlds — Δv budgets, Hohmann and Lambert transfers, launch windows and porkchop plots, gravity assists, aerocapture and entry, and low-energy transfers.
query: interplanetary trajectory design; Lambert problem; gravity assist trajectory; Mars aerocapture; low-thrust trajectory
---
# Trajectory design and interplanetary transfers
> [Interdisciplinary and Applied Physics](../../README.md) › [Spaceflight and space settlement](../README.md) · Literature: [papers.md](papers.md)

**Scope.**
- **Transfer planning:** patched conics and Δv budgets; Hohmann transfers and synodic periods; Lambert's problem and porkchop plots (type I and II); conjunction-class against opposition-class Mars missions.
- **Orbital manoeuvres:** the Oberth effect, gravity assists, low-thrust spirals, ballistic capture and invariant-manifold transfers, cyclers, constant-acceleration (brachistochrone) trajectories.
- **Atmospheric flight:** entry, descent and landing (EDL), and aerocapture.

**Core ideas.**
- **Earth to low orbit is about half of a Mars trip's total Δv.** Reaching LEO costs about 9.4 km/s.
  - **Conjunction class:** about 900 days in total, with a 450–550-day stay. NASA's DRA 5.0 puts its interplanetary Δv at 7 ± 1 km/s.
  - **Opposition class:** 500–650 days, a 30–90-day stay and usually a Venus swing-by. It costs 10 ± 3.7 km/s.
  - **The Hohmann reference:** C3 = 8.7 km² s⁻², 259 days, and 3.57 km/s from a 407 km parking orbit.
- **Launch windows recur every synodic period,** S = 780 days (2.135 yr). The windows also run through a ~15-year cycle, because 7S ≈ 8 Mars years.
  - **Why:** Mars's eccentricity (0.093) moves the arrival distance between 1.38 and 1.67 AU.
  - **The trade:** the 2031 and 2033 windows have the lowest launch energy (C3 7.7–8.2 km² s⁻²) but fast arrival (v∞ 4.4–5.5 km/s). The 2026, 2035, 2039 and 2041 windows arrive gently (v∞ 2.5–2.7 km/s), and 2037 is the most expensive (C3 14.8).
  - **Fast crossings:** cheap only in 2033–2035. A 150-day crossing each way costs 6.9–7.1 km/s in total there, against 10.3–11.4 km/s in 2026, 2028 and 2039 (`connections/frontier/results/S2-mars-mission-dose.md`).
- **Shorter transits cost steeply more Δv.** Even with circular coplanar orbits, cutting the time of flight from 259 to 180 to 120 to 90 days raises trans-Mars injection plus Mars capture from 4.5 to 5.5 to 8.8 to 12.7 km/s. The Mars entry speed rises from 5.6 to 10.8 km/s, beyond the ~9 km/s aerocapture limit.
  - The constant-acceleration "brachistochrone" needs Δv = 2√(ad). At 0.01 g over 0.52 AU that is a 21-day trip, but it needs about 4 kW of jet power per kilogram of ship.
- **Mars's atmosphere is the worst of both worlds for landing.** It is too thin for parachutes to slow heavy payloads, but thick enough to heat them.
  - Ballistic coefficients of 300–470 kg m⁻² stay hypersonic down to a few km altitude.
  - Landing the 40–80 t that crews need takes lifting entry plus supersonic retropropulsion from about Mach 2–3, costing 0.6–1.25 km/s.
  - The heaviest payload landed so far is about 1 t (the Perseverance rover, 1,025 kg).
- **Low-energy transfers** trade time and precision for Δv.
  - Ballistic capture at Mars starts millions of km out and beats a Hohmann capture for periapses above about 22,000 km.
  - Low-thrust spirals lose the Oberth bonus: Δv = v_c1 − v_c2, which is 7.7 km/s to escape from LEO against 3.2 km/s impulsively.

**Key equations.**
- Patched conics. The departure hyperbolic excess speed v_∞ of a Hohmann transfer between radii r₁ and r₂, its time of flight T_H, the launch energy C₃, and the burn at periapsis radius r_p (v_orb is the orbital speed there):
$$v_{\infty1}=\sqrt{\frac{\mu_\odot}{r_1}}\Big(\sqrt{\frac{2r_2}{r_1+r_2}}-1\Big),\quad T_H=\pi\sqrt{\frac{(r_1+r_2)^3}{8\mu_\odot}},\quad C_3=v_\infty^2,\quad \Delta v_{\rm burn}=\sqrt{v_\infty^2+\frac{2\mu}{r_p}}-v_{\rm orb}(r_p)$$
- Synodic period S, the turn angle δ of a gravity assist past a body of gravitational parameter μ, and Sutton–Graves stagnation-point heating (nose radius r_n; k = 1.90×10⁻⁴ kg^½ m⁻¹ for CO₂):
$$\frac1S=\frac1{T_\oplus}-\frac1{T_♂},\qquad \sin\frac{\delta}{2}=\Big[1+\frac{r_pv_\infty^2}{\mu}\Big]^{-1},\qquad \dot q_s\simeq k\sqrt{\rho/r_n}\,v^3$$

**This project's window map** (`connections/frontier/analysis/s_trajectories.py`): a Lambert solver on JPL Horizons ephemerides. Minimum-C3 Earth–Mars opportunities:

| Launch | Type | Time of flight | C3 (km² s⁻²) | Arrival v∞ (km/s) |
|---|---|---|---|---|
| 2026-10-31 | II | 293 d | 9.18 | 2.71 |
| 2028-11-30 | II | 315 d | 9.00 | 3.17 |
| 2031-02-23 | II | 320 d | 8.17 | 5.53 |
| 2033-04-29 | II | 274 d | 7.71 | 4.38 |
| 2035-06-24 | I | 195 d | 10.26 | 2.69 |
| 2037-09-08 | II | 398 d | 14.76 | 3.39 |
| 2039-09-26 | II | 358 d | 12.20 | 2.66 |
| 2041-10-21 | II | 316 d | 9.76 | 2.49 |

- The C3 values agree with NASA's handbook (Burke et al. 2010, NASA/TM-2010-216764) to within about 1%.
- For 2035–2039 the minima fall on dates 2–2.7 months later than the handbook prints, with the same C3. This was found independently with JPL mean elements, and DRA 5.0's own tables agree with the later dates, so the handbook's printed dates for those years appear shifted.

**Landmarks.**
- Belbruno & Miller (1993). "Sun-perturbed Earth-to-moon transfers with ballistic capture". *J. Guid. Control Dyn.* 16, 770. [doi:10.2514/3.21079](https://doi.org/10.2514/3.21079)
- Byrnes, Longuski & Aldrin (1993). "Cycler orbit between Earth and Mars". *J. Spacecraft Rockets* 30, 334. [doi:10.2514/3.25519](https://doi.org/10.2514/3.25519)
- Koon, Lo, Marsden & Ross (2000). "Heteroclinic connections between periodic orbits and resonance transitions in celestial mechanics". *Chaos* 10, 427. [doi:10.1063/1.166509](https://doi.org/10.1063/1.166509)
- Braun & Manning (2007). "Mars Exploration Entry, Descent, and Landing Challenges". *J. Spacecraft Rockets* 44, 310. [doi:10.2514/1.25116](https://doi.org/10.2514/1.25116)
- Korzun, Braun & Cruz (2009). "Survey of Supersonic Retropropulsion Technology for Mars Entry, Descent, and Landing". *J. Spacecraft Rockets* 46, 929. [doi:10.2514/1.41161](https://doi.org/10.2514/1.41161)
- Izzo (2015). "Revisiting Lambert's problem". *Celest. Mech. Dyn. Astron.* 121, 1. [arXiv:1403.2705](https://arxiv.org/abs/1403.2705)
- Topputo & Belbruno (2015). "Earth--Mars Transfers with Ballistic Capture". *Celest. Mech. Dyn. Astron.* 121, 329. [arXiv:1410.8856](https://arxiv.org/abs/1410.8856)
- Park et al. (2021). "The JPL Planetary and Lunar Ephemerides DE440 and DE441". *Astron. J.* 161, 105. [doi:10.3847/1538-3881/abd414](https://doi.org/10.3847/1538-3881/abd414)

**Open questions.**
- **Landing 20–80 t on Mars:** supersonic retropropulsion at human scale is not yet demonstrated, and Mars-density dispersions in dust storms narrow the aerocapture corridor.
- **Trajectory–dose co-design:** how far can the trajectory reduce crew dose? Options include faster transits, the choice of window and opposition-class legs that pass inside 0.7 AU, where solar-particle risk is higher.
- **Ballistic cyclers:** whether stable ones exist that are useful for crews, given that taxis must meet them at about 10 km/s.

**See also.**
- [Central forces and orbits](../../../01-classical-mechanics/newtonian-mechanics/central-forces-and-orbits/README.md)
- [Few-body and celestial mechanics](../../../01-classical-mechanics/newtonian-mechanics/few-body-and-celestial-mechanics/README.md)
- [Solar System dynamics](../../../09-astrophysics-and-cosmology/planetary-science-and-exoplanets/solar-system-dynamics/README.md)
- [Rocket propulsion](../rocket-propulsion/README.md)
- [Space radiation and crew protection](../space-radiation-and-crew-protection/README.md): transit time sets crew dose.
- [Reaction dynamics](../../chemical-physics/reaction-dynamics/README.md): invariant-manifold "bottlenecks" are transition states.
