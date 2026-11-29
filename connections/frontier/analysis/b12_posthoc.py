"""B12 post-hoc diagnostics for a glitch_in_gap event: stacked-offset spectrum and gap-window hypotheses (post hoc, not registered)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b8_after2019 as b8  # noqa: E402
import b10_rule as b10  # noqa: E402
import b12_census as b12  # noqa: E402

AL = 43.6e-6


def fit(rows: list, deg: int = 1):
    t = np.array([r["mid"] for r in rows]); n = np.array([r["nu"] for r in rows]); t0 = t.mean()
    c = np.polyfit(t - t0, n, deg)
    return lambda tm: float(np.polyval(c, tm - t0)), float(np.std(n - np.polyval(c, t - t0)))


def stacked(wins: list, f, tg: float, offs: np.ndarray, slopes: np.ndarray) -> np.ndarray:
    s = np.full((len(slopes), len(offs)), 0.0)
    for w in wins:
        zm = w.z2.max(axis=0)
        for k, sl in enumerate(slopes):
            nu = f(w.tc) + offs + sl * (w.tc - tg) / 1000.0
            i = np.clip(np.round((nu - w.nus[0]) / b8.COARSE).astype(int), 0, len(w.nus) - 1)
            s[k] += zm[i]
    return s


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", required=True)
    ap.add_argument("--store", required=True)
    a = ap.parse_args()
    tg = b12.Target(a.target); tg.configure()
    wins = sorted([w for w in b10.load(a.store, b12.SEARCH, tg.nudots) if w.side == "post"], key=lambda w: w.mid_nominal)
    res = json.loads((b6.t01.RESULTS / f"B12-supplement-{a.target}.json").read_text())
    ch = res["chains"]
    rows = json.loads((b6.t01.RESULTS / f"B12-{a.target}.json").read_text())["result"]["chain_rows"]
    out = {"target": a.target, "note": "post hoc; not part of the B12 registration"}
    f1, rms1 = fit(rows[0]); f2, rms2 = fit(rows[1])
    g_lo, g_hi = max(ch[0]), min(ch[1])
    out["pre_fit_rms_uHz"], out["post_fit_rms_uHz"] = rms1 * 1e6, rms2 * 1e6
    offs = np.arange(-200e-6, 200e-6 + 1e-12, b8.COARSE)
    slopes = np.arange(-8e-6, 8.01e-6, 1e-6)
    post = [w for w in wins if w.mid_nominal >= g_hi]
    pre = [w for w in wins if w.mid_nominal <= g_lo]
    tracked = {r["mid_nominal"] for r in rows[1]}
    untr = [w for w in post if w.mid_nominal not in tracked]
    for name, ws, f, t_ref in (("post_vs_pre_extrapolation", post, f1, g_hi), ("post_untracked_only", untr, f1, g_hi), ("pre_vs_own_fit", pre, f1, g_lo)):
        s = stacked(ws, f, t_ref, offs, slopes).max(axis=0)
        k = int(np.argmax(s))
        far = np.ones_like(offs, bool)
        far[np.abs(offs - offs[k]) < 5e-6] = False
        for m in (1, 2, 3, 4):
            for sg in (1, -1):
                far[np.abs(offs - offs[k] - sg * m * AL) < 3e-6] = False
        bg = s[far]
        z0 = s[np.argmin(np.abs(offs))]
        out[name] = {"n_windows": len(ws), "peak_offset_uHz": offs[k] * 1e6, "peak_S": float(s[k]), "S_at_zero": float(z0),
                     "bg_median": float(np.median(bg)), "bg_max": float(bg.max()), "bg_std": float(bg.std()),
                     "peak_sigma": float((s[k] - np.median(bg)) / bg.std()), "zero_sigma": float((z0 - np.median(bg)) / bg.std()),
                     "alias_S": {f"{sg*m*43.6:+.1f}": float(s[np.argmin(np.abs(offs - offs[k] - sg * m * AL))]) for m in (1, 2) for sg in (1, -1)},
                     "sidelobe_max_S": {f"{sg*m*43.8:+.1f}+-3": float(s[np.abs(offs - offs[k] - sg * m * 43.8e-6) <= 3e-6].max()) for m in (1, 2, 4) for sg in (1, -1)},
                     "daily_S": {f"{x:+.2f}": float(s[np.argmin(np.abs(offs - x * 1e-6))]) for x in (0.0, 0.45, 11.57, 23.15, 34.72, 46.30, -23.15)}}
    gap = []
    for w in wins:
        if g_lo - 60 <= w.mid_nominal <= g_hi + 60:
            p1 = w.peak(f1(w.tc) - 3e-6, f1(w.tc) + 3e-6); p2 = w.peak(f2(w.tc) - 3e-6, f2(w.tc) + 3e-6); g = w.peak()
            gap.append({"mid_nominal": w.mid_nominal, "H_pre_hyp": p1["H"], "H_post_hyp": p2["H"], "H_global": g["H"],
                        "global_off_pre_uHz": (g["nu"] - f1(w.tc)) * 1e6, "n": len(w.x)})
    out["gap_windows"] = gap
    ta = np.array([r["mid"] for r in rows[0] + rows[1]]); na = np.array([r["nu"] for r in rows[0] + rows[1]])
    tm = 0.5 * (g_lo + g_hi); x = (ta - tm) / 1000.0; hv = (ta > tm).astype(float); n0 = na.mean()
    A = np.vstack([np.ones_like(x), x, 0.5 * x ** 2, hv, hv * x]).T
    sol, *_ = np.linalg.lstsq(A, na - n0, rcond=None); r = na - n0 - A @ sol
    cov = np.linalg.inv(A.T @ A) * r.var(ddof=5)
    u = np.array([1.0, 1 / 8.64e7, 1 / 8.64e7 ** 2, 1.0, 1 / 8.64e7]); sol, cov = sol * u, cov * np.outer(u, u)
    out["joint_fit"] = {"model": "nu = a + b x + c x^2/2 + H(x)(dnu + dnudot x), x from mid-gap", "rms_uHz": float(r.std() * 1e6),
                        "nuddot": float(sol[2]), "nuddot_err": float(cov[2, 2] ** 0.5), "dnu_uHz": float(sol[3] * 1e6), "dnu_err_uHz": float(cov[3, 3] ** 0.5 * 1e6),
                        "dnudot": float(sol[4]), "dnudot_err": float(cov[4, 4] ** 0.5), "dnudot_over_nudot": float(sol[4] / sol[1])}
    for i, c in enumerate(rows):
        tt = np.array([q["mid"] for q in c]); nn = np.array([q["nu"] for q in c])
        out[f"chain{i}_rms_linear_quadratic_uHz"] = [float((nn - np.polyval(np.polyfit(tt - tt.mean(), nn, d), tt - tt.mean())).std() * 1e6) for d in (1, 2)]
    out["step_at_mid_uHz"] = (f2((g_lo + g_hi) / 2) - f1((g_lo + g_hi) / 2)) * 1e6
    (b6.t01.RESULTS / f"B12-posthoc-{a.target}.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps(out, indent=1, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
