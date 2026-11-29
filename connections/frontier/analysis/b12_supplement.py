"""B12-A1 supplementary outputs (output only): end-zone record and anchor alias check, on re-measured windows."""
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
import b12_census as b12  # noqa: E402

AL = 43.6e-6


def supplement(wins: list, t0: float, params: dict) -> dict:
    res = b10.segment(wins, t0, **params)
    post = sorted([w for w in wins if w.side == "post"], key=lambda w: w.mid_nominal)
    final = res["chain_rows"][-1]
    last = max(r["mid_nominal"] for r in final)
    tail = []
    for w in post:
        if w.mid_nominal <= last:
            continue
        g = w.peak()
        tail.append({"mid_nominal": w.mid_nominal, "H": g["H"], "offset_hz": g["nu"] - b10.pred(final, g["mid"])})
    cand = None
    good = [t for t in tail if t["offset_hz"] >= params["step_min"] and t["H"] >= params["hg"]]
    for i in range(len(good) - 1):
        if abs(good[i]["offset_hz"] - good[i + 1]["offset_hz"]) <= 3e-6:
            cand = {"first": good[i]["mid_nominal"], "offset_hz": good[i]["offset_hz"], "n_agreeing": 2, "range": [last - 28.0, good[i]["mid_nominal"] + 28.0]}
            break
    anchors = []
    for am in res["anchors"]:
        k = next(j for j, w in enumerate(post) if w.mid_nominal == am)
        w = post[k]; g = w.peak()
        i0 = int(np.argmin(np.abs(w.nus - g["nu"])))
        zmax = w.z2[:, i0].max()
        side = []
        for m in (1, 2, 3, 4):
            for sgn in (1, -1):
                j = i0 + sgn * int(round(m * AL / b8.COARSE))
                if 0 <= j < w.z2.shape[1]:
                    side.append(float(w.z2[:, max(0, j - 3):j + 4].max() / zmax))
        persist = None
        if k + 1 < len(post):
            n = post[k + 1].peak()
            persist = bool(abs(n["nu"] - b10.pred([g], n["mid"])) < params["tol"])
        anchors.append({"mid_nominal": am, "H": g["H"], "max_alias_ratio": max(side) if side else None, "alias_flag": bool(side and max(side) >= 0.9), "persists": persist})
    return {"events": res["events"], "chains": res["chains"], "tracked_not_global": res["tracked_not_global"], "last_tracked": last,
            "end_zone": tail, "end_zone_candidate_posthoc": cand, "anchors": anchors}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", required=True)
    ap.add_argument("--query", nargs="*")
    ap.add_argument("--store", required=True)
    a = ap.parse_args()
    if a.target == "J1709-4429":
        import b11_j1709 as b11
        b11.configure()
        wins, t0, params = b11.load(a.store), b11.T0, b11.PARAMS
    else:
        tg = b12.Target(a.target)
        tg.configure()
        if Path(a.store).exists():
            wins = b10.load(a.store, b12.SEARCH, tg.nudots)
        else:
            wins = tg.measure(b6.photons([Path(q) for q in a.query]))
            Path(a.store).write_bytes(pickle.dumps([(w.side, w.mid_nominal, w.tc, w.x, w.w, w.ref, w.z2) for w in wins]))
        t0, params = b12.T0, tg.params
    out = supplement(wins, t0, params)
    (b6.t01.RESULTS / f"B12-supplement-{a.target}.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(a.target, "last tracked", out["last_tracked"], "| end zone", [(round(t["mid_nominal"]), round(t["H"]), round(t["offset_hz"] * 1e6, 2)) for t in out["end_zone"]],
          "| candidate", out["end_zone_candidate_posthoc"], "| anchors", [(round(x["mid_nominal"]), x["alias_flag"], x["persists"], x["max_alias_ratio"] and round(x["max_alias_ratio"], 2)) for x in out["anchors"]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
