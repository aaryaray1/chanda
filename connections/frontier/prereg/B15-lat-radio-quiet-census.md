# B15 · Census with the frozen B10 rule of 19 young radio-quiet LAT pulsars, 2019–2026, with a carrier test on every step (pre-registration)

**Registered:** 2026-12-22, before any photon for these pulsars was downloaded.

**What is known now:**
- The 3PC timing models (Smith et al. 2023), which end between MJD 58010 and 59107, contain no glitch after MJD 58600 for any target.
- I have not looked at any Jodrell Bank or ATNF entry, or any paper, for these targets after MJD 58600. The local catalogue copies are the Jodrell table of 2026-11-28 (`data/scoring/gTable-2026-11-28.html`) and the ATNF table of 2026-11-29 (`data/b13/atnf-glitchTbl-2026-11-29.html`).

**Why this census.** The B10 rule found seven registered glitches in B8–B13 that neither catalogue lists. B13 validated the rule in bright pulsars. For pulsars timed only by the LAT, no radio telescope can fill the post-3PC gap, so a census of this group is where the rule can add the most.

## Targets (fixed now)
**Selection rule.** Every 3PC timing model that meets all of these conditions:
- named `<PSR>_LAT.par` (LAT TOAs only);
- F0 < 50 Hz;
- no binary model;
- |F1| ≥ 10⁻¹² Hz s⁻¹;
- not searched in B8–B14 (J0007+7303, J1023−5746, J1413−6205, J1809−2332, J1813−1246, J1838−0537, J1907+0602 and J2111+4606 meet the rule but are excluded on these grounds).

That gives 19 pulsars. The reference values are at MJD 58600, from `analysis/b13_ephem.py` on the 3PC models in `data/b15/` (glitch terms before 58600 applied; WAVE terms ignored).

| Pulsar | RA, Dec (°) | F0 (Hz) | F1 (Hz s⁻¹) | F2 | 3PC FINISH | 3PC glitches |
|---|---|---|---|---|---|---|
| J1111−6039 | 167.95305, −60.65648 | 9.369853313 | −1.78221×10⁻¹¹ | 0 | 58594 | 5 |
| J1208−6238 | 182.05804, −62.63410 | 2.265919545 | −1.70420×10⁻¹¹ | 0 | 58010 | 0 |
| J1418−6058 | 214.67834, −60.96666 | 9.039440440 | −1.39572×10⁻¹¹ | 5.95×10⁻²² | 58194 | 3 |
| J1844−0346 | 281.13706, −3.77518 | 8.857953650 | −1.20975×10⁻¹¹ | 1.05×10⁻²¹ | 58045 | 1 |
| J1826−1256 | 276.53558, −12.94294 | 9.069333010 | −1.00128×10⁻¹¹ | 2.39×10⁻²² | 58600 | 2 |
| J1714−3830 | 258.58250, −38.50639 | 11.883852656 | −9.91131×10⁻¹² | 4.81×10⁻²² | 58883 | 1 |
| J1747−2958 | 266.81616, −29.96749 | 10.116828818 | −6.31110×10⁻¹² | 0 | 58786 | 2 |
| J1135−6055 | 173.78500, −60.92694 | 8.732926063 | −5.97874×10⁻¹² | 5.80×10⁻²³ | 58046 | 1 |
| J2238+5903 | 339.61729, 59.06243 | 6.143801583 | −3.66220×10⁻¹² | 0 | 58708 | 1 |
| J1906+0722 | 286.62992, 7.38222 | 8.965983475 | −2.90357×10⁻¹² | 1.90×10⁻²³ | 58045 | 1 |
| J1044−5737 | 161.13653, −57.62210 | 7.191822698 | −2.82314×10⁻¹² | 0 | 58176 | 0 |
| J0359+5414 | 59.85845, 54.24879 | 12.589480863 | −2.64082×10⁻¹² | 4.39×10⁻²³ | 58046 | 0 |
| J1958+2846 | 299.66672, 28.76531 | 3.442829012 | −2.50970×10⁻¹² | 0 | 58708 | 0 |
| J1954+2836 | 298.57980, 28.60140 | 10.785624907 | −2.46102×10⁻¹² | 0 | 58701 | 0 |
| J1459−6053 | 224.87588, −60.88880 | 9.693807964 | −2.37373×10⁻¹² | 0 | 58190 | 0 |
| J1429−5911 | 217.49392, −59.19340 | 8.631685121 | −2.27510×10⁻¹² | 0 | 59107 | 1 |
| J1932+1916 | 293.08213, 19.27732 | 4.802102910 | −2.14838×10⁻¹² | 1.20×10⁻²³ | none given | 3 |
| J1803−2149 | 270.79006, −21.81560 | 9.403995685 | −1.72029×10⁻¹² | 3.67×10⁻²³ | 58888 | 1 |
| J1522−5735 | 230.52206, −57.58298 | 4.895001330 | −1.49590×10⁻¹² | 0 | 58046 | 4 |

**Run order:** by |F1|, largest first. Every target is registered. Any not run today is run later with no change.

