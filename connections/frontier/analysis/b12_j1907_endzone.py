"""B12 post hoc: J1907+0602 split into 14-d pieces; coarse Z2 on a linear track (fit to tracked windows) and at track + offset (not registered)."""
import sys, json, argparse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import b6_j1023 as b6, b8_after2019 as b8, b12_census as b12

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--query", required=True, nargs="+")
ap.add_argument("--fit", nargs=2, type=float, required=True)
ap.add_argument("--pieces", nargs=2, type=float, required=True)
ap.add_argument("--offset", type=float, required=True, help="uHz")
a = ap.parse_args()
tg = b12.Target("J1907+0602"); tg.configure()
ph = b6.photons([Path(q) for q in a.query])
sel = ph["theta"] < 2.0; t, w = ph["t"][sel], ph["w"][sel]
rows = [r for c in json.loads((b6.t01.RESULTS / "B12-J1907+0602.json").read_text())["result"]["chain_rows"] for r in c if a.fit[0] <= r["mid_nominal"] <= a.fit[1]]
c = np.polyfit(np.array([r["mid"] for r in rows]) - 60000, np.array([r["nu"] for r in rows]), 1)
def z(W, nu):
    i = int(round((nu - W.nus[0]) / b8.COARSE)); return float(W.z2[:, max(0, i - 2):i + 3].max())
off = a.offset * 1e-6
for lo in np.arange(a.pieces[0], a.pieces[1], 14):
    hi = min(lo + 14, a.pieces[1]); m = (t >= lo) & (t < hi)
    W = b8.Win(t[m], w[m], "post", (lo + hi) / 2, tg.nudots); p = np.polyval(c, W.tc - 60000)
    print(int(lo), int(hi), "n", int(m.sum()), "Z2 track %.1f  track%+.1f %.1f  control%+.1f %.1f" % (z(W, p), a.offset, z(W, p + off), -a.offset, z(W, p - off)))
