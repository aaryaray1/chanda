#!/usr/bin/env python3
"""B17 post hoc: the frozen B16 fitter (run_event) on the 2018 J1418-6058 event, plus a matched signal-to-noise calibration (pulsed probability 0.1*w)."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b16_coherent as c  # noqa: E402

store, out, seeds = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3])
c.T_DATA = (57816.0, 58824.0)
d = json.loads((c.RES / "B17-J1418-6058.json").read_text())
rows = [r for ch in d["result"]["chain_rows"] for r in ch]
ev = [e for e in d["result"]["events"] if e["kind"] == "glitch"][0]
lo, hi, step = ev["range"][0], ev["range"][1], ev["step_hz"]
t, w = c.load(store)
real = c.run_event(t, w, rows, lo, hi, None, [], 7.0)
real["tests"] = c.tests(real, step)
print(json.dumps({k: v for k, v in real.items() if k != "likely"}, default=float), flush=True)
cal = []
for s in range(1, seeds + 1):
    ts, init, tg_true, dnu_true = c.synth(t, 0.1 * w, lo, hi, 7000 + 37 * s, step, rows)
    try:
        r = c.run_event(ts, w, rows, lo, hi, None, [], 7.0, init=init)
    except TypeError:
        r = {"verdict": "failed"}
    x = {"seed": s, "tg_true": tg_true, "verdict": r["verdict"]}
    if r["verdict"] == "fitted":
        x |= {"err_d": r["tg"] - tg_true, "red_chi2": r["red_chi2"], "connected": r["n_pre"] >= 10 and r["n_post"] >= 10 and r["red_chi2"] <= 3.0, "dnu_ratio": r["dnu"] / dnu_true}
    cal.append(x)
    print(json.dumps(x, default=float), flush=True)
con = [x for x in cal if x.get("connected")]
err = np.abs([x["err_d"] for x in con]) if con else np.array([])
summ = {"connected": len(con), "runs": len(cal), "q68_d": float(np.quantile(err, 0.68)) if len(err) else None, "q90_d": float(np.quantile(err, 0.9)) if len(err) else None,
        "dnu_ratio_range": [min(x["dnu_ratio"] for x in con), max(x["dnu_ratio"] for x in con)] if con else None}
print(json.dumps(summ), flush=True)
out.write_text(json.dumps({"real": real, "calibration": cal, "summary": summ}, indent=1, default=float))
