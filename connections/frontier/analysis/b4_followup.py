#!/usr/bin/env python3
"""B4 follow-up, fixed before the outcome (B4 addendum, revised 2026-11-28): after Vela's next large glitch, measure the recovery end state two ways and test the full-recovery criterion."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1_systematics as sy  # noqa: E402
import b1_vela as b1  # noqa: E402
import b4_addendum as ad  # noqa: E402
import t01_glitches as t01  # noqa: E402

TG = 60429.9


def photons(queries: list[Path]) -> np.ndarray:
    parts = []
    for q in queries:
        sc = next(q.glob("*_SC*.fits"))
        for ph in sorted(q.glob("*_PH*.fits")):
            sub = q / f"part_{ph.stem}"
            sub.mkdir(exist_ok=True)
            for f in (ph, sc):
                if not (sub / f.name).exists():
                    (sub / f.name).symlink_to(f)
            t, en = b1.barycentre(sub)
            parts.append(t[en >= 100])
    return np.unique(np.concatenate(parts))


def end_states(rows: list[dict], t_next: float) -> dict:
    pre1, _ = sy.fit_c(rows, TG, "pre", -150.0, -7.0)
    post1, _ = sy.fit_c(rows, TG, "post", 100.0, 400.0)
    step = abs(post1 - pre1)
    end = [r for r in rows if r["side"] == "post" and r["mid_nominal"] >= t_next - 150.0]
    slope = np.polyfit([(r["mid"] - TG) * 86400.0 for r in end], [r["nu"] for r in end], 1)[0]
    t_slope = (np.mean([r["mid"] for r in end]) - TG) * 86400.0
    post = [r for r in rows if r["side"] == "post" and r["mid_nominal"] - TG >= 100.0]
    tau = np.array([(r["mid"] - TG) * 86400.0 for r in post])
    nu = np.array([r["nu"] for r in post]) - np.mean([r["nu"] for r in post])
    te, _, c, _ = ad.explin(tau, nu)
    x = (t_next - TG) * 86400.0
    inst = c[1] + c[2] * x + c[3] * np.exp(-x / te)
    out = {"t_next": t_next, "interval_days": t_next - TG, "step": step, "n_end_windows": len(end), "explin_tau_e_days": te / 86400.0}
    for n in (0.0, 2.9):
        sec = n * pre1 ** 2 / b1.F0
        s1 = float((slope - pre1 - sec * t_slope) / step)
        s2 = float((inst - pre1 - sec * x) / step)
        out[f"n={n}"] = {"local_slope_state": s1, "fitted_instantaneous_state": s2, "criterion_met": bool(abs(s1) <= 0.10 and abs(s2) <= 0.10)}
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--query", nargs="+", required=True, help="folders from lat_fetch.py covering MJD 60270 to the next glitch")
    ap.add_argument("--next-glitch", type=float, required=True, help="MJD of Vela's next large glitch")
    ap.add_argument("--out", default=str(t01.RESULTS / "B4-followup.json"))
    a = ap.parse_args()
    b1.NHAT = sy.nhat(TG + 400.0)
    rows = sy.measure(photons([Path(q) for q in a.query]), TG, a.next_glitch - 7.0)
    res = {"rule": "B4 addendum (revised 2026-11-28): both measures within ±10% of the step", **end_states(rows, a.next_glitch)}
    Path(a.out).write_text(json.dumps(res | {"rows": rows}, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
