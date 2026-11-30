"""B13 post-hoc diagnostics for each event between consecutive chains: stacked-offset spectra against the pre-chain extrapolation, alias checks and a local step fit (post hoc, not registered)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b8_after2019 as b8  # noqa: E402
import b12_posthoc as p12  # noqa: E402
import b13_validation as b13  # noqa: E402

NLOC = 6


def line(rows: list):
    if len(rows) >= 2:
        return p12.fit(rows)
    r = rows[0]
    return (lambda tm: r["nu"] + r["nudot_fold"] * (tm - r["mid"]) * 86400.0), 0.0


def spectrum(ws: list, f, t_ref: float, offs: np.ndarray, slopes: np.ndarray) -> dict:
    if not ws:
        return {"n_windows": 0}
    s2 = p12.stacked(ws, f, t_ref, offs, slopes)
    s = s2.max(axis=0); k = int(np.argmax(s))
    far = np.ones_like(offs, bool)
    far[np.abs(offs - offs[k]) < 5e-6] = False; far[np.abs(offs) < 5e-6] = False
    for m in (1, 2, 3, 4):
        for sg in (1, -1):
            far[np.abs(offs - offs[k] - sg * m * 43.8e-6) < 3e-6] = False
    bg = s[far]; z0 = s[np.argmin(np.abs(offs))]
    win = lambda c, h=3e-6: float(s[np.abs(offs - c) <= h].max())
    return {"n_windows": len(ws), "peak_offset_uHz": offs[k] * 1e6, "best_slope_uHz_per_kd": float(slopes[int(np.argmax(s2[:, k]))] * 1e6),
            "peak_S": float(s[k]), "S_at_zero": float(z0), "S_max_within_3uHz_of_zero": win(0.0),
            "bg_median": float(np.median(bg)), "bg_max": float(bg.max()), "peak_sigma": float((s[k] - np.median(bg)) / bg.std()),
            "sidelobe_max_S": {f"{sg * m * 43.8:+.1f}+-3": win(offs[k] + sg * m * 43.8e-6) for m in (1, 2) for sg in (1, -1)},
            "zero_sidelobe_max_S": {f"{sg * m * 43.8:+.1f}+-3": win(sg * m * 43.8e-6) for m in (1, 2) for sg in (1, -1)},
            "daily_S": {f"{x:+.2f}": win(x * 1e-6, 0.3e-6) for x in (11.57, 23.15, 34.72, 46.30, -11.57, -23.15)}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", required=True)
    ap.add_argument("--store", required=True)
    a = ap.parse_args()
    res = json.loads((b6.t01.RESULTS / f"B13-{a.target}.json").read_text())
    rows = [sorted(c, key=lambda r: r["mid"]) for c in res["result"]["chain_rows"]]
    wins = sorted([w for w in b13.load(Path(a.store)) if w.side == "post"], key=lambda w: w.mid_nominal)
    f0 = res["ephemeris"]["f0"]
    out = {"target": a.target, "note": "post hoc; not part of the B13 registration", "events": []}
    offs = np.arange(-200e-6, 200e-6 + 1e-12, b8.COARSE)
    slopes = np.arange(-60e-6, 60.01e-6, 2e-6)
    for i in range(len(rows) - 1):
        pre, post = rows[i][-NLOC:], rows[i + 1][:NLOC]
        g_lo, g_hi = pre[-1]["mid_nominal"], post[0]["mid_nominal"]
        fpre, rms_pre = line(pre); fpost, rms_post = line(post) if len(post) >= 2 else (None, None)
        tracked = {r["mid_nominal"] for c in rows for r in c}
        post_w = [w for w in wins if g_hi <= w.mid_nominal <= post[-1]["mid_nominal"]]
        gap_w = [w for w in wins if g_lo < w.mid_nominal < g_hi]
        ev = {"between_chains": [i, i + 1], "last_pre": g_lo, "first_post": g_hi, "pre_fit_rms_uHz": rms_pre * 1e6,
              "post_fit_rms_uHz": None if rms_post is None else rms_post * 1e6,
              "step_at_mid_uHz": None if fpost is None else (fpost((g_lo + g_hi) / 2) - fpre((g_lo + g_hi) / 2)) * 1e6,
              "post_vs_pre_extrapolation": spectrum(post_w, fpre, g_hi, offs, slopes),
              "gap_untracked_vs_pre_extrapolation": spectrum([w for w in gap_w if w.mid_nominal not in tracked], fpre, g_lo, offs, slopes),
              "pre_vs_own_fit": spectrum([w for w in wins if pre[0]["mid_nominal"] <= w.mid_nominal <= g_lo], fpre, g_lo, offs, slopes)}
        gw = []
        for w in gap_w + post_w[:2]:
            p1 = w.peak(fpre(w.tc) - 3e-6, fpre(w.tc) + 3e-6); g = w.peak()
            p2 = w.peak(fpost(w.tc) - 3e-6, fpost(w.tc) + 3e-6) if fpost else None
            gw.append({"mid_nominal": w.mid_nominal, "H_pre_hyp": p1["H"], "H_post_hyp": None if p2 is None else p2["H"], "H_global": g["H"],
                       "global_off_pre_uHz": (g["nu"] - fpre(w.tc)) * 1e6, "n": len(w.x)})
        ev["gap_windows"] = gw
        if len(post) >= 3 and len(pre) >= 2:
            ta = np.array([r["mid"] for r in pre + post]); na = np.array([r["nu"] for r in pre + post])
            tm = 0.5 * (g_lo + g_hi); x = (ta - tm) / 1000.0; hv = (ta > tm).astype(float); n0 = na.mean()
            A = np.vstack([np.ones_like(x), x, hv, hv * x]).T
            sol, *_ = np.linalg.lstsq(A, na - n0, rcond=None); r = na - n0 - A @ sol
            cov = np.linalg.inv(A.T @ A) * r.var(ddof=4)
            u = np.array([1.0, 1 / 8.64e7, 1.0, 1 / 8.64e7]); sol, cov = sol * u, cov * np.outer(u, u)
            ev["local_step_fit"] = {"model": "nu = a + b x + H(x)(dnu + dnudot x), x from mid-gap, last 6 pre + first 6 post", "rms_uHz": float(r.std() * 1e6),
                                    "dnu_uHz": float(sol[2] * 1e6), "dnu_err_uHz": float(cov[2, 2] ** 0.5 * 1e6), "dnu_over_nu": float(sol[2] / f0),
                                    "dnudot": float(sol[3]), "dnudot_err": float(cov[3, 3] ** 0.5), "dnudot_over_nudot": float(sol[3] / sol[1])}
        smin = res["params"]["step_min"]
        band_w = [w for w in wins if g_lo < w.mid_nominal <= g_lo + 8 * 56.0]
        ev["band_offsets"] = []
        for w in band_w:
            q = w.peak(fpre(w.tc) + smin, fpre(w.tc) + 60e-6); q0 = w.peak(fpre(w.tc) - 3e-6, fpre(w.tc) + 3e-6)
            ev["band_offsets"].append({"mid_nominal": w.mid_nominal, "offset_uHz": (q["nu"] - fpre(w.tc)) * 1e6, "H_band": q["H"], "H_pre_line": q0["H"]})
        side = [w.peak(fpre(w.tc) + smin, fpre(w.tc) + 60e-6) for w in wins if g_lo < w.mid_nominal <= post[-1]["mid_nominal"]]
        side = [q for q in side if q and q["H"] >= 30.0][:NLOC]
        if len(side) >= 3:
            ta = np.array([r["mid"] for r in pre] + [q["mid"] for q in side]); na = np.array([r["nu"] for r in pre] + [q["nu"] for q in side])
            tm = 0.5 * (g_lo + side[0]["mid_nominal"]); x = (ta - tm) / 1000.0; hv = (ta > tm).astype(float); n0 = na.mean()
            A = np.vstack([np.ones_like(x), x, hv, hv * x]).T
            sol, *_ = np.linalg.lstsq(A, na - n0, rcond=None); r = na - n0 - A @ sol
            cov = np.linalg.inv(A.T @ A) * r.var(ddof=4)
            u = np.array([1.0, 1 / 8.64e7, 1.0, 1 / 8.64e7]); sol, cov = sol * u, cov * np.outer(u, u)
            ev["band_side_step_fit"] = {"model": "as local_step_fit, but the post side is the first 6 windows after the last pre window whose peak in [step_min, 60 uHz] above the pre line has H >= 30",
                                        "post_side_windows": [(q["mid_nominal"], round(q["H"], 1)) for q in side], "step_at_uHz_mjd": tm, "rms_uHz": float(r.std() * 1e6),
                                        "dnu_uHz": float(sol[2] * 1e6), "dnu_err_uHz": float(cov[2, 2] ** 0.5 * 1e6), "dnu_over_nu": float(sol[2] / f0),
                                        "dnudot": float(sol[3]), "dnudot_err": float(cov[3, 3] ** 0.5), "dnudot_over_nudot": float(sol[3] / sol[1])}
        out["events"].append(ev)
    (b6.t01.RESULTS / f"B13-posthoc-{a.target}.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps(out, indent=1, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
