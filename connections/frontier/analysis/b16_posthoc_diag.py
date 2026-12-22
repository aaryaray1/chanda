#!/usr/bin/env python3
"""B16 post hoc: why an event fails to phase-connect. Per-side fit quality, joint residuals, and a fit with an exponential recovery term."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b16_coherent as c  # noqa: E402

target, store, k = sys.argv[1], Path(sys.argv[2]), int(sys.argv[3])
d = json.loads((c.RES / f"B15-{target}.json").read_text())
rows = [r for ch in d["result"]["chain_rows"] for r in ch]
t, w = c.load(store)
lo, hi, likely = c.EVENTS[target][k]
others = [(o[0], o[1]) for j, o in enumerate(c.EVENTS[target]) if j != k]
seg = c.SEG.get(target, 7.0)
cap = {}
orig = c.joint
def spy(tg, pre, post, mpre, mpost):
    cap["pre"], cap["post"], cap["mpre"], cap["mpost"] = pre, post, mpre, mpost
    return orig(tg, pre, post, mpre, mpost)
c.joint = spy
r = c.run_event(t, w, rows, lo, hi, likely, others, seg)
pre, post, mpre, mpost = cap["pre"], cap["post"], cap["mpre"], cap["mpost"]
tg = r["tg"]
def side_chi(s, T):
    m = c.poly(s["c"], s["t"], T)
    z = (s["y"] - m) / s["s"]
    return float(z @ z) / max(len(z) - len(s["c"]), 1), z
cp, zp = side_chi(pre, mpre["T"]); cq, zq = side_chi(post, mpost["T"])
print("side red chi2: pre", round(cp, 2), "post", round(cq, 2), "orders", len(pre["c"]) - 1, len(post["c"]) - 1)
p, N, chi2, dof, cov = c.joint(tg, pre, post, mpre, mpost)
T = mpre["T"]
tt = np.concatenate([pre["t"], post["t"]]); y = np.concatenate([pre["y"], post["y"] + c.mphase(mpost, post["t"]) - c.mphase(mpre, post["t"])])
s = np.concatenate([pre["s"], post["s"]])
x = (tt - T) / 100.0; u = np.where(tt > tg, tt - tg, 0.0); st = (tt > tg).astype(float)
y2 = y - N * st
base = [np.ones_like(x), x, x ** 2, x ** 3, u, u ** 2]
A = np.vstack(base).T
res = (y2 - A @ p) / s
print("joint red chi2", round(chi2 / dof, 2), "N", N)
for a0 in range(0, len(tt), 4):
    print("   t %.1f  resid(cyc) %s" % (tt[a0], " ".join("%+.3f" % (res[i] * s[i]) for i in range(a0, min(a0 + 4, len(tt))))))
best = None
for tau in [5, 10, 20, 30, 50, 80, 120, 200]:
    A2 = np.vstack(base + [np.where(tt > tg, tau * (1 - np.exp(-u / tau)), 0.0)]).T
    q = np.linalg.lstsq(A2 / s[:, None], y2 / s, rcond=None)[0]
    rr = (y2 - A2 @ q) / s
    c2 = float(rr @ rr) / (len(tt) - 7)
    print("  with exp recovery tau %4d d: red chi2 %.2f  dnu_d %.3f uHz  dnu_perm %.3f uHz" % (tau, c2, q[6] / c.DAY * 1e6, q[4] / c.DAY * 1e6))
    if best is None or c2 < best[0]:
        best = (c2, tau, q[6] / c.DAY, q[4] / c.DAY)
print("best", best)
if len(sys.argv) > 4 and sys.argv[4] == "drop":
    bad = np.abs(res * s) > 0.25
    print("dropping", int(bad.sum()), "TOA(s) at", [round(x, 1) for x in tt[bad]])
    npre = len(pre["t"])
    keep_pre, keep_post = ~bad[:npre], ~bad[npre:]
    pre2 = {**pre, "t": pre["t"][keep_pre], "y": pre["y"][keep_pre], "s": pre["s"][keep_pre]}
    post2 = {**post, "t": post["t"][keep_post], "y": post["y"][keep_post], "s": post["s"][keep_post]}
    g0, g1 = r["gap"]
    grid = np.arange(g0, g1 + 1e-9, 0.01)
    qg = (t >= g0) & (t < g1)
    sc = []
    for g in grid:
        p, N, chi2, dof, cov = orig(g, pre2, post2, mpre, mpost)
        ph = c.model_phase(t[qg], g, p, N, mpre) % 1.0
        sc.append(-0.5 * chi2 + float(np.log(w[qg] * c.prof(pre["tmpl"], ph) + 1.0 - w[qg]).sum()))
    sc = np.array(sc); i = int(np.argmax(sc)); ok = grid[sc >= sc[i] - 2]
    p, N, chi2, dof, cov = orig(grid[i], pre2, post2, mpre, mpost)
    print("after drop: tg %.2f range [%.2f, %.2f] red chi2 %.2f dnu %.3f uHz n %d %d" % (grid[i], ok.min(), ok.max(), chi2 / dof, p[4] / c.DAY * 1e6, len(pre2["t"]), len(post2["t"])))
