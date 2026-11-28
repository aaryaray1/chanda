#!/usr/bin/env python3
"""B5 (post hoc measurement, not registered): Vela's pre-glitch spin-down rates 2010-2024 from LAT photons, the braking index they imply, and the secular drift of the full-recovery reference."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1_systematics as sy  # noqa: E402
import b1_vela as b1  # noqa: E402
import b2_convergence as b2  # noqa: E402
import t01_glitches as t01  # noqa: E402

GROVER = {57734.5: -1.556383e-11, 58515.6: -1.555659e-11, 59417.2: -1.5550e-11, 60429.9: -1.5530e-11}  # their Table 1, pre-glitch nudot


def braking(g: np.ndarray, v: np.ndarray) -> tuple[float, float]:
    t = g * 86400.0
    A = np.column_stack([np.ones(len(t)), t - t.mean()])
    c = np.linalg.lstsq(A, v, rcond=None)[0]
    r = v - A @ c
    se = np.sqrt(r @ r / (len(t) - 2) / ((t - t.mean()) ** 2).sum())
    return float(b1.F0 * c[1] / c[0] ** 2), float(b1.F0 * se / c[0] ** 2)


def main() -> int:
    b4 = json.loads((t01.RESULTS / "B4-forecasts.json").read_text(encoding="utf-8"))
    sets = [(g, json.loads((b1.DATA / f"nu_sys_{int(g)}.json").read_text(encoding="utf-8"))) for g in b1.GLITCHES] + [(b4["glitch_mjd"], b4["rows"])]
    rng = np.random.default_rng(20261128)
    pre = []
    for g, rows in sets:
        v, _ = sy.fit_c(rows, g, "pre", -150.0, -7.0)
        sd = float(np.std([sy.fit_c(rows, g, "pre", -150.0, -7.0, rng)[0] for _ in range(300)]))
        pre.append({"glitch": g, "nudot_pre": v, "boot_sd": sd, "grover_table": GROVER.get(g)})
    g = np.array([p["glitch"] for p in pre])
    v = np.array([p["nudot_pre"] for p in pre])
    subsets = {"all six (2010-2024)": [0, 1, 2, 3, 4, 5], "Grover et al.'s four epochs (2016-2024)": [2, 3, 4, 5],
               "2016-2021, without 2024": [2, 3, 4], "2010-2021, without 2024": [0, 1, 2, 3, 4]}
    n = {k: braking(g[i], v[i]) for k, i in subsets.items()}
    gk = sorted(GROVER)
    n["Grover et al.'s table values, unweighted"] = braking(np.array(gk), np.array([GROVER[k] for k in gk]))
    ph = json.loads((t01.RESULTS / "B2-posthoc.json").read_text(encoding="utf-8"))
    drift = {}
    for gg, rows in sets[:5]:
        p1, _ = sy.fit_c(rows, gg, "pre", -150.0, -7.0)
        q1, _ = sy.fit_c(rows, gg, "post", 100.0, 400.0)
        step, T, f = abs(q1 - p1), (b2.NEXT[gg] - gg) * 86400.0, ph[str(gg)]["end_nudot_minus_pre_over_step"]
        drift[str(gg)] = {"state": f, **{f"state_corrected_n{nb}": f - nb * p1 ** 2 / b1.F0 * T / step for nb in (1.4, 2.9)}}
    rms = float(np.std(v - np.polyval(np.polyfit(g, v, 1), g), ddof=2))
    out = {"note": "post hoc measurement", "pre_glitch": pre, "braking_index": n, "scatter_rms_about_linear": rms,
           "median_boot_sd": float(np.median([p["boot_sd"] for p in pre])), "end_state_with_secular_drift": drift}
    (t01.RESULTS / "B5-braking-index-posthoc.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for p in pre:
        gr = f" | Grover {p['grover_table']:.6e} (diff {p['nudot_pre'] - p['grover_table']:+.1e})" if p["grover_table"] else ""
        print(f"{p['glitch']}: {p['nudot_pre']:.6e} ± {p['boot_sd']:.1e}{gr}")
    for k, (a, b) in n.items():
        print(f"n, {k}: {a:.2f} ± {b:.2f}")
    print(f"scatter {rms:.1e} vs median bootstrap error {out['median_boot_sd']:.1e}")
    for k, d in drift.items():
        print(k, {kk: f"{100 * vv:+.0f}%" for kk, vv in d.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
