"""Builds the Zenodo data files and Figure 1 (SVG/HTML) for the six-glitch note from the committed B15-B17 results."""
from __future__ import annotations

import csv
import json
import math
from datetime import date, timedelta
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"
OUT = HERE / "zenodo"
F0 = {"J1418-6058": 9.039440439544439, "J1826-1256": 9.069333009633965, "J1044-5737": 7.191822697740281}
NAME = {"J1418-6058": "PSR J1418−6058", "J1826-1256": "PSR J1826−1256", "J1044-5737": "PSR J1044−5737"}
EVENTS = [
    ("J1418-6058", "window", 58208.0, 58320.0, None, 13.17, None, None, None, "B17 registered detection; coherent fit not connected"),
    ("J1418-6058", "coherent", 58848.11, 58848.11, 1.3, 0.02, None, None, None, "B15 detection; B16 phase-coherent epoch"),
    ("J1044-5737", "coherent", 58923.6, 58923.6, 3.1, 0.03, None, None, None, "B15 detection; B16 phase-coherent epoch; faint pulsar"),
    ("J1418-6058", "coherent", 59726.85, 59726.85, 2.5, 0.04, None, None, None, "B15 detection; B16 phase-coherent epoch"),
    ("J1826-1256", "window", 60000.0, 60112.0, None, 21.12, None, None, None, "B15 registered detection; coherent fit not connected"),
    ("J1418-6058", "window", 60392.0, 60504.0, None, 16.51, None, None, None, "B15 registered detection; post hoc coherent fit suggests MJD ~60447"),
]


def ymd(mjd: float) -> str:
    return (date(1858, 11, 17) + timedelta(days=math.floor(mjd))).isoformat()


def coherent() -> dict:
    out = {}
    for t in F0:
        for e in json.loads((RES / f"B16-run-{t}.json").read_text()):
            out[(t, round(e["tg"], 2))] = e
    return out


def tracks() -> dict:
    rows = {}
    for t in F0:
        r = json.loads((RES / f"B15-{t}.json").read_text())["result"]["chain_rows"]
        rows[t] = [(x["mid"], x["nu"], x["H"], "B15", i) for i, ch in enumerate(r) for x in ch]
    b17 = json.loads((RES / "B17-J1418-6058.json").read_text())["result"]["chain_rows"]
    rows["J1418-6058"] = [(x["mid"], x["nu"], x["H"], "B17", i) for i, ch in enumerate(b17) for x in ch if x["mid"] < 58600.0] + rows["J1418-6058"]
    return {t: sorted(v) for t, v in rows.items()}


