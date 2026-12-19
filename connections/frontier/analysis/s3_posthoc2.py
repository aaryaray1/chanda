"""S3 post-hoc 2 (labelled, after the referee): event days from SWPC's own daily summaries (>=10 MeV peak >= 10 pfu), 2013-2025."""
import argparse
import json
import re
import sys
import tarfile
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3_sep as s

ROOT = Path(__file__).resolve().parents[1]
PEAK = re.compile(r"(?:Protons?|proton flux)[^.]{0,80}?greater than 10 MeV[^.]{0,120}?(?:peak|maximum|max)[^.]{0,40}?(\d[\d,]*(?:\.\d+)?)\s*pfu", re.I | re.S)
P24, P25 = (date(2013, 1, 1), date(2019, 12, 31)), (date(2020, 1, 1), date(2025, 12, 31))


def parse(paths):
    fc, summ, late = {}, {}, 0
    for p in paths:
        with tarfile.open(p, "r:gz") as tf:
            for m in tf.getmembers():
                if not m.isfile():
                    continue
                t = tf.extractfile(m).read().decode("latin-1", errors="replace")
                iss = re.search(r":Issued:\s*(\d{4})\s+(\w{3})\s+(\d{1,2})\s+(\d{2})(\d{2})\s*UTC", t)
                if not iss:
                    continue
                it = datetime(int(iss.group(1)), s.MON[iss.group(2).lower()[:3]], int(iss.group(3)), int(iss.group(4)), int(iss.group(5)))
                end = re.search(r"Geophysical Activity Summary\s+\d{1,2}/\d{4}Z\s+to\s+(\d{1,2})/\d{4}Z", t)
                i, j = t.find("IIA."), t.find("IIB.")
                if end and i >= 0 and j > i:
                    dd = int(end.group(1))
                    sd = it.date() if it.day == dd else (it.date() - timedelta(days=1) if (it.date() - timedelta(days=1)).day == dd else None)
                    if sd:
                        mm = PEAK.search(re.sub(r"\s+", " ", t[i:j]))
                        summ[sd] = float(mm.group(1).replace(",", "")) if mm else 0.0
                rng = re.search(r"[Ee]vent [Pp]robabilities\s+(\d{1,2})\s*(\w{3})", t)
                pro = re.search(r"^\s*Proton\s+(\d{1,2})/(\d{1,2})/(\d{1,2})", t, re.M)
                if rng and pro and rng.group(2).lower()[:3] in s.MON:
                    m1 = s.MON[rng.group(2).lower()[:3]]
                    d1 = date(it.year + (1 if (m1 == 1 and it.month == 12) else 0), m1, int(rng.group(1)))
                    if it >= datetime(d1.year, d1.month, d1.day):
                        late += 1
                        continue
                    fc[d1] = [int(pro.group(k)) / 100 for k in (1, 2, 3)]
    return fc, summ, late


def score(fc, ev, per, clim_p, keep, rng, lead=1):
    rows = []
    for d in s.days(*per):
        key = d - timedelta(days=lead - 1)
        if key not in fc or d not in ev or (d - timedelta(days=lead)) not in ev or not keep(d, lead):
            continue
        rows.append((fc[key][lead - 1], 1 if ev[d] else 0, 1.0 if ev[d - timedelta(days=lead)] else 0.0))
    a = np.array(rows); p, o, pers = a[:, 0], a[:, 1], a[:, 2]
    clim = np.full_like(p, clim_p)
    b, bc, bp = s.brier(p, o), s.brier(clim, o), s.brier(pers, o)
    return dict(n=len(p), event_days=int(o.sum()), freq=float(o.mean()), mean_p=float(p.mean()), ratio=float(p.mean() / max(o.mean(), 1e-9)),
                clim_p=clim_p, bss_clim=1 - b / bc, bss_clim_ci=s.bss_boot(p, o, clim, rng),
                bss_pers=(1 - b / bp) if bp > 0 else None, bss_pers_ci=s.bss_boot(p, o, pers, rng) if bp > 0 else None, auc=s.auc(p, o)), (p, o)


