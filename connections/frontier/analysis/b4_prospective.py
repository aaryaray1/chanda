#!/usr/bin/env python3
"""B4: prospective forecasts of Vela's next glitch from its post-2024 recovery (registered in prereg/B4-prospective-vela-recovery.md)."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1_systematics as sy  # noqa: E402
import b1_vela as b1  # noqa: E402
import t01_glitches as t01  # noqa: E402

TG = 60429.9
RATIOS = [1.34, 1.24, 1.13, 1.11, 1.96]  # B1's t_obs / t0(400)


def date(mjd: float) -> str:
    return (dt.date(1858, 11, 17) + dt.timedelta(days=round(mjd))).isoformat()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--query", required=True)
    ap.add_argument("--force", action="store_true", help="overwrite the registered B4-forecasts.json (never needed after 2026-11-28)")
    args = ap.parse_args()
    if (t01.RESULTS / "B4-forecasts.json").exists() and not args.force:
        sys.exit("B4-forecasts.json holds the registered forecasts (c62eac3); use b4_followup.py after the next glitch")
    b1.NHAT = sy.nhat(TG + 400.0)
    q = Path(args.query)
    sc = next(q.glob("*_SC*.fits"))
    parts = []
    for ph in sorted(q.glob("*_PH*.fits")):  # b1.barycentre reads one PH file per folder, so give each its own
        sub = q / f"part_{ph.stem}"
        sub.mkdir(exist_ok=True)
        for f in (ph, sc):
            link = sub / f.name
            if not link.exists():
                link.symlink_to(f)
        t, en = b1.barycentre(sub)
        parts.append(t[en >= 100])
    tb = np.unique(np.concatenate(parts))
    data_end = float(tb.max())
    rows = sy.measure(tb, TG, data_end)
    post = [r for r in rows if r["side"] == "post"]
    d_last = max(r["mid_nominal"] for r in post) - TG
    t0_400, t0_full = sy.t0(rows, TG, 400.0), sy.t0(rows, TG, d_last + 1.0)
    cat = t01.parse_jbo((t01.DATA / "gTable.html").read_text(encoding="utf-8", errors="replace"))["J0835-4510"]
    large = [t for t, s in cat if s and s >= 100 and t <= TG + 2]
    gaps = np.diff(large)
    fc = {"F_B1": t0_400, "F_full": t0_full, "F_cal": float(np.median(RATIOS)) * t0_400, "F_cal_low": min(RATIOS) * t0_400, "F_cal_high": max(RATIOS) * t0_400,
          "baseline_geometric": float(math.exp(np.mean(np.log(gaps)))), "baseline_arithmetic": float(np.mean(gaps))}
    out = {"glitch_mjd": TG, "data_end_mjd": data_end, "windows": len(rows), "D_last": d_last, "H_min": min(r["H"] for r in rows),
           "forecasts_days": fc, "forecasts_mjd": {k: TG + v for k, v in fc.items()}, "forecasts_date": {k: date(TG + v) for k, v in fc.items()},
           "already_late_at_registration": {k: (TG + v) < 61372 for k, v in fc.items()},
           "t0_curve": {str(d): sy.t0(rows, TG, float(d)) for d in range(300, int(d_last) + 1, 100)}, "rows": rows}
    (t01.RESULTS / "B4-forecasts.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
