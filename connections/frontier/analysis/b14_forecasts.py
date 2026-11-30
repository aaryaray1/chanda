"""B14: blind early-recovery forecasts (t0 = dnudot/nuddot, B8's frozen protocol) of the next glitch of J2021+3651 and CTA 1 (J0007+7303), against each pulsar's average rhythm."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b8_after2019 as b8  # noqa: E402

RES = Path(__file__).resolve().parent.parent / "results"
DATA_END = 61372.0
TARGETS = {
    "J2021+3651": {"rows": ("B13-J2021+3651.json", "chain_rows"), "t_g": 60289.0, "f0": 9.636453887481029,
                   "prior": [52630.1, 54177.0, 55110.0, 57200.0, 58668.0, 60289.0], "source": "Jodrell table (all six glitches have dnu/nu >= 5e-7)"},
    "J0007+7303": {"rows": ("B9-results.json", "tracked"), "t_g": 60872.0, "f0": 3.1658,
                   "prior": [54953.0, 55466.0, 56369.0, 57381.0, 59498.0, 60872.0], "source": "Jodrell table (54953, 55466), Yu et al. 2025 Table 2 sizes (56369, 57381, 59498; 58771 at 1.38 uHz is below 5e-7), B9 (60872)"},
}


def rows_of(name: str) -> list[dict]:
    f, key = TARGETS[name]["rows"]
    d = json.loads((RES / f).read_text())
    r = d["result"][key] if "result" in d else d[key]
    flat = [q for c in r for q in c] if r and isinstance(r[0], list) else r
    return sorted(flat, key=lambda q: q["mid"])


def forecast(name: str) -> dict:
    t = TARGETS[name]; ts = t["t_g"]; rows = rows_of(name)
    pre = [r for r in rows if -150.0 <= r["mid_nominal"] - ts <= -7.0]
    post = [r for r in rows if 60.0 <= r["mid_nominal"] - ts <= 400.0]
    f = b8.fit_t0(pre, post, ts)
    iv = np.diff(t["prior"]); b = float(math.exp(np.mean(np.log(iv))))
    out = {"target": name, "t_g": ts, "pre_windows": [r["mid_nominal"] for r in pre], "post_windows": [r["mid_nominal"] for r in post], "fit": f,
           "t0_days": f.get("t0"), "forecast_mjd": ts + f["t0"] if f.get("t0") else None,
           "prior_intervals_days": iv.tolist(), "baseline_days": b, "baseline_mjd": ts + b, "baseline_source": t["source"],
           "elapsed_without_detected_glitch_days": DATA_END - ts}
    if f.get("t0"):
        out["already_censored_miss"] = bool(DATA_END - ts > f["t0"] and math.log((DATA_END - ts) / f["t0"]) > abs(math.log(b / (DATA_END - ts))))
    return out


def score(name: str, t_next: float | None, t_data: float) -> dict:
    fc = json.loads((RES / "B14-forecasts.json").read_text())[name]
    t0, b, ts = fc["t0_days"], fc["baseline_days"], fc["t_g"]
    if t_next is not None:
        t_obs = t_next - ts; e_b = abs(math.log(b / t_obs))
        e_m = abs(math.log(t0 / t_obs)) if t0 else None
        return {"t_obs": t_obs, "e_b": e_b, "e_m": e_m, "win": bool(e_m is not None and e_m < e_b)}
    td = t_data - ts
    miss = bool(t0 and td > t0 and math.log(td / t0) > abs(math.log(b / td)))
    return {"censored_at": t_data, "t0_missed": miss, "open": not miss}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("forecast")
    s = sub.add_parser("score"); s.add_argument("--target", required=True); s.add_argument("--next", type=float); s.add_argument("--data-end", type=float, required=True)
    a = ap.parse_args()
    if a.cmd == "forecast":
        out = {n: forecast(n) for n in TARGETS}
        (RES / "B14-forecasts.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
        print(json.dumps(out, indent=1, default=float))
    else:
        print(json.dumps(score(a.target, a.next, a.data_end), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
