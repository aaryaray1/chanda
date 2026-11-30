# B14 · Blind early-recovery forecasts of the next glitch of J2021+3651 and CTA 1 (pre-registration)

**Registered:** 2026-11-30, before any t₀ was computed. The windows used were measured in B13 (J2021) and B9 (CTA 1); their next glitches have not happened in the data.

**Why.** The frontier's main result is that the vortex-creep relation t₀ = Δν̇/ν̈, measured from the first ~400 days after a glitch, does not forecast the next glitch:
- Vela: 2 of 5 wins against its own average rhythm (B1);
- J1023−5746: 0 of 2 blind (B8).

B14 adds two more pulsars with fully blind forecasts. B13 established that B10 measures their steps well (J2021 to 0.1%), and CTA 1 is tracked in every window (B9).

## Targets (fixed by rule)
**The rule:** a pulsar analysed in B8–B13 qualifies if it has all three:
- a glitch of Δν/ν ≥ 5×10⁻⁷ after MJD 59000;
- at least 5 tracked windows between 60 and 400 d after that glitch, and at least 2 between 150 and 7 d before it;
- no later glitch, of any route, detected or suspected up to the data end.

**Qualifying:**
- **J2021+3651:** glitch at 60289 (Jodrell, ±8 d; B10 step 24.31 µHz).
- **CTA 1 (J0007+7303):** glitch at 60872 (B9, ±28 d, 3.58 µHz).

**Excluded:**

| Pulsar | Reason |
|---|---|
| J0205+6449 (2025) | 2 tracked post windows; the rest were lost at the fold-grid edge |
| J2229+6114 (2026) | 4 post windows before the data end |
| J1813−1246 (2023) | 4 tracked post windows |
| J1709−4429 (2024) and J1907+0602 (2019) | a later glitch is already suspected (post hoc, 2026) |
| J1023−5746 (2024) | already registered as B8's J8 |
| Vela | already registered as B4 |

## Measurement (fixed now: B8's protocol, `analysis/b8_after2019.py` `fit_t0`, unchanged)
**Inputs:**
- **ν̇_pre:** a linear fit to the tracked windows 7–150 d before the glitch.
- **ν̇_post and ν̈:** a quadratic fit to the tracked windows 60–400 d after it.

**The forecast:** t₀ = (ν̇_pre − ν̇_post)/ν̈ in days, so the predicted date is t_g + t₀. If ν̈ ≤ 0, there is no forecast, and the interval is scored as a loss for t₀.

**Windows:**
- **J2021:** `B13-J2021+3651.json` chain rows (pre 60140, 60196, 60252; post 60364–60644).
- **CTA 1:** `B9-results.json` tracked rows (pre 60732, 60788, 60844; post 60956–61236).
- **Glitch epochs:** t_g = 60289 (J2021) and 60872 (CTA 1).

**Baseline (average rhythm):** the geometric mean of the pulsar's earlier intervals between glitches of Δν/ν ≥ 5×10⁻⁷.
- **J2021:** the Jodrell table: 52630.1, 54177, 55110, 57200, 58668 and 60289.
- **CTA 1:**
  - Jodrell's 54953 and 55466;
  - Yu et al. (2025) Table 2 sizes for 56369, 57381 and 59498;
  - B9's 60872.
  - Yu's 58771 is listed at 1.38 µHz (4.4×10⁻⁷) and so excluded. B9 suggested it may be ~2.5 µHz, so a sensitivity baseline including it will be reported, but the registered baseline excludes it.

## Outcome and scoring (fixed now)
**Outcome:** the first glitch of Δν/ν ≥ 5×10⁻⁷ after t_g, by the earliest of:
- **J2021:** a Jodrell table entry, or a registered `glitch`/`glitch_in_gap` of the frozen B10 rule with B13's parameters on a new LAT query;
- **CTA 1:** a published or catalogued entry, or the same frozen-B10 detection (F0 < 6 Hz parameters).

The epoch is the catalogue epoch if catalogued, else the B10 event's epoch.

**Score:** as in B8. With e = |ln(t_pred/t_obs)|, t₀ wins an interval if e_m < e_b, where e_b uses the baseline.
- **Censoring:** at any scoring time with no glitch yet, t₀ has already *missed* if the time since the glitch T exceeds t₀ and ln(T/t₀) > |ln(b/T)|. In that case the baseline is at least as close for any glitch date from then on.
- **Script:** `python3 -I analysis/b14_forecasts.py score --target T --next MJD --data-end MJD`.

**H_B14, blind skill:**
- **supported** if t₀ wins both intervals;
- **not supported** if it wins neither;
- **inconclusive** with one win.

**Prediction: not supported.** In B1 and B8 the early recovery under-forecast the interval (early forecasts), because the recovery slows.

## What is known now
- **No glitch has been detected after t_g up to the data end:**
  - J2021: B10 chain 60308–61316 with no event and an empty end zone, so ≥ 1083 d have elapsed;
  - CTA 1: B9 chain to 61320 with no event, so ≥ 448 d.
- **So the forecasts are conditional on no glitch before about MJD 61340.** If t₀ is shorter than the elapsed time, it can already have missed under the censoring rule. The forecast script reports this at once. That is a legitimate result, not a reason to change anything.
- **Not known:** the t₀ values. The code below was written and only its window lists printed.

## Code freeze
- **Code:** `../analysis/b14_forecasts.py` (committed with this file) and `../analysis/b8_after2019.py` (unchanged).
- **Run:** `python3 -I analysis/b14_forecasts.py forecast` writes `../results/B14-forecasts.json`.

## Sources
- Yu et al. (2025). "Results of 15 yr Pulsar Timing of PSR J0007+7303 with Fermi-LAT". *ApJ* 991, 70. [arXiv:2507.18187](https://arxiv.org/abs/2507.18187)
- Basu et al. (2022). "The Jodrell Bank Glitch Catalogue: 106 new rotational glitches in 70 pulsars". *MNRAS* 510, 4049. [arXiv:2111.06835](https://arxiv.org/abs/2111.06835)
