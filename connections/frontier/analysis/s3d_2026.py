"""S3d (registered): out-of-sample test on 2026 of SWPC's day-1 proton probabilities and two frozen recalibrations (2013-2019 fit against 2020-2025 refit)."""
import argparse
import ftplib
import io
import json
import sys
import tarfile
from datetime import date, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3_posthoc2 as p2
import s3_sep as s
import s3c_goes as g

ROOT = Path(__file__).resolve().parents[1]
TAR = ROOT / "data/s3/rsga-2026-partial.tar.gz"
P26 = (date(2026, 1, 1), date(2026, 12, 31))
CLIM = {"a": 0.044300876788186436, "b": 0.01834862385321101}
R1 = {"a": (-0.9990192943297392, 1.1110780347320286), "b": (-1.6416163386858609, 0.909377605631277)}
R2 = {"a": (-0.9694517697871549, 1.0102285837726128), "b": (-1.2934052045389914, 0.938811588042466)}
MIN_ONSETS = 3


def fetch():
    ftp = ftplib.FTP("ftp.swpc.noaa.gov", timeout=60); ftp.login()
    ftp.cwd("/pub/warehouse/2026/RSGA")
    names = sorted(n for n in ftp.nlst() if n.endswith("RSGA.txt"))
    with tarfile.open(TAR, "w:gz") as tf:
        for n in names:
            b = io.BytesIO(); ftp.retrbinary(f"RETR {n}", b.write)
            ti = tarfile.TarInfo(f"2026_RSGA/{n}"); ti.size = b.tell(); b.seek(0); tf.addfile(ti, b)
    ftp.quit()
    print("stored", len(names), "reports in", TAR)


def run(a):
    fc, summ, late = p2.parse([ROOT / "data/s3/2025_RSGA.tar.gz", TAR])
    inprog = {d: v >= 10 for d, v in summ.items()}
    onset = {d: (v and not inprog.get(d - timedelta(days=1), False)) for d, v in inprog.items()}
    quiet = lambda d, L: all(not inprog.get(d - timedelta(days=k), True) for k in range(1, L + 1))
    rng = np.random.default_rng(s.SEED)
    end = max(d for d in summ if d.year == 2026)
    per = (P26[0], end)
    out = dict(registered="prereg/S3d-sep-2026-recalibration.md", period=[str(per[0]), str(per[1])], late_reports_excluded=late,
               summaries_2026=sum(1 for d in summ if d.year == 2026), forecasts_2026=sum(1 for d in fc if d.year == 2026), results={})
    for dfn, ev, keep in (("a", inprog, lambda d, L: True), ("b", onset, quiet)):
        for lead in (1, 2, 3):
            r, (p, o) = p2.score(fc, ev, per, CLIM[dfn], keep, rng, lead)
            out["results"][f"{dfn}_lead{lead}"] = r
            if lead != 1:
                continue
            clim = np.full_like(p, CLIM[dfn])
            q1, q2 = g.sig(R1[dfn][0] + R1[dfn][1] * g.logit(p)), g.sig(R2[dfn][0] + R2[dfn][1] * g.logit(p))
            bss = lambda f, i: 1 - s.brier(f[i], o[i]) / s.brier(clim[i], o[i])
            al = slice(None); n = len(p)
            out["results"][f"{dfn}_recal"] = dict(
                n=n, events=int(o.sum()), freq=float(o.mean()), mean_p_raw=float(p.mean()), mean_p_r1=float(q1.mean()), mean_p_r2=float(q2.mean()),
                ratio_raw=float(p.mean() / o.mean()) if o.sum() else None, ratio_ci=g.block_ci(lambda i: p[i].mean() / o[i].mean() if o[i].sum() else np.nan, n, rng),
                bss_raw=bss(p, al), bss_r1=bss(q1, al), bss_r2=bss(q2, al), bss_r1_ci=g.block_ci(lambda i: bss(q1, i), n, rng), bss_r2_ci=g.block_ci(lambda i: bss(q2, i), n, rng),
                r2_minus_raw=bss(q2, al) - bss(p, al), r2_minus_raw_ci=g.block_ci(lambda i: bss(q2, i) - bss(p, i), n, rng),
                r2_minus_r1=bss(q2, al) - bss(q1, al), r2_minus_r1_ci=g.block_ci(lambda i: bss(q2, i) - bss(q1, i), n, rng))
    out["onset_episodes_2026"] = sum(1 for d in s.days(*per) if onset.get(d))
    out["event_days_2026"] = [str(d) for d in s.days(*per) if inprog.get(d)]
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print({k: v for k, v in out.items() if k != "results"})
    for k, v in out["results"].items():
        print(k, {kk: (round(x, 3) if isinstance(x, float) else ([round(y, 3) for y in x] if isinstance(x, list) else x)) for kk, x in v.items() if kk not in ("clim_p",)})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("fetch")
    r = sub.add_parser("run"); r.add_argument("--out", default=str(ROOT / "results" / "S3d-sep-2026-recalibration.json"))
    a = ap.parse_args()
    fetch() if a.cmd == "fetch" else run(a)
