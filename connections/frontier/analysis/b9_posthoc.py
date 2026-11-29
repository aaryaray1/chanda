"""B9 post hoc: the band-edge fix (guided peaks must lie inside the band, away from its edges), rescored on the stored CTA 1 windows."""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b8_after2019 as b8  # noqa: E402
import b9_census as b9  # noqa: E402

EDGE = 3e-7


def main() -> int:
    b9.configure()
    orig_peak = b8.Win.peak
    def peak_inside(self, lo=-np.inf, hi=np.inf):
        r = orig_peak(self, lo, hi)
        if r is None or not (np.isfinite(lo) and np.isfinite(hi)):
            return r
        return r if (lo + EDGE <= r["nu"] <= hi - EDGE) else None
    wins = []
    for side, mn, tc, x, ww, ref, z2 in pickle.loads(Path(sys.argv[1]).read_bytes()):
        o = b8.Win.__new__(b8.Win)
        o.side, o.mid_nominal, o.tc, o.x, o.w, o.ref, o.z2, o.nudots = side, mn, tc, x, ww, ref, z2, b9.NUDOTS
        o.steps = np.arange(-int(round(b9.SEARCH / b8.COARSE)), int(round(b9.SEARCH / b8.COARSE)) + 1)
        o.nus = o.ref + o.steps * b8.COARSE
        wins.append(o)
    b8.Win.peak = peak_inside
    chains, gl, glob = b9.segment(wins)
    b8.Win.peak = orig_peak
    tr = [r for c in chains for r in c]
    gmap = {round(g["mid_nominal"]): g for g in glob}
    diff = [round(r["mid_nominal"]) for r in tr if abs(gmap[round(r["mid_nominal"])]["nu"] - r["nu"]) > 5e-8]
    out = {"edge_guard_hz": EDGE, "glitches": gl, "chains": [[round(r["mid_nominal"] - b9.T0) for r in c] for c in chains], "tracked_not_global": diff,
           "n_tracked": len(tr)}
    (b8.b6.t01.RESULTS / "B9-posthoc.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "chains"}, default=float))
    print("chain lengths", [len(c) for c in out["chains"]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
