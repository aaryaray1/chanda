"""Builds the RNAAS Research Note (HTML, then DOCX via LibreOffice and PDF via headless Chrome) and counts words against the RNAAS limits."""
from __future__ import annotations

import argparse
import html
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent

TITLE = "Six Previously Unreported Glitches in the Radio-quiet Gamma-ray Pulsars PSR J1418−6058, J1826−1256, and J1044−5737"

ABSTRACT = """I report six rotational glitches in three young radio-quiet gamma-ray pulsars, found in public Fermi Large Area Telescope (LAT) photon data from 2018&ndash;2024, after the end of their published timing models: four in PSR J1418&minus;6058 and one each in PSR J1826&minus;1256 and PSR J1044&minus;5737. Their fractional sizes are &Delta;&nu;/&nu; = (1.5&ndash;3.0) &times; 10<sup>&minus;6</sup>. A detection rule, fixed and pre-registered before the data were read, found them as steps in 56 day semi-coherent frequency tracks, and phase-coherent fits date three of them to within 1&ndash;3 days. The J1418&minus;6058 frequency track agrees with an independent NuSTAR X-ray measurement. The J1044&minus;5737 event is the least secure because that pulsar is faint. None of the six appears in the ATNF or Jodrell Bank glitch catalogues. The frequency tracks, event table, code and pre-registrations are public."""

BODY = """<h2>1. Introduction</h2>
<p>Glitches are sudden spin-ups of rotation-powered pulsars, seen most often in young pulsars. Pulsars without radio detections can be timed only at high energies, and for many of them the latest public timing models are those of the Third Fermi-LAT Catalog of Gamma-ray Pulsars (3PC; Smith et al. 2023), which end in 2018&ndash;2019. Glitches after that are catalogued only if someone looks for them (Manchester et al. 2005; Basu et al. 2022). I searched archival LAT data (Atwood et al. 2009) of 19 young radio-quiet pulsars for glitches from 2019 April (MJD 58600) to 2026 November (MJD 61372), and for PSR J1418&minus;6058 also from 2017 March (MJD 57816).</p>

<h2>2. Method</h2>
<p>Photons within 2&deg; of each pulsar (100 MeV&ndash;300 GeV) were barycentred and weighted by an energy-dependent model of the LAT point-spread function. In 56 day windows I folded them over a grid in (&nu;, &nu;&#775;) around the extrapolated 3PC model and took the frequency of maximum pulsed power (Z<sup>2</sup><sub>2</sub> and H-test; de Jager &amp; B&uuml;sching 2010). A step-detection rule, fixed before any photon of these pulsars was read and registered in advance together with its predictions, flags frequency steps larger than 5 &times; 10<sup>&minus;7</sup>&nu; between chains of consistent windows. Each pulsar first had to pass a synthetic self-test at its own signal strength, and each step had to show the pulsed power itself moving to the new frequency, which excludes locks onto exposure sidebands. Only three of the 19 pulsars were bright enough to pass the self-test.</p>
<p>On ten LAT pulsars with glitch records, the rule recovered both eligible catalogued glitches (too few for a conclusive recall test) and produced no false events in 49 windows each of the Crab and Geminga pulsars. Within the 3PC data spans, the tracked frequencies reproduce the 3PC models, including their timing-noise (WAVE) terms, to 0.03 &mu;Hz in four pulsars.</p>
<p>For each event I then fitted pulse times of arrival over 7 days (14 days for J1044&minus;5737), measured against a ten-harmonic template, with a cubic spin-down model plus a glitch (&Delta;&nu;, &Delta;&nu;&#775;, no phase jump), scanning the glitch epoch. The epoch uncertainties are 68% intervals calibrated by repeating the fits on synthetic data at the observed signal-to-noise.</p>

<h2>3. Results</h2>
<p>Table 1 lists the six glitches. Three fits connected in phase across the event, giving epochs to 1&ndash;3 days and sizes to better than 1%. For the other three the coherent fit did not converge, as happened in 30&ndash;40% of synthetic trials for these three events. Their epochs are limited to the 112 day gap between windows, and their sizes come from the window tracks. The registered prediction for the event count held: five glitches in 2019&ndash;2026 against 3.5 expected from the three pulsars' 3PC glitch rates (90% Poisson range 1&ndash;7).</p>
<p>The four J1418&minus;6058 glitches, about two years apart, are similar in size to its two 3PC glitches of 2012 and 2014 (&Delta;&nu;/&nu; = 1.8 and 2.9 &times; 10<sup>&minus;6</sup>). The J1418&minus;6058 track gives &nu; = 9.0386305 Hz at MJD 59328, matching the NuSTAR measurement of 9.03863 Hz on that date (Park et al. 2023) and ruling out an alias track.</p>

<h2>4. Caveats</h2>
<p>J1044&minus;5737 is faint (median H &asymp; 36 per window). At that strength the rule produces false steps in synthetic data, and the pulsed-power test barely discriminates. That glitch rests on the smooth tracks on both sides (5 and 34 windows) and on the phase-connected fit (reduced &chi;<sup>2</sup> = 2.1). All timing used my own Python code rather than Tempo2 or PINT, so independent confirmation is encouraged, especially for the three events without coherent epochs.</p>"""

