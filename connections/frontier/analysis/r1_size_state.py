#!/usr/bin/env python3
"""R1 (registered 298acfb): does Vela's recovery state at a glitch, r = t_obs/t_th, predict that glitch's size? Raw and partial Spearman tests."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import g2_two_populations as g2  # noqa: E402
import t01_glitches as t01  # noqa: E402

NPERM = 100_000
DOUBLET = 835.0 + 199.0


def rank(x: np.ndarray) -> np.ndarray:
    o = np.argsort(x, kind="mergesort")
    r = np.empty(len(x))
    r[o] = np.arange(1, len(x) + 1)
    for v in np.unique(x):
        m = x == v
        r[m] = r[m].mean()
    return r


def corr(a: np.ndarray, b: np.ndarray) -> float:
    a, b = a - a.mean(), b - b.mean()
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def spearman_perm(x: np.ndarray, y: np.ndarray, rng) -> tuple[float, float]:
    rx, ry = rank(x), rank(y)
    rho = corr(rx, ry)
    null = np.array([corr(rx, rng.permutation(ry)) for _ in range(NPERM)])
    return rho, float((np.sum(null >= rho) + 1) / (NPERM + 1))


def partial_fl(y: np.ndarray, x: np.ndarray, z: list[np.ndarray], rng) -> tuple[float, float]:
    ry, rx = rank(y), rank(x)
    Z = np.column_stack([np.ones(len(y))] + [rank(c) for c in z])
    res = lambda v: v - Z @ np.linalg.lstsq(Z, v, rcond=None)[0]
    ex, ey = res(rx), res(ry)
    obs = corr(ex, ey)
    fit = ry - ey
    null = np.array([corr(ex, res(fit + rng.permutation(ey))) for _ in range(NPERM)])
    return obs, float((np.sum(null >= obs) + 1) / (NPERM + 1))


def build(variant: str = "primary") -> list[dict]:
    cat = t01.parse_jbo((t01.DATA / "gTable.html").read_text(encoding="utf-8", errors="replace"))["J0835-4510"]
    pairs = [p for p in json.loads((t01.HERE.parent / "data" / "v1" / "pairs.json").read_text(encoding="utf-8"))["pairs"] if p["pulsar"] == "J0835-4510"]
    out = []
    for p in pairs:
        e = p["epoch_mjd"]
        t_th = p["t_th"]
        if variant == "earliest" and "earliest" in p:
            t_th = p["earliest"]["t_th"]
        if variant == "akbal":
            if not (p["source"].startswith("arXiv:1612.03805") or "1612.03805" in json.dumps(p.get("earliest", {}))):
                continue
            if p["glitch"] == "2010":
                t_th = p["earliest"]["t_th"]
        s_start = DOUBLET if p["glitch"] == "1994" else next(s for t, s in cat if abs(t - e) < 2)
        t_end, s_end = next((t, s) for t, s in cat if t > e + 2 and s >= g2.THRESHOLD)
        if variant == "doublet_end" and p["glitch"] == "1991":
            s_end = DOUBLET
        out.append({"glitch": p["glitch"], "epoch": e, "t_obs": p["t_obs"], "t_th": t_th, "r": p["t_obs"] / t_th, "s_start": s_start, "s_end": s_end, "t_end": t_end})
    return out


def run(rows: list[dict], rng) -> dict:
    r, se, ss, to = (np.array([x[k] for x in rows], float) for k in ("r", "s_end", "s_start", "t_obs"))
    rho1, p1 = spearman_perm(r, se, rng)
    rho2, p2 = partial_fl(se, r, [to, ss], rng)
    return {"n": len(rows), "H_R1": {"rho": rho1, "p": p1}, "H_R2": {"partial_rho": rho2, "p": p2},
            "context": {"rho_tobs_send": corr(rank(to), rank(se)), "rho_sstart_send": corr(rank(ss), rank(se)), "rho_r_sstart": corr(rank(r), rank(ss))}}


def main() -> int:
    rng = np.random.default_rng(20261128)
    rows = build()
    assert len(rows) == 19, len(rows)  # the registration said 20; pairs.json holds 19 Vela intervals
    for x in rows:
        assert abs(x["t_end"] - x["epoch"] - x["t_obs"]) < 40.0, x  # the ending glitch closes t_obs (Akbal et al.'s 1981 and 1991 epochs differ from the catalogue by ~31 d)
    res = {"rows": rows, "primary": run(rows, rng)}
    for v in ("earliest", "akbal", "doublet_end"):
        res[v] = run(build(v), rng)
    v1 = res["primary"]
    res["verdict"] = {"H_R1": v1["H_R1"]["rho"] > 0 and v1["H_R1"]["p"] < 0.05, "H_R2": v1["H_R2"]["partial_rho"] > 0 and v1["H_R2"]["p"] < 0.05}
    (t01.RESULTS / "R1-results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for x in rows:
        print(f"{x['glitch']}: t_obs {x['t_obs']:.0f} t_th {x['t_th']:.0f} r {x['r']:.2f} s_start {x['s_start']:.0f} s_end {x['s_end']:.0f} (end MJD {x['t_end']:.1f})")
    for k in ("primary", "earliest", "akbal", "doublet_end"):
        print(k, json.dumps({kk: (round(vv, 4) if isinstance(vv, float) else {a: round(b, 4) for a, b in vv.items()} if isinstance(vv, dict) else vv) for kk, vv in res[k].items()}))
    print("verdict", res["verdict"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
