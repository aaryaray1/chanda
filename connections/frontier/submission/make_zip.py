"""Packs code, pre-registrations, results and ephemerides for the Zenodo record."""
import re
import zipfile
from pathlib import Path

F = Path(__file__).resolve().parent.parent
A = F / "analysis"
seen, todo = set(), ["b15_census", "b16_coherent", "b17_gap", "b17_posthoc_coherent", "b17_posthoc_wave", "b16_posthoc_matched", "b16_posthoc_diag",
                     "b15_posthoc_carrier_false", "b15_posthoc_fine", "b15_posthoc_params"]
while todo:
    m = todo.pop()
    if m in seen or not (A / f"{m}.py").exists():
        continue
    seen.add(m)
    todo += re.findall(r"^\s*(?:import|from) (\w+)", (A / f"{m}.py").read_text(), re.M)
files = [(A / f"{m}.py", f"code/{m}.py") for m in sorted(seen)] + [(F / "submission" / "make_files.py", "code/make_files.py")]
files += [(p, f"prereg/{p.name}") for p in sorted((F / "prereg").glob("B1[1-7]-*.md"))]
files += [(p, f"results/{p.name}") for p in sorted((F / "results").glob("B1[5-7]-*")) if p.suffix in (".md", ".json")]
files += [(F / "results" / n, f"results/{n}") for n in ("B13-lat-rule-validation.md", "LAT-uncatalogued-glitches.md")]
files += [(p, f"ephemerides_3PC/{p.name}") for p in sorted((F / "data" / "b15").glob("*.par"))]
out = F / "submission" / "zenodo" / "code_preregistrations_results.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for src, arc in files:
        z.write(src, arc)
print(len(files), "files", out.stat().st_size // 1024, "KB")
