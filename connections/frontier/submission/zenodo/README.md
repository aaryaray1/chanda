# Data and code: six previously unreported glitches in the radio-quiet gamma-ray pulsars PSR J1418−6058, J1826−1256 and J1044−5737

This record holds the data behind the Research Note "Six Previously Unreported Glitches in the Radio-quiet Gamma-ray Pulsars PSR J1418−6058, J1826−1256, and J1044−5737". It contains the glitch table, the frequency tracks, a figure, the pre-registrations and the analysis code.

## The glitches

| Pulsar | Epoch (MJD) | Date (UT) | Δν (µHz) | Δν/ν | Δν̇/ν̇ | Epoch basis |
|---|---|---|---|---|---|---|
| J1418−6058 | 58208–58320 | 2018 Mar 31 – Jul 21 | 13.2 ± 0.3 | 1.46×10⁻⁶ | — | window |
| J1418−6058 | 58848.1 ± 1.3 | 2019 Dec 31 | 17.43 ± 0.02 | 1.928×10⁻⁶ | 4.8×10⁻³ | coherent |
| J1044−5737 | 58923.6 ± 3.1 | 2020 Mar 15 | 21.71 ± 0.03 | 3.018×10⁻⁶ | 7.0×10⁻³ | coherent |
| J1418−6058 | 59726.9 ± 2.5 | 2022 May 27 | 19.68 ± 0.04 | 2.177×10⁻⁶ | 4.6×10⁻³ | coherent |
| J1826−1256 | 60000–60112 | 2023 Feb 25 – Jun 17 | 21.1 ± 0.4 | 2.33×10⁻⁶ | — | window |
| J1418−6058 | 60392–60504 | 2024 Mar 23 – Jul 13 | 16.5 ± 0.3 | 1.83×10⁻⁶ | — | window |

- **Coherent:** the epoch and Δν come from phase-connected fits to pulse times of arrival. Epoch errors are 68% intervals, calibrated on synthetic data at the observed signal-to-noise.
- **Window:** the epoch range is the gap between 56-day tracking windows. Δν comes from the window tracks and is good to about 2%. A post hoc coherent fit places the 2024 J1418−6058 glitch near MJD 60447.
- **J1044−5737 is faint.** It is the least secure of the six; see the Note's caveats.
- **No standard timing package was used.** All timing was done with the code in this record, not Tempo2 or PINT, so independent confirmation is welcome.

## Files

| File | Contents |
|---|---|
| `glitches.csv` | The table above, machine-readable. |
| `frequency_tracks.csv` | Tracked spin frequency per 56-day window: pulsar, window mid-time (MJD, barycentric), ν (Hz), H-test, search (B15 or B17), chain index. Windows that were not tracked are omitted. |
| `figure1.pdf`, `figure1.png`, `figure1.svg` | The tracks, shown as ν minus a linear spin-down model fitted before each pulsar's first glitch. Dashed lines mark coherent epochs; grey bands mark window-limited epoch ranges. |
| `code_preregistrations_results.zip` | Contents listed below. |

The zip contains:
- `code/`: the Python/NumPy analysis code, including the frozen detection rule (`b10_rule.py`), the census (`b15_census.py`), the phase-coherent fitter (`b16_coherent.py`) and the 2017–19 extension (`b17_gap.py`).
- `prereg/`: the pre-registrations, each committed before its data were read.
- `results/`: the full result files, the internal referee-revised reports and the validation study (`B13`).
- `ephemerides_3PC/`: the 3PC timing models used as starting points.

## Provenance and method

- **Data:** public Fermi-LAT photon data from the Fermi Science Support Center: 2° radius, 100 MeV–300 GeV, zenith angle < 90°. Photons were barycentred with JPL Horizons ephemerides and weighted by an energy-dependent PSF model.
- **Search span:** MJD 58600–61372 for 19 radio-quiet pulsars, of which only these three passed the signal-strength self-test. J1418−6058 was also searched over MJD 57816–58824.
- **Pre-registration:** each step was registered before its data were read, in a public git repository. Deviations from the registrations and all post hoc work are labelled in the result files.
- **Full history:** https://github.com/aaryaray1/chanda, directory `connections/frontier` (see `WORKLOG.md`).

## AI disclosure

The analysis, all code and the first drafts of the text were produced by the AI system Claude Opus 5.5 (Anthropic), working under the direction of the record's creator. The creator takes responsibility for the content.
