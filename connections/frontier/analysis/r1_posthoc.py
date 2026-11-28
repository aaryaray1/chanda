#!/usr/bin/env python3
"""R1 post hoc (after the referee): size alternation with and without the 1994 doublet merged, power, fragility of the raw rho, backward correlation."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import g2_two_populations as g2  # noqa: E402
import r1_size_state as R  # noqa: E402
import t01_glitches as t01  # noqa: E402

N = 100_000


def lag1(s: np.ndarray, rng) -> tuple[float, float]:
    r = R.rank(s)
    obs = R.corr(r[:-1], r[1:])
    null = np.array([R.corr(p[:-1], p[1:]) for p in (rng.permutation(r) for _ in range(N))])
    return obs, float((np.sum(np.abs(null - null.mean()) >= abs(obs - null.mean())) + 1) / (N + 1))


def two_sided(x: np.ndarray, y: np.ndarray, rng) -> tuple[float, float]:
    rx, ry = R.rank(x), R.rank(y)
    obs = R.corr(rx, ry)
    null = np.array([R.corr(rx, rng.permutation(ry)) for _ in range(N)])
    return obs, float((np.sum(np.abs(null) >= abs(obs)) + 1) / (N + 1))


def main() -> int:
    rng = np.random.default_rng(20261128)
    rows = R.build()
    v = lambda k, rr=rows: np.array([x[k] for x in rr], float)
    cat = [(t, s) for t, s in t01.parse_jbo((t01.DATA / "gTable.html").read_text(encoding="utf-8", errors="replace"))["J0835-4510"] if s >= g2.THRESHOLD]
    seq21 = np.array([s for t, s in cat])
    merged = []
    for t, s in cat:
        if merged and t - merged[-1][0] < 40.0:
            merged[-1] = (merged[-1][0], merged[-1][1] + s)
        else:
            merged.append((t, s))
    seq20 = np.array([s for t, s in merged])
    out = {"note": "post hoc, after the R1 referee",
           "pairs_rho_sstart_send": two_sided(v("s_start"), v("s_end"), rng),
           "lag1_merged_20": lag1(seq20, rng), "lag1_separate_21": lag1(seq21, rng),
           "lag1_merged_after_50000": lag1(np.array([s for t, s in merged if t > 50000]), rng),
           "rho_tobs_send_two_sided": two_sided(v("t_obs"), v("s_end"), rng)}
    swaps = {"2010 -> 1281": {"2010": 1281.0}, "2019 -> 769": {"2019": 769.0}, "both": {"2010": 1281.0, "2019": 769.0}}
    frag = {}
    for name, sw in swaps.items():
        rr = [dict(x, r=x["t_obs"] / sw.get(x["glitch"], x["t_th"])) for x in rows]
        frag[name] = R.corr(R.rank(v("r", rr)), R.rank(v("s_end", rr)))
    frag["leave_one_out_range"] = [min(l := [R.corr(R.rank(np.delete(v("r"), j)), R.rank(np.delete(v("s_end"), j))) for j in range(len(rows))]), max(l)]
    rc = [dict(x, r=(x["t_end"] - x["epoch"]) / x["t_th"], t_obs=x["t_end"] - x["epoch"]) for x in rows]
    frag["catalogue_t_obs_raw_rho"] = R.corr(R.rank(v("r", rc)), R.rank(v("s_end", rc)))
    out["fragility_raw_rho"] = frag
    Z = np.column_stack([np.ones(len(rows)), R.rank(v("t_obs")), R.rank(v("s_start"))])
    rr_ = R.rank(v("r"))
    e = rr_ - Z @ np.linalg.lstsq(Z, rr_, rcond=None)[0]
    out["R2_rank_r_on_covariates"] = float(1 - (e @ e) / ((rr_ - rr_.mean()) @ (rr_ - rr_.mean())))
    pw = {}
    for n in (19, 20):
        crit = np.quantile([R.corr(R.rank(rng.normal(size=n)), R.rank(rng.normal(size=n))) for _ in range(20000)], 0.95)
        hits = 0
        for _ in range(20000):
            x = rng.normal(size=n)
            y = 0.416 * x + np.sqrt(1 - 0.416 ** 2) * rng.normal(size=n)  # Spearman about 0.4
            hits += R.corr(R.rank(x), R.rank(y)) > crit
        pw[str(n)] = hits / 20000
    out["power_spearman_0.4_one_sided_0.05"] = pw
    (t01.RESULTS / "R1-posthoc.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
