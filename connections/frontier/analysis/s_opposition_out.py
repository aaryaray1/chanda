"""S0c (model study): opposition-class Mars missions 2026-2041 with an outbound Venus swing-by (Earth-Venus-Mars, stay, direct return), S0b's rules."""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s_trajectories as st
import s2_mission_dose as s2
import s_opposition as so

ROOT = Path(__file__).resolve().parents[1]
TEV, TVM, TME = np.arange(60.0, 251.0, 5.0), np.arange(60.0, 301.0, 5.0), np.arange(60.0, 301.0, 5.0)
nrm = lambda x: np.linalg.norm(x, axis=1)


def outbound(e, v, m, jd_c):
    T0, A, B = np.meshgrid(np.arange(jd_c - 500, jd_c + 201, 4.0), TEV, TVM, indexing="ij")
    T0, A, B = T0.ravel(), A.ravel(), B.ravel()
    w1, w2, re_, vh1, rv = so.legs(e, v, T0, A)
    u1, u2, rv2, vh2, rm = so.legs(v, m, T0 + A, B)
    ok, dfb = so.flyby(w2, u1)
    dep = st.depart_dv(nrm(w1), st.R_E + 400.0)
    cap = st.capture_dv(nrm(u2), st.MU_M, st.R_M, 250.0, 33793.0)
    cost = np.where(ok, dep + dfb + cap, np.inf)
    good = np.isfinite(cost) & (cost < 25)
    rmin = np.minimum(so.arc_rmin(re_[good], vh1[good], rv[good]), so.arc_rmin(rv2[good], vh2[good], rm[good]))
    return dict(T0=T0[good], A=A[good], B=B[good], cost=cost[good], dep=dep[good], dfb=dfb[good], cap=cap[good], rmin=rmin)


def returns(m, e, t2s):
    T2, C = np.meshgrid(t2s, TME, indexing="ij"); T2, C = T2.ravel(), C.ravel()
    w1, w2, rm, vh, re_ = so.legs(m, e, T2, C)
    tei = st.capture_dv(nrm(w1), st.MU_M, st.R_M, 250.0, 33793.0)
    ventry = np.sqrt(nrm(w2) ** 2 + 2 * st.MU_E / (st.R_E + 125.0))
    rmin = so.arc_rmin(rm, vh, re_)
    shp = (len(t2s), len(TME))
    cost = np.where(ventry <= so.ENTRY_CAP, tei, np.inf).reshape(shp)
    pm, arg = cost.copy(), np.zeros(shp, dtype=int)
    for j in range(1, shp[1]):
        better = cost[:, j] < pm[:, j - 1]
        pm[:, j] = np.where(better, cost[:, j], pm[:, j - 1]); arg[:, j] = np.where(better, j, arg[:, j - 1])
    return pm, arg, ventry.reshape(shp), rmin.reshape(shp)


