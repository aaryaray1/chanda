"""B6/B7 amendment A2: the A1 pipeline with a wide nudot fold grid. See prereg/B6-blind-j1023-recovery.md, amendment A2."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b7_convergence as b7  # noqa: E402

KS = range(-10, 41)
NUDOTS_A2 = tuple(b6.F1 - k * 5e-14 for k in KS)
CACHE = b6.NUCACHE / "a2"
OUT6, OUT7 = b6.t01.RESULTS / "B6-results-A2.json", b6.t01.RESULTS / "B7-results-A2.json"
B7_PRIMARY = ["I2", "I3", "I5"]


def load(lab: str, name: str = "") -> list[dict]:
    return json.loads((CACHE / f"nu_{lab}{name}.json").read_text(encoding="utf-8"))


def have(lab: str, name: str = "") -> bool:
    return (CACHE / f"nu_{lab}{name}.json").exists()


def score6(name: str = "") -> dict:
    fits = {lab: b6.t0(load(lab, name), lab) for lab in b6.INTERVALS if have(lab, name)}
    res = {"fits": fits, **b6.score(fits)}
    if res["n_scored"] < 3:
        res["H_B6"] = "not testable"
    return res


def score7(name: str = "", hmin: float = b6.HMIN) -> dict:
    iv = {}
    for lab in b6.INTERVALS:
        if not have(lab, name):
            continue
        rows = load(lab, name)
        c = b7.curve(rows, lab, hmin)
        t_obs = b6.INTERVALS[lab][1] - b6.INTERVALS[lab][0]
        a, z, f4 = c["300"].get("t0"), c["last"].get("t0"), c.get("400", {}).get("t0")
        iv[lab] = {"t_obs": t_obs, "t0_curve": {k: v.get("t0") for k, v in c.items()}, "fits": c, "defined": bool(a and z),
                   "drift": bool(a and z and z > a), "e_last": abs(math.log(z / t_obs)) if z else None, "e_400": abs(math.log(f4 / t_obs)) if f4 else None,
                   "gu22_tth": b7.GU22[lab], "end_state": b7.end_state(rows, lab, c["last"], hmin)}
        iv[lab]["closer_at_end"] = bool(iv[lab]["e_last"] is not None and iv[lab]["e_400"] is not None and iv[lab]["e_last"] < iv[lab]["e_400"])
    prim = [iv[l] for l in B7_PRIMARY if l in iv]
    k = sum(x["drift"] for x in prim)
    undefined = sum(not x["defined"] for x in prim) + (len(B7_PRIMARY) - len(prim))
    a = "not testable" if undefined > 1 else ("supported" if k == 3 else ("refuted" if k <= 1 else "inconclusive"))
    n, kk = b7.VELA_N + len(B7_PRIMARY), b7.VELA_DRIFT + k
    el = [x["e_last"] for x in prim if x["e_last"] is not None]
    med = float(np.median(el)) if el else None
    closer = sum(x["closer_at_end"] for x in prim)
    sec = [iv[l] for l in ("I1", "I4") if l in iv]
    return {"intervals": iv, "drift": k, "undefined": undefined, "H_B7a": a,
            "combined": {"drift": kk, "of": n, "p_one_sided": sum(math.comb(n, j) for j in range(kk, n + 1)) / 2 ** n},
            "closer_at_end": closer, "median_e_last": med, "H_B7b": "supported" if closer >= 2 and med is not None and med <= 0.10 else "not supported",
            "secondary_with_I1": {"drift": k + sum(iv[l]["drift"] for l in ("I1",) if l in iv), "of": len(prim) + int("I1" in iv)},
            "secondary_I4_drift": iv["I4"]["drift"] if "I4" in iv else None}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=["measure", "score"])
    ap.add_argument("--query", nargs="*")
    ap.add_argument("--labels", nargs="*", default=list(b6.INTERVALS))
    ap.add_argument("--radius", type=float, default=2.0)
    a = ap.parse_args()
    CACHE.mkdir(parents=True, exist_ok=True)
    if a.cmd == "measure":
        ph = b6.photons([Path(q) for q in a.query])
        name = "" if a.radius == 2.0 else f"_r{str(a.radius).replace('.', '')}"
        for lab in a.labels:
            rows = b6.measure(ph, lab, radius=a.radius, nudots=NUDOTS_A2)
            for r in rows:
                r["nudot_edge"] = bool(r["nudot_fold"] in (NUDOTS_A2[0], NUDOTS_A2[-1]))
            (CACHE / f"nu_{lab}{name}.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
            post = [r["H"] for r in rows if r["side"] == "post"]
            print(lab, name or "primary", len(rows), "windows | post H median", round(float(np.median(post)), 1), "min", round(min(post), 1),
                  "| detected", sum(r["H"] >= b6.HMIN for r in rows), "| nu edge", sum(r["edge"] for r in rows), "| nudot edge", sum(r["nudot_edge"] for r in rows), flush=True)
        return 0
    r6 = {"design": "amendment A2: A1 with nudot = F1 - k*5e-14, k = -10..40", **score6()}
    no4 = {k: v for k, v in r6["intervals"].items() if k != "I4"}
    em = [x["e_m"] for x in no4.values() if x["e_m"] is not None]
    r6["without_I4"] = {"wins": sum(x["win"] for x in no4.values()), "of": len(no4), "early": sum(x["early"] for x in no4.values()), "median_e_m": float(np.median(em)) if em else None}
    r6["sensitivity"] = {"fit_60_350": b6.score({l: b6.t0(load(l), l, 60, 350) for l in b6.INTERVALS if have(l)}),
                         "H20": b6.score({l: b6.t0(load(l), l, hmin=20) for l in b6.INTERVALS if have(l)}),
                         "H35": b6.score({l: b6.t0(load(l), l, hmin=35) for l in b6.INTERVALS if have(l)})}
    if all(have(l, "_r15") for l in b6.SCORED):
        r6["sensitivity"]["r15"] = score6("_r15")
    r7 = {"primary": score7(), "sensitivity": {"H35": score7(hmin=35.0)}}
    if all(have(l, "_r15") for l in B7_PRIMARY):
        r7["sensitivity"]["r15"] = score7("_r15")
    OUT6.write_text(json.dumps(r6, indent=1, default=float), encoding="utf-8")
    OUT7.write_text(json.dumps(r7, indent=1, default=float), encoding="utf-8")
    for k, x in r6["intervals"].items():
        f = r6["fits"][k]
        print("B6", k, {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in x.items()}, "| n_pre", f["n_pre"], "n_post", f["n_post"], "dropped", f["outliers_dropped"], f.get("reason", ""))
    print("B6 wins", r6["wins"], "of", r6["n_scored"], "median e_m", r6["median_e_m"], "median e_b", r6["median_e_b"], "| H_B6:", r6["H_B6"], "| H_B6e", r6["H_B6e"], "| combined", r6["combined_early"], "| without I4", r6["without_I4"])
    for k, v in r6["sensitivity"].items():
        print("  B6 sens", k, v["wins"], "of", v["n_scored"], v["H_B6"], "early", v["H_B6e"]["early"], "median", v["median_e_m"])
    p = r7["primary"]
    for lab, x in p["intervals"].items():
        print("B7", lab, "t_obs", round(x["t_obs"]), "t0(D)", {k: (round(v) if v else None) for k, v in x["t0_curve"].items()}, "| drift", x["drift"],
              "| e_400", x["e_400"] and round(x["e_400"], 3), "e_last", x["e_last"] and round(x["e_last"], 3), "| GU22", x["gu22_tth"],
              "| end share", x["end_state"].get("share") and round(x["end_state"]["share"], 2), "+-", x["end_state"].get("share_err") and round(x["end_state"]["share_err"], 2))
    print("B7 H_B7a", p["H_B7a"], p["drift"], "of 3 | undefined", p["undefined"], "| combined", p["combined"], "| H_B7b", p["H_B7b"], "closer", p["closer_at_end"], "median e_last", p["median_e_last"],
          "| with I1", p["secondary_with_I1"], "| I4 drift", p["secondary_I4_drift"])
    for k, v in r7["sensitivity"].items():
        print("  B7 sens", k, "drift", v["drift"], v["H_B7a"], "| closer", v["closer_at_end"], "median e_last", v["median_e_last"], v["H_B7b"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
