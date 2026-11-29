# Frontier work log and queue (autonomous run, 2026-11-20 → 2026-11-22)

## Wrap-up (2026-11-29 13:19): where the frontier stage stands at the weekly reset
- **The main result, refereed.** Blind tests on public Fermi-LAT photons show that the vortex-creep recovery relation t₀ = Δν̇/ν̈, measured from the first ~400 days after a glitch, does not forecast the next glitch.
  - **Vela (B1, B2):** 2 of 5 wins against its own average rhythm, every forecast early, because the recovery slows during each interval.
  - **J1023−5746 (B6, B7):** the registered tests failed at the measurement stage. Post hoc: 1 of 3 wins, errors both ways, no slowing.
  - **So** the published in-sample agreement (V1; GU22 would pass B6's bar 4 of 4) does not carry over to blind forecasts. J1023 does not reproduce Vela's early bias or drift, though three post-hoc intervals cannot show that those are Vela-specific.
- **B8, the one strictly blind test (pre-registered; outcomes uncatalogued):** Fermi-LAT photons show J1023−5746 glitched in 2021-12 and 2024-01 (Δν/ν 3.8 and 3.6×10⁻⁶), and probably in 2026-06. None of these is in the Jodrell Bank catalogue.
  - GU22's forecast of the 2021 glitch was a hit, at z = −1.4, though J1023's average interval was closer.
  - The early-recovery t₀ lost both scored intervals to the average rhythm.
  - The full-recovery criterion was met only formally (registered: supported). The 2019–2021 case is uninformative, and the 2021–2024 one is about 1σ from the limit.
  - **Pending:** rerun `b8_after2019.py measure` and `score` after about MJD 61400 (late December 2026). The registered rule then confirms or rejects the 2026 candidate, which would score J8. If the candidate is real, the blind t₀ wins J8 (H_B8a stays "not supported"), and H_B8b becomes "inconclusive" (J8's end share would be −12%).
- **Side results:**
  - B5: Vela's pre-glitch spin-down does not constrain its braking index.
  - R1: recovery state does not detectably predict glitch size.
  - R3: Vela's size alternation is not established in other pulsars.
  - G1–G3: glitch timing is non-Poisson but only slightly predictable.
  - T01–T04: published forecasts and correlations scored.
- **Still open, and scored automatically** (`python3 -I analysis/score_registered.py run`, about monthly):
  - B4: forecasts of Vela's next glitch from its post-2024 recovery, plus the end-state follow-up;
  - R2-P: the size of Vela's next large glitch;
  - G1 and G2-P: forecasts for 34 and 7 pulsars;
  - the Vela head-to-head and T04, which resolves by 2027-04-11;
  - T02, after 2031 or 10 pairs.
- **Next, if work resumes:**
  - a third pulsar, registered with the B6 lessons: self-test parameters taken from the pulsar's local spin-down, false peaks rejected by tracking, and no interval decided by one window;
  - the B8 rerun after MJD 61400, to resolve J8;
  - a delayed-relaxation (GU22 Eq. 6) test, which needs data beyond 400 d, so it would be a hindsight test rather than a forecast.
- **Process note:** an 11-hour idle gap on the night of 28/29 November came from a self-matching completion check (see the log).

## Update (2026-11-28 17:28): the blind tests on Vela, the result the frontier stage was aiming for
- **B1, refereed: the decisive test.** I measured Vela's spin-down recovery after each of five glitches from Fermi-LAT photons (a numpy-only pipeline; installing PINT was not permitted). Using only the first 400 days, the vortex-creep relation t₀ = Δν̇/ν̈ forecast the next glitch no better than Vela's own average rhythm: it won 2 of 5. It forecast every one early. A leave-one-out bias correction still wins only 2 of 5.
- **B2, refereed: why.**
  - Vela's post-glitch recovery slows during each interval, so the late recovery rate is invisible early (5 of 5 by the sign test, clear in four).
  - A model-free check shows Vela glitched within about 10% of full spin-down recovery in 3 of 5 intervals. 2013 glitched about 28% unrecovered, and 2021 well past recovery.
  - So the vortex-creep picture holds as a consistency relation in most intervals, but it cannot be used to forecast from early data.
- **B4, open: a genuine forecast from the post-2024 recovery.** The 400-day estimate is 2026-12-01, next to Grover et al.'s 2026-12-03. The all-data estimate is 2027-08-16, and the bias-corrected one 2027-07-16. Scored automatically by `analysis/score_registered.py run`.
- **Evening revisions, after a second referee round:**
  - "Near full recovery" is 3 of 5 uncorrected and 2 of 5 for n = 1.4–2.9 (B5). It measures change in end state between glitches; 2013 early and 2021 late are robust. Akbal et al.'s own 1969–2010 table has 9 of 15 intervals beyond 10%.
  - Hindsight completion estimates also win only 2–3 of 5, so B1's win count was a hard bar.
  - **B5 (refereed):** Vela's pre-glitch spin-down 2010–2024 does not constrain its braking index (n = −0.8 ± 1.8, t 68%); no tension with 2.8–2.9 is claimed.
  - **B4 addendum:** the recovery is still 23% short. A mini-glitch pattern was checked against the longer record and is not supported. The calendar window is replaced by a post-glitch end-state test.
- **New pre-registered tests, evening of 2026-11-28:**
  - **R1:** Vela's recovery state at a glitch does not detectably predict its size (ρ = +0.30, p = 0.11; refereed).
  - **R2-P:** a registered forecast that Vela's next large glitch is below the median size (P = 0.64), from a post-hoc size alternation.
  - **R3:** that alternation is not established outside Vela (pooled lag-1 ρ = −0.18 against a null of −0.05, p = 0.08; five of six pulsars lean negative).
- **A second pulsar, night of 2026-11-28/29 (B6, B7 on J1023−5746):**
  - **Registered tests not testable.** Two design flaws stopped every forecast: a ν̇ fold grid too narrow for J1023's real spin-down, then an outlier rule that masks. Both were caught and reported; neither verdict was read off a failed measurement.
  - **Post hoc, with a tracking rule fixed blind only to I2 and I5** (I1, I3 and I4 t₀ had been printed by the A2 scoring): no blind skill (1 of 3 wins, median error 0.58), and errors in both directions. The one early forecast depends on its pre-glitch reference. t₀ drifts with the fit window in 1 of 3, and in 0 of 3 at 5 µHz tolerance. In hindsight, J1023 glitched at or after full spin-down recovery in all three measurable intervals (+24%, −2%, +24%).
  - **J1023 shows neither of Vela's patterns.** Three intervals cannot show those patterns are Vela-specific. In neither pulsar does the early recovery forecast the next glitch. GU22's own J1023 fits time the glitches by the end of a delayed relaxation at 548–1110 d, beyond any 400-d window. Refereed: "needs revision", applied.
- **Everything is consolidated** in `paper/glitch-forecasting.md` and in the tree note.

## Wrap-up (2026-11-22 02:27): the queue is empty, so the loop stops here
**Breakthrough: none.** The strongest results are careful, refereed and pre-registered, but each is either partly known or awaits a decisive test. All work is committed and pushed (public repo `aaryaray1/chanda`, latest commits listed below).

**Results, all pre-registered before scoring and refereed:**
- **V1, the most consequential.** Published vortex-creep "times to the next glitch" track the observed intervals in-sample: within-pulsar ρ = +0.66, and better than the pulsar's own mean in 25 of 34 pairs.
  - Glitch size alone tracks the intervals almost as well (ρ = +0.46).
  - The fits span the interval, so this is consistency, not forecast skill.
  - The one clean forecast made beforehand did worse than the baseline.
  - **The decisive test**, a blind fit to the early recovery from public Fermi-LAT timing, needs timing software not installed here.
- **G1–G3, method transfer from earthquake forecasting** (CSEP-style out-of-sample information gain, new for glitches):
  - Glitch timing is significantly non-Poisson against a calibrated null.
  - A two-parameter renewal forecast is calibrated: 208 of 231 inside its 90% intervals.
  - Large glitches carry the reservoir sign (7 of 7 pulsars; 14 of 14 with a looser cut). Small glitches look Poisson.
  - There are no aftershocks beyond about a month. The earlier "refractory" headline was withdrawn: it was the catalogue's resolution.
- **T04, a scorecard of every published next-glitch forecast.**
  - 2 of 6 primary forecasts fell within 1σ, and 4 are overdue, one a confirmed miss.
  - It added a missed failed forecast, and withdrew two headlines.
- **T01, T03:** done before this weekend's mandate update (see the Done section).

**Registered, to be checked:**
- next-glitch forecasts for 34 pulsars (G1);
- next-large-glitch forecasts for 7 pulsars (G2-P);
- **a Vela head-to-head that resolves by 2027-04-11**: Grover et al. 0.71, empirical renewal 0.31, our models 0.13;
- T02.

`analysis/score_registered.py run` scores them all against the live catalogue.

**Map and audit:**
- **Audit complete:** 789 quantitative records checked. 6 registry errors fixed (C0064, C0657, C1506, C1737, C2021, C2479), 12 false alarms dismissed, and 7 records the model skipped audited by hand.
- **Map:** 23 new connections, including an analogue-gravity node. The registry holds 2907 connections.
- **Filing:** results are filed in `knowledge/.../compact-objects/reviews/pulsar-glitch-statistics.md`.

**Toolkit:**
- `physlib verify` now requires title words in order, with the journal title via DOI as a fallback. It caught one of my wrong arXiv IDs on Saturday.
- New commands: `add-records`, and an `audit-report` that lists skipped records.

**Errors I made and caught:**
- I logged wrong times twice; they are corrected from git.
- I gave one wrong arXiv ID and one wrong paper title; the verifier caught both.
- I mis-stated a computed mass in an audit note; it is corrected.
- I extracted two wrong V1 pairs; the referee caught them.

**Next steps for the user:**
- Run the scorer monthly.
- For V1, install timing software (PINT) to run the blind early-recovery test.
- Optionally ask the vortex-creep authors for pre-glitch-only fits.

Key commits: T04 `bc81173`/`7d39a96`; G1–G3 `a95b9cb`…`ac8cf79`; Vela registration `df1f37a`; V1 `71011da`/`5c3540f`/`2e5096e`/`25c2431`; audit `bf7f1a0`; map `30c537f`; verifier `447d07e`.

**Mandate.** On 2026-11-20 (~23:30 CET) the user asked for work to continue overnight and through the weekend, until the end of Sunday 2026-11-22, resuming after usage limits reset, with the rest of the week's budget. Each loop iteration reads this file first, takes the top open item, works on it, and logs the result here before scheduling the next wake-up.

**Mandate update (2026-11-21 ~15:50, from the user):** "commit and push, and continue. stop asking for my input, find a breakthrough, or advance enough to find one." So decide the queued questions myself (map additions, filing results), push after each commit, and put the main effort into a candidate breakthrough.

**Mandate update (2026-11-27 21:20, from the user):** "continue, you have till this sundays reset to use. i want to use claude tomorrow in the afternoon, so be aware of that and factor it." So: spend the remaining weekly quota before Sunday's reset, but no work during Saturday afternoon; keep usage lean (local computation, few subagents).

## Standing rules
- **Commits:** commit all work, using `git -c user.name="Aarya Ray Chaudhuri" -c user.email="aaryaray2502@gmail.com"` and the session attribution lines. **Push after commits** (user, 2026-11-21). HTTPS has no credentials here, so push over SSH: `GIT_SSH_COMMAND="ssh -o BatchMode=yes -o StrictHostKeyChecking=yes" git push git@github.com:aaryaray1/chanda.git master`. The repo is public: scan for secrets before every push. Never commit `.claude/settings.json` or `library/fulltext/`.
- **Pre-registration first:** a test's plan and code are committed *before* its data are read. Deviations are reported in the results.
- **Registry changes:** through `connections_pipeline.py apply-audit` (after recomputing the flagged claim and confirming it against a source) or `add-records` (new connections with verified sources). Record each change below.
- **Off limits:** never print secrets. Do not edit `~/.config/chanda`, `~/.claude`, `.claude/settings.json`, or the systemd units.
- **Citations:** every cited paper passes `physlib.py verify`. Label confidence. Flag contested claims.
- **Quota:** the pipeline audit runs on its own (cap raised to 10 units a day on 2026-11-20; set `audit.per_day` back to 2 after Sunday if any packets remain). Interactive work uses the main session. Subagents are kept for referee passes and specialist checks.

## Queue (top = next)
1. **Audit follow-up: done** (2026-11-22 02:26). All 20 packets audited (789 records). 6 registry errors fixed, 12 false alarms dismissed, 7 skipped records audited by hand. The pipeline reports DONE. Earlier text: after each batch of audit packets, run `audit-report`. Check each `error`, each arithmetic mismatch and each skipped record (no verdict) by hand: recompute, read the source. Packets 13–20 run after midnight on Sunday. Record each verdict in `connections/pipeline/audit/audit-manual.jsonl` and apply verified fixes with `apply-audit`.
2. **Registered forecasts (recurring, from now until they resolve):** run `python3 -I analysis/score_registered.py run` about monthly. It fetches the live catalogue and scores G1 (34 pulsars), G2-P (7) and the Vela head-to-head, which resolves by 2027-04-11. The baseline run on 2026-11-21 has everything open. T04 and T02 have their own runs, printed by the scorer.
   **Open forecast:** after MJD 61506 (2027-04-11), score Grover et al.'s Vela window with a fresh catalogue (T04 `--catalogue`). After 2031-11-20, or once 10 pairs exist, run T02. Neither falls in this weekend.
3. **Test track: no open candidates** (closed 2026-11-21 15:00; see the log). A new slot needs a published *falsifiable forecast* with public data that nobody has scored yet.
4. **Map additions: done** (2026-11-21 15:21): 23 records added as C3013–C3035 via the new `add-records` command (28/28 sources verified). The records are kept in `../pipeline/added.jsonl`, so a re-finalize keeps them.
5. **Filing results in the tree: done** (2026-11-21 15:43). `knowledge/09-astrophysics-and-cosmology/stellar-astrophysics/compact-objects/reviews/pulsar-glitch-statistics.md` summarises T01–T04 and G1–G3 with tier and status. `docs/CONVENTIONS.md` now allows results notes in `reviews/`. Discord is not posted: the pipeline runner posts there itself, and nothing in the mandate asks for it.
6. **Glitch statistics track (G1–G3): done** (2026-11-21/22). Refereed, revised and filed in the tree note. A refractory test among large follow-ups only still needs more large-glitch pairs or a second catalogue.
7. **Vela blind-test track (V1, B1, B2, B4), the main breakthrough effort since 2026-11-27:**
   - V1, B1 and B2 are run, refereed and revised. Their systematics are checked, and the corrected pipeline lives in `analysis/b1_systematics.py`.
   - **B4 is open:** forecasts in `results/B4-forecasts.json` (`c62eac3`). `score_registered.py run` scores them once the next Vela glitch with Δν/ν ≥ 10⁻⁷ is in the Jodrell Bank catalogue. An ATel usually comes first, but the registered rule waits for the catalogue.
   - **When Vela glitches:** add it to B1/B2 as a sixth interval (`b4_prospective.py` already measures it), then re-run the scorer.
   - **Then the addendum test** (fixed before the outcome; steps in `results/B4-prospective-vela-recovery.md`, using `analysis/lat_fetch.py` and `analysis/b4_followup.py`): extend photons to t_next − 7 d, and measure the end state as B2's local slope and as the full-interval fit's ν̇ at t_next, with and without B5's secular correction. The full-recovery criterion holds if both lie within ±10%. The scorer lists small glitches catalogued in the interval.
   - **B8 rerun (open):** after MJD 61400 (late December 2026), fetch photons up to the new data end with `analysis/lat_fetch.py` (2°, J1023 position), then run `analysis/b8_after2019.py measure --query <B6 query c> <new queries> --store <scratch>/b8_windows.pkl` and `score`. The registered rule then confirms or rejects the 2026-06 candidate and scores J8.
   - **Second pulsar: done post hoc** (B6, B7 on J1023−5746, `results/B6-blind-j1023-recovery.md`). Photon weighting and 56-d windows make it measurable, contrary to the earlier "not feasible" note. A third pulsar would need a fresh registration that uses the lessons in that note.
8. **Wrap-up before the weekly reset (Sunday 2026-11-29):** a summary at the top of this file, then a final report to the user.

## Done
- 2026-11-20:
  - T01 pre-registered (`bf6476f`) and run (`f752941`): P1 survives, P2 inconclusive;
  - T02 pre-registered (`ca28318`), to be tested later;
  - audit stage built and running (2/20 packets);
  - C2021 fixed via `apply-audit`;
  - analogue-gravity node added.
  - T03 pre-registered (`883d299`) and scored (`20a58fe`).
- 2026-11-21: T04 forecast scorecard pre-registered (`5b6f6a8`) and scored; T03 framing corrected (retrospective, not prospective).
- 2026-11-21: map additions drafted (23 records, `map-additions.jsonl`); frontier track screened (no new claims).
- 2026-11-20 (late): T01 referee (F6) applied (`020a9f1`); T03 reading corrected (`611eea7`).
- 2026-11-21: T04 and T03 refereed (F6) and revised: 7 forecasts added as an addendum, one-per-event counting, strict prospective labels, both headlines withdrawn. Second referee round applied the same day (text fixes; every number reproduced).

## Log
- **2026-11-20 23:50:**
  - T02 pre-registered (`ca28318`). It uses glitches unseen in the 2026-11-20 snapshot, not only glitches after that date, because southern-pulsar glitches after about 2018 are largely uncatalogued.
  - T03 (Melatos & Drummond 2019 next-glitch forecasts): all 3 pass at two sigma. The HP baseline fails on J0631+1036 (z = +5.7). Committed `883d299` and `20a58fe`.
  - Audit cap raised to 10 a day. The T01 referee is running.
- **2026-11-20 23:58:**
  - The T01 referee returned: no fatal issues, arithmetic reproduced exactly, 8 major issues of framing, power and selective reporting. All fixed in `020a9f1`.
  - The fixes: a reproducible `posthoc` subcommand, both data snapshots archived, novelty downgraded to *partly known* (Zhu et al. 2025 on the Crab), no registry change.
  - Key new fact: one 2.2×10⁻⁹ Crab glitch at MJD 57839.8 flips the 2018 backward hint from r₋ = 0.69 to −0.07.
  - T03 reading corrected (`611eea7`).
  - Lesson for later results: report every post-hoc variant, quantify power, and separate catalogue revisions from new data.
- **2026-11-21 00:35:** audit follow-up. 6/20 packets done (237 records).
  - **Hand-checked all 7 flags:** 3 were real and are now fixed in the registry, 4 were the auditor's mistakes.
    - **Fixed:** C2021 (wrong factor in the Unruh formula), C0657 (Lighthill pressure missing 1/c₀²; units checked with sympy), C0064 (centrifugal sign convention).
    - **Dismissed:** C0229 (unit slip in the auditor's expression), C0455 (order-of-magnitude claim held to a 15% tolerance), C0865 (no stated number to compare), C0245 (the auditor's group-velocity derivation was wrong; sympy).
  - **Improvements:** `brief-audit.md` now lists those four false-alarm patterns. `audit-report` now keeps hand reviews: `audit-manual.jsonl` overrides the model, and the report lists fixed and dismissed records separately.
  - The pipeline code changes are uncommitted, per the commit rule.
- **2026-11-21 00:32:** test, frontier and map tracks.
  - **Solar Cycle 25 forecasts:** dropped. Evaluations exist (Jouve et al. 2025 validation; a 2026 review of solar-cycle prediction).
  - **The link between glitches and the earthquake time-predictable model:** published (Zhou et al. 2026, arXiv:2609.38837), but missing from the map, so it became a map addition.
  - **Frontier track:** read the top 24 low-overlap link-prediction pairs. All are textbook links or known analogies (CMB recombination, neutron transport, Mathieu/Hill in preheating and accelerators, the photon ring as an unstable orbit), so no specific uncharted claim. Closed.
  - **Map track:** drafted `connections/frontier/map-additions.jsonl`, 23 records:
    - the 18 well-charted missing pairs;
    - glitches ↔ time-predictable earthquakes;
    - four analogue-gravity links (acoustic metric, BEC Hawking radiation, fibre horizons, Weyl anomaly).

    Every source is verified (27/27), the schema passes `connections_pipeline.py check`, and every formula was hand-checked (the Hawking–Page temperature fixed to state AdS₄ and AdS₅). Not in the registry: awaiting the user's OK.
- **2026-11-21 00:33:** T01 prior art closed.
  - Screened the abstracts of all 39 INSPIRE citers of arXiv:1809.03064. No per-glitch test of P1 or P2 on post-2018 data, so the narrow verdict stands.
  - Added to the results: Liu et al. (2019), no backward correlation in B1737−30, consistent with P1 (in-sample); and Carlin, Melatos & Wheatland (2023), the forward correlation absent in solar flares.
  - ADS citers outside INSPIRE are not screened.
- **2026-11-21 00:41:** T04, a scorecard of published next-glitch forecasts.
  - **Pool:** 12 forecasts, taken from the *first* arXiv versions of 5 papers.
    - Akbal et al. (2017), v1, forecast 2018-06-17 ± 164 d; v3 rewrote it after the outcome.
    - Gügercinoğlu et al. (2020), v1: Vela, J2111+4606, J2229+6114; v2 adds J1023−5746.
    - Zhu et al. (2025), v1: Crab.
    - Grover et al. (2025), v1: Vela, still open.
    - Melatos & Drummond (2019).
  - **Pre-registered** in `5b6f6a8`.
  - **Calibration:** 3 of 7 numeric forecasts within 1σ (binomial p = 0.15), 6 of 7 within 2σ, mean z = −0.06.
  - **Against the renewal baseline:** the forecasts were closer in 4 of 7. For Vela, the baseline beat both prospective vortex-creep forecasts.
  - **Not scored:** two γ-ray pulsars lack catalogue coverage (unresolved). The Grover et al. Vela window is pending until 2027-04-11.
  - **Deviation:** J2229+6114's anchor matched by identity (MJD 58396 in the paper, 58424 in the catalogue).
  - **Correction:** found that T03's forecasts were retrospective, not prospective; T03 is corrected.
- **2026-11-21 14:40:** T04 and T03 refereed (F6) and revised.
  - **Interruption:** the monthly spend limit stopped the session at 00:59, mid-revision. The loop's retries at 01:13 and 01:34 hit the same limit, and a laptop restart ended the session. Resumed at 14:23 from this log and the session transcript.
  - **Referee verdict:** needs revision, with one fatal issue. A failed forecast was missing: Zhu et al. (2026), arXiv:2601.12130, a major Crab glitch by August 2026. I had skipped it because it was withdrawn. The withdrawal was administrative: a duplicate of arXiv:2506.02925, whose 2026-06-18 revision drops the forecast without comment.
  - **Added as an addendum** (outside the registered pool): ZH26 (false), AK17m (Akbal's third scenario), LI24a–c (Liu et al. 2024, Table 4: one pending, two overdue or not catalogued), GR25vc (Grover's vortex-creep forecast), and GU20e (a postdiction, listed and not counted).
  - **One forecast per event:** 2 of 6 within 1σ (P = 0.085), 5 of 6 within 2σ. Post hoc, Σz² = 18.9 on 6 (p = 0.004), or p = 0.18 without the one 3.4σ miss. The forecast beat the renewal baseline in 3 of 6.
  - **Withdrawn headlines:** "roughly calibrated" and "a naive renewal baseline beats the Vela forecasts", both from the title of `b121af9`.
  - **Other fixes:** AK17's prospective label (v1 came out about 6 h after the glitch); GU20c's bound had passed before publication; the registered *overdue* verdict is restored for GU20b and GU22d; GR25 is relabelled as Bayesian; T03's "honest uncertainties" is softened.
  - **Prior art:** none of the 97 INSPIRE citers of the six forecast papers scores the forecasts. OpenAlex returned 503 and Semantic Scholar was rate-limited, so neither was searched.
- **2026-11-21 14:50:** audit follow-up, packets 7–12 (12/20 done; today's cap of 10 is used, and the last 8 run on Sunday).
  - **Hand-checked 4 flags:** 2 were real and are fixed with `apply-audit`, 2 were the auditor's mistakes.
    - **Fixed C1737** (proton radius): the map had m_r³c⁴/(ħc)², which is a mass. The c⁶ form gives 5.1975 meV/fm² for the muonic-hydrogen 2S shift (sympy, CODATA 2022).
    - **Fixed C1506** (Kondo): for H = J S·s with s = σ/2, scaling is dg/d ln D = −g² and T_K ~ D e^(−1/g) (Affleck 2008, arXiv:0809.3474, eqs 1.15–1.25). The record had the Pauli-convention factors. The auditor had called this *minor*.
    - **Dismissed:** C1107 (eB = m_π² is 3.3×10¹⁴ T; "~10¹⁴ T" is the literature's order of magnitude) and C1178 (the Earth-twin contrast is 1–2×10⁻¹⁰ at quadrature; the auditor used full phase).
  - **Skipped records:** the model silently returned no verdict for 5 records (C0493 and C0536 in packet 3, C0656 and C0706 in packet 4, C2013 in packet 12). All 5 were audited by hand, and all are correct. `audit-report` now lists any record in a finished packet that has no verdict.
  - **Brief:** `brief-audit.md` gains one false-alarm pattern (wrong observing geometry) and one under-call (a convention mismatch that changes an exponent is an `error`).
  - Registry and pipeline changes are uncommitted, per the commit rule.
- **2026-11-21 15:00:** test track, the last two ideas closed without a test.
  - **Carlin & Melatos (2020), ρ₊ > 0.25 in every pulsar:** T01 already checked it on the 2026 catalogue (exploratory, since T01 had seen those values). A clean test needs unseen glitches, which is what T02 waits for. Nothing to add this weekend.
  - **Millhouse et al. (2022), arXiv:2202.01930, λ = A(τ/1 yr)^(−γ):** a population-average rate law. Testing it on post-2021 counts needs each pulsar's monitoring span. The catalogue does not list spans, so a zero count cannot be read as zero glitches, and catalogue lag adds to it. Not testable cleanly with public data reachable here.
  - **T04 second-round referee:** running in the background on the revision (`bc81173`).
- **2026-11-21 15:40:** T04 second referee round, verdict "needs revision" for text only. Every number reproduced, and every first-round item was fixed or partly fixed. Applied:
  - **The Answer now reports the four overdue primary forecasts.** If they are real misses, 5 of 10 are within 2σ, and the misses are four late and one early. The referee wrote "all misses are late", which overlooks the early Akbal miss.
  - **LI24b is a confirmed miss.** Liu et al.'s own post-glitch timing solution for J1420−6048 runs to MJD 59453 with no glitch, so z ≥ +4.7. The code now handles this case through a `no_glitch_until_mjd` field (declared post hoc).
  - **Primary rule stated**, with a sensitivity line: if Zhu's 2025 window is primary, 1 of 5 are within 1σ (P = 0.038).
  - **ZH25b's baseline win is weak.** Conditioned on no glitch before publication, the baseline misses by −289 d and the forecast by −316 d.
  - **Quotes made verbatim:** AK17b and AK17m are relabelled by the paper's own scenario names, and the GR25vc quote now uses [...]. The LI24c conflicts between text and table, and between paper and catalogue, are noted.
  - **Code:** summaries report the registered and the strict prospective rules, and overdue counts. The self-test now covers the strict boundary, both window kinds, the alternative target, lower-bound HP, the confirmed-miss rule and the summary filters.
- **2026-11-21 14:58–15:33:** commit and push, then the breakthrough track (G1–G3, all pre-registered before their data were scored).
  - **Push:** HTTPS has no credentials, so pushing goes over SSH (rule above). The repo is public: every commit is scanned for secrets, and `.claude/settings.json` and `library/fulltext/` stay out.
  - **G1** (`a95b9cb` → results): a forecast competition with CSEP-style information gain (method transfer from earthquake forecasting), on 14 pulsars and 231 forecasts.
    - Log-normal renewal forecasts are **calibrated** out of sample (KS p = 0.55; 90% coverage 208/231). The published forecasts scored in T04 are not.
    - The gain over Poisson is small (+0.098 nats per forecast, not significant).
    - Size–wait slopes are positive in 13 of 14 pulsars.
    - Prospective forecasts for 34 pulsars are registered.
  - **G2** (`6c3a9be` → results): the same competition by size class.
    - **Small glitches** are Poisson-like, and their sizes worsen forecasts. This holds in all three runs.
    - **Large glitches** show the reservoir sign in 7 of 7 pulsars, and 14 of 14 with a looser cut (p = 6×10⁻⁵). Recovery cannot hide large glitches, so that sign is physical.
    - Vela's forecasts are ruined by its 1994 doublet.
  - **G3** (`0f14460` → results): **no aftershocks.**
    - Quick follow-ups: 15 against 36.4 under Poisson (p < 0.0002).
    - They do not follow large glitches, and they are not smaller, so there is no Båth's-law analogue.
    - Unlike earthquakes, glitches are not triggered failures. Part of the deficit may be recovery masking.
  - **Map:** the 23 additions are in the registry (2907 connections).
  - **Running:** the referee on G1–G3, and paper-scout for F3 prior art.
- **2026-11-21 15:33–15:40:** the Vela head-to-head was registered, and the referee and prior-art reports on G1–G3 arrived.
  - **Registered `df1f37a`:** forecasts of the next large glitch for 7 pulsars, plus a Vela test that resolves by 2027-04-11. P(a large Vela glitch in that window): Grover et al. 0.71, empirical renewal 0.31, G2 models 0.13.
  - **Prior art (paper-scout):**
    - G1's out-of-sample forecast scoring appears new for glitches; its result is partly known (Melatos & Drummond 2019).
    - G2 is an out-of-sample check of Fuentes et al.'s (2019) in-sample "two triggers" picture.
    - G3: Melatos & Warszawski (2009) proposed aftershocks as a test of coherent noise against avalanches, as a size-to-size prediction. Carlin & Melatos (2019) found no positive size autocorrelation in the top five pulsars. No Omori or ETAS test of glitches was found.
  - **Referee:** G1 needs minor revision, G2 and G3 need revision. Every number reproduced byte for byte, and the pre-registrations preceded their results. The two key points, both checked with the new post-hoc script `g_nulls.py`:
    - **G3's deficit is resolution.** It vanishes for waits of at least 20–60 days, and the Crab and Vela show none. The "refractory period" headline is withdrawn. The result is now "no resolvable aftershocks beyond about a month".
    - **Zero is the wrong baseline for IG.** Against a calibrated Poisson null, the renewal model's gain is significant for any size (P < 0.001; 0.001 without J1420−6048) and for large glitches (P < 0.001; 0.007 without it), but not for small ones (P = 0.11). Small-glitch sizes add nothing (shuffle null P = 0.66).
  - **Also fixed:**
    - G2's robustness claim is narrowed to J0537, Vela, J1413 and J1740, and J1420's influence is stated.
    - G1's evaluation amendment now uses a rule: P > 0.95 picks 13 pulsars, and the primary test is named.
    - G3: three quick pairs above 10⁻⁷, not two; H11 is uninformative; the undeclared dropping of unsized glitches is now listed.
    - These log times were wrong (I had guessed them) and are corrected from git.
  - **Toolkit weakness:** `physlib verify` matches titles fuzzily, so my wrong Tsuzuki et al. title passed. It is fixed by hand. The verifier should be made stricter.
  - **Breakthrough status: none yet.**
    - The strongest results are out-of-sample confirmations of in-sample ideas: large glitches are non-Poisson with the reservoir sign; small glitches are Poisson.
    - The forecast-scoring method is new for glitches.
    - The nearest decisive test is the Vela head-to-head by 2027-04-11.
- **2026-11-21 15:42–15:45:** filing, scoring tool, and a replication decision.
  - **Filed** the glitch results in the tree (`697a6c6`).
  - **Fixed the verifier** (`447d07e`): titles must match in order, with the journal title via DOI as a fallback. Regression: 618/618 notes and 1969/1969 registry sources pass; the invented title fails.
  - **Wrote `score_registered.py`.** It tests itself with an injected Vela glitch. The baseline run on 2026-11-21 has no new glitches and everything open.
  - **ATNF replication (G4) dropped.** ATNF adds 109 glitches Jodrell Bank lacks, but only 9 after MJD 58500. Most of the difference is old glitches with different epochs, so a replication would largely reuse the same detections. A merged, de-duplicated catalogue would be the right input, but merging epochs and sizes (J1709−4429's 2018 size differs 50-fold) needs judgment calls best left to a curated effort.
- **2026-11-21 15:46–15:53:** V1, a meta-analysis of vortex-creep predictions of the time to the next glitch.
  - **Registered first** (`71011da`). The extraction and code were committed before the run (`5c3540f`): 36 pairs, 6 papers, 7 pulsars. J0537−6910 is excluded by the rule (no t_obs or epochs). Three papers had no pairs.
  - **Result** (`2e5096e`): in-sample, t_th tracks t_obs within pulsars (ρ = +0.71, p = 0.0001) and beats the pulsar's own mean in 24 of 34 (p = 0.012). The median |ln| error is 0.093 against 0.190.
  - **Post-hoc contrast** with T04's prospective forecasts:
    - The same model forecasting *before* the next glitch has a median error of 0.34 over the 3 resolved forecasts. Four more are overdue, and one is a confirmed miss.
    - Both glitches analysed before and after their successor moved toward the outcome: 0.31 → 0.014 (J2229+6114) and 0.16 → 0.021 (Vela 2019).
  - **Reading:** the in-sample agreement is a consistency relation (the fits span the interval), not yet forecast skill.
  - **The decisive test:** fit only the early part of each recovery from public Fermi-LAT timing. That is the next step if the referee agrees.
  - **Referee:** running.
- **2026-11-21 15:55–20:02:** the V1 referee ("needs revision") was applied. A usage-limit pause ran from about 16:00 to 20:00.
  - **Two extraction errors fixed:**
    - The J0738−4042 pair was the duration of a 2007 timing event, so it is removed.
    - J2229+6114's 2013 t_obs was the end of the recovery (975 d), not the interval (1628 d).
  - **Corrected registered results:** ρ = +0.66 (p = 1.5×10⁻⁴), and 25 of 34 against the baseline (p = 0.0045). The verdicts are unchanged.
  - **Post-hoc additions** (`v1_meta.py posthoc`):
    - J0537−6910 mapped to catalogue epochs: pooled ρ = 0.70–0.71 over 66 pairs. Within J0537−6910 the model tracks but does not beat the mean.
    - Grover et al.'s t₀ ± 3τ_nl convention: unchanged.
    - **Glitch size alone tracks the intervals,** ρ = +0.46. Much of t_th's information is the glitch size.
  - **Contrast rewritten:** only one forecast made beforehand is clean (Vela 2019). In all three resolved cases the model loses to the pulsar's own baseline.
  - **Revisions are mixed:** J2229+6114 converged after the outcome; Vela 2019 was kept unchanged by the same group; Akbal v1 → v3 stayed 375 d late.
  - **Reading:** the in-sample agreement is consistency, not forecast skill. The only partial-data fit (Gügercinoğlu & Alpar 2020, from 416 days of data) went the model's way.
  - **Citation slip:** I had given a wrong arXiv ID for Espinoza et al. 2017. The verifier caught it. I dropped the attribution, because its full text does not plainly state the claimed dispute.
  - **Filed:** V1 is added to the compact-objects results note.
- **2026-11-22 00:26–00:26:** audit packets 13–16 hand-checked (16/20 done; 17–20 run at 02:13).
  - **Errors:** 0.
  - **Three arithmetic mismatches, all dismissed:**
    - C2129: the record states no number; the auditor's own value had a unit slip (4.2×10¹² Hz is 4199 GHz).
    - C2321: Q_W = 72.9 for Xe-131 was compared with N = 77, which the record does not state.
    - C2355: the Raether limit e²⁰ = 4.9×10⁸ matches the literature's "~10⁸", a factor of 5.
  - **One skipped record:** C2175 (the MSSM Higgs bound), audited by hand and correct. With v = 246 GeV the one-loop term peaks at X_t = √6 M_S.
  - My first note quoted the wrong one-loop masses (124 and 136 GeV). The code gives 127 and 151 GeV, and the note is corrected.
- **2026-11-22 02:25–02:26:** audit packets 17–20 hand-checked. The audit stage is complete (20/20; the pipeline reports DONE).
  - **Fixed C2479** (quantum Monte Carlo): the Hubbard–Stratonovich identity as written integrates to exp(+Cρ²τ³/2), with the wrong sign and τ cubed (sympy). Corrected to ∫ds e^(−s²/2) e^(i√(Cτ)sρ), with a real coupling for attractive C < 0. The auditor had called it *minor*.
  - **Dismissed three false alarms:**
    - C2582: "Γ ~ neV" is a scale label; ⁵⁷Fe's linewidth is 4.7 neV.
    - C2583: the record's fC is Q_crit, which the auditor compared with the deposited charge.
    - C2631: n_e ~ 10³⁰ spans white-dwarf densities.
  - **C2458** (chiral anomaly) was skipped by the model, audited by hand, and is correct (Gaussian and natural units).
  - **Duplicate verdicts:** packet 18 returned two each for C2524 and C2583. The report keeps one per record.
  - **Audit totals:** 6 errors fixed (C0064, C0657, C1506, C1737, C2021, C2479) and 12 false alarms dismissed out of 789 records. 7 skipped records were audited by hand, all correct.
  - **Config:** `audit.per_day` is set back to 2 (it was raised to 10 for this weekend).


- **2026-11-27 21:23–21:28:** resumed under the new mandate.
  - **Scorer run on the live catalogue:** no glitch since the 2026-11-20 snapshot, so all 41 forecasts and the Vela head-to-head are still open.
  - **OpenAlex** (down last weekend): no prior scorecard of glitch forecasts. It surfaced Gügercinoğlu et al. (2025, arXiv:2506.22936, *A&A* 706, A216). For J0537−6910 that paper *assumes* each glitch comes at full recovery and solves for persistent shifts, so it adds no V1 pairs. One sentence is added to V1.
  - **Feasibility of the blind V1 test:** pip, venv, PyPI, the Fermi FSSC and the LAT data server are all reachable, with 180 GB free. The 3PC timing models are public (304 .par files) but carry one global ν̈ plus timing-noise terms, and no TOAs, so they cannot replace per-interval fits. A real test needs LAT photons plus the spacecraft file plus PINT. Target: Vela, whose 5 Fermi-era intervals have published t_th.
  - **Research note:** `paper/glitch-forecasting.md` consolidates T04, G1–G3 and V1 for experts, with 22/22 citations verified.
- **2026-11-27 21:29:** the blind V1 test is blocked on a permission.
  - Installing PINT into a scratchpad venv (`pip install pint-pulsar`) was denied by the auto-mode classifier. Not retried, and not worked around.
  - **Waiting on the user:** with permission, the Vela blind test can run Saturday evening and Sunday (see `paper/glitch-forecasting.md`, Decisive next tests 1).
  - **Scheduled:** a one-shot resume at Saturday 19:37 (session cron). Nothing runs during the user's Saturday afternoon.
- **2026-11-27 21:30–22:07:** B1, the blind Vela test, run without PINT.
  - **Pipeline:** a numpy-only one: a minimal FITS reader, Earth positions from JPL Horizons, spacecraft positions from FT2, and the annual TT→TDB term. This is my own analysis code; I installed nothing.
  - **Steps:**
    - Registered `0114c7b` before any download.
    - Five LAT queries (1.26 M events, 1.06 M after the zenith cut), submitted one at a time as the server asks.
    - Validated before scoring: H ≥ 2640 in every 14-day window, ν(t) continuous.
    - Froze the code (`c3ed7a1`), then scored.
  - **Registered verdict: not supported.** The linear-recovery relation beats Vela's own mean interval in only 2 of 5 (median |ln| error 0.216 against 0.188). All four sensitivity runs agree, with 0–2 wins.
  - **Post hoc:**
    - Every blind t₀ is early (5 of 5, p = 0.031; 24 of 25 across variants), with t_obs/t₀ between 1.11 and 1.96.
    - Rank tracking is ρ = +0.70, with an exact p = 0.12 at n = 5.
    - The measured ν̇_pre, Δν̇ and ν̈ are typical for Vela.
  - **Reading:** in-sample agreement (V1, 0.093) does not survive blinding (0.216). Either the late recovery is slower than the early recovery, or Vela glitches well after it has recovered. Only the simplest model form was tested.
  - **Filed:** in the research note and the tree note. The referee is pending.
- **2026-11-27 22:20–22:50:** the B1 referee, and B2.
  - **The B1 referee** ("minor revision"): the registered verdict holds, and the barycentring is verified. Applied:
    - **A fair comparison:** the published in-sample fits on the same five Vela intervals score 2–3 of 5 (medians 0.153–0.159). "Does not survive blinding" is dropped.
    - **The physical reading:** Akbal et al.'s full-interval Model 1 for 2010 has a lower ν̈ (0.86 against 1.43×10⁻²¹) and comes out 134 d late, so the recovery slows.
    - **Wording:** "no blind skill" rather than "fails". The baseline is named as the geometric mean. The sign test is reported two-sided (p = 0.063).
    - **Systematics** (`b1_systematics.py`): my 0.10″ Dec slip, the missing proper motion and centroid epochs give t₀ = 889, 892, 648, 767, 536, still 2/5 and all early. Bootstrap errors are ±8–25 d.
    - **Deviations listed:** the sensitivity files were not frozen; the <200-photon skip; the 2014 mini-glitch; the 2016 interval is 781.1 d.
  - **B2:** registered `5edb1c0` after B1, before any later photon; froze `7b0466b`; extended all five intervals (206 more windows).
    - **H_B2a supported:** t₀ grows with the fit window in 5 of 5 (p = 0.031), so the recovery slows.
    - **H_B2b not supported:** full-interval fits are closer in only 3 of 5, with a median error of 0.148.
    - **Reading:** the recovery decelerates, and even fits over the whole interval do not time Vela's glitches.
    - The pipeline reproduces Grover et al.'s 921.6 d (922 d) and nearly reproduces Gügercinoğlu et al.'s 1862 d (1749 d).
    - Robust to the systematics: 5 of 5, with a median error of 0.129.
  - **Filed:** the research note and the tree note are updated.
- **2026-11-27 22:50:** paused for the night, to keep quota for the user's Saturday afternoon.
  - **Saturday 19:37** (session cron, replacing the earlier one): run the scorer, referee B2, apply its fixes, report. Then continue until Sunday's reset.
  - **Not feasible with this method:** a second-pulsar blind test. J1023−5746 and the other vortex-creep γ-ray pulsars are about 60 times fainter than Vela, too faint for 14-day H-test windows without photon weighting and coherent timing, which need packages that cannot be installed.
- **2026-11-28 16:31–17:12:** the user's Saturday work is done ("you have till sunday reset"). Resumed at once and cancelled the 19:37 cron.
  - **Scorer:** no new glitch; everything still open.
  - **B4, prospective Vela forecasts:**
    - Registered `3918d50` before the data. Forecasts committed `c62eac3`, from 931 d of post-2024 recovery.
    - F_B1 2026-12-01 (next to Grover et al.'s 2026-12-03); F_full 2027-08-16; F_cal 2027-07-16 (range 2027-03-15 to 2029-05-27).
    - Baselines: the geometric mean has already passed; the arithmetic mean is 2027-02-01.
    - Wired into `score_registered.py`.
    - Integrity check: all ten B1/B2 queries returned a single photon file; only B4's three-year query was split, and it is handled.
  - **B2 referee** ("minor revision"): integrity and code are sound. Applied:
    - The drift is clear in four intervals and flat in 2016.
    - The slowing accounts for B1's early bias in 2–3 of 5, not all.
    - GU22's 2019 value is relabelled a forecast.
    - "Pipeline reproduces published fits" is dropped, the claim is restricted to the tested form, and the deviations are listed (duplicate photons at query boundaries, now removed in post-hoc code; the 2018 safe mode; the small glitches; the registration wording; correlated residuals).
  - **New post-hoc checks** (`b2_convergence.py posthoc`):
    - **Model-free:** ν̇ just before each next glitch, relative to pre-glitch as a share of the step: −1, −28, −2, −9, +25%. So Vela glitched near full recovery in 3 of 5; 2013 came early and 2021 late.
    - **Exponential-plus-linear:** crossings at 1070, 1873, 723, 924, 623 d (median error 0.077).
    - **Cubic:** the third derivative is negative in 4 of 5.
    - My first exponential fit was ill-conditioned (unscaled columns). Fixed with column scaling, and it now agrees with the referee's independent fit.
- **2026-11-28 17:27–17:33:** follow-ups to the B2 referee.
  - **Systematics re-run with duplicates removed:** t₀ still rises in 5 of 5 (781→1044, 819→1738, 598→687, 585→917, 535→647 d); full-interval median error 0.129. Added to B2.
  - **Leave-one-out bias calibration of B1** (`analysis/b1_loo.py`, exploratory): median error 0.132 against the baseline's 0.188, but still 2 of 5 wins; 2021 stays at 0.50.
  - **A ceiling on B1's test (post hoc):** the hindsight recovery-completion time (exponential-plus-linear crossing) also wins only 2 of 5 under B1's rule, with a median error of 0.077. So no recovery-based forecast could have passed B1's win count on these intervals. B1's verdict rests on its median comparison (0.216 against 0.188). Added to B1, B2, the research note and the tree note.
  - **Tree note:** B4 row added. V1 wording aligned with its results file ("carries much of the same information").
  - **Queue updated:** the Vela track and the B4 scoring rule.
  - **Summary page:** an HTML summary was written to the scratchpad. Publishing it as a private artifact was denied by the permission classifier, and I did not retry.
- **2026-11-28 17:33–17:35:** B4 addendum, committed before the outcome (`analysis/b4_addendum.py`, `results/B4-addendum.json`).
  - **Current state:** over the last 150 d, Vela's spin-down is still 23% of the glitch step short of its pre-glitch value. Past glitches came at −1, −28, −2, −9 and +25%. So by the vortex-creep criterion the glitch is not yet due; a glitch this winter would repeat 2013.
  - **F_explin:** an exponential-plus-linear fit to the 931 d gives 1147 d, 2027-06-20 (block bootstrap 2027-05-28 to 2027-08-14, too narrow).
  - **Backtest at the same length:** 0.12, 0.73, 0.49 on the three intervals longer than 931 d. Weak; recorded because it is scoreable. Wired into the scorer.
- **2026-11-28 17:35–17:37:** mini-glitch pattern (post hoc, exploratory).
  - The catalogue's only Vela mini-glitches since 2010 (MJD 56922, 59479) fall in exactly the two intervals that broke the full-recovery pattern (2013 at −28%, 2021 at +25%). That is 1 in 10 by chance.
  - **Caveats:** Vela never rises at Jodrell Bank, so catalogue completeness for tiny Vela glitches is unknown, and the two misses go in opposite directions.
  - **Falsifiable statement, committed before the outcome:** with no mini-glitch in the current interval, the next large glitch should come while the fitted recovery is within 10% of complete, 2027-03-02 to 2027-10-06. In `B4-addendum.json`, and the scorer reports whether the glitch falls in this window.
- **2026-11-28 17:37–17:38:** can our data check mini-glitch completeness? No.
  - A sliding cubic-plus-step search on the 14-day LAT frequencies (`analysis/b4_stepscan.py`) misses the catalogued 4.5 nHz step at MJD 56922 (fitted −1.6 nHz, z = −0.3).
  - Noise makes apparent steps of 7–20 nHz (|z| up to 5) in every interval.
  - So completeness needs phase-coherent radio timing. Recorded in B4.
- **2026-11-28 17:38–17:41:** prior art for the model-free check and the mini-glitch pattern (full texts already in `library/fulltext`).
  - **Akbal et al. (2017)** report, model independently, recovery complete at about the next glitch in every interval of their sample, which ends with 2010–2013. So our check is partly known: it confirms 2010, agrees for 2016 and 2019, and finds 2021 a new exception. Their persistent-shift forecast for the post-2013 glitch was borne out (the glitch came 138 d after it, inside 1σ). **[Corrected 2026-11-28 evening: that quote is from their v3, written after the glitch. Their v1 primary forecast missed at z = −3.36; see T04 AK17a/b/m.]**
  - **Grover et al. (2026)** caution that some reported small Vela glitches may be timing noise, and that the size–interval correlation breaks when small glitches are included. Both caveats added to B4.
  - arXiv and OpenAlex searches for Vela mini-glitch work returned nothing relevant; Semantic Scholar timed out.
- **2026-11-28 17:41–17:45:** whole-tree citation check, and B5 (braking index, post hoc).
  - **Citations:** 630 of 633 pass across 427 files. The 3 flags were quoted phrases in this log next to arXiv links, which the verifier read as titles; reworded.
  - **B5** (`analysis/b5_braking.py`, `results/B5-braking-index-posthoc.md`):
    - **Pre-glitch spin-down rates at six glitches (2010–2024)** scatter by 1.3×10⁻¹⁴ Hz s⁻¹, about 17 times their errors. 2016 matches Grover et al.'s table to 2×10⁻¹⁶.
    - **Braking index:** −0.8 ± 1.6 from all six. Grover et al.'s four epochs give 3.9 ± 2.3, consistent with their 2.94 ± 0.55. Without 2024 it is −0.4 ± 1.2. A positive n rests on the 2024 point, which ends the interval that overshot recovery by 25%.
    - Their four table values alone give 6.5 ± 1.1, so their 2.94 uses inputs not listed.
  - **Consequence for B2's model-free check:** secular spin-down moves the full-recovery reference by 2.4–7.3% of the step per interval (n = 1.4–2.9), so "within about 10%" holds in 2 or 3 of 5. To be added to B2/B4 after the referee returns.
- **2026-11-28 17:45–18:02:** referee on the B4 addendum and the new B2/B1 text: **needs revision** (major, no fatal). I reproduced every key point (its scripts, Akbal et al.'s Table 1, T04's AK17 entries, the quotes) and applied all of them:
  - **Calendar window withdrawn as a test.** It used the fitted instantaneous ν̇ while the past states are 150-d local slopes. The like-for-like window is 2027-05-28 to 2028-01-01. At 931 d it misses all three longer backtests, including clean 2010, and it moves by months with the fit span. Replaced by a post-glitch end-state measurement, fixed now.
  - **F_explin is fragile:** 1034–1249 d (2027-02-27 to 2027-09-30) across fit spans and estimators. The bootstrap omitted model and span choice.
  - **Mini-glitch pattern not supported.** In Akbal et al.'s 1969–2010 table, the 1971, 1991 and 1996 small-glitch intervals sit near full recovery, while 8 of 12 clean intervals do not. Espinoza et al. (2021) find events below 10⁻⁹ are numerous timing noise. B5 also breaks it in sample (3 in 10).
  - **Prior art fixed:**
    - Akbal et al.'s "confirmed in all intervals" claim now sits beside their own table (9 of 15 beyond 10%).
    - The 2016 and 2021 exceptions are credited to GU22 and Grover et al., and 1985 is a precedent for a late glitch.
    - The decelerating recovery is credited to Shannon et al. (2016) and Grover et al.
    - **My error:** "borne out" relied on Akbal et al.'s post-glitch v3; it is now replaced by the v1 scenarios from T04.
  - **Ceiling narrowed to a hindsight benchmark.** Hindsight completion estimates score 2–3 of 5 (the constant ν̈ over the last 300 d gets 3 of 5, "inconclusive"). B1's sentence "the verdict rests on the median" was wrong: "not supported" follows from the win count.
  - **Numbers:** 2016 loses by 0.006 (now quoted as a range); 2019 error 0.02; with the corrected pipeline, H_B2b's "closer at end" is 4 of 5 (verdict unchanged).
  - **Scorer:** now lists small Vela glitches catalogued in the open interval.
  - **Lesson:** my post-hoc additions this afternoon outran their checks. Patterns noticed in five intervals need the 1969–2010 record before they are written up.
- **2026-11-28 18:02–18:04:** corrected the start times of the six entries above, which I had estimated instead of reading `date`. They now come from the commit times. Standing rule restated: read `date` for both ends of every entry.
- **2026-11-28 18:02–18:15:** B5 referee: **needs revision**. Every number reproduced; the prose overstated. I reproduced its scripts, Akbal et al.'s §5, and Grover et al.'s Table 2 numbering. All points applied:
  - **Headline fixed:** the rms scatter equals about six years of secular change at n ≈ 3, not fourteen (the 14-yr change matches the peak-to-peak spread).
  - **Akbal et al.'s method** corrected: a line through end-of-interval spin-down rates 1969–2013, observed and extrapolated only across gaps. Why their error is tighter is now labelled a conjecture.
  - **B2–B5 circularity stated:** the two share data. Persistent shifts, red noise and estimator systematics are listed as alternatives.
  - **B2's reference** is itself the previous end state, so the check measures change in end state. The estimator moves states by 3–9 points. "Within 10%" is 3 of 5 uncorrected and 2 of 5 for n = 1.4–2.9. 2013 early and 2021 late are robust in every variant.
  - **Errors and robustness:** Student-t 68% errors with degrees of freedom; no tension with 2.8–2.9 claimed. Leave-one-out, fit-window variants and the subset statement are made precise; the [−100, −7] d window gives +0.4 for 2016–2021 without 2024, so "positive n needs 2024" is stated for the primary estimator.
  - **Grover et al.:** Table 2 (not 1); a neutral statement that we cannot reproduce 2.94 from the table alone; the 2019 difference and the shared 2021→2024 rise added.
  - **Citations:** originals for 1.4 (Lyne et al. 1996) and 1.7 (Espinoza et al. 2017) added and verified.
  - **Drift:** evaluated at the end-window centre (76–86 d before each glitch).
  - **B5 row** added to the tree note, and a line to the research note.
- **2026-11-28 18:17–18:19:** R1, a new pre-registered test (`298acfb`; code freeze `8ead185`): does Vela's recovery state at a glitch, r = t_obs/t_th from the 19 published pairs, predict that glitch's size?
  - **Result: no.** H_R1 ρ = +0.30, p = 0.11; H_R2 partial ρ = +0.24, p = 0.18. Earliest t_th gives +0.07, and Akbal et al.'s homogeneous 1969–2010 set gives +0.04. Power was about 51%.
  - **Context, post hoc:** consecutive large-glitch sizes alternate (ρ = −0.49, p = 0.034), as Grover et al. note.
  - **Deviations:** n = 19, not 20 (miscount); three ~31 d epoch offsets between Akbal et al. and the catalogue; power 51%, not the 60% stated.
  - Filed in the tree note and the research note.
- **2026-11-28 18:20–18:21:** R2-P registered (`6f290dd`) and forecast committed: the size of Vela's next large glitch, from the post-hoc size alternation found in R1.
  - The 2024 glitch (2396×10⁻⁹) is above the median (2075×10⁻⁹). 6 of 9 past successors of above-median glitches were below it.
  - **F_alt:** P(below median) = 0.64, against a baseline of 0.50.
  - **F_reg:** point forecast 1851×10⁻⁹ (slope −0.45), against the median 2075×10⁻⁹.
  - Wired into `score_registered.py` with the registered doublet rule.
- **2026-11-28 18:21–18:36:** R1 referee: needs revision, prose only. The code and verdicts stand and reproduce byte for byte. Applied all points (`analysis/r1_posthoc.py`, `results/R1-posthoc.json`):
  - **Alternation:** pairs are not independent, so it is now tested as a lag-1 sequence autocorrelation. −0.51 (p = 0.04) with the 1994 doublet merged; −0.32 (p = 0.22) as Grover et al. count it. Called suggestive, and R2-P's premise caveated.
  - **Raw ρ** shown fragile to single t_th choices (2010 or 2019 swap halves it).
  - **Backward-correlation wording** corrected against T01's Vela entry (+0.27).
  - **Design caveat added:** r is compressed toward 1 because the fits run through the next glitch.
  - **Power** 51–53%; the registered 60% was wrong when written.
  - **Other fixes:** epoch-offset explanation corrected, the pre-freeze data build disclosed, and the B1 sentence rewritten.
  - **R2-P row** added to the tree note.
- **Usage limit reached at 18:36.** Open: B4, R2-P, G1 and G2-P resolve with future glitches (`analysis/score_registered.py run`, about monthly).
- **2026-11-28 21:05:** resumed at the user's request ("go do more before reset"). Live scorer run (`results/scoring-2026-11-28.json`): no new glitch; everything open.
- **2026-11-28 21:06–21:09:** R3, an out-of-sample test of size alternation (`024fe0a`; code freeze `35812ba`).
  - **Prior art:** Carlin & Melatos (2019) tested all-glitch size autocorrelation in five pulsars; only the Crab was significant.
  - **Result: not supported.** Over the six non-Vela pulsars with at least 8 large glitches, pooled lag-1 ρ = −0.18 against a null of −0.05, p = 0.08. Five of six lean negative; none is individually significant.
  - **Secondary runs:** with Vela, p = 0.02 (not a test); all glitches, p = 0.21, with the Crab at −0.34 (p = 0.04).
  - **R2-P** caveated: its 0.64 is optimistic.
  - Filed in the tree note and the research note.
- **2026-11-28 21:09–21:24:** R3 referee: needs revision, prose only. The verdict stands and the code reproduces byte for byte. I reproduced the main points (`analysis/r3_posthoc.py`, `results/R3-posthoc.json`) and the quotes from Fuentes et al. and Carlin & Melatos, then applied all of them:
  - **Registered reading restored:** the Vela pattern does not generalise in this sample. The "reservoir over-drain" clause is dropped: Carlin & Melatos's models allow only |ρ| ≲ 0.1. "Five of six negative" is relabelled as the pooled test again (chance 0.12).
  - **Fragility disclosed:** p ranges from 0.03 to 0.73 across size cuts of 50–300×10⁻⁹. One J0537 pair sits exactly at 40.0 d; merging it gives p = 0.03.
  - **No-merge row relabelled:** it is identical to the primary, since no merges occur outside Vela.
  - **Prior art added:** Fuentes et al. (2019) reported mostly negative successive-size correlations without correcting for the null's bias; Carlin & Melatos's values for the shared pulsars added.
  - **Crab corrected:** −0.34, one-sided and uncorrected, matching their −0.35 like-for-like; the tree note no longer calls it significant.
  - **R2-P's "optimistic"** now argued by selection plus shrinkage: 0.59 against 0.52 out of sample, post hoc. "Decades" now quantified.
- **2026-11-28 21:24–21:27:** made the B4 follow-up runnable without this session's scratchpad, where the 2.9 GB of photons live.
  - **`analysis/lat_fetch.py`:** stdlib-only submission and download for the LAT data server, tested on a one-day query (276 events).
  - **`analysis/b4_followup.py`:** implements the registered end-state test. Its dry run reproduces the addendum's −22.6% and −18.7%.
  - **Guard:** `b4_prospective.py` now refuses to overwrite the registered `B4-forecasts.json`.
  - **Considered and dropped:** a Solar Cycle 25 forecast scorecard. An assessment already exists (Zenodo, 2026), and it would need many citation checks.
- **2026-11-28 21:33–22:47:** the user asked to keep working until the reset. Started B6, a blind second-pulsar test on J1023−5746.
  - **Feasibility probe** (56 d of 2°-radius photons in 2012): weighted H of 10–47 in 14-d windows. So the earlier "infeasible" judgement for other pulsars was too strict once photons are weighted.
  - **Registered `9a99b65`** before downloading its data: 3PC position and permanent Δν steps only, the 2018 doublet as in 3PC, 4 scored intervals, B1's decision rule, and a combined early-bias sign test with Vela.
  - **Download:** about 90 MB of photons for MJD 54860–58830 in three queries.
  - **The registered 28-d design fails its self-test at realistic strength** (6 signal photons a day, median 28-d H ≈ 27–30, as in the probe).
  - **Amendment A1 (`74da9c8`), made before any real window was measured:** 56-d windows, nine ν̇ values, fit [60, 400] d, and an outlier rule (one simulated window locked onto a false peak 10⁻⁴ Hz off). Validated on 8 new seeds: 7 of 8 within 10% of the true t₀, median error 0.024. I4 flagged as barely a forecast.
  - **Measurement running.**

- **2026-11-28 23:53 – 2026-11-29 00:35:** B6's measurement finished, followed by B7, a failure, and amendment A2.
  - **B7 registered (`369f99c`, 23:55), code frozen (`84f97a9`), before B6 was scored.** B7 is B2's drift test on J1023: does t₀ grow as the fit window extends? It adds a combined sign test with Vela's 5 of 5.
  - **Post hoc:** GU22's in-sample t_th would pass B6's bar (4 of 4, median 0.064). J1023's intervals vary so much (415–1078 d) that the baseline misses by 20–110%, a lower bar than Vela's.
  - **B6 and B7 as registered: measurement failure (`eb3f54d`).** No interval kept 5 post windows after the cuts. B7's rule mechanically reads "refuted" because undefined t₀ counts against drift; that is a failed measurement, not evidence.
  - **Diagnosis on I1 only** (unscored in B6). The A1 ν̇ grid stops at F1 − 4×10⁻¹³, but J1023's local ν̇ is already about 4×10⁻¹³ below the global F1 before the glitch and about 7.5×10⁻¹³ below just after it. Early post-glitch folds therefore smeared, and noise peaks won. A wide grid recovers every I1 window (H 33–186, smooth ν(t)). A1's self-test had injected the pre-glitch ν̇ at F1 exactly, so it could not catch this.
  - **Amendment A2 (`16afdae`), made before any I2–I5 frequency was inspected:**
    - ν̇ grid k = −10…40 (51 values), with nothing else in the pipeline changed;
    - "not testable" rules, so a failed measurement cannot read as a verdict;
    - B7's confirmatory set becomes I2, I3 and I5, because I1 has been inspected.
  - **Running:** the A2 measurement, as four processes in parallel.
- **2026-11-29 00:35–13:10: idle gap, my error.** The A2 measurement finished at 02:03. My completion check searched for the measurement's process name, and its own command line contained that name, so it matched itself and never finished. Nothing ran for about 11 hours, until the user asked whether I was stuck. Lesson: wait on PIDs or output files, not on `pgrep -f` with a pattern in the same command line.
- **2026-11-29 13:10–13:20:** B6 and B7 scored under A2: still **not testable** (`a171e04`).
  - **Detection is fixed:** 89 of 91 windows are detected, post-glitch median H 80–107, no grid-edge hits.
  - **But the fits still fail.** The registered outlier rule masks: in I4 one 88 µHz false peak made it drop good windows. The 3-window pre-glitch fit dies on a single false peak.
  - **Post-hoc rule** (committed with the A2 outputs, which had already printed I1, I3 and I4 t₀ values, so it was blind only to I2 and I5): track windows outward from the strongest, accepting each within 3 µHz of the extrapolation. Every accepted window is within 0.2 µHz of a smooth fit, and every rejected one at least 5 µHz off.
- **2026-11-29 13:14–13:19:** post-hoc result (`0e2faac`), note (`6b47607`), wrap-up (`f2894de`).
  - **B6:** t₀ = 823, 1032 and 338 d against 637, 415 and 606 d. That is 1 of 3 wins, median error 0.58, so no skill. Errors run both ways (1 of 3 early), and the combined early test with Vela is 6 of 8, p = 0.14.
  - **B7:** drift in 1 of 3. *(The end-state figures first logged here, 28–84% unrecovered, came from a code error; see the next entry.)*
  - **Context:** GU22's in-sample t_th would pass the same bar (4 of 4), which mirrors V1 against B1. Lower et al. (2021) is added as prior art for the in-sample relation.
  - **Filed:** `results/B6-blind-j1023-recovery.md`, the tree note and the research note.
- **2026-11-29 13:20–13:32:** B6/B7 referee: needs revision. I checked its computed points and applied them all:
  - **End-state code error** (`b7_convergence.end_state` compared an MJD with a day count, so it used every post window). Fixed after the freeze, outputs regenerated, and only end-state fields changed. The claim reverses: J1023 reached or passed full recovery in I1–I3 (+24%, −2%, +24%); I4 and I5 cannot be measured.
  - **Blindness disclosed:** the tracking rule was committed with A2 outputs that had already printed I1, I3 and I4 t₀ values. It gives the same values for them as the registered fits did.
  - **Narrowed:** "not general" becomes "J1023 does not reproduce; three intervals cannot show Vela-specific". I5's early t₀ is 1383 d (late) with I4's pre-glitch reference. B7's drift is 0 of 3 at 5 µHz tolerance.
  - **Added:**
    - false peaks cluster at multiples of 43.6 µHz (f_orb/4, likely exposure aliases);
    - the registered rule dropped three good windows in I4;
    - GU22's J1023 t_th are t_single ≈ t_s + 3τ_s, except for 2016;
    - the Monte Carlo errors are about 1.5× too small.
- **2026-11-29 13:33–14:40:** B8 on J1023−5746 after 2019, outcome unknown to me.
  - **Registered `e69ed4a` (13:34)** before downloading. Photons fetched for MJD 58600–61372.
  - **The registered self-test failed** (1 of 3): noise peaks win in a ±300 µHz search. **Amendment B8-A1 and freeze `4624276` (14:29):**
    - peaks taken from guided bands with H ≥ 30 (noise reaches that in 0.5% of bands);
    - the coarse search done by FFT on the registered grid;
    - self-test 4 of 5 (the failure is an end-of-data limit), and 5 of 5 away from the end.
  - **Result:**
    - two uncatalogued glitches (59551 and 60335, ±28 d);
    - GU22d a hit (z = −1.4), noted in a T04 addendum;
    - H_B8a not supported (0 of 2); H_B8b supported (2 of 2); no drift;
    - an end-zone candidate at 61203 ± 56 (post hoc).
  - **ATel could not be searched,** so the glitches may have been reported there.
  - **Filed:** `results/B8-j1023-after-2019.md`, the tree note and the research note.
- **2026-11-29 14:40–14:58:** B8 referee: needs revision, presentation only. The glitches were confirmed and scoring reproduced byte for byte.
  - **Independent checks** confirm the glitches:
    - split-window epochs good to ±14 d;
    - Δν̇/ν̇ of 1.3% and 1.1%, against the catalogue's 1.06–1.48%;
    - the 2019 step recovered (1.63 against 1.68×10⁻⁶);
    - the unamended rule finds the same steps.
  - **Fixed:**
    - J8's post-hoc material now gives both outcomes: H_B8a still "not supported", and H_B8b "inconclusive" at −12.4%;
    - the J6 recovery case is uninformative, since the pre-2019 ν̈ equals J6's;
    - J7 has an error bar of ±3%;
    - the drift test does not apply, because t₀(300) is undefined;
    - the self-test disclosure is corrected;
    - the photon count is corrected (419 218 in windows);
    - the literature check is stated as a name search;
    - GU22's hit is now "1.4σ early", with an error 4 times the baseline's.
