"""E2: blind forecast of the 2027 global mean surface temperature (HadCRUT 5.2, relative to 1850-1900) from a quadratic forced trend plus the previous autumn's Nino3.4."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FIT = (1970, 2025)
VOLCANIC = (1982, 1983, 1991, 1992, 1993)
TARGET = 2027


def hadcrut(path: Path) -> dict:
    rows = [l.split(",") for l in path.read_text().splitlines()[1:] if l and l[0].isdigit()]
    a = {int(r[0]): float(r[1]) for r in rows}
    base = np.mean([a[y] for y in range(1850, 1901)])
    return {y: v - base for y, v in a.items()}


def nino34(path: Path) -> dict:
    out = {}
    for l in path.read_text().splitlines():
        p = l.split()
        if len(p) == 13 and p[0].isdigit():
            vals = [float(x) for x in p[1:]]
            out[int(p[0])] = [None if v < -90 else v for v in vals]
    return out


def predictor(n34: dict, y: int) -> float | None:
    v = n34.get(y - 1)
    if v is None or any(x is None for x in v[7:10]):
        return None
    return float(np.mean(v[7:10]))


def design(y: int, n: float) -> list:
    x = (y - 2000) / 10.0
    return [1.0, x, x * x, n]


def forecast(hc: dict, n34: dict) -> dict:
    ys = [y for y in range(FIT[0], FIT[1] + 1) if y not in VOLCANIC and predictor(n34, y) is not None]
    X = np.array([design(y, predictor(n34, y)) for y in ys]); t = np.array([hc[y] for y in ys])
    beta, *_ = np.linalg.lstsq(X, t, rcond=None)
    res = t - X @ beta; dof = len(ys) - X.shape[1]; s2 = float(res @ res / dof)
    cov = s2 * np.linalg.inv(X.T @ X)
    x0 = np.array(design(TARGET, predictor(n34, TARGET)))
    mean = float(x0 @ beta); sd = float(np.sqrt(s2 + x0 @ cov @ x0))
    r1 = float(np.corrcoef(res[:-1], res[1:])[0, 1])
    return {"target_year": TARGET, "fit_years": ys, "beta": beta.tolist(), "resid_sd": s2 ** 0.5, "lag1_autocorr_resid": r1,
            "predictor_nino34_ASO_prev": predictor(n34, TARGET), "forecast_mean_C": mean, "forecast_sd_C": sd,
            "forecast_95": [mean - 1.96 * sd, mean + 1.96 * sd], "baseline": "1850-1900 mean of the same HadCRUT file"}


def score(pred: dict, obs: float, bench_mean: float, bench_sd: float) -> dict:
    from math import erf, exp, pi, sqrt
    def crps(mu, sd, x):
        z = (x - mu) / sd
        return sd * (z * erf(z / sqrt(2)) + 2 * exp(-z * z / 2) / sqrt(2 * pi) - 1 / sqrt(pi))
    m, s = pred["forecast_mean_C"], pred["forecast_sd_C"]
    return {"obs": obs, "err_E2": obs - m, "err_bench": obs - bench_mean, "crps_E2": crps(m, s, obs), "crps_bench": crps(bench_mean, bench_sd, obs),
            "E2_wins_abs": abs(obs - m) < abs(obs - bench_mean), "E2_wins_crps": crps(m, s, obs) < crps(bench_mean, bench_sd, obs)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("forecast"); f.add_argument("--hadcrut", required=True); f.add_argument("--nino34", required=True)
    s = sub.add_parser("score"); s.add_argument("--hadcrut", required=True); s.add_argument("--bench-mean", type=float, required=True); s.add_argument("--bench-sd", type=float, required=True)
    a = ap.parse_args()
    if a.cmd == "forecast":
        out = forecast(hadcrut(Path(a.hadcrut)), nino34(Path(a.nino34)))
        (ROOT / "results" / "E2-gmst-2027-forecast.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    else:
        pred = json.loads((ROOT / "results" / "E2-gmst-2027-forecast.json").read_text())
        out = score(pred, hadcrut(Path(a.hadcrut))[TARGET], a.bench_mean, a.bench_sd)
    print(json.dumps({k: v for k, v in out.items() if k != "fit_years"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
