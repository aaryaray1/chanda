"""B11: J1709-4429 glitch census since 2019 with the frozen B10 rule. Registered in prereg/B11-j1709-glitch-census.md."""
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
import b10_rule as b10  # noqa: E402

RA, DEC = 257.428033, -44.485622
F0, F1, F2, PEPOCH = 9.75293608435, -8.852373e-12, 1.731e-22, 59400.0
T0, SEARCH = 58600.0, 3e-4
NUDOTS = tuple(F1 + k * 5e-14 for k in range(-20, 21))
PARAMS = dict(tol=3e-6, step_min=4.9e-6, conf=(-12e-6, 3e-6), hg=30.0, hmin=25.0, ratio=2.0)
OUT = b6.t01.RESULTS / "B11-results.json"


def nu_ref(t: float) -> float:
    x = (t - PEPOCH) * 86400.0
    return F0 + F1 * x + 0.5 * F2 * x ** 2


def configure() -> None:
    b6.RA, b6.DEC = RA, DEC
    b8.nu_ref, b8.SEARCH = nu_ref, SEARCH


def measure(ph: dict, t0: float = T0) -> list:
    sel = ph["theta"] < 2.0
    t, w = ph["t"][sel], ph["w"][sel]
    wins, k = [], 0
    while t0 + 56.0 * (k + 1) <= float(t.max()):
        a, b = t0 + 56.0 * k, t0 + 56.0 * (k + 1)
        m = (t >= a) & (t < b)
        if m.sum() >= 50:
            wins.append(b8.Win(t[m], w[m], "post", (a + b) / 2, NUDOTS))
        k += 1
    return wins


def synthetic(seed: int, rate: float, span: float = 1700.0) -> dict:
    rng = np.random.default_rng(seed)
    gl = [(T0 + 500.0, 25e-6, -9e-14), (T0 + 1100.0, 6e-6, -2e-14)]
    def phase(t):
        x = (t - PEPOCH) * 86400.0
        p = F0 * x + 0.5 * F1 * x ** 2 + F2 * x ** 3 / 6.0
        y0 = (t - T0) * 86400.0
        p = p + 0.5 * -2e-13 * y0 ** 2
        for tg, dn, dnd in gl:
            y = np.clip((t - tg) * 86400.0, 0, None)
            p = p + dn * y + 0.5 * dnd * y ** 2
        return p
    n_bg, n_sig = int(110 * span), int(rate * span)
    tb = rng.uniform(T0, T0 + span, n_bg)
    ts = []
    while sum(len(x) for x in ts) < n_sig:
        c = rng.uniform(T0, T0 + span, 4 * n_sig)
        p = phase(c) % 1.0
        prof = np.exp(8 * (np.cos(2 * np.pi * (p - 0.3)) - 1)) * 0.6 + np.exp(8 * (np.cos(2 * np.pi * (p - 0.75)) - 1)) * 0.4
        ts.append(c[rng.uniform(0, 1, len(c)) < prof])
    tsig = np.concatenate(ts)[:n_sig]
    t = np.concatenate([tb, tsig]); w = np.concatenate([rng.uniform(0, 1, n_bg) ** 3, rng.uniform(0.3, 1, n_sig)])
    o = np.argsort(t)
    return {"t": t[o], "w": w[o], "theta": np.zeros(len(t)), "true": [g[0] for g in gl]}


def match_rate(target_h: float) -> float:
    rate = 6.0
    for _ in range(4):
        ph = synthetic(99, rate, span=56.0 * 3)
        h = float(np.median([w.peak()["H"] for w in measure(ph)]))
        rate *= (target_h / h) ** 0.5
    return rate


def selftest(target_h: float, seeds=(1, 2, 3, 4, 5)) -> bool:
    rate = match_rate(target_h)
    ok = []
    for s in seeds:
        ph = synthetic(s, rate)
        wins = measure(ph)
        hmed = float(np.median([w.peak()["H"] for w in wins]))
        res = b10.segment(wins, T0, **PARAMS)
        gl = [e for e in res["events"] if e["kind"] in ("glitch", "glitch_in_gap")]
        found = {tg for tg in ph["true"] for e in gl if e["range"][0] <= tg <= e["range"][1]}
        false = [e for e in gl if not any(e["range"][0] <= tg <= e["range"][1] for tg in ph["true"])]
        ok.append(len(found) == 2 and not false)
        print(f"seed {s}: rate {rate:.1f}/d, median H {hmed:.0f} (target {target_h:.0f}), events {[(e['kind'], [round(x) for x in e['range']], round(e['d_hz'] * 1e6, 1)) for e in res['events']]}", flush=True)
    print("selftest", "OK" if sum(ok) >= 4 else "FAILED", ok)
    return sum(ok) >= 4


def load(store: str) -> list:
    return b10.load(store, SEARCH, NUDOTS)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=["measure", "strength", "selftest", "detect"])
    ap.add_argument("--query", nargs="*")
    ap.add_argument("--store")
    ap.add_argument("--target-h", type=float)
    a = ap.parse_args()
    configure()
    if a.cmd == "measure":
        ph = b6.photons([Path(q) for q in a.query])
        wins = measure(ph)
        Path(a.store).write_bytes(pickle.dumps([(w.side, w.mid_nominal, w.tc, w.x, w.w, w.ref, w.z2) for w in wins]))
        print("photons", len(ph["t"]), "windows", len(wins))
        return 0
    if a.cmd == "strength":
        print("median global H", round(float(np.median([w.peak()["H"] for w in load(a.store)])), 1))
        return 0
    if a.cmd == "selftest":
        return 0 if selftest(a.target_h) else 1
    res = b10.segment(load(a.store), T0, **PARAMS)
    OUT.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print("tracked", res["n_tracked"], "of", res["n_windows"], "| not global", res["tracked_not_global"], "| chains", res["chain_lengths"])
    for e in res["events"]:
        print(f"  {e['kind']:14s} range {e['range'][0]:.0f}-{e['range'][1]:.0f} likely {e['likely_window']} d {e['d_hz'] * 1e6:.2f} uHz step {e['step_hz'] and round(e['step_hz'] * 1e6, 2)} dnu/nu {e['d_hz'] / F0:.2e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
