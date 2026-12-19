"""S6: monthly-resolution forecasts of the modulation potential (Usoskin 2017 series) at 6, 12 and 24 months, persistence + sunspot trend."""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s1_gcr as s1
import s2_mission_dose as s2

ROOT = Path(__file__).resolve().parents[1]
HORIZONS = (6, 12, 24)
FIRST_ISSUE, MIN_TRAIN = (1970, 1), 120
SEED, NBOOT, BLOCK = 20261219, 10000, 24


def idx(y, m):
    return y * 12 + (m - 1)


def build():
    phi = s2.parse_table(s2.U17)
    sn = s1.parse_silso(s2.SILSO)
    ks = sorted(phi)
    i0, i1 = idx(*ks[0]), idx(*ks[-1])
    P = {idx(*k): v for k, v in phi.items()}
    S = {idx(*k): v for k, v in sn.items()}
    mx = s1.maxima(sn)
    return P, S, i0, i1, mx


def feats(P, S, t):
    if any(k not in P for k in (t, t - 1, t - 2)) or any(k not in S for k in range(t - 23, t + 1)):
        return None
    return dict(phi=P[t], phi3=(P[t] + P[t - 1] + P[t - 2]) / 3, r12=float(np.mean([S[k] for k in range(t - 11, t + 1)])),
                r12b=float(np.mean([S[k] for k in range(t - 23, t - 11)])))


def crps(mu, sd, y):
    z = (y - mu) / sd
    return sd * (z * (2 * 0.5 * (1 + math.erf(z / math.sqrt(2))) - 1) + 2 * math.exp(-z * z / 2) / math.sqrt(2 * math.pi) - 1 / math.sqrt(math.pi))


def bboot(d, rng):
    n = len(d); nb = int(np.ceil(n / BLOCK))
    m = [np.concatenate([d[s:s + BLOCK] for s in rng.integers(0, n - BLOCK + 1, nb)])[:n].mean() for _ in range(NBOOT)]
    return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]


def run(a):
    P, S, i0, i1, mx = build()
    rng = np.random.default_rng(SEED)
    F = {u: feats(P, S, u) for u in range(i0, i1 + 1)}
    out = dict(registered="prereg/S6-monthly-modulation.md", series="Oulu Phi_Table_2017 (Usoskin et al. 2017)", horizons={})
    for h in HORIZONS:
        recs = []
        for t in range(idx(*FIRST_ISSUE), i1 - h + 1):
            f = F.get(t)
            if f is None or (t + h) not in P:
                continue
            train = [(F[u], P[u + h]) for u in range(i0, t - h + 1) if F.get(u) is not None and (u + h) in P]
            if len(train) < MIN_TRAIN:
                continue
            X = np.array([[1, g["phi3"], g["r12"], g["r12b"]] for g, _ in train]); y = np.array([v for _, v in train])
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            res = y - X @ beta; sd = math.sqrt(float(res @ res) / (len(y) - 4))
            e_p = np.array([g["phi"] - v for g, v in train]); sd_p = math.sqrt(float(np.mean(e_p ** 2)))
            e_p3 = np.array([g["phi3"] - v for g, v in train]); sd_p3 = math.sqrt(float(np.mean(e_p3 ** 2)))
            obs = P[t + h]
            mu = float(np.array([1, f["phi3"], f["r12"], f["r12b"]]) @ beta)
            yy, mm = divmod(t, 12)
            recs.append(dict(issue=f"{yy}-{mm + 1:02d}", obs=obs, rising=f["r12"] > f["r12b"],
                             M=(mu, sd, crps(mu, sd, obs)), P=(f["phi"], sd_p, crps(f["phi"], sd_p, obs)), P3=(f["phi3"], sd_p3, crps(f["phi3"], sd_p3, obs))))
        dM = np.array([r["M"][2] - r["P"][2] for r in recs]); dM3 = np.array([r["M"][2] - r["P3"][2] for r in recs])
        mse = lambda k: float(np.mean([(r[k][0] - r["obs"]) ** 2 for r in recs]))
        ph = {}
        for lab, sel in (("rising", True), ("falling", False)):
            d = np.array([r["M"][2] - r["P"][2] for r in recs if r["rising"] == sel])
            ph[lab] = dict(n=len(d), mean=float(d.mean()), ci=bboot(d, rng))
        out["horizons"][str(h)] = dict(n=len(recs), first=recs[0]["issue"], last=recs[-1]["issue"],
                                       mean_crps={k: float(np.mean([r[k][2] for r in recs])) for k in ("M", "P", "P3")},
                                       M_minus_P=dict(mean=float(dM.mean()), ci=bboot(dM, rng), wins=int((dM < 0).sum())),
                                       M_minus_P3=dict(mean=float(dM3.mean()), ci=bboot(dM3, rng), wins=int((dM3 < 0).sum())),
                                       mse_skill_vs_P=1 - mse("M") / mse("P"), mse_skill_vs_P3=1 - mse("M") / mse("P3"),
                                       coverage95_M=float(np.mean([abs(r["M"][0] - r["obs"]) <= 1.96 * r["M"][1] for r in recs])), by_phase=ph)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for h, v in out["horizons"].items():
        print(h, json.dumps({k: v[k] for k in ("n", "first", "last", "mean_crps", "M_minus_P", "M_minus_P3", "mse_skill_vs_P", "mse_skill_vs_P3", "coverage95_M", "by_phase")}))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "results" / "S6-monthly-modulation.json"))
    run(ap.parse_args())
