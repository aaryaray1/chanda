# Paste-ready ATel text (not submitted)

*For the user to submit from their own ATel author account (https://www.astronomerstelegram.org). Fill in the author line; check the caveats paragraph before sending. The fuller write-up is `results/DRAFT-six-glitches-radio-quiet-lat-pulsars.md`.*

---

**Title:** Six glitches in the radio-quiet gamma-ray pulsars PSR J1418-6058, J1826-1256 and J1044-5737 in archival Fermi-LAT data (2018-2024)

**Authors:** <name> (<affiliation>)

**Subjects:** Gamma Ray, >GeV, Neutron Star, Pulsar

**Text:**

We report six rotational glitches in three young radio-quiet gamma-ray pulsars, found in public Fermi Large Area Telescope (LAT) photon data after the end of their timing models in the Third LAT Pulsar Catalog (3PC; Smith et al. 2023, ApJ 958, 191). None appears in the Jodrell Bank or ATNF glitch catalogues or in the literature we could find.

PSR J1418-6058: MJD 58208-58320 (2018 Mar 31 - Jul 21), dnu/nu = 1.46e-6
PSR J1418-6058: MJD 58848.1 +/- 1.3 (2019 Dec 31), dnu/nu = 1.93e-6, dnudot/nudot = 4.8e-3
PSR J1044-5737: MJD 58923.6 +/- 3 (2020 Mar 15), dnu/nu = 3.02e-6, dnudot/nudot = 7.0e-3
PSR J1418-6058: MJD 59726.9 +/- 2.5 (2022 May 27), dnu/nu = 2.18e-6, dnudot/nudot = 4.6e-3
PSR J1826-1256: MJD 60000-60112 (2023 Feb 25 - Jun 17), dnu/nu = 2.33e-6
PSR J1418-6058: MJD 60392-60504 (2024 Mar 23 - Jul 13), dnu/nu = 1.83e-6

Epoch errors are 68%, calibrated on synthetic data at the real signal-to-noise; dnu/nu values are good to about 1%. Where only a range is given, a phase-connected fit across the event did not converge, and the range is the gap between 56-day tracking windows.

Method. We weighted barycentred LAT photons within 2 deg of each pulsar and tracked the spin frequency semi-coherently in 56-day windows. Steps were found by a detection rule frozen before any photon of these pulsars was read, and the search was pre-registered. On ten LAT pulsars with glitch records the rule recovered both eligible catalogued glitches (too few for a conclusive recall test), with no false events in the Crab or Geminga. Each step also had to show the pulsed power itself moving to the new frequency. Epochs, where given, come from phase-coherent fits to 7-day (J1044: 14-day) pulse times of arrival with a cubic-plus-glitch model.

Within the 3PC spans the tracker reproduces the 3PC models, including their WAVE timing-noise terms, to 0.03 microHz in four pulsars. Our J1418-6058 track gives 9.0386305 Hz at MJD 59328, in agreement with the NuSTAR X-ray frequency of 9.03863 Hz (Park et al. 2023, ApJ 945, 66).

Caveats. J1044-5737 is faint (median H-test about 36 per 56 days), and at that strength our step test barely separates real from false events. Its glitch rests on smooth tracks on both sides and on the phase-connected fit. The timing used our own software, not Tempo2 or PINT. We encourage confirmation, by the LAT pulsar timing group or by X-ray observers, of the events that lack precise epochs.

The analysis was carried out with an AI-assisted pipeline (Claude, Anthropic). The code, pre-registrations and results are public at https://github.com/aaryaray1/chanda (connections/frontier).
