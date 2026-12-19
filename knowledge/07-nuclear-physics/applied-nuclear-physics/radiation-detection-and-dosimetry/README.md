---
title: Radiation detection and dosimetry
summary: How ionizing radiation interacts with matter and how it is detected and quantified — gas, scintillation and semiconductor detectors; absorbed dose and radiation protection.
query: radiation detection; dosimetry; scintillation detector
---
# Radiation detection and dosimetry
> [Nuclear Physics](../../README.md) › [Applied nuclear physics](../README.md) · Literature: [papers.md](papers.md)

**Scope.** Photon interactions (photoelectric, Compton, pair production), charged-particle stopping and Bragg peak, neutron detection (³He, BF₃, scintillators), ionization chambers, proportional and Geiger counters, scintillators and photomultipliers/SiPMs, HPGe spectroscopy, Fano factor, dosimetry quantities (Gy, Sv, kerma), background radiation (~3 mSv/yr), ALARA.

**Core ideas.**
- Photon attenuation is exponential; dominant process depends on energy and $Z$.
- Energy resolution is limited by counting statistics of information carriers (better for semiconductors than scintillators).
- **Two ways of weighting dose.** For protection, *equivalent dose* weights absorbed dose by radiation type ($w_R=20$ for α particles), and *effective dose* also sums over organs with tissue weights. For a measured mixed field, *dose equivalent* weights by the LET-dependent quality factor $Q(L)$:
  - $Q = 1$ below 10 keV/µm, rising linearly to 30 at 100 keV/µm, then falling as $300/\sqrt{L}$ (ICRP 60).
  - The two weightings are not interchangeable. Comparing a space-radiation measurement (point dose equivalent) with an effective-dose limit carries roughly ±30% uncertainty.
- **Space dosimetry is dominated by heavy ions.**
  - GCR protons give most of the absorbed dose. Iron and other HZE ions (Q ≈ 25) give a large share of the dose equivalent.
  - MSL/RAD measured about 1.6–1.8 mSv/d in cruise and 0.64 mSv/d on Mars.
  - See [Space radiation and crew protection](../../../11-interdisciplinary-physics/spaceflight-and-space-settlement/space-radiation-and-crew-protection/README.md).

**Key equations.**
$$\frac{\sigma_E}{E}=2.355\sqrt{\frac{F\,w}{E}},\qquad \sigma_{\text{PE}}\propto\frac{Z^{4\text{–}5}}{E^{3.5}}$$

**Space-dosimetry landmark.** Durante & Cucinotta (2011). "Physical basis of radiation protection in space travel". *Rev. Mod. Phys.* 83, 1245. [doi:10.1103/RevModPhys.83.1245](https://doi.org/10.1103/RevModPhys.83.1245)

**See also.** [Particle detectors](../../../06-particle-physics/collider-and-experimental-particle-physics/particle-detectors-and-triggers/README.md) · [Radiation therapy](../../../11-interdisciplinary-physics/medical-physics/radiation-therapy/README.md) · [Space radiation and crew protection](../../../11-interdisciplinary-physics/spaceflight-and-space-settlement/space-radiation-and-crew-protection/README.md)
