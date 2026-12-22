#!/usr/bin/env python3
"""B16 post hoc: self-test at the real signal-to-noise (pulsed probability diluted to f*w) to calibrate epoch errors and coverage."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b16_coherent as c  # noqa: E402

target, store, f, seeds, out = sys.argv[1], Path(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), Path(sys.argv[5])
d = json.loads((c.RES / f"B15-{target}.json").read_text())
rows = [r for ch in d["result"]["chain_rows"] for r in ch]
steps = {(e["range"][0], e["range"][1]): e["step_hz"] for e in d["result"]["events"]}
t, w = c.load(store)
seg = c.SEG.get(target, 7.0)
rec = []
for k, (lo, hi, likely) in enumerate(c.EVENTS[target]):
    others = [(o[0], o[1]) for j, o in enumerate(c.EVENTS[target]) if j != k]
    for s in range(1, seeds + 1):
        seed = 1000 * (k + 1) + 37 * s + sum(map(ord, target))
        ts, init, tg_true, dnu_true = c.synth(t, f * w, lo, hi, seed, steps[(lo, hi)], rows)
        try:
            r = c.run_event(ts, w, rows, lo, hi, None, others, seg, init=init)
        except TypeError:
            r = {"verdict": "failed (too few TOAs on a side)"}
        x = {"event": [lo, hi], "seed": seed, "tg_true": tg_true, "verdict": r["verdict"]}
        if r["verdict"] == "fitted":
            x |= {"tg": r["tg"], "tg_range": r["tg_range"], "err_d": r["tg"] - tg_true, "covered": r["tg_range"][0] - 0.01 <= tg_true <= r["tg_range"][1] + 0.01,
                  "in_gap": r["gap"][0] <= tg_true <= r["gap"][1], "red_chi2": r["red_chi2"], "n_pre": r["n_pre"], "n_post": r["n_post"],
                  "connected": r["n_pre"] >= 10 and r["n_post"] >= 10 and r["red_chi2"] <= 3.0, "dnu_ratio": r["dnu"] / dnu_true}
        rec.append(x)
        print(json.dumps({k2: (round(v, 3) if isinstance(v, float) else v) for k2, v in x.items() if k2 not in ("tg_range",)}), flush=True)
        out.write_text(json.dumps(rec, indent=1, default=float))
out.write_text(json.dumps(rec, indent=1, default=float))
