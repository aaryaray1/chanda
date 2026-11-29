"""B12 post hoc: control offsets of the last windows (>= 61150) from a linear fit to 60700-61150 global peaks; valid only for pulsars whose global peaks are tracked (J1809-2332). Usage: python3 -I b12_end_control.py <pkl folder> J1809-2332"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import b10_rule as b10, b12_census as b12
for name in sys.argv[2:]:
    tg = b12.Target(name); tg.configure()
    ws = sorted(b10.load(f"{sys.argv[1]}/{name}.pkl", b12.SEARCH, tg.nudots), key=lambda w: w.mid_nominal)
    base = [w for w in ws if 60700 <= w.mid_nominal <= 61150]
    pk = [w.peak() for w in base]
    pk = [p for p in pk if p["H"] >= 30]
    t = np.array([p["mid"] for p in pk]); n = np.array([p["nu"] for p in pk])
    c = np.polyfit(t - 61000, n, 1)
    res = (n - np.polyval(c, t - 61000)) * 1e6
    print(name, "baseline windows", len(pk), "rms %.3f uHz" % res.std())
    for w in ws:
        if w.mid_nominal >= 61150:
            p0 = np.polyval(c, w.tc - 61000)
            e = w.peak(p0 - 5e-6, p0 + 5e-6); g = w.peak()
            print("  ", w.mid_nominal, "band H %.1f off %+.3f uHz (dnu/nu %+.1e)" % (e["H"], (e["nu"] - p0) * 1e6, (e["nu"] - p0) / p0), "| global H %.1f off %+.2f" % (g["H"], (g["nu"] - p0) * 1e6))
