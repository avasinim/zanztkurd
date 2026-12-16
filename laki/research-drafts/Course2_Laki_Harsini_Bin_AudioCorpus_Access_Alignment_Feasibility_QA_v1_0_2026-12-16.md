# Harsini bīn audio-corpus access and alignment feasibility audit — QA v1.0 — 2026-12-16

## Scope
Check whether the published Belelli Harsini corpus provides a usable route for future acoustic verification of the `bīn` forms discussed in §323. This is a corpus-access and alignment-feasibility audit, not an acoustic analysis.

## 1. Verified public corpus metadata
The University of Bamberg repository record identifies an open dataset:
- Belelli, Sara. 2021. *The Laki variety of Harsin: Corpus and sound files*.
- DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69
- Seven selected Harsini texts recorded in Harsin between 10 January and 27 February 2014.
- The record lists a PDF of all text transcriptions (1.4 MB), a WAV audio ZIP (514.0 MB), and a corpus-overview PDF (132.2 kB).
- The corpus is associated with Belelli's 2021 dissertation.

Belelli's dissertation describes the selected seven texts as having a combined duration of 58:53 minutes. The recordings were made in linear WAV at 44 kHz. The dissertation says the recordings were processed for noise reduction, removal of meaningless silences and volume adjustment; transcriptions were prepared and glossed using FLEx, with uncertain passages checked with native speakers where necessary.

## 2. What the repository metadata does and does not establish
**Established:** a public Harsini audio corpus exists, with WAV audio and corresponding PDF text transcriptions. The seven-text selection has a combined duration of 58:53.

**Not established by the landing-page metadata inspected here:** a per-token timestamp index, direct alignment between every printed example number and an audio time range, or a ready-made forced-alignment/ELAN annotation layer.

The book's locators such as [1:108] are transcription/text locators; they must not be re-labelled as audio timestamps without a documented mapping.

## 3. Status of the bīn acoustic check
No WAV file was downloaded, opened, played or acoustically inspected during this audit. No claim is made that the surface realization of `mow-`, `bu-`, `now-`, `nimow-`, or any proposed intermediate `wī-/ *wu-` has been confirmed from audio.

The earlier §323 account remains a grammar-based description of Belelli's printed paradigms and analysis. Audio verification remains **HOLD**.

## 4. Recommended evidence workflow before any audio claim
1. Retrieve the corpus overview and complete text PDF from the repository record.
2. Identify which of the seven audio files correspond to the text locators used for examples (361)–(366), if any.
3. Establish an exact transcript-to-audio mapping using file name, text ID, speaker/session metadata and a reproducible time range.
4. Inspect the relevant WAV segments at native rate; retain the original audio and document any processing separately.
5. Record whether the observed form is a direct surface token, an editorial transcription, or a reconstructed intermediate form.
6. Have the relevant segment checked by a qualified Harsini speaker/linguist before updating phonological claims.

The 514 MB audio archive should not be downloaded or represented as inspected unless the actual retrieval and listening step is completed.

## 5. QA decision
**PASS** — public corpus record, file types, sizes, seven-text selection and recording date range verified.
**PASS** — dissertation's reported aggregate duration and recording format noted with source.
**PASS** — text locators explicitly distinguished from audio timestamps.
**HOLD** — retrieve and inspect the corpus overview and full transcript PDF.
**HOLD** — map the bīn examples to WAV file(s) and exact time ranges.
**HOLD** — acoustic verification and native-speaker review.
**HOLD** — learner release; no acoustic evidence is added to learner content.

## Sources
- Belelli, Sara. 2021. *The Laki variety of Harsin: Corpus and sound files*. University of Bamberg, DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69. Repository record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69.
- Belelli, Sara. 2021. *The Laki variety of Harsin: Grammar, texts, lexicon*. DOI: https://doi.org/10.20378/irb-51703. Recording methodology and corpus description, printed pp.34–35 (PDF pagination may differ).

No source transcription, learner text, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**
