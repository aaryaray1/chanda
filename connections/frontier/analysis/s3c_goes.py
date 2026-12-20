"""S3c (registered): SWPC day-ahead proton probabilities scored against GOES-13/15 >10 MeV integral proton flux, May 2010 - December 2019."""
import argparse
import calendar
import csv
import json
import math
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3_sep as s
import s3_posthoc2 as p2

ROOT = Path(__file__).resolve().parents[1]
URL = "https://www.ncei.noaa.gov/data/goes-space-environment-monitor/access/avg/{y}/{m:02d}/goes{sat}/csv/g{sat}_epead_cpflux_5m_{y}{m:02d}01_{y}{m:02d}{e:02d}.csv"
SATS = (13, 15)
FIRST, LAST = (2010, 5), (2019, 12)
PNEW, PREP = (date(2010, 5, 1), date(2012, 12, 31)), (date(2013, 1, 1), date(2019, 12, 31))
MINPTS, THR = 240, 10.0
FROZEN = {"a": (-0.9990192943297392, 1.1110780347320286), "b": (-1.6416163386858609, 0.909377605631277)}
DAILY = ROOT / "data/s3/goes-p10-daily.csv"


def months():
    y, m = FIRST
    while (y, m) <= LAST:
        yield y, m
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def fetch(raw):
    raw.mkdir(parents=True, exist_ok=True)
    for y, m in months():
        for sat in SATS:
            f = raw / f"g{sat}_{y}{m:02d}.csv"
            if f.exists() or (raw / (f.name + ".404")).exists():
                continue
            u = URL.format(y=y, m=m, sat=sat, e=calendar.monthrange(y, m)[1])
            for attempt in range(6):
                try:
                    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "chanda-physics-agent"}), timeout=120) as r:
                        f.write_bytes(r.read())
                    break
                except urllib.error.HTTPError as e:
                    if e.code == 404:
                        (raw / (f.name + ".404")).write_text("")
                        break
                    if e.code in (429, 503) and attempt < 5:
                        time.sleep(max(int(e.headers.get("Retry-After") or 0), 60 * (attempt + 1)))
                        continue
                    raise
            time.sleep(3.0)
        print("fetched", y, m, flush=True)


def read(path):
    lines = path.read_text(encoding="latin-1").splitlines()
    k = next(i for i, l in enumerate(lines) if l.startswith("data:"))
    rows = csv.reader(lines[k + 1:])
    hdr = next(rows); ix = {h: i for i, h in enumerate(hdr)}
    t, e, w = [], [], []
    for r in rows:
        if len(r) < len(hdr):
            continue
        t.append(datetime.strptime(r[0][:16], "%Y-%m-%d %H:%M"))
        for out, ch in ((e, "ZPGT10E"), (w, "ZPGT10W")):
            v = float(r[ix[ch]])
            out.append(v if int(float(r[ix[ch + "_QUAL_FLAG"]])) == 0 and v >= 0 else math.nan)
    return t, np.array(e), np.array(w)


def level(x):
    w = np.minimum(np.minimum(x[:-2], x[1:-1]), x[2:])
    L = np.full((3, len(x)), np.nan)
    L[0, 2:], L[1, 1:-1], L[2, :-2] = w, w, w
    with np.errstate(all="ignore"):
        return np.where(np.all(np.isnan(L), axis=0), np.nan, np.nanmax(np.where(np.isnan(L), -np.inf, L), axis=0))


