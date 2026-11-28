#!/usr/bin/env python3
"""B6 (registered 9a99b65): blind second-pulsar test of the vortex-creep recovery relation on PSR J1023-5746 from weighted Fermi-LAT photons."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1_vela as b1  # noqa: E402
import fitsmini  # noqa: E402
import t01_glitches as t01  # noqa: E402

RA, DEC = 155.754500, -57.771891  # 3PC J1023-5746_LAT.par RAJ/DECJ, no proper motion
F0, F1, PEPOCH = 8.9687613882730266813, -3.0447834651918113866e-11, 55635.0
STEPS = [(55024.10926138888, 3.2728247917985575e-05), (56011.455187314816, 2.5147266244986464e-05), (56648.47360629723, 2.9429025932704232e-05),
         (57726.862050203505, 3.395079097209858e-05), (58141.70400531867, 7.13483823458194e-06), (58216.60615333268, 1.7962460117523247e-05)]  # 3PC GLEP, GLF0 (permanent)
INTERVALS = {"I1": (55024.10926138888, 56011.455187314816, 55024.10926138888), "I2": (56011.455187314816, 56648.47360629723, 56011.455187314816),
             "I3": (56648.47360629723, 57726.862050203505, 56648.47360629723), "I4": (57726.862050203505, 58141.70400531867, 57726.862050203505),
             "I5": (58216.60615333268, 58823.0, 58141.70400531867)}  # label: (glitch, next glitch, epoch the pre-glitch window is taken before)
SCORED = ["I2", "I3", "I4", "I5"]
SEARCH, COARSE, FINE, FINE_HALF = 1.5e-4, 1e-7, 2e-9, 3e-7
NUDOTS_28 = (F1, F1 - 2e-13, F1 - 4e-13)  # registered (9a99b65)
NUDOTS_56 = tuple(F1 - k * 5e-14 for k in range(9))  # amendment A1
NUDOTS = NUDOTS_56
HMIN = 25.0
OUTLIER = 1e-6  # amendment A1: drop the worst window while its |residual| exceeds this (Hz); real windows scatter by ~1e-8
VELA_T0_EARLY = 5  # B1: all 5 Vela blind t0 early
VELA_N = 5
OUT = t01.RESULTS / "B6-results.json"
NUCACHE = t01.HERE.parent / "data" / "b6"


def nhat() -> np.ndarray:
    r, d = math.radians(RA), math.radians(DEC)
    return np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])


def nu_ref(t: float) -> float:
    return F0 + F1 * (t - PEPOCH) * 86400.0 + sum(s for ep, s in STEPS if ep < t)


def weights(theta: np.ndarray, energy: np.ndarray) -> np.ndarray:
    th68 = np.sqrt((0.8 * (energy / 1000.0) ** -0.8) ** 2 + 0.07 ** 2)
    return np.exp(-theta ** 2 / (2 * (th68 / 1.51) ** 2))


def photons(queries: list[Path]) -> dict:
    b1.NHAT = nhat()
    ts, ws, ths = [], [], []
    for q in queries:
        sc = next(q.glob("*_SC*.fits"))
        for ph in sorted(q.glob("*_PH*.fits")):
            sub = q / f"part_{ph.stem}"
            sub.mkdir(exist_ok=True)
            for f in (ph, sc):
                if not (sub / f.name).exists():
                    (sub / f.name).symlink_to(f)
            t, en = b1.barycentre(sub)
            ev = fitsmini.read_table(ph, "EVENTS", ["RA", "DEC", "ZENITH_ANGLE"])
            keep = ev["ZENITH_ANGLE"] < 90
            ra, de = np.radians(ev["RA"][keep].astype(float)), np.radians(ev["DEC"][keep].astype(float))
            c = np.sin(de) * math.sin(math.radians(DEC)) + np.cos(de) * math.cos(math.radians(DEC)) * np.cos(ra - math.radians(RA))
            th = np.degrees(np.arccos(np.clip(c, -1, 1)))
            m = en >= 100.0
            ts.append(t[m]); ws.append(weights(th[m], en[m])); ths.append(th[m])
    t, w, th = np.concatenate(ts), np.concatenate(ws), np.concatenate(ths)
    t, idx = np.unique(t, return_index=True)  # overlapping queries
    return {"t": t, "w": w[idx], "theta": th[idx]}


def wz(phase: np.ndarray, w: np.ndarray, m: int) -> np.ndarray:
    out = []
    for k in range(1, m + 1):
        a = 2 * np.pi * k * phase
        out.append(((w * np.cos(a)).sum(axis=-1) ** 2 + (w * np.sin(a)).sum(axis=-1) ** 2) * 2.0 / (w ** 2).sum())
    return np.cumsum(np.array(out), axis=0)


def window(t: np.ndarray, w: np.ndarray, nudots: tuple | None = None) -> dict:
    tc = float(np.sum(w * t) / np.sum(w))
    dt = (t - tc) * 86400.0
    ref = nu_ref(tc)
    best = None
    for nd in (nudots or NUDOTS):
        fold = 0.5 * nd * dt ** 2
        for chunk in np.array_split(ref + np.arange(-SEARCH, SEARCH + 1e-12, COARSE), 60):
            z = wz((chunk[:, None] * dt[None, :] + fold[None, :]) % 1.0, w, 2)[-1]
            i = int(np.argmax(z))
            if best is None or z[i] > best[0]:
                best = (float(z[i]), float(chunk[i]), nd)
    zc, nu_c, nd = best
    fine = nu_c + np.arange(-FINE_HALF, FINE_HALF + 1e-15, FINE)
    z = wz((fine[:, None] * dt[None, :] + 0.5 * nd * dt[None, :] ** 2) % 1.0, w, 20)
    h = np.max(z - 4 * np.arange(1, 21)[:, None] + 4, axis=0)
    j = int(np.argmax(h))
    return {"mid": tc, "n": int(len(t)), "sumw": float(w.sum()), "nu": float(fine[j]), "H": float(h[j]), "z2_coarse": zc, "nudot_fold": nd,
            "edge": bool(abs(nu_c - ref) > SEARCH - 2 * COARSE)}


def measure(ph: dict, label: str, width: float = 56.0, radius: float = 2.0, nudots: tuple | None = None) -> list[dict]:
    g, nxt, pre_ref = INTERVALS[label]
    sel = ph["theta"] < radius
    t, w = ph["t"][sel], ph["w"][sel]
    rows = []
    for k in range(6):
        a, b = pre_ref - width * (k + 1), pre_ref - width * k
        m = (t >= a) & (t < b)
        if m.sum() >= 50:
            rows.append({"side": "pre", "mid_nominal": (a + b) / 2, **window(t[m], w[m], nudots)})
    k = 0
    while g + width * (k + 1) <= nxt - 7.0:
        a, b = g + width * k, g + width * (k + 1)
        m = (t >= a) & (t < b)
        if m.sum() >= 50:
            rows.append({"side": "post", "mid_nominal": (a + b) / 2, **window(t[m], w[m], nudots)})
        k += 1
    return rows


def prune(rows: list[dict], g: float, deg: int, minimum: int, cut: float | None) -> tuple[list[dict], int]:
    rows, dropped = list(rows), 0
    while cut is not None and len(rows) > minimum:
        tt = np.array([(r["mid"] - g) * 86400.0 for r in rows]); nn = np.array([r["nu"] for r in rows])
        res = nn - nn.mean() - np.polyval(np.polyfit(tt, nn - nn.mean(), deg), tt)
        j = int(np.argmax(np.abs(res)))
        if abs(res[j]) <= cut:
            break
        rows.pop(j); dropped += 1
    return rows, dropped


def t0(rows: list[dict], label: str, lo: float = 60.0, hi: float = 400.0, hmin: float = HMIN, min_post: int = 5, cut: float | None = OUTLIER) -> dict:
    g, nxt, pre_ref = INTERVALS[label]
    pre = [r for r in rows if r["side"] == "pre" and -150.0 <= r["mid_nominal"] - pre_ref <= -7.0 and r["H"] >= hmin]
    post = [r for r in rows if r["side"] == "post" and lo <= r["mid_nominal"] - g <= hi and r["H"] >= hmin]
    pre, dp = prune(pre, g, 1, 2, cut)
    post, dq = prune(post, g, 2, 3, cut)
    out = {"n_pre": len(pre), "n_post": len(post), "outliers_dropped": dp + dq, "last_fit_window_day": max([r["mid_nominal"] - g for r in post], default=None)}
    if len(pre) < 3 or len(post) < min_post:
        return out | {"t0": None, "reason": "too few detected windows"}
    tp = np.array([(r["mid"] - g) * 86400.0 for r in pre]); npre = np.array([r["nu"] for r in pre])
    nd_pre = float(np.polyfit(tp, npre - npre.mean(), 1)[0])
    tq = np.array([(r["mid"] - g) * 86400.0 for r in post]); nq = np.array([r["nu"] for r in post])
    c = np.polyfit(tq, nq - nq.mean(), 2)
    nd_post, ndd = float(c[1]), float(2 * c[0])
    return out | {"nudot_pre": nd_pre, "nudot_post": nd_post, "nuddot": ndd, "t0": (nd_pre - nd_post) / ndd / 86400.0 if ndd > 0 else None}


def score(fits: dict) -> dict:
    t_obs = {k: INTERVALS[k][1] - INTERVALS[k][0] for k in INTERVALS}
    res = {"intervals": {}}
    for i, k in enumerate(SCORED):
        earlier = [t_obs[j] for j in ["I1", "I2", "I3", "I4"][: i + 1]]
        base = float(math.exp(np.mean(np.log(earlier))))
        f = fits[k]
        e_b = abs(math.log(base / t_obs[k]))
        e_m = abs(math.log(f["t0"] / t_obs[k])) if f.get("t0") else None
        res["intervals"][k] = {"t_obs": t_obs[k], "t0": f.get("t0"), "baseline": base, "e_m": e_m, "e_b": e_b,
                               "win": (e_m is not None and e_m < e_b), "early": (f.get("t0") is not None and f["t0"] < t_obs[k])}
    iv = list(res["intervals"].values())
    scored = [x for x in iv if x["e_m"] is not None]
    wins = sum(x["win"] for x in iv)
    med = float(np.median([x["e_m"] for x in scored])) if scored else None
    res["wins"], res["n_scored"], res["median_e_m"] = wins, len(scored), med
    res["median_e_b"] = float(np.median([x["e_b"] for x in iv]))
    res["H_B6"] = "supported" if wins >= 3 and med is not None and med < 0.10 else ("not supported" if wins <= 1 else "inconclusive")
    early = sum(x["early"] for x in iv)
    res["H_B6e"] = {"early": early, "of": len(scored), "met": early >= 3}
    n, k = VELA_N + len(scored), VELA_T0_EARLY + early
    res["combined_early"] = {"early": k, "of": n, "p_one_sided": sum(math.comb(n, j) for j in range(k, n + 1)) / 2 ** n}
    return res


def selftest() -> None:
    rng = np.random.default_rng(1)
    g = 56011.455187314816
    d_nu, d_nd, ndd = 2.5147266244986464e-05, -3.8e-13, 6e-21
    t0_mjd, t1_mjd = g - 170.0, g + 320.0
    n_bg, n_sig = int(110 * (t1_mjd - t0_mjd)), int(9 * (t1_mjd - t0_mjd))
    def phase(t):
        x = (t - PEPOCH) * 86400.0
        p = F0 * x + 0.5 * F1 * x ** 2
        for ep, s in STEPS:
            if ep < g:
                p = p + np.where(t > ep, s * (t - ep) * 86400.0, 0.0)
        y = np.clip((t - g) * 86400.0, 0, None)
        return p + d_nu * y + 0.5 * d_nd * y ** 2 + ndd * y ** 3 / 6.0
    tb = rng.uniform(t0_mjd, t1_mjd, n_bg)
    ts = []
    while sum(len(x) for x in ts) < n_sig:
        c = rng.uniform(t0_mjd, t1_mjd, 4 * n_sig)
        ph = phase(c) % 1.0
        prof = np.exp(8 * (np.cos(2 * np.pi * (ph - 0.3)) - 1)) * 0.6 + np.exp(8 * (np.cos(2 * np.pi * (ph - 0.75)) - 1)) * 0.4
        ts.append(c[rng.uniform(0, 1, len(c)) < prof])
    tsig = np.concatenate(ts)[:n_sig]
    t = np.concatenate([tb, tsig])
    w = np.concatenate([rng.uniform(0, 1, n_bg) ** 3, rng.uniform(0.3, 1, n_sig)])
    o = np.argsort(t)
    ph = {"t": t[o], "w": w[o], "theta": np.zeros(len(t))}
    rows = measure(ph, "I2")
    det = [r for r in rows if r["H"] >= HMIN]
    def true_nu(tm):
        x = (tm - PEPOCH) * 86400.0
        v = F0 + F1 * x + sum(s for ep, s in STEPS if ep < min(tm, g - 1e-9))
        if tm > g:
            y = (tm - g) * 86400.0
            v += d_nu + d_nd * y + 0.5 * ndd * y ** 2
        return v
    errs = [abs(r["nu"] - true_nu(r["mid"])) for r in det]
    ok = sum(e < 3e-8 for e in errs)
    print("selftest windows", len(rows), "detected", len(det), "H range", round(min(r["H"] for r in rows), 1), round(max(r["H"] for r in rows), 1),
          "within 3e-8:", ok, "max err", f"{max(errs):.1e}")
    assert len(det) >= 0.5 * len(rows) and ok >= 0.9 * len(det), "selftest failed"
    f = t0(rows, "I2")
    print("selftest t0 fit:", {k: (f"{v:.3e}" if isinstance(v, float) else v) for k, v in f.items()}, "true nudot step", d_nd, "true nuddot", ndd)
    print("selftest OK")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=["selftest", "measure", "score"])
    ap.add_argument("--query", nargs="*")
    a = ap.parse_args()
    if a.cmd == "selftest":
        selftest()
        return 0
    NUCACHE.mkdir(parents=True, exist_ok=True)
    if a.cmd == "measure":
        ph = photons([Path(q) for q in a.query])
        print("photons", len(ph["t"]), "span", round(ph["t"].min(), 1), round(ph["t"].max(), 1), flush=True)
        variants = {"": {}, "_r15": {"radius": 1.5}, "_w28": {"width": 28.0, "nudots": NUDOTS_28}}
        for lab in INTERVALS:
            for name, kw in variants.items():
                rows = measure(ph, lab, **kw)
                (NUCACHE / f"nu_{lab}{name}.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
                post = [r["H"] for r in rows if r["side"] == "post"]
                print(lab, name or "primary", len(rows), "windows | post H median", round(float(np.median(post)), 1), "min", round(min(post), 1),
                      "| detected", sum(r["H"] >= HMIN for r in rows), "| edge", sum(r["edge"] for r in rows), flush=True)
        return 0
    load = lambda lab, name="": json.loads((NUCACHE / f"nu_{lab}{name}.json").read_text(encoding="utf-8"))
    prim = {lab: t0(load(lab), lab) for lab in INTERVALS}
    res = {"design": "amendment A1: 56-d windows, 9 nudot values, fit [60, 400] d, outlier cut 1e-6 Hz", "fits": prim, **score(prim)}
    sens = {"fit_60_350": {lab: t0(load(lab), lab, 60, 350) for lab in INTERVALS},
            "H20": {lab: t0(load(lab), lab, hmin=20) for lab in INTERVALS}, "H35": {lab: t0(load(lab), lab, hmin=35) for lab in INTERVALS},
            "r15": {lab: t0(load(lab, "_r15"), lab) for lab in INTERVALS},
            "registered_28d": {lab: t0(load(lab, "_w28"), lab, 60, 300, min_post=6, cut=None) for lab in INTERVALS}}
    res["sensitivity"] = {k: score(v) | {"fits": v} for k, v in sens.items()}
    no4 = {k: v for k, v in res["intervals"].items() if k != "I4"}
    res["without_I4"] = {"wins": sum(x["win"] for x in no4.values()), "of": len(no4), "early": sum(x["early"] for x in no4.values()),
                         "median_e_m": float(np.median([x["e_m"] for x in no4.values() if x["e_m"] is not None])) if any(x["e_m"] for x in no4.values()) else None}
    OUT.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    for k, x in res["intervals"].items():
        print(k, json.dumps({kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in x.items()}), "| fit", {kk: vv for kk, vv in prim[k].items() if kk in ("n_pre", "n_post", "outliers_dropped", "last_fit_window_day", "reason")})
    print("wins", res["wins"], "of", res["n_scored"], "median e_m", res["median_e_m"], "median e_b", res["median_e_b"], "| H_B6:", res["H_B6"], "| H_B6e", res["H_B6e"], "| combined", res["combined_early"], "| without I4", res["without_I4"])
    for k, v in res["sensitivity"].items():
        print("  sens", k, v["wins"], "of", v["n_scored"], v["H_B6"], "early", v["H_B6e"]["early"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
