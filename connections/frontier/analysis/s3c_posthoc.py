"""S3c post hoc (labelled): rescoring on SWPC's apparent operational series (GOES-13 east-facing first), chosen for agreement with SWPC's quoted peaks, not for skill."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3_posthoc2 as p2
import s3_sep as s
import s3c_goes as g

ROOT = Path(__file__).resolve().parents[1]


def agree(summ, **kw):
    pk = g.load_daily(window="21z", **kw)
    ds = [d for d in s.days(*g.PREP) if d in summ and d in pk]
    a = np.array([summ[d] >= g.THR for d in ds]); b = np.array([pk[d][0] >= g.THR for d in ds])
    po = np.mean(a == b); pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return dict(n=len(ds), kappa=float((po - pe) / (1 - pe)), rsga_only=int(np.sum(a & ~b)), goes_only=int(np.sum(~a & b)), both=int(np.sum(a & b)))


def run(a):
    fc, summ, _ = p2.parse(sorted((ROOT / "data/s3").glob("*_RSGA.tar.gz")))
    rng = np.random.default_rng(s.SEED)
    variants = {"g15_mean_3pt (registered)": {}, "g13_first_mean_3pt": dict(order=(13, 15)), "g13_first_E_3pt": dict(order=(13, 15), series="E"),
                "g13_first_E_max": dict(order=(13, 15), series="E", col="max"), "g15_first_E_3pt": dict(series="E"), "g15_first_W_3pt": dict(series="W"),
                "g13_first_W_3pt": dict(order=(13, 15), series="W")}
    out = dict(label="post hoc (not registered): choice of satellite and detector", agreement_2013_2019={k: agree(summ, **v) for k, v in variants.items()})
    prim, ser = g.scoreset(fc, g.load_daily(order=(13, 15), series="E"), rng)
    out["g13_first_E_3pt"] = prim
    out["g13_first_E_3pt_recal_2010_2012"] = g.recal(ser, rng)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for k, v in out["agreement_2013_2019"].items():
        print(f"{k:28s}", {kk: (round(x, 3) if isinstance(x, float) else x) for kk, x in v.items()})
    for k, v in prim.items():
        if isinstance(v, dict):
            print(f"{k:22s} n={v['n']:5d} ev={v['event_days']:3d} f={v['freq']:.4f} p={v['mean_p']:.4f} x{v['ratio']:.2f} BSSc={v['bss_clim']:+.3f} {[round(x, 2) for x in v['bss_clim_ci']]} "
                  f"BSSp={None if v['bss_pers'] is None else round(v['bss_pers'], 3)} AUC={None if v['auc'] is None else round(v['auc'], 3)}")
        else:
            print(k, v)
    for d, r in out["g13_first_E_3pt_recal_2010_2012"].items():
        print("recal", d, {k: (round(x, 3) if isinstance(x, float) else ([round(y, 3) for y in x] if isinstance(x, list) else x)) for k, x in r.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "results" / "S3c-posthoc.json"))
    run(ap.parse_args())
