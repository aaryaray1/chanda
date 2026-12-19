---
title: Electric propulsion
summary: Plasma thrusters for spacecraft — gridded ion engines, Hall thrusters, magnetoplasmadynamic and RF/magnetic-nozzle devices; the physics of thrust, specific impulse, efficiency, lifetime and anomalous electron transport.
query: Hall thruster; gridded ion thruster; magnetic nozzle; electric propulsion plasma
---
# Electric propulsion
> [Plasma Physics](../../README.md) › [Low-temperature and applied plasmas](../README.md) · Literature: [papers.md](papers.md)

**Scope.**
- **Electrostatic thrusters:** gridded ion engines and Hall (E×B) thrusters.
- **Electromagnetic thrusters:** magnetoplasmadynamic (MPD) thrusters, pulsed plasma thrusters, RF-heated magnetic-nozzle devices (helicon, VASIMR).
- **Shared physics:** ionisation cost, sheaths and Child–Langmuir limits, electron confinement and anomalous cross-field transport, plume neutralisation, erosion and lifetime.
- **System view:** power-limited operation, and the thrust–specific-impulse trade.

**Core ideas.**
- **A power-limited rocket trades thrust for exhaust speed.**
  - Electrical power P gives thrust F = 2ηP/v_e.
  - Example: a Hall thruster at 2,700 s and η ≈ 0.66 gives about 50 mN/kW; a gridded ion engine at 4,200 s and η ≈ 0.70 gives about 34 mN/kW.
  - The mission optimum for v_e is set by the power plant's specific mass (see [Rocket propulsion](../../../11-interdisciplinary-physics/spaceflight-and-space-settlement/rocket-propulsion/README.md)).
- **Gridded ion engines are space-charge-limited.**
  - The Child–Langmuir law caps the extracted current density, so thrust per unit area is F/A = (8/9)ε₀E² (about 8 N/m² at 1 kV/mm).
  - High voltage gives high I_sp but low thrust density.
- **Hall thrusters avoid the space-charge limit** by keeping the plasma quasi-neutral in an E×B channel.
  - Electrons are magnetised (gyroradius ≪ channel); ions are not (gyroradius ~ 1 m) and leave at nearly the full discharge voltage.
  - Electrons cross the field far faster than classical collisions allow. This anomalous transport is still not predicted from first principles, and it is the central physics problem of the device.
  - Status:
    - the highest-power flight systems run at a few kW (Psyche's SPT-140, up to 4.5 kW);
    - the 12 kW AEPS is in qualification;
    - nested laboratory thrusters (X3) have reached about 100 kW.
- **Electromagnetic and RF thrusters** promise higher power density.
  - MPD thrusters are limited by electrode erosion and "onset" instabilities.
  - Magnetic-nozzle devices (VASIMR) depend on plasma detaching from the nozzle field, which has not been demonstrated in space. Their quoted efficiencies exclude RF conversion losses.

**Key equations.**
- Thrust at fixed power, the Child–Langmuir current density for gap d and voltage V, and the Hall-thruster magnetisation ordering, with ρ the gyroradius and L the channel length:
$$F=\frac{2\eta P}{v_e},\qquad j_{\rm CL}=\frac{4\varepsilon_0}{9}\sqrt{\frac{2e}{M}}\,\frac{V^{3/2}}{d^2},\qquad \rho_e\ll L\ll\rho_i$$

**Landmarks.**
- Goebel & Katz (2008). "Fundamentals of Electric Propulsion: Ion and Hall Thrusters". Wiley. [doi:10.1002/9780470436448](https://doi.org/10.1002/9780470436448)
- Longmier et al. (2011). "VX-200 Magnetoplasma Thruster Performance Results Exceeding Fifty-Percent Thruster Efficiency". *J. Propul. Power* 27, 915. [doi:10.2514/1.B34085](https://doi.org/10.2514/1.B34085)
- Boeuf (2017). "Tutorial: Physics and modeling of Hall thrusters". *J. Appl. Phys.* 121, 011101. [doi:10.1063/1.4972269](https://doi.org/10.1063/1.4972269)
- Levchenko et al. (2020). "Perspectives, frontiers, and new horizons for plasma-based space electric propulsion". *Phys. Plasmas* 27, 020601. [doi:10.1063/1.5109141](https://doi.org/10.1063/1.5109141)
- Hall et al. (2021). "Performance and High-Speed Characterization of a 100-kW Nested Hall Thruster". *J. Propul. Power* 38, 40. [doi:10.2514/1.B38080](https://doi.org/10.2514/1.B38080)

**Open questions.**
- **Anomalous electron transport in Hall thrusters:** a predictive model from kinetic instabilities (electron-drift and lower-hybrid modes) rather than fitted coefficients.
- **Lifetime at high power:** magnetic shielding against channel erosion, and cathode wear.
- **Magnetic-nozzle detachment and overall efficiency** at 100 kW–MW scales.
- **MW-class power sources** with a low enough specific mass to make fast crewed nuclear-electric trips possible.

**See also.**
- [Plasma discharges and processing](../plasma-discharges-and-processing/README.md)
- [Single-particle motion and drifts](../../plasma-fundamentals/single-particle-motion-and-drifts/README.md): E×B drift, magnetic mirrors, μ-invariance in magnetic nozzles.
- [Rocket propulsion](../../../11-interdisciplinary-physics/spaceflight-and-space-settlement/rocket-propulsion/README.md)
