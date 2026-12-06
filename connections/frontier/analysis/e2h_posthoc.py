"""E2-H post hoc (referee m1, m5, m6, m9, m10): fits that stop at Y-2, the Met Office table's own bias, dataset offsets, PIT and the averaged forecast; not registered."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e2_gmst import VOLCANIC, design, hadcrut, nino34, predictor  # noqa: E402
from e2_hindcast import START, TARGETS, Z, crps  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SEED, NBOOT = 20261206, 10000


def fit(hc, n34, target, last, k=4):
    ys = [y for y in range(START, last + 1) if y not in VOLCANIC and predictor(n34, y) is not None]
    X = np.array([design(y, predictor(n34, y))[:k] for y in ys]); t = np.array([hc[y] for y in ys])
    b, *_ = np.linalg.lstsq(X, t, rcond=None); r = t - X @ b; s2 = float(r @ r / (len(ys) - k)); cov = s2 * np.linalg.inv(X.T @ X)
    x0 = np.array(design(target, predictor(n34, target))[:k])
    return float(x0 @ b), float(np.sqrt(s2 + x0 @ cov @ x0))


def boot(d):
    d = np.array(d); rng = np.random.default_rng(SEED); b = [float(np.mean(d[rng.integers(0, len(d), len(d))])) for _ in range(NBOOT)]
    return {"n": len(d), "mean_diff": float(d.mean()), "diff_95": [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))], "wins": int((d < 0).sum())}


def main() -> int:
    d = ROOT / "data" / "e"
    hc = hadcrut(d / "HadCRUT.5.2.0.0.annual-2026-12-02.csv"); n34 = nino34(d / "psl-nina34-ersstv6-2026-12-02.txt")
    mo = {int(r["target_year"]): r for r in csv.DictReader((d / "metoffice-annual-forecasts.csv").open())}
    own = {y: (float(r["central"]), float(r["obs_own"])) for y, r in mo.items() if r["obs_own"]}
    sd_mo = lambda y: (float(mo[y]["high"]) - float(mo[y]["low"])) / 2 / Z[mo[y]["range_level"]] if mo[y]["low"] else 0.12 / Z["0.90"]
    rows = []
    for y in TARGETS:
        m, s = fit(hc, n34, y, y - 2); mt, st = fit(hc, n34, y, y - 2, 3)
        rows.append({"year": y, "obs": hc[y], "m": m, "s": s, "crps": crps(m, s, hc[y]), "crps_trend": crps(mt, st, hc[y]), "in95": bool(abs(hc[y] - m) <= 1.96 * s)})
    ab = [r for r in rows if r["year"] in own]
    tb = [(c - o) for y, (c, o) in own.items() if 2000 <= y <= 2010]
    out = {"fit_to_Y-2": {"abs_vs_MO_own": boot([abs(r["obs"] - r["m"]) - abs(own[r["year"]][1] - own[r["year"]][0]) for r in ab]),
                          "mean_abs_E2": float(np.mean([abs(r["obs"] - r["m"]) for r in ab])),
                          "crps_vs_MO_own_assumed_sd": boot([r["crps"] - crps(own[r["year"]][0], sd_mo(r["year"]), own[r["year"]][1]) for r in ab]),
                          "mean_crps_E2": float(np.mean([r["crps"] for r in ab])),
                          "mean_crps_MO_assumed_sd": float(np.mean([crps(own[r["year"]][0], sd_mo(r["year"]), own[r["year"]][1]) for r in ab])),
                          "vs_trend_only": boot([r["crps"] - r["crps_trend"] for r in rows]), "coverage95": float(np.mean([r["in95"] for r in rows]))},
           "MO_table_bias_2000_2010_fc_minus_obs": float(np.mean(tb)), "MO_table_rmse_2000_2010": float(np.sqrt(np.mean(np.square(tb)))),
           "hadcrut5_minus_MO_obs": {f"{a}-{b}": float(np.mean([hc[y] - own[y][1] for y in own if a <= y <= b])) for a, b in ((2000, 2003), (2004, 2012), (2013, 2020), (2021, 2025))}}
    h = json.loads((ROOT / "results" / "E2H-hindcast.json").read_text())["rows"]
    r25 = [r for r in h if r["year"] in own]; e = np.array([r["obs"] - r["mean_E2"] for r in r25])
    out["E2_bias_rmse_25yr"] = [float(e.mean()), float(np.sqrt((e ** 2).mean()))]
    pit = [r["pit_E2"] for r in h]; out["E2_pit"] = {"mean": float(np.mean(pit)), "quartile_counts": np.histogram(pit, [0, .25, .5, .75, 1])[0].tolist()}
    out["averaged_forecast_mae_hadcrut5"] = float(np.mean([abs(r["obs"] - (r["mean_E2"] + r["mo"]["central_h5"]) / 2) for r in r25]))
    (ROOT / "results" / "E2H-posthoc.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
