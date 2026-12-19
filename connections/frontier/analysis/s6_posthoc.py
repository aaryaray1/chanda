"""S6 post-hoc (labelled): issue months from 1976 (Mishra & Tyagi's start) and longer bootstrap blocks."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s6_monthly as s6

ROOT = Path(__file__).resolve().parents[1]
out = {"label": "post hoc, not registered"}
for start, block in (((1976, 1), 24), ((1970, 1), 48), ((1976, 1), 48)):
    s6.FIRST_ISSUE, s6.BLOCK = start, block

    class A:
        out = str(ROOT / "results" / "S6-tmp.json")
    s6.run(A())
    d = json.loads(Path(A.out).read_text(encoding="utf-8"))
    out[f"start{start[0]}_block{block}"] = {h: dict(M_minus_P=v["M_minus_P"], mse_skill_vs_P=v["mse_skill_vs_P"], n=v["n"]) for h, v in d["horizons"].items()}
Path(ROOT / "results" / "S6-tmp.json").unlink()
(ROOT / "results" / "S6-posthoc.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
for k, v in out.items():
    if k != "label":
        print(k, {h: (round(x["M_minus_P"]["mean"], 1), [round(c, 1) for c in x["M_minus_P"]["ci"]], round(x["mse_skill_vs_P"], 2)) for h, x in v.items()})
