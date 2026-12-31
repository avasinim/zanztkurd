# Course 1 Topic 15 — Official Harsin Corpus Dataset Retrieval Check
Date: 2026-12-30
Branch: audit/laki-course1-topic20-24-review-2026-12-30

## Official repository record located
The University of Bamberg FD-Repo record for Belelli's 2021 Harsin corpus was opened and inspected:
- Record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69
- Creator: Sara Belelli
- Resource type: Dataset; language metadata: Laki.
- Description: WAV sound files and PDF transcriptions for seven texts in the Laki variety of Harsin, recorded in Harsin city between 10 January 2014 and 27 February 2014.
- Official transcription PDF: `laki-harsin_all-texts.pdf`, 1.4 MB, listed MD5 `c24f6468370b2204cfe4fd5a48f1722b`.
- Official audio archive: `laki-harsin_audio-files.zip`, 514.0 MB, listed MD5 `04e40f0909c669c787340b944cc41f5c`.
- Overview: `laki-harsin_corpus-overview.pdf`, 132.2 kB, listed MD5 `509d35231cc04a212007f17972550160`.

## Retrieval outcome in this session
The official record and its listed assets were verified at the metadata/page level. The PDF preview endpoint was opened, but the direct PDF download request could not be retrieved into the working environment during this session. The 514 MB audio archive was not downloaded. Consequently:
- No corpus token has yet been extracted or verified from the PDF.
- No WAV was listened to or aligned with a transcript token.
- No exact text ID, line locator, segmentation, gloss, or translation is newly asserted here.
- Do not mark Topic 15's word-level evidence gate as passed.

## Next reproducible steps
1. Retrieve `laki-harsin_all-texts.pdf` from the official record and verify its MD5 against the listed checksum.
2. Inspect its contents and choose one clearly printed Harsin token with an exact text ID and numbered unit/line.
3. Transcribe the source form exactly as printed; preserve any uncertain/OCR variants rather than normalizing.
4. Add segmentation, word-by-word gloss, translation, and analysis only where supported by the source.
5. Locate the corresponding WAV segment from the archive, listen to it, and record the actual alignment scope. If audio alignment cannot be verified, mark it pending and do not claim it.
6. Update Topic 15 only after the evidence chain is documented and re-fetch the file to verify the change.

## Scope and dialect limits
This dataset is a seven-text Harsin corpus. It is not a representative sample of every Laki variety and cannot by itself establish a universal Laki orthography. Any extracted example must be labelled Harsin-specific and source-bound.

## Non-actions
No learner draft, assessment, manifest, runtime mapping, main branch, Supabase data/schema, learner record, Pages deployment, or production activation was changed. This is a dataset discovery and retrieval-status record only.
