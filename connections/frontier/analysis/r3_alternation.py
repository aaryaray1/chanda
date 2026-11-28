#!/usr/bin/env python3
"""R3 (registered 024fe0a): pooled lag-1 rank autocorrelation of large-glitch sizes in pulsars other than Vela."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r1_size_state as R  # noqa: E402
import t01_glitches as t01  # noqa: E402

NPERM = 100_000
VELA = "J0835-4510"


def merge(g: list[tuple], gap: float = 40.0) -> list[tuple]:
    out = []
    for t, s in g:
        if out and t - out[-1][0] < gap:
            out[-1] = (out[-1][0], out[-1][1] + s)
        else:
            out.append((t, s))
    return out


def lag1(s: np.ndarray) -> float:
    r = R.rank(s)
    return R.corr(r[:-1], r[1:])


def pooled(seqs: dict, rng) -> dict:
    w = {p: len(s) - 1 for p, s in seqs.items()}
    obs_per = {p: lag1(s) for p, s in seqs.items()}
    obs = sum(w[p] * obs_per[p] for p in seqs) / sum(w.values())
    null = np.zeros(NPERM)
    per_null = {}
    for p, s in seqs.items():
        r = R.rank(s)
        nl = np.array([(lambda q: R.corr(q[:-1], q[1:]))(rng.permutation(r)) for _ in range(NPERM)])
        per_null[p] = nl
        null += w[p] * nl
    null /= sum(w.values())
    per = {p: {"n": len(seqs[p]), "lag1_rho": obs_per[p], "null_mean": float(per_null[p].mean()),
               "p_one_sided_negative": float((np.sum(per_null[p] <= obs_per[p]) + 1) / (NPERM + 1))} for p in seqs}
    return {"pooled_rho": obs, "null_mean": float(null.mean()), "p_one_sided_negative": float((np.sum(null <= obs) + 1) / (NPERM + 1)),
            "pulsars": per}


def sequences(cat: dict, thr: float | None, min_n: int, do_merge: bool, with_vela: bool) -> dict:
    out = {}
    for p, g in cat.items():
        if p == VELA and not with_vela:
            continue
        g = sorted((t, s) for t, s in g if s is not None and (thr is None or s >= thr))
        if do_merge:
            g = merge(g)
        if len(g) >= min_n:
            out[p] = np.array([s for t, s in g], float)
    return out


def main() -> int:
    rng = np.random.default_rng(20261128)
    cat = t01.parse_jbo((t01.DATA / "gTable.html").read_text(encoding="utf-8", errors="replace"))
    runs = {"primary": (100.0, 8, True, False), "with_vela": (100.0, 8, True, True), "no_merge": (100.0, 8, False, False),
            "all_glitches_min10": (None, 10, False, False)}
    res = {}
    for name, (thr, mn, mg, wv) in runs.items():
        res[name] = pooled(sequences(cat, thr, mn, mg, wv), rng)
        r = res[name]
        print(f"{name}: pooled {r['pooled_rho']:+.3f} (null {r['null_mean']:+.3f}) p = {r['p_one_sided_negative']:.4f} | "
              + ", ".join(f"{p} n{v['n']} {v['lag1_rho']:+.2f}" for p, v in r["pulsars"].items()))
    res["verdict_H_R3"] = res["primary"]["p_one_sided_negative"] < 0.05
    (t01.RESULTS / "R3-results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("H_R3 supported:", res["verdict_H_R3"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
