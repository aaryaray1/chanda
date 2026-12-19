"""S2b (model study, not registered): expected solar-particle-event exposure for the S2 Mars missions, from cycle analogues 21-24."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s1_gcr as s1
import s3_posthoc as s3p
import s3_posthoc2 as s3p2
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[1]
T25 = 2024.79
ANALOGS = (21, 22, 23, 24)
THRESH = (10, 100, 1000)


def decyear(d):
    return d.year + (d.timetuple().tm_yday - 0.5) / 365.25


def run(a):
    mx = s1.maxima(s1.parse_silso(ROOT / "data/s/silso-2026-12-18.txt"))
    lst = [e for e in s3p.parse_spe_full(sorted((ROOT / "data/s3").glob("SPE-*.txt"))[-1]) if e["start"] < date(2013, 1, 1)]
    byday = {}
    for e in lst:
        byday[e["start"]] = max(byday.get(e["start"], 0), e["pfu"])
    _, summ, _ = s3p2.parse(sorted((ROOT / "data/s3").glob("*_RSGA.tar.gz")))
    d, end = date(2013, 1, 1), date(2025, 12, 31)
    while d <= end:
        if summ.get(d, 0) >= 10 and summ.get(d - timedelta(days=1), 0) < 10:
            k, peak = d, 0.0
            while summ.get(k, 0) >= 10:
                peak = max(peak, summ[k]); k += timedelta(days=1)
            byday[d] = max(byday.get(d, 0), peak)
        d += timedelta(days=1)
    tev = np.array([decyear(x) for x in sorted(byday)]); pfu = np.array([byday[x] for x in sorted(byday)])
    missions = json.loads((ROOT / "results/S-mars-windows.json").read_text(encoding="utf-8"))["conjunction_class"]
    end_cov = 2025.99
    rel = {}
    for k in ANALOGS:
        rel[k] = (tev - mx[k], mx[k])
    out = dict(label="model study (not a registered test); revised after the S3/S2b referee", analog_maxima={k: mx[k] for k in ANALOGS},
               note="events (>=10 MeV, >=10 pfu at GOES, 1 AU; one per start day, largest peak) mapped onto cycles 21-24 aligned on their sunspot maxima. Events before 2013 from NOAA's list; 2013-2025 episodes from SWPC's daily RSGA summaries, because the list is incomplete after 2013",
               n_events=len(tev),
               missions=[])
    for m in missions:
        if m["cap_d"] not in (150, 180, 400):
            continue
        t0 = 2000.0 + (m["depart_jd"] - 2451544.5) / 365.25
        t1 = t0 + m["out_d"] / 365.25; t2 = t1 + m["stay_d"] / 365.25; t3 = t2 + m["back_d"] / 365.25
        phases = {"cruise": [(t0, t1), (t2, t3)], "surface": [(t1, t2)]}
        res = {}
        for ph, ivs in phases.items():
            counts = {th: [] for th in THRESH}
            for k in ANALOGS:
                r, tk = rel[k]
                if tk + (t3 - T25) > end_cov:
                    continue
                for th in THRESH:
                    n = sum(int(np.sum((r >= lo - T25) & (r < hi - T25) & (pfu >= th))) for lo, hi in ivs)
                    counts[th].append(n)
            res[ph] = {f">={th}pfu": dict(mean=float(np.mean(v)) if v else None, analogs=v) for th, v in counts.items()}
        rec = {kk: m[kk] for kk in ("depart", "cap_d", "out_d", "stay_d", "back_d", "dv_total")}
        rec["spe"] = res
        an = res["cruise"][">=1000pfu"]["analogs"]
        rec["analogs_with_1000pfu_in_cruise"] = f"{sum(1 for x in an if x > 0)}/{len(an)}"
        out["missions"].append(rec)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print("analog maxima", {k: round(v, 2) for k, v in mx.items() if k in ANALOGS})
    print("depart     cap | cruise >=10 / >=100 / >=1000 (mean over analogs) | surface >=10 / >=1000 | analogs with >=1 x 1000 pfu in cruise | per-analog cruise >=1000")
    for r in out["missions"]:
        c, s_ = r["spe"]["cruise"], r["spe"]["surface"]
        f = lambda d, k: "-" if d[k]["mean"] is None else f"{d[k]['mean']:.1f}"
        print(f"{r['depart']} {r['cap_d']:3d} | {f(c,'>=10pfu'):>4} / {f(c,'>=100pfu'):>4} / {f(c,'>=1000pfu'):>4}  n_an={len(c['>=10pfu']['analogs'])} | "
              f"{f(s_,'>=10pfu'):>4} / {f(s_,'>=1000pfu'):>4} | {r['analogs_with_1000pfu_in_cruise']} | {c['>=1000pfu']['analogs']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "results" / "S2b-spe-exposure.json"))
    run(ap.parse_args())
