"""Earth-Mars transfer windows 2026-2042: Lambert porkchops on JPL Horizons ephemerides."""
import argparse
import json
import math
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np

MU_SUN = 1.32712440018e11
MU_E, R_E = 398600.4418, 6378.137
MU_M, R_M = 42828.37, 3396.19
EPS = math.radians(84381.448 / 3600)
POLE = np.array([0.0, -math.sin(EPS), math.cos(EPS)])
JD0, JD1 = 2460800.5, 2468400.5
DAY = 86400.0
ROOT = Path(__file__).resolve().parents[1]


def horizons(body: str, cache: Path) -> np.ndarray:
    path = cache / f"helio_{body}_{int(JD0)}_{int(JD1)}.csv"
    if not path.exists():
        q = {"format": "text", "COMMAND": f"'{body}'", "EPHEM_TYPE": "'VECTORS'", "CENTER": "'500@10'", "START_TIME": f"'JD {JD0}'",
             "STOP_TIME": f"'JD {JD1}'", "STEP_SIZE": "'1 d'", "VEC_TABLE": "'2'", "REF_PLANE": "'FRAME'", "OUT_UNITS": "'KM-S'",
             "CSV_FORMAT": "'YES'", "VEC_CORR": "'NONE'", "TIME_TYPE": "'TDB'"}
        url = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "chanda-physics-agent"}), timeout=180) as r:
            text = r.read().decode()
        cache.mkdir(parents=True, exist_ok=True)
        path.write_text(text.split("$$SOE")[1].split("$$EOE")[0].strip() + "\n", encoding="utf-8")
    rows = [ln.split(",") for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    return np.array([[float(r[0])] + [float(v) for v in r[2:8]] for r in rows])


def stumpff(z):
    c, s = np.empty_like(z), np.empty_like(z)
    p, n, o = z > 1e-8, z < -1e-8, np.abs(z) <= 1e-8
    sp, sn = np.sqrt(z[p]), np.sqrt(-z[n])
    c[p], s[p] = (1 - np.cos(sp)) / z[p], (sp - np.sin(sp)) / sp**3
    c[n], s[n] = (np.cosh(sn) - 1) / (-z[n]), (np.sinh(sn) - sn) / sn**3
    c[o], s[o] = 0.5, 1 / 6
    return c, s


def lambert(r1, r2, tof, mu=MU_SUN, iters=80):
    n1, n2 = np.linalg.norm(r1, axis=-1), np.linalg.norm(r2, axis=-1)
    cosd = np.clip(np.sum(r1 * r2, axis=-1) / (n1 * n2), -1, 1)
    prograde = np.cross(r1, r2) @ POLE >= 0
    dth = np.where(prograde, np.arccos(cosd), 2 * np.pi - np.arccos(cosd))
    a = np.sin(dth) * np.sqrt(n1 * n2 / (1 - cosd))

    def t_of(z):
        c, s = stumpff(z)
        y = n1 + n2 + a * (z * s - 1) / np.sqrt(c)
        ok = y > 0
        yy = np.where(ok, y, 1.0)
        t = (np.sqrt(yy / c) ** 3 * s + a * np.sqrt(yy)) / math.sqrt(mu)
        return np.where(ok, t, -np.inf), y

    lo, hi = np.full_like(tof, -60.0), np.full_like(tof, 4 * np.pi**2 - 1e-6)
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        t, _ = t_of(mid)
        low = t < tof
        lo, hi = np.where(low, mid, lo), np.where(low, hi, mid)
    z = 0.5 * (lo + hi)
    _, y = t_of(z)
    f, g, gd = 1 - y / n1, a * np.sqrt(np.maximum(y, 0) / mu), 1 - y / n2
    v1 = (r2 - f[..., None] * r1) / g[..., None]
    v2 = (gd[..., None] * r2 - r1) / g[..., None]
    return v1, v2, dth


def depart_dv(vinf, r_peri):
    return np.sqrt(vinf**2 + 2 * MU_E / r_peri) - np.sqrt(MU_E / r_peri)


def capture_dv(vinf, mu, r_body, h_peri, h_apo):
    rp, ra = r_body + h_peri, r_body + h_apo
    return np.sqrt(vinf**2 + 2 * mu / rp) - np.sqrt(mu * (2 / rp - 2 / (rp + ra)))


def cal(jd):
    z = int(jd + 0.5)
    f = jd + 0.5 - z
    al = int((z - 1867216.25) / 36524.25)
    b = z + 1 + al - al // 4 + 1524
    c = int((b - 122.1) / 365.25)
    d = int(365.25 * c)
    e = int((b - d) / 30.6001)
    day = b - d - int(30.6001 * e) + f
    mon = e - 1 if e < 14 else e - 13
    yr = c - 4716 if mon > 2 else c - 4715
    return f"{yr:04d}-{mon:02d}-{int(day):02d}"


def grid(dep, arr, t_dep, tofs):
    jd = dep[:, 0]
    i = np.searchsorted(jd, t_dep)
    tl, tt = np.meshgrid(t_dep, tofs, indexing="ij")
    ia = np.searchsorted(arr[:, 0], tl + tt)
    keep = ia < len(arr)
    ia = np.minimum(ia, len(arr) - 1)
    r1, vp1 = dep[i][:, None, 1:4].repeat(len(tofs), 1), dep[i][:, None, 4:7].repeat(len(tofs), 1)
    r2, vp2 = arr[ia][..., 1:4], arr[ia][..., 4:7]
    v1, v2, dth = lambert(r1, r2, tt * DAY)
    vi1, vi2 = v1 - vp1, v2 - vp2
    c3 = np.sum(vi1**2, -1)
    vinf2 = np.linalg.norm(vi2, axis=-1)
    dla = np.degrees(np.arcsin(vi1[..., 2] / np.sqrt(c3)))
    return dict(tl=tl, tt=tt, c3=np.where(keep, c3, np.inf), vinf2=np.where(keep, vinf2, np.inf), dla=dla, typ=np.where(dth < np.pi, 1, 2))


def windows(dep, arr, start_jd, end_jd, synodic):
    out, t = [], start_jd
    tofs = np.arange(90.0, 451.0, 1.0)
    coarse = np.arange(start_jd, end_jd, 4.0)
    g = grid(dep, arr, coarse, np.arange(120.0, 401.0, 10.0))
    best = np.min(g["c3"], axis=1)
    centres = []
    for k in range(len(coarse)):
        lo, hi = max(0, k - int(0.3 * synodic / 4)), min(len(coarse), k + int(0.3 * synodic / 4) + 1)
        if np.isfinite(best[k]) and best[k] == best[lo:hi].min() and best[k] < 60:
            centres.append(coarse[k])
    for c in centres:
        out.append(grid(dep, arr, np.arange(c - 90, c + 91, 1.0), tofs))
    return out


def summarise(g, leg):
    s = {}
    for typ in (1, 2):
        m = np.where(g["typ"] == typ, g["c3"], np.inf)
        k = np.unravel_index(np.argmin(m), m.shape)
        s[f"min_c3_type{typ}"] = dict(launch=cal(g["tl"][k]), tof_d=float(g["tt"][k]), c3=round(float(g["c3"][k]), 2),
                                    vinf_arr=round(float(g["vinf2"][k]), 2), dla_deg=round(float(g["dla"][k]), 1))
    vinf1 = np.sqrt(g["c3"])
    if leg == "earth-mars":
        dv = depart_dv(vinf1, R_E + 400.0) + capture_dv(g["vinf2"], MU_M, R_M, 250.0, 33793.0)
    else:
        dv = capture_dv(vinf1, MU_M, R_M, 250.0, 33793.0)
    s["caps"] = {}
    for cap in (120, 150, 180, 210, 240, 270, 400):
        m = np.where(g["tt"] <= cap, dv, np.inf)
        k = np.unravel_index(np.argmin(m), m.shape)
        s["caps"][str(cap)] = dict(launch=cal(g["tl"][k]), launch_jd=float(g["tl"][k]), tof_d=float(g["tt"][k]), c3=round(float(g["c3"][k]), 2),
                                   vinf_arr=round(float(g["vinf2"][k]), 2), dv_total=round(float(dv[k]), 3))
    return s


def conjunction(res, caps=("150", "180", "210", "240", "270", "400")):
    out = []
    for w in res["earth_to_mars"]:
        for c in caps:
            o = w["caps"][c]
            arrive = o["launch_jd"] + o["tof_d"]
            back = [r["caps"][c] for r in res["mars_to_earth"] if r["caps"][c]["launch_jd"] > arrive + 200]
            if not back:
                continue
            b = min(back, key=lambda r: r["launch_jd"])
            out.append(dict(depart=o["launch"], cap_d=int(c), out_d=o["tof_d"], stay_d=round(b["launch_jd"] - arrive), back_d=b["tof_d"],
                            total_d=round(b["launch_jd"] + b["tof_d"] - o["launch_jd"]), cruise_d=o["tof_d"] + b["tof_d"],
                            dv_out=o["dv_total"], dv_back=b["dv_total"], dv_total=round(o["dv_total"] + b["dv_total"], 2),
                            vinf_mars_arr=o["vinf_arr"], vinf_earth_arr=b["vinf_arr"],
                            v_entry_earth=round(math.sqrt(b["vinf_arr"] ** 2 + 2 * MU_E / (R_E + 125.0)), 2),
                            v_entry_mars=round(math.sqrt(o["vinf_arr"] ** 2 + 2 * MU_M / (R_M + 125.0)), 2),
                            return_jd=b["launch_jd"] + b["tof_d"], depart_jd=o["launch_jd"]))
    return out


def run(a):
    cache = Path(a.cache)
    e, m = horizons("399", cache), horizons("499", cache)
    res = {"frame": "ICRF equatorial, heliocentric (Sun body centre), JPL Horizons, TDB",
           "mu_sun": MU_SUN, "dv_model": "Earth departure from 400 km circular LEO; Mars capture into and departure from a 250 x 33,793 km (1-sol) orbit; impulsive single burns; Earth return by direct entry (no burn); Mars-to-Earth dv_total is the Mars departure burn only",
           "earth_to_mars": [], "mars_to_earth": []}
    for g in windows(e, m, 2461040.5, 2467000.5, 780):
        res["earth_to_mars"].append(summarise(g, "earth-mars"))
    for g in windows(m, e, 2461040.5, 2467900.5, 780):
        res["mars_to_earth"].append(summarise(g, "mars-earth"))
    res["conjunction_class"] = conjunction(res)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    for leg in ("earth_to_mars", "mars_to_earth"):
        print(leg)
        for w in res[leg]:
            t1, t2, c = w["min_c3_type1"], w["min_c3_type2"], w["caps"]
            print(f"  I {t1['launch']} {t1['tof_d']:.0f}d C3 {t1['c3']:6.2f} vinf {t1['vinf_arr']:5.2f} DLA {t1['dla_deg']:6.1f} | II {t2['launch']} {t2['tof_d']:.0f}d C3 {t2['c3']:6.2f} vinf {t2['vinf_arr']:5.2f} | "
                  + " ".join(f"{k}d:{v['dv_total']:.2f}" for k, v in c.items()))
    print("conjunction class (cap on each leg's TOF): depart, out/stay/back days, total days, dv total")
    for m in res["conjunction_class"]:
        print(f"  {m['depart']} cap {m['cap_d']:3d}: {m['out_d']:.0f}/{m['stay_d']}/{m['back_d']:.0f} = {m['total_d']} d, cruise {m['cruise_d']:.0f} d, dv {m['dv_out']:.2f}+{m['dv_back']:.2f} = {m['dv_total']:.2f} km/s, entry Mars {m['v_entry_mars']:.1f} Earth {m['v_entry_earth']:.1f} km/s")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", default=str(ROOT / "results" / "S-mars-windows.json"))
    run(ap.parse_args())
