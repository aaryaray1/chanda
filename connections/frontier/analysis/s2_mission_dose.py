"""S2 (model study, not a registered test): GCR dose for conjunction-class Mars missions 2026-2043 by window and transit cap.
Revision 2 (2026-12-19, after referee): Usoskin et al. 2017 phi scale (as used by Guo et al. 2021), three-point cruise fit,
Monte Carlo over Guo's parameter errors, shielding-factor ranges and solar-cycle analogues, Earth-entry speeds."""
import argparse
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s1_gcr as s

ROOT = Path(__file__).resolve().parents[1]
U17 = ROOT / "data/s/phi_table_2017-2026-12-19.utf8.txt"
B00 = ROOT / "data/s/phi-2026-12-18.txt"
SILSO = ROOT / "data/s/silso-2026-12-18.txt"
WIN = ROOT / "results/S-mars-windows.json"
T25 = 2024.79
ANALOGS = (19, 21, 23)
CRUISE_PTS = ((350.0, 2.32, 0.22), (650.0, 1.55, 0.25), (1000.0, 0.97, 0.47))
SURF_A, SURF_B, SURF_Q = (19.8, 4.9), (118600.0, 2500.0), (2.4, 0.3)
SHIELD = {"cruise": (0.75, 0.65, 0.85), "surface": (0.80, 0.70, 0.90)}
LIMIT, NMC, SEED = 600.0, 4000, 20261219
G0, ISP = 9.80665e-3, 450.0


def parse_table(path: Path) -> dict:
    out = {}
    for ln in path.read_text(encoding="utf-8", errors="replace").splitlines():
        tok = ln.split()
        if len(tok) >= 13 and re.fullmatch(r"\d{4}", tok[0]):
            for m, t in enumerate(tok[1:13], 1):
                if re.fullmatch(r"\d+(?:\.\d+)?", t):
                    out[(int(tok[0]), m)] = float(t)
    return out


def decyear(jd):
    return 2000.0 + (jd - 2451544.5) / 365.25


def series(phi: dict):
    keys = sorted(phi)
    return np.array([y + (m - 0.5) / 12 for y, m in keys]), np.array([phi[k] for k in keys])


def b00_to_u17(u17: dict, b00: dict):
    k = sorted(set(u17) & set(b00))
    x, y = np.array([b00[q] for q in k]), np.array([u17[q] for q in k])
    p = np.polyfit(x, y, 2)
    return p, float(np.std(y - np.polyval(p, x))), len(k), (k[0], k[-1])


def cruise_fit(rng, n):
    x = np.array([1 / p for p, _, _ in CRUISE_PTS])
    out = np.empty((n, 2))
    for i in range(n):
        y = np.array([v + e * rng.standard_normal() for _, v, e in CRUISE_PTS])
        b, a = np.polyfit(x, y, 1)
        out[i] = a, b
    b0, a0 = np.polyfit(x, np.array([v for _, v, _ in CRUISE_PTS]), 1, w=1 / np.array([e for *_, e in CRUISE_PTS]))
    return out, (a0, b0)


def sums(f, t0, days):
    t = t0 + (np.arange(int(round(days))) + 0.5) / 365.25
    ph = f(t)
    return float(len(t)), float(np.sum(1 / ph))


