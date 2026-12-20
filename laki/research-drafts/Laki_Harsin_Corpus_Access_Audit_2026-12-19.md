# Laki Harsin Corpus Access Audit — 2026-12-19

**Status:** Source-discovery and access audit only. Not a lesson, transcription validation, or publication approval.

## 1. Official corpus record verified

The University of Bamberg FD-Repo record identifies the resource as **The Laki variety of Harsin**, created by Sara Belelli. It describes seven texts recorded in Harsin between 10 January and 27 February 2014, with WAV sound files and PDF transcriptions.

- Record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Corpus DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69
- Dataset citation shown by the repository: Belelli, Sara. 2021. *The Laki variety of Harsin: Corpus and sound files*. Bamberg: University of Bamberg.
- The separate Language and corpus resources hub is https://fd-repo.uni-bamberg.de/records/gwpts-v7x40. Its DOI is a hub/collection identifier and must not be substituted for the corpus DOI.

## 2. Files listed by the repository

| Repository filename | Listed size | Repository MD5 |
|---|---:|---|
| `laki-harsin_all-texts.pdf` | 1.4 MB | `c24f6468370b2204cfe4fd5a48f1722b` |
| `laki-harsin_audio-files.zip` | 514.0 MB | `04e40f0909c669c787340b944cc41f5c` |
| `laki-harsin_corpus-overview.pdf` | 132.2 kB | `509d35231cc04a212007f17972550160` |

These sizes and checksums are copied from the repository metadata; they have **not** been independently recalculated.

## 3. Access attempt in this work session

- The official record and its file listing were accessible in the browser.
- The direct PDF download endpoint was exposed by the repository, but download attempts through the available runtime failed.
- No PDF or audio archive was saved in the project workspace.
- No checksum was independently computed.
- No audio was listened to, segmented, or time-coded.
- No corpus transcription locator has been independently matched to an audio token.

Therefore the corpus/audio evidence status for all nine Course 1 Harsini pilot topics remains **PENDING**.

## 4. Implications for Course 1

The existing nine-topic Harsini pilot audit remains a teacher-facing research control, not a learner-facing course. Its book-text and page-image checks must remain distinct from corpus/audio verification and speaker review.

Do not:
1. mark any pilot as corpus-verified;
2. infer pronunciation from the written transcription alone;
3. turn Harsini-specific evidence into a dialect-neutral Laki rule;
4. silently normalize Belelli's scientific transcription into Avasin educational spelling;
5. add these research pilots to `lessons/index.json` as completed lessons.

A qualified Harsini speaker review remains useful corroboration, but this audit does not make speaker recruitment a prerequisite for further source analysis.

## 5. Next reproducible steps

1. Retrieve the transcription PDF and audio archive from the official record in an environment that can access the repository.
2. Calculate and compare MD5 checksums against the values above before opening or processing the files.
3. Preserve the repository's licence/terms and attribution conditions; do not mirror the audio archive into the course repository without confirming redistribution permission.
4. Inspect the corpus overview and map each text identifier to its audio file.
5. For each proposed teaching example, record the exact source page, corpus text identifier, audio filename, time range, original transcription, IPA (if supplied), morphological segmentation, gloss, and translation in separate fields.
6. Mark absent, unclear, or mismatching evidence explicitly; do not infer missing tokens.
7. Only after these checks, prepare learner-facing Laki prose and exercises, with Harsini labelled as the variety where applicable and with independent editorial review.

## 6. Scope and safety of this change

This note is an additive research log on a separate documentation branch. It does not alter `main`, the live lesson catalog, learner progress, course numbering, or published lesson content.


## 7. Audio archive inventory inspected (2026-12-20)

The repository's ZIP preview exposes seven individual WAV members and their listed sizes. This confirms the archive inventory, but does not mean the audio payloads were downloaded or listened to.

| Corpus item | WAV filename | Listed size |
|---|---|---:|
| Text 1 | `laki-harsin_text-1.wav` | 105.9 MB |
| Text 2 | `laki-harsin_text-2.wav` | 107.8 MB |
| Text 3 | `laki-harsin_text-3.wav` | 50.4 MB |
| Text 4 | `laki-harsin_text-4.wav` | 100.7 MB |
| Text 5 | `laki-harsin_text-5.wav` | 47.1 MB |
| Text 6 | `laki-harsin_text-6.wav` | 151.2 MB |
| Text 7 | `laki-harsin_text-7.wav` | 60.7 MB |

**Current access limit:** the repository offers these WAVs inside one ZIP listed as 514.0 MB. The available work environment did not retrieve the archive or individual audio members. Therefore no pronunciation, timing, speaker, or token-level claim is made from the audio. The next valid step is to obtain the official archive in an environment able to download it, verify the repository MD5, then inspect the seven WAVs against their corresponding PDF transcripts.
