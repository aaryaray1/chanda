"""B8: J1023-5746 after its 2019 glitch. Registered in prereg/B8-j1023-after-2019.md."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6  # noqa: E402
import b6_posthoc as ph6  # noqa: E402

G0 = 58823.0
REF_T, REF_NU, REF_ND = 58638.370, 8.960859156772582, b6.F1 - 5.6e-13
SEARCH, COARSE, DT, Q = 3e-4, 1e-7, 100.0, 2
NUDOTS = tuple(b6.F1 - k * 5e-14 for k in range(-4, 31))
TOL, STEP_MIN, STEP_MAX, ALIASES, ALIAS_W = 3e-6, 4.5e-6, 60e-6, (43.6e-6, 87.2e-6), 3e-6
H_GUIDED = 30.0  # amendment B8-A1: noise reaches H >= 25 in 4.4% of 6-uHz bands, >= 30 in 0.5% (synthetic)
BASE = [b6.INTERVALS[k][1] - b6.INTERVALS[k][0] for k in ["I1", "I2", "I3", "I4", "I5"]]
GU22 = (59685.0, 97.0)
CACHE = b6.t01.HERE.parent / "data" / "b8"
OUT = b6.t01.RESULTS / "B8-results.json"


def nu_ref(t: float) -> float:
    return REF_NU + REF_ND * (t - REF_T) * 86400.0


class Win:
    """One window: the full coarse Z2 grid over (nudot, nu), kept so peaks can be taken from any band (amendment B8-A1)."""

    def __init__(self, t: np.ndarray, w: np.ndarray, side: str, mid_nominal: float, nudots: tuple = NUDOTS):
        self.side, self.mid_nominal, self.w = side, mid_nominal, w
        self.tc = float(np.sum(w * t) / np.sum(w))
        self.x = (t - self.tc) * 86400.0
        self.ref = nu_ref(self.tc)
        self.nudots = nudots
        n = int(round(1.0 / (COARSE * DT))) * Q
        idx = np.floor((self.x - self.x.min()) / DT).astype(int)
        self.steps = np.arange(-int(round(SEARCH / COARSE)), int(round(SEARCH / COARSE)) + 1)
        self.z2 = np.zeros((len(nudots), len(self.steps)))
        for a, nd in enumerate(nudots):
            for m in (1, 2):
                zz = w * np.exp(-2j * np.pi * ((m * (self.ref * self.x + 0.5 * nd * self.x ** 2)) % 1.0))
                b = np.zeros(n, complex)
                np.add.at(b, idx, zz)
                self.z2[a] += np.abs(np.fft.fft(b)[(m * Q * self.steps) % n]) ** 2
        self.z2 *= 2.0 / np.sum(w ** 2)
        self.nus = self.ref + self.steps * COARSE

    def peak(self, lo: float = -np.inf, hi: float = np.inf) -> dict | None:
        band = (self.nus >= lo) & (self.nus <= hi)
        if not band.any():
            return None
        sub = np.where(band[None, :], self.z2, -np.inf)
        a, i = np.unravel_index(int(np.argmax(sub)), sub.shape)
        nd, nu_c = self.nudots[a], float(self.nus[i])
        fine = nu_c + np.arange(-b6.FINE_HALF, b6.FINE_HALF + 1e-15, b6.FINE)
        z = b6.wz((fine[:, None] * self.x[None, :] + 0.5 * nd * self.x[None, :] ** 2) % 1.0, self.w, 20)
        h = np.max(z - 4 * np.arange(1, 21)[:, None] + 4, axis=0)
        j = int(np.argmax(h))
        return {"side": self.side, "mid_nominal": self.mid_nominal, "mid": self.tc, "n": int(len(self.x)), "sumw": float(self.w.sum()),
                "nu": float(fine[j]), "H": float(h[j]), "z2_coarse": float(self.z2[a, i]), "nudot_fold": nd,
                "edge": bool(abs(self.steps[i]) >= len(self.steps) // 2 - 2), "nudot_edge": bool(nd in (self.nudots[0], self.nudots[-1]))}


def measure(ph: dict, t_end: float | None = None, radius: float = 2.0) -> list[Win]:
    sel = ph["theta"] < radius
    t, w = ph["t"][sel], ph["w"][sel]
    t_end = float(t.max()) if t_end is None else t_end
    wins = []
    for k in range(6):
        a, b = G0 - 56.0 * (k + 1), G0 - 56.0 * k
        m = (t >= a) & (t < b)
        if m.sum() >= 50:
            wins.append(Win(t[m], w[m], "pre", (a + b) / 2))
    k = 0
    while G0 + 56.0 * (k + 1) <= t_end:
        a, b = G0 + 56.0 * k, G0 + 56.0 * (k + 1)
        m = (t >= a) & (t < b)
        if m.sum() >= 50:
            wins.append(Win(t[m], w[m], "post", (a + b) / 2))
        k += 1
    return wins


def _pred(chain: list[dict], tm: float) -> float:
    if len(chain) == 1:
        p = chain[0]
        return p["nu"] + p["nudot_fold"] * (tm - p["mid"]) * 86400.0
    p1, p2 = chain[-1], chain[-2]
    return p1["nu"] + (p1["nu"] - p2["nu"]) / (p1["mid"] - p2["mid"]) * (tm - p1["mid"])


def segment(wins: list[Win], hmin: float = b6.HMIN, hg: float = H_GUIDED) -> tuple[list[list[dict]], list[dict], list[dict]]:
    post = sorted([w for w in wins if w.side == "post"], key=lambda w: w.mid_nominal)
    glob = [w.peak() for w in post]
    early = [i for i, w in enumerate(post) if w.mid_nominal - G0 <= 200.0 and glob[i]["H"] >= hmin]
    if not early:
        return [], [], glob
    a = max(early, key=lambda i: glob[i]["H"])
    def guided(i: int, chain: list[dict], lo: float, hi: float) -> dict | None:
        p = _pred(chain, post[i].tc)
        r = post[i].peak(p + lo, p + hi)
        return r if r is not None and r["H"] >= hg else None
    back = [glob[a]]
    for i in range(a - 1, -1, -1):
        r = guided(i, back, -TOL, TOL)
        if r is not None:
            back.append(r)
    chains, glitches, chain, i = [sorted(back, key=lambda r: r["mid"])], [], [glob[a]], a + 1
    while i < len(post):
        r = guided(i, chain, -TOL, TOL)
        if r is not None:
            chain.append(r); chains[-1].append(r); i += 1; continue
        cand = None
        if i + 2 < len(post):
            bands = [(STEP_MIN, STEP_MAX)]
            for al in ALIASES:
                bands = [bb for lo, hi in bands for bb in ((lo, min(hi, al - ALIAS_W)), (max(lo, al + ALIAS_W), hi)) if bb[0] < bb[1]]
            for lo, hi in bands:
                r = guided(i, chain, lo, hi)
                if r is not None and (cand is None or r["H"] > cand["H"]):
                    cand = r
        if cand is not None:
            d = cand["nu"] - _pred(chain, cand["mid"])
            conf = [guided(j, chain, d - 12e-6, d + 3e-6) for j in (i + 1, i + 2)]
            if all(c is not None for c in conf):
                ta, tr = chain[-1]["mid_nominal"], cand["mid_nominal"]
                glitches.append({"t_g": (ta + tr) / 2, "half_width": (tr - ta) / 2, "step_hz": float(d)})
                chain = [cand]
                chains.append([cand])
        i += 1
    return [sorted({id(r): r for r in c}.values(), key=lambda r: r["mid"]) for c in chains], glitches, glob


def fit_t0(pre: list[dict], post: list[dict], tg: float) -> dict:
    out = {"n_pre": len(pre), "n_post": len(post)}
    if len(pre) < 2 or len(post) < 5:
        return out | {"t0": None, "reason": "too few tracked windows"}
    tp = np.array([(r["mid"] - tg) * 86400.0 for r in pre]); npre = np.array([r["nu"] for r in pre])
    nd_pre = float(np.polyfit(tp, npre - npre.mean(), 1)[0])
    tq = np.array([(r["mid"] - tg) * 86400.0 for r in post]); nq = np.array([r["nu"] for r in post])
    c = np.polyfit(tq, nq - nq.mean(), 2)
    nd_post, ndd = float(c[1]), float(2 * c[0])
    return out | {"nudot_pre": nd_pre, "nudot_post": nd_post, "nuddot": ndd, "t0": (nd_pre - nd_post) / ndd / 86400.0 if ndd > 0 else None}


def analyse(wins: list[Win]) -> dict:
    pre_tracked = ph6.track([w.peak() for w in wins if w.side == "pre"])
    chains, glitches, glob = segment(wins)
    rows = [r for c in chains for r in c] + pre_tracked
    starts = [G0] + [g["t_g"] for g in glitches]
    prev_windows = [pre_tracked] + chains[:-1]
    t_end = max(w.mid_nominal for w in wins if w.side == "post") + 28.0
    base, ivs = list(BASE), []
    for k, (ts, chain, prev) in enumerate(zip(starts, chains, prev_windows)):
        nxt = starts[k + 1] if k + 1 < len(starts) else None
        pre = [r for r in prev if -150.0 <= r["mid_nominal"] - ts <= -7.0]
        post = [r for r in chain if 60.0 <= r["mid_nominal"] - ts <= 400.0]
        f = fit_t0(pre, post, ts)
        full = fit_t0(pre, [r for r in chain if r["mid_nominal"] - ts >= 60.0], ts)
        b = float(math.exp(np.mean(np.log(base))))
        iv = {"label": f"J{6 + k}", "start": ts, "next": nxt, "censored": nxt is None, "baseline": b, "fit": f, "full_fit": full,
              "t0": f.get("t0"), "t0_full": full.get("t0")}
        if nxt is not None:
            t_obs = nxt - ts
            iv |= {"t_obs": t_obs, "e_b": abs(math.log(b / t_obs))}
            if f.get("t0"):
                iv |= {"e_m": abs(math.log(f["t0"] / t_obs)), "win": abs(math.log(f["t0"] / t_obs)) < iv["e_b"], "early": f["t0"] < t_obs}
            end = [r for r in chain if r["mid_nominal"] - ts >= t_obs - 150.0]
            if len(end) >= 2 and full.get("nudot_pre") is not None:
                tt = np.array([(r["mid"] - ts) * 86400.0 for r in end]); nn = np.array([r["nu"] for r in end])
                slope = float(np.polyfit(tt, nn - nn.mean(), 1)[0])
                iv["end_share"] = (slope - full["nudot_pre"]) / abs(full["nudot_post"] - full["nudot_pre"])
                iv["end_n"] = len(end)
            base.append(t_obs)
        else:
            t_data = t_end - ts
            iv |= {"t_data": t_data}
            if f.get("t0"):
                iv |= {"e_m_lower": math.log(t_data / f["t0"]) if t_data > f["t0"] else None,
                       "miss_if_censored": bool(t_data > f["t0"] and math.log(t_data / f["t0"]) > abs(math.log(b / t_data)))}
        ivs.append(iv)
    done = [x for x in ivs if "e_m" in x]
    wins_n = sum(x["win"] for x in done)
    n = len(done)
    med = float(np.median([x["e_m"] for x in done])) if done else None
    a = "not testable" if n == 0 else ("supported" if wins_n >= 0.75 * n and med < 0.10 else ("not supported" if wins_n <= n / 3 else "inconclusive"))
    meas = [x for x in ivs if "end_share" in x]
    held = sum(x["end_share"] >= -0.10 for x in meas)
    bv = "not testable" if len(meas) < 2 else ("supported" if held == len(meas) else ("refuted" if held < len(meas) / 2 else "inconclusive"))
    t1 = glitches[0]["t_g"] if glitches else None
    gz = {"t_g1": t1, "z": (t1 - GU22[0]) / GU22[1] if t1 else None, "hit": bool(t1 and abs(t1 - GU22[0]) <= 2 * GU22[1]),
          "miss_if_none": (t_end > GU22[0] + 2 * GU22[1]) if t1 is None else None}
    return {"glitches": glitches, "intervals": ivs, "wins": wins_n, "n_scored": n, "median_e_m": med, "H_B8a": a, "global_peaks": glob, "tracked": rows,
            "end_state": {"held": held, "of": len(meas)}, "H_B8b": bv, "gu22": gz,
            "chains": [[round(r["mid_nominal"] - G0) for r in c] for c in chains], "pre_tracked": [round(r["mid_nominal"] - G0) for r in pre_tracked]}


def synthetic(seed: int, t2: float = 700.0) -> dict:
    rng = np.random.default_rng(seed)
    t0_mjd, t1_mjd = G0 - 340.0, G0 + 900.0
    gl = [(G0, 20e-6, -4e-13), (G0 + t2, 25e-6, -4e-13)]
    ndd = 5e-21
    nd0 = b6.F1 - 4e-13
    def phase(t):
        x = (t - REF_T) * 86400.0
        p = REF_NU * x + 0.5 * nd0 * x ** 2
        for tg, dn, dnd in gl:
            y = np.clip((t - tg) * 86400.0, 0, None)
            p = p + dn * y + 0.5 * dnd * y ** 2 + ndd * y ** 3 / 6.0
        return p
    span = t1_mjd - t0_mjd
    n_bg, n_sig = int(110 * span), int(6 * span)
    tb = rng.uniform(t0_mjd, t1_mjd, n_bg)
    ts = []
    while sum(len(x) for x in ts) < n_sig:
        c = rng.uniform(t0_mjd, t1_mjd, 4 * n_sig)
        p = phase(c) % 1.0
        prof = np.exp(8 * (np.cos(2 * np.pi * (p - 0.3)) - 1)) * 0.6 + np.exp(8 * (np.cos(2 * np.pi * (p - 0.75)) - 1)) * 0.4
        ts.append(c[rng.uniform(0, 1, len(c)) < prof])
    tsig = np.concatenate(ts)[:n_sig]
    t = np.concatenate([tb, tsig])
    w = np.concatenate([rng.uniform(0, 1, n_bg) ** 3, rng.uniform(0.3, 1, n_sig)])
    o = np.argsort(t)
    return {"t": t[o], "w": w[o], "theta": np.zeros(len(t)), "true_t0": 4e-13 / ndd / 86400.0, "true_glitches": [g[0] for g in gl]}


def selftest(seed: int, t2: float = 700.0) -> bool:
    ph = synthetic(seed, t2)
    wins = measure(ph)
    res = analyse(wins)
    gl = res["glitches"]
    det = [g for g in gl if any(abs(g["t_g"] - tg) <= g["half_width"] + 1e-9 for tg in ph["true_glitches"][1:])]
    false = [g for g in gl if not any(abs(g["t_g"] - tg) <= g["half_width"] + 1e-9 for tg in ph["true_glitches"][1:])]
    t0 = res["intervals"][0]["t0"]
    ok_t0 = t0 is not None and abs(t0 / ph["true_t0"] - 1) <= 0.15
    post_h = [r["H"] for r in res["global_peaks"]]
    print(f"seed {seed}: windows {len(wins)}, post H median {np.median(post_h):.1f}, glitches {[(round(g['t_g'] - G0), g['half_width'], round(g['step_hz'] * 1e6, 1)) for g in gl]},"
          f" t0 {t0 and round(t0)} (true {ph['true_t0']:.0f}), chains {res['chains']}", flush=True)
    return len(det) == 1 and not false and ok_t0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=["selftest", "measure", "score"])
    ap.add_argument("--query", nargs="*")
    ap.add_argument("--seeds", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    ap.add_argument("--t2", type=float, default=560.0)
    ap.add_argument("--store", default=str(CACHE / "windows.pkl"), help="where the per-window coarse grids are kept (large; not committed)")
    a = ap.parse_args()
    if a.cmd == "selftest":
        ok = [selftest(s, a.t2) for s in a.seeds]
        print("selftest", "OK" if all(ok) else "FAILED", ok)
        return 0 if all(ok) else 1
    CACHE.mkdir(parents=True, exist_ok=True)
    if a.cmd == "measure":
        ph = b6.photons([Path(q) for q in a.query])
        print("photons", len(ph["t"]), "span", round(ph["t"].min(), 1), round(ph["t"].max(), 1), flush=True)
        wins = measure(ph)
        import pickle
        Path(a.store).write_bytes(pickle.dumps([(w.side, w.mid_nominal, w.tc, w.x, w.w, w.ref, w.z2) for w in wins]))
        print("windows", len(wins), flush=True)
        return 0
    import pickle
    wins = []
    for side, mn, tc, x, ww, ref, z2 in pickle.loads(Path(a.store).read_bytes()):
        o = Win.__new__(Win)
        o.side, o.mid_nominal, o.tc, o.x, o.w, o.ref, o.z2, o.nudots = side, mn, tc, x, ww, ref, z2, NUDOTS
        o.steps = np.arange(-int(round(SEARCH / COARSE)), int(round(SEARCH / COARSE)) + 1)
        o.nus = o.ref + o.steps * COARSE
        wins.append(o)
    res = analyse(wins)
    OUT.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("intervals", "global_peaks", "tracked")}, default=float))
    glob = res["global_peaks"]
    print("post H (global) median", round(float(np.median([r["H"] for r in glob])), 1), "| tracked", len(res["tracked"]), "| nu edge", sum(r["edge"] for r in glob), "| nudot edge", sum(r["nudot_edge"] for r in glob))
    for iv in res["intervals"]:
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in iv.items() if k not in ("fit", "full_fit")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