## Data, measurement, detection and validation (fixed now; identical to B13)
- **Photons:** 2° radius, 100 MeV–300 GeV, zenith angle < 90°. Three LAT queries per pulsar: MJD 58600–59525, 59525–60450 and 60450–61372. Each query is linked to the spacecraft file already downloaded for the same range (`analysis/b12_fetch.py`).
- **Measurement and detection:**
  - `b13_validation.Target` and the frozen B10 `segment` (commit `c9fa51f`).
  - Search ±1 mHz in 10⁻⁷ Hz steps.
  - ν̇ fold grid: F1 + F2·(t − 58600) + k·5×10⁻¹⁴, k = −20…20.
  - 56-d windows from MJD 58600.
  - Parameters by F0, as in B12 (F0 ≥ 6 Hz: tol 3 µHz, confirmation band (−12, +3) µHz; otherwise tol 1 µHz, band (−1.5, +1) µHz), with step_min = 5×10⁻⁷ F0.
  - The supplementary end-zone and start-zone records are as in B12-A1 and B13. They stay post-hoc evidence.
- **Validation per pulsar:** median global-peak H < 30 means *too faint*. Otherwise B12's strength-matched synthetic self-test is run, and it must pass on at least 4 of 5 seeds, or the pulsar is *not testable*. Only pulsars that pass are searched.

## New: the carrier test (fixed now)
**Why it is needed.**
- LAT exposure to a source is modulated daily (South Atlantic Anomaly passages) and at the orbital period, which puts weaker copies of the pulse signal at ν ± k/day.
- A tracker that hopped onto such a sideband would report a step of about k/day.
- Two B11/B12 steps are close to k/day:
  - J1709−4429: 11.58 µHz, against 1/day = 11.574 µHz;
  - J1813−1246: 23.20 µHz, against 2/day = 23.148 µHz.
- **Post-hoc check on development data (this session):** in J1709's spectra the strongest component itself moves by +11.5 µHz, with symmetric sidebands before and after, so that step is a real change of the main signal. In J1813 any sideband would sit far below the noise.

**The test.** For every `glitch` and `glitch_in_gap` event, using the B10 chain rows:
- the last K = 4 tracked windows before the event range and the first 4 after it (at least 2 on each side);
- a linear ν(t) fit on each side;
- the coarse Z² spectrum, maximised over the ν̇ grid.

| Quantity | Meaning |
|---|---|
| `post_new` | Σ over the post windows of the maximum power within ±0.5 µHz of the post fit |
| `post_old` | Σ over the post windows of the maximum power within ±1.5 µHz of the pre fit's extrapolation |
| `pre_old` | Σ over the pre windows of the maximum power within ±0.5 µHz of the pre fit |
| `pre_new` | Σ over the pre windows of the maximum power within ±1.5 µHz of the post fit's back-extrapolation |

The event **passes** if r_post = post_new/post_old ≥ 1.5 **and** r_pre = pre_old/pre_new ≥ 1.5. An event that fails, or that has too few windows, is reported as *unconfirmed*. It is not counted as a detection.

**Calibration (development data, not B15 targets):**
- **Real catalogued glitches:** J2229+6114 (2025) gives r = 29.4/25.2, and J2021+3651 (2023) gives 23.6/25.1.
- **Faint uncatalogued glitches:** J1813−1246 gives 2.28/2.26, and J0205+6449 (2022) gives 1.91/3.42.
- **Pseudo-events with no step:** about 1.0, or 1.75/1.83 inside J0205's curving track. They are excluded anyway because their steps are below step_min.
- **Expected values:** a sideband lock is expected below 1. The threshold of 1.5 sits between the two cases.

## Outcomes and hypotheses (fixed now)
- **Each event is classed by its epoch range, widened by ±40 d:**
  - *catalogued* if a Jodrell, ATNF or 3PC entry falls inside;
  - *confirmed new* if none does and it passes the carrier test;
  - *unconfirmed* otherwise.
- **H_B15-1 (rate consistency).** The expected count is μ = Σ over searched targets of (3PC glitch count / 3PC span) × (61372 − 58600 − 224 d)/365.25. J1932+1916 has no span and contributes nothing. The number of events that pass the carrier test (new plus catalogued) is *consistent* if it lies in the central 90% Poisson interval of μ.
- **H_B15-2 (discovery).** *Supported* if at least one confirmed-new glitch is found.
- **Name search after the run** (arXiv, OpenAlex, INSPIRE, and the ATel site where reachable). A hit turns "new" into "published but not catalogued". It does not change the registered counts.
- **No forecast test.**

## Caveats known now
- The blind zones (about the first and last two windows) are as in B10.
- Recall in faint pulsars (median H < 50) is unmeasured (B13).
- The 3PC rates mix glitch sizes, so μ is rough.
- The ν̇ grid is centred on the 3PC extrapolation; B13 recommended centring it on the tracked chain, but the frozen rule is kept for comparability.

## Code and commands
`analysis/b15_census.py`, committed with this file, plus the B13 code it imports. Run per target:

`python3 -I analysis/b15_census.py run --target T --query q1 q2 q3 --store T.pkl`

Then `python3 -I analysis/b15_census.py score`.

## Sources
- Smith et al. (2023). "The Third Fermi Large Area Telescope Catalog of Gamma-ray Pulsars". *ApJ* 958, 191. [arXiv:2307.11132](https://arxiv.org/abs/2307.11132)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
