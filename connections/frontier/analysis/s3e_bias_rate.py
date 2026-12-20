"""S3e: does SWPC's onset over-forecast grow as solar activity falls? Monthly Poisson model of onsets with SWPC's probabilities as offset; fit 2013-2026 (exploratory), frozen for a registered 2027 test."""
import argparse
import json
import math
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s1_gcr as s1
import s3_posthoc2 as p2
import s3_sep as s

ROOT = Path(__file__).resolve().parents[1]
SILSO = ROOT / "data/s/silso-2026-12-18.txt"


def monthly(tars, silso, first, last):
    fc, summ, late = p2.parse(tars)
    sn = s1.parse_silso(silso)
    inprog = {d: v >= 10 for d, v in summ.items()}
    rows = {}
    for d in s.days(first, last):
        prev = d - timedelta(days=1)
        if d not in fc or d not in inprog or prev not in inprog or inprog[prev]:
            continue
        r = rows.setdefault((d.year, d.month), dict(P=0.0, k=0, n=0))
        r["P"] += fc[d][0]; r["k"] += int(inprog[d]); r["n"] += 1
    out = []
    for (y, m), r in sorted(rows.items()):
        prev12 = [((y * 12 + m - 1 - j) // 12, (y * 12 + m - 1 - j) % 12 + 1) for j in range(1, 13)]
        if r["n"] < 15 or any(k not in sn for k in prev12):
            continue
        prev24 = [((y * 12 + m - 1 - j) // 12, (y * 12 + m - 1 - j) % 12 + 1) for j in range(13, 25)]
        if any(k not in sn for k in prev24):
            continue
        s12, s12b = float(np.mean([sn[k] for k in prev12])), float(np.mean([sn[k] for k in prev24]))
        out.append(dict(y=y, m=m, P=r["P"], k=r["k"], n=r["n"], sn12=s12, declining=s12 < s12b))
    return out, late


def design(rows, kind, c):
    x = np.log(np.maximum([r["sn12"] for r in rows], 1.0))
    if kind == "phase":
        return np.c_[np.ones(len(rows)), [1.0 if r["declining"] else 0.0 for r in rows]]
    return np.c_[np.ones_like(x), x - c] if kind is True or kind == "sn" else np.ones((len(x), 1))


def fit(rows, slope=True, c=None):
    P = np.array([r["P"] for r in rows]); k = np.array([r["k"] for r in rows], float)
    x = np.log(np.maximum([r["sn12"] for r in rows], 1.0))
    c = float(x.mean()) if c is None else c
    X = design(rows, slope, c)
    w = np.zeros(X.shape[1]); w[0] = math.log(max(k.sum(), 0.5) / P.sum())
    for _ in range(100):
        mu = P * np.exp(X @ w)
        w = w + np.linalg.solve(X.T @ (X * mu[:, None]) + 1e-9 * np.eye(len(w)), X.T @ (k - mu))
    mu = P * np.exp(X @ w)
    cov = np.linalg.inv(X.T @ (X * mu[:, None]))
    ll = float(np.sum(k * np.log(np.maximum(mu, 1e-300)) - mu - np.array([math.lgamma(v + 1) for v in k])))
    return dict(coef=list(map(float, w)), se=list(map(float, np.sqrt(np.diag(cov)))), c=c, ll=ll, n_months=len(rows), onsets=int(k.sum()), sumP=float(P.sum()))


def loglik(rows, model, kind):
    P = np.array([r["P"] for r in rows]); k = np.array([r["k"] for r in rows], float)
    X = design(rows, {"m0": False, "sn": "sn", "phase": "phase"}.get(kind, kind), model["c"])
    eta = X @ np.array(model["coef"])
    mu = P * np.exp(eta)
    return float(np.sum(k * np.log(np.maximum(mu, 1e-300)) - mu - np.array([math.lgamma(v + 1) for v in k])))


def explore(a):
    tars = [ROOT / f"data/s3/{y}_RSGA.tar.gz" for y in range(2012, 2026)] + [ROOT / "data/s3/rsga-2026-partial.tar.gz"]
    rows, late = monthly(tars, SILSO, date(2013, 1, 1), date(2026, 12, 19))
    m0, m1, mp = fit(rows, slope=False), fit(rows, slope=True), fit(rows, slope="phase")
    rng = np.random.default_rng(20261220); years = sorted({r["y"] for r in rows}); bs = []
    for _ in range(2000):
        pick = rng.choice(years, len(years))
        rr = [r for y in pick for r in rows if r["y"] == y]
        if sum(r["k"] for r in rr) > 0:
            bs.append(fit(rr, slope=True, c=m1["c"])["coef"][1])
    out = dict(label="exploratory (post hoc): fitted on 2013-2026, the data that suggested the hypothesis", months=len(rows), late_excluded=late,
               model0_constant_bias=m0, model1_sn12_slope=m1, lr_stat=2 * (m1["ll"] - m0["ll"]),
               model_phase=mp, lr_stat_phase=2 * (mp["ll"] - m0["ll"]),
               bias_phase=dict(rising_or_flat=math.exp(-mp["coef"][0]), declining=math.exp(-(mp["coef"][0] + mp["coef"][1]))),
               declining_months=sum(1 for r in rows if r["declining"]),
               slope_year_bootstrap_ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
               bias_constant=math.exp(-m0["coef"][0]),
               bias_at_sn12={str(v): math.exp(-(m1["coef"][0] + m1["coef"][1] * (math.log(v) - m1["c"]))) for v in (20, 40, 80, 120, 160)},
               by_year={str(y): dict(onsets=sum(r["k"] for r in rows if r["y"] == y), sumP=round(sum(r["P"] for r in rows if r["y"] == y), 3),
                                     sn12_mean=round(float(np.mean([r["sn12"] for r in rows if r["y"] == y])), 1)) for y in years})
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "by_year"}, indent=1))
    for y, v in out["by_year"].items():
        print(y, v, "ratio", None if not v["onsets"] else round(v["sumP"] / v["onsets"], 2))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "explore":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("explore"); e.add_argument("--out", default=str(ROOT / "results" / "S3e-bias-rate-explore.json"))
    a = ap.parse_args()
    explore(a)


FROZEN = dict(m0=dict(coef=[-1.1209943399196582], c=3.7393363109927584), sn=dict(coef=[-1.2474625376663984, 0.17558324015076185], c=3.7393363109927584),
              phase=dict(coef=[-1.032456298516358, -0.27677701646707087], c=3.7393363109927584))


def fetch_year(year, tar):
    import ftplib, io, tarfile
    ftp = ftplib.FTP("ftp.swpc.noaa.gov", timeout=60); ftp.login()
    ftp.cwd(f"/pub/warehouse/{year}/RSGA")
    names = sorted(n for n in ftp.nlst() if n.endswith("RSGA.txt"))
    with tarfile.open(tar, "w:gz") as tf:
        for n in names:
            b = io.BytesIO(); ftp.retrbinary(f"RETR {n}", b.write)
            ti = tarfile.TarInfo(f"{year}_RSGA/{n}"); ti.size = b.tell(); b.seek(0); tf.addfile(ti, b)
    ftp.quit()
    print("stored", len(names), "reports in", tar)


def score(a):
    y = a.year
    rows, late = monthly([Path(x) for x in a.prev_tar] + [Path(a.tar)], Path(a.silso), date(y, 1, 1), date(y, 12, 31))
    P = np.array([r["P"] for r in rows]); k = np.array([r["k"] for r in rows], float)
    lam = P.sum() / math.exp(-FROZEN["m0"]["coef"][0])
    cdf = lambda n: sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(n + 1))
    lo = next(n for n in range(1000) if cdf(n) >= 0.05); hi = next(n for n in range(1000) if cdf(n) >= 0.95)
    ll = {nm: loglik(rows, FROZEN[nm], nm) for nm in ("m0", "sn", "phase")}
    rng = np.random.default_rng(20261220); sims = {"sn": [], "phase": []}
    mu0 = P * math.exp(FROZEN["m0"]["coef"][0])
    for _ in range(20000):
        kk = rng.poisson(mu0); rr = [dict(r, k=int(v)) for r, v in zip(rows, kk)]
        l0 = loglik(rr, FROZEN["m0"], "m0")
        for nm in sims:
            sims[nm].append(loglik(rr, FROZEN[nm], nm) - l0)
    out = dict(registered="prereg/S3e-onset-bias-2027.md", year=y, months=len(rows), late_excluded=late, onsets=int(k.sum()), sumP=float(P.sum()),
               expected_m0=lam, interval90_m0=[lo, hi], ratio=float(P.sum() / k.sum()) if k.sum() else None, loglik=ll,
               dll_vs_m0={nm: ll[nm] - ll["m0"] for nm in sims}, mc_p_vs_m0={nm: float(np.mean(np.array(sims[nm]) >= ll[nm] - ll["m0"])) for nm in sims},
               declining_months=sum(1 for r in rows if r["declining"]))
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] in ("fetch", "score"):
    ap2 = argparse.ArgumentParser()
    sub2 = ap2.add_subparsers(dest="cmd", required=True)
    f2 = sub2.add_parser("fetch"); f2.add_argument("--year", type=int, required=True); f2.add_argument("--tar", required=True)
    s2 = sub2.add_parser("score"); s2.add_argument("--year", type=int, required=True); s2.add_argument("--tar", required=True)
    s2.add_argument("--prev-tar", nargs="*", default=[]); s2.add_argument("--silso", required=True); s2.add_argument("--out", required=True)
    b = ap2.parse_args()
    fetch_year(b.year, b.tar) if b.cmd == "fetch" else score(b)
