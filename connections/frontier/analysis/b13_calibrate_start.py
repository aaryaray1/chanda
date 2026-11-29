"""B13 calibration (post hoc by construction): the start-zone check on the stored B12 windows of J1907+0602 (2019 glitch) and J1813-1246 (no step)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import b6_j1023 as b6, b10_rule as b10, b12_census as b12, b13_validation as b13
for name in ("J1907+0602", "J1813-1246"):
    tg = b12.Target(name); tg.configure()
    wins = b10.load(f"{sys.argv[1]}/{name}.pkl", b12.SEARCH, tg.nudots)
    res = json.loads((b6.t01.RESULTS / f"B12-{name}.json").read_text())["result"]
    sz = b13.start_zone(wins, res, tg.params)
    print(name, json.dumps(sz, default=float))
