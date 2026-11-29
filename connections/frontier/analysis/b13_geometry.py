"""Largest Doppler-error projection onto J0205+6449 allowed by four on-track control pulsars (post hoc, B13)."""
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
    planes = [(s * u, lim) for u, lim in ctrl.values() for s in (1, -1)]
    best, bv = -np.inf, None
    for tri in itertools.combinations(planes, 3):
        a = np.array([p[0] for p in tri])
        if abs(np.linalg.det(a)) < 1e-9:
            continue
        v = np.linalg.solve(a, np.array([p[1] for p in tri]))
        if all(p[0] @ v <= p[1] + 1e-6 for p in planes) and j @ v > best:
            best, bv = j @ v, v
    out = {"controls": {n: {"sep_deg": float(np.degrees(np.arccos(j @ u))), "limit_m_s": lim} for n, (u, lim) in ctrl.items()},
           "max_projection_m_s": float(best), "dv_norm_m_s": float(np.linalg.norm(bv)), "max_fake_dnu_over_nu": float(best / C),
           "needed_m_s": {"2022 (3.0e-6)": 3.0e-6 * C, "2025 (1.58e-6)": 1.58e-6 * C}}
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
