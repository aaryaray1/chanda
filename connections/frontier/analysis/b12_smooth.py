"""B12 post hoc: smoothness limits for tracked chains (cubic fit residuals and adjacent jumps) and grid-edge flags (not registered)."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import b6_j1023 as b6, b10_rule as b10, b12_census as b12


def rows_for(name, store):
    r = json.loads((b6.t01.RESULTS / f"B12-{name}.json").read_text())["result"]
    if "chain_rows" in r:
        return r["chain_rows"]
    tg = b12.Target(name); tg.configure()
    ws = sorted(b10.load(store, b12.SEARCH, tg.nudots), key=lambda w: w.mid_nominal)
    ch = json.loads((b6.t01.RESULTS / f"B12-supplement-{name}.json").read_text())["chains"]
    assert not r["tracked_not_global"]
    return [[w.peak() for w in ws if w.mid_nominal in set(c)] for c in ch]


def main():
    name, store, lo, hi = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    rows = [q for c in rows_for(name, store) for q in c if lo <= q["mid_nominal"] <= hi]
    print(name, "edge flags", sum(q["edge"] for q in rows), "nudot-edge flags", sum(q["nudot_edge"] for q in rows))
    t = np.array([q["mid"] for q in rows]); n = np.array([q["nu"] for q in rows])
    r = (n - np.polyval(np.polyfit(t - t.mean(), n, 3), t - t.mean())) * 1e6
    d = np.diff(r); k = int(np.argmax(abs(d)))
    print(f"  windows {len(t)} in {lo:.0f}-{hi:.0f}: cubic rms {r.std():.3f} uHz, max |res| {abs(r).max():.3f} at {t[int(np.argmax(abs(r)))]:.0f}, largest adjacent jump {d[k]:+.3f} uHz ({t[k]:.0f}->{t[k+1]:.0f})")


if __name__ == "__main__":
    main()
