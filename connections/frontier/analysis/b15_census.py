"""B15: frozen-B10 glitch census of 19 young radio-quiet LAT pulsars (2019-2026), with a carrier test on every step. Registered in prereg/B15-lat-radio-quiet-census.md."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b8_after2019 as b8  # noqa: E402
import b10_rule as b10  # noqa: E402
import b12_supplement as b12s  # noqa: E402
import b13_ephem as eph  # noqa: E402
import b13_validation as b13v  # noqa: E402

eph.DATA = Path(__file__).resolve().parent.parent / "data" / "b15"
T0 = b13v.T0
K, HALF_NEW, HALF_OLD, R_MIN = 4, 0.5e-6, 1.5e-6, 1.5
BLIND_D = 224.0


def spectrum(w) -> tuple[np.ndarray, np.ndarray]:
    n = w.z2.shape[1]
    return w.ref + (np.arange(n) - (n - 1) // 2) * b8.COARSE, w.z2.max(axis=0)


def power(w, nu: float, half: float) -> float:
    nus, s = spectrum(w)
    m = np.abs(nus - nu) <= half
    return float(s[m].max()) if m.any() else 0.0


def carrier(wins: list, rows: list, rng: list) -> dict | None:
    rows = sorted(rows, key=lambda r: r["mid"])
    pre = [r for r in rows if r["mid_nominal"] < rng[0]][-K:]
    post = [r for r in rows if r["mid_nominal"] > rng[1]][:K]
    if len(pre) < 2 or len(post) < 2:
        return None
    fit = lambda rr: np.polyfit([r["mid"] - 60000.0 for r in rr], [r["nu"] for r in rr], 1)
    cp, cq = fit(pre), fit(post)
    ev = lambda c, t: float(np.polyval(c, t - 60000.0))
    by = {round(w.tc, 3): w for w in wins}
    P = lambda r, c, h: power(by[round(r["mid"], 3)], ev(c, r["mid"]), h)
    a, b = sum(P(r, cq, HALF_NEW) for r in post), sum(P(r, cp, HALF_OLD) for r in post)
    c, d = sum(P(r, cp, HALF_NEW) for r in pre), sum(P(r, cq, HALF_OLD) for r in pre)
    tm = 0.5 * (pre[-1]["mid"] + post[0]["mid"])
    r_post, r_pre = a / max(b, 1e-9), c / max(d, 1e-9)
    return {"n_pre": len(pre), "n_post": len(post), "post_new": a, "post_old": b, "pre_old": c, "pre_new": d, "r_post": r_post, "r_pre": r_pre,
            "step_hz_at_mid": ev(cq, tm) - ev(cp, tm), "pass": bool(r_post >= R_MIN and r_pre >= R_MIN)}


def run(name: str, queries: list[str], pkl: Path) -> dict:
    tg = b13v.Target(name); tg.configure()
    out = {"target": name, "ephemeris": eph.all_targets()[name], "params": {k: (list(v) if isinstance(v, tuple) else v) for k, v in tg.params.items()}}
    ph = b6.photons([Path(q) for q in queries])
    wins = tg.measure(ph)
    b13v.store(wins, pkl)
    hmed = float(np.median([w.peak()["H"] for w in wins]))
    out |= {"photons": int(len(ph["t"])), "windows": len(wins), "median_H": hmed}
    print(name, "photons", out["photons"], "windows", len(wins), "median H", round(hmed, 1), flush=True)
    if hmed < 30.0:
        out["verdict"] = "too faint"
    else:
        st = tg.selftest(hmed); out["selftest"] = st
        if not st["pass"]:
            out["verdict"] = "not testable (self-test failed)"
        else:
            res = b10.segment(wins, T0, **tg.params)
            sup = b12s.supplement(wins, T0, tg.params)
            sz = b13v.start_zone(wins, res, tg.params)
            rows = [r for ch in res["chain_rows"] for r in ch]
            for e in res["events"]:
                if e["kind"] in ("glitch", "glitch_in_gap"):
                    e["carrier"] = carrier(wins, rows, e["range"])
            out |= {"verdict": "searched", "result": res, "end_zone": {k: sup[k] for k in ("last_tracked", "end_zone", "end_zone_candidate_posthoc", "anchors")}, "start_zone": sz}
            print(name, "tracked", res["n_tracked"], "of", res["n_windows"], "chains", res["chain_lengths"], flush=True)
            for e in res["events"]:
                c = e.get("carrier")
                print(f"  {name} {e['kind']} range {e['range'][0]:.0f}-{e['range'][1]:.0f} d {e['d_hz'] * 1e6:.2f} uHz carrier {c and (round(c['r_post'], 2), round(c['r_pre'], 2), c['pass'])}", flush=True)
    (b6.t01.RESULTS / f"B15-{name}.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(name, "verdict", out["verdict"], flush=True)
    return out


def poisson_interval(mu: float, lo_q: float = 0.05, hi_q: float = 0.95) -> tuple[int, int]:
    cdf, k, lo, hi = 0.0, 0, None, None
    while hi is None:
        cdf += math.exp(-mu) * mu ** k / math.factorial(k)
        if lo is None and cdf >= lo_q:
            lo = k
        if cdf >= hi_q:
            hi = k
        k += 1
    return lo, hi


def score() -> dict:
    out = {"targets": {}, "confirmed_new": [], "unconfirmed": [], "catalogued": []}
    mu = 0.0
    for n in sorted(eph.all_targets()):
        p = b6.t01.RESULTS / f"B15-{n}.json"
        if not p.exists():
            out["targets"][n] = {"verdict": "not run"}
            continue
        r = json.loads(p.read_text())
        row = {"verdict": r["verdict"], "median_H": r.get("median_H")}
        if r["verdict"] == "searched":
            e = r["ephemeris"]
            par = eph.parse(eph.DATA / e["par"])
            n3 = sum(1 for k in par if k.startswith("GLEP_"))
            span = (float(par.get("FINISH", "0")) - float(par.get("START", "0"))) / 365.25
            rate = n3 / span if span > 1 else None
            if rate is not None:
                mu += rate * (b13v.T_END - T0 - BLIND_D) / 365.25
            refs = b13v.reference(n, e["f0"])
            row |= {"rate_3pc_per_yr": rate, "reference": refs, "events": r["result"]["events"]}
            for ev in r["result"]["events"]:
                if ev["kind"] not in ("glitch", "glitch_in_gap"):
                    continue
                rec = {"target": n, "kind": ev["kind"], "range": ev["range"], "d_hz": ev["d_hz"], "dnu_over_nu": ev["d_hz"] / e["f0"], "carrier": ev.get("carrier")}
                if any(ev["range"][0] - 40 <= g["mjd"] <= ev["range"][1] + 40 for g in refs):
                    out["catalogued"].append(rec)
                elif ev.get("carrier") and ev["carrier"]["pass"]:
                    out["confirmed_new"].append(rec)
                else:
                    out["unconfirmed"].append(rec)
        out["targets"][n] = row
    lo, hi = poisson_interval(mu) if mu > 0 else (0, 0)
    n_conf = len(out["confirmed_new"]) + len([c for c in out["catalogued"] if c["carrier"] and c["carrier"]["pass"]])
    out["H_B15_1"] = {"expected_mu": mu, "poisson90": [lo, hi], "observed_confirmed": n_conf, "verdict": "consistent" if lo <= n_conf <= hi else "not consistent"}
    out["H_B15_2"] = {"confirmed_new": len(out["confirmed_new"]), "verdict": "supported" if out["confirmed_new"] else "not supported"}
    (b6.t01.RESULTS / "B15-score.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=["run", "score"])
    ap.add_argument("--target")
    ap.add_argument("--query", nargs="*")
    ap.add_argument("--store")
    a = ap.parse_args()
    if a.cmd == "run":
        run(a.target, a.query, Path(a.store))
    else:
        o = score()
        print(json.dumps({k: o[k] for k in ("H_B15_1", "H_B15_2")}, indent=1, default=float))
        for k in ("confirmed_new", "unconfirmed", "catalogued"):
            for e in o[k]:
                print(k, e["target"], e["kind"], [round(x) for x in e["range"]], f"{e['dnu_over_nu']:.2e}", e["carrier"] and (round(e["carrier"]["r_post"], 2), round(e["carrier"]["r_pre"], 2)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
