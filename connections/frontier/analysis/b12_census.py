"""B12: frozen-B10 glitch census of seven LAT pulsars since 2019. Registered in prereg/B12-lat-glitch-census.md."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b8_after2019 as b8  # noqa: E402
import b10_rule as b10  # noqa: E402

TARGETS = {
    "J0633+0632": (98.43421, 6.5430, 3.3625291588, -8.9991e-13, -2.0e-23, 54945.0),
    "J1413-6205": (213.3746, -62.0939, 9.112389504, -2.2984e-12, 0.0, 54800.0),
    "J1732-3131": (263.13975, -31.5231, 5.0879411200, -7.2609e-13, 0.0, 54933.0),
    "J1809-2332": (272.45937, -23.53963, 6.8125205463, -1.597480e-12, 0.0, 54935.0),
    "J1813-1246": (273.34904, -12.7664, 20.802023359, -7.60023e-12, 0.0, 54954.0),
    "J1838-0537": (279.73342, -5.6192, 6.86085228094, -2.12156957e-11, 0.0, 56251.0),
    "J1907+0602": (286.97808, 6.03803, 9.3779822336, -7.63559e-12, 1.88e-22, 54935.0),
}
T0, SEARCH = 58600.0, 1e-3


class Target:
    def __init__(self, name: str):
        self.name = name
        self.ra, self.dec, self.f0, self.f1, self.f2, self.pe = TARGETS[name]
        self.nudots = tuple(self.f1 + k * 5e-14 for k in range(-20, 21))
        sm = 5e-7 * self.f0
        if self.f0 >= 6.0:
            self.params = dict(tol=3e-6, step_min=sm, conf=(-12e-6, 3e-6), hg=30.0, hmin=25.0, ratio=2.0)
        else:
            self.params = dict(tol=1e-6, step_min=sm, conf=(-1.5e-6, 1e-6), hg=30.0, hmin=25.0, ratio=2.0)

    def nu_ref(self, t: float) -> float:
        x = (t - self.pe) * 86400.0
        return self.f0 + self.f1 * x + 0.5 * self.f2 * x ** 2

    def configure(self) -> None:
        b6.RA, b6.DEC = self.ra, self.dec
        b8.nu_ref, b8.SEARCH = self.nu_ref, SEARCH

    def measure(self, ph: dict) -> list:
        sel = ph["theta"] < 2.0
        t, w = ph["t"][sel], ph["w"][sel]
        wins, k = [], 0
        while T0 + 56.0 * (k + 1) <= float(t.max()):
            a, b = T0 + 56.0 * k, T0 + 56.0 * (k + 1)
            m = (t >= a) & (t < b)
            if m.sum() >= 50:
                wins.append(b8.Win(t[m], w[m], "post", (a + b) / 2, self.nudots))
            k += 1
        return wins

    def synthetic(self, seed: int, rate: float, span: float = 1700.0) -> dict:
        rng = np.random.default_rng(seed)
        sm = self.params["step_min"]
        gl = [(T0 + 500.0, 2.5 * sm, -1e-3 * abs(self.f1)), (T0 + 1100.0, 1.5 * sm, -5e-4 * abs(self.f1))]
        def phase(t):
            x = (t - self.pe) * 86400.0
            p = self.f0 * x + 0.5 * self.f1 * x ** 2 + self.f2 * x ** 3 / 6.0
            y0 = (t - T0) * 86400.0
            p = p + 0.5 * -2e-13 * y0 ** 2
            for tg, dn, dnd in gl:
                y = np.clip((t - tg) * 86400.0, 0, None)
                p = p + dn * y + 0.5 * dnd * y ** 2
            return p
        n_bg, n_sig = int(110 * span), max(1, int(rate * span))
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

    def match_rate(self, target_h: float) -> float:
        rate = 6.0
        for _ in range(4):
            h = float(np.median([w.peak()["H"] for w in self.measure(self.synthetic(99, rate, span=56.0 * 3))]))
            rate *= (target_h / max(h, 1.0)) ** 0.5
        return rate

    def selftest(self, target_h: float) -> dict:
        rate = self.match_rate(target_h)
        runs = []
        for s in (1, 2, 3, 4, 5):
            ph = self.synthetic(s, rate)
            wins = self.measure(ph)
            hmed = float(np.median([w.peak()["H"] for w in wins]))
            res = b10.segment(wins, T0, **self.params)
            gl = [e for e in res["events"] if e["kind"] in ("glitch", "glitch_in_gap")]
            found = {tg for tg in ph["true"] for e in gl if e["range"][0] <= tg <= e["range"][1]}
            false = [e for e in gl if not any(e["range"][0] <= tg <= e["range"][1] for tg in ph["true"])]
            runs.append({"seed": s, "median_H": hmed, "found": len(found), "false": len(false), "ok": len(found) == 2 and not false})
            print(self.name, "selftest seed", s, runs[-1], flush=True)
        return {"rate": rate, "runs": runs, "pass": sum(r["ok"] for r in runs) >= 4}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", required=True, choices=list(TARGETS))
    ap.add_argument("--query", nargs="+", required=True)
    a = ap.parse_args()
    tg = Target(a.target)
    tg.configure()
    out = {"target": a.target, "params": {k: (list(v) if isinstance(v, tuple) else v) for k, v in tg.params.items()}}
    ph = b6.photons([Path(q) for q in a.query])
    wins = tg.measure(ph)
    hmed = float(np.median([w.peak()["H"] for w in wins]))
    out |= {"photons": int(len(ph["t"])), "windows": len(wins), "median_H": hmed}
    print(a.target, "photons", out["photons"], "windows", len(wins), "median H", round(hmed, 1), flush=True)
    if hmed < 30.0:
        out["verdict"] = "too faint"
    else:
        st = tg.selftest(hmed)
        out["selftest"] = st
        if not st["pass"]:
            out["verdict"] = "not testable (self-test failed)"
        else:
            res = b10.segment(wins, T0, **tg.params)
            out |= {"verdict": "searched", "result": res}
            print(a.target, "tracked", res["n_tracked"], "of", res["n_windows"], "chains", res["chain_lengths"], "not global", res["tracked_not_global"], flush=True)
            for e in res["events"]:
                print(f"  {a.target} {e['kind']} range {e['range'][0]:.0f}-{e['range'][1]:.0f} d {e['d_hz'] * 1e6:.2f} uHz step {e['step_hz'] and round(e['step_hz'] * 1e6, 2)} dnu/nu {e['d_hz'] / tg.f0:.2e}", flush=True)
    (b6.t01.RESULTS / f"B12-{a.target}.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(a.target, "verdict", out["verdict"], flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
