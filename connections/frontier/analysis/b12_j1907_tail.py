"""B12 post hoc: J1907+0602 end-zone windows on and off the registered grid (61176-61372), at the extrapolation and at +26.5 uHz (not registered). Usage: python3 -I b12_j1907_tail.py <J1907 query folder containing q3>"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import b6_j1023 as b6, b8_after2019 as b8, b10_rule as b10, b12_census as b12
tg = b12.Target("J1907+0602"); tg.configure()
S = Path(sys.argv[1])
ph = b6.photons([S / "q3"])
sel = ph["theta"] < 2.0; t, w = ph["t"][sel], ph["w"][sel]
print("last photon", t.max())
rows = json.loads((b6.t01.RESULTS / "B12-J1907+0602.json").read_text())["result"]["chain_rows"][-1]
for a, b in ((61176, 61232), (61232, 61288), (61288, 61344), (61344, 61372), (61316, 61372), (61300, 61372)):
    m = (t >= a) & (t < b)
    W = b8.Win(t[m], w[m], "post", (a + b) / 2, tg.nudots)
    p = b10.pred(rows, W.tc)
    g = W.peak(); e = W.peak(p - 3e-6, p + 3e-6); o = W.peak(p + 23.5e-6, p + 29.5e-6)
    print(a, b, "n", m.sum(), "global H %.1f off %+.2f uHz" % (g["H"], (g["nu"] - p) * 1e6), "| extrap H %.1f" % e["H"], "| +26.5 band H %.1f off %+.2f" % (o["H"], (o["nu"] - p) * 1e6))
