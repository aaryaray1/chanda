"""E1-H post hoc (referee M1, m2, m3): K rebuilt with a real-time (trailing) seasonal cycle, fits that stop at Y-2, and the dilution numbers; not registered."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e1_co2 import KAPPA, START, annual, kterm, mo_table, monthly  # noqa: E402
from e2_gmst import VOLCANIC, nino34, predictor  # noqa: E402
from e2_hindcast import crps  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SEED, NBOOT = 20261206, 10000


def raw(path: Path) -> dict:
    out = {}
    for l in path.read_text().splitlines():
        p = l.split(",")
        if l.startswith("#") or len(p) < 5 or not p[0].strip().isdigit():
            continue
        v = float(p[3])
        if v > 0:
            out[(int(p[0]), int(p[1]))] = v
    return out


def seasonal(rw: dict, months: list) -> np.ndarray:
    t = np.array([y + (m - 0.5) / 12 for y, m in months]); t0 = t.mean(); v = np.array([rw[k] for k in months])
    cols = [np.ones_like(t), t - t0, (t - t0) ** 2]
    for h in range(1, 5):
        cols += [np.cos(2 * np.pi * h * t), np.sin(2 * np.pi * h * t)]
    X = np.column_stack(cols); b, *_ = np.linalg.lstsq(X, v, rcond=None)
    return b[3:]


def k_from(rw: dict, yr: int, months: list) -> float | None:
    if any(k not in rw for k in months):
        return None
    b = seasonal(rw, months)
    s = lambda m: sum(b[2 * (h - 1)] * np.cos(2 * np.pi * h * (yr + (m - 0.5) / 12)) + b[2 * h - 1] * np.sin(2 * np.pi * h * (yr + (m - 0.5) / 12)) for h in range(1, 5))
    d = {m: rw[(yr, m)] - s(m) for m in range(1, 11)}
    return float(np.mean([d[9], d[10]]) - np.mean([d[m] for m in range(1, 11)]))


def k_realtime(rw: dict, yr: int) -> float | None:
    return k_from(rw, yr, [(y, m) for y in range(yr - 7, yr + 1) for m in range(1, 13) if (y, m) > (yr - 7, 10) and (y, m) <= (yr, 10)])


def k_centred(rw: dict, yr: int) -> float | None:
    return k_from(rw, yr, [(y, m) for y in range(yr - 3, yr + 4) for m in range(1, 13)])


def fit(ann, n34, kf, target, last, k):
    ys = [y for y in range(START, last + 1) if y not in VOLCANIC and y in ann and y - 1 in ann]
    row = lambda y: [1.0, (y - 2000) / 10, ((y - 2000) / 10) ** 2, predictor(n34, y)]
    off = lambda y: KAPPA * kf(y - 1) if k else 0.0
    X = np.array([row(y) for y in ys]); t = np.array([ann[y] - ann[y - 1] - off(y) for y in ys])
    b, *_ = np.linalg.lstsq(X, t, rcond=None); r = t - X @ b; s2 = float(r @ r / (len(ys) - 4))
    x0 = np.array(row(target)); cov = s2 * np.linalg.inv(X.T @ X)
    return float(x0 @ b + off(target)), float(np.sqrt(s2 + x0 @ cov @ x0))


def boot(d):
    rng = np.random.default_rng(SEED); d = np.array(d)
    b = [float(np.mean(d[rng.integers(0, len(d), len(d))])) for _ in range(NBOOT)]
    return {"mean_diff": float(d.mean()), "diff_95": [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))], "wins": int((d < 0).sum()), "n": len(d)}


def main() -> int:
    d = ROOT / "data" / "e"
    ann = annual(d / "noaa-co2_annmean_mlo-2026-12-06.csv"); mo = monthly(d / "noaa-co2_mm_mlo-2026-12-06.csv"); rw = raw(d / "noaa-co2_mm_mlo-2026-12-06.csv")
    n34 = nino34(d / "psl-nina34-ersstv6-2026-12-02.txt"); met = mo_table(d / "metoffice-co2-forecasts.csv")
    yrs = list(range(1979, 2026)); kn = {y: kterm(mo, y) for y in yrs}; kr = {y: k_realtime(rw, y) for y in yrs}
    kc = {y: k_centred(rw, y) for y in range(1979, 2023)}
    cmp_c = [kc[y] - kn[y] for y in kc if kc[y] is not None]; cmp_r = [kr[y] - kn[y] for y in range(1979, 2023) if kr[y] is not None]
    out = {"K_check": {"centred_minus_noaa_sd": float(np.std(cmp_c)), "realtime_minus_noaa_sd": float(np.std(cmp_r)),
                       "realtime_minus_noaa_maxabs": float(np.max(np.abs(cmp_r))), "years": "1979-2022",
                       "K2026_noaa": kterm(mo, 2026), "K2026_realtime": k_realtime(rw, 2026)}, "variants": {}}
    kr[2026] = k_realtime(rw, 2026)
    V = {"registered (NOAA K, fit to Y-1)": (lambda t, y: kn[y], 1), "real-time K for target only, fit to Y-1": ("target", 1),
         "real-time K everywhere, fit to Y-1": (lambda t, y: kr[y], 1), "real-time K everywhere, fit to Y-2": (lambda t, y: kr[y], 2),
         "NOAA K, fit to Y-2": (lambda t, y: kn[y], 2)}
    for name, (kfun, lag) in V.items():
        rows = []
        for Y in range(2000, 2026):
            kf = (lambda y, Y=Y: kr[y] if y == Y - 1 else kn[y]) if kfun == "target" else (lambda y, Y=Y, f=kfun: f(Y, y))
            m, s = fit(ann, n34, kf, Y, Y - lag, True); mn, sn = fit(ann, n34, kf, Y, Y - lag, False); o = ann[Y] - ann[Y - 1]
            r = {"year": Y, "mean": m, "sd": s, "crps": crps(m, s, o), "crps_noK": crps(mn, sn, o)}
            if Y in met:
                r["crps_MO"] = crps(met[Y]["central"], met[Y]["sd"], met[Y]["obs_own"])
            rows.append(r)
        mo_rows = [r for r in rows if "crps_MO" in r]
        out["variants"][name] = {"mean_crps_2016_25": float(np.mean([r["crps"] for r in mo_rows])), "vs_MO_2016_25": boot([r["crps"] - r["crps_MO"] for r in mo_rows]),
                                 "mean_crps_2000_25": float(np.mean([r["crps"] for r in rows])), "mean_crps_noK_2000_25": float(np.mean([r["crps_noK"] for r in rows])),
                                 "vs_noK_2000_25": boot([r["crps"] - r["crps_noK"] for r in rows]),
                                 "per_year_E1_minus_noK_2016_25": {r["year"]: r["crps"] - r["crps_noK"] for r in mo_rows}}
    ys = [y for y in range(START, 2026) if y not in VOLCANIC]
    K = np.array([kn[y - 1] for y in ys]); x = (np.array(ys) - 2000) / 10; N = np.array([predictor(n34, y) for y in ys])
    X = np.column_stack([np.ones_like(x), x, x * x, N]); b, *_ = np.linalg.lstsq(X, K, rcond=None); kres = K - X @ b
    sc = []
    for y in range(1980, 2026):
        v = np.array([mo[(y, m)] for m in range(1, 13)]); tt = np.arange(12); sc += list(v - np.polyval(np.polyfit(tt, v, 2), tt))
    noise = float(np.std(sc, ddof=3)) * np.sqrt(0.40)
    out["dilution"] = {"monthly_scatter_ppm": float(np.std(sc, ddof=3)), "sum_w2": 0.40, "K_noise_sd": noise, "K_sd": float(K.std()),
                       "K_sd_given_trend_enso": float(kres.std()), "reliability_conditional": float(1 - noise ** 2 / kres.var()),
                       "expected_kappa": float(KAPPA * (1 - noise ** 2 / kres.var())), "corr_K_nino": float(np.corrcoef(K, N)[0, 1])}
    (ROOT / "results" / "E1H-realtime-K.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "variants"}, indent=1))
    for k, v in out["variants"].items():
        print(f"{k:42s} 16-25 {v['mean_crps_2016_25']:.3f} vsMO {v['vs_MO_2016_25']['mean_diff']:+.3f} {[round(z,3) for z in v['vs_MO_2016_25']['diff_95']]} w{v['vs_MO_2016_25']['wins']} | 00-25 {v['mean_crps_2000_25']:.3f} noK {v['mean_crps_noK_2000_25']:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
