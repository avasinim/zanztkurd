# Course 2 — Harsini corpus structure and text-alignment inventory (Section 183)

**Date:** 2026-12-20  
**Primary dataset:** Belelli, Sara (2021), *The Laki variety of Harsin: Corpus and sound files*. DOI: 10.48564/unibafd-53x0k-zxv69.  
**Cross-check source:** Ahmadi et al. (2023), “Approaches to Corpus Creation for Low-Resource Language Technology: The Case of Southern Kurdish and Laki.”  
**Status:** corpus-level structure cross-checked from the dataset record and a published methodological description; individual PDF headings, WAV filenames and timestamps remain unverified.

## 1. Dataset-level facts

The University of Bamberg dataset record describes seven Harsini texts recorded in Harsin between 10 January and 27 February 2014. It lists a PDF containing all texts, a WAV audio archive and a corpus-overview PDF.

The published methodological account by Ahmadi et al. (2023), describing the Harsini fieldwork corpus, independently specifies:
- seven traditional narratives;
- five folktales and two anecdotes;
- monologue recordings from four speakers;
- three female and one male speaker;
- speakers native to Harsin or the neighboring village of Parive;
- manual transcription using a conventional transcription system informed by Iranian linguistics;
- division into numbered annotation units and English translation;
- one of the seven texts additionally interlinearized with morpheme-by-morpheme glosses.

These facts support a dataset-level inventory only. They do not identify which numbered text is the interlinearized one, nor the speaker or recording filename associated with any specific example.

## 2. Source cross-check matrix

| Attribute | FD-Repo dataset record | Ahmadi et al. (2023) | Audit decision |
|---|---|---|---|
| Number of texts | Seven | Seven narratives | Confirmed |
| Genre breakdown | Not stated in record summary | Five folktales; two anecdotes | Supported by secondary methodological description |
| Recording period | 10 Jan–27 Feb 2014 | Fieldwork description; no date range in surfaced passage | Keep repository date range |
| Recording location | Harsin | Harsin and neighboring Parive represented among speaker origins | Do not collapse speaker origin into recording location |
| Speaker count | Not stated in record summary | Four speakers | Supported by secondary description |
| Speaker distribution | Not stated | Three female, one male | Supported by secondary description |
| Recording form | WAV files | Monologues | Supported by secondary description |
| Transcription | PDF | Manual transcription, numbered units, English translation | Cross-confirmed at general level |
| Interlinear glossing | Not stated in record summary | One text has morpheme-by-morpheme glossing | Supported by secondary description |

## 3. Seven-text inventory: what is and is not currently known

A defensible inventory at this stage is limited to the following:

| Inventory field | Current evidence |
|---|---|
| Total text units | Seven |
| Narrative genre | Five folktales; two anecdotes (secondary source) |
| Discourse format | Monologue |
| Speakers | Four in total (secondary source) |
| Speaker origin | Harsin or nearby Parive (secondary source) |
| Recording dates | 10 Jan–27 Feb 2014 (repository record) |
| Text numbering / annotation units | Numbered units (secondary source); exact numbering not yet inspected |
| English translation | Reported for the seven texts (secondary source) |
| Interlinear text | One of seven; identity not yet established |
| Exact text titles | Not verified |
| Exact PDF page ranges | Not verified |
| Exact WAV filenames | Not verified |
| Per-text duration | Not verified |
| Text-to-audio mapping | Not verified |

No title, file number, speaker code, page span or audio timestamp is inferred from the order of the seven files or from the example locators in earlier drafts.

## 4. Alignment protocol for subsequent work

The next stage must build a concordance only after the PDF and archive contents are available. Each row should link:

1. corpus text number and title as printed;
2. PDF page span and numbered annotation-unit range;
3. audio archive member filename;
4. speaker identifier only if explicitly supplied by the corpus metadata;
5. audio duration and technical properties;
6. exact annotation-unit locator;
7. start/end timestamps obtained by listening;
8. the source transcription and an independently checked listening form.

The text-to-audio relation must be supported by the corpus overview or explicit metadata, not by guessing from filenames. If one audio file contains several texts or one text spans several files, record the relation as one-to-many or many-to-one rather than forcing a one-file/one-text model.

## 5. Provenance cautions

- The FD-Repo page is the authoritative source for the deposited file inventory, repository-reported sizes, checksums and recording date range.
- The seven-narrative / five-folktale / two-anecdote breakdown and four-speaker distribution are attributed to Ahmadi et al. (2023), not presented as fields visibly inspected in the PDF.
- The separate DoBeS interview `laki_conv_1` used for example (218) remains outside the seven-text FD-Repo Harsini set unless a source explicitly establishes otherwise.
- Earlier example locators such as [1:67], [7:1–2], [5:45], [1:28] and [5:33] are not yet mapped to exact WAV filenames or timestamps.
- No audio listening, speaker identification, or acoustic confirmation is claimed.

## 6. Completion status

**Completed:** dataset-level seven-text inventory; genre and speaker facts from the published methodological cross-check; provenance distinction between repository metadata and secondary corpus description; text-to-audio alignment protocol.

**Pending:** access to the actual overview PDF and all-texts PDF; exact seven text headings and page spans; identification of the interlinearized text; archive member inventory; text/audio mapping; duration and timestamp measurements; listening and speaker validation.

**Disposition:** research audit only, not a learner-facing lesson. No learner catalog, `lessons/index.json`, production data, main branch or deployed website changed.

## References

Belelli, Sara. 2021. *The Laki variety of Harsin: Corpus and sound files*. Bamberg: University of Bamberg. DOI: 10.48564/unibafd-53x0k-zxv69. https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

Ahmadi, Sina, et al. 2023. “Approaches to Corpus Creation for Low-Resource Language Technology: The Case of Southern Kurdish and Laki.” The paper describes the Harsini corpus as seven monologic narratives (five folktales and two anecdotes), recorded from four speakers, manually transcribed and translated, with one text interlinearized.

Belelli, Sara. 2021. *The Laki variety of Harsin: Grammar, texts, lexicon*. Bamberg Studies in Kurdish Linguistics 2. Bamberg: University of Bamberg Press. DOI: 10.20378/irb-51703.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**
