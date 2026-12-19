---
title: Rocket propulsion
summary: How spacecraft change velocity — the rocket equation, chemical, nuclear thermal, electric and fusion propulsion, sails, and the power and mass limits that set trip times.
query: spacecraft propulsion; Hall thruster; ion thruster; nuclear thermal propulsion; solar sail
---
# Rocket propulsion
> [Interdisciplinary and Applied Physics](../../README.md) › [Spaceflight and space settlement](../README.md) · Literature: [papers.md](papers.md)

**Scope.**
- The rocket equation and staging.
- **Thermal rockets:** chemical, and nuclear thermal (NTP).
- **Electric propulsion:** Hall and gridded-ion thrusters, VASIMR and MPD thrusters. Solar- and nuclear-electric power limits.
- **Fusion propulsion concepts.**
- **Propellantless propulsion:** solar, magnetic, electric and laser sails.

**Core ideas.**
- **The rocket equation punishes Δv exponentially.**
  - A stage whose structure is a fraction ε of its loaded mass can never exceed $\Delta v=v_e\ln(1/\varepsilon)$: about 2.3 v_e at ε = 0.1.
  - Even infinite staging only softens the payload fraction to $e^{-\Delta v/[(1-\varepsilon)v_e]}$.
  - Every mission design is therefore a fight for exhaust velocity v_e.
