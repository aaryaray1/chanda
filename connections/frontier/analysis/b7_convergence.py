"""B7: does J1023-5746's linear-recovery t0 grow with the post-glitch fit window? Registered in prereg/B7-j1023-recovery-convergence.md."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402

PRIMARY = ["I1", "I2", "I3", "I5"]
VELA_DRIFT, VELA_N = 5, 5  # B2: drift in 5 of 5 Vela intervals
GU22 = {"I1": 1110, "I2": 620, "I3": 1102, "I4": 484, "I5": 548}  # in-sample t_th, Table 2 (I5 from their single 58202 epoch)
OUT = b6.t01.RESULTS / "B7-results.json"


def load(lab: str, name: str = "") -> list[dict]:
    return json.loads((b6.NUCACHE / f"nu_{lab}{name}.json").read_text(encoding="utf-8"))


def curve(rows: list[dict], lab: str, hmin: float = b6.HMIN) -> dict:
    g, nxt, _ = b6.INTERVALS[lab]
    last = max(r["mid_nominal"] - g for r in rows if r["side"] == "post")
    grid = list(range(300, int(last) + 1, 100))
    out = {}
    for d in grid + ["last"]:
        hi = last if d == "last" else float(d)
        f = b6.t0(rows, lab, 60.0, hi, hmin=hmin, min_post=4)
        out[str(d)] = f
    return out


def end_state(rows: list[dict], lab: str, fit: dict, hmin: float = b6.HMIN) -> dict:
    g, nxt, _ = b6.INTERVALS[lab]
    w = [r for r in rows if r["side"] == "post" and r["H"] >= hmin and r["mid_nominal"] - g >= (nxt - g) - 150.0]  # fixed 2026-11-29: mid_nominal is an MJD (bug found by the referee after the freeze)
    if len(w) < 2 or fit.get("nudot_pre") is None:
        return {"n": len(w), "share": None}
    tt = np.array([(r["mid"] - g) * 86400.0 for r in w]); nn = np.array([r["nu"] for r in w])
    if len(w) == 2:
        slope, err = float((nn[1] - nn[0]) / (tt[1] - tt[0])), None
    else:
        c, cov = np.polyfit(tt, nn - nn.mean(), 1, cov=True)
        slope, err = float(c[0]), float(math.sqrt(cov[0, 0]))
    step = abs(fit["nudot_post"] - fit["nudot_pre"])  # share < 0: recovery incomplete (B2, B4 convention)
    return {"n": len(w), "nudot_end": slope, "nudot_end_err": err, "share": (slope - fit["nudot_pre"]) / step,
            "share_err": (err / abs(step)) if err is not None else None}


def run(name: str = "", hmin: float = b6.HMIN) -> dict:
    res = {}
    for lab in b6.INTERVALS:
        rows = load(lab, name)
        c = curve(rows, lab, hmin)
        t_obs = b6.INTERVALS[lab][1] - b6.INTERVALS[lab][0]
        a, z, f4 = c["300"].get("t0"), c["last"].get("t0"), c.get("400", {}).get("t0")
        e_last = abs(math.log(z / t_obs)) if z else None
        e_400 = abs(math.log(f4 / t_obs)) if f4 else None
        res[lab] = {"t_obs": t_obs, "t0_curve": {k: v.get("t0") for k, v in c.items()}, "fits": c,
                    "drift": bool(a and z and z > a), "e_last": e_last, "e_400": e_400,
                    "closer_at_end": bool(e_last is not None and e_400 is not None and e_last < e_400),
                    "gu22_tth": GU22[lab], "end_state": end_state(rows, lab, c["last"], hmin)}
    k = sum(res[l]["drift"] for l in PRIMARY)
    closer = sum(res[l]["closer_at_end"] for l in PRIMARY)
    el = [res[l]["e_last"] for l in PRIMARY if res[l]["e_last"] is not None]
    med = float(np.median(el)) if el else None
    n, kk = VELA_N + len(PRIMARY), VELA_DRIFT + k
    return {"intervals": res, "drift": k, "H_B7a": "supported" if k == 4 else ("refuted" if k <= 1 else "inconclusive"),
            "combined": {"drift": kk, "of": n, "p_one_sided": sum(math.comb(n, j) for j in range(kk, n + 1)) / 2 ** n},
            "closer_at_end": closer, "median_e_last": med,
            "H_B7b": "supported" if closer >= 3 and med is not None and med <= 0.10 else "not supported"}


def main() -> int:
    res = {"primary": run(), "sensitivity": {"H35": run(hmin=35.0), "r15": run("_r15")}}
    OUT.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    p = res["primary"]
    for lab, x in p["intervals"].items():
        print(lab, "t_obs", round(x["t_obs"], 1), "t0(D)", {k: (round(v) if v else None) for k, v in x["t0_curve"].items()}, "| drift", x["drift"],
              "| e_400", x["e_400"] and round(x["e_400"], 3), "e_last", x["e_last"] and round(x["e_last"], 3), "| GU22", x["gu22_tth"],
              "| end share", x["end_state"].get("share") and round(x["end_state"]["share"], 2), "+-", x["end_state"].get("share_err") and round(x["end_state"]["share_err"], 2))
    print("H_B7a", p["H_B7a"], p["drift"], "of 4 | combined", p["combined"], "| H_B7b", p["H_B7b"], "closer", p["closer_at_end"], "median e_last", p["median_e_last"])
    for k, v in res["sensitivity"].items():
        print("  sens", k, "drift", v["drift"], v["H_B7a"], "| closer", v["closer_at_end"], "median e_last", v["median_e_last"], v["H_B7b"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
