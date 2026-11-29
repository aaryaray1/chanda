"""B12 post hoc: J1907+0602 end zone split into 14-d pieces at the old and the +26.4 uHz frequency (not registered)."""
import sys, json
from pathlib import Path
sys.path.insert(0, "/home/abyss/chanda/connections/frontier/analysis")
import numpy as np
import b6_j1023 as b6, b8_after2019 as b8, b10_rule as b10, b12_census as b12
tg = b12.Target("J1907+0602"); tg.configure()
S = Path(sys.argv[1])
ph = b6.photons([S / "q3"])
sel = ph["theta"] < 2.0; t, w = ph["t"][sel], ph["w"][sel]
rows = json.loads((b6.t01.RESULTS / "B12-J1907+0602.json").read_text())["result"]["chain_rows"][-1]
def z(W, nu):
    i = int(round((nu - W.nus[0]) / b8.COARSE)); return float(W.z2[:, max(0, i - 2):i + 3].max())
for a in np.arange(61204, 61372, 14):
    b = min(a + 14, 61372.0)
    m = (t >= a) & (t < b)
    W = b8.Win(t[m], w[m], "post", (a + b) / 2, tg.nudots)
    p = b10.pred(rows, W.tc)
    print(int(a), int(b), "n", int(m.sum()), "Z2 old %.1f  new(+26.4) %.1f  ctrl(-26.4) %.1f" % (z(W, p), z(W, p + 26.4e-6), z(W, p - 26.4e-6)))
