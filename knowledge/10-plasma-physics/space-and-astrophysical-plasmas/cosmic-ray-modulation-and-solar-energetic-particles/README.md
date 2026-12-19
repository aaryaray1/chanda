---
title: Cosmic-ray modulation and solar energetic particles
summary: How the solar wind modulates galactic cosmic rays over the 11- and 22-year cycles and how flares and CME shocks accelerate solar energetic particles — Parker transport, force-field potential, drifts, neutron monitors, ground-level enhancements and forecasting.
query: solar modulation of cosmic rays; neutron monitor; solar energetic particles; ground level enhancement
---
# Cosmic-ray modulation and solar energetic particles
> [Plasma Physics](../../README.md) › [Space and astrophysical plasmas](../README.md) · Literature: [papers.md](papers.md)

**Scope.**
- **Galactic cosmic rays in the heliosphere:**
  - Parker's transport equation (diffusion, convection, adiabatic cooling, gradient and curvature drifts);
  - the force-field approximation and the modulation potential φ;
  - the 11-year cycle and the 22-year (Hale) polarity effect;
  - time lags behind solar activity.
- **Measuring modulation:** neutron monitors and their reconstructions of φ.
- **Solar energetic particles (SEPs):**
  - impulsive (flare) and gradual (CME-shock) events;
  - ground-level enhancements (GLEs);
  - extreme events in cosmogenic isotopes.
- **Forecasting** both kinds of radiation for spaceflight.

**Core ideas.**
- **Modulation is transport through a turbulent, expanding, magnetised wind.**
  - Outward convection and adiabatic cooling compete with inward diffusion, which sets how far below the local interstellar spectrum (LIS) the flux is held at 1 AU.
  - The force-field solution compresses all of this into one potential, φ ≈ (1/3)∫V/κ dr. It ranges from about 300–400 MV at solar minimum to over 1,000 MV at maximum.
  - The absolute scale of φ depends on the adopted LIS. The Usoskin et al. (2017) series (Vos & Potgieter LIS) runs about 100–130 MV higher near solar minimum than the older Burger-LIS series. Use one scale throughout.
- **Drifts make the cycle 22 years long.**
  - When A>0, positive particles enter over the poles, giving flat-topped neutron-monitor maxima (1976, 1997, 2020).
  - When A<0, they enter along the warped current sheet, giving sharp maxima that track its tilt (1965, 1987, 2009).
  - Cosmic rays lag sunspots by about 8 solar rotations on average, and longer in A<0 epochs.
- **SEPs come in two kinds.**
  - Gradual events come from diffusive shock acceleration at fast CMEs. They last days and dominate the fluence.
  - Impulsive events come from flare reconnection.
  - GLEs are the few events energetic enough (≳1 GeV) to raise ground neutron monitors. GLE 73–77 fell in cycle 25.
  - Tree rings record events larger than any in the space era (AD 774/775).
- **Forecasting:**
  - **GCR:** modulation can be forecast about a year ahead from persistence plus the sunspot trend. This project's pre-registered tests found skill against persistence over 1970–2025, but at 24 months only over the full span. Over 1996–2025 a monthly neutron-monitor study with heliospheric predictors found no significant skill, and at 24 months our model matches that null.
  - **SEPs:** day-ahead forecasts discriminate well but are biased high, especially for new events.
  - Both matter for crew-dose planning: see [Space radiation and crew protection](../../../11-interdisciplinary-physics/spaceflight-and-space-settlement/space-radiation-and-crew-protection/README.md).

**Key equations.**
- Parker transport for the phase-space density f(r, p, t), with solar-wind velocity **V**, diffusion tensor κ and drift velocity ⟨**v**_D⟩:
$$\frac{\partial f}{\partial t}=-(\mathbf V+\langle\mathbf v_D\rangle)\cdot\nabla f+\nabla\cdot(\kappa\cdot\nabla f)+\frac13(\nabla\cdot\mathbf V)\frac{\partial f}{\partial\ln p}$$
- Force-field solution, with kinetic energy per nucleon E, rest energy E_r and Φ = (Ze/A)φ:
$$J(E)=J_{\rm LIS}(E+\Phi)\,\frac{E(E+2E_r)}{(E+\Phi)(E+\Phi+2E_r)}$$

