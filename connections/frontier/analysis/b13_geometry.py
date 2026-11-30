"""Largest Doppler-error projection onto J0205+6449 allowed by four on-track control pulsars, from their tracking tolerances and from their actual window residuals at the J0205 epochs (post hoc, B13)."""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

C = 299792458.0
RES = Path(__file__).resolve().parent.parent / "results"


def unit(ra: float, dec: float) -> np.ndarray:
    a, d = np.radians(ra), np.radians(dec)
    return np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])


def main() -> int:
    eph = lambda n: json.loads((RES / f"B13-{n}.json").read_text())["ephemeris"]
    tgt = eph("J0205+6449"); j = unit(tgt["ra"], tgt["dec"])
    ctrl = {}
    for n in ("J0534+2200", "J0633+1746", "J2021+3651", "J2229+6114"):
        e = eph(n); tol = 3e-6 if e["f0"] >= 6.0 else 1e-6
        ctrl[n] = (unit(e["ra"], e["dec"]), tol / e["f0"] * C)
    out = {}
    for label, lims in (("tolerance", {n: v[1] for n, v in ctrl.items()}), ("residual", residual_limits(ctrl))):
        best = bound(j, {n: (ctrl[n][0], lims[n]) for n in ctrl})
        out[label] = {"limits_m_s": lims, "max_projection_m_s": best, "max_fake_dnu_over_nu": best / C}
    out |= {"sep_deg": {n: float(np.degrees(np.arccos(j @ u))) for n, (u, _) in ctrl.items()},
            "needed_m_s": {"2022 (3.0e-6)": 3.0e-6 * C, "2025 (1.58e-6)": 1.58e-6 * C}}
    print(json.dumps(out, indent=1))
    return 0


EPOCHS = ((59776.0, 60252.0), (60896.0, 61316.0))


def residual_limits(ctrl: dict) -> dict:
    lims = {}
    for n in ctrl:
        r = json.loads((RES / f"B13-{n}.json").read_text())
        rows = sorted([q for c in r["result"]["chain_rows"] for q in c], key=lambda q: q["mid"])
        f0 = r["ephemeris"]["f0"]; worst = 0.0
        for k in range(3, len(rows)):
            if not any(a <= rows[k]["mid_nominal"] <= b for a, b in EPOCHS):
                continue
            t = np.array([q["mid"] for q in rows[k - 3:k]]); v = np.array([q["nu"] for q in rows[k - 3:k]])
            c = np.polyfit(t - t[-1], v, 1)
            worst = max(worst, abs(rows[k]["nu"] - np.polyval(c, rows[k]["mid"] - t[-1])))
        lims[n] = worst / f0 * C
    return lims


def bound(j: np.ndarray, ctrl: dict) -> float:
    planes = [(s * u, lim) for u, lim in ctrl.values() for s in (1, -1)]
    best = -np.inf
    for tri in itertools.combinations(planes, 3):
        a = np.array([p[0] for p in tri])
        if abs(np.linalg.det(a)) < 1e-9:
            continue
        v = np.linalg.solve(a, np.array([p[1] for p in tri]))
        if all(p[0] @ v <= p[1] + 1e-6 for p in planes) and j @ v > best:
            best = float(j @ v)
    return best


if __name__ == "__main__":
    sys.exit(main())
