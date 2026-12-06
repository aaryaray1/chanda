"""E2-H: rolling-origin hindcast of the frozen E2 model for 2000-2025, scored against the Met Office annual forecasts, persistence and a trend-only model."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from math import erf, exp, pi, sqrt
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e2_gmst import VOLCANIC, design, hadcrut, nino34, predictor  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
START = 1970
TARGETS = range(2000, 2026)
Z = {"0.90": 1.6449, "0.95": 1.9600, "likely": 1.0}
SEED, NBOOT = 20261206, 10000


def crps(mu: float, sd: float, x: float) -> float:
    z = (x - mu) / sd
    return sd * (z * erf(z / sqrt(2)) + 2 * exp(-z * z / 2) / sqrt(2 * pi) - 1 / sqrt(pi))


def fit(hc: dict, n34: dict, target: int, enso: bool = True) -> dict:
    ys = [y for y in range(START, target) if y not in VOLCANIC and predictor(n34, y) is not None]
    k = 4 if enso else 3
    X = np.array([design(y, predictor(n34, y))[:k] for y in ys]); t = np.array([hc[y] for y in ys])
    beta, *_ = np.linalg.lstsq(X, t, rcond=None)
    res = t - X @ beta; s2 = float(res @ res / (len(ys) - k))
    cov = s2 * np.linalg.inv(X.T @ X)
    x0 = np.array(design(target, predictor(n34, target))[:k])
    return {"mean": float(x0 @ beta), "sd": float(np.sqrt(s2 + x0 @ cov @ x0)), "n_fit": len(ys)}


def persistence(hc: dict, target: int) -> dict:
    d = [hc[y] - hc[y - 1] for y in range(START + 1, target) if y not in VOLCANIC and y - 1 not in VOLCANIC]
    return {"mean": hc[target - 1], "sd": float(np.sqrt(np.mean(np.square(d))))}


def metoffice(path: Path, hc: dict, assume_hw: float | None = None) -> dict:
    out = {}
    for r in csv.DictReader(path.open()):
        if not r["central"]:
            continue
        y = int(r["target_year"]); c = float(r["central"])
        if r["low"]:
            sd, assumed = (float(r["high"]) - float(r["low"])) / 2 / Z[r["range_level"]], False
        else:
            sd, assumed = (assume_hw / Z["0.90"] if assume_hw else None), True
        off = float(np.mean([hc[v] for v in range(int(r["baseline_start"]), int(r["baseline_end"]) + 1)]))
        out[y] = {"central": c, "sd": sd, "obs_own": float(r["obs_own"]) if r["obs_own"] else None, "central_h5": c + off,
                  "baseline": f'{r["baseline_start"]}-{r["baseline_end"]}', "dataset": r["target_dataset"], "sd_assumed": assumed}
    return out


def summary(rows: list, a: str, b: str, key: str = "crps") -> dict:
    da = np.array([r[f"{key}_{a}"] for r in rows]); db = np.array([r[f"{key}_{b}"] for r in rows])
    d = da - db; rng = np.random.default_rng(SEED)
    boot = [float(np.mean(d[rng.integers(0, len(d), len(d))])) for _ in range(NBOOT)]
    return {"n": len(rows), "years": [r["year"] for r in rows], f"mean_{key}_{a}": float(da.mean()), f"mean_{key}_{b}": float(db.mean()), "mean_diff": float(d.mean()),
            "diff_95": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))], f"{a}_wins": int((d < 0).sum())}


def run(hc: dict, n34: dict, mo: dict) -> dict:
    rows = []
    for y in TARGETS:
        e, t, p = fit(hc, n34, y), fit(hc, n34, y, enso=False), persistence(hc, y)
        r = {"year": y, "obs": hc[y], "n_fit": e["n_fit"]}
        for name, f in (("E2", e), ("trend", t), ("persist", p)):
            r[f"mean_{name}"], r[f"sd_{name}"] = f["mean"], f["sd"]
            r[f"crps_{name}"] = crps(f["mean"], f["sd"], hc[y]); r[f"in95_{name}"] = bool(abs(hc[y] - f["mean"]) <= 1.96 * f["sd"])
            r[f"pit_{name}"] = 0.5 * (1 + erf((hc[y] - f["mean"]) / f["sd"] / sqrt(2)))
        if y in mo:
            m = mo[y]; r["mo"] = m; r["abs_E2"] = abs(hc[y] - r["mean_E2"]); r["abs_MOh5"] = abs(hc[y] - m["central_h5"])
            if m["obs_own"] is not None:
                r["abs_MOown"] = abs(m["obs_own"] - m["central"])
            if m["sd"] is None:
                rows.append(r); continue
            r["crps_MOh5"] = crps(m["central_h5"], m["sd"], hc[y]); r["in95_MOh5"] = bool(abs(hc[y] - m["central_h5"]) <= 1.96 * m["sd"])
            if m["obs_own"] is not None:
                r["crps_MOown"] = crps(m["central"], m["sd"], m["obs_own"]); r["in95_MOown"] = bool(abs(m["obs_own"] - m["central"]) <= 1.96 * m["sd"])
        rows.append(r)
    cov = {k: float(np.mean([r[f"in95_{k}"] for r in rows])) for k in ("E2", "trend", "persist")}
    own = [r for r in rows if "crps_MOown" in r and not r["mo"]["sd_assumed"]]; h5 = [r for r in rows if "crps_MOh5" in r and not r["mo"]["sd_assumed"]]
    own_s = [r for r in rows if "crps_MOown" in r]; ab = [r for r in rows if "abs_MOown" in r]
    out = {"rows": rows, "coverage95_all": cov,
           "E2_vs_persist": summary(rows, "E2", "persist"), "E2_vs_trend": summary(rows, "E2", "trend"),
           "primary_E2_vs_MO_own_target": summary(own, "E2", "MOown") if len(own) >= 2 else None,
           "secondary_E2_vs_MO_hadcrut5": summary(h5, "E2", "MOh5") if len(h5) >= 2 else None,
           "posthoc_abs_err_E2_vs_MO_own_target": summary(ab, "E2", "MOown", "abs") if len(ab) >= 2 else None,
           "posthoc_abs_err_E2_vs_MO_hadcrut5": summary(ab, "E2", "MOh5", "abs") if len(ab) >= 2 else None,
           "posthoc_crps_E2_vs_MO_own_assumed_sd": summary(own_s, "E2", "MOown") if len(own_s) > len(own) else None,
           "coverage95_MO_own": float(np.mean([r["in95_MOown"] for r in own])) if own else None,
           "coverage95_MO_h5": float(np.mean([r["in95_MOh5"] for r in h5])) if h5 else None}
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--hadcrut", required=True); ap.add_argument("--nino34", required=True); ap.add_argument("--mo")
    ap.add_argument("--assume-halfwidth", type=float, help="post hoc: 90%% half-width for Met Office years with no published range")
    a = ap.parse_args()
    hc = hadcrut(Path(a.hadcrut)); n34 = nino34(Path(a.nino34))
    out = run(hc, n34, metoffice(Path(a.mo), hc, a.assume_halfwidth) if a.mo else {})
    (ROOT / "results" / ("E2H-hindcast-assumed-sd.json" if a.assume_halfwidth else "E2H-hindcast.json")).write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
