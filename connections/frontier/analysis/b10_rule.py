"""B10: a glitch-detection rule with the B8/B9 lessons. `calibrate` rescores the stored CTA 1 (B9) and J1023 (B8) windows against known glitches."""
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

EDGE = 3e-7
ALIASES = (43.6e-6, 87.2e-6, 130.8e-6)


def load(store: str, search: float, nudots: tuple) -> list:
    wins = []
    for side, mn, tc, x, ww, ref, z2 in pickle.loads(Path(store).read_bytes()):
        o = b8.Win.__new__(b8.Win)
        o.side, o.mid_nominal, o.tc, o.x, o.w, o.ref, o.z2, o.nudots = side, mn, tc, x, ww, ref, z2, nudots
        o.steps = np.arange(-int(round(search / b8.COARSE)), int(round(search / b8.COARSE)) + 1)
        o.nus = o.ref + o.steps * b8.COARSE
        wins.append(o)
    return wins


def pred(chain: list[dict], tm: float) -> float:
    if len(chain) == 1:
        p = chain[0]
        return p["nu"] + p["nudot_fold"] * (tm - p["mid"]) * 86400.0
    c = chain[-3:]
    t = np.array([r["mid"] for r in c]); n = np.array([r["nu"] for r in c])
    s = np.polyfit(t - t[-1], n - n[-1], 1)
    return n[-1] + s[1] + s[0] * (tm - t[-1])


