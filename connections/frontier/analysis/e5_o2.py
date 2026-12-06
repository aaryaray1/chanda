"""E5: forecast of the 2026->2027 change in atmospheric O2/N2 and APO (Scripps ALT, LJO, CGO) from a quadratic trend and the previous autumn's Nino3.4, with a lag-aware rolling-origin hindcast against persistence."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e2_gmst import VOLCANIC, nino34, predictor  # noqa: E402
from e2_hindcast import crps, summary  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
STATIONS = ("alt", "ljo", "cgo")
ALPHA_B, X_O2 = 1.1, 0.2094
FIRST, TARGET, MIN_MEASURED = 1994, 2027, 8
HIND = range(2005, 2026)


def read(path: Path) -> dict:
    out = {}
    for l in path.read_text().splitlines():
        p = l.split(",")
        if len(p) < 10 or not p[0].strip().isdigit():
            continue
        f = lambda v: None if math.isnan(float(v)) or abs(float(v) + 99.99) < 1e-6 else float(v)
        out[(int(p[0]), int(p[1]))] = (f(p[4]), f(p[9]))
    return out


def apo(o2: dict, co2: dict) -> dict:
    out = {}
    for k, (om, of) in o2.items():
        cm, cf = co2.get(k, (None, None))
        meas = om + ALPHA_B / X_O2 * (cm - 350) if om is not None and cm is not None else None
        fill = of + ALPHA_B / X_O2 * (cf - 350) if of is not None and cf is not None else None
        out[k] = (meas, fill)
    return out


def annual(s: dict, y: int) -> float | None:
    v = [s.get((y, m), (None, None)) for m in range(1, 13)]
    if any(f is None for _, f in v) or sum(m is not None for m, _ in v) < MIN_MEASURED:
        return None
    return float(np.mean([f for _, f in v]))


def network(series: dict) -> dict:
    out = {}
    for y in range(1990, TARGET + 1):
        d = [annual(s, y) - annual(s, y - 1) for s in series.values() if annual(s, y) is not None and annual(s, y - 1) is not None]
        if len(d) >= 2:
            out[y] = {"change": float(np.mean(d)), "n_stations": len(d)}
    return out


def fit(net: dict, n34: dict, last: int, target: int) -> dict:
    ys = [y for y in range(FIRST, last + 1) if y in net and y not in VOLCANIC]
    row = lambda y: [1.0, (y - 2000) / 10.0, ((y - 2000) / 10.0) ** 2, predictor(n34, y)]
    X = np.array([row(y) for y in ys]); t = np.array([net[y]["change"] for y in ys])
    b, *_ = np.linalg.lstsq(X, t, rcond=None); res = t - X @ b; s2 = float(res @ res / (len(ys) - 4)); cov = s2 * np.linalg.inv(X.T @ X)
    x0 = np.array(row(target))
    return {"mean": float(x0 @ b), "sd": float(np.sqrt(s2 + x0 @ cov @ x0)), "beta": b.tolist(), "se": np.sqrt(np.diag(cov)).tolist(), "n_fit": len(ys), "resid_sd": s2 ** 0.5}


def trail(net: dict, last: int) -> float | None:
    v = [net[y]["change"] for y in range(last - 4, last + 1) if y in net]
    return float(np.mean(v)) if len(v) >= 3 else None


def persistence(net: dict, last: int) -> dict:
    e = [net[y]["change"] - trail(net, y - 2) for y in range(FIRST + 6, last + 1) if y in net and trail(net, y - 2) is not None]
    return {"mean": trail(net, last), "sd": float(np.sqrt(np.mean(np.square(e))))}


def load(d: Path) -> dict:
    o2 = {s: read(d / f"monthly_o2_{s}.csv") for s in STATIONS}; co2 = {s: read(d / f"monthly_co2_{s}.csv") for s in STATIONS}
    return {"O2": network(o2), "APO": network({s: apo(o2[s], co2[s]) for s in STATIONS})}


def run(d: Path, n34: dict) -> dict:
    nets = load(d); out = {"stations": STATIONS, "rule": f">= {MIN_MEASURED} measured months per station-year, >= 2 stations"}
    for q, net in nets.items():
        last = max(y for y in net if y <= 2025)
        f = fit(net, n34, last, TARGET); p = persistence(net, last)
        rows = []
        for y in HIND:
            if y not in net or trail(net, y - 2) is None:
                continue
            fy = fit(net, n34, y - 2, y); py = persistence(net, y - 2)
            o = net[y]["change"]
            rows.append({"year": y, "obs": o, "mean_E5": fy["mean"], "sd_E5": fy["sd"], "mean_persist": py["mean"], "sd_persist": py["sd"],
                         "crps_E5": crps(fy["mean"], fy["sd"], o), "crps_persist": crps(py["mean"], py["sd"], o),
                         "in95_E5": bool(abs(o - fy["mean"]) <= 1.96 * fy["sd"])})
        out[q] = {"last_complete_change_year": last, "series": net, "forecast_2027": {"mean": f["mean"], "sd": f["sd"], "95": [f["mean"] - 1.96 * f["sd"], f["mean"] + 1.96 * f["sd"]]},
                  "fit_1994_last": {"beta": f["beta"], "se": f["se"], "n_fit": f["n_fit"], "resid_sd": f["resid_sd"],
                                    "enso_beta": f["beta"][3], "enso_se": f["se"][3]},
                  "persistence_2027": p, "hindcast_rows": rows, "hindcast_vs_persist": summary(rows, "E5", "persist") if len(rows) >= 2 else None,
                  "hindcast_coverage95": float(np.mean([r["in95_E5"] for r in rows])) if rows else None}
    out["nino34_ASO_2026"] = predictor(n34, TARGET)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=("forecast", "score")); ap.add_argument("--data", required=True); ap.add_argument("--nino34", required=True)
    a = ap.parse_args(); n34 = nino34(Path(a.nino34))
    if a.cmd == "forecast":
        out = run(Path(a.data), n34); name = "E5-o2-2027-forecast.json"
    else:
        f = json.loads((ROOT / "results" / "E5-o2-2027-forecast.json").read_text()); nets = load(Path(a.data)); out = {}
        for q in ("O2", "APO"):
            o = nets[q].get(TARGET)
            if o is None:
                out[q] = "2027 not yet available under the rule"; continue
            m, s = f[q]["forecast_2027"]["mean"], f[q]["forecast_2027"]["sd"]; pm, ps = f[q]["persistence_2027"]["mean"], f[q]["persistence_2027"]["sd"]
            out[q] = {"obs": o, "crps_E5": crps(m, s, o["change"]), "crps_persist": crps(pm, ps, o["change"]), "below_persistence": o["change"] < pm}
        name = "E5-o2-2027-score.json"
    (ROOT / "results" / name).write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print(json.dumps({q: {k: v for k, v in out[q].items() if k not in ("series", "hindcast_rows")} if isinstance(out[q], dict) else out[q] for q in out if q in ("O2", "APO")}, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
