"""B6/B7 post hoc (fixed after the A2 frequencies were seen, before any t0 was computed with it): false peaks rejected by tracking, not by OLS residuals."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b6_a2 as a2  # noqa: E402
import b7_convergence as b7  # noqa: E402

TOL = 3e-6
OUT = b6.t01.RESULTS / "B6-B7-posthoc.json"


def track(rows: list[dict], tol: float = TOL, hmin: float = b6.HMIN) -> list[dict]:
    rows = sorted([r for r in rows if r["H"] >= hmin], key=lambda r: r["mid"])
    if not rows:
        return []
    a = max(range(len(rows)), key=lambda i: rows[i]["H"])
    acc = {a}
    for step in (1, -1):
        chain, i = [a], a + step
        while 0 <= i < len(rows):
            r = rows[i]
            if len(chain) == 1:
                p = rows[a]
                pred = p["nu"] + p["nudot_fold"] * (r["mid"] - p["mid"]) * 86400.0
            else:
                p1, p2 = rows[chain[-1]], rows[chain[-2]]
                pred = p1["nu"] + (p1["nu"] - p2["nu"]) / (p1["mid"] - p2["mid"]) * (r["mid"] - p1["mid"])
            if abs(r["nu"] - pred) < tol:
                chain.append(i)
                acc.add(i)
            i += step
    return [rows[i] for i in sorted(acc)]


def clean(rows: list[dict], tol: float = TOL, hmin: float = b6.HMIN) -> tuple[list[dict], int]:
    out = track([r for r in rows if r["side"] == "pre"], tol, hmin) + track([r for r in rows if r["side"] == "post"], tol, hmin)
    return out, sum(r["H"] >= hmin for r in rows) - len(out)


def t0(rows: list[dict], label: str, lo: float = 60.0, hi: float = 400.0, min_pre: int = 2, min_post: int = 5) -> dict:
    g, nxt, pre_ref = b6.INTERVALS[label]
    pre = [r for r in rows if r["side"] == "pre" and -150.0 <= r["mid_nominal"] - pre_ref <= -7.0]
    post = [r for r in rows if r["side"] == "post" and lo <= r["mid_nominal"] - g <= hi]
    out = {"n_pre": len(pre), "n_post": len(post), "last_fit_window_day": max([r["mid_nominal"] - g for r in post], default=None)}
    if len(pre) < min_pre or len(post) < min_post:
        return out | {"t0": None, "reason": "too few tracked windows"}
    tp = np.array([(r["mid"] - g) * 86400.0 for r in pre]); npre = np.array([r["nu"] for r in pre])
    nd_pre = float(np.polyfit(tp, npre - npre.mean(), 1)[0])
    tq = np.array([(r["mid"] - g) * 86400.0 for r in post]); nq = np.array([r["nu"] for r in post])
    c, cov = np.polyfit(tq, nq - nq.mean(), 2, cov=True) if len(post) > 3 else (np.polyfit(tq, nq - nq.mean(), 2), None)
    nd_post, ndd = float(c[1]), float(2 * c[0])
    res = nq - nq.mean() - np.polyval(c, tq)
    return out | {"nudot_pre": nd_pre, "nudot_post": nd_post, "nuddot": ndd, "rms_post_hz": float(np.sqrt(np.mean(res ** 2))),
                  "t0": (nd_pre - nd_post) / ndd / 86400.0 if ndd > 0 else None}


def run(tol: float = TOL, min_pre: int = 2, name: str = "") -> dict:
    data = {lab: clean(a2.load(lab, name), tol)[0] for lab in b6.INTERVALS if a2.have(lab, name)}
    rejected = {lab: clean(a2.load(lab, name), tol)[1] for lab in data}
    fits = {lab: t0(data[lab], lab, min_pre=min_pre) for lab in data}
    s6 = b6.score(fits)
    if s6["n_scored"] < 3:
        s6["H_B6"] = "not testable"
    no4 = [x for k, x in s6["intervals"].items() if k != "I4" and x["e_m"] is not None]
    s6["without_I4"] = {"wins": sum(x["win"] for x in no4), "of": len(no4), "early": sum(x["early"] for x in no4)}
    curves = {}
    for lab, rows in data.items():
        last = max(r["mid_nominal"] - b6.INTERVALS[lab][0] for r in a2.load(lab, name) if r["side"] == "post")
        grid = list(range(300, int(last) + 1, 100))
        curves[lab] = {str(d): t0(rows, lab, 60.0, float(d) if d != "last" else last, min_pre=min_pre, min_post=4).get("t0") for d in grid + ["last"]}
    t_obs = {k: v[1] - v[0] for k, v in b6.INTERVALS.items()}
    drift = {lab: bool(c["300"] and c["last"] and c["last"] > c["300"]) for lab, c in curves.items()}
    k = sum(drift[l] for l in a2.B7_PRIMARY if l in drift)
    undefined = sum(not (curves[l]["300"] and curves[l]["last"]) for l in a2.B7_PRIMARY if l in curves)
    n, kk = b7.VELA_N + len(a2.B7_PRIMARY), b7.VELA_DRIFT + k
    s7 = {"curves": curves, "drift": drift, "drift_primary": k, "undefined_primary": undefined,
          "H_B7a": "not testable" if undefined > 1 else ("supported" if k == 3 else ("refuted" if k <= 1 else "inconclusive")),
          "combined": {"drift": kk, "of": n, "p_one_sided": sum(math.comb(n, j) for j in range(kk, n + 1)) / 2 ** n},
          "e_last": {lab: (abs(math.log(c["last"] / t_obs[lab])) if c["last"] else None) for lab, c in curves.items()},
          "end_state": {lab: b7.end_state(data[lab], lab, t0(data[lab], lab, 60.0, 5000.0, min_pre=min_pre, min_post=4)) for lab in data}}
    return {"tol": tol, "min_pre": min_pre, "rejected": rejected, "fits": fits, "B6": s6, "B7": s7}


def main() -> int:
    res = {"primary": run(), "tol_2uHz": run(2e-6), "tol_5uHz": run(5e-6), "strict_pre3": run(min_pre=3), "t0_errors": errors()}
    print("t0 errors (white noise, sigma = post rms, floor 1e-8 Hz):", {k: {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items()} for k, v in res["t0_errors"].items()})
    OUT.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    for key, r in ((k, v) for k, v in res.items() if k != "t0_errors"):
        s6, s7 = r["B6"], r["B7"]
        print("==", key, "| rejected", r["rejected"])
        for lab, x in s6["intervals"].items():
            f = r["fits"][lab]
            print("  B6", lab, "t_obs", round(x["t_obs"]), "t0", x["t0"] and round(x["t0"]), "base", round(x["baseline"]), "e_m", x["e_m"] and round(x["e_m"], 3), "e_b", round(x["e_b"], 3),
                  "win", x["win"], "early", x["early"], "| n_pre", f["n_pre"], "n_post", f["n_post"], "rms", f.get("rms_post_hz") and f"{f['rms_post_hz']:.1e}", f.get("reason", ""))
        print("  B6", s6["wins"], "of", s6["n_scored"], "median e_m", s6["median_e_m"] and round(s6["median_e_m"], 3), "|", s6["H_B6"], "| early", s6["H_B6e"], "| combined", s6["combined_early"], "| without I4", s6["without_I4"])
        for lab, c in s7["curves"].items():
            print("  B7", lab, {k: (round(v) if v else None) for k, v in c.items()}, "drift", s7["drift"][lab], "e_last", s7["e_last"][lab] and round(s7["e_last"][lab], 3),
                  "end share", s7["end_state"][lab].get("share") and round(s7["end_state"][lab]["share"], 2), "+-", s7["end_state"][lab].get("share_err") and round(s7["end_state"][lab]["share_err"], 2))
        print("  B7", s7["H_B7a"], s7["drift_primary"], "of 3, undefined", s7["undefined_primary"], "| combined", s7["combined"])
    return 0


def errors(n: int = 2000, seed: int = 7) -> dict:
    rng = np.random.default_rng(seed)
    out = {}
    for lab in b6.SCORED + ["I1"]:
        rows = clean(a2.load(lab))[0]
        f = t0(rows, lab)
        sig = f.get("rms_post_hz")
        if f.get("t0") is None or not sig:
            continue
        sig = max(sig, 1e-8)
        draws = []
        for _ in range(n):
            pert = [r | {"nu": r["nu"] + rng.normal(0, sig)} for r in rows]
            d = t0(pert, lab).get("t0")
            draws.append(d if d is not None else np.inf)
        q = np.percentile(draws, [16, 50, 84])
        out[lab] = {"t0": f["t0"], "sigma_nu_hz": sig, "p16": float(q[0]), "p50": float(q[1]), "p84": float(q[2]), "frac_undefined": float(np.mean(np.isinf(draws)))}
    return out


if __name__ == "__main__":
    sys.exit(main())
