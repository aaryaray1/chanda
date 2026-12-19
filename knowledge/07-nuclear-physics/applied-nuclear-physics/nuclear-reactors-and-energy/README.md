---
title: Nuclear reactors and energy
summary: Fission reactors — chain reactions, the four/six-factor formula, moderation, reactor kinetics, reactor types, safety, fuel cycles and waste.
query: nuclear reactor physics; small modular reactor; neutron moderation
---
# Nuclear reactors and energy
> [Nuclear Physics](../../README.md) › [Applied nuclear physics](../README.md) · Literature: [papers.md](papers.md)

**Scope.** Criticality and $k_{\text{eff}}$, neutron life cycle, moderators (H₂O, D₂O, graphite), delayed neutrons and reactor periods, temperature feedback, LWR/PWR/BWR/CANDU, fast breeders, molten-salt and small modular reactors, decay heat (Fukushima), Chernobyl's positive void coefficient, spent fuel and transmutation, Oklo natural reactor.

**Core ideas.**
- A reactor is critical when each fission causes exactly one more on average.
- Delayed neutrons stretch the reactor time constant from ~$10^{-4}$ s to ~seconds–minutes, making control feasible.
- Negative temperature/void coefficients make reactors self-stabilizing; Chernobyl's RBMK lacked this at low power.
- **Space reactors trade efficiency for mass, and their mass is set by rejecting heat.**
  - KRUSTY (2018) ran a 1–5 kWt highly enriched uranium core with Stirling converters for 28 hours.
  - NASA's first fission spacecraft (SR-1 Freedom, 20 kWe closed-Brayton) and lunar surface reactor (LR-1, 20 kWe) target 2028–2030.
  - Today's systems are about 150 kg/kWe. Because radiated power goes as $\varepsilon\sigma T^4$, hotter conversion is the main way to cut radiator mass for MW-class nuclear-electric propulsion.
  - See [Rocket propulsion](../../../11-interdisciplinary-physics/spaceflight-and-space-settlement/rocket-propulsion/README.md).

**Key equations.**
$$P(t)\approx P_0e^{t/T},\ T\approx\frac{\beta-\rho}{\lambda\rho}\ (\rho<\beta),\qquad \rho=\frac{k-1}{k}$$

**Space-reactor landmark.** Poston et al. (2020). "Results of the KRUSTY Nuclear System Test". *Nucl. Technol.* 206, S89. [doi:10.1080/00295450.2020.1730673](https://doi.org/10.1080/00295450.2020.1730673)

**See also.** [Nuclear fission](../../nuclear-reactions-and-decays/nuclear-fission/README.md)
