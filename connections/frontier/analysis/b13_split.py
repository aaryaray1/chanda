"""Split-window folds around J0205+6449's two B13 events: H on the pre-glitch line and on the fitted post-glitch track, for window halves and quarters (post hoc, B13)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b12_posthoc as p12  # noqa: E402
import b13_validation as b13  # noqa: E402

WINDOWS = {0: (59748.0, 59804.0, 59860.0, 59916.0), 1: (60868.0, 60924.0, 60980.0, 61036.0)}


def htest(x: np.ndarray, w: np.ndarray, nus: np.ndarray, nd: float) -> tuple[float, float]:
    z = b6.wz((nus[:, None] * x[None, :] + 0.5 * nd * x[None, :] ** 2) % 1.0, w, 20)
    h = np.max(z - 4 * np.arange(1, 21)[:, None] + 4, axis=0)
    j = int(np.argmax(h))
    return float(h[j]), float(nus[j])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--store", required=True)
    a = ap.parse_args()
    res = json.loads((b6.t01.RESULTS / "B13-J0205+6449.json").read_text())
    ph = json.loads((b6.t01.RESULTS / "B13-posthoc-J0205+6449.json").read_text())
    rows = [sorted(c, key=lambda r: r["mid"]) for c in res["result"]["chain_rows"]]
    wins = {w.mid_nominal: w for w in b13.load(Path(a.store)) if w.side == "post"}
    out = {"target": "J0205+6449", "note": "post hoc; not part of the B13 registration", "events": []}
    for i, ev in enumerate(ph["events"]):
        pre = rows[i][-6:]
        fpre, _ = p12.fit(pre)
        nd_pre = (fpre(pre[-1]["mid"]) - fpre(pre[0]["mid"])) / ((pre[-1]["mid"] - pre[0]["mid"]) * 86400.0)
        st = ev["band_side_step_fit"]; tm = st["step_at_uHz_mjd"]
        fpost = lambda t: fpre(t) + st["dnu_uHz"] * 1e-6 + st["dnudot"] * (t - tm) * 86400.0
        rec = {"between_chains": ev["between_chains"], "post_track": {"dnu_uHz": st["dnu_uHz"], "dnudot": st["dnudot"], "step_at": tm}, "windows": []}
        for mn in WINDOWS[i]:
            w = wins[mn]
            for parts in (2, 4):
                edges = np.quantile(w.x, np.linspace(0, 1, parts + 1))
                for k in range(parts):
                    m = (w.x >= edges[k]) & (w.x <= edges[k + 1])
                    xs, ws = w.x[m], w.w[m]
                    ts = w.tc + float(np.sum(ws * xs) / np.sum(ws)) / 86400.0
                    xc = xs - (ts - w.tc) * 86400.0
                    grid = np.arange(-3e-6, 3e-6 + 1e-12, 5e-8)
                    h0, n0 = htest(xc, ws, fpre(ts) + grid, nd_pre)
                    h1, n1 = htest(xc, ws, fpost(ts) + grid, nd_pre + st["dnudot"])
                    rec["windows"].append({"window": mn, "parts": parts, "piece": k, "span_mjd": [w.tc + edges[k] / 86400.0, w.tc + edges[k + 1] / 86400.0],
                                           "n": int(m.sum()), "H_pre": h0, "H_post": h1, "off_pre_uHz": (n0 - fpre(ts)) * 1e6, "off_post_uHz": (n1 - fpost(ts)) * 1e6})
        out["events"].append(rec)
    (b6.t01.RESULTS / "B13-split-J0205+6449.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    for e in out["events"]:
        print("== event", e["between_chains"], e["post_track"])
        for r in e["windows"]:
            print(f'  {r["window"]:.0f} {r["parts"]}x{r["piece"]} {r["span_mjd"][0]:.1f}-{r["span_mjd"][1]:.1f} n {r["n"]:5d}  H_pre {r["H_pre"]:6.1f}  H_post {r["H_post"]:6.1f}')
    return 0


if __name__ == "__main__":
    sys.exit(main())
