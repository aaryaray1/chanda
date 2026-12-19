"""S0b (model study, revision 2 after referee): opposition-class Mars missions 2026-2041 with an inbound Venus swing-by and their GCR dose (S2 model).
Fixes: arc perihelia, return chosen within the duration cap, turn-angle limit asin(1/e_in)+asin(1/e_out) with the flyby periapsis solved, wider departure grid,
like-for-like comparison with conjunction missions under the same Earth-entry cap."""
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
MU_V, R_V, AU = 324858.592, 6051.8, 1.495978707e8
STAYS, CAPS = (30, 60), (500, 600, 700)
ENTRY_CAP = 13.0


def interp(tab, jd):
    i = np.clip(np.searchsorted(tab[:, 0], jd) - 1, 0, len(tab) - 2)
    f = (jd - tab[i, 0]) / (tab[i + 1, 0] - tab[i, 0])
    return tab[i, 1:7] * (1 - f)[:, None] + tab[i + 1, 1:7] * f[:, None]


def arc_rmin(r1, v1, r2):
    h = np.cross(r1, v1); hn = np.linalg.norm(h, axis=1)
    ev = np.cross(v1, h) / st.MU_SUN - r1 / np.linalg.norm(r1, axis=1)[:, None]
    e = np.linalg.norm(ev, axis=1); p = hn**2 / st.MU_SUN
    def nu(r):
        c = np.sum(ev * r, axis=1) / (e * np.linalg.norm(r, axis=1))
        sgn = np.sign(np.sum(np.cross(ev, r) * h, axis=1))
        a = np.arccos(np.clip(c, -1, 1))
        return np.where(sgn >= 0, a, 2 * np.pi - a)
    n1, n2 = nu(r1), nu(r2)
    passes = n2 < n1
    return np.where(passes, p / (1 + e), np.minimum(np.linalg.norm(r1, axis=1), np.linalg.norm(r2, axis=1))) / AU


def legs(dep, arr, t_dep, tof):
    a, b = interp(dep, t_dep), interp(arr, t_dep + tof)
    v1, v2, _ = st.lambert(a[:, :3], b[:, :3], tof * st.DAY)
    return v1 - a[:, 3:], v2 - b[:, 3:], a[:, :3], v1, b[:, :3]


def flyby(vin_vec, vout_vec):
    vin, vout = np.linalg.norm(vin_vec, axis=1), np.linalg.norm(vout_vec, axis=1)
    dreq = np.arccos(np.clip(np.sum(vin_vec * vout_vec, axis=1) / (vin * vout), -1, 1))
    turn = lambda rp: np.arcsin(1 / (1 + rp * vin**2 / MU_V)) + np.arcsin(1 / (1 + rp * vout**2 / MU_V))
    rmin = R_V + 300.0
    ok = turn(np.full_like(vin, rmin)) >= dreq
    lo, hi = np.full_like(vin, math.log(rmin)), np.full_like(vin, math.log(1e8))
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        big = turn(np.exp(mid)) >= dreq
        lo, hi = np.where(big, mid, lo), np.where(big, hi, mid)
    rp = np.exp(lo)
    dv = np.abs(np.sqrt(vout**2 + 2 * MU_V / rp) - np.sqrt(vin**2 + 2 * MU_V / rp))
    return ok, dv


def inbound_grid(m, v, e, t2, tmv, tve):
    A, B = np.meshgrid(tmv, tve, indexing="ij"); A, B = A.ravel(), B.ravel()
    T2 = np.full_like(A, t2)
    w1, w2, rm, vh1, rv = legs(m, v, T2, A)
    u1, u2, rv2, vh2, re_ = legs(v, e, T2 + A, B)
    ok, dfb = flyby(w2, u1)
    tei = st.capture_dv(np.linalg.norm(w1, axis=1), st.MU_M, st.R_M, 250.0, 33793.0)
    ventry = np.sqrt(np.linalg.norm(u2, axis=1) ** 2 + 2 * st.MU_E / (st.R_E + 125.0))
    rmin = np.minimum(arc_rmin(rm, vh1, rv), arc_rmin(rv2, vh2, re_))
    cost = np.where(ok & (ventry <= ENTRY_CAP), tei + dfb, np.inf)
    f32 = lambda x: x.astype(np.float32)
    return dict(dur=f32(A + B), cost=cost, dfb=f32(dfb), ventry=f32(ventry), rmin=f32(rmin), tmv=f32(A), tve=f32(B))


