"""B9: census pilot for uncatalogued glitches in CTA 1 (J0007+7303). Registered in prereg/B9-cta1-glitch-census.md."""
from __future__ import annotations

import argparse
import json
import pickle
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b8_after2019 as b8  # noqa: E402

RA, DEC = 1.7571, 73.0521
F0, F1, F2, PEPOCH = 3.165827392, -3.612e-12, 4.1e-23, 54952.0
KNOWN = [(54953.0, 554e-9 * F0), (55466.0, 1260e-9 * F0)]
T0 = 56000.0
SEARCH = 1e-3
NUDOTS = tuple(F1 + k * 5e-14 for k in range(-10, 11))
TOL, STEP_MIN, STEP_MAX, CONF_LO, CONF_HI = 1e-6, 1.6e-6, 60e-6, -1.5e-6, 1e-6
ALIASES = (43.6e-6, 87.2e-6, 130.8e-6)
OUT = b6.t01.RESULTS / "B9-results.json"


def nu_ref(t: float) -> float:
    x = (t - PEPOCH) * 86400.0
    return F0 + F1 * x + 0.5 * F2 * x ** 2 + sum(s for ep, s in KNOWN if t > ep)


def configure() -> None:
    b6.RA, b6.DEC = RA, DEC
    b8.nu_ref, b8.SEARCH, b8.G0 = nu_ref, SEARCH, T0


def measure(ph: dict, t_end: float | None = None) -> list:
    sel = ph["theta"] < 2.0
    t, w = ph["t"][sel], ph["w"][sel]
    t_end = float(t.max()) if t_end is None else t_end
    wins, k = [], 0
    while T0 + 56.0 * (k + 1) <= t_end:
        a, b = T0 + 56.0 * k, T0 + 56.0 * (k + 1)
        m = (t >= a) & (t < b)
        if m.sum() >= 50:
            wins.append(b8.Win(t[m], w[m], "post", (a + b) / 2, NUDOTS))
        k += 1
    return wins


def segment(wins: list, hg: float = b8.H_GUIDED, hmin: float = b6.HMIN) -> tuple[list, list, list]:
    post = sorted(wins, key=lambda w: w.mid_nominal)
    glob = [w.peak() for w in post]
    early = [i for i, w in enumerate(post) if w.mid_nominal - T0 <= 200.0 and glob[i]["H"] >= hmin]
    if not early:
        return [], [], glob
    a = max(early, key=lambda i: glob[i]["H"])
    def guided(i, chain, lo, hi):
        p = b8._pred(chain, post[i].tc)
        r = post[i].peak(p + lo, p + hi)
        return r if r is not None and r["H"] >= hg else None
    back = [glob[a]]
    for i in range(a - 1, -1, -1):
        r = guided(i, back, -TOL, TOL)
        if r is not None:
            back.append(r)
    chains, glitches, chain, i = [sorted(back, key=lambda r: r["mid"])], [], [glob[a]], a + 1
    while i < len(post):
        r = guided(i, chain, -TOL, TOL)
        if r is not None:
            chain.append(r); chains[-1].append(r); i += 1; continue
        cand = None
        if i + 2 < len(post):
            bands = [(STEP_MIN, STEP_MAX)]
            for al in ALIASES:
                bands = [bb for lo, hi in bands for bb in ((lo, min(hi, al - b8.ALIAS_W)), (max(lo, al + b8.ALIAS_W), hi)) if bb[0] < bb[1]]
            for lo, hi in bands:
                r = guided(i, chain, lo, hi)
                if r is not None and (cand is None or r["H"] > cand["H"]):
                    cand = r
        if cand is not None:
            d = cand["nu"] - b8._pred(chain, cand["mid"])
            conf = [guided(j, chain, d + CONF_LO, d + CONF_HI) for j in (i + 1, i + 2)]
            if all(c is not None for c in conf):
                ta, tr = chain[-1]["mid_nominal"], cand["mid_nominal"]
                glitches.append({"t_g": (ta + tr) / 2, "half_width": (tr - ta) / 2, "step_hz": float(d), "dnu_over_nu": float(d / F0),
                                 "nudot_fold_before": chain[-1]["nudot_fold"], "nudot_fold_after": cand["nudot_fold"]})
                chain = [cand]
                chains.append([cand])
        i += 1
    return [sorted({id(r): r for r in c}.values(), key=lambda r: r["mid"]) for c in chains], glitches, glob


