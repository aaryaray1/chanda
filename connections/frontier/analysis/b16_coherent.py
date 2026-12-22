#!/usr/bin/env python3
"""B16: phase-coherent characterisation of the B15 glitches from the B15 window stores (pre-registered; numpy only)."""
from __future__ import annotations

import argparse
import json
import pickle
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"
DAY = 86400.0
T_DATA = (58600.0, 61344.0)
KH = 10
EVENTS = {
    "J1418-6058": [(58768.0, 58880.0, None), (59664.0, 59776.0, (59664.0, 59720.0)), (60392.0, 60504.0, (60392.0, 60448.0))],
    "J1826-1256": [(60000.0, 60112.0, None)],
    "J1044-5737": [(58824.0, 58992.0, None)],
}
SEG = {"J1044-5737": 14.0}


def load(pkl: Path) -> tuple[np.ndarray, np.ndarray]:
    t, w = [], []
    for r in pickle.loads(pkl.read_bytes()):
        tc, x, ww = r[2], r[3], r[4]
        t.append(tc + x / DAY); w.append(ww)
    t, w = np.concatenate(t), np.concatenate(w)
    o = np.argsort(t)
    return t[o], w[o]


def init_model(rows: list[dict], side: str, lo: float, hi: float, k: int = 4) -> dict:
    rs = sorted(rows, key=lambda r: r["mid"])
    sel = [r for r in rs if r["mid"] < lo][-k:] if side == "pre" else [r for r in rs if r["mid"] > hi][:k]
    T = lo if side == "pre" else hi
    p = np.polyfit([r["mid"] - T for r in sel], [r["nu"] for r in sel], 1)
    return {"T": T, "nu": float(p[1]), "nud": float(p[0] / DAY)}


def mphase(m: dict, t: np.ndarray) -> np.ndarray:
    dt = (t - m["T"]) * DAY
    return m["nu"] * dt + 0.5 * m["nud"] * dt ** 2


def poly(c: np.ndarray, t: np.ndarray, T: float) -> np.ndarray:
    x = (t - T) / 100.0
    return sum(ci * x ** i for i, ci in enumerate(c))


def template(phi: np.ndarray, w: np.ndarray) -> np.ndarray:
    k = np.arange(1, KH + 1)
    return (w[:, None] * np.exp(-2j * np.pi * k[None, :] * phi[:, None])).sum(0) / np.sum(w ** 2)


def prof(c: np.ndarray, phi: np.ndarray) -> np.ndarray:
    k = np.arange(1, KH + 1)
    f = 1.0 + 2.0 * np.real(np.exp(2j * np.pi * np.outer(phi, k)) @ c)
    return np.maximum(f, 0.02)


def hstat(phi: np.ndarray, w: np.ndarray, m: int = 20) -> float:
    k = np.arange(1, m + 1)
    z = np.cumsum(np.abs((w[:, None] * np.exp(2j * np.pi * k[None, :] * phi[:, None])).sum(0)) ** 2) * 2.0 / np.sum(w ** 2)
    return float(np.max(z - 4 * k + 4))


def loglike(c: np.ndarray, phi: np.ndarray, w: np.ndarray, shifts: np.ndarray) -> np.ndarray:
    k = np.arange(1, KH + 1)
    A = np.exp(2j * np.pi * np.outer(phi, k))
    B = np.exp(2j * np.pi * np.outer(shifts, k)) * c[None, :]
    f = np.maximum(1.0 + 2.0 * np.real(A @ B.T), 0.02)
    return np.log(w[:, None] * f + (1.0 - w[:, None])).sum(0)


def toa(c: np.ndarray, phi: np.ndarray, w: np.ndarray) -> tuple[float, float]:
    g = np.arange(-0.5, 0.5, 1 / 512)
    L = loglike(c, phi, w, g)
    d = float(g[int(np.argmax(L))])
    fine = d + np.arange(-0.004, 0.0041, 0.0005)
    Lf = loglike(c, phi, w, fine)
    d = float(fine[int(np.argmax(Lf))])
    h = 0.004
    l3 = loglike(c, phi, w, np.array([d - h, d, d + h]))
    curv = (l3[0] - 2 * l3[1] + l3[2]) / h ** 2
    sig = float(np.sqrt(-1.0 / curv)) if curv < 0 else 0.5
    return ((d + 0.5) % 1.0) - 0.5, min(sig, 0.5)


def order_for(span: float) -> int:
    return 1 if span < 40 else (2 if span < 250 else 3)