def run(a):
    cache = Path(a.cache)
    e, m, v = st.horizons("399", cache), st.horizons("499", cache), st.horizons("299", cache)
    con = json.loads((ROOT / "results/S-mars-windows.json").read_text(encoding="utf-8"))["earth_to_mars"]
    s2d = json.loads((ROOT / "results/S2-mission-dose.json").read_text(encoding="utf-8"))["missions"]
    u17 = s2.parse_table(s2.U17); sn = s2.s.parse_silso(s2.SILSO); mx = s2.s.maxima(sn)
    tt, vv = s2.series(u17)
    scen = {k: (lambda tk: (lambda t: np.interp(t - s2.T25 + tk, tt, vv)))(mx[k]) for k in s2.ANALOGS}
    a0, b0 = s2.cruise_fit(np.random.default_rng(1), 1)[1]
    tmv, tve = np.arange(60.0, 301.0, 5.0), np.arange(60.0, 301.0, 5.0)
    out = dict(label="model study (not a registered test); revision 2 after referee",
               flyby="Venus, powered at periapsis; periapsis solved so the hyperbolic turn equals the required turn (>= 300 km altitude); turn limit asin(1/e_in)+asin(1/e_out)",
               entry_cap_kms=ENTRY_CAP, departure_grid="window min-C3 date -420 to +120 d, 4-d step; legs 100-300 d (out), 60-300 d (Mars-Venus, Venus-Earth), 5-d step",
               missions=[])
    for w in con:
        cache_ret = {}
        c = w["min_c3_type2"]["launch"]
        y, mo, d = (int(x) for x in c.split("-"))
        jd_c = 367 * y - (7 * (y + (mo + 9) // 12)) // 4 + (275 * mo) // 9 + d + 1721013.5
        T0, T1 = np.meshgrid(np.arange(jd_c - 420, jd_c + 121, 4.0), np.arange(100.0, 301.0, 5.0), indexing="ij")
        T0, T1 = T0.ravel(), T1.ravel()
        vi1, vi2, *_ = legs(e, m, T0, T1)
        dvo = st.depart_dv(np.linalg.norm(vi1, axis=1), st.R_E + 400.0) + st.capture_dv(np.linalg.norm(vi2, axis=1), st.MU_M, st.R_M, 250.0, 33793.0)
        order = np.argsort(dvo)
        best = {}
        for S in STAYS:
            for cap in CAPS:
                bv = None
                for k in order:
                    if bv is not None and dvo[k] >= bv["dv_total"]:
                        break
                    t2 = float(T0[k] + T1[k] + S)
                    if t2 not in cache_ret:
                        cache_ret[t2] = inbound_grid(m, v, e, t2, tmv, tve)
                    g = cache_ret[t2]
                    c_ = np.where(g["dur"] <= cap - T1[k] - S, g["cost"], np.inf)
                    j = int(np.argmin(c_))
                    if not math.isfinite(c_[j]):
                        continue
                    dv = float(dvo[k] + c_[j])
                    if bv is None or dv < bv["dv_total"]:
                        bv = dict(depart=st.cal(T0[k]), depart_jd=float(T0[k]), out_d=float(T1[k]), stay_d=S, mars_venus_d=float(g["tmv"][j]), venus_earth_d=float(g["tve"][j]),
                                  total_d=float(T1[k] + S + g["dur"][j]), dv_total=round(dv, 2), dv_out=round(float(dvo[k]), 2), dv_return=round(float(c_[j]), 2),
                                  dv_flyby=round(float(g["dfb"][j]), 2), v_entry_earth=round(float(g["ventry"][j]), 2), perihelion_au=round(float(g["rmin"][j]), 3),
                                  edge=bool(T0[k] <= jd_c - 416 or T0[k] >= jd_c + 116))
                if bv:
                    t0 = s2.decyear(bv["depart_jd"]); t1 = t0 + bv["out_d"] / 365.25; t2 = t1 + S / 365.25; t3 = t0 + bv["total_d"] / 365.25
                    doses = []
                    for f in scen.values():
                        cn, ci = [x + yv for x, yv in zip(s2.sums(f, t0, bv["out_d"]), s2.sums(f, t2, (t3 - t2) * 365.25))]
                        sn_, si = s2.sums(f, t1, S)
                        doses.append(a0 * cn + b0 * ci + 2.4 * (19.8 * sn_ + 118600 * si) / 1000)
                    bv["dose_central"] = round(float(np.mean(doses))); bv["dose_analogs"] = [round(x) for x in doses]
                best[f"stay{S}_cap{cap}"] = bv
        wy = int(c[:4])
        conj = [x for x in s2d if int(x["depart"][:4]) in (wy, wy + 1) and abs(int(x["depart"][:4]) - wy) <= 1 and x["v_entry_earth"] <= ENTRY_CAP]
        conj = [x for x in conj if abs((int(x["depart"][:4]) * 12 + int(x["depart"][5:7])) - (wy * 12 + int(c[5:7]))) <= 6]
        fast = min(conj, key=lambda x: x["cap_d"]) if conj else None
        ref = None if fast is None else dict(depart=fast["depart"], cap_d=fast["cap_d"], dv_total=fast["dv_total"], v_entry_earth=fast["v_entry_earth"], dose_central=fast["central"], total_d=fast["total_d"])
        out["missions"].append(dict(window=c, options=best, conjunction_fastest_entry_le_13=ref))
        print(c, "conj<=13:", None if ref is None else (ref["cap_d"], ref["dv_total"], ref["v_entry_earth"], ref["dose_central"]), flush=True)
        for k_, b_ in best.items():
            print("   ", k_, None if b_ is None else (b_["total_d"], b_["dv_total"], b_["v_entry_earth"], b_["perihelion_au"], b_["dose_central"], "EDGE" if b_["edge"] else ""), flush=True)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", default=str(ROOT / "results" / "S0b-opposition-class.json"))
    run(ap.parse_args())
