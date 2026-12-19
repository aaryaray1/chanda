---
title: Life support and in-situ resources
summary: Keeping people alive off Earth — closed-loop air, water and food mass balances, oxygen and propellant from local resources (MOXIE, water ice, Sabatier), power, and the physiology of low gravity.
query: bioregenerative life support; in situ resource utilization; Mars oxygen production; lunar regolith oxygen extraction
---
# Life support and in-situ resources
> [Interdisciplinary and Applied Physics](../../README.md) › [Spaceflight and space settlement](../README.md) · Literature: [papers.md](papers.md)

**Scope.**
- **Life support:** per-person mass and energy balances (NASA's BVAD); physico-chemical life support on ISS (water recovery, electrolysis, Sabatier); bioregenerative systems (BIOS-3, Lunar Palace 1) and their closure limits.
- **In-situ resource utilisation (ISRU):** solid-oxide CO₂ electrolysis (MOXIE), water-ice mining, Sabatier propellant, lunar regolith oxygen.
- **Power:** lighting and power for food.
- **Physiology physics constrains:** bone and muscle loss, the eye syndrome SANS, partial gravity, artificial gravity, habitat pressure and O₂ fraction.

**Core ideas.**
- **A person needs about 0.9 kg of O₂, 0.8 kg of dry food (12.8 MJ) and 3–9 kg of water a day, and produces about 1.1 kg of CO₂** (BVAD Rev2, 2022).
  - **Water and air are nearly closable.** ISS recycles 98% of its water. But a Sabatier reactor fed only by the oxygen electrolyser's hydrogen can recover at most about 50% of the O₂ from CO₂ (own calculation). Bosch reactors or methane pyrolysis would push that toward 75–100%.
  - **Food is the hard part.** Over a 900-day mission four crew need about 8.6 t of packaged food (2.4 kg per person-day), 3.2 t of O₂ and 14 t of water if nothing is recycled.
- **Oxygen from Mars's air has been demonstrated.**
  - MOXIE, a solid-oxide CO₂ electrolyser on Perseverance, ran 16 times. It made 122 g of O₂ in total, up to about 12 g/h, at ≥98% purity, across Martian seasons. Its output obeys Faraday's law: 10 cells at 2 A gave the 6 g/h predicted.
  - A crew ascent vehicle needs about 31 t of O₂ (plus about 9 t of CH₄). At 2–3 kg/h that is about 500 days of a plant of order 25 kW.
  - Thermodynamic minima are about 5 kWh per kg O₂, from either CO₂ or water. Real plants need about 10 kWh/kg.
- **Food grown under electric light is power-limited.**
  - Wheat under high light yields 56 g O₂ m⁻² d⁻¹, so about 11–16 m² supplies one person's oxygen.
  - A full diet needs about 40–65 m² per person, or 11–37 kWe of LED lighting.
  - That exceeds the ~7–10 kWe per person of a 40 kWe-class fission unit. Early missions carry their food; settlements need sunlit or hybrid greenhouses.
  - Mars's mean top-of-atmosphere sunlight is 586 W m⁻², and dust storms (optical depth up to about 8.5) can cut it for months.
  - Closed ecologies fail in subtle ways. Biosphere 2's O₂ fell from 21% to 14% in 16 months: soil respiration produced CO₂, and the concrete absorbed it.
- **Gravity is the great unknown.**
  - In microgravity bone is lost at about 0.9% per month (spine) and 1.4–1.5% per month (hip), alongside muscle loss and SANS.
  - Nothing is known about long stays at 0.38 g or 0.17 g. The only orbital partial-gravity data are from mice at 1/6 g, in which muscle was preserved but fibre type shifted (Hayashi et al. 2023).
  - Spin gravity needs r = g/ω²: 224 m for 1 g and 85 m for 0.38 g, at 2 rpm.

**Key equations.**
- Faraday's law for an electrolyser of N cells at current I, and the hydrogen-limited Sabatier closure (CO₂ + 4H₂ → CH₄ + 2H₂O, methane vented):
$$\dot n_{\rm O_2}=\frac{N I}{4F},\qquad \text{O}_2\ \text{recovered}\le\tfrac12\ \text{of that consumed}$$
- Spin gravity, and the inspired oxygen pressure at total pressure P and O₂ fraction f:
$$r=\frac{g_{\rm eff}}{\omega^2},\qquad p_{\rm O_2,insp}=f\,(P-p_{\rm H_2O,37^\circ C})$$
  - The 56.5 kPa, 34% O₂ exploration atmosphere gives 17.1 kPa, against 19.9 kPa at sea level. That eases prebreathing for a 29.6 kPa suit, at the cost of fire risk.

**Landmarks.**
- Severinghaus et al. (1994). "Oxygen loss in Biosphere 2". *Eos* 75, 33. [doi:10.1029/94EO00285](https://doi.org/10.1029/94EO00285)
- Lang et al. (2004). "Cortical and Trabecular Bone Mineral Loss From the Spine and Hip in Long-Duration Spaceflight". *J. Bone Miner. Res.* 19, 1006. [doi:10.1359/JBMR.040307](https://doi.org/10.1359/JBMR.040307)
- Clément, Bukley & Paloski (2015). "Artificial gravity as a countermeasure for mitigating physiological deconditioning during long-duration space missions". *Front. Syst. Neurosci.* 9, 92. [doi:10.3389/fnsys.2015.00092](https://doi.org/10.3389/fnsys.2015.00092)
- Fu et al. (2016). "How to Establish a Bioregenerative Life Support System for Long-Term Crewed Missions to the Moon or Mars". *Astrobiology* 16, 925. [doi:10.1089/ast.2016.1477](https://doi.org/10.1089/ast.2016.1477)
- Wheeler (2017). "Agriculture for Space: People and Places Paving the Way". *Open Agric.* 2, 14. [doi:10.1515/opag-2017-0002](https://doi.org/10.1515/opag-2017-0002)
- Schlüter & Cowley (2020). "Review of techniques for In-Situ oxygen extraction on the moon". *Planet. Space Sci.* 181, 104753. [doi:10.1016/j.pss.2019.104753](https://doi.org/10.1016/j.pss.2019.104753)
- Hayashi et al. (2023). "Lunar gravity prevents skeletal muscle atrophy but not myofiber type shift in mice". *Commun. Biol.* 6, 424. [doi:10.1038/s42003-023-04769-3](https://doi.org/10.1038/s42003-023-04769-3)
- Hoffman et al. (2022). "Mars Oxygen ISRU Experiment (MOXIE)—Preparing for human Mars exploration". *Sci. Adv.* 8, eabp8636. [doi:10.1126/sciadv.abp8636](https://doi.org/10.1126/sciadv.abp8636)
- Hoffman et al. (2023). "18 Months of MOXIE (Mars oxygen ISRU experiment) operations on the surface of Mars - Preparing for human Mars exploration". *Acta Astronaut.* 210, 547. [doi:10.1016/j.actaastro.2023.04.045](https://doi.org/10.1016/j.actaastro.2023.04.045)
- Technical report: NASA BVAD, *Life Support Baseline Values and Assumptions Document*, NASA/TP-2015-218570/REV2 (2022), NTRS 20210024855.

**Open questions.**
- **Human health at 0.38 g and 0.17 g over years,** and whether intermittent spin gravity is enough.
- **Closing the carbon loop for food at settlement scale:** crop yields, trace contaminants (ethylene and other volatile organics) and the reliability of closed ecologies.
- **Scaling solid-oxide CO₂ electrolysis about 200× beyond MOXIE,** for hundreds of days, through dust and seasons.
- **Lunar oxygen:** whether extraction from regolith (molten electrolysis, hydrogen reduction) beats mining polar ice. The ice inventory is uncertain by an order of magnitude.
- **Perchlorate and fine dust:** removal from mined water and exclusion from habitats. Toxicology limits lie outside physics.

**See also.**
- [Oxygen budget and deoxygenation](../../earth-atmosphere-and-climate-physics/oxygen-budget-and-deoxygenation/README.md): Biosphere 2 as a closed O₂ budget.
- [Surface science and catalysis](../../chemical-physics/surface-science-and-catalysis/README.md): Sabatier and Bosch catalysts.
- [Semiconductor devices and photovoltaics](../../applied-and-device-physics/semiconductor-devices-and-photovoltaics/README.md): solar power under Martian dust.
- [Planetary settlement and terraforming](../planetary-settlement-and-terraforming/README.md)
- [Nuclear reactors and energy](../../../07-nuclear-physics/applied-nuclear-physics/nuclear-reactors-and-energy/README.md): fission surface power.