def lsq(t: np.ndarray, y: np.ndarray, s: np.ndarray, T: float, order: int) -> np.ndarray:
    x = (t - T) / 100.0
    A = np.vstack([x ** i for i in range(order + 1)]).T / s[:, None]
    return np.linalg.lstsq(A, y / s, rcond=None)[0]


def connect(t: np.ndarray, base: np.ndarray, d: np.ndarray, s: np.ndarray, anchor: float, T: float) -> tuple[np.ndarray, np.ndarray]:
    o = np.argsort(np.abs(t - anchor))
    y = base + d
    used = list(o[:3])
    for j in used[1:]:
        y[j] += np.round(y[used[0]] - y[j])
    c = lsq(t[used], y[used], s[used], T, 0 if len(used) < 3 else 1)
    for j in o[3:]:
        pred = poly(c, np.array([t[j]]), T)[0]
        y[j] += np.round(pred - y[j])
        used.append(j)
        span = float(np.ptp(t[used]))
        c = lsq(t[used], y[used], s[used], T, order_for(span))
    for _ in range(2):
        y += np.round(poly(c, t, T) - y)
        c = lsq(t, y, s, T, order_for(float(np.ptp(t))))
    return y, c


def segments(a: float, b: float, L: float) -> list[tuple[float, float]]:
    n = int(np.floor((b - a) / L))
    return [(a + i * L, a + (i + 1) * L) for i in range(n)]


def side_toas(t, w, segs, m, c_poly, T, tmpl, hmin=9.0):
    out = []
    for a, b in segs:
        q = (t >= a) & (t < b)
        if q.sum() < 30:
            continue
        ph = (mphase(m, t[q]) + poly(c_poly, t[q], T)) % 1.0
        H = hstat(ph, w[q])
        if H < hmin:
            continue
        d, s = toa(tmpl, ph, w[q])
        out.append(((a + b) / 2, float(poly(c_poly, np.array([(a + b) / 2]), T)[0]), d, s, H))
    return out


def fit_side(t, w, segs, m, anchor, tmpl0, iters=3, fixed=False):
    T = m["T"]
    c = np.zeros(1)
    tm = tmpl0
    toas = []
    for it in range(iters):
        toas = side_toas(t, w, segs, m, c, T, tm)
        if len(toas) < 4:
            return None
        tt = np.array([x[0] for x in toas]); base = np.array([x[1] for x in toas])
        d = np.array([x[2] for x in toas]); s = np.array([x[3] for x in toas])
        y, c = connect(tt, base, d, s, anchor, T)
        lo, hi = min(a for a, _ in segs), max(b for _, b in segs)
        q = (t >= lo) & (t < hi)
        if not fixed:
            tm = template((mphase(m, t[q]) + poly(c, t[q], T)) % 1.0, w[q])
    return {"t": tt, "y": y, "s": s, "c": c, "tmpl": tm, "n": len(toas), "H": [x[4] for x in toas]}


def joint(tg, pre, post, mpre, mpost):
    T = mpre["T"]
    tp, yp, sp = pre["t"], pre["y"], pre["s"]
    tq, sq = post["t"], post["s"]
    yq = post["y"] + mphase(mpost, tq) - mphase(mpre, tq)
    t = np.concatenate([tp, tq]); y = np.concatenate([yp, yq]); s = np.concatenate([sp, sq])
    x = (t - T) / 100.0
    u = np.where(t > tg, t - tg, 0.0)
    step = (t > tg).astype(float)
    A = np.vstack([np.ones_like(x), x, x ** 2, x ** 3, u, u ** 2, step]).T
    p = np.linalg.lstsq(A / s[:, None], y / s, rcond=None)[0]
    N = float(np.round(p[6]))
    y2 = y - N * step
    A2 = A[:, :6]
    p2, *_ = np.linalg.lstsq(A2 / s[:, None], y2 / s, rcond=None)
    r = (y2 - A2 @ p2) / s
    chi2 = float(r @ r)
    cov = np.linalg.inv((A2 / s[:, None]).T @ (A2 / s[:, None]))
    return p2, N, chi2, len(t) - 6, cov


def model_phase(tp, tg, p, N, mpre):
    T = mpre["T"]
    x = (tp - T) / 100.0
    ph = mphase(mpre, tp) + p[0] + p[1] * x + p[2] * x ** 2 + p[3] * x ** 3
    u = np.where(tp > tg, tp - tg, 0.0)
    return ph + p[4] * u + p[5] * u ** 2 + N * (tp > tg)


