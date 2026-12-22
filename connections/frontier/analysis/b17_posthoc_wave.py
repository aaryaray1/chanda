#!/usr/bin/env python3
"""B17 post hoc: the 3PC WAVE terms vs the tracked offsets from the Taylor-only reference (in-span windows), with convention controls, and a survey of 3PC terms b13_ephem ignores."""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES, DATA = ROOT / "results", ROOT / "data"


def par_terms(path: Path) -> dict:
    txt = path.read_text()
    g = lambda k: (lambda m: float(m.group(1).replace("D", "E")) if m else None)(re.search(rf"^{k}\s+(\S+)", txt, re.M))
    waves = [(int(m.group(1)), float(m.group(2)), float(m.group(3))) for m in re.finditer(r"^WAVE(\d+)\s+(\S+)\s+(\S+)", txt, re.M)]
    fk = sorted(int(m.group(1)) for m in re.finditer(r"^F(\d+)\s", txt, re.M))
    return {"f0": g("F0"), "finish": g("FINISH"), "wave_epoch": g("WAVEEPOCH"), "wave_om": g("WAVE_OM"), "waves": waves,
            "n_ifunc": len(re.findall(r"^IFUNC\d+", txt, re.M)), "max_f": max(fk) if fk else None}


def wave_dnu(p: dict, t: float, swap: bool = False) -> float:
    x = t - p["wave_epoch"]; om = p["wave_om"]
    s = 0.0
    for k, a, b in p["waves"]:
        if swap:
            a, b = b, a
        s += k * om * (a * math.cos(k * om * x) - b * math.sin(k * om * x))
    return p["f0"] * s / 86400.0


def wave_dnudot(p: dict, t: float) -> float:
    x = t - p["wave_epoch"]; om = p["wave_om"]
    s = sum(-(k * om) ** 2 * (a * math.sin(k * om * x) + b * math.cos(k * om * x)) for k, a, b in p["waves"])
    return p["f0"] * s / 86400.0 ** 2


def compare(result: Path, par: Path) -> dict:
    d = json.loads(result.read_text()); e = d["ephemeris"]; p = par_terms(par)
    ref = lambda t: e["f0"] + e["f1"] * (t - e["pe"]) * 86400.0 + 0.5 * e["f2"] * ((t - e["pe"]) * 86400.0) ** 2
    rows = [r for ch in d["result"]["chain_rows"] for r in ch if r["mid"] < p["finish"]]
    out = []
    for r in rows:
        off = (r["nu"] - ref(r["mid"])) * 1e6
        out.append({"mid": r["mid"], "offset_uHz": off, "wave_uHz": wave_dnu(p, r["mid"]) * 1e6, "wave_swapped_uHz": wave_dnu(p, r["mid"], True) * 1e6})
    diffs = [abs(o["offset_uHz"] - o["wave_uHz"]) for o in out]
    return {"result": result.name, "par": par.name, "finish": p["finish"], "n_in_span": len(out), "max_abs_diff_uHz": max(diffs) if diffs else None,
            "max_abs_diff_swapped_uHz": max(abs(o["offset_uHz"] - o["wave_swapped_uHz"]) for o in out) if out else None,
            "max_abs_diff_flipped_uHz": max(abs(o["offset_uHz"] + o["wave_uHz"]) for o in out) if out else None, "windows": out}


def main() -> int:
    cmp = [compare(RES / "B17-J1418-6058.json", DATA / "b15" / "J1418-6058_LAT.par")]
    for f in sorted(RES.glob("B13-J*.json")):
        d = json.loads(f.read_text())
        if d.get("verdict") != "searched":
            continue
        par = DATA / "b13" / d["ephemeris"]["par"]
        if par_terms(par)["waves"]:
            cmp.append(compare(f, par))
    survey = []
    for par in sorted(list((DATA / "b15").glob("*.par")) + list((DATA / "b13").glob("*.par"))):
        p = par_terms(par)
        row = {"par": f"{par.parent.name}/{par.name}", "finish": p["finish"], "n_wave": len(p["waves"]), "n_ifunc": p["n_ifunc"], "max_F": p["max_f"]}
        if p["waves"] and p["finish"] and p["wave_epoch"] is not None:
            row |= {"wave_dnu_at_finish_uHz": wave_dnu(p, p["finish"]) * 1e6, "wave_dnudot_at_finish": wave_dnudot(p, p["finish"])}
        survey.append(row)
    out = {"comparisons": cmp, "survey": survey}
    (RES / "B17-posthoc-wave.json").write_text(json.dumps(out, indent=1))
    for c in cmp:
        print(c["result"], "in-span windows", c["n_in_span"], "max|offset-WAVE| %.3f uHz; swapped %.2f; flipped %.2f" % (c["max_abs_diff_uHz"], c["max_abs_diff_swapped_uHz"], c["max_abs_diff_flipped_uHz"]) if c["n_in_span"] else "none in span")
    for s in survey:
        if s["n_wave"] or s["n_ifunc"] or (s["max_F"] or 0) > 2:
            print(s)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
