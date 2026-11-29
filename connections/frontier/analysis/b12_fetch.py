"""Fetch only the photon (PH) files of a LAT query and link a spacecraft file already downloaded for the same time range."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lat_fetch as lf  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mjd", nargs=2, type=float, required=True)
    ap.add_argument("--coord", required=True)
    ap.add_argument("--radius", type=float, default=2.0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--sc-from", required=True, help="folder holding an SC file for the same MJD range")
    a = ap.parse_args()
    qid = lf.submit(a.coord, a.radius, a.mjd[0], a.mjd[1], 100.0, 300000.0)
    print("query", qid, flush=True)
    files = [f for f in lf.wait(qid) if "_PH" in f]
    out = Path(a.out)
    lf.download(files, out)
    sc = next(Path(a.sc_from).glob("*_SC*.fits"))
    (out / sc.name).symlink_to(sc.resolve())
    print("linked", sc.name, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
