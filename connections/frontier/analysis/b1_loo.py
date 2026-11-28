#!/usr/bin/env python3
"""B1 post hoc (exploratory, not registered): leave-one-out bias calibration of the blind t0(400) - scale each by the median t_obs/t0 of the other four intervals."""
import json
import math
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parent.parent / "results"
iv = json.loads((R / "B1-results.json").read_text(encoding="utf-8"))["primary"]["intervals"]
ratio = [x["t_obs"] / x["t0"] for x in iv]
rows, wins = [], 0
for i, x in enumerate(iv):
    k = float(np.median([r for j, r in enumerate(ratio) if j != i]))
    pred = k * x["t0"]
    e = abs(math.log(pred / x["t_obs"]))
    wins += e < x["e_baseline"]
    rows.append({"glitch": x["glitch"], "t0": x["t0"], "loo_ratio": k, "pred": pred, "t_obs": x["t_obs"], "e_model": e, "e_baseline": x["e_baseline"]})
out = {"note": "post hoc, exploratory", "rows": rows, "wins": wins, "median_e_model": float(np.median([r["e_model"] for r in rows])),
       "median_e_baseline": float(np.median([r["e_baseline"] for r in rows]))}
(R / "B1-loo-posthoc.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
for r in rows:
    print(f"{r['glitch']}: t0 {r['t0']:.0f} x {r['loo_ratio']:.3f} = {r['pred']:.0f} vs {r['t_obs']:.0f} | e {r['e_model']:.3f} vs base {r['e_baseline']:.3f}")
print("wins", wins, "of 5; median e", round(out["median_e_model"], 3), "vs baseline", round(out["median_e_baseline"], 3))
