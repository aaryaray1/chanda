"""S1: one-year-ahead forecasts of the annual cosmic-ray modulation potential (Oulu phi) from sunspots and persistence."""
import argparse
import json
import math
import re
import urllib.request
from datetime import date
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "s"
URLS = {"silso": "https://www.sidc.be/SILSO/INFO/snmtotcsv.php", "phi": "https://cosmicrays.oulu.fi/phi/Phi_mon.txt"}
APPROX_MAX = {18: 1947.4, 19: 1958.2, 20: 1968.9, 21: 1979.9, 22: 1989.6, 23: 2001.9, 24: 2014.3, 25: 2024.8}
FIRST_TARGET, LAST_TARGET, TARGET = 1970, 2025, 2027
MIN_TRAIN, MIN_POL = 15, 8
SEED, NBOOT = 20261218, 10000


def fetch(stamp: str) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    for k, u in URLS.items():
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "chanda-physics-agent"}), timeout=120) as r:
            (DATA / f"{k}-{stamp}.txt").write_bytes(r.read())


def parse_silso(path: Path) -> dict:
    out = {}
    for ln in path.read_text(encoding="utf-8", errors="replace").splitlines():
        f = [x.strip() for x in ln.split(";")]
        if len(f) >= 4 and f[0].isdigit():
            sn = float(f[3])
            if sn >= 0:
                out[(int(f[0]), int(f[1]))] = sn
    return out


def parse_phi(path: Path) -> dict:
    out = {}
    for ln in path.read_text(encoding="utf-8", errors="replace").splitlines():
        tok = ln.split()
        if len(tok) >= 13 and re.fullmatch(r"\d{4}", tok[0]) and all(re.fullmatch(r"-|\d+(?:\.\d+)?", t) for t in tok[1:13]):
            for m, t in enumerate(tok[1:13], 1):
                if t != "-" and float(t) > 0:
                    out[(int(tok[0]), m)] = float(t)
            continue
        nums = re.findall(r"-?\d+(?:\.\d+)?", ln)
        if len(nums) >= 3 and re.fullmatch(r"\d{4}", nums[0]) and 1 <= float(nums[1]) <= 12 and "." not in nums[1]:
            y, m, v = int(nums[0]), int(nums[1]), float(nums[2])
        elif len(nums) >= 2 and re.fullmatch(r"\d{4}\.\d+", nums[0]):
            t = float(nums[0])
            y, m, v = int(t), int((t - int(t)) * 12) + 1, float(nums[1])
        else:
            continue
        if 1900 <= y <= 2100 and v > 0:
            out[(y, m)] = v
    return out


def months(y: int, m: int, n: int = 12) -> list:
    out = []
    for _ in range(n):
        out.append((y, m))
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    return out


def wmean(series: dict, end: tuple) -> float | None:
    v = [series.get(k) for k in months(*end)]
    return None if any(x is None for x in v) else float(np.mean(v))


def annual(series: dict, y: int) -> float | None:
    v = [series.get((y, m)) for m in range(1, 13)]
    return None if any(x is None for x in v) else float(np.mean(v))


def smoothed(sn: dict) -> dict:
    keys = sorted(sn)
    out = {}
    for i in range(6, len(keys) - 6):
        w = [sn[keys[j]] for j in range(i - 6, i + 7)]
        out[keys[i]] = (w[0] / 2 + sum(w[1:12]) + w[12] / 2) / 12
    return out


def maxima(sn: dict) -> dict:
    sm = smoothed(sn)
    res = {}
    for c, t in APPROX_MAX.items():
        cand = {k: v for k, v in sm.items() if abs(k[0] + (k[1] - 0.5) / 12 - t) <= 2.0}
        if cand:
            k = max(cand, key=cand.get)
            res[c] = k[0] + (k[1] - 0.5) / 12
    return res


def polarity(t: float, mx: dict) -> int:
    before = [c for c, tm in mx.items() if tm <= t]
    if not before:
        return 0
    return -1 if max(before) % 2 == 1 else 1


def row(phi: dict, sn: dict, y: int, end_m: int, mx: dict) -> dict | None:
    e1, e0 = (y - 1, end_m), (y - 2, end_m)
    p1, r1, r0 = wmean(phi, e1), wmean(sn, e1), wmean(sn, e0)
    if None in (p1, r1, r0):
        return None
    return dict(year=y, phi1=p1, r1=r1, r0=r0, pol=polarity(y - 1 + (end_m - 0.5) / 12, mx), obs=annual(phi, y))


def design(rows: list, model: str) -> np.ndarray:
    if model == "M1":
        return np.array([[1, r["r1"]] for r in rows])
    return np.array([[1, r["phi1"], r["r1"], r["r0"]] for r in rows])


def fit(train: list, model: str):
    x, yv = design(train, model), np.array([r["obs"] for r in train])
    beta, *_ = np.linalg.lstsq(x, yv, rcond=None)
    resid = yv - x @ beta
    return beta, math.sqrt(float(resid @ resid) / (len(yv) - x.shape[1]))


