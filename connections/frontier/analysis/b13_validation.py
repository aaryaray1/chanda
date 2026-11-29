"""B13: validation census of the frozen B10 rule on LAT-timed pulsars with radio glitch catalogues. Registered in prereg/B13-lat-rule-validation.md."""
from __future__ import annotations

import argparse
import html
import json
import math
import pickle
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b8_after2019 as b8  # noqa: E402
import b10_rule as b10  # noqa: E402
import b12_census as b12  # noqa: E402
import b12_supplement as b12s  # noqa: E402
import b13_ephem as eph  # noqa: E402

T0, SEARCH, T_END = 58600.0, 1e-3, 61372.0
PRIMARY = (58800.0, 61260.0)
AL = 43.8e-6
DATA = Path(__file__).resolve().parent.parent / "data"


class Target(b12.Target):
    def __init__(self, name: str, e: dict | None = None):
        self.name = name
        e = e or eph.all_targets()[name]
        self.ra, self.dec, self.f0, self.f1, self.f2, self.pe = e["ra"], e["dec"], e["f0"], e["f1"], e["f2"], e["pe"]
        self.nudots = self.nudots_at(T0)
        sm = 5e-7 * self.f0
        if self.f0 >= 6.0:
            self.params = dict(tol=3e-6, step_min=sm, conf=(-12e-6, 3e-6), hg=30.0, hmin=25.0, ratio=2.0)
        else:
            self.params = dict(tol=1e-6, step_min=sm, conf=(-1.5e-6, 1e-6), hg=30.0, hmin=25.0, ratio=2.0)

    def nudots_at(self, mjd: float) -> tuple:
        c = self.f1 + self.f2 * (mjd - self.pe) * 86400.0
        return tuple(c + k * 5e-14 for k in range(-20, 21))

    def measure(self, ph: dict) -> list:
        sel = ph["theta"] < 2.0
        t, w = ph["t"][sel], ph["w"][sel]
        wins, k = [], 0
        while T0 + 56.0 * (k + 1) <= float(t.max()):
            a, b = T0 + 56.0 * k, T0 + 56.0 * (k + 1)
            m = (t >= a) & (t < b)
            if m.sum() >= 50:
                wins.append(b8.Win(t[m], w[m], "post", (a + b) / 2, self.nudots_at((a + b) / 2)))
            k += 1
        return wins


def store(wins: list, path: Path) -> None:
    path.write_bytes(pickle.dumps([(w.side, w.mid_nominal, w.tc, w.x, w.w, w.ref, w.z2, w.nudots) for w in wins]))


def load(path: Path) -> list:
    out = []
    for side, mn, tc, x, ww, ref, z2, nd in pickle.loads(path.read_bytes()):
        o = b8.Win.__new__(b8.Win)
        o.side, o.mid_nominal, o.tc, o.x, o.w, o.ref, o.z2, o.nudots = side, mn, tc, x, ww, ref, z2, nd
        o.steps = np.arange(-int(round(SEARCH / b8.COARSE)), int(round(SEARCH / b8.COARSE)) + 1)
        o.nus = o.ref + o.steps * b8.COARSE
        out.append(o)
    return out


