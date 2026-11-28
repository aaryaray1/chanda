#!/usr/bin/env python3
"""R2-P (registered 6f290dd): forecast of the size of Vela's next large glitch from the alternation of consecutive sizes."""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import g2_two_populations as g2  # noqa: E402
import t01_glitches as t01  # noqa: E402

LAST = 60429.9


def events() -> list[tuple[float, float]]:
    cat = [(t, s) for t, s in t01.parse_jbo((t01.DATA / "gTable.html").read_text(encoding="utf-8", errors="replace"))["J0835-4510"] if s >= g2.THRESHOLD and t <= LAST + 1]
    out = []
    for t, s in cat:
        if out and t - out[-1][0] < 40.0:
            out[-1] = (out[-1][0], out[-1][1] + s)
        else:
            out.append((t, s))
    return out


def forecast(ev: list[tuple[float, float]]) -> dict:
    s = np.array([x[1] for x in ev])
    med = float(np.median(s))
    last = s[-1]
    pairs = list(zip(s[:-1], s[1:]))
    same = [(a, b) for a, b in pairs if (a > med) == (last > med)]
    m = sum(b < med for a, b in same)
    p_alt = (m + 1) / (len(same) + 2)
    p_base = float(np.mean(s < med))
    x, y = np.log([a for a, b in pairs]), np.log([b for a, b in pairs])
    slope, icpt = np.polyfit(x, y, 1)
    return {"n_events": len(s), "median_size_1e-9": med, "last_size_1e-9": float(last), "last_above_median": bool(last > med),
            "n_same_side_pairs": len(same), "m_below": int(m), "F_alt_p_below_median": p_alt, "B_med_p_below_median": p_base,
            "F_reg_size_1e-9": float(math.exp(icpt + slope * math.log(last))), "F_reg_slope": float(slope), "B_med_size_1e-9": med}


def score(f: dict, s_next: float) -> dict:
    below = s_next < f["median_size_1e-9"]
    ls = lambda p: math.log(p if below else 1 - p)
    return {"s_next_1e-9": s_next, "below_median": below, "log_score_F_alt": ls(f["F_alt_p_below_median"]), "log_score_B_med": ls(f["B_med_p_below_median"]),
            "abs_ln_error_F_reg": abs(math.log(f["F_reg_size_1e-9"] / s_next)), "abs_ln_error_B_med": abs(math.log(f["B_med_size_1e-9"] / s_next))}


def main() -> int:
    ev = events()
    f = forecast(ev)
    f["events"] = ev
    (t01.RESULTS / "R2P-forecast.json").write_text(json.dumps(f, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in f.items() if k != "events"}, indent=1))
    print(len(ev), "events; first", ev[:3], "last", ev[-2:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