def segment(wins: list, t0: float, tol: float, step_min: float, conf: tuple, hg: float = 30.0, hmin: float = 25.0, ratio: float = 2.0, step_max: float = 60e-6) -> dict:
    post = sorted([w for w in wins if w.side == "post"], key=lambda w: w.mid_nominal)
    glob = [w.peak() for w in post]
    def good(r, lo, hi, w):
        return r is not None and r["H"] >= hg and not r["nudot_edge"] and lo + EDGE <= r["nu"] <= hi - EDGE
    def band(i, p, lo, hi):
        r = post[i].peak(p + lo, p + hi)
        return r if good(r, p + lo, p + hi, post[i]) else None
    def gband(i, p):
        bands = [(step_min, step_max)]
        for al in ALIASES:
            bands = [bb for lo, hi in bands for bb in ((lo, min(hi, al - 3e-6)), (max(lo, al + 3e-6), hi)) if bb[0] < bb[1]]
        best = None
        for lo, hi in bands:
            r = band(i, p, lo, hi)
            if r is not None and (best is None or r["H"] > best["H"]):
                best = r
        return best
    early = [i for i, w in enumerate(post) if w.mid_nominal - t0 <= 200.0 and glob[i]["H"] >= hmin]
    a = max(early, key=lambda i: glob[i]["H"])
    back = [glob[a]]
    for j in range(a - 1, -1, -1):
        r = band(j, pred(back, post[j].tc), -tol, tol)
        if r is not None:
            back.append(r)
    chain = sorted(back, key=lambda r: r["mid"])
    chains, events, lost, i = [chain], [], 0, a + 1
    anchors = [glob[a]["mid_nominal"]]
    while i < len(post):
        p = pred(chain, post[i].tc)
        cont = band(i, p, -tol, tol)
        gb = gband(i, p) if i + 2 < len(post) else None
        if gb is not None and (cont is None or gb["H"] > ratio * cont["H"]):
            d = gb["nu"] - p
            cf = [band(j, pred(chain, post[j].tc), d + conf[0], d + conf[1]) for j in (i + 1, i + 2)]
            if all(c is not None for c in cf):
                events.append({"kind": "glitch", "last_pre": chain[-1]["mid_nominal"], "first_post": gb["mid_nominal"], "d_hz": float(d)})
                chain = [gb]; chains.append(chain); lost = 0; i += 1; continue
        if cont is not None:
            chain.append(cont); lost = 0; i += 1; continue
        lost += 1
        if lost >= 2:
            for j in range(i + 1, len(post)):
                g = glob[j]
                if g["H"] >= hg and not g["nudot_edge"]:
                    off = g["nu"] - pred(chain, g["mid"])
                    events.append({"kind": "glitch_in_gap" if off >= step_min else "lock_lost", "last_pre": chain[-1]["mid_nominal"], "first_post": g["mid_nominal"], "d_hz": float(off)})
                    chain = [g]; chains.append(chain); lost = 0; i = j + 1
                    anchors.append(g["mid_nominal"])
                    break
            else:
                break
            continue
        i += 1
    for e in events:
        pre = [r for c in chains for r in c if r["mid_nominal"] <= e["last_pre"]]
        pst = [r for c in chains for r in c if r["mid_nominal"] >= e["first_post"]]
        pre, pst = sorted(pre, key=lambda r: r["mid"])[-3:], sorted(pst, key=lambda r: r["mid"])[:3]
        med = np.median([r["H"] for r in pre + pst]) if pre + pst else 0
        strad = [r for r in pre[-1:] + pst[:1] if r["H"] < 0.5 * med]
        lo, hi = e["last_pre"] - 28.0, e["first_post"] + 28.0
        clean_pre = [r for r in pre if r not in strad][-2:]; clean_post = [r for r in pst if r not in strad][:2]
        tg = (e["last_pre"] + e["first_post"]) / 2
        likely = None
        if strad:
            s = strad[0]
            likely, tg = [s["mid_nominal"] - 28.0, s["mid_nominal"] + 28.0], s["mid_nominal"]
        step = None
        if len(clean_pre) == 2 and len(clean_post) == 2:
            fp = np.polyfit([r["mid"] - tg for r in clean_pre], [r["nu"] for r in clean_pre], 1)
            fq = np.polyfit([r["mid"] - tg for r in clean_post], [r["nu"] for r in clean_post], 1)
            step = float(fq[1] - fp[1])
        e |= {"epoch": tg, "range": [lo, hi], "likely_window": likely, "straddling": [r["mid_nominal"] for r in strad], "step_hz": step}
    tracked = [r for c in chains for r in c]
    gmap = {round(g["mid_nominal"]): g for g in glob}
    return {"events": events, "n_tracked": len(tracked), "n_windows": len(post),
            "tracked_not_global": [round(r["mid_nominal"]) for r in tracked if abs(gmap[round(r["mid_nominal"])]["nu"] - r["nu"]) > 5e-8],
            "chain_lengths": [len(c) for c in chains], "chains": [[r["mid_nominal"] for r in c] for c in chains], "chain_rows": chains, "anchors": anchors}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=["calibrate"])
    ap.add_argument("--cta1", required=True)
    ap.add_argument("--j1023", required=True)
    a = ap.parse_args()
    out = {}
    import b9_census as b9
    r = segment(load(a.cta1, b9.SEARCH, b9.NUDOTS), b9.T0, 1e-6, 1.6e-6, (-1.5e-6, 1e-6))
    out["cta1"] = r | {"known_yu2025": [56080, 56369, 57381, 58771, 59000, 59498]}
    r = segment(load(a.j1023, b8.SEARCH, b8.NUDOTS), b8.G0, 3e-6, 4.5e-6, (-12e-6, 3e-6))
    out["j1023"] = r | {"known_b8": [59551, 60335]}
    (b6.t01.RESULTS / "B10-calibration.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    for k, v in out.items():
        print("==", k, "| tracked", v["n_tracked"], "of", v["n_windows"], "| not global", v["tracked_not_global"], "| chains", v["chain_lengths"])
        for e in v["events"]:
            print(f"   {e['kind']:14s} epoch {e['epoch']:.0f} range {e['range'][0]:.0f}-{e['range'][1]:.0f} likely {e['likely_window']} d {e['d_hz']*1e6:6.2f} uHz step {e['step_hz'] and round(e['step_hz']*1e6, 2)} straddling {e['straddling']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
