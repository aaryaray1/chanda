"""S0b (model study): opposition-class Mars missions 2026-2041 with an inbound Venus swing-by, and their GCR dose (S2 model)."""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s_trajectories as st
import s2_mission_dose as s2

ROOT = Path(__file__).resolve().parents[1]
MU_V, R_V = 324858.592, 6051.8
STAYS = (30, 60)
ENTRY_CAP = 13.0


def interp(tab, jd):
    i = np.clip(np.searchsorted(tab[:, 0], jd) - 1, 0, len(tab) - 2)
    f = (jd - tab[i, 0]) / (tab[i + 1, 0] - tab[i, 0])
    return tab[i, 1:7] * (1 - f)[:, None] + tab[i + 1, 1:7] * f[:, None]


def legs(dep, arr, t_dep, tof):
    a, b = interp(dep, t_dep), interp(arr, t_dep + tof)
    v1, v2, _ = st.lambert(a[:, :3], b[:, :3], tof * st.DAY)
    return v1 - a[:, 3:], v2 - b[:, 3:]


def outbound(e, m, t0s, tofs):
    T0, T1 = np.meshgrid(t0s, tofs, indexing="ij")
    vi1, vi2 = legs(e, m, T0.ravel(), T1.ravel())
    dv = st.depart_dv(np.linalg.norm(vi1, axis=1), st.R_E + 400.0) + st.capture_dv(np.linalg.norm(vi2, axis=1), st.MU_M, st.R_M, 250.0, 33793.0)
    return T0.ravel(), T1.ravel(), dv


def inbound_venus(m, v, e, t2, tmv, tve):
    A, B = np.meshgrid(tmv, tve, indexing="ij")
    A, B = A.ravel(), B.ravel()
    T2 = np.full_like(A, t2)
    w1, w2 = legs(m, v, T2, A)
    u1, u2 = legs(v, e, T2 + A, B)
    vin, vout = np.linalg.norm(w2, axis=1), np.linalg.norm(u1, axis=1)
    rp = R_V + 300.0
    dfb = np.abs(np.sqrt(vout**2 + 2 * MU_V / rp) - np.sqrt(vin**2 + 2 * MU_V / rp))
    cosd = np.clip(np.sum(w2 * u1, axis=1) / (vin * vout), -1, 1)
    vmax = np.maximum(vin, vout)
    dmax = 2 * np.arcsin(1 / (1 + rp * vmax**2 / MU_V))
    ok = np.arccos(cosd) <= dmax
    tei = st.capture_dv(np.linalg.norm(w1, axis=1), st.MU_M, st.R_M, 250.0, 33793.0)
    ventry = np.sqrt(np.linalg.norm(u2, axis=1) ** 2 + 2 * st.MU_E / (st.R_E + 125.0))
    rmin = np.linalg.norm(interp(v, T2 + A)[:, :3], axis=1) / 1.495978707e8
    cost = np.where(ok & (ventry <= ENTRY_CAP), tei + dfb, np.inf)
    k = int(np.argmin(cost))
    return dict(tmv=float(A[k]), tve=float(B[k]), dv=float(cost[k]), dv_flyby=float(dfb[k]), v_entry=float(ventry[k]), r_venus_au=float(rmin[k]))


def run(a):
    cache = Path(a.cache)
    e, m, v = st.horizons("399", cache), st.horizons("499", cache), st.horizons("299", cache)
    con = json.loads((ROOT / "results/S-mars-windows.json").read_text(encoding="utf-8"))["earth_to_mars"]
    u17 = s2.parse_table(s2.U17); sn = s2.s.parse_silso(s2.SILSO); mx = s2.s.maxima(sn)
    tt, vv = s2.series(u17)
    scen = {k: (lambda tk: (lambda t: np.interp(t - s2.T25 + tk, tt, vv)))(mx[k]) for k in s2.ANALOGS}
    a0, b0 = s2.cruise_fit(np.random.default_rng(1), 1)[1]
    out = dict(label="model study (not a registered test)", flyby="Venus, powered at 300 km periapsis, turn-angle check with the larger v_inf", entry_cap_kms=ENTRY_CAP, missions=[])
    tmv, tve = np.arange(60.0, 301.0, 5.0), np.arange(60.0, 301.0, 5.0)
    ret_cache = {}
    for w in con:
        c = w["min_c3_type2"]["launch"]
        y, mo, d = (int(x) for x in c.split("-"))
        jd_c = 367 * y - (7 * (y + (mo + 9) // 12)) // 4 + (275 * mo) // 9 + d + 1721013.5
        t0s = np.arange(jd_c - 300, jd_c + 61, 4.0)
        T0, T1, dvo = outbound(e, m, t0s, np.arange(100.0, 301.0, 5.0))
        best = {}
        for S in STAYS:
            for cap in (500, 600, 700):
                bestv = None
                order = np.argsort(dvo)
                for k in order[:4000]:
                    t2 = float(T0[k] + T1[k] + S)
                    key = round(t2)
                    if key not in ret_cache:
                        ret_cache[key] = inbound_venus(m, v, e, float(key), tmv, tve)
                    r = ret_cache[key]
                    tot_d = T1[k] + S + r["tmv"] + r["tve"]
                    if not math.isfinite(r["dv"]) or tot_d > cap:
                        continue
                    dv = float(dvo[k] + r["dv"])
                    if bestv is None or dv < bestv["dv_total"]:
                        bestv = dict(depart=st.cal(T0[k]), depart_jd=float(T0[k]), out_d=float(T1[k]), stay_d=S, mars_venus_d=r["tmv"], venus_earth_d=r["tve"],
                                     total_d=float(tot_d), dv_total=round(dv, 2), dv_out=round(float(dvo[k]), 2), dv_return=round(r["dv"], 2),
                                     dv_flyby=round(r["dv_flyby"], 2), v_entry_earth=round(r["v_entry"], 2), r_venus_au=round(r["r_venus_au"], 3))
                if bestv:
                    t0 = s2.decyear(bestv["depart_jd"]); t1 = t0 + bestv["out_d"] / 365.25; t2 = t1 + S / 365.25; t3 = t0 + bestv["total_d"] / 365.25
                    doses = []
                    for k_, f in scen.items():
                        cn, ci = [x + yv for x, yv in zip(s2.sums(f, t0, bestv["out_d"]), s2.sums(f, t2, (t3 - t2) * 365.25))]
                        sn_, si = s2.sums(f, t1, S)
                        doses.append(a0 * cn + b0 * ci + 2.4 * (19.8 * sn_ + 118600 * si) / 1000)
                    bestv["dose_central"] = round(float(np.mean(doses)))
                    bestv["dose_analogs"] = [round(x) for x in doses]
                best[f"stay{S}_cap{cap}"] = bestv
        out["missions"].append(dict(window=c, options=best))
        print(c, {k: (None if b is None else (b["total_d"], b["dv_total"], b["v_entry_earth"], b["r_venus_au"], b.get("dose_central"))) for k, b in best.items()}, flush=True)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", default=str(ROOT / "results" / "S0b-opposition-class.json"))
    run(ap.parse_args())
