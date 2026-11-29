"""B13: reference ephemerides at MJD 58600 from 3PC timing models (permanent and decaying glitch terms with GLEP < 58600 applied; WAVE terms ignored)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "b13"
T_REF = 58600.0


def parse(path: Path) -> dict:
    p = {}
    for line in path.read_text().splitlines():
        f = line.split()
        if len(f) >= 2 and not line.startswith("#"):
            p.setdefault(f[0], f[1])
    return p


def sexa(s: str, hours: bool) -> float:
    sg = -1.0 if s.strip().startswith("-") else 1.0
    a = [abs(float(x)) for x in s.replace("+", "").replace("-", "").split(":")]
    v = a[0] + (a[1] if len(a) > 1 else 0) / 60 + (a[2] if len(a) > 2 else 0) / 3600
    return sg * v * (15.0 if hours else 1.0)


def ephem(path: Path) -> dict:
    p = parse(path)
    g = lambda k: float(p.get(k, "0").replace("D", "E"))
    x = (T_REF - g("PEPOCH")) * 86400.0
    nu = g("F0") + g("F1") * x + g("F2") * x ** 2 / 2 + g("F3") * x ** 3 / 6
    nd = g("F1") + g("F2") * x + g("F3") * x ** 2 / 2
    ndd = g("F2") + g("F3") * x
    after = []
    k = 1
    while f"GLEP_{k}" in p:
        ep = g(f"GLEP_{k}"); y = (T_REF - ep) * 86400.0
        f0, f1, f2, fd, td = g(f"GLF0_{k}"), g(f"GLF1_{k}"), g(f"GLF2_{k}"), g(f"GLF0D_{k}"), g(f"GLTD_{k}")
        if ep < T_REF:
            nu += f0 + f1 * y + f2 * y ** 2 / 2
            nd += f1 + f2 * y
            ndd += f2
            if fd and td:
                e = math.exp(-y / (td * 86400.0)); nu += fd * e; nd += -fd / (td * 86400.0) * e
        else:
            after.append({"glep": ep, "dnu_over_nu": f0 / g("F0")})
        k += 1
    return {"ra": sexa(p["RAJ"], True), "dec": sexa(p["DECJ"], False), "f0": nu, "f1": nd, "f2": ndd, "pe": T_REF,
            "finish": g("FINISH") or None, "glitches_after_ref": after, "par": path.name}


def all_targets() -> dict:
    return {f.name.split("_")[0]: ephem(f) for f in sorted(DATA.glob("*.par"))}


if __name__ == "__main__":
    for n, e in all_targets().items():
        print(n, f"ra {e['ra']:.5f} dec {e['dec']:.5f} f0 {e['f0']:.10f} f1 {e['f1']:.6e} f2 {e['f2']:.3e} finish {e['finish']} n_after {len(e['glitches_after_ref'])}")
    sys.exit(0)
