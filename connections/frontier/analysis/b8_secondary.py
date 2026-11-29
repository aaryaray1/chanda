"""B8 secondary outputs (registered: drift curves, step sizes) and the post-hoc end-zone check, from the frozen B8 measurement."""
from __future__ import annotations

import json
import math
import pickle
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b8_after2019 as b8  # noqa: E402


def load(store: str) -> list:
    wins = []
    for side, mn, tc, x, ww, ref, z2 in pickle.loads(Path(store).read_bytes()):
        o = b8.Win.__new__(b8.Win)
        o.side, o.mid_nominal, o.tc, o.x, o.w, o.ref, o.z2, o.nudots = side, mn, tc, x, ww, ref, z2, b8.NUDOTS
        o.steps = np.arange(-int(round(b8.SEARCH / b8.COARSE)), int(round(b8.SEARCH / b8.COARSE)) + 1)
        o.nus = o.ref + o.steps * b8.COARSE
        wins.append(o)
    return wins


def main() -> int:
    res = json.loads(b8.OUT.read_text(encoding="utf-8"))
    tracked = res["tracked"]
    out = {"drift": {}, "steps": {}}
    for iv in res["intervals"]:
        ts, nxt = iv["start"], iv["next"]
        chain = [r for r in tracked if r["side"] == "post" and r["mid_nominal"] >= ts and (nxt is None or r["mid_nominal"] < nxt)]
        prev = [r for r in tracked if (r["mid_nominal"] < ts)]
        pre = [r for r in prev if -150.0 <= r["mid_nominal"] - ts <= -7.0]
        last = max(r["mid_nominal"] - ts for r in chain)
        curve = {}
        for d in list(range(300, int(last) + 1, 100)) + ["last"]:
            hi = last if d == "last" else float(d)
            curve[str(d)] = b8.fit_t0(pre, [r for r in chain if 60.0 <= r["mid_nominal"] - ts <= hi], ts).get("t0")
        out["drift"][iv["label"]] = curve
        f = iv["full_fit"]
        out["steps"][iv["label"]] = {"nudot_step_full": (f.get("nudot_post", np.nan) - f.get("nudot_pre", np.nan)) if f.get("nudot_pre") is not None else None}
    for g in res["glitches"]:
        out["steps"][f"glitch_{g['t_g']:.0f}"] = {"dnu_hz": g["step_hz"], "dnu_over_nu": g["step_hz"] / 8.9604}
    if len(sys.argv) > 1:
        wins = sorted([w for w in load(sys.argv[1]) if w.side == "post"], key=lambda w: w.mid_nominal)
        c = sorted([r for r in tracked if r["side"] == "post" and r["mid_nominal"] >= res["glitches"][-1]["t_g"]], key=lambda r: r["mid"])
        p1, p2 = c[-1], c[-2]
        s = (p1["nu"] - p2["nu"]) / (p1["mid"] - p2["mid"])
        tail = []
        for w in wins:
            if w.mid_nominal <= p1["mid_nominal"]:
                continue
            pred = p1["nu"] + s * (w.tc - p1["mid"])
            a, b = w.peak(pred - 3e-6, pred + 3e-6), w.peak(pred + 4.5e-6, pred + 60e-6)
            tail.append({"mid_nominal": w.mid_nominal, "H_in_chain": a["H"], "H_glitch_band": b["H"], "offset_hz": b["nu"] - pred})
        post = [t for t in tail if t["H_glitch_band"] >= b8.H_GUIDED]
        cand = None
        if post:
            first = min(post, key=lambda t: t["mid_nominal"])
            lo = p1["mid_nominal"]
            cand = {"t_g": (lo + first["mid_nominal"]) / 2, "half_width": (first["mid_nominal"] - lo) / 2, "dnu_hz": first["offset_hz"], "confirming_windows": len(post) - 1}
            j8 = res["intervals"][-1]
            t_obs = cand["t_g"] - j8["start"]
            cand |= {"J8_t_obs": t_obs, "J8_t0": j8["t0"], "J8_e_m": abs(math.log(j8["t0"] / t_obs)), "J8_e_b": abs(math.log(j8["baseline"] / t_obs))}
        out["end_zone"] = {"after_last_tracked": p1["mid_nominal"], "windows": tail, "candidate_posthoc": cand}
    (b8.b6.t01.RESULTS / "B8-secondary.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps(out, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
