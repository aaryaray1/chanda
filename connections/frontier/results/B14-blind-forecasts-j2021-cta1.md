# B14 results · Blind early-recovery forecasts for J2021+3651 and CTA 1: J2021 gives no forecast (counted as a loss for t₀); CTA 1's forecast is due in February 2027 and wins only if it glitches before 6 September 2027

**Tier T** (pre-registered, blind: neither next glitch has happened in the data). **Status:** computed as registered; not refereed. The outcome is pending.

**Provenance:**
- **Pre-registration and code freeze:** `../prereg/B14-blind-forecasts-j2021-cta1.md` with `../analysis/b14_forecasts.py`, commit `42859b2` (2026-11-30 01:18 CET), before any t₀ was computed.
- **Protocol:** B8's `fit_t0`, unchanged.
- **Numbers:** `B14-forecasts.json`.

## Forecasts
| Pulsar | Glitch t_g (MJD) | ν̇_pre (Hz s⁻¹) | ν̇_post (Hz s⁻¹) | ν̈ (Hz s⁻²) | t₀ (d) | t₀ forecast | Baseline b (d) | Baseline forecast | Elapsed at data end (d) |
|---|---|---|---|---|---|---|---|---|---|
| J2021+3651 | 60289 | −8.8826×10⁻¹² | −8.9178×10⁻¹² | **−2.64×10⁻²²** | none (ν̈ ≤ 0) | — | 1483 | 61772 (2 Jan 2028) | 1083 |
| CTA 1 (J0007+7303) | 60872 | −3.6098×10⁻¹² | −3.6142×10⁻¹² | +8.92×10⁻²³ | **575** | **61447 (11 Feb 2027)** | 1064 | 61936 (14 Jun 2028) | 500 |

**J2021+3651.**
- **Why there is no forecast:** in the first 400 d the spin-down did not relax back. It grew slightly (ν̈ < 0), and the fitted Δν̇ is small (ν̇_pre − ν̇_post = 3.5×10⁻¹⁴, or Δν̇/ν̇ ≈ 0.4%). So the vortex-creep relation gives no forecast.
- **Score:** by the registered rule this interval already counts as a **loss for t₀**, whatever happens next. The baseline forecast stands for the record.

**CTA 1.**
- **The forecast:** t₀ = 575 d, so t₀ predicts the next glitch for 11 February 2027 (MJD 61447). The average rhythm predicts 14 June 2028.
- **Crossover:** the two forecasts are equally wrong for a glitch √(575 × 1064) = 782 d after t_g, that is MJD 61654 (6 September 2027).
  - A next glitch (Δν/ν ≥ 5×10⁻⁷) before then is a win for t₀.
  - None by then is a censored miss.
- **Sensitivity baseline** (registered as a sensitivity only): including Yu et al.'s 58771 glitch gives b = 931 d (61803), and the crossover moves to MJD 61604 (18 July 2027).

**H_B14 (blind skill):** t₀ wins neither interval → not supported; both → supported; one → inconclusive.
- J2021 is already a loss, so H_B14 can now only end **inconclusive** (if CTA 1 glitches before MJD 61654) or **not supported** (if it does not).
- The registered prediction was "not supported".

## Context (not part of the score)
- **Across the blind and hindsight tests so far:**
  - Vela, 2 of 5 (B1);
  - J1023, 0 of 2 (B8, blind);
  - J1023 hindsight, 1 of 3 (B6/B7);
  - now J2021, 0 of 1 (B14).
  - CTA 1 is open.
- **J2021's case is the creep relation's simplest failure:** without a positive ν̈ in the early recovery, there is nothing to extrapolate.

## How and when to score
- **The B8 rerun** after MJD 61400 (late December 2026) already refreshes LAT photons. The same query window can be used for a CTA 1 (and J2021) B10 search, with B13's parameters.
- **Decisive dates:**
  - **CTA 1** is decided by MJD 61654 (6 September 2027) at the latest. A LAT query to about 61710 (the 56-d window completing after 61654) is needed to call a censored miss.
  - **J2021's** interval needs its next glitch only for the record.
- **Score with:** `python3 -I analysis/b14_forecasts.py score --target J0007+7303 --next <MJD> --data-end <MJD>`.
