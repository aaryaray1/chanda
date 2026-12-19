"""S6 post-hoc 2 (labelled, after the referee): matched-span comparison with Mishra & Tyagi, climatology benchmark, H_S6-4 difference, training-start deviation, S6's M over 1989-2023."""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s6_monthly as s6

ROOT = Path(__file__).resolve().parents[1]


def records(h, train_start=None):
    P, S, i0, i1, mx = s6.build()
    F = {u: s6.feats(P, S, u) for u in range(i0, i1 + 1)}
    t0 = s6.idx(*train_start) if train_start else i0
    recs = []
    for t in range(s6.idx(1970, 1), i1 - h + 1):
        f = F.get(t)
        if f is None or (t + h) not in P:
            continue
        train = [(F[u], P[u + h]) for u in range(t0, t - h + 1) if F.get(u) is not None and (u + h) in P]
        if len(train) < s6.MIN_TRAIN:
            continue
        X = np.array([[1, g["phi3"], g["r12"], g["r12b"]] for g, _ in train]); y = np.array([v for _, v in train])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ beta; sd = math.sqrt(float(res @ res) / (len(y) - 4))
        e = np.array([g["phi"] - v for g, v in train]); sdp = math.sqrt(float(np.mean(e ** 2)))
        past = [P[k] for k in range(i0, t + 1) if k in P]
        clim = float(np.mean(past)); sdc = float(np.std(past))
        mu = float(np.array([1, f["phi3"], f["r12"], f["r12b"]]) @ beta); obs = P[t + h]
        recs.append(dict(t=t, target=t + h, obs=obs, rising=f["r12"] > f["r12b"], M=(mu, s6.crps(mu, sd, obs)), P=(f["phi"], s6.crps(f["phi"], sdp, obs)),
                         C=(clim, s6.crps(clim, sdc, obs))))
    return recs


def skill_boot(recs, a, b, rng, block=24, n=4000):
    ea = np.array([(r[a][0] - r["obs"]) ** 2 for r in recs]); eb = np.array([(r[b][0] - r["obs"]) ** 2 for r in recs])
    N = len(ea); nb = int(np.ceil(N / block)); vals = []
    for _ in range(n):
        idx = np.concatenate([np.arange(s, s + block) for s in rng.integers(0, N - block + 1, nb)])[:N]
        vals.append(1 - ea[idx].mean() / eb[idx].mean())
    return float(1 - ea.mean() / eb.mean()), [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


rng = np.random.default_rng(20261219)
out = {"label": "post hoc after the referee (not registered)"}
for h in s6.HORIZONS:
    R = records(h)
    mt = [r for r in R if s6.idx(1996, 1) <= r["target"] <= s6.idx(2025, 12)]
    out[f"h{h}_matched_MT_span_1996_2025_targets"] = dict(n=len(mt), skill_M_vs_P=skill_boot(mt, "M", "P", rng))
    out[f"h{h}_vs_climatology"] = dict(skill_M_vs_C=skill_boot(R, "M", "C", rng)[0], skill_P_vs_C=skill_boot(R, "P", "C", rng)[0], skill_M_vs_P=skill_boot(R, "M", "P", rng)[0])
    late = [r for r in R if s6.idx(1989, 2) <= r["t"] <= s6.idx(2023, 12)]
    d = np.array([r["M"][1] - r["P"][1] for r in late])
    out[f"h{h}_S6M_issue_1989_02_to_2023_12"] = dict(n=len(late), mean=float(d.mean()), ci=s6.bboot(d, rng))
    if h == 12:
        ris = np.array([r["M"][1] - r["P"][1] for r in R if r["rising"]]); fal = np.array([r["M"][1] - r["P"][1] for r in R if not r["rising"]])
        vals = []
        for _ in range(4000):
            vals.append(np.mean(ris[rng.integers(0, len(ris), len(ris))]) - np.mean(fal[rng.integers(0, len(fal), len(fal))]))
        out["h12_rising_minus_falling_iid"] = dict(mean=float(ris.mean() - fal.mean()), ci=[float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))],
                                                   note="iid resampling within phase; the referee's block bootstrap gives -10.4 [-25.4, +4.6]")
    R53 = records(h, train_start=(1953, 1))
    d53 = np.array([r["M"][1] - r["P"][1] for r in R53])
    out[f"h{h}_train_from_1953"] = dict(n=len(R53), mean=float(d53.mean()), ci=s6.bboot(d53, rng))
(ROOT / "results" / "S6-posthoc2.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(json.dumps(out, indent=1))
