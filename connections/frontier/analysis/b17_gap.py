#!/usr/bin/env python3
"""B17: the B15 pipeline on J1418-6058's 2018-19 gap (T0 = 57816, end 58824); writes results/B17-J1418-6058.json (pre-registered)."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b15_census as b15  # noqa: E402

T0, T_END, NAME = 57816.0, 58824.0, "J1418-6058"
b15.b13v.b12.T0 = b15.b13v.T0 = b15.T0 = T0
b15.b13v.T_END = T_END


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--query", nargs="+", required=True)
    ap.add_argument("--store", required=True)
    a = ap.parse_args()
    tg = b15.b13v.Target(NAME); tg.configure()
    out = {"target": NAME, "T0": T0, "T_END": T_END, "ephemeris": b15.eph.all_targets()[NAME], "params": {k: (list(v) if isinstance(v, tuple) else v) for k, v in tg.params.items()}}
    ph = b15.b6.photons([Path(q) for q in a.query])
    sel = ph["t"] < T_END + 1.0
    ph = {k: (v[sel] if isinstance(v, np.ndarray) and len(v) == len(sel) else v) for k, v in ph.items()}
    wins = tg.measure(ph)
    b15.b13v.store(wins, Path(a.store))
    hmed = float(np.median([w.peak()["H"] for w in wins]))
    out |= {"photons": int(len(ph["t"])), "windows": len(wins), "median_H": hmed}
    print(NAME, "photons", out["photons"], "windows", len(wins), "median H", round(hmed, 1), flush=True)
    st = tg.selftest(hmed); out["selftest"] = st
    if not st["pass"]:
        out["verdict"] = "not testable (self-test failed)"
    else:
        res = b15.b10.segment(wins, T0, **tg.params)
        sup = b15.b12s.supplement(wins, T0, tg.params)
        rows = [r for ch in res["chain_rows"] for r in ch]
        for e in res["events"]:
            if e["kind"] in ("glitch", "glitch_in_gap"):
                e["carrier"] = b15.carrier(wins, rows, e["range"])
        out |= {"verdict": "searched", "result": res, "end_zone": {k: sup[k] for k in ("last_tracked", "end_zone", "end_zone_candidate_posthoc", "anchors")}}
        gl = [e for e in res["events"] if e["kind"] in ("glitch", "glitch_in_gap")]
        h1 = [e for e in gl if e["range"][1] >= 58194.0 and e["range"][0] <= 58628.0 and e.get("carrier") and e["carrier"]["pass"]]
        tot = sum((e["step_hz"] if e.get("step_hz") is not None else e["d_hz"]) for e in h1)
        out["score"] = {"H_B17_1": bool(h1), "H_B17_2": bool(h1) and 38e-6 <= tot <= 50e-6, "summed_step_hz": tot,
                        "H_B17_3": not any(e["range"][1] < 58194.0 for e in gl), "h1_events": h1}
        print(json.dumps(out["score"], default=float), flush=True)
    Path(__file__).resolve().parent.parent.joinpath("results", f"B17-{NAME}.json").write_text(json.dumps(out, indent=1, default=float))
    print(NAME, "verdict", out["verdict"], flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
