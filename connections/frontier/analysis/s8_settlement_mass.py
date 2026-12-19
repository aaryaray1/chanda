"""S8 (model study, not registered): Mars-base import mass per person-year vs loop closure, food grown and power-plant specific mass."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
O2, FOOD_PACKED, WATER = 0.895, 2.39, 4.48
O2_REC = {"none": 0.0, "Sabatier (H2-limited)": 0.5, "Bosch / pyrolysis": 0.9}
WATER_REC = 0.98
LIGHT_KWE = (11.0, 37.0)
ISRU_KWH_PER_KG_O2 = 10.0
ALPHA = {"today (Kilopower/FSP class)": 150.0, "goal": 50.0}
LIFE_YR = 10.0
DAYS = 365.25


def budget(o2_rec, food_frac, alpha, light_kwe, o2_from_isru):
    o2_need = O2 * (1 - o2_rec) * DAYS
    water = WATER * (1 - WATER_REC) * DAYS
    food = FOOD_PACKED * (1 - food_frac) * DAYS
    p_light = light_kwe * food_frac
    p_isru = (o2_need * ISRU_KWH_PER_KG_O2 / (DAYS * 24)) if o2_from_isru else 0.0
    o2_import = 0.0 if o2_from_isru else o2_need
    plant = alpha * (p_light + p_isru) / LIFE_YR
    return dict(o2_import=round(o2_import), water_import=round(water), food_import=round(food), power_kwe=round(p_light + p_isru, 2),
                plant_amortised=round(plant), total=round(o2_import + water + food + plant))


rows = []
for an, a in ALPHA.items():
    for rn, r in O2_REC.items():
        for isru in (False, True):
            for ff in (0.0, 0.5, 1.0):
                for lk in LIGHT_KWE:
                    rows.append(dict(alpha=an, o2_recovery=rn, o2_from_isru=isru, food_grown=ff, light_kwe_full_diet=lk, **budget(r, ff, a, lk, isru)))
breakeven = {an: {f"{lk} kWe": round(lk * a / (FOOD_PACKED * DAYS), 1) for lk in LIGHT_KWE} for an, a in ALPHA.items()}
out = dict(label="model study (not a registered test)", assumptions=dict(
    o2_kg_per_day=O2, food_packaged_kg_per_day=FOOD_PACKED, water_kg_per_day_early_base=WATER, water_recovery=WATER_REC,
    led_lighting_kwe_per_person_full_diet=LIGHT_KWE, isru_kwh_per_kg_o2=ISRU_KWH_PER_KG_O2, power_plant_kg_per_kwe=ALPHA, plant_life_years=LIFE_YR,
    excluded="greenhouse structure, spares, crew time, consumables for plants (nutrients), ECLSS hardware, habitat power"),
    rows=rows, plant_life_years_needed_for_led_food_to_beat_shipped_food=breakeven,
    note_breakeven="years of reactor operation after which the lighting plant's mass is less than the packaged food it replaces (plant mass only; greenhouse structure excluded)")
(ROOT / "results" / "S8-settlement-mass.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
for r in rows:
    if r["light_kwe_full_diet"] == 11.0 or r["food_grown"] == 0.0:
        if r["light_kwe_full_diet"] == 37.0 and r["food_grown"] == 0.0:
            continue
        print(f"{r['alpha'][:5]:5s} O2rec={r['o2_recovery'][:8]:8s} isru={int(r['o2_from_isru'])} food={r['food_grown']:.1f} P={r['power_kwe']:5.2f} kWe | O2 {r['o2_import']:4d} water {r['water_import']:3d} food {r['food_import']:4d} plant {r['plant_amortised']:4d} | total {r['total']:4d} kg/person-yr")
print("reactor life (yr) needed for LED food to beat shipped food (plant mass only):", breakeven)