def write_tables(tr: dict, co: dict) -> list:
    ev = []
    for t, kind, lo, hi, err, dhz, *_ , note in EVENTS:
        f0 = F0[t]
        if kind == "coherent":
            e = co[(t, round(lo, 2))]
            dnu, dnu_err, dfr = e["dnu"] * 1e6, dhz, e["dnud_over_nud"]
        else:
            dnu, dnu_err, dfr = dhz, None, None
        ev.append({"pulsar": "PSR " + t, "epoch_mjd": lo if kind == "coherent" else None, "epoch_err_d_68": err, "range_mjd_lo": lo, "range_mjd_hi": hi,
                   "date_utc": ymd(lo) if kind == "coherent" else f"{ymd(lo)} to {ymd(hi)}", "dnu_uHz": round(dnu, 3), "dnu_err_uHz": None if dnu_err is None else round(dnu_err, 3),
                   "dnu_over_nu": float(f"{dnu * 1e-6 / f0:.3e}"), "dnudot_over_nudot": None if dfr is None else round(dfr, 4), "epoch_basis": kind, "note": note})
    with open(OUT / "glitches.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ev[0])); w.writeheader(); w.writerows(ev)
    with open(OUT / "frequency_tracks.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["pulsar", "mjd_mid", "nu_hz", "H_test", "search", "chain"])
        for t, v in tr.items():
            for m, nu, h, s, c in v:
                w.writerow(["PSR " + t, f"{m:.4f}", f"{nu:.10f}", f"{h:.1f}", s, c])
    return ev


def figure(tr: dict) -> str:
    W, PH, L, R, T, G = 760, 190, 74, 18, 34, 40
    H = T + 3 * PH + 2 * G + 44
    x0, x1 = 57750.0, 61400.0
    X = lambda m: L + (m - x0) / (x1 - x0) * (W - L - R)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    first_event = {"J1418-6058": 58208.0, "J1826-1256": 60000.0, "J1044-5737": 58824.0}
    for k, t in enumerate(["J1418-6058", "J1826-1256", "J1044-5737"]):
        top = T + k * (PH + G)
        v = tr[t]
        m = np.array([r[0] for r in v]); nu = np.array([r[1] for r in v])
        pre = m < first_event[t]
        c = np.polyfit(m[pre] - 58600.0, nu[pre], 1)
        res = (nu - np.polyval(c, m - 58600.0)) * 1e6
        lo, hi = math.floor((res.min() - 4) / 10) * 10, math.ceil((res.max() + 4) / 10) * 10
        Y = lambda y: top + PH - (y - lo) / (hi - lo) * PH
        s.append(f'<text x="{L}" y="{top - 9}" font-size="13" font-weight="600" fill="#0b0b0b">{NAME[t]}</text>')
        step = 10 if hi - lo <= 60 else 20
        for y in range(int(lo), int(hi) + 1, step):
            s.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(y):.1f}" y2="{Y(y):.1f}" stroke="#e6e5e1" stroke-width="1"/>')
            s.append(f'<text x="{L - 6}" y="{Y(y) + 4:.1f}" font-size="11" text-anchor="end" fill="#52514e">{str(y).replace("-", "\u2212")}</text>')
        if m.min() > 58500:
            s.append(f'<rect x="{X(x0):.1f}" y="{top}" width="{X(58600) - X(x0):.1f}" height="{PH}" fill="#f3f2ef"/>')
            s.append(f'<text x="{(X(x0) + X(58600)) / 2:.1f}" y="{top + PH / 2 + 4:.1f}" font-size="11" text-anchor="middle" fill="#52514e">not searched</text>')
        for et, kind, a, b, *_ in EVENTS:
            if et != t:
                continue
            if kind == "window":
                s.append(f'<rect x="{X(a):.1f}" y="{top}" width="{X(b) - X(a):.1f}" height="{PH}" fill="#d9d8d3" opacity="0.6"/>')
            else:
                s.append(f'<line x1="{X(a):.1f}" x2="{X(a):.1f}" y1="{top}" y2="{top + PH}" stroke="#52514e" stroke-width="1.5" stroke-dasharray="4 3"/>')
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{top + PH}" y2="{top + PH}" stroke="#8a8984" stroke-width="1"/>')
        for xm, y in zip(m, res):
            s.append(f'<circle cx="{X(xm):.1f}" cy="{Y(y):.1f}" r="3.2" fill="#2a78d6" stroke="#ffffff" stroke-width="1"/>')
        for yr in range(2018, 2027):
            xm = (date(yr, 1, 1) - date(1858, 11, 17)).days
            s.append(f'<line x1="{X(xm):.1f}" x2="{X(xm):.1f}" y1="{top + PH}" y2="{top + PH + 4}" stroke="#8a8984"/>')
            if k == 2:
                s.append(f'<text x="{X(xm):.1f}" y="{top + PH + 18}" font-size="11" text-anchor="middle" fill="#52514e">{yr}</text>')
    mid = T + (3 * PH + 2 * G) / 2
    s.append(f'<text transform="translate(18,{mid:.0f}) rotate(-90)" font-size="12" text-anchor="middle" fill="#0b0b0b">ν − pre-glitch spin-down model (µHz)</text>')
    s.append(f'<text x="{(L + W - R) / 2:.0f}" y="{H - 6}" font-size="12" text-anchor="middle" fill="#0b0b0b">Year</text>')
    s.append("</svg>")
    return "\n".join(s)


def main() -> int:
    tr, co = tracks(), coherent()
    ev = write_tables(tr, co)
    svg = figure(tr)
    (OUT / "figure1.svg").write_text(svg, encoding="utf-8")
    (HERE / "figure1.html").write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>@page{{size:760px 728px;margin:0}}body{{margin:0}}</style></head><body>{svg}</body></html>', encoding="utf-8")
    for e in ev:
        print(e)
    print({t: len(v) for t, v in tr.items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
