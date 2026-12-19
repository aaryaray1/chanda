# S8 · What a Mars base must import per person per year (model study)

**Status:**
- **A labelled model study, not a registered test.** It is a mass-balance calculation from the life-support specialist's sourced inputs.
- **Code:** `../analysis/s8_settlement_mass.py`. **Output:** `S8-settlement-mass.json`.
- **Written:** 19 December 2026. **Not refereed.**

## Inputs (sources in `knowledge/11-interdisciplinary-physics/spaceflight-and-space-settlement/life-support-and-in-situ-resources/README.md`)
- **Daily needs per person** (NASA BVAD Rev2, 2022): 0.895 kg of O₂, 2.39 kg of packaged food, and 4.48 kg of water at an early base.
- **Water recovery:** 98% (ISS).
- **O₂ recovery from CO₂:**
  - 0% (none);
  - 50% (Sabatier, limited by hydrogen);
  - 90% (Bosch or methane pyrolysis, assumed).
- **In-situ O₂ (MOXIE-type):** about 10 kWh per kg.
- **Growing the full diet under LEDs:** 11–37 kWe per person.
- **Fission plant:** 150 kg/kWe (Kilopower/FSP class today) or 50 kg/kWe (a goal), amortised over a 10-year life.
- **Excluded:** greenhouse structure, spares, ECLSS hardware, habitat power, plant nutrients and crew time. These all favour the "grow it" cases, so read the import totals as lower bounds.

## Results (kg imported per person-year; LED food at the optimistic 11 kWe)
| Case | O₂ | Water | Food | Power plant (amortised) | Total |
|---|---|---|---|---|---|
| Ship everything, no O₂ recovery | 327 | 33 | 873 | 0 | **1,233** |
| Sabatier, food shipped | 163 | 33 | 873 | 0 | 1,069 |
| In-situ O₂, food shipped | 0 | 33 | 873 | 3–6 | ~910 |
| In-situ O₂, half the food grown (today's reactors) | 0 | 33 | 436 | 85 | 554 |
| In-situ O₂, all food grown (today's reactors) | 0 | 33 | 0 | 168 | **~200** |
| In-situ O₂, all food grown (50 kg/kWe) | 0 | 33 | 0 | 56 | **~90** |

- **Food dominates.** Once water is recycled (98%) and O₂ comes from Mars's CO₂, packaged food is about 96% of what is shipped: 873 of ~910 kg per person-year.
- **Oxygen is cheap to make locally.** A MOXIE-type plant at about 10 kWh/kg needs only about 0.2–0.4 kWe per person to supply all breathing O₂, about 3–6 kg of reactor per person-year. For breathing, in-situ O₂ beats both shipping and Sabatier recovery.
- **When growing food pays:** on reactor mass alone, LED-grown food beats shipped food once the plant has run for 1.9–6.4 years (11–37 kWe per person, today's 150 kg/kWe). At 50 kg/kWe that falls to 0.6–2.1 years.
  - Over a 10-year life, growing food saves 300–700 kg per person-year in power-plant terms.
  - Whether it saves mass overall depends on the greenhouse structure and spares, which are excluded here. These are the numbers to measure.
- **For a 100-person settlement:**
  - growing its food needs about 1.1–3.7 MWe for lighting alone, about 170–560 t of reactor at today's specific mass;
  - shipping that food would take about 87 t per year.
- **Implication for the roadmap:** early missions should ship food and make O₂ and propellant locally. Large greenhouses (lit by sun or LED) are the step that turns a base into a settlement, and their structural mass per m² is the key unknown.

## Caveats
- **Linear mass balance:** no failures or redundancy.
- **Optimistic LED figure:** 11 kWe per person is the low end (high-efficacy LEDs, efficient crops). Sunlit greenhouses could cut the power, but Mars dust storms (optical depth up to about 8.5) can dim sunlight for months.
- **ISRU energy at scale:** the 10 kWh/kg figure is an estimate from MOXIE scale-up studies, not a demonstrated value.
