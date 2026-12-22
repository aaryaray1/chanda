import pickle, sys, json
import numpy as np
store, res, ep, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
d = json.load(open(res))
rows = [r for c in d["result"]["chain_rows"] for r in c]
if len(sys.argv) > 5:
    base = sorted((r for r in rows if r["mid"] < float(sys.argv[5])), key=lambda r: r["mid"])[-4:]
    cf = np.polyfit([r["mid"] - base[-1]["mid"] for r in base], [r["nu"] for r in base], 1)
    nu0, t0, nd0 = float(cf[1]), base[-1]["mid"], float(cf[0] / 86400.0)
else:
    pre = max((r for r in rows if r["mid"] < ep), key=lambda r: r["mid"])
    nu0, t0, nd0 = pre["nu"], pre["mid"], pre["nudot_fold"]
win = pickle.loads(open(store, "rb").read())
grid = np.arange(-12e-6, 36e-6 + 1e-15, 0.05e-6)
res_out = []
for r in win:
    side, mn, tc, x, w, ref = r[:6]
    if abs(mn - ep) > 4 * 56:
        continue
    pred = nu0 + nd0 * (tc - t0) * 86400
    ph0 = ((pred - ref) * x + ref * x + 0.5 * nd0 * x ** 2) % 1.0
    z = np.zeros(len(grid))
    for ch in np.array_split(np.arange(len(grid)), 12):
        a = 2 * np.pi * (ph0[None, :] + grid[ch, None] * x[None, :])
        for m in (1, 2):
            z[ch] += (w * np.cos(m * a)).sum(1) ** 2 + (w * np.sin(m * a)).sum(1) ** 2
    z *= 2.0 / np.sum(w ** 2)
    i = int(np.argmax(z))
    j0 = np.abs(grid) <= 1.0e-6
    rec = dict(mid=round(tc, 1), side=side, peak_uHz=round(grid[i] * 1e6, 2), zpk=round(float(z[i]), 1), z_at_old=round(float(z[j0].max()), 1))
    res_out.append(rec); print(json.dumps(rec), flush=True)
json.dump(res_out, open(out, "w"))
