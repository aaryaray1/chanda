"""S6b: is the sunspot trend or the heliospheric current-sheet tilt the better 12-month predictor of monthly phi (Usoskin 2017)?"""
import argparse
import json
import math
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s6_monthly as s6

ROOT = Path(__file__).resolve().parents[1]
URL = "http://wso.stanford.edu/Tilts.html"
HORIZONS = (12, 6, 24)


def fetch():
    with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "chanda-physics-agent"}), timeout=120) as r:
        (ROOT / "data/s" / f"wso-tilts-{date.today().isoformat()}.html").write_bytes(r.read())


def parse_tilts(path: Path, end_month: bool = False) -> dict:
    from datetime import timedelta
    rows = {}
    for ln in re.sub(r"<[^>]+>", " ", path.read_text(encoding="latin-1", errors="replace")).splitlines():
        m = re.search(r"CR\s*(\d{4})\s+(\d{4}):(\d{2}):(\d{2})\s+\d+h\s+((?:-?\d+(?:\.\d+)?\s+){5}-?\d+(?:\.\d+)?)", ln)
        if m:
            v = [float(x) for x in m.group(5).split()]
            d0 = date(int(m.group(2)), int(m.group(3)), int(m.group(4)))
            if end_month:
                d0 = d0 + timedelta(days=27.2753)
            rows[(d0.year, d0.month)] = rows.get((d0.year, d0.month), []) + [v]
    out = {}
    for k, vs in rows.items():
        a = np.mean(np.array(vs), axis=0)
        out[s6.idx(*k)] = dict(R_av=a[0], L_av=a[3])
    return out


def run(a):
    P, S, i0, i1, mx = s6.build()
    T = parse_tilts(sorted((ROOT / "data/s").glob("wso-tilts-*.html"))[-1], end_month=(a.map == "end"))
    col = a.tilt
    tm = {k: v[col] for k, v in T.items()}
    def f(t):
        g = s6.feats(P, S, t)
        if g is None or any(k not in tm for k in range(t - 23, t + 1)):
            return None
        g["t12"] = float(np.mean([tm[k] for k in range(t - 11, t + 1)])); g["t12b"] = float(np.mean([tm[k] for k in range(t - 23, t - 11)]))
        return g
    F = {u: f(u) for u in range(i0, i1 + 1)}
    cols = {"MS": ("phi3", "r12", "r12b"), "MT": ("phi3", "t12", "t12b"), "MST": ("phi3", "r12", "r12b", "t12", "t12b")}
    rng = np.random.default_rng(s6.SEED)
    out = dict(registered="prereg/S6b-tilt-vs-sunspots.md", tilt_column=col, n_tilt_months=len(tm), horizons={})
    for h in HORIZONS:
        recs = []
        for t in range(i0, i1 - h + 1):
            ft = F.get(t)
            if ft is None or (t + h) not in P:
                continue
            train = [(F[u], P[u + h]) for u in range(i0, t - h + 1) if F.get(u) is not None and (u + h) in P]
            if len(train) < s6.MIN_TRAIN:
                continue
            y = np.array([v for _, v in train]); obs = P[t + h]
            rec = {"issue": t}
            for name, cs in cols.items():
                X = np.array([[1] + [g[c] for c in cs] for g, _ in train])
                beta, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ beta
                sd = math.sqrt(float(res @ res) / (len(y) - X.shape[1]))
                mu = float(np.array([1] + [ft[c] for c in cs]) @ beta)
                rec[name] = (mu, s6.crps(mu, sd, obs))
            e = np.array([g["phi"] - v for g, v in train]); sdp = math.sqrt(float(np.mean(e ** 2)))
            rec["P"] = (ft["phi"], s6.crps(ft["phi"], sdp, obs)); rec["obs"] = obs
            recs.append(rec)
        res_h = dict(n=len(recs), first=divmod(recs[0]["issue"], 12), last=divmod(recs[-1]["issue"], 12),
                     mean_crps={k: float(np.mean([r[k][1] for r in recs])) for k in ("MS", "MT", "MST", "P")})
        for x, y_ in (("MS", "MT"), ("MST", "MS"), ("MT", "P"), ("MS", "P"), ("MST", "MT")):
            d = np.array([r[x][1] - r[y_][1] for r in recs])
            res_h[f"{x}-{y_}"] = dict(mean=float(d.mean()), ci=s6.bboot(d, rng), wins=int((d < 0).sum()))
        out["horizons"][str(h)] = res_h
    Path(a.out).write_text(json.dumps(out, indent=1, default=list) + "\n", encoding="utf-8")
    for h, v in out["horizons"].items():
        print(h, json.dumps(v, default=list))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("fetch")
    r = sub.add_parser("run"); r.add_argument("--tilt", default="L_av", choices=("L_av", "R_av")); r.add_argument("--map", default="start", choices=("start", "end"))
    r.add_argument("--out", default=str(ROOT / "results" / "S6b-tilt-vs-sunspots.json"))
    a = ap.parse_args()
    fetch() if a.cmd == "fetch" else run(a)
