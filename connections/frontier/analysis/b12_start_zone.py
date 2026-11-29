"""B12 post hoc: start-zone check. The first windows against the back-extrapolated linear track of the first chain (J1907+0602: also a -31 uHz band; J1813-1246: two-window stacked offset spectrum). Usage: python3 -I b12_start_zone.py <target> <pkl>"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import b6_j1023 as b6, b10_rule as b10, b12_census as b12
name = sys.argv[1]
tg = b12.Target(name); tg.configure()
ws = sorted(b10.load(sys.argv[2], b12.SEARCH, tg.nudots), key=lambda w: w.mid_nominal)
rows = json.loads((b6.t01.RESULTS / f"B12-{name}.json").read_text())["result"]["chain_rows"][0]
base = [r for r in rows if 58790 <= r["mid_nominal"] <= 59300] if name == "J1907+0602" else [r for r in rows if r["mid_nominal"] <= 59300]
t = np.array([r["mid"] for r in base]); n = np.array([r["nu"] for r in base]); c = np.polyfit(t - 59000, n, 1)
print("base rms %.3f uHz" % ((n - np.polyval(c, t - 59000)).std() * 1e6))
for w in ws[:5]:
    p = np.polyval(c, w.tc - 59000)
    g = w.peak(); a = w.peak(p - 3e-6, p + 3e-6); b = w.peak(p - 34e-6, p - 28e-6)
    print(w.mid_nominal, "global H %.1f off %+.2f | track H %.1f off %+.2f | -31 band H %.1f off %+.2f" % (g["H"], (g["nu"] - p) * 1e6, a["H"], (a["nu"] - p) * 1e6, b["H"], (b["nu"] - p) * 1e6))
offs = np.arange(-200e-6, 200e-6 + 1e-12, 1e-7); s = np.zeros_like(offs)
for w in ws:
    if w.mid_nominal < 58740:
        p = np.polyval(c, w.tc - 59000); zm = w.z2.max(axis=0); i = np.clip(np.round((p + offs - w.nus[0]) / 1e-7).astype(int), 0, len(w.nus) - 1); s += zm[i]
k = int(np.argmax(s)); print("stack of windows before 58740: peak off %+.1f uHz S %.1f, S(0) %.1f, median %.1f, max beyond 5 uHz of peak %.1f" % (offs[k] * 1e6, s[k], s[np.argmin(abs(offs))], np.median(s), s[abs(offs - offs[k]) > 5e-6].max()))