def run_event(t, w, rows, lo, hi, likely, others, seg, init=None):
    a = max(T_DATA[0], lo - 168.0); b = min(T_DATA[1], hi + 168.0)
    for o_lo, o_hi in others:
        if o_hi < lo:
            a = max(a, o_hi + 28.0)
        if o_lo > hi:
            b = min(b, o_lo - 28.0)
    mpre, mpost = init if init else (init_model(rows, "pre", lo, hi), init_model(rows, "post", lo, hi))
    allseg = segments(a, b, seg)
    pre_segs = [s for s in allseg if s[1] <= lo]
    post_segs = [s for s in allseg if s[0] >= hi]
    amb = [s for s in allseg if s[1] > lo and s[0] < hi]
    q0 = (t >= lo - 56.0) & (t < lo)
    tmpl0 = template(mphase(mpre, t[q0]) % 1.0, w[q0])
    pre = fit_side(t, w, pre_segs, mpre, lo, tmpl0)
    if pre is None:
        return {"verdict": "not testable", "why": "too few pre TOAs"}
    tm = pre["tmpl"]
    Hp, Hq = [], []
    for s0, s1 in amb:
        q = (t >= s0) & (t < s1)
        Hp.append(hstat((mphase(mpre, t[q]) + poly(pre["c"], t[q], mpre["T"])) % 1.0, w[q]) if q.sum() > 30 else 0.0)
    post0 = fit_side(t, w, post_segs, mpost, hi, tm, iters=2, fixed=True)
    if post0 is None:
        return {"verdict": "not testable", "why": "too few post TOAs"}
    for s0, s1 in amb:
        q = (t >= s0) & (t < s1)
        Hq.append(hstat((mphase(mpost, t[q]) + poly(post0["c"], t[q], mpost["T"])) % 1.0, w[q]) if q.sum() > 30 else 0.0)
    best, bidx = -1e9, 0
    for k in range(len(amb)):
        sc = sum(Hp[:k]) + sum(Hq[k + 1:])
        if sc > best:
            best, bidx = sc, k
    k0, k1 = max(bidx - 1, 0), min(bidx + 1, len(amb) - 1)
    pre_segs2 = pre_segs + amb[:k0]
    post_segs2 = amb[k1 + 1:] + post_segs
    gap = (amb[k0][0], amb[k1][1])
    pre = fit_side(t, w, pre_segs2, mpre, gap[0], tmpl0)
    tm = pre["tmpl"]
    post = fit_side(t, w, post_segs2, mpost, gap[1], tm, iters=2, fixed=True)
    if post is None:
        return {"verdict": "not testable", "why": "too few post TOAs"}
    g0 = max(pre["t"].max() + seg / 2, gap[0]); g1 = min(post["t"].min() - seg / 2, gap[1])
    grid = np.arange(g0, g1 + 1e-9, 0.01)
    qg = (t >= g0) & (t < g1)
    tg_ph, wg = t[qg], w[qg]
    scores = []
    for tg in grid:
        p, N, chi2, dof, cov = joint(tg, pre, post, mpre, mpost)
        ph = model_phase(tg_ph, tg, p, N, mpre) % 1.0
        lnl = float(np.log(wg * prof(tm, ph) + 1.0 - wg).sum())
        scores.append(-0.5 * chi2 + lnl)
    scores = np.array(scores)
    i = int(np.argmax(scores))
    tg = float(grid[i])
    ok = grid[scores >= scores[i] - 2.0]
    p, N, chi2, dof, cov = joint(tg, pre, post, mpre, mpost)
    red = chi2 / max(dof, 1)
    err = np.sqrt(np.diag(cov) * max(1.0, red))
    dnu = p[4] / DAY; dnud = 2 * p[5] / DAY ** 2
    x = (tg - mpre["T"]) / 100.0
    nu_g = mpre["nu"] + mpre["nud"] * (tg - mpre["T"]) * DAY + (p[1] + 2 * p[2] * x + 3 * p[3] * x ** 2) / (100.0 * DAY)
    nud_g = mpre["nud"] + (2 * p[2] + 6 * p[3] * x) / (100.0 * DAY) ** 2
    return {"verdict": "fitted", "span": [a, b], "gap": [float(g0), float(g1)], "tg": tg, "tg_range": [float(ok.min()), float(ok.max())],
            "tg_at_edge": bool(i in (0, len(grid) - 1)), "n_pre": pre["n"], "n_post": post["n"], "chi2": chi2, "dof": dof, "red_chi2": red,
            "dnu": dnu, "dnu_err": err[4] / DAY, "dnud": dnud, "dnud_err": 2 * err[5] / DAY ** 2, "nu_at_tg": float(nu_g), "nudot_at_tg": float(nud_g),
            "dnu_over_nu": dnu / nu_g, "dnud_over_nud": dnud / nud_g, "N": N, "likely": likely, "range_b15": [lo, hi]}