TABLE = """<table>
<caption><b>Table 1.</b> Glitch parameters. <i>Coherent</i>: epoch and &Delta;&nu; from phase-connected fits, with 68% epoch errors calibrated on synthetic data. <i>Window</i>: the epoch range is the gap between tracking windows, and &Delta;&nu; comes from the window tracks (&plusmn;2%). A post hoc coherent fit places the 2024 J1418&minus;6058 glitch near MJD 60447.</caption>
<thead><tr><th>Pulsar</th><th>Epoch (MJD)</th><th>Date (UT)</th><th>&Delta;&nu; (&mu;Hz)</th><th>&Delta;&nu;/&nu; (10<sup>&minus;6</sup>)</th><th>&Delta;&nu;&#775;/&nu;&#775; (10<sup>&minus;3</sup>)</th><th>Basis</th></tr></thead>
<tbody>
<tr><td>J1418&minus;6058</td><td>58208&ndash;58320</td><td>2018 Mar 31&ndash;Jul 21</td><td>13.2 &plusmn; 0.3</td><td>1.46</td><td>&mdash;</td><td>window</td></tr>
<tr><td>J1418&minus;6058</td><td>58848.1 &plusmn; 1.3</td><td>2019 Dec 31</td><td>17.43 &plusmn; 0.02</td><td>1.928</td><td>4.8</td><td>coherent</td></tr>
<tr><td>J1044&minus;5737</td><td>58923.6 &plusmn; 3.1</td><td>2020 Mar 15</td><td>21.71 &plusmn; 0.03</td><td>3.018</td><td>7.0</td><td>coherent</td></tr>
<tr><td>J1418&minus;6058</td><td>59726.9 &plusmn; 2.5</td><td>2022 May 27</td><td>19.68 &plusmn; 0.04</td><td>2.177</td><td>4.6</td><td>coherent</td></tr>
<tr><td>J1826&minus;1256</td><td>60000&ndash;60112</td><td>2023 Feb 25&ndash;Jun 17</td><td>21.1 &plusmn; 0.4</td><td>2.33</td><td>&mdash;</td><td>window</td></tr>
<tr><td>J1418&minus;6058</td><td>60392&ndash;60504</td><td>2024 Mar 23&ndash;Jul 13</td><td>16.5 &plusmn; 0.3</td><td>1.83</td><td>&mdash;</td><td>window</td></tr>
</tbody></table>"""

