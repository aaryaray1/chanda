import json, sys
import numpy as np
R = sys.argv[1]
out = {}
for t in ["J1418-6058", "J1826-1256", "J1044-5737"]:
    d = json.load(open(f"{R}/B15-{t}.json"))
    chains = d["result"]["chain_rows"]
    rows = [r for c in chains for r in c]
    print("==", t, "chains", [len(c) for c in chains], "first/last mids", [(c[0]["mid_nominal"], c[-1]["mid_nominal"]) for c in chains])
    for e in d["result"]["events"]:
        if e["kind"] not in ("glitch", "glitch_in_gap"):
            continue
        ep = e["epoch"]
        pre = [r for r in rows if r["mid"] < e["last_pre"] + 1]
        post = [r for r in rows if r["mid"] > e["first_post"] - 1]
        for K in (4, 8):
            a = sorted(pre, key=lambda r: r["mid"])[-K:]
            b = sorted(post, key=lambda r: r["mid"])[:K]
            ta = np.array([r["mid"] for r in a]); na = np.array([r["nu"] for r in a])
            tb = np.array([r["mid"] for r in b]); nb = np.array([r["nu"] for r in b])
            pa = np.polyfit(ta - ep, na, 1); pb = np.polyfit(tb - ep, nb, 1)
            dnu = pb[1] - pa[1]
            nud_a = pa[0] / 86400; nud_b = pb[0] / 86400
            ra = na - np.polyval(pa, ta - ep); rb = nb - np.polyval(pb, tb - ep)
            print(f"  epoch {ep} K={K}: dnu={dnu*1e6:.2f} uHz dnu/nu={dnu/na.mean():.3e} nudot pre={nud_a:.4e} post={nud_b:.4e} dnudot/nudot={(nud_b-nud_a)/nud_a:.3e} rms pre/post={ra.std()*1e9:.0f}/{rb.std()*1e9:.0f} nHz")
            out.setdefault(t, []).append(dict(epoch=ep, K=K, dnu=dnu, dnu_over_nu=dnu / na.mean(), nudot_pre=nud_a, nudot_post=nud_b))
json.dump(out, open(sys.argv[2], "w"), indent=1)
