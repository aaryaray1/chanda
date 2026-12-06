"""E1: forecast of the 2026->2027 rise in annual-mean CO2 at Mauna Loa (NOAA) from a kinematic carry-over term, a quadratic trend and the previous autumn's Nino3.4; with a rolling-origin hindcast for 2000-2025."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e2_gmst import VOLCANIC, nino34, predictor  # noqa: E402
from e2_hindcast import crps, summary  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
START, TARGET = 1980, 2027
HIND = range(2000, 2026)
KAPPA = 5 / 6


def monthly(path: Path) -> dict:
    out = {}
    for l in path.read_text().splitlines():
        p = l.split(",")
        if l.startswith("#") or len(p) < 5 or not p[0].strip().isdigit():
            continue
        out[(int(p[0]), int(p[1]))] = float(p[4])
    return out


def annual(path: Path) -> dict:
    out = {}
    for l in path.read_text().splitlines():
        p = l.split(",")
        if l.startswith("#") or len(p) < 2 or not p[0].strip().isdigit():
            continue
        out[int(p[0])] = float(p[1])
    return out


def kterm(mo: dict, y: int) -> float:
    return float(np.mean([mo[(y, 9)], mo[(y, 10)]]) - np.mean([mo[(y, m)] for m in range(1, 11)]))


def row(mo: dict, n34: dict, y: int, k: str) -> list:
    x = (y - 2000) / 10.0
    base = [1.0, x, x * x, predictor(n34, y)]
    return base + [kterm(mo, y - 1)] if k == "free" else base


def fit(ann: dict, mo: dict, n34: dict, target: int, k: str = "kin") -> dict:
    ys = [y for y in range(START, target) if y not in VOLCANIC and y in ann and y - 1 in ann and predictor(n34, y) is not None]
    off = lambda y: KAPPA * kterm(mo, y - 1) if k == "kin" else 0.0
    X = np.array([row(mo, n34, y, k) for y in ys]); t = np.array([ann[y] - ann[y - 1] - off(y) for y in ys])
    beta, *_ = np.linalg.lstsq(X, t, rcond=None)
    res = t - X @ beta; s2 = float(res @ res / (len(ys) - X.shape[1])); cov = s2 * np.linalg.inv(X.T @ X)
    x0 = np.array(row(mo, n34, target, k))
    return {"mean": float(x0 @ beta + off(target)), "sd": float(np.sqrt(s2 + x0 @ cov @ x0)), "beta": beta.tolist(),
            "beta_se": np.sqrt(np.diag(cov)).tolist(), "n_fit": len(ys), "resid_sd": s2 ** 0.5}


def persistence(ann: dict, mo: dict, target: int) -> dict:
    p = lambda y: float(np.mean([mo[(y - 1, 9)], mo[(y - 1, 10)]]) - np.mean([mo[(y - 2, 9)], mo[(y - 2, 10)]]))
    e = [ann[y] - ann[y - 1] - p(y) for y in range(START, target) if y not in VOLCANIC]
    return {"mean": p(target), "sd": float(np.sqrt(np.mean(np.square(e))))}


def mo_table(path: Path) -> dict:
    out = {}
    for r in csv.DictReader(path.open()):
        if r["central"]:
            out[int(r["target_year"])] = {"central": float(r["central"]), "sd": float(r["pm"]) / 2.0,
                                          "obs_own": float(r["obs_own"]) if r["obs_own"] else None, "source": r["source"]}
    return out


def hindcast(ann: dict, mo: dict, n34: dict, met: dict) -> dict:
    rows = []
    for y in HIND:
        obs = ann[y] - ann[y - 1]; r = {"year": y, "obs": obs}
        for name, f in (("E1", fit(ann, mo, n34, y)), ("noK", fit(ann, mo, n34, y, "none")), ("persist", persistence(ann, mo, y))):
            r[f"mean_{name}"], r[f"sd_{name}"] = f["mean"], f["sd"]; r[f"crps_{name}"] = crps(f["mean"], f["sd"], obs)
            r[f"abs_{name}"] = abs(obs - f["mean"]); r[f"in95_{name}"] = bool(abs(obs - f["mean"]) <= 1.96 * f["sd"])
        if y in met:
            m = met[y]; r["mo"] = m
            r["crps_MOnoaa"] = crps(m["central"], m["sd"], obs); r["abs_MOnoaa"] = abs(obs - m["central"])
            if m["obs_own"] is not None:
                r["crps_MOown"] = crps(m["central"], m["sd"], m["obs_own"]); r["abs_MOown"] = abs(m["obs_own"] - m["central"])
                r["in95_MOown"] = bool(abs(m["obs_own"] - m["central"]) <= 1.96 * m["sd"])
        rows.append(r)
    own = [r for r in rows if "crps_MOown" in r]; nm = [r for r in rows if "crps_MOnoaa" in r]
    free = fit(ann, mo, n34, 2026, "free")
    return {"rows": rows, "coverage95": {k: float(np.mean([r[f"in95_{k}"] for r in rows])) for k in ("E1", "noK", "persist")},
            "E1_vs_persist": summary(rows, "E1", "persist"), "E1_vs_noK": summary(rows, "E1", "noK"),
            "primary_E1_vs_MO_own_target": summary(own, "E1", "MOown") if len(own) >= 2 else None,
            "secondary_E1_vs_MO_noaa": summary(nm, "E1", "MOnoaa") if len(nm) >= 2 else None,
            "coverage95_MO_own": float(np.mean([r["in95_MOown"] for r in own])) if own else None,
            "free_kappa_1980_2025": {"kappa": free["beta"][4], "se": free["beta_se"][4], "n_fit": free["n_fit"]}}


def forecast(ann: dict, mo: dict, n34: dict) -> dict:
    f = fit(ann, mo, n34, TARGET); nk = fit(ann, mo, n34, TARGET, "none")
    return {"target": "NOAA MLO annual mean 2027 minus 2026 (ppm)", "K_2026": kterm(mo, 2026), "kinematic_part": KAPPA * kterm(mo, 2026),
            "nino34_ASO_2026": predictor(n34, TARGET), "forecast_mean_ppm": f["mean"], "forecast_sd_ppm": f["sd"],
            "forecast_95": [f["mean"] - 1.96 * f["sd"], f["mean"] + 1.96 * f["sd"]], "beta": f["beta"], "resid_sd": f["resid_sd"],
            "n_fit": f["n_fit"], "noK_forecast_mean_ppm": nk["mean"], "noK_forecast_sd_ppm": nk["sd"],
            "benchmark_MO": {"central": 3.51, "sd": 0.26, "note": "+-0.52 is 2 sd (Met Office, Oct/Nov 2026)"}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=("forecast", "hindcast", "score"))
    ap.add_argument("--monthly", required=True); ap.add_argument("--annual", required=True); ap.add_argument("--nino34", required=True)
    ap.add_argument("--mo"); ap.add_argument("--obs-alt", type=float, help="score: the Scripps 2027-2026 increment, secondary")
    a = ap.parse_args()
    ann, mo, n34 = annual(Path(a.annual)), monthly(Path(a.monthly)), nino34(Path(a.nino34))
    if a.cmd == "forecast":
        out = forecast(ann, mo, n34); name = "E1-co2-2027-forecast.json"
    elif a.cmd == "hindcast":
        out = hindcast(ann, mo, n34, mo_table(Path(a.mo)) if a.mo else {}); name = "E1H-hindcast.json"
    else:
        f = json.loads((ROOT / "results" / "E1-co2-2027-forecast.json").read_text()); obs = ann[2027] - ann[2026]
        out = {"obs_noaa": obs}
        for lab, o in (("noaa", obs), ("scripps", a.obs_alt)):
            if o is not None:
                out[lab] = {"crps_E1": crps(f["forecast_mean_ppm"], f["forecast_sd_ppm"], o), "crps_MO": crps(3.51, 0.26, o),
                            "err_E1": o - f["forecast_mean_ppm"], "err_MO": o - 3.51}
        name = "E1-co2-2027-score.json"
    (ROOT / "results" / name).write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