def run(a):
    cache = Path(a.cache)
    e, m, v = st.horizons("399", cache), st.horizons("499", cache), st.horizons("299", cache)
    con = json.loads((ROOT / "results/S-mars-windows.json").read_text(encoding="utf-8"))["earth_to_mars"]
    s2d = json.loads((ROOT / "results/S2-mission-dose.json").read_text(encoding="utf-8"))["missions"]
    s0b = {x["window"]: x for x in json.loads((ROOT / "results/S0b-opposition-class.json").read_text(encoding="utf-8"))["missions"]}
    u17 = s2.parse_table(s2.U17); sn = s2.s.parse_silso(s2.SILSO); mx = s2.s.maxima(sn)
    tt, vv = s2.series(u17)
    scen = {k: (lambda tk: (lambda t: np.interp(t - s2.T25 + tk, tt, vv)))(mx[k]) for k in s2.ANALOGS}
    a0, b0 = s2.cruise_fit(np.random.default_rng(1), 1)[1]
    out = dict(label="model study (not a registered test); S0b's rules with the Venus swing-by on the outbound leg",
               grid="departure window min-C3 date -500 to +200 d (4 d); Earth-Venus 60-250 d, Venus-Mars 60-300 d, Mars-Earth 60-300 d (5 d)",
               entry_cap_kms=so.ENTRY_CAP, missions=[])
    for w in con:
        c = w["min_c3_type2"]["launch"]
        y, mo, d = (int(x) for x in c.split("-"))
        jd_c = 367 * y - (7 * (y + (mo + 9) // 12)) // 4 + (275 * mo) // 9 + d + 1721013.5
        if jd_c + 200 + 250 + 300 + 60 + 300 > st.JD1 - 2:
            print(c, "skipped: ephemeris end", flush=True); continue
        ob = outbound(e, v, m, jd_c)
        best = {}
        for S in so.STAYS:
            t2 = ob["T0"] + ob["A"] + ob["B"] + S
            t2s = np.arange(t2.min(), t2.max() + 1, 1.0)
            pm, arg, ven, rmr = returns(m, e, t2s)
            ti = np.rint(t2 - t2s[0]).astype(int)
            for cap in so.CAPS:
                lim = cap - ob["A"] - ob["B"] - S
                ci = np.floor((lim - TME[0]) / 5.0).astype(int)
                okc = ci >= 0
                ci = np.clip(ci, 0, len(TME) - 1)
                tot = np.where(okc, ob["cost"] + pm[ti, ci], np.inf)
                k = int(np.argmin(tot))
                if not math.isfinite(tot[k]):
                    best[f"stay{S}_cap{cap}"] = None; continue
                j = arg[ti[k], ci[k]]; C = float(TME[j])
                bv = dict(depart=st.cal(ob["T0"][k]), depart_jd=float(ob["T0"][k]), earth_venus_d=float(ob["A"][k]), venus_mars_d=float(ob["B"][k]), stay_d=S, back_d=C,
                          total_d=float(ob["A"][k] + ob["B"][k] + S + C), dv_total=round(float(tot[k]), 2), dv_depart=round(float(ob["dep"][k]), 2),
                          dv_flyby=round(float(ob["dfb"][k]), 2), dv_capture=round(float(ob["cap"][k]), 2), dv_return=round(float(pm[ti[k], ci[k]]), 2),
                          v_entry_earth=round(float(ven[ti[k], j]), 2), perihelion_au=round(float(min(ob["rmin"][k], rmr[ti[k], j])), 3),
                          edge=bool(ob["T0"][k] <= jd_c - 496 or ob["T0"][k] >= jd_c + 196),
                          leg_at_bound=[nm for nm, val, grid in (("earth_venus", ob["A"][k], TEV), ("venus_mars", ob["B"][k], TVM), ("mars_earth", C, TME)) if val in (grid[0], grid[-1])])
                out_d = bv["earth_venus_d"] + bv["venus_mars_d"]
                t0 = s2.decyear(bv["depart_jd"]); t1 = t0 + out_d / 365.25; tb = t1 + S / 365.25
                doses = []
                for f in scen.values():
                    cn, ci_ = [x + yv for x, yv in zip(s2.sums(f, t0, out_d), s2.sums(f, tb, C))]
                    sn_, si = s2.sums(f, t1, S)
                    doses.append(a0 * cn + b0 * ci_ + 2.4 * (19.8 * sn_ + 118600 * si) / 1000)
                bv["dose_central"] = round(float(np.mean(doses))); bv["dose_analogs"] = [round(x) for x in doses]
                best[f"stay{S}_cap{cap}"] = bv
        inb = s0b.get(c, {})
        out["missions"].append(dict(window=c, outbound_swingby=best, inbound_swingby_s0b=inb.get("options"), conjunction_fastest_entry_le_13=inb.get("conjunction_fastest_entry_le_13")))
        print(c, "conj:", None if not inb.get("conjunction_fastest_entry_le_13") else {k: inb["conjunction_fastest_entry_le_13"][k] for k in ("cap_d", "dv_total", "dose_central")}, flush=True)
        for k_, b_ in best.items():
            ib = (inb.get("options") or {}).get(k_)
            print("   ", k_, "OUT", None if b_ is None else (b_["depart"], b_["total_d"], b_["dv_total"], b_["v_entry_earth"], b_["perihelion_au"], b_["dose_central"], "EDGE" if b_["edge"] else "", b_["leg_at_bound"]),
                  "| IN", None if ib is None else (ib["dv_total"], ib["perihelion_au"], ib["dose_central"]), flush=True)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", default=str(ROOT / "results" / "S0c-opposition-outbound.json"))
    run(ap.parse_args())