def daily_from_raw(raw):
    recs = []
    for sat in SATS:
        T, E, W = [], [], []
        for y, m in months():
            f = raw / f"g{sat}_{y}{m:02d}.csv"
            if f.exists():
                t, e, w = read(f); T += t; E.append(e); W.append(w)
        if not T:
            continue
        E, W = np.concatenate(E), np.concatenate(W)
        t0 = T[0].replace(hour=0, minute=0); n = int((T[-1] - t0).total_seconds() // 300) + 1
        gi = np.array([int((t - t0).total_seconds() // 300) for t in T])
        ge, gw = np.full(n, np.nan), np.full(n, np.nan)
        ge[gi], gw[gi] = E, W
        with np.errstate(all="ignore"):
            gm = np.where(np.isnan(ge), gw, np.where(np.isnan(gw), ge, 0.5 * (ge + gw)))
        ser = {"mean": gm, "E": ge, "W": gw}
        lev = {k: level(v) for k, v in ser.items()}
        for shift, tag in ((0, ""), (36, "_21z")):
            day = (np.arange(n) + shift) // 288
            for d in np.unique(day):
                sel = day == d
                rec = dict(date=(t0.date() + timedelta(days=int(d))).isoformat(), sat=sat, window="ut" if not tag else "21z")
                for k in ser:
                    v, L = ser[k][sel], lev[k][sel]
                    rec[f"n_{k}"] = int(np.sum(~np.isnan(v)))
                    rec[f"peak3_{k}"] = float(np.nanmax(L)) if np.any(~np.isnan(L)) else math.nan
                    rec[f"max_{k}"] = float(np.nanmax(v)) if np.any(~np.isnan(v)) else math.nan
                recs.append(rec)
    DAILY.parent.mkdir(parents=True, exist_ok=True)
    keys = list(recs[0])
    with open(DAILY, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=keys); wr.writeheader()
        for r in recs:
            wr.writerow({k: (f"{v:.5g}" if isinstance(v, float) else v) for k, v in r.items()})
    print("wrote", DAILY, len(recs), "rows")


def load_daily(order=(15, 13), series="mean", window="ut", col="peak3"):
    by = {}
    with open(DAILY, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["window"] != window:
                continue
            by.setdefault(date.fromisoformat(r["date"]), {})[int(r["sat"])] = r
    out = {}
    for d, m in by.items():
        for sat in order:
            r = m.get(sat)
            if r is not None and int(r[f"n_{series}"]) >= MINPTS:
                v = float(r[f"{col}_{series}"])
                out[d] = (0.0 if math.isnan(v) else v, sat)
                break
    return out


def events(peaks):
    inprog = {d: v >= THR for d, (v, _) in peaks.items()}
    onset = {d: (v and not inprog.get(d - timedelta(days=1), False)) for d, v in inprog.items()}
    quiet = lambda d, L: all(not inprog.get(d - timedelta(days=k), True) for k in range(1, L + 1))
    return inprog, onset, quiet


def freq(per, e, kp=lambda d: True):
    v = [e[d] for d in s.days(*per) if d in e and kp(d)]
    return float(np.mean(v)) if v else math.nan


def logit(p):
    q = np.clip(p, 1e-3, 1 - 1e-3)
    return np.log(q / (1 - q))


def sig(x):
    return 1 / (1 + np.exp(-x))


def block_ci(stat, n, rng, nboot=s.NBOOT):
    nb = int(np.ceil(n / s.BLOCK)); v = []
    for _ in range(nboot):
        st = rng.integers(0, n - s.BLOCK + 1, nb)
        v.append(stat(np.concatenate([np.arange(a, a + s.BLOCK) for a in st])[:n]))
    return [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))]


def scoreset(fc, peaks, rng, leads=(1, 2, 3)):
    inprog, onset, quiet = events(peaks)
    res, ser = {}, {}
    for nm, per in (("2010_2012", PNEW), ("2013_2019", PREP)):
        fa, fb = freq(per, inprog), freq(per, onset, lambda d: not inprog.get(d - timedelta(days=1), True))
        for lead in leads:
            for dfn, ev, cp, keep in (("a", inprog, fa, lambda d, L: True), ("b", onset, fb, quiet)):
                r, (p, o) = p2.score(fc, ev, per, cp, keep, rng, lead)
                res[f"{nm}_{dfn}_lead{lead}"] = r
                if lead == 1:
                    ser[(nm, dfn)] = (p, o)
        res[f"{nm}_episodes"] = sum(1 for d in s.days(*per) if onset.get(d))
    return res, ser


def recal(ser, rng):
    out = {}
    for dfn in ("a", "b"):
        p, o = ser[("2010_2012", dfn)]
        clim = np.full_like(p, o.mean())
        w0, w1 = FROZEN[dfn]; q = sig(w0 + w1 * logit(p))
        pr, orr = ser[("2013_2019", dfn)]
        X = np.c_[np.ones_like(pr), logit(pr)]; w = np.zeros(2)
        for _ in range(60):
            qq = sig(X @ w); w = w + np.linalg.solve(X.T @ (X * (qq * (1 - qq))[:, None]) + 1e-9 * np.eye(2), X.T @ (orr - qq))
        qg = sig(w[0] + w[1] * logit(p))
        bss = lambda f, i: 1 - s.brier(f[i], o[i]) / s.brier(clim[i], o[i])
        out[dfn] = dict(n=len(p), events=int(o.sum()), bss_raw=bss(p, slice(None)), bss_frozen=bss(q, slice(None)),
                        bss_frozen_ci=block_ci(lambda i: bss(q, i), len(p), rng),
                        diff_frozen_minus_raw=bss(q, slice(None)) - bss(p, slice(None)),
                        diff_ci=block_ci(lambda i: bss(q, i) - bss(p, i), len(p), rng),
                        mean_p_raw=float(p.mean()), mean_p_frozen=float(q.mean()), freq=float(o.mean()),
                        goes_refit_coef=list(map(float, w)), bss_goes_refit=bss(qg, slice(None)), bss_goes_refit_ci=block_ci(lambda i: bss(qg, i), len(p), rng))
    return out


def kappa(summ, rng):
    pk = load_daily(window="21z")
    ds = [d for d in s.days(*PREP) if d in summ and d in pk]
    a = np.array([summ[d] >= THR for d in ds]); b = np.array([pk[d][0] >= THR for d in ds])
    def k(i):
        x, y = a[i], b[i]; po = np.mean(x == y); pe = x.mean() * y.mean() + (1 - x.mean()) * (1 - y.mean())
        return (po - pe) / (1 - pe) if pe < 1 else math.nan
    allx = np.arange(len(ds))
    return dict(n=len(ds), kappa=float(k(allx)), kappa_ci=block_ci(k, len(ds), rng),
                both=int(np.sum(a & b)), rsga_only=int(np.sum(a & ~b)), goes_only=int(np.sum(~a & b)), neither=int(np.sum(~a & ~b)),
                rsga_only_days=[d.isoformat() for d, x, y in zip(ds, a, b) if x and not y], goes_only_days=[d.isoformat() for d, x, y in zip(ds, a, b) if y and not x])


def run(a):
    fc, summ, late = p2.parse(sorted((ROOT / "data/s3").glob("*_RSGA.tar.gz")))
    rng = np.random.default_rng(s.SEED)
    out = dict(registered="prereg/S3c-sep-forecast-goes.md", late_reports_excluded=late, event_threshold_pfu=THR, min_points_per_day=MINPTS)
    prim, ser = scoreset(fc, load_daily(), rng)
    out["primary"] = prim
    out["recalibration_2010_2012"] = recal(ser, rng)
    out["proxy_agreement_2013_2019"] = kappa(summ, rng)
    sens = {}
    for nm, kw in (("goes13_first", dict(order=(13, 15))), ("east_only", dict(series="E")), ("west_only", dict(series="W")), ("raw_max", dict(col="max"))):
        r, _ = scoreset(fc, load_daily(**kw), rng, leads=(1,))
        sens[nm] = r
    out["sensitivity"] = sens
    pk = load_daily()
    out["coverage"] = {nm: dict(days=sum(1 for d in s.days(*per) if d in pk), goes15=sum(1 for d in s.days(*per) if d in pk and pk[d][1] == 15)) for nm, per in (("2010_2012", PNEW), ("2013_2019", PREP))}
    Path(a.out).write_text(json.dumps(out, indent=1, default=str) + "\n", encoding="utf-8")
    for k, v in prim.items():
        if isinstance(v, dict):
            print(f"{k:22s} n={v['n']:5d} ev={v['event_days']:3d} f={v['freq']:.4f} p={v['mean_p']:.4f} x{v['ratio']:.1f} BSSc={v['bss_clim']:+.3f} "
                  f"{[round(x, 2) for x in v['bss_clim_ci']]} BSSp={None if v['bss_pers'] is None else round(v['bss_pers'], 3)} AUC={None if v['auc'] is None else round(v['auc'], 3)}")
        else:
            print(k, v)
    print(json.dumps(out["recalibration_2010_2012"], indent=0)[:1500])
    print({k: v for k, v in out["proxy_agreement_2013_2019"].items() if not k.endswith("days")})
    for nm, r in sens.items():
        print(nm, {k: (round(v["bss_clim"], 3), v["event_days"]) for k, v in r.items() if isinstance(v, dict)})
    print(out["coverage"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch"); f.add_argument("--raw", required=True)
    d = sub.add_parser("daily"); d.add_argument("--raw", required=True)
    r = sub.add_parser("run"); r.add_argument("--out", default=str(ROOT / "results" / "S3c-sep-forecast-goes.json"))
    a = ap.parse_args()
    {"fetch": lambda: fetch(Path(a.raw)), "daily": lambda: daily_from_raw(Path(a.raw)), "run": lambda: run(a)}[a.cmd]()