def run(a):
    fc, summ, late = parse(sorted((ROOT / "data/s3").glob("*_RSGA.tar.gz")))
    inprog = {d: v >= 10 for d, v in summ.items()}
    onset = {d: (v and not inprog.get(d - timedelta(days=1), False)) for d, v in inprog.items()}
    quiet = lambda d, L: all(not inprog.get(d - timedelta(days=k), True) for k in range(1, L + 1))
    rng = np.random.default_rng(s.SEED)
    freq = lambda per, e, kp=lambda d: True: float(np.mean([e[d] for d in s.days(*per) if d in e and kp(d)]))
    f24a = freq(P24, inprog); f24b = freq(P24, onset, lambda d: not inprog.get(d - timedelta(days=1), True))
    out = dict(label="post hoc after the referee (not registered)", event_source="SWPC RSGA section IIA: '>10 MeV protons ... peak level of X pfu', X >= 10, window 21Z-21Z ending on the day",
               late_reports_excluded=late, n_summaries=len(summ), climatology="2020-2025 uses the 2013-2019 frequency; 2013-2019 uses its own (in-sample) frequency", results={})
    series = {}
    for nm, per, ca, cb in (("2013_2019", P24, f24a, f24b), ("2020_2025", P25, f24a, f24b)):
        for lead in (1, 2, 3):
            r, ser = score(fc, inprog, per, ca, lambda d, L: True, rng, lead)
            out["results"][f"{nm}_inprogress_lead{lead}"] = r
            if lead == 1:
                series[(nm, "a")] = ser
            r, ser = score(fc, onset, per, cb, quiet, rng, lead)
            r["note"] = "persistence is identically 0 on quiet days, so bss_pers here is against a never-forecast"
            out["results"][f"{nm}_quietonset_lead{lead}"] = r
            if lead == 1:
                series[(nm, "b")] = ser
    def logit(p):
        q = np.clip(p, 1e-3, 1 - 1e-3); return np.log(q / (1 - q))
    for dfn in ("a", "b"):
        p24, o24 = series[("2013_2019", dfn)]; p25, o25 = series[("2020_2025", dfn)]
        X = np.c_[np.ones_like(p24), logit(p24)]; w = np.zeros(2)
        for _ in range(60):
            q = 1 / (1 + np.exp(-X @ w)); w = w + np.linalg.solve(X.T @ (X * (q * (1 - q))[:, None]) + 1e-9 * np.eye(2), X.T @ (o24 - q))
        q25 = 1 / (1 + np.exp(-(w[0] + w[1] * logit(p25))))
        clim = np.full_like(p25, o24.mean())
        b_raw, b_cal, b_c = s.brier(p25, o25), s.brier(q25, o25), s.brier(clim, o25)
        out["results"][f"recal_{dfn}"] = dict(coef=list(map(float, w)), bss_raw=1 - b_raw / b_c, bss_cal=1 - b_cal / b_c, bss_cal_ci=s.bss_boot(q25, o25, clim, rng),
                                              mean_p_raw=float(p25.mean()), mean_p_cal=float(q25.mean()), freq=float(o25.mean()))
    ep = lambda per: sum(1 for d in s.days(*per) if onset.get(d))
    out["episodes"] = {"2013_2019": ep(P24), "2020_2025": ep(P25)}
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print("late reports excluded", late, "summaries", len(summ), "episodes", out["episodes"])
    for k, v in out["results"].items():
        if k.startswith("recal"):
            print(k, {kk: (round(x, 3) if isinstance(x, float) else x) for kk, x in v.items()}); continue
        print(f"{k:24s} n={v['n']:5d} ev={v['event_days']:3d} freq={v['freq']:.4f} p={v['mean_p']:.4f} x{v['ratio']:.1f} BSSc={v['bss_clim']:+.3f} "
              f"{[round(x, 2) for x in v['bss_clim_ci']]} BSSp={None if v['bss_pers'] is None else round(v['bss_pers'], 3)} AUC={v['auc'] if v['auc'] is None else round(v['auc'], 3)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "results" / "S3-posthoc2.json"))
    run(ap.parse_args())
