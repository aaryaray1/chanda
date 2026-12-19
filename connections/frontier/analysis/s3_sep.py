"""S3: skill of NOAA SWPC day-1 proton-event probability forecasts (RSGA) in solar cycles 24 and 25."""
import argparse
import io
import json
import re
import tarfile
import urllib.request
from datetime import date, timedelta
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "s3"
FTP = "ftp://ftp.swpc.noaa.gov/pub"
MON = {m: i for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}
C23 = (date(1996, 8, 1), date(2008, 12, 31))
C24 = (date(2009, 1, 1), date(2019, 12, 31))
C25 = (date(2020, 1, 1), date(2025, 10, 31))
SEED, NBOOT, BLOCK = 20261219, 10000, 27


def fetch(years) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    for y in years:
        p = DATA / f"{y}_RSGA.tar.gz"
        if not p.exists():
            with urllib.request.urlopen(f"{FTP}/warehouse/{y}/{y}_RSGA.tar.gz", timeout=300) as r:
                p.write_bytes(r.read())
    with urllib.request.urlopen(f"{FTP}/indices/SPE.txt", timeout=120) as r:
        (DATA / f"SPE-{date.today().isoformat()}.txt").write_bytes(r.read())


def parse_rsga(paths) -> dict:
    out = {}
    for p in paths:
        with tarfile.open(p, "r:gz") as tf:
            for m in tf.getmembers():
                if not m.isfile():
                    continue
                t = tf.extractfile(m).read().decode("latin-1", errors="replace")
                iss = re.search(r":Issued:\s*(\d{4})\s+(\w{3})\s+(\d{1,2})\s+(\d{4})\s*UTC", t)
                rng = re.search(r"[Ee]vent [Pp]robabilities\s+(\d{1,2})\s*(\w{3})\s*-\s*(\d{1,2})\s*(\w{3})", t)
                pro = re.search(r"^\s*Proton\s+(\d{1,2})/(\d{1,2})/(\d{1,2})", t, re.M)
                if not (iss and rng and pro):
                    continue
                y = int(iss.group(1))
                m1 = MON.get(rng.group(2).lower()[:3])
                if m1 is None:
                    continue
                d1 = date(y + (1 if m1 == 1 and MON[iss.group(2).lower()[:3]] == 12 else 0), m1, int(rng.group(1)))
                out[d1] = [int(pro.group(k)) / 100 for k in (1, 2, 3)]
    return out


def parse_spe(path: Path) -> list:
    onsets, year = [], None
    for ln in path.read_text(encoding="latin-1", errors="replace").splitlines():
        m = re.match(r"^\s*(\d{4})\s+(\w{3})\s+(\d{1,2})/(\d{4})", ln)
        if m and m.group(2).lower()[:3] in MON:
            onsets.append(date(int(m.group(1)), MON[m.group(2).lower()[:3]], int(m.group(3))))
            continue
        y = re.fullmatch(r"\s*(\d{4})\s*", ln)
        if y:
            year = int(y.group(1))
            continue
        m = re.match(r"^\s*(\w{3})\s+(\d{1,2})/(\d{4})", ln)
        if year and m and m.group(1).lower()[:3] in MON:
            onsets.append(date(year, MON[m.group(1).lower()[:3]], int(m.group(2))))
    return sorted(set(onsets))


def days(a: date, b: date):
    d = a
    while d <= b:
        yield d
        d += timedelta(days=1)


def brier(p, o):
    return float(np.mean((np.asarray(p) - np.asarray(o)) ** 2))


def bss_boot(p, o, ref, rng):
    n = len(p)
    nb = int(np.ceil(n / BLOCK))
    vals = []
    for _ in range(NBOOT):
        st = rng.integers(0, n - BLOCK + 1, nb)
        idx = np.concatenate([np.arange(s, s + BLOCK) for s in st])[:n]
        b, r = brier(p[idx], o[idx]), brier(ref[idx], o[idx])
        vals.append(1 - b / r if r > 0 else np.nan)
    v = np.array(vals)
    v = v[np.isfinite(v)]
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]


