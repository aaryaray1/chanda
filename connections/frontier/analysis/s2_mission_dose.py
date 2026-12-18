"""S2 (model study, not a registered test): GCR dose for conjunction-class Mars missions 2026-2042 by window and transit cap."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s1_gcr as s

ROOT = Path(__file__).resolve().parents[1]
PHI = ROOT / "data/s/phi-2026-12-18.txt"
SILSO = ROOT / "data/s/silso-2026-12-18.txt"
WIN = ROOT / "results/S-mars-windows.json"
T25 = 2024.79
ANALOGS = (19, 21, 23)

CRUISE_PTS = ((350.0, 2.32), (1000.0, 0.97))
SHIELD = {"cruise": (0.75, 0.65, 0.85), "surface": (0.80, 0.70, 0.90)}
LIMIT = 600.0


def cruise_coeffs():
    (p1, h1), (p2, h2) = CRUISE_PTS
    b = (h1 - h2) / (1 / p1 - 1 / p2)
    return h1 - b / p1, b


A_CR, B_CR = cruise_coeffs()


def h_cruise(phi):
    return A_CR + B_CR / phi


def h_surface(phi):
    return 2.4 * (19.8 + 118600.0 / phi) / 1000.0


def decyear(jd):
    return 2000.0 + (jd - 2451544.5) / 365.25


def scenario(phi, t_k, offset=0.0):
    keys = sorted(phi)
    tt = np.array([y + (m - 0.5) / 12 for y, m in keys])
    vv = np.array([phi[k] for k in keys])
    return lambda t: float(np.interp(t - T25 + t_k, tt, vv)) + offset


def dose(f, t0, days, rate):
    t = t0 + (np.arange(int(round(days))) + 0.5) / 365.25
    return float(sum(rate(f(x)) for x in t))


def mission(m, f):
    t0 = decyear(m["depart_jd"])
    t1 = t0 + m["out_d"] / 365.25
    t2 = t1 + m["stay_d"] / 365.25
    c = dose(f, t0, m["out_d"], h_cruise) + dose(f, t2, m["back_d"], h_cruise)
    su = dose(f, t1, m["stay_d"], h_surface)
    return c, su


def run():
    phi, sn = s.parse_phi(PHI), s.parse_silso(SILSO)
    mx = s.maxima(sn)
    win = json.loads(WIN.read_text(encoding="utf-8"))["conjunction_class"]
    rel = lambda t_k: np.mean([phi[(y, mm)] for y in range(int(t_k) - 2, int(t_k) + 2) for mm in range(1, 13) if (y, mm) in phi and -24 <= (y + (mm - .5) / 12 - t_k) * 12 <= 14])
    own = np.mean([phi[(y, mm)] for (y, mm) in phi if -24 <= (y + (mm - .5) / 12 - T25) * 12 <= 14])
    scen = {f"cycle{k}": scenario(phi, mx[k]) for k in ANALOGS}
    scen.update({f"cycle{k}_matched": scenario(phi, mx[k], own - rel(mx[k])) for k in ANALOGS})
    msl = [phi[(2011, 12)]] + [phi[(2012, mm)] for mm in range(1, 8)]
    out = dict(label="model study (not a registered test)", cruise_model=dict(a=A_CR, b=B_CR, form="H = a + b/phi mSv/d through Guo et al. 2021 Table 2 (350 MV: 2.32, 1000 MV: 0.97)"),
               surface_model="H = 2.4 (19.8 + 118600/phi) uSv/d (Guo et al. 2021 Eq. 1, <Q> = 2.4)",
               msl_check=dict(phi_mean_dec2011_jul2012=float(np.mean(msl)), model_cruise=h_cruise(float(np.mean(msl))), measured_2013=1.84, measured_2019_revision="1.58 +- 0.22"),
               cycle25_offsets={k: float(own - rel(mx[k])) for k in ANALOGS}, cycle_maxima=mx, missions=[])
    for m in win:
        rec = {k: m[k] for k in ("depart", "cap_d", "out_d", "stay_d", "back_d", "total_d", "dv_total")}
        doses = {}
        for name, f in scen.items():
            c, su = mission(m, f)
            doses[name] = dict(cruise=round(c), surface=round(su), total=round(c + su),
                               shielded=round(c * SHIELD["cruise"][0] + su * SHIELD["surface"][0]))
        raw = [doses[f"cycle{k}"]["total"] for k in ANALOGS]
        rec["doses"] = doses
        rec["total_mean_raw"], rec["total_range_raw"] = round(float(np.mean(raw))), [min(raw), max(raw)]
        rec["phi_mean_raw"] = round(float(np.mean([np.mean([scen[f"cycle{k}"](decyear(m["depart_jd"]) + d / 365.25) for d in range(0, int(m["total_d"]), 10)]) for k in ANALOGS])))
        out["missions"].append(rec)
    (ROOT / "results" / "S2-mission-dose.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"cruise model a={A_CR:.3f} b={B_CR:.1f}; MSL check phi={out['msl_check']['phi_mean_dec2011_jul2012']:.0f} -> {out['msl_check']['model_cruise']:.2f} mSv/d (measured 1.58+-0.22, 2019)")
    print("offsets matched:", {k: round(v) for k, v in out["cycle25_offsets"].items()})
    print("depart      cap  out/stay/back  total_d  dv   | phi  | dose raw mean [range]  matched-mean  shielded-mean (mSv)")
    for r in out["missions"]:
        mm = round(np.mean([r["doses"][f"cycle{k}_matched"]["total"] for k in ANALOGS]))
        sh = round(np.mean([r["doses"][f"cycle{k}"]["shielded"] for k in ANALOGS]))
        print(f"{r['depart']} {r['cap_d']:4d} {r['out_d']:4.0f}/{r['stay_d']:3d}/{r['back_d']:3.0f}   {r['total_d']:5d}  {r['dv_total']:5.2f} | {r['phi_mean_raw']:4d} | {r['total_mean_raw']:5d} {r['total_range_raw']}  {mm:5d}  {sh:5d}")


if __name__ == "__main__":
    run()
