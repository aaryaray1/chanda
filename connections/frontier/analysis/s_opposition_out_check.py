"""S0c check: re-propagates the reported 500- and 600-day options (30-day stay) with RK4 under solar gravity; usage: s_opposition_out_check.py <ephem cache> <S0c json>."""
import json, sys
import numpy as np
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import s_trajectories as st, s_opposition as so
cache = __import__("pathlib").Path(sys.argv[1])
e, m, v = st.horizons("399", cache), st.horizons("499", cache), st.horizons("299", cache)
J = json.load(open(sys.argv[2]))
def rk4(r, vv, days):
    h = 0.02 * st.DAY; n = int(round(days * st.DAY / h)); y = np.r_[r, vv]; rmin = np.linalg.norm(r)
    f = lambda y: np.r_[y[3:], -st.MU_SUN * y[:3] / np.linalg.norm(y[:3]) ** 3]
    for _ in range(n):
        k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3); y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        rmin = min(rmin, np.linalg.norm(y[:3]))
    return y[:3], rmin / so.AU
for mi in J["missions"]:
    for key in ("stay30_cap500", "stay30_cap600"):
        b = mi["outbound_swingby"].get(key)
        if not b: continue
        t0, A, B, S, C = b["depart_jd"], b["earth_venus_d"], b["venus_mars_d"], b["stay_d"], b["back_d"]
        rows = []
        rp_list = []
        for (p, q, ta, tof) in ((e, v, t0, A), (v, m, t0 + A, B), (m, e, t0 + A + B + S, C)):
            w1, w2, r1, v1, r2 = so.legs(p, q, np.array([ta]), np.array([tof]))
            rf, rmin = rk4(r1[0], v1[0], tof)
            rows.append((np.linalg.norm(rf - r2[0]), rmin, np.linalg.norm(w1[0]), np.linalg.norm(w2[0])))
        _, w2a, *_ = so.legs(e, v, np.array([t0]), np.array([A])); u1, *_ = so.legs(v, m, np.array([t0 + A]), np.array([B]))
        vin, vout = np.linalg.norm(w2a[0]), np.linalg.norm(u1[0]); turn = np.degrees(np.arccos(np.dot(w2a[0], u1[0]) / vin / vout))
        ok, dfb = so.flyby(w2a, u1)
        print(mi["window"], key, b["depart"], f"miss_km={[round(r[0]) for r in rows]} rmin_int={[round(r[1],3) for r in rows]} json_rmin={b['perihelion_au']} vinfE={rows[0][2]:.2f} vinfV in/out={vin:.2f}/{vout:.2f} turn={turn:.1f} dfb={dfb[0]:.2f} vinfM arr={rows[1][3]:.2f} vinfM dep={rows[2][2]:.2f}")