**Landmarks.**
- Parker (1965). "The passage of energetic charged particles through interplanetary space". *Planet. Space Sci.* 13, 9. [doi:10.1016/0032-0633(65)90131-5](https://doi.org/10.1016/0032-0633(65)90131-5)
- Gleeson & Axford (1968). "Solar Modulation of Galactic Cosmic Rays". *Astrophys. J.* 154, 1011. [doi:10.1086/149822](https://doi.org/10.1086/149822)
- Jokipii, Levy & Hubbard (1977). "Effects of particle drift on cosmic-ray transport. I. General properties, application to solar modulation". *Astrophys. J.* 213, 861. [doi:10.1086/155218](https://doi.org/10.1086/155218)
- Miyake et al. (2012). "A signature of cosmic-ray increase in AD 774–775 from tree rings in Japan". *Nature* 486, 240. [doi:10.1038/nature11123](https://doi.org/10.1038/nature11123)
- Potgieter (2013). "Solar Modulation of Cosmic Rays". *Living Rev. Sol. Phys.* 10, 3. [doi:10.12942/lrsp-2013-3](https://doi.org/10.12942/lrsp-2013-3)
- Usoskin et al. (2017). "Heliospheric modulation of cosmic rays during the neutron monitor era: Calibration using PAMELA data for 2006–2010". *J. Geophys. Res. Space Phys.* 122, 3875. [arXiv:1705.07197](https://arxiv.org/abs/1705.07197)
- Koldobskiy et al. (2022). "Time Lag Between Cosmic-Ray and Solar Variability: Sunspot Numbers and Open Solar Magnetic Flux". *Solar Phys.* 297, 38. [doi:10.1007/s11207-022-01970-1](https://doi.org/10.1007/s11207-022-01970-1)
- Väisänen et al. (2023). "Revised Reconstruction of the Heliospheric Modulation Potential for 1964–2022". *J. Geophys. Res. Space Phys.* 128, e2023JA031352. [doi:10.1029/2023JA031352](https://doi.org/10.1029/2023JA031352)
- Whitman et al. (2023). "Review of Solar Energetic Particle Prediction Models". *Adv. Space Res.* 72, 5161. [doi:10.1016/j.asr.2022.08.006](https://doi.org/10.1016/j.asr.2022.08.006)

**Open questions.**
- **Why A<0 lags are longer,** and how drift and diffusion share the 22-year effect (Thomas et al. argue part of it is the heliospheric field itself).
- **How high the cosmic-ray maximum will be at the cycle-25/26 minimum (~2030–31),** in an A<0 epoch after a strong cycle.
- **Days-ahead SEP prediction:** which CMEs make ≥100 MeV events at Earth, and why so many large flaring regions in cycle 25 did not.
- **Reconciling the reconstructions:** the φ series differ by their LIS (Burger 2000, Vos & Potgieter 2015) and calibration (PAMELA, AMS-02).

**See also.**
- [Solar wind and heliosphere](../solar-wind-and-heliosphere/README.md)
- [Astrophysical plasmas and shocks](../astrophysical-plasmas-and-shocks/README.md): diffusive shock acceleration of gradual SEPs.
- [Magnetospheres and space weather](../magnetospheres-and-space-weather/README.md)
- [Cosmic rays](../../../09-astrophysics-and-cosmology/high-energy-astrophysics-and-astroparticle/cosmic-rays/README.md)
- [Space radiation and crew protection](../../../11-interdisciplinary-physics/spaceflight-and-space-settlement/space-radiation-and-crew-protection/README.md)
