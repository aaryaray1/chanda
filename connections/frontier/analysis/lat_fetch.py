#!/usr/bin/env python3
"""Fetch Fermi-LAT photon and spacecraft files from the LAT data server (stdlib only). Submit one query at a time: the server runs at reduced capacity."""
import argparse
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

SERVER = "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/"
FTP = "https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/"
UA = {"User-Agent": "chanda-lat-fetch/1.0"}
VELA = "128.8358812, -45.1763542"


def get(url: str, data: bytes | None = None, timeout: float = 120.0) -> str:
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=UA), timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def submit(coord: str, radius: float, mjd0: float, mjd1: float, emin: float, emax: float) -> str:
    form = {"destination": "query", "coordfield": coord, "coordsystem": "J2000", "shapefield": str(radius),
            "timefield": f"{mjd0}, {mjd1}", "timetype": "MJD", "energyfield": f"{emin}, {emax}",
            "photonOrExtendedOrNone": "Photon", "spacecraft": "on"}
    html = get(SERVER + "LATDataQuery.cgi", urllib.parse.urlencode(form).encode())
    m = re.search(r"QueryResults\.cgi\?id=([A-Za-z0-9]+)", html)
    if not m:
        raise RuntimeError("no query id in the server's reply; the form or server may have changed")
    return m.group(1)


def wait(qid: str, poll: float = 30.0, limit: float = 7200.0) -> list[str]:
    t0 = time.time()
    while time.time() - t0 < limit:
        html = get(SERVER + f"QueryResults.cgi?id={qid}")
        files = sorted(set(re.findall(rf"({re.escape(qid)}_(?:PH|SC)\d\d\.fits)", html)))
        if any("_SC" in f for f in files) and any("_PH" in f for f in files) and "in progress" not in html.lower():
            return files
        time.sleep(poll)
    raise TimeoutError(f"query {qid} not finished after {limit:.0f} s")


def download(files: list[str], out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for f in files:
        with urllib.request.urlopen(urllib.request.Request(FTP + f, headers=UA), timeout=600) as r, open(out / f, "wb") as fh:
            while chunk := r.read(1 << 20):
                fh.write(chunk)
        print("downloaded", out / f, (out / f).stat().st_size, "bytes", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mjd", nargs=2, type=float, required=True, metavar=("START", "STOP"))
    ap.add_argument("--out", required=True, help="an empty folder for this query's files (PH00, PH01..., SC00)")
    ap.add_argument("--coord", default=VELA, help="RA, Dec in degrees (J2000); default Vela")
    ap.add_argument("--radius", type=float, default=1.0)
    ap.add_argument("--energy", nargs=2, type=float, default=(100.0, 300000.0), metavar=("EMIN", "EMAX"))
    a = ap.parse_args()
    qid = submit(a.coord, a.radius, a.mjd[0], a.mjd[1], *a.energy)
    print("query", qid, flush=True)
    files = wait(qid)
    print("files", files, flush=True)
    download(files, Path(a.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
