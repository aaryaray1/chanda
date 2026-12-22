# B16 · Phase-coherent characterisation of the five B15 glitches: epochs to days, and a check on B15's step sizes (pre-registration)

**Registered:** 2026-12-22, before any phase-coherent fit or template fold of these pulsars' photons.

**What is known now:**
- **The B15 results** (`results/B15-lat-radio-quiet-census.md`, commit `d6a36a5`): five steps from the frozen B10 rule, all passing the carrier test. Each has an epoch range of 112–168 d and two Δν values (`d_hz`, `step_hz`).
- **Post-hoc checks already made:** fine Z²₂ spectra (2 harmonics) per 56-d window around each event, and linear ν(t) fits to the tracked window frequencies.
- **Not yet made:** no fold over more than one 56-d window, no pulse template, and no TOA.

**Why.** B15 locates each glitch only to one or two 56-d windows, and its sizes come from a semi-coherent tracker. A phase-connected timing solution is the standard measurement. It gives the epoch to days, an independent Δν and Δν̇, and a check that the tracker's sizes are not biased. It is also what a report of the events would need.

## Data (fixed now)
- **Photons:** exactly the B15 photons. Times, weights and barycentring come from the B15 window stores (`scratchpad/b15/<T>.pkl`; times t = tc + x/86400). No new download.
- **Span per event:** [lo − 168 d, hi + 168 d], where [lo, hi] is the B15 epoch range, clipped so it does not reach within 28 d of another B15 event in the same pulsar or the ends of the data.

## Method (fixed now; code written next, tested on synthetic photons only, then frozen)
1. **Starting models:** linear ν(t) fits to the B15 tracked windows on each side (K = 4), as in the B15 post-hoc fits.
2. **Template:** 10-harmonic Fourier template from the weighted fold of the pre-event span under the pre-event model, refined in two iterations. The same template is used after the event.
3. **TOAs:** 7-d segments; 14-d for J1044−5737. A TOA is kept if the segment's weighted H ≥ 9.
   - Each TOA is the phase shift that maximises the weighted template cross-correlation.
   - Its error comes from the curvature of the unbinned log-likelihood.
4. **Glitch model:**
   - before t_g: φ(t) = φ₀ + ν(t−T) + ½ν̇(t−T)² + ⅙ν̈(t−T)³;
   - after t_g, add Δν(t−t_g) + ½Δν̇(t−t_g)², with no phase jump.
   - The model is fitted to all TOAs by weighted least squares, with the post-event cycle counts taken from the model.
   - t_g is scanned on a 0.01-d grid across the gap between the last wholly pre-event and first wholly post-event TOA segment. Each grid point is scored by −χ²/2 plus the unbinned log-likelihood of the photons in the straddling segment. The best point is t_g, and every point with a score within 2 of the best forms its range.
5. **Synthetic validation before freezing:** the real photon times and weights, with phases drawn from a generic two-peak profile (not the real one) and a glitch of known epoch and size. The method passes if it recovers t_g within its stated range and Δν within 2% in at least 4 of 5 seeds. Only then is the code committed and run on the real data.

## Registered tests
For each of J1418−6058 (2019, 2022, 2024) and J1826−1256 (2023):
- **T1 (epoch):** t_g lies inside the B15 epoch range. For J1418 2022 and 2024 it also lies inside the B15 "likely window" (59664–59720 and 60392–60448).
- **T2 (size):** the coherent Δν lies within 10% of the B15 `step_hz`.
- **T3 (connection):** the joint fit has at least 10 TOAs on each side and a reduced χ² ≤ 3. If T3 fails, the event is "not phase-connected": the B16 test of it is void. That is not evidence against the glitch.

**For J1044−5737** (faint), the same tests are applied if at least 10 TOAs survive on each side; otherwise it is "not testable".

**Consequences:**
- **If T1 or T2 fails** for a connected event, the B15 size or epoch for that event is called biased, and the glitch list will carry the B16 values instead.
- **If every connected event passes,** B16's epochs and sizes become the list's values. B15's range stays the registered detection.

## Caveats known now
- The no-phase-jump assumption is standard, but it can bias t_g if the glitch has a fast recovery term.
- A young pulsar's timing noise may need ν̈ or more over ±170 d. A poor fit shows up in T3.
- The barycentring is B1's approximation (about 2 µs), negligible against TOA errors of milliseconds.
