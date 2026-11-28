#!/usr/bin/env python3
"""B4 addendum (2026-11-28, after B4's registration, before the outcome): Vela's current recovery state and a decelerating-recovery forecast, backtested at the same data length."""
from __future__ import annotations

import datetime as dt
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1_systematics as sy  # noqa: E402
import b1_vela as b1  # noqa: E402
import b2_convergence as b2  # noqa: E402
import t01_glitches as t01  # noqa: E402

TAUS = np.geomspace(20.0, 3000.0, 200)


def explin(tau: np.ndarray, nu: np.ndarray) -> tuple[float, float, np.ndarray, np.ndarray]:
    best = None
    for te_d in TAUS:
        te = te_d * 86400.0
        X = np.column_stack([np.ones_like(tau), tau, 0.5 * tau ** 2, te * (1 - np.exp(-tau / te))])
        sc = np.abs(X).max(axis=0)
        coef = np.linalg.lstsq(X / sc, nu, rcond=None)[0] / sc
        sse = float(((X @ coef - nu) ** 2).sum())
        if best is None or sse < best[0]:
            best = (sse, te, coef, X @ coef)
    return best[1], best[0], best[2], best[3]


def crossing(te: float, coef: np.ndarray, pre1: float) -> float | None:
    grid = np.arange(100.0, 4000.0, 1.0) * 86400.0
    nudot = coef[1] + coef[2] * grid + coef[3] * np.exp(-grid / te)
    return next((g / 86400.0 for g, v in zip(grid, nudot) if v >= pre1), None)


def window(te: float, coef: np.ndarray, pre1: float, step: float, tol: float = 0.10) -> tuple[float | None, float | None]:
    g = np.arange(100.0, 4000.0, 1.0)
    f = (coef[1] + coef[2] * g * 86400.0 + coef[3] * np.exp(-g * 86400.0 / te) - pre1) / step
    return next((d for d, v in zip(g, f) if v >= -tol), None), next((d for d, v in zip(g, f) if v >= tol), None)


def state(rows: list[dict], tg: float, end: float, rng=None, nboot: int = 0) -> dict:
    pre1, _ = sy.fit_c(rows, tg, "pre", -150.0, -7.0)
    post1, _ = sy.fit_c(rows, tg, "post", 100.0, 400.0)
    step = abs(post1 - pre1)
    last = [r for r in rows if r["side"] == "post" and end - 150.0 <= r["mid_nominal"] - tg <= end]
    slope = np.polyfit([(r["mid"] - tg) * 86400.0 for r in last], [r["nu"] for r in last], 1)[0]
    post = [r for r in rows if r["side"] == "post" and 100.0 <= r["mid_nominal"] - tg <= end]
    tau = np.array([(r["mid"] - tg) * 86400.0 for r in post])
    nu = np.array([r["nu"] for r in post]) - np.mean([r["nu"] for r in post])
    te, _, coef, model = explin(tau, nu)
    out = {"end_days": end, "n_windows": len(post), "state_frac": float((slope - pre1) / step), "explin_tau_e_days": te / 86400.0,
           "explin_crossing_days": crossing(te, coef, pre1), "within10_window_days": window(te, coef, pre1, step)}
    if nboot:
        res, n, blk, cs, ws = nu - model, len(nu), 5, [], []
        for _ in range(nboot):
            starts = rng.integers(0, n - blk + 1, size=n // blk + 1)
            r_b = np.concatenate([res[s:s + blk] for s in starts])[:n]
            te_b, _, c_b, _ = explin(tau, model + r_b)
            cs.append(crossing(te_b, c_b, pre1))
            ws.append(window(te_b, c_b, pre1, step))
        ok = np.array([c for c in cs if c is not None])
        out["boot"] = {"n": nboot, "no_crossing": nboot - len(ok), "p16": float(np.percentile(ok, 16)), "p50": float(np.median(ok)), "p84": float(np.percentile(ok, 84)),
                       "within10_lo_p16_p50_p84": [float(np.percentile([w[0] for w in ws], q)) for q in (16, 50, 84)],
                       "within10_hi_p16_p50_p84": [float(np.percentile([w[1] for w in ws], q)) for q in (16, 50, 84)]}
    return out


def main() -> int:
    b4 = json.loads((t01.RESULTS / "B4-forecasts.json").read_text(encoding="utf-8"))
    tg, rows, d_now = b4["glitch_mjd"], b4["rows"], b4["D_last"]
    rng = np.random.default_rng(20261128)
    now = state(rows, tg, d_now, rng, nboot=300)
    to_date = lambda d: (dt.date(1858, 11, 17) + dt.timedelta(days=int(tg + d))).isoformat()
    now["explin_crossing_mjd"] = tg + now["explin_crossing_days"] if now["explin_crossing_days"] else None
    now["explin_crossing_date"] = to_date(now["explin_crossing_days"]) if now["explin_crossing_days"] else None
    now["boot_dates"] = {k: to_date(now["boot"][k]) for k in ("p16", "p50", "p84")}
    now["within10_window_dates"] = [to_date(x) for x in now["within10_window_days"]]
    now["within10_boot_dates"] = {k: [to_date(x) for x in now["boot"][f"within10_{k}_p16_p50_p84"]] for k in ("lo", "hi")}
    back = {}
    for g in b1.GLITCHES:
        past = json.loads((b1.DATA / f"nu_sys_{int(g)}.json").read_text(encoding="utf-8"))
        t_obs = b2.NEXT[g] - g
        end = min(d_now, t_obs - 7.0)
        s = state(past, g, end)
        s["t_obs"] = t_obs
        s["abs_ln_error"] = abs(math.log(s["explin_crossing_days"] / t_obs)) if s["explin_crossing_days"] else None
        back[str(g)] = s
    out = {"note": "addendum after B4's registration (3918d50) and forecasts (c62eac3), before the outcome; method chosen after B2's post-hoc checks",
           "current_interval": now, "backtest_same_length": back}
    (t01.RESULTS / "B4-addendum.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("now:", json.dumps({k: v for k, v in now.items()}))
    for g, s in back.items():
        print(g, f"end {s['end_days']:.0f} state {100 * s['state_frac']:+.0f}% tau_e {s['explin_tau_e_days']:.0f} cross {s['explin_crossing_days']} t_obs {s['t_obs']:.0f} err {s['abs_ln_error']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