TAIL = """<h2>Data availability</h2>
<p>The frequency tracks, glitch table, a figure of the tracks, the pre-registrations and the analysis code are on Zenodo ({doi}) and at https://github.com/aaryaray1/chanda (directory connections/frontier).</p>

<h2>AI disclosure</h2>
<p>The data analysis, including all code, and a first draft of this Note were produced by the AI system Claude Opus 5.5 (Anthropic) working under my direction. I reviewed the analysis and the text, and I take full responsibility for the content. The AI is not an author.</p>

<h2>Acknowledgments</h2>
<p>This work used public Fermi-LAT data from the Fermi Science Support Center. <i>Facility:</i> Fermi (LAT). <i>Software:</i> NumPy.</p>

<h2>References</h2>
<p class="ref">Atwood, W. B., Abdo, A. A., Ackermann, M., et al. 2009, ApJ, 697, 1071, doi:10.1088/0004-637X/697/2/1071</p>
<p class="ref">Basu, A., Shaw, B., Antonopoulou, D., et al. 2022, MNRAS, 510, 4049, doi:10.1093/mnras/stab3336</p>
<p class="ref">de Jager, O. C., &amp; B&uuml;sching, I. 2010, A&amp;A, 517, L9, doi:10.1051/0004-6361/201014362</p>
<p class="ref">Manchester, R. N., Hobbs, G. B., Teoh, A., &amp; Hobbs, M. 2005, AJ, 129, 1993, doi:10.1086/428488</p>
<p class="ref">Park, J., Kim, C., Woo, J., et al. 2023, ApJ, 945, 66, doi:10.3847/1538-4357/acba0e</p>
<p class="ref">Smith, D. A., Abdollahi, S., Ajello, M., et al. 2023, ApJ, 958, 191, doi:10.3847/1538-4357/acee67</p>"""

CSS = """body{font-family:'Times New Roman',Times,serif;font-size:11.5pt;line-height:1.38;max-width:44em;margin:2.2em auto;color:#111}
h1{font-size:15pt;text-align:center;margin:0 0 .6em}h2{font-size:11.5pt;margin:1.2em 0 .3em}
.author{text-align:center;margin:0}.affil{text-align:center;font-style:italic;margin:0 0 1em}
.abstract{margin:1em 2em;font-size:10.5pt}table{border-collapse:collapse;margin:1em auto;font-size:9.5pt}
caption{caption-side:top;text-align:left;margin-bottom:.4em;font-size:9.5pt}th,td{padding:2px 7px;border-top:1px solid #444;border-bottom:1px solid #444;text-align:left}
.ref{margin:.15em 0 .15em 1.5em;text-indent:-1.5em;font-size:10.5pt}@page{size:letter;margin:0.8in}"""


def build(author: str, affil: str, doi: str) -> str:
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{html.escape(TITLE)}</title><style>{CSS}</style></head><body>
<h1>{html.escape(TITLE)}</h1>
<p class="author">{html.escape(author)}</p>
<p class="affil">{html.escape(affil)}</p>
<h2>Abstract</h2>
<p class="abstract">{ABSTRACT}</p>
{BODY}
{TABLE}
{TAIL.format(doi=html.escape(doi))}
</body></html>"""


def words(fragment: str) -> int:
    t = re.sub(r"<[^>]+>", " ", fragment)
    t = re.sub(r"&[a-zA-Z#0-9]+;", "", t)
    return len(t.split())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--author", default="[AUTHOR NAME]")
    ap.add_argument("--affil", default="[AFFILIATION, or Independent researcher]")
    ap.add_argument("--doi", default="doi:[ZENODO DOI]")
    a = ap.parse_args()
    out = HERE / "rnaas-note.html"
    out.write_text(build(a.author, a.affil, a.doi), encoding="utf-8")
    caption = re.search(r"<caption>(.*?)</caption>", TABLE, re.S).group(1)
    n = {"title": words(TITLE), "abstract": words(ABSTRACT), "body": words(BODY), "caption": words(caption), "tail": words(TAIL)}
    print(n, "total", sum(n.values()), "(limit 1500; abstract limit 150)")
    subprocess.run(["timeout", "120", "google-chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={HERE / 'rnaas-note.pdf'}", str(out)], check=True, capture_output=True)
    subprocess.run(["timeout", "180", "libreoffice", "--headless", "--infilter=HTML (StarWriter)", "--convert-to", "docx:MS Word 2007 XML", "--outdir", str(HERE), str(out)], check=True, capture_output=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
