#!/usr/bin/env python3
"""R3 post hoc (after the referee): sensitivity of the pooled lag-1 test to the size cut and to the 40-d merge boundary."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r3_alternation as A  # noqa: E402
import t01_glitches as t01  # noqa: E402

A.NPERM = 50_000


def main() -> int:
    rng = np.random.default_rng(20261129)
    cat = t01.parse_jbo((t01.DATA / "gTable.html").read_text(encoding="utf-8", errors="replace"))
    out = {"note": "post hoc, after the R3 referee", "size_cut": {}}
    for thr in (50, 80, 90, 100, 110, 120, 150, 200, 300):
        r = A.pooled(A.sequences(cat, float(thr), 8, True, False), rng)
        out["size_cut"][str(thr)] = {"pooled_rho": r["pooled_rho"], "null_mean": r["null_mean"], "p": r["p_one_sided_negative"], "pulsars": sorted(r["pulsars"])}
        print(f"cut {thr}e-9: pooled {r['pooled_rho']:+.3f} null {r['null_mean']:+.3f} p {r['p_one_sided_negative']:.3f} ({len(r['pulsars'])} pulsars)")
    orig = A.merge
    A.merge = lambda g, gap=40.0: orig(g, gap + 1e-6)  # merge pairs exactly 40.0 d apart too
    r = A.pooled(A.sequences(cat, 100.0, 8, True, False), rng)
    A.merge = orig
    out["merge_le_40"] = {"pooled_rho": r["pooled_rho"], "p": r["p_one_sided_negative"], "J0537": r["pulsars"]["J0537-6910"]}
    print(f"merge <= 40 d: pooled {r['pooled_rho']:+.3f} p {r['p_one_sided_negative']:.3f} J0537 {r['pulsars']['J0537-6910']['lag1_rho']:+.3f} n {r['pulsars']['J0537-6910']['n']}")
    (t01.RESULTS / "R3-posthoc.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