def synthetic(seed: int) -> dict:
    rng = np.random.default_rng(seed)
    t0_mjd, t1_mjd = T0, T0 + 1700.0
    gl = [(T0 + 500.0, 3e-6, -4e-15), (T0 + 1200.0, 6e-6, -4e-15)]
    def phase(t):
        x = (t - PEPOCH) * 86400.0
        p = F0 * x + 0.5 * F1 * x ** 2 + F2 * x ** 3 / 6.0
        for ep, s in KNOWN:
            p = p + np.where(t > ep, s * (t - ep) * 86400.0, 0.0)
        y0 = (t - T0) * 86400.0
        p = p + 0.5 * 2e-14 * y0 ** 2
        for tg, dn, dnd in gl:
            y = np.clip((t - tg) * 86400.0, 0, None)
            p = p + dn * y + 0.5 * dnd * y ** 2
        return p
    span = t1_mjd - t0_mjd
    n_bg, n_sig = int(110 * span), int(6 * span)
    tb = rng.uniform(t0_mjd, t1_mjd, n_bg)
    ts = []
    while sum(len(x) for x in ts) < n_sig:
        c = rng.uniform(t0_mjd, t1_mjd, 4 * n_sig)
        p = phase(c) % 1.0
        prof = np.exp(8 * (np.cos(2 * np.pi * (p - 0.3)) - 1)) * 0.6 + np.exp(8 * (np.cos(2 * np.pi * (p - 0.75)) - 1)) * 0.4
        ts.append(c[rng.uniform(0, 1, len(c)) < prof])
    tsig = np.concatenate(ts)[:n_sig]
    t = np.concatenate([tb, tsig]); w = np.concatenate([rng.uniform(0, 1, n_bg) ** 3, rng.uniform(0.3, 1, n_sig)])
    o = np.argsort(t)
    return {"t": t[o], "w": w[o], "theta": np.zeros(len(t)), "true": [g[0] for g in gl]}


def selftest(seed: int) -> bool:
    ph = synthetic(seed)
    chains, gl, glob = segment(measure(ph))
    hit = [g for g in gl if any(abs(g["t_g"] - tg) <= g["half_width"] + 1e-9 for tg in ph["true"])]
    false = [g for g in gl if g not in hit]
    found = {tg for tg in ph["true"] for g in gl if abs(g["t_g"] - tg) <= g["half_width"] + 1e-9}
    print(f"seed {seed}: windows {len(glob)}, global H median {np.median([r['H'] for r in glob]):.1f}, glitches {[(round(g['t_g'] - T0), g['half_width'], round(g['step_hz'] * 1e6, 2)) for g in gl]}, chains {[len(c) for c in chains]}", flush=True)
    return len(found) == 2 and not false


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=["selftest", "measure", "score"])
    ap.add_argument("--query", nargs="*")
    ap.add_argument("--seeds", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    ap.add_argument("--store", required=False)
    a = ap.parse_args()
    configure()
    if a.cmd == "selftest":
        ok = [selftest(s) for s in a.seeds]
        print("selftest", "OK" if sum(ok) >= 4 else "FAILED", ok)
        return 0 if sum(ok) >= 4 else 1
    if a.cmd == "measure":
        ph = b6.photons([Path(q) for q in a.query])
        print("photons", len(ph["t"]), "span", round(float(ph["t"].min()), 1), round(float(ph["t"].max()), 1), flush=True)
        wins = measure(ph)
        Path(a.store).write_bytes(pickle.dumps([(w.side, w.mid_nominal, w.tc, w.x, w.w, w.ref, w.z2) for w in wins]))
        print("windows", len(wins))
        return 0
    wins = []
    for side, mn, tc, x, ww, ref, z2 in pickle.loads(Path(a.store).read_bytes()):
        o = b8.Win.__new__(b8.Win)
        o.side, o.mid_nominal, o.tc, o.x, o.w, o.ref, o.z2, o.nudots = side, mn, tc, x, ww, ref, z2, NUDOTS
        o.steps = np.arange(-int(round(SEARCH / b8.COARSE)), int(round(SEARCH / b8.COARSE)) + 1)
        o.nus = o.ref + o.steps * b8.COARSE
        wins.append(o)
    chains, gl, glob = segment(wins)
    res = {"glitches": gl, "chains": [[round(r["mid_nominal"] - T0) for r in c] for c in chains], "global_peaks": glob, "tracked": [r for c in chains for r in c],
           "n_windows": len(wins), "global_H_median": float(np.median([r["H"] for r in glob]))}
    OUT.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("global_peaks", "tracked")}, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