- **Thermal rockets are limited by temperature and molecular mass:** $I_{sp}\propto\sqrt{T_c/M}$.
  - Chemical engines are fixed by combustion: LOX/LH₂ reaches about 450 s.
  - A reactor heating pure H₂ (M = 2) to about 2700 K reaches about 900 s. NERVA demonstrated 825 s at 334 kN in the 1960s: 20 reactor and 2 engine tests, about 17 h in total.
  - The limits are fuel temperature and hydrogen corrosion.
  - No NTP flight programme exists: DARPA ended DRACO in 2025, citing falling launch costs ([Breaking Defense, 27 June 2025](https://breakingdefense.com/2025/06/darpas-draco-nuclear-propulsion-project-roars-no-more/)). US effort moved to nuclear-electric demonstrators such as NASA's SR-1 Freedom (20 kWe, launch targeted late 2028; [NASA](https://www.nasa.gov/mission/space-reactor-1-freedom/)).
- **Electric propulsion is power-limited, not propellant-limited.** At fixed electrical power P, thrust is $F=2\eta P/v_e$, so high I_sp means low thrust.
  - The trip time is set by the power plant's specific mass α (kg/kW), through the characteristic velocity $v_{ch}=\sqrt{2\eta t/\alpha}$.
  - A ~100-day crewed Mars transit would need α ≲ 1 kg/kW and tens of MWe.
  - Today:
    - space fission systems are about 150 kg/kWe;
    - flown Hall thrusters reach about 4.5 kW (Psyche);
    - ground tests reach about 100 kW (the X3 nested Hall thruster).
  - So the gap is one to two orders of magnitude in both α and power. MW-class nuclear-electric power is radiator-limited: rejecting heat goes as T⁴, so hot power conversion is the main lever.
- **Fusion propulsion:**
  - D–³He makes few neutrons (0.5–7% of its power). But at equal plasma pressure it gives about 1% of D–T's power density.
  - No propulsion-oriented fusion device has produced fusion.
  - Design studies (Direct Fusion Drive) claim α ≈ 5.6 kg/kW at v_e ≈ 57 km/s.
- **Sails:**
  - Magnetic sails operate in a kinetic regime: their standoff distance is comparable to the ion inertial length, so MHD thrust estimates are optimistic.
  - Laser sails can push gram-scale probes to about 0.2c, but only as flybys.

**Key equations.**
- Rocket equation, and the payload fraction π_N of N equal stages with structure fraction ε:
$$\Delta v=v_e\ln\frac{m_0}{m_f},\qquad \pi_N=\Big[\frac{e^{-\Delta v/Nv_e}-\varepsilon}{1-\varepsilon}\Big]^N$$
- Ideal nozzle exhaust velocity, with chamber temperature T_c, molar mass M, heat-capacity ratio γ and nozzle-exit to chamber pressure ratio p_e/p_c:
$$v_e=\sqrt{\frac{2\gamma}{\gamma-1}\frac{R_uT_c}{M}\Big[1-(p_e/p_c)^{(\gamma-1)/\gamma}\Big]}$$
- Power-limited rocket (Stuhlinger). The payload fraction μ_L has an optimum v_e, and no payload is possible once Δv > 0.805 v_ch:
$$P=\frac{Fv_e}{2\eta},\qquad v_{ch}=\sqrt{\frac{2\eta t}{\alpha}},\qquad \mu_L=e^{-\Delta v/v_e}-\Big(\frac{v_e}{v_{ch}}\Big)^2\big(1-e^{-\Delta v/v_e}\big)$$

**Landmarks.**
- Zubrin & Andrews (1991). "Magnetic sails and interplanetary travel". *J. Spacecraft Rockets* 28, 197. [doi:10.2514/3.26230](https://doi.org/10.2514/3.26230)
- Janhunen (2004). "Electric Sail for Spacecraft Propulsion". *J. Propul. Power* 20, 763. [doi:10.2514/1.8580](https://doi.org/10.2514/1.8580)
- Goebel & Katz (2008). "Fundamentals of Electric Propulsion: Ion and Hall Thrusters". Wiley. [doi:10.1002/9780470436448](https://doi.org/10.1002/9780470436448)
- Razin et al. (2014). "A direct fusion drive for rocket propulsion". *Acta Astronaut.* 105, 145. [doi:10.1016/j.actaastro.2014.08.008](https://doi.org/10.1016/j.actaastro.2014.08.008)
- Boeuf (2017). "Tutorial: Physics and modeling of Hall thrusters". *J. Appl. Phys.* 121, 011101. [doi:10.1063/1.4972269](https://doi.org/10.1063/1.4972269)
- Poston et al. (2020). "Results of the KRUSTY Nuclear System Test". *Nucl. Technol.* 206, S89. [doi:10.1080/00295450.2020.1730673](https://doi.org/10.1080/00295450.2020.1730673)
- Levchenko et al. (2020). "Perspectives, frontiers, and new horizons for plasma-based space electric propulsion". *Phys. Plasmas* 27, 020601. [doi:10.1063/1.5109141](https://doi.org/10.1063/1.5109141)
- National Academies of Sciences, Engineering, and Medicine (2021). "Space Nuclear Propulsion for Human Mars Exploration". [doi:10.17226/25977](https://doi.org/10.17226/25977)
- Hall et al. (2021). "Performance and High-Speed Characterization of a 100-kW Nested Hall Thruster". *J. Propul. Power* 38, 40. [doi:10.2514/1.B38080](https://doi.org/10.2514/1.B38080)

**Open questions.**
- **Hall-thruster electron transport:** cross-field transport is anomalous and still not predicted from first principles.
- **MW-class space power at α ≲ 5 kg/kWe:** high-temperature conversion, radiators and reactor shielding.
- **NTP fuel:** carbide or CERMET fuel that survives hours above 2700 K in hot hydrogen; long-term LH₂ storage.
- **Magnetic-nozzle plume detachment** (VASIMR-type devices) has not been shown in space; claimed efficiencies exclude the RF conversion stage.
- **Fusion propulsion:** whether any compact, high-β concept (field-reversed configuration, pulsed magneto-inertial) can reach ignition at propulsion-relevant mass.

**See also.**
- [Trajectory design and interplanetary transfers](../trajectory-design-and-interplanetary-transfers/README.md)
- [Nuclear reactors and energy](../../../07-nuclear-physics/applied-nuclear-physics/nuclear-reactors-and-energy/README.md)
- [Electric propulsion](../../../10-plasma-physics/low-temperature-and-applied-plasmas/electric-propulsion/README.md)
- [Plasma discharges and processing](../../../10-plasma-physics/low-temperature-and-applied-plasmas/plasma-discharges-and-processing/README.md): E×B discharges and Child–Langmuir sheaths in thrusters.
- [Burning plasmas and ITER](../../../10-plasma-physics/magnetic-confinement-fusion/burning-plasmas-and-iter/README.md): D–³He fuel cycles.
- [Magnetospheres and space weather](../../../10-plasma-physics/space-and-astrophysical-plasmas/magnetospheres-and-space-weather/README.md): magsail standoff.
