"""E1-H post hoc (not registered): which ingredient beats the Met Office in 2016-2025 - the quadratic trend, the ENSO term or K - and how much depends on the trend form."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e1_co2 import START, KAPPA, annual, kterm, mo_table, monthly  # noqa: E402
from e2_gmst import VOLCANIC, nino34, predictor  # noqa: E402
from e2_hindcast import crps  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VARIANTS = {"E1 (quad+ENSO+5/6K)": (2, True, "kin"), "quad+ENSO": (2, True, None), "linear+ENSO": (1, True, None),
            "linear+ENSO+5/6K": (1, True, "kin"), "quad only": (2, False, None), "quad+ENSO+free K": (2, True, "free"),
            "linear+ENSO+free K": (1, True, "free")}


def fit(ann, mo, n34, target, deg, enso, k, start=START):
    def row(y):
        x = (y - 2000) / 10.0; r = [x ** i for i in range(deg + 1)]
        if enso:
            r.append(predictor(n34, y))
        if k == "free":
            r.append(kterm(mo, y - 1))
        return r
    off = lambda y: KAPPA * kterm(mo, y - 1) if k == "kin" else 0.0
    ys = [y for y in range(start, target) if y not in VOLCANIC and y in ann and y - 1 in ann]
    X = np.array([row(y) for y in ys]); t = np.array([ann[y] - ann[y - 1] - off(y) for y in ys])
    b, *_ = np.linalg.lstsq(X, t, rcond=None); res = t - X @ b; s2 = float(res @ res / (len(ys) - X.shape[1]))
    x0 = np.array(row(target)); cov = s2 * np.linalg.inv(X.T @ X)
    return float(x0 @ b + off(target)), float(np.sqrt(s2 + x0 @ cov @ x0))


def main() -> int:
    d = ROOT / "data" / "e"
    ann = annual(d / "noaa-co2_annmean_mlo-2026-12-06.csv"); mo = monthly(d / "noaa-co2_mm_mlo-2026-12-06.csv")
    n34 = nino34(d / "psl-nina34-ersstv6-2026-12-02.txt"); met = mo_table(d / "metoffice-co2-forecasts.csv")
    years = sorted(met); out = {"years": years, "variants": {}, "forecast_2027": {}}
    mo_crps = [crps(met[y]["central"], met[y]["sd"], met[y]["obs_own"]) for y in years]
    out["MO"] = {"mean_crps_own": float(np.mean(mo_crps)), "rmse_own": float(np.sqrt(np.mean([(met[y]["obs_own"] - met[y]["central"]) ** 2 for y in years])))}
    upd = list(mo_crps); upd[years.index(2020)] = crps(2.48, 0.57 / 2, met[2020]["obs_own"])
    out["MO_with_2020_updated"] = float(np.mean(upd))
    for name, (deg, enso, k) in VARIANTS.items():
        f = [fit(ann, mo, n34, y, deg, enso, k) for y in years]; obs = [ann[y] - ann[y - 1] for y in years]
        c = [crps(m, s, o) for (m, s), o in zip(f, obs)]
        long = [fit(ann, mo, n34, y, deg, enso, k) for y in range(2000, 2026)]
        cl = [crps(m, s, ann[y] - ann[y - 1]) for (m, s), y in zip(long, range(2000, 2026))]
        out["variants"][name] = {"mean_crps_2016_25": float(np.mean(c)), "wins_vs_MO": int(sum(a < b for a, b in zip(c, mo_crps))),
                                 "rmse_2016_25": float(np.sqrt(np.mean([(o - m) ** 2 for (m, s), o in zip(f, obs)]))),
                                 "mean_crps_2000_25": float(np.mean(cl))}
        out["forecast_2027"][name] = fit(ann, mo, n34, 2027, deg, enso, k)
    print(json.dumps(out, indent=1))
    (ROOT / "results" / "E1H-posthoc.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
