# How to publish the six-glitch result: Zenodo first, then a Research Note of the AAS

Do Zenodo first: it gives you a DOI that the Research Note cites. Nothing has been submitted for you; both need your own accounts.

## 0. Before anything (2 minutes)
- **Search ATel.** On astronomerstelegram.org, search for `J1418-6058`, `J1826-1256` and `J1044-5737`.
  - If any telegram reports one of these glitches, stop and tell me. The note would then have to cite it.
  - If none does, tell me too: I'll delete the sentence in the Note that says ATel couldn't be checked. It isn't in this version yet.
- **Read the Note** (`rnaas-note.pdf`) from start to finish. It goes out under your name only, and AAS rules make you responsible for it.

## 1. Zenodo (about 10 minutes)
1. Go to https://zenodo.org and log in. You can log in with GitHub, ORCID or Google.
2. Click **New upload**.
3. **Files:** drag in all seven files from `zenodo/`:
   - `README.md`
   - `glitches.csv`
   - `frequency_tracks.csv`
   - `figure1.pdf`, `figure1.png`, `figure1.svg`
   - `code_preregistrations_results.zip`
4. **Do you already have a DOI?** Choose **No**, then click **Get a DOI now!** Copy the DOI; it reserves the number before you publish.
5. **Resource type:** Dataset.
6. **Title:** `Data and code: six previously unreported glitches in the radio-quiet gamma-ray pulsars PSR J1418−6058, J1826−1256 and J1044−5737`
7. **Creators:** add yourself as a Person. Affiliation and ORCID are optional.
8. **Description:** paste the text between the lines below.
9. **License:** keep the default, Creative Commons Attribution 4.0 International.
10. **Keywords:** pulsars; pulsar glitches; gamma-ray pulsars; Fermi-LAT; neutron stars; pulsar timing.
11. **Related works** (optional): relation "Is derived from", identifier `https://github.com/aaryaray1/chanda`, type Software.
12. **Communities:** skip for now. Submitting to a community holds the record for curator review; you can request the AAS Journals community after publishing.
13. Click **Publish**. Zenodo records can't be deleted once published, only given new versions, so check the files first.

Description to paste:

---
Six rotational glitches found in public Fermi-LAT photon data in three young radio-quiet gamma-ray pulsars, after the end of their 3PC timing models:
- four in PSR J1418−6058: 2018, 2019 Dec 31, 2022 May 27 and 2024;
- one in PSR J1826−1256: 2023;
- one in PSR J1044−5737: 2020 Mar 15.

Their sizes are Δν/ν = (1.5–3.0)×10⁻⁶. None appears in the ATNF or Jodrell Bank glitch catalogues.

The detection rule was fixed and pre-registered before the data were read. Three epochs come from phase-coherent fits.

This record contains:
- the glitch table and per-window frequency tracks (CSV);
- a figure;
- the pre-registrations, result files and the NumPy analysis code.

J1044−5737 is the least secure event because the pulsar is faint. No standard timing package (Tempo2 or PINT) was used, so independent confirmation is welcome.

The analysis, code and text drafts were produced by the AI system Claude Opus 5.5 (Anthropic) under the creator's direction. See README.md.

---

## 2. Research Note of the AAS (about 20 minutes)
1. **Finish the Word file.** Open `rnaas-note.docx` and replace three placeholders:
   - `[AUTHOR NAME]`
   - `[AFFILIATION, or Independent researcher]`
   - `[ZENODO DOI]`, with the DOI from step 1.4.

   Or send me your name, affiliation and the DOI, and I'll rebuild the Word and PDF files.
2. **Log in.** Go to http://aas.msubmit.net, the AAS Journals submission site. Create an account or log in.
3. **Start a submission** to *Research Notes of the AAS*.
4. **Upload** the Word file. Use the PDF only if the site also asks for one.
5. **AI-use question.** When the form asks whether AI was used, answer **yes**. Paste the "AI disclosure" paragraph from the Note.
6. **Submit.** Research Notes are free, are not peer reviewed (an editor screens them), and usually appear within about 72 hours. They are published exactly as submitted, so read the Note first.

## Limits I checked (AAS guidelines, 23 Dec 2026)
- **Words:** at most 1,500, counting the title, headings, captions and references. The abstract may be up to 150 of them. This Note is about 970 words with a 132-word abstract.
- **Figure or table:** one, not both. The Note uses the table, and the figure goes on Zenodo.
- **AI:** an AI cannot be an author, and AI use must be disclosed. Text an AI writes must be supervised by the author, which is why you need to read it before submitting.