def run(a):
    u17, b00, sn = parse_table(U17), s.parse_phi(B00), s.parse_silso(SILSO)
    mx = s.maxima(sn)
    tt, vv = series(u17)
    own = float(np.mean([v for t, v in zip(tt, vv) if -2.0 <= t - T25 <= 14 / 12]))
    scen, offs = {}, {}
    for k in ANALOGS:
        rel = float(np.mean([v for t, v in zip(tt, vv) if -2.0 <= t - mx[k] <= 14 / 12]))
        offs[k] = own - rel
        scen[k] = (lambda tk: (lambda t: np.interp(t - T25 + tk, tt, vv)))(mx[k])
        scen[f"{k}m"] = (lambda tk, o: (lambda t: np.interp(t - T25 + tk, tt, vv) + o))(mx[k], offs[k])
    rng = np.random.default_rng(SEED)
    ab, (a0, b0) = cruise_fit(rng, NMC)
    A = rng.normal(*SURF_A, NMC); B = rng.normal(*SURF_B, NMC); Q = rng.normal(*SURF_Q, NMC)
    fc = rng.uniform(*SHIELD["cruise"][1:], NMC); fs = rng.uniform(*SHIELD["surface"][1:], NMC)
    pick = rng.integers(0, len(ANALOGS), NMC)
    win = json.loads(WIN.read_text(encoding="utf-8"))["conjunction_class"]
    p_map, rms_map, n_map, span = b00_to_u17(u17, b00)
    mins = {k: float(np.min(vv[(tt > mx[k] + 4) & (tt < mx[k] + 9)])) for k in ANALOGS}
    msl = [u17[(2011, 12)]] + [u17[(2012, m)] for m in range(1, 8)]
    out = dict(label="model study (not a registered test); revision 2 after referee", phi_scale="Usoskin et al. 2017 (Vos & Potgieter 2015 LIS), Oulu Phi_Table_2017",
               cruise_model=dict(form="H = a + b/phi mSv/d, weighted fit through Guo et al. 2021 Table 2 (350, 650, 1000 MV)", a=a0, b=b0),
               surface_model="H = Q (A + B/phi) uSv/d, A = 19.8 +- 4.9, B = 118600 +- 2500, Q = 2.4 +- 0.3 (Guo et al. 2021 Eq. 1)",
               msl_consistency=dict(phi_u17_mean=float(np.mean(msl)), model=a0 + b0 / float(np.mean(msl)), measured="1.58 +- 0.22 (Zeitlin 2019); not independent of the fit"),
               b00_to_u17=dict(poly2=list(map(float, p_map)), rms=rms_map, n_months=n_map, span=[list(span[0]), list(span[1])]),
               analog_minimum_phi_u17=mins, cycle25_offsets=offs, missions=[])
    for m in win:
        t0 = decyear(m["depart_jd"]); t1 = t0 + m["out_d"] / 365.25; t2 = t1 + m["stay_d"] / 365.25
        per = {}
        for key, f in scen.items():
            c1 = [x + y for x, y in zip(sums(f, t0, m["out_d"]), sums(f, t2, m["back_d"]))]
            s1 = sums(f, t1, m["stay_d"])
            per[key] = (c1, s1)
        def dose(key, a_, b_, A_, B_, Q_):
            (cn, ci), (sn_, si) = per[key]
            return a_ * cn + b_ * ci, Q_ * (A_ * sn_ + B_ * si) / 1000
        cen = {str(k): [round(x) for x in dose(k, a0, b0, SURF_A[0], SURF_B[0], SURF_Q[0])] for k in scen}
        tot, sh = np.empty(NMC), np.empty(NMC)
        for i in range(NMC):
            c, su = dose(ANALOGS[pick[i]], ab[i, 0], ab[i, 1], A[i], B[i], Q[i])
            tot[i], sh[i] = c + su, c * fc[i] + su * fs[i]
        central = float(np.mean([sum(cen[str(k)]) for k in ANALOGS]))
        central_sh = float(np.mean([cen[str(k)][0] * SHIELD["cruise"][0] + cen[str(k)][1] * SHIELD["surface"][0] for k in ANALOGS]))
        rec = {k: m[k] for k in ("depart", "cap_d", "out_d", "stay_d", "back_d", "total_d", "dv_total", "v_entry_earth", "v_entry_mars")}
        rec.update(central=round(central), central_shielded=round(central_sh),
                   analogs={str(k): sum(cen[str(k)]) for k in ANALOGS}, analogs_matched={str(k): sum(cen[f"{k}m"]) for k in ANALOGS},
                   mc_5_50_95=[round(float(np.percentile(tot, q))) for q in (5, 50, 95)],
                   mc_shielded_5_50_95=[round(float(np.percentile(sh, q))) for q in (5, 50, 95)],
                   p_shielded_below_600=round(float(np.mean(sh < LIMIT)), 3), p_below_600=round(float(np.mean(tot < LIMIT)), 3),
                   surface_share=round(float(np.mean([cen[str(k)][1] / sum(cen[str(k)]) for k in ANALOGS])), 3),
                   mass_ratio_isp450=round(math.exp(m["dv_total"] / (G0 * ISP)), 2))
        out["missions"].append(rec)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"cruise a={a0:.3f} b={b0:.1f}; MSL U17 phi {out['msl_consistency']['phi_u17_mean']:.0f} -> {out['msl_consistency']['model']:.2f} mSv/d")
    print("B00->U17 poly2", [round(x, 6) for x in p_map], "rms", round(rms_map, 1), "n", n_map, "analog minima U17", {k: round(v) for k, v in mins.items()})
    print("depart     cap  dv    vE_Earth | central [analogs]        MC 5/50/95       | shielded central MC 5/50/95  P(sh<600) | m-ratio")
    for r in out["missions"]:
        print(f"{r['depart']} {r['cap_d']:3d} {r['dv_total']:5.2f} {r['v_entry_earth']:5.1f} | {r['central']:5d} {list(r['analogs'].values())} {r['mc_5_50_95']} | "
              f"{r['central_shielded']:4d} {r['mc_shielded_5_50_95']} {r['p_shielded_below_600']:.2f} | {r['mass_ratio_isp450']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "results" / "S2-mission-dose.json"))
    run(ap.parse_args())
