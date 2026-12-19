"""S3 post-hoc (labelled, not registered): event definitions that match SWPC's product better than onset-only."""
import argparse
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3_sep as s

ROOT = Path(__file__).resolve().parents[1]


def parse_spe_full(path: Path) -> list:
    ev, year = [], None
    for ln in path.read_text(encoding="latin-1", errors="replace").splitlines():
        y = re.fullmatch(r"\s*(\d{4})\s*", ln)
        if y:
            year = int(y.group(1))
            continue
        m = re.match(r"^\s*(\w{3})\s+(\d{1,2})/(\d{4})\s+(\w{3})\s+(\d{1,2})/(\d{4})\s+(\d+)", ln)
        if year and m and m.group(1).lower()[:3] in s.MON and m.group(4).lower()[:3] in s.MON:
            m1, m2 = s.MON[m.group(1).lower()[:3]], s.MON[m.group(4).lower()[:3]]
            start = date(year, m1, int(m.group(2)))
            mx = date(year + (1 if m2 < m1 else 0), m2, int(m.group(5)))
            mx = max(mx, start) if (mx - start).days < 300 else start
            ev.append(dict(start=start, max=mx, pfu=int(m.group(7))))
    return ev


def score(fc, period, base, event_day, keep_day, rng, lead=1):
    rows = []
    for d in s.days(*period):
        key = d - timedelta(days=lead - 1)
        if key not in fc or not keep_day(d, lead):
            continue
        p = fc[key][lead - 1]
        rows.append((p, 1 if event_day(d) else 0, 1.0 if event_day(d - timedelta(days=lead)) else 0.0))
    a = np.array(rows)
    p, o, pers = a[:, 0], a[:, 1], a[:, 2]
    clim = np.full_like(p, base)
    b, bc, bp = s.brier(p, o), s.brier(clim, o), s.brier(pers, o)
    return dict(n=len(p), events=int(o.sum()), base_rate=float(o.mean()), mean_p=float(p.mean()), clim_prob=base,
                bss_clim=1 - b / bc, bss_clim_ci=s.bss_boot(p, o, clim, rng),
                bss_pers=(1 - b / bp) if bp > 0 else None, bss_pers_ci=s.bss_boot(p, o, pers, rng) if bp > 0 else None, auc=s.auc(p, o))


def run(a):
    data = ROOT / "data" / "s3"
    fc = s.parse_rsga(sorted(data.glob("*_RSGA.tar.gz")))
    ev = parse_spe_full(sorted(data.glob("SPE-*.txt"))[-1])
    onset = {e["start"] for e in ev}
    active = set()
    for e in ev:
        d = e["start"]
        while d <= e["max"] + timedelta(days=1):
            active.add(d); d += timedelta(days=1)
    busy = set()
    for e in ev:
        d = e["start"]
        while d <= e["max"] + timedelta(days=2):
            busy.add(d); d += timedelta(days=1)
    rate = lambda per, f: float(np.mean([1 if f(d) else 0 for d in s.days(*per)]))
    rng = np.random.default_rng(s.SEED)
    out = dict(label="post hoc, not registered", n_events_parsed=len(ev),
               definitions={"in_progress_proxy": "event day = any day from onset to the day after maximum (SPE list has no end times)",
                            "new_onsets_on_quiet_days": "event day = onset day; scored only on days with no event between its onset and maximum+2 days covering the issue day or the target day"},
               results={})
    for name, per, prev in (("c24", s.C24, s.C23), ("c25", s.C25, s.C24)):
        for lead in (1, 2, 3):
            out["results"][f"{name}_inprogress_lead{lead}"] = score(fc, per, rate(prev, lambda d: d in active), lambda d: d in active, lambda d, L: True, rng, lead)
            quiet = lambda d, L: all((d - timedelta(days=k)) not in busy for k in range(1, L + 1)) and (d not in busy or d in onset)
            out["results"][f"{name}_quietonset_lead{lead}"] = score(fc, per, rate(prev, lambda d: d in onset), lambda d: d in onset, quiet, rng, lead)
    def series(per, event_day, keep_day, lead=1):
        r = [(fc[d - timedelta(days=lead - 1)][lead - 1], 1 if event_day(d) else 0) for d in s.days(*per)
             if (d - timedelta(days=lead - 1)) in fc and keep_day(d, lead)]
        a_ = np.array(r); return a_[:, 0], a_[:, 1]
    def logit_fit(p, o):
        x = np.log(np.clip(p, 1e-3, 1 - 1e-3) / (1 - np.clip(p, 1e-3, 1 - 1e-3))); w = np.zeros(2)
        X = np.c_[np.ones_like(x), x]
        for _ in range(50):
            q = 1 / (1 + np.exp(-X @ w)); g = X.T @ (o - q); H = X.T @ (X * (q * (1 - q))[:, None]) + 1e-9 * np.eye(2)
            w = w + np.linalg.solve(H, g)
        return w
    def apply(w, p):
        x = np.log(np.clip(p, 1e-3, 1 - 1e-3) / (1 - np.clip(p, 1e-3, 1 - 1e-3))); return 1 / (1 + np.exp(-(w[0] + w[1] * x)))
    quiet1 = lambda d, L: all((d - timedelta(days=k)) not in busy for k in range(1, L + 1)) and (d not in busy or d in onset)
    for nm, ev_f, keep in (("inprogress", lambda d: d in active, lambda d, L: True), ("quietonset", lambda d: d in onset, quiet1)):
        p24, o24 = series(s.C24, ev_f, keep); p25, o25 = series(s.C25, ev_f, keep)
        w = logit_fit(p24, o24); q25 = apply(w, p25)
        clim = np.full_like(p25, o24.mean())
        b_raw, b_cal, b_cl = s.brier(p25, o25), s.brier(q25, o25), s.brier(clim, o25)
        out["results"][f"recalibrated_c24_to_c25_{nm}_lead1"] = dict(
            coef=list(map(float, w)), mean_p_raw=float(p25.mean()), mean_p_cal=float(q25.mean()), base_rate_c25=float(o25.mean()),
            bss_clim_raw=1 - b_raw / b_cl, bss_clim_cal=1 - b_cal / b_cl, bss_clim_cal_ci=s.bss_boot(q25, o25, clim, rng),
            note="logistic recalibration fitted on cycle 24 only, applied unchanged to cycle 25; climatology = cycle-24 frequency")
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for k, v in out["results"].items():
        if k.startswith("recalibrated"):
            print(k, json.dumps({kk: (round(vv, 4) if isinstance(vv, float) else vv) for kk, vv in v.items() if kk != "note"})); continue
        print(f"{k:24s} n={v['n']:5d} ev={v['events']:3d} base={v['base_rate']:.4f} meanp={v['mean_p']:.4f} BSSc={v['bss_clim']:+.3f} "
              f"{[round(x, 3) for x in v['bss_clim_ci']]} BSSp={None if v['bss_pers'] is None else round(v['bss_pers'], 3)} "
              f"{None if v['bss_pers_ci'] is None else [round(x, 3) for x in v['bss_pers_ci']]} AUC={v['auc'] if v['auc'] is None else round(v['auc'], 3)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "results" / "S3-posthoc.json"))
    run(ap.parse_args())
