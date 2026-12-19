"""S1 post-hoc checks (labelled, not registered): AR(1) benchmark, coefficients, block bootstrap, leave-one-cycle-out, phase split."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s1_gcr as s

ROOT = Path(__file__).resolve().parents[1]
phi, sn = s.parse_phi(ROOT / "data/s/phi-2026-12-18.txt"), s.parse_silso(ROOT / "data/s/silso-2026-12-18.txt")
mx = s.maxima(sn)
rows = {y: s.row(phi, sn, y, 12, mx) for y in range(1938, 2027)}
rows = {y: r for y, r in rows.items() if r is not None}


def fitp(train, cols):
    x = np.array([[1] + [r[c] for c in cols] for r in train]); yv = np.array([r["obs"] for r in train])
    b, *_ = np.linalg.lstsq(x, yv, rcond=None); res = yv - x @ b
    return b, float(np.sqrt(res @ res / (len(yv) - x.shape[1])))


def pred(train, t, cols):
    if not cols:
        e = [r["obs"] - r["phi1"] for r in train]; return t["phi1"], float(np.sqrt(np.mean(np.square(e))))
    b, sd = fitp(train, cols); return float(np.r_[1, [t[c] for c in cols]] @ b), sd


MODELS = {"P": [], "AR1": ["phi1"], "AR1+R1": ["phi1", "r1"], "M2": ["phi1", "r1", "r0"], "M2+dR": ["phi1", "r1", "r0"]}
hind = []
for y in range(1970, 2026):
    t = rows.get(y); train = [r for yy, r in rows.items() if yy <= y - 2 and r["obs"] is not None]
    if t is None or t["obs"] is None or len(train) < 15:
        continue
    rec = {"year": y, "obs": t["obs"], "pol": t["pol"], "rising": t["r1"] > t["r0"]}
    for m, cols in MODELS.items():
        mu, sd = pred(train, t, cols); rec[m] = (mu, sd, s.crps(mu, sd, t["obs"]))
    hind.append(rec)


def blockboot(d, L=3, n=10000, seed=20261218):
    rng = np.random.default_rng(seed); k = int(np.ceil(len(d) / L)); out = []
    for _ in range(n):
        st = rng.integers(0, len(d) - L + 1, k); out.append(np.concatenate([d[i:i + L] for i in st])[:len(d)].mean())
    return [float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))]


res = {"label": "post hoc, not registered", "n": len(hind)}
for a, b in (("AR1", "P"), ("AR1+R1", "AR1"), ("M2", "AR1"), ("M2", "P")):
    d = np.array([h[a][2] - h[b][2] for h in hind])
    res[f"{a}-{b}"] = dict(mean=float(d.mean()), iid=s.boot(d), block3=blockboot(d), wins=int((d < 0).sum()))
for lab, f in (("rising_SN", lambda h: h["rising"]), ("falling_SN", lambda h: not h["rising"])):
    d = np.array([h["M2"][2] - h["P"][2] for h in hind if f(h)])
    res[f"M2-P_{lab}"] = dict(mean=float(d.mean()), n=len(d), iid=s.boot(d))
cyc = sorted(mx.values())
loco = []
for i in range(len(cyc) - 1):
    lo, hi = cyc[i], cyc[i + 1]
    test = [r for y, r in rows.items() if lo <= y - 0.5 < hi and r["obs"] is not None and y >= 1953]
    train = [r for y, r in rows.items() if not (lo <= y - 0.5 < hi) and r["obs"] is not None]
    if not test:
        continue
    for t in test:
        mu, sd = pred(train, t, MODELS["M2"]); mp, sp = pred(train, t, [])
        loco.append(s.crps(mu, sd, t["obs"]) - s.crps(mp, sp, t["obs"]))
res["M2-P_leave_one_cycle_out"] = dict(mean=float(np.mean(loco)), n=len(loco), wins=int(np.sum(np.array(loco) < 0)), iid=s.boot(np.array(loco)))
full = [r for y, r in rows.items() if y <= 2024 and r["obs"] is not None]
b, sd = fitp(full, ["phi1", "r1", "r0"])
res["M2_coefficients_train_to_2024"] = dict(a=b[0], c_phi1=b[1], b_R1=b[2], d_R0=b[3], sd=sd,
                                           note="phi(Y) = a + c phi(Y-1) + b SN(Y-1) + d SN(Y-2)")
b1, sd1 = fitp(full, ["phi1"])
res["AR1_coefficients_train_to_2024"] = dict(a=b1[0], c_phi1=b1[1], sd=sd1, mean_phi=float(np.mean([r["obs"] for r in full])))
t26 = rows[2026]
res["A1_variants_2026"] = {m: pred(full, t26, c)[:2] for m, c in MODELS.items() if m != "M2+dR"}
tab = {}
for ph in ("rising", "falling"):
    for pl, nm in ((-1, "A<0"), (1, "A>0")):
        d = np.array([h["M2"][2] - h["P"][2] for h in hind if h["rising"] == (ph == "rising") and h["pol"] == pl])
        tab[f"{ph},{nm}"] = dict(mean=float(d.mean()), n=len(d))
res["M2-P_phase_x_polarity"] = tab
yrs = sorted(y for y in rows if rows[y]["obs"] is not None and (y - 1) in rows and rows[y - 1]["obs"] is not None and y >= 1953)
dphi = np.array([rows[y]["obs"] - rows[y - 1]["obs"] for y in yrs])
snann = {y: s.annual(sn, y) for y in range(1935, 2027)}
dsn0 = np.array([snann[y] - snann[y - 1] for y in yrs]); dsn1 = np.array([snann[y - 1] - snann[y - 2] for y in yrs])
def pcor(x, y, z):
    rx = x - np.polyval(np.polyfit(z, x, 1), z); ry = y - np.polyval(np.polyfit(z, y, 1), z)
    return float(np.corrcoef(rx, ry)[0, 1])
res["lag_correlations_annual"] = dict(n=len(yrs), r_dphi_dSN_same_year=float(np.corrcoef(dphi, dsn0)[0, 1]),
                                      r_dphi_dSN_previous_year=float(np.corrcoef(dphi, dsn1)[0, 1]),
                                      r_dSN_autocorr=float(np.corrcoef(dsn0, dsn1)[0, 1]),
                                      partial_r_previous_given_same=pcor(dphi, dsn1, dsn0))
b_ = res["M2_coefficients_train_to_2024"]
res["M2_implied_steady_state"] = dict(phi_star_intercept=b_["a"] / (1 - b_["c_phi1"]), phi_star_per_SN=(b_["b_R1"] + b_["d_R0"]) / (1 - b_["c_phi1"]),
                                      note="phi* = (a + (b+d) SN)/(1-c); compare observed minima")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s2_mission_dose as s2
u17 = s2.parse_table(s2.U17)
rows17 = {y: s.row(u17, sn, y, 12, mx) for y in range(1953, 2027)}
rows17 = {y: r for y, r in rows17.items() if r is not None}
h17 = []
for y in range(1970, 2026):
    t = rows17.get(y); train = [r for yy, r in rows17.items() if yy <= y - 2 and r["obs"] is not None]
    if t is None or t["obs"] is None or len(train) < 15:
        continue
    rec = {}
    for m in ("P", "M1", "M2", "M3"):
        mu, sd = s.predict(train, t, m); rec[m] = (mu - t["obs"], s.crps(mu, sd, t["obs"]))
    h17.append(rec)
d17 = np.array([h["M2"][1] - h["P"][1] for h in h17])
res["robustness_U17_series"] = dict(note="registered models rerun unchanged on Oulu Phi_Table_2017 (the recommended series; post hoc)", n=len(h17),
                                    mean_crps={m: float(np.mean([h[m][1] for h in h17])) for m in ("P", "M1", "M2", "M3")},
                                    M2_minus_P=dict(mean=float(d17.mean()), iid=s.boot(d17), wins=int((d17 < 0).sum()),
                                                    skill_mse=float(1 - np.mean([h["M2"][0] ** 2 for h in h17]) / np.mean([h["P"][0] ** 2 for h in h17]))))
p_map = [-0.000106, 0.796542, 190.558232]
res["dose_illustration_mars_surface_mSv_per_day_U17"] = {f"B00 {p:.0f} -> U17 {np.polyval(p_map, p):.0f}": round((19.8 + 118600 / np.polyval(p_map, p)) * 2.4 / 1000, 3) for p in (847, 995)}
ap = argparse.ArgumentParser(); ap.add_argument("--out", default=str(ROOT / "results" / "S1-posthoc.json")); a = ap.parse_args()
Path(a.out).write_text(json.dumps(res, indent=1, default=float) + "\n", encoding="utf-8")
print(json.dumps(res, indent=1, default=float))
