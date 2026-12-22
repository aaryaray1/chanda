#!/usr/bin/env python3
"""B15 post hoc: carrier-test values on the B10 rule's events in strength-matched synthetic data (false-pass rate at faint strength)."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b15_census as b15  # noqa: E402

name, seeds, out = sys.argv[1], [int(s) for s in sys.argv[2].split(",")], Path(sys.argv[3])
res_dir = Path(__file__).resolve().parent.parent / "results"
hmed = json.loads((res_dir / f"B15-{name}.json").read_text())["median_H"]
tg = b15.b13v.Target(name); tg.configure()
rate = tg.match_rate(hmed)
rec = {"target": name, "median_H_real": hmed, "rate": rate, "runs": []}
for s in seeds:
    ph = tg.synthetic(s, rate)
    wins = tg.measure(ph)
    res = b15.b10.segment(wins, b15.T0, **tg.params)
    rows = [r for ch in res["chain_rows"] for r in ch]
    evs = []
    for e in res["events"]:
        if e["kind"] not in ("glitch", "glitch_in_gap"):
            continue
        true = any(e["range"][0] <= t <= e["range"][1] for t in ph["true"])
        c = b15.carrier(wins, rows, e["range"])
        evs.append({"kind": e["kind"], "range": e["range"], "d_hz": e["d_hz"], "true": true, "carrier": c})
    run = {"seed": s, "median_H": float(np.median([w.peak()["H"] for w in wins])), "events": evs}
    rec["runs"].append(run)
    print(json.dumps({"seed": s, "median_H": round(run["median_H"], 1), "events": [(x["kind"], x["true"], x["carrier"] and x["carrier"]["pass"], x["carrier"] and round(x["carrier"]["r_post"], 2), x["carrier"] and round(x["carrier"]["r_pre"], 2)) for x in evs]}), flush=True)
out.write_text(json.dumps(rec, indent=1, default=float))