def auc(p, o):
    pos, neg = p[o == 1], p[o == 0]
    if len(pos) == 0 or len(neg) == 0:
        return None
    gt = (pos[:, None] > neg[None, :]).mean()
    eq = (pos[:, None] == neg[None, :]).mean()
    return float(gt + 0.5 * eq)


def score_period(fc, onsets, period, base_prev, lead, exclude_after_onset, rng):
    on = set(onsets)
    rows = []
    for d in days(*period):
        key = d - timedelta(days=lead - 1)
        if key not in fc:
            continue
        if exclude_after_onset and (d - timedelta(days=1)) in on:
            continue
        p = fc[key][lead - 1]
        obs = 1 if d in on else 0
        pers = 1.0 if (d - timedelta(days=lead)) in on else 0.0
        rows.append((p, obs, pers))
    a = np.array(rows)
    p, o, pers = a[:, 0], a[:, 1], a[:, 2]
    clim = np.full_like(p, base_prev)
    b, bc, bp = brier(p, o), brier(clim, o), brier(pers, o)
    bins = [(0, 0.05), (0.05, 0.15), (0.15, 0.35), (0.35, 0.65), (0.65, 1.01)]
    rel = []
    for lo, hi in bins:
        k = (p >= lo) & (p < hi)
        if k.sum():
            rel.append(dict(bin=[lo, hi], n=int(k.sum()), mean_p=float(p[k].mean()), obs_freq=float(o[k].mean())))
    return dict(period=[str(period[0]), str(period[1])], lead_days=lead, n_days=len(p), n_event_days=int(o.sum()),
                base_rate=float(o.mean()), clim_prob_prev_cycle=base_prev, mean_forecast=float(p.mean()),
                brier=b, brier_clim=bc, brier_pers=bp,
                bss_clim=1 - b / bc, bss_clim_ci=bss_boot(p, o, clim, rng),
                bss_pers=1 - b / bp if bp > 0 else None, bss_pers_ci=bss_boot(p, o, pers, rng),
                auc=auc(p, o), reliability=rel)


def run(a):
    fc = parse_rsga(sorted(DATA.glob("*_RSGA.tar.gz")))
    spe = sorted(DATA.glob("SPE-*.txt"))[-1]
    onsets = parse_spe(spe)
    rate = lambda per: float(np.mean([1 if d in set(onsets) else 0 for d in days(*per)]))
    r23, r24 = rate(C23), rate(C24)
    rng = np.random.default_rng(SEED)
    res = dict(registered="prereg/S3-sep-forecast-skill.md", spe_file=spe.name, n_forecast_days=len(fc),
               forecast_span=[str(min(fc)), str(max(fc))], n_onsets=len(onsets), onset_span=[str(onsets[0]), str(onsets[-1])],
               base_rate_c23=r23, base_rate_c24=r24, results={})
    for name, per, base in (("c24", C24, r23), ("c25", C25, r24)):
        for lead in (1, 2, 3):
            for excl in (False, True):
                res["results"][f"{name}_lead{lead}{'_excl' if excl else ''}"] = score_period(fc, onsets, per, base, lead, excl, rng)
    c24, c25 = res["results"]["c24_lead1"], res["results"]["c25_lead1"]
    res["H_S3_3_difference_bss_clim_c25_minus_c24"] = c25["bss_clim"] - c24["bss_clim"]
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    for k, v in res["results"].items():
        print(f"{k:16s} n={v['n_days']:5d} ev={v['n_event_days']:3d} BS={v['brier']:.4f} clim={v['brier_clim']:.4f} pers={v['brier_pers']:.4f} "
              f"BSSc={v['bss_clim']:+.3f} {[round(x, 3) for x in v['bss_clim_ci']]} BSSp={v['bss_pers'] if v['bss_pers'] is None else round(v['bss_pers'], 3)} "
              f"{[round(x, 3) for x in v['bss_pers_ci']]} AUC={v['auc'] if v['auc'] is None else round(v['auc'], 3)} meanp={v['mean_forecast']:.4f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch")
    r = sub.add_parser("run"); r.add_argument("--out", default=str(ROOT / "results" / "S3-sep-forecast-skill.json"))
    a = ap.parse_args()
    if a.cmd == "fetch":
        fetch(range(2008, 2026))
    else:
        run(a)
