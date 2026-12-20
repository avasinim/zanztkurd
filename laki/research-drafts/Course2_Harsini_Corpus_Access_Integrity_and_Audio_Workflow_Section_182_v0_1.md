# Course 2 — Harsini corpus access, integrity manifest and audio workflow (Section 182)

**Date:** 2026-12-20  
**Dataset:** Belelli, Sara (2021), *The Laki variety of Harsin: Corpus and sound files*  
**Repository record:** https://fd-repo.uni-bamberg.de/records/53x0k-zxv69  
**DOI:** 10.48564/unibafd-53x0k-zxv69  
**Status:** repository metadata, preview route and checksums recorded; binary acquisition and listening remain incomplete.

## 1. Dataset identity and scope

The University of Bamberg FD-Repo record identifies Sara Belelli as creator and describes seven texts recorded in Harsin between 10 January and 27 February 2014. The record identifies the resource as an open dataset and specifies WAV audio and PDF transcriptions. It is the supplementary corpus associated with Belelli's 2021 dissertation.

This section does not claim that the full dataset has been downloaded. It creates a reproducibility manifest so later audio work can verify that the exact repository objects were acquired.

## 2. File manifest as displayed by the repository

| Repository filename | Reported size | MD5 as displayed by repository | Intended use |
|---|---:|---|---|
| `laki-harsin_all-texts.pdf` | 1.4 MB | `c24f6468370b2204cfe4fd5a48f1722b` | Seven-text transcription |
| `laki-harsin_audio-files.zip` | 514.0 MB | `04e40f0909c669c787340b944cc41f5c` | WAV recordings |
| `laki-harsin_corpus-overview.pdf` | 132.2 kB | `509d35231cc04a212007f17972550160` | Dataset structure and recording overview |

Repository-reported total: 515.5 MB. The MD5 values above are copied as repository-published integrity identifiers; they have **not** been recalculated locally because the binaries have not been acquired.

## 3. Stable access routes

- Landing page and record metadata: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- All-texts PDF preview: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/preview/laki-harsin_all-texts.pdf?include_deleted=0
- All-texts PDF download: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/files/laki-harsin_all-texts.pdf?download=1
- Audio ZIP download: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/files/laki-harsin_audio-files.zip?download=1
- Corpus-overview PDF download: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/files/laki-harsin_corpus-overview.pdf?download=1
- DOI resolver: https://doi.org/10.48564/unibafd-53x0k-zxv69

The record page and PDF preview shell are accessible in the browser route. The preview shell displays document controls but did not expose parsed page text through the current retrieval route. A direct PDF binary download attempt also failed. Therefore the exact transcription content, PDF page count, archive member names and WAV durations have not been verified in this section.

## 4. Integrity and provenance rules for acquisition

When files become available:
1. Preserve the repository filenames; do not rename the source objects before integrity checks.
2. Compute MD5 locally and compare with the repository values above. MD5 here is used only to detect transfer mismatch, not as a modern cryptographic authenticity guarantee.
3. Record acquisition date, source URL, byte size, computed checksum and tool used.
4. Extract the audio ZIP into a separate working directory; preserve the original ZIP unchanged.
5. Inventory all extracted filenames, formats, sample rates, channels and durations before selecting any audio.
6. Match each recording to the PDF text ID using the corpus overview and transcription's own headings; never infer a mapping from filename similarity alone.
7. Keep a read-only copy of the original PDF and audio; write annotations and time-alignment tables as separate derivative files.

## 5. Priority alignment queue

| Example / locator | Source stream | Audio status |
|---|---|---|
| (218), 4:35–4:36 | DoBeS interview `laki_conv_1` | Separate archive; not in the seven-text FD-Repo dataset |
| (219), [7:61] | Seven-text Harsini corpus | Not listened to |
| (220), [3:28] | Seven-text Harsini corpus | Not listened to |
| (221), [3:43] | Seven-text Harsini corpus | Not listened to |
| Classifier [1:67] | Seven-text Harsini corpus | Not listened to |
| Classifier [7:1–2] | Seven-text Harsini corpus | Not listened to |
| Classifier [5:45] | Seven-text Harsini corpus | Not listened to |
| Measure [1:28] | Seven-text Harsini corpus | Not listened to |
| Measure [5:33] | Seven-text Harsini corpus | Not listened to |

The locators are copied from the source-based research drafts. The precise mapping from text IDs to WAV filenames and timestamps remains pending the transcription and overview files.

## 6. Required annotation schema

For each reviewed token, record at minimum:

| Field | Description |
|---|---|
| Variety / source stream | Harsini seven-text corpus or separate DoBeS interview |
| Text ID and line | Exact source locator |
| WAV filename | Exact archive member name |
| Timestamp | Start and end time in the WAV |
| Published transcription | Exact source form, unchanged |
| Heard form | Independent listening transcription |
| Morphological segmentation | Source-supported; mark uncertainty |
| Gloss | Source gloss and any editorial clarification separately |
| Alignment status | confirmed / variant / unclear / not located |
| Reviewer and date | Audit provenance |

Do not label a token audio-confirmed unless the corresponding WAV segment has been listened to in context and the exact text locator has been checked.

## 7. Current decision

The repository provides an open, citable dataset with exact file names and published MD5 values. This makes the next audio-validation step reproducible, but does not itself constitute audio validation. The seven-text Harsini recordings and the separate DoBeS interviews remain distinct datasets.

**Completed:** dataset identity and scope; visible file inventory; reported sizes and MD5 values; landing and preview/download routes; provenance separation; integrity and annotation protocol.

**Pending:** binary download; local checksum verification; archive extraction; WAV inventory; PDF text and locator mapping; listening and time alignment; speaker review; direct Fattah page verification.

**Disposition:** reproducibility/access manifest only; not a learner-facing lesson. No learner catalog, `lessons/index.json`, production data, main branch or deployed website changed.

## References

Belelli, Sara. 2021. *The Laki variety of Harsin: Corpus and sound files*. Bamberg: University of Bamberg. DOI: 10.48564/unibafd-53x0k-zxv69. https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. Bamberg Studies in Kurdish Linguistics 2. Bamberg: University of Bamberg Press. DOI: 10.20378/irb-51703.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**