def start_zone(wins: list, res: dict, params: dict) -> dict:
    post = sorted([w for w in wins if w.side == "post"], key=lambda w: w.mid_nominal)
    c0 = sorted(res["chain_rows"][0], key=lambda r: r["mid"])
    first = c0[0]["mid_nominal"]
    pre = [w for w in post if w.mid_nominal < first]
    out = {"first_tracked": first, "pre_windows": [w.mid_nominal for w in pre], "event": None}
    if len(pre) < 2:
        return out
    base = [r for r in c0 if r["mid"] - c0[0]["mid"] <= 400.0][:6]
    if len(base) >= 2:
        cf = np.polyfit([r["mid"] - 60000.0 for r in base], [r["nu"] for r in base], 1)
        f = lambda tm: float(np.polyval(cf, tm - 60000.0))
    else:
        f = lambda tm: c0[0]["nu"] + c0[0]["nudot_fold"] * (tm - c0[0]["mid"]) * 86400.0
    offs = np.arange(-200e-6, 200e-6 + 1e-12, b8.COARSE)
    s = np.zeros_like(offs)
    for w in pre:
        zm = w.z2.max(axis=0)
        i = np.clip(np.round((f(w.tc) + offs - w.nus[0]) / b8.COARSE).astype(int), 0, len(w.nus) - 1)
        s += zm[i]
    k = int(np.argmax(s)); dk = float(offs[k]); s0 = float(s[np.argmin(np.abs(offs))])
    mask = (np.abs(offs - dk) > 5e-6) & (np.abs(offs) > 5e-6)
    for m in (1, 2, 3, 4):
        for sg in (1, -1):
            mask &= np.abs(offs - dk - sg * m * AL) > 3e-6
    other = float(s[mask].max())
    hs = [w.peak(f(w.tc) + dk - 3e-6, f(w.tc) + dk + 3e-6)["H"] for w in pre]
    out |= {"peak_offset_hz": dk, "S_peak": float(s[k]), "S_zero": s0, "S_other_max": other, "H_at_peak": hs}
    if dk <= -params["step_min"] and s0 < 0.5 * s[k] and s[k] >= 1.3 * other and sum(h >= params["hmin"] for h in hs) >= 2:
        out["event"] = {"kind": "start_glitch", "d_hz": -dk, "range": [pre[-1].mid_nominal - 28.0, first + 28.0]}
    return out


def _num(s: str) -> float | None:
    m = re.match(r"^-?[0-9.]+(e-?[0-9]+)?", s.strip())
    return float(m.group(0)) if m else None


def reference(name: str, f0: float) -> list:
    refs = []
    rows = re.findall(r"<tr.*?</tr>", (DATA / "scoring" / "gTable-2026-11-28.html").read_text(encoding="utf-8", errors="replace"), flags=re.S | re.I)
    cell = lambda r: [" ".join(html.unescape(re.sub(r"<[^>]+>", " ", c)).split()) for c in re.findall(r"<t[dh].*?</t[dh]>", r, flags=re.S | re.I)]
    for r in rows:
        c = cell(r)
        if len(c) >= 7 and c[2] == name[1:] and _num(c[4]) is not None:
            refs.append({"mjd": _num(c[4]), "dnu_over_nu": (_num(c[6]) or 0.0) * 1e-9, "source": "Jodrell"})
    rows = re.findall(r"<tr.*?</tr>", (DATA / "b13" / "atnf-glitchTbl-2026-11-29.html").read_text(encoding="utf-8", errors="replace"), flags=re.S | re.I)
    for r in rows:
        c = cell(r)
        if len(c) >= 4 and c[1] == name and _num(c[2]) is not None:
            refs.append({"mjd": _num(c[2]), "dnu_over_nu": (_num(c[3]) or 0.0) * 1e-9, "source": "ATNF"})
    for g in eph.all_targets().get(name, {}).get("glitches_after_ref", []):
        refs.append({"mjd": g["glep"], "dnu_over_nu": g["dnu_over_nu"], "source": "3PC"})
    refs = [r for r in refs if T0 <= r["mjd"] <= T_END]
    merged = []
    for r in sorted(refs, key=lambda r: r["mjd"]):
        if merged and abs(r["mjd"] - merged[-1]["mjd"]) <= 40.0:
            merged[-1]["sources"].append(r["source"]); merged[-1]["dnu_over_nu"] = max(merged[-1]["dnu_over_nu"], r["dnu_over_nu"])
        else:
            merged.append({"mjd": r["mjd"], "dnu_over_nu": r["dnu_over_nu"], "sources": [r["source"]]})
    return merged