def tests(r: dict, step_hz: float) -> dict:
    if r["verdict"] != "fitted":
        return {"T3": "not testable"}
    T3 = r["n_pre"] >= 10 and r["n_post"] >= 10 and r["red_chi2"] <= 3.0
    if not T3:
        return {"T3": False, "verdict": "not phase-connected"}
    lo, hi = r["range_b15"]
    T1 = lo <= r["tg"] <= hi and (r["likely"] is None or r["likely"][0] <= r["tg"] <= r["likely"][1])
    T2 = abs(r["dnu"] - step_hz) <= 0.10 * step_hz
    return {"T1": bool(T1), "T2": bool(T2), "T3": True}


def synth(t, w, lo, hi, seed, step_hz, rows):
    rng = np.random.default_rng(seed)
    m0 = init_model(rows, "pre", lo, hi)
    tg = float(rng.uniform(lo + 5, hi - 5))
    nu, nud = m0["nu"] + rng.normal(0, 20e-9), m0["nud"]
    dnu, dnud = step_hz, 4e-3 * m0["nud"]
    def ph(tt):
        dt = (tt - m0["T"]) * DAY
        u = np.where(tt > tg, (tt - tg) * DAY, 0.0)
        return nu * dt + 0.5 * nud * dt ** 2 + dnu * u + 0.5 * dnud * u ** 2
    def fr(tt):
        dt = (tt - m0["T"]) * DAY
        return nu + nud * dt + np.where(tt > tg, dnu + dnud * (tt - tg) * DAY, 0.0)
    puls = rng.random(len(t)) < w
    z = rng.random(len(t))
    pk = np.where(z < 0.6, rng.normal(0.15, 0.025, len(t)), rng.normal(0.55, 0.04, len(t))) % 1.0
    target = np.where(puls, pk, rng.random(len(t)))
    d = ((target - ph(t) % 1.0) % 1.0) / fr(t)
    ts = t + d / DAY
    mpre = {"T": lo, "nu": float(fr(np.array([lo]))[0] + rng.normal(0, 25e-9)), "nud": nud + rng.normal(0, 2e-16)}
    mpost = {"T": hi, "nu": float(fr(np.array([hi]))[0] + rng.normal(0, 25e-9)), "nud": nud + dnud + rng.normal(0, 2e-16)}
    return ts, (mpre, mpost), tg, dnu


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["selftest", "run"])
    ap.add_argument("--target", required=True)
    ap.add_argument("--store", required=True)
    ap.add_argument("--seeds", type=int, default=5)
    a = ap.parse_args()
    d = json.loads((RES / f"B15-{a.target}.json").read_text())
    rows = [r for c in d["result"]["chain_rows"] for r in c]
    steps = {(e["range"][0], e["range"][1]): e["step_hz"] for e in d["result"]["events"]}
    t, w = load(Path(a.store))
    seg = SEG.get(a.target, 7.0)
    out = []
    for k, (lo, hi, likely) in enumerate(EVENTS[a.target]):
        others = [(o[0], o[1]) for j, o in enumerate(EVENTS[a.target]) if j != k]
        step = steps[(lo, hi)]
        if a.mode == "selftest":
            res = []
            for s in range(1, a.seeds + 1):
                ts, init, tg_true, dnu_true = synth(t, w, lo, hi, s, step, rows)
                r = run_event(ts, w, rows, lo, hi, None, others, seg, init=init)
                ok = r["verdict"] == "fitted" and r["tg_range"][0] - 0.01 <= tg_true <= r["tg_range"][1] + 0.01 and abs(r["dnu"] - dnu_true) <= 0.02 * dnu_true
                res.append({"seed": s, "tg_true": tg_true, "tg": r.get("tg"), "tg_range": r.get("tg_range"), "dnu_ratio": (r.get("dnu") or 0) / dnu_true,
                            "red_chi2": r.get("red_chi2"), "n_pre": r.get("n_pre"), "n_post": r.get("n_post"), "ok": bool(ok)})
                print(json.dumps(res[-1]), flush=True)
            out.append({"event": [lo, hi], "runs": res, "pass": sum(x["ok"] for x in res) >= 4})
        else:
            r = run_event(t, w, rows, lo, hi, likely, others, seg)
            r["tests"] = tests(r, step)
            r["step_hz_b15"] = step
            print(json.dumps(r), flush=True)
            out.append(r)
    fn = RES / f"B16-{a.mode}-{a.target}.json"
    fn.write_text(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