def predict(train: list, target: dict, model: str):
    if model == "P":
        e = [r["obs"] - r["phi1"] for r in train]
        return target["phi1"], math.sqrt(float(np.mean(np.square(e))))
    if model == "M3":
        same = [r for r in train if r["pol"] == target["pol"]]
        if target["pol"] == 0 or len(same) < MIN_POL:
            return predict(train, target, "M2")
        train, model = same, "M2"
    beta, sd = fit(train, model)
    return float(design([target], model)[0] @ beta), sd


def crps(mu: float, sd: float, y: float) -> float:
    z = (y - mu) / sd
    pdf = math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    cdf = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    return sd * (z * (2 * cdf - 1) + 2 * pdf - 1 / math.sqrt(math.pi))


def boot(d: np.ndarray) -> list:
    rng = np.random.default_rng(SEED)
    m = d[rng.integers(0, len(d), (NBOOT, len(d)))].mean(1)
    return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]


def common_end(phi: dict, sn: dict, target: int) -> tuple:
    return max(k for k in phi if k in sn and k[0] <= target - 1)


def run(a) -> None:
    phi, sn = parse_phi(Path(a.phi)), parse_silso(Path(a.silso))
    target = a.target
    end_y, end_m = common_end(phi, sn, target)
    mx = maxima(sn)
    allrows = {y: row(phi, sn, y, end_m, mx) for y in range(min(k[0] for k in phi) + 2, target + 1)}
    allrows = {y: r for y, r in allrows.items() if r is not None}
    models = ["P", "M1", "M2", "M3"]
    hind = []
    for y in range(FIRST_TARGET, LAST_TARGET + 1):
        t = allrows.get(y)
        train = [r for yy, r in allrows.items() if yy <= y - 2 and r["obs"] is not None]
        if t is None or t["obs"] is None or len(train) < MIN_TRAIN:
            continue
        rec = dict(year=y, obs=t["obs"], pol=t["pol"])
        for mdl in models:
            mu, sd = predict(train, t, mdl)
            rec[mdl] = dict(mu=mu, sd=sd, crps=crps(mu, sd, t["obs"]), err=mu - t["obs"])
        hind.append(rec)
    summ = {}
    for mdl in models:
        c = np.array([h[mdl]["crps"] for h in hind])
        e = np.array([h[mdl]["err"] for h in hind])
        summ[mdl] = dict(mean_crps=float(c.mean()), mae=float(np.abs(e).mean()), rmse=float(np.sqrt((e**2).mean())),
                         cover95=float(np.mean([abs(h[mdl]["err"]) <= 1.96 * h[mdl]["sd"] for h in hind])))
    mse_p = np.mean([h["P"]["err"] ** 2 for h in hind])
    tests = {}
    for a_, b_ in (("M2", "P"), ("M1", "P"), ("M3", "M2"), ("M3", "P")):
        d = np.array([h[a_]["crps"] - h[b_]["crps"] for h in hind])
        tests[f"{a_}-{b_}"] = dict(mean=float(d.mean()), ci95=boot(d), wins=int((d < 0).sum()), n=len(d),
                                   skill_mse=float(1 - np.mean([h[a_]["err"] ** 2 for h in hind]) / mse_p) if b_ == "P" else None)
    by_pol = {}
    for p in (-1, 1):
        d = np.array([h["M2"]["crps"] - h["P"]["crps"] for h in hind if h["pol"] == p])
        by_pol["A<0" if p < 0 else "A>0"] = dict(mean=float(d.mean()) if len(d) else None, n=len(d), ci95=boot(d) if len(d) > 1 else None)
    train = [r for yy, r in allrows.items() if yy <= target - 2 and r["obs"] is not None]
    tgt = allrows.get(target)
    fc = {mdl: dict(zip(("mu", "sd"), predict(train, tgt, mdl))) for mdl in models} if tgt else None
    out = dict(registered="prereg/S1-gcr-modulation-2027.md", phi_file=a.phi, silso_file=a.silso, window_end=[end_y, end_m],
               cycle_maxima=mx, n_hindcast=len(hind), summary=summ, tests=tests, M2_minus_P_by_polarity=by_pol,
               forecast_target=target, forecast=fc, forecast_inputs=tgt, hindcast=hind)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(dict(window_end=out["window_end"], cycle_maxima=mx, n=len(hind), summary=summ, tests=tests, by_pol=by_pol, target=target, forecast=fc, inputs=tgt), indent=1))


def score(a) -> None:
    d = json.loads(Path(a.forecast).read_text(encoding="utf-8"))
    fc, tgt = d["forecast"], d["forecast_target"]
    obs = annual(parse_phi(Path(a.phi)), tgt)
    res = {m: dict(mu=v["mu"], sd=v["sd"], crps=crps(v["mu"], v["sd"], obs), err=v["mu"] - obs) for m, v in fc.items()} if obs else None
    print(json.dumps(dict(target=tgt, obs=obs, scores=res), indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch"); f.add_argument("--stamp", default=date.today().isoformat())
    r = sub.add_parser("run"); r.add_argument("--phi", required=True); r.add_argument("--silso", required=True)
    r.add_argument("--target", type=int, default=TARGET); r.add_argument("--out", required=True)
    s = sub.add_parser("score"); s.add_argument("--phi", required=True); s.add_argument("--forecast", required=True)
    a = ap.parse_args()
    {"fetch": lambda: fetch(a.stamp), "run": lambda: run(a), "score": lambda: score(a)}[a.cmd]()