def run(name: str, queries: list[str], pkl: Path) -> dict:
    tg = Target(name); tg.configure()
    out = {"target": name, "ephemeris": eph.all_targets()[name], "params": {k: (list(v) if isinstance(v, tuple) else v) for k, v in tg.params.items()}}
    ph = b6.photons([Path(q) for q in queries])
    wins = tg.measure(ph)
    store(wins, pkl)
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
            sz = start_zone(wins, res, tg.params)
            out |= {"verdict": "searched", "result": res, "end_zone": {k: sup[k] for k in ("last_tracked", "end_zone", "end_zone_candidate_posthoc", "anchors")}, "start_zone": sz}
            print(name, "tracked", res["n_tracked"], "of", res["n_windows"], "chains", res["chain_lengths"], flush=True)
            for e in res["events"]:
                print(f"  {name} {e['kind']} range {e['range'][0]:.0f}-{e['range'][1]:.0f} d {e['d_hz'] * 1e6:.2f} uHz", flush=True)
    (b6.t01.RESULTS / f"B13-{name}.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(name, "verdict", out["verdict"], flush=True)
    return out


def wilson(k: int, n: int) -> list:
    if n == 0:
        return [None, None]
    p, z = k / n, 1.96
    c = (p + z * z / (2 * n)) / (1 + z * z / n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [c - h, c + h]


def score(names: list[str]) -> dict:
    out = {"targets": {}, "primary": {}, "secondary": {}}
    elig, hit, zone_elig, zone_hit, unmatched, ratios = 0, 0, 0, 0, [], []
    for n in names:
        p = b6.t01.RESULTS / f"B13-{n}.json"
        if not p.exists():
            continue
        r = json.loads(p.read_text())
        refs = reference(n, r["ephemeris"]["f0"])
        row = {"verdict": r["verdict"], "reference": refs}
        if r["verdict"] == "searched":
            ev = [e for e in r["result"]["events"]]
            zev = ([r["start_zone"]["event"]] if r["start_zone"]["event"] else []) + ([{"kind": "end_candidate", "range": r["end_zone"]["end_zone_candidate_posthoc"]["range"]}] if r["end_zone"]["end_zone_candidate_posthoc"] else [])
            for g in refs:
                big = g["dnu_over_nu"] >= 5e-7
                inside = lambda es: [e for e in es if e["range"][0] <= g["mjd"] <= e["range"][1]]
                m = inside(ev); mz = inside(ev + zev)
                g |= {"eligible_primary": big and PRIMARY[0] <= g["mjd"] <= PRIMARY[1], "matched_B10": bool(m), "matched_with_zones": bool(mz)}
                if g["eligible_primary"]:
                    elig += 1; hit += bool(m)
                    for e in m:
                        if e.get("step_hz"):
                            ratios.append(e["step_hz"] / (g["dnu_over_nu"] * r["ephemeris"]["f0"]))
                if big:
                    zone_elig += 1; zone_hit += bool(mz)
            for e in ev + zev:
                if not any(e["range"][0] <= g["mjd"] <= e["range"][1] for g in refs):
                    unmatched.append({"target": n, "kind": e["kind"], "range": e["range"], "d_hz": e.get("d_hz")})
            row["events"] = ev; row["zone_events"] = zev
        out["targets"][n] = row
    rec = hit / elig if elig else None
    out["primary"] = {"eligible": elig, "matched": hit, "recall": rec, "wilson95": wilson(hit, elig),
                      "verdict": ("inconclusive (< 5 eligible)" if elig < 5 else ("supported" if rec >= 0.8 else "not supported"))}
    out["secondary"] = {"all_sizes_ge_5e-7_any_epoch": {"eligible": zone_elig, "matched_with_zones": zone_hit, "recall": zone_hit / zone_elig if zone_elig else None},
                        "unmatched_events": unmatched, "step_ratio_LAT_over_ref": ratios, "median_step_ratio": float(np.median(ratios)) if ratios else None}
    (b6.t01.RESULTS / "B13-score.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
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
        o = score(sorted(eph.all_targets()))
        print(json.dumps({"primary": o["primary"], "secondary": {k: v for k, v in o["secondary"].items() if k != "step_ratio_LAT_over_ref"}}, indent=1, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
