#!/usr/bin/env python3
"""Post hoc: can 14-day LAT frequencies detect Vela mini-glitches? Sliding cubic-plus-step fits, calibrated on the catalogued MJD 56922 glitch."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1_vela as b1  # noqa: E402
import b2_convergence as b2  # noqa: E402
import t01_glitches as t01  # noqa: E402


def scan(rows: list[dict], tg: float, end: float, half: float = 120.0) -> list[tuple]:
    post = sorted([r for r in rows if r["side"] == "post" and 30.0 <= r["mid"] - tg <= end], key=lambda r: r["mid"])
    t, nu, out = np.array([r["mid"] for r in post]), np.array([r["nu"] for r in post]), []
    for T in np.arange(t[0] + 40, t[-1] - 40, 2.0):
        m = (t > T - half) & (t < T + half)
        if m.sum() < 10:
            continue
        x, y = (t[m] - T) / half, (nu[m] - nu[m].mean()) * 1e9
        X = np.column_stack([np.ones_like(x), x, x ** 2, x ** 3, (x > 0).astype(float)])
        c = np.linalg.lstsq(X, y, rcond=None)[0]
        r = y - X @ c
        s2 = r @ r / (len(y) - 5)
        out.append((float(T), float(c[4]), float(c[4] / np.sqrt(s2 * np.linalg.inv(X.T @ X)[4, 4]))))
    return out


def main() -> int:
    res = {}
    for g in b1.GLITCHES:
        sc = scan(json.loads((b1.DATA / f"nu_sys_{int(g)}.json").read_text(encoding="utf-8")), g, b2.NEXT[g] - g - 7)
        top = max(sc, key=lambda s: abs(s[2]))
        res[str(g)] = {"max_abs_z": {"mjd": top[0], "step_nHz": top[1], "z": top[2]}}
        if int(g) == 56556:
            k = min(sc, key=lambda s: abs(s[0] - 56922))
            res[str(g)]["at_56922"] = {"step_nHz": k[1], "z": k[2], "catalogue_step_nHz": 4.5}
        print(g, json.dumps(res[str(g)]))
    (t01.RESULTS / "B4-stepscan-posthoc.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
