# Belelli (2021) Harsini corpus — provenance and QA protocol

**Date:** 2026-12-13  
**Status:** source-provenance audit; no corpus transcript or audio token has been independently re-transcribed in this pass  
**Primary dataset:** Sara Belelli, *The Laki variety of Harsin: Corpus and sound files* (2021), University of Bamberg, DOI: 10.48564/unibafd-53x0k-zxv69.  
**Related monograph:** Sara Belelli (2021), *The Laki variety of Harsin: Grammar, Texts, Lexicon*, Bamberg Studies in Kurdish Linguistics 2, DOI: 10.20378/irb-51703.

## 1. Official dataset identity and contents

The University of Bamberg FD-Repo record identifies an open dataset in Laki, created by Sara Belelli. It describes a selection of seven Harsini texts, with PDF transcriptions and WAV sound files. The record states that these seven texts were recorded in Harsin between 10 January 2014 and 27 February 2014.

Files listed by the official record:
- `laki-harsin_all-texts.pdf` — 1.4 MB; MD5 `c24f6468370b2204cfe4fd5a48f1722b`.
- `laki-harsin_audio-files.zip` — 514.0 MB; MD5 `04e40f0909c669c787340b944cc41f5c`.
- `laki-harsin_corpus-overview.pdf` — 132.2 kB; MD5 `509d35231cc04a212007f17972550160`.

The repository page itself reports a metadata creation/modification date of 25 July 2025, while the dataset citation and publication year are 2021. These are different metadata fields and must not be conflated.

Official record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69  
Dataset DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69

## 2. Seven texts listed in the monograph

The monograph's contents (printed pp. vii–viii) identify the following text sequence:

| Text | Title in source | English title | Printed starting page |
|---|---|---|---:|
| 1 | Nameyna | The felt-made girl | 231 |
| 2 | Čuwīna | The wooden girl | 253 |
| 3 | Šü kačaɫ | The bald groom | 273 |
| 4 | Mā(h) pīšānī | Moon-forehead | 283 |
| 5 | Mardi xīyāɫpardāz | The daydreamer | 301 |
| 6 | Žin līva | The crazy wife | 309 |
| 7 | Mīmī nařadö | The demonic aunt | 329 |

Text 1 is also presented as the fully interlinear-glossed sample in Chapter 6, beginning on printed p.343. This is the best controlled starting point for a future aligned transcript audit, but its printed text is not a substitute for checking the corresponding sound file.

## 3. Fieldwork provenance and sampling

Belelli §1.5 (printed pp.33–37) describes three fieldwork trips between January and April 2014, separated by one or two weeks and lasting two months in total. The overall fieldwork generated more than two hours of connected speech from native speakers at several locations in Harsin County (Bisotun, Chālābe, Harsin and Parive) and additional Kākāvandi Laki material from Darb-e Gonbad (Delfān County, northern Lorestān).

For the present Harsini study, the author selected only materials collected in Harsin from speakers native to Harsin city and the neighbouring village of Parive. The seven texts were selected based on content, recording quality and fluency. Their combined duration is 58 minutes 53 seconds.

Specific collection information given in §1.5:
- Texts 1, 3, 4 and 7 were collected during daily visits to consultants' homes.
- Texts 5 and 6 were recorded during the second visit, when the author stayed with the Jahānbakhshi family.
- The book explicitly identifies Texts 1 and 7 as examples of the Parive variety (footnote 78, printed p.31).
- Do not infer the origin of Text 2 or assign a particular consultant to a text unless the text's own introduction or corpus overview confirms it.

The author reports that all selected texts received rough transcriptions and English translations in situ; uncertain passages were later checked and modified in Italy, consulting native speakers when necessary. The recordings were made in linear WAV at 44 kHz using an Olympus LS-11 recorder with built-in microphones. The researcher sought spontaneous, minimally interrupted speech, but notes that sporadic Persian code-mixing and code-switching remained.

## 4. Source transcription and editorial limits

The monograph's “Notes on transcription” (printed p.ix) explicitly says that the transcription system is provisional, minor inconsistencies may remain, and further research is needed before a more stable system can be established.

The author also explains that:
- Quoted words and sentences were normally kept as they appeared in their original sources.
- Only examples from Fattah (2000) were normalized to the monograph's transcription conventions for ease of reading and comparison.
- Forms transcribed from Arabic-based script sources were sometimes tentative.
- Arbitrary transcription choices may have caused minor inconsistencies and inaccuracies.

The book uses equals signs for enclitics, hyphens for segmentable morphemes, periods for multiple gloss elements corresponding to one object-language element, and underscores for multiword object-language units glossed as one element. These distinctions must be retained in any diplomatic transcription.

## 5. Documented limitations relevant to teaching

Belelli notes that the selected Harsini texts consist mostly of traditional narratives and folktales in monologue form. Everyday conversation, media speech, descriptions of real-life events, and accounts of local customs/crafts are essentially absent. The author warns that this limited range can affect vocabulary coverage and produce only a partial image of the language.

The author also states that the phonological description and transcriptions were based primarily on auditory perception and discrimination; adequate acoustic analysis of speech samples was lacking. Future laboratory measurements and correction of remaining errors are identified as desirable.

Consequences for Avasin:
1. Label examples from this dataset as Harsini, with the particular text/speaker/locality when known.
2. Do not present narrative-only frequencies as general everyday-language frequencies.
3. Do not treat absence from these seven texts as evidence that a form does not exist.
4. Do not generalize Harsini forms to Kuhdasht, Kākāvandi, Kakavandi, Češin or all Laki.
5. Keep original transcription, source segmentation, gloss, translation and Avasin pedagogical respelling in separate fields.
6. Mark unresolved readings; do not silently repair them to match Avasin spelling.
7. For pronunciation claims, compare the PDF transcription with the corresponding WAV and, where needed, inspect acoustic evidence. A PDF-only reading cannot verify phonetic realization.

## 6. Access and verification status for this pass

The official dataset record and file names, sizes and checksums were verified from the University of Bamberg repository page. The PDF preview endpoint opened, but the direct PDF download was not retrievable in the current work environment; the WAV ZIP was not downloaded or listened to. Accordingly:
- No audio was heard in this pass.
- No corpus PDF token was newly transcribed from the standalone dataset file.
- No checksum was independently computed against a downloaded file.
- The text titles and pagination above come from the monograph's table of contents; fieldwork and methodological claims come from §1.5 and the transcription notes.

This is a provenance and protocol record, not a corpus transcription, pronunciation audit, or learner-facing lesson.

## 7. Recommended controlled next pass

Begin with Text 1, *Nameyna*, because it is both the first narrative in Chapter 5 and the fully glossed sample in Chapter 6. For each segment, record:
- text number and page/line;
- exact source transcription and morpheme boundaries;
- corresponding WAV filename and timestamp, once accessible;
- source gloss and English translation;
- speaker/locality attribution only when explicitly documented;
- confidence and any discrepancy between printed transcription and audio;
- separate Avasin pedagogical rendering, only after the scientific record is fixed.

Do not upload the corpus PDF or audio archive into the public repository. Store only bibliographic metadata, short source references, QA notes and appropriately limited original research content.

## Sources

Belelli, Sara. 2021. *The Laki variety of Harsin: Corpus and sound files*. Bamberg: University of Bamberg. DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69. Official record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

Belelli, Sara. 2021. *The Laki variety of Harsin: Grammar, Texts, Lexicon*. Bamberg Studies in Kurdish Linguistics 2. University of Bamberg Press. §1.5, printed pp.33–37; “Notes on transcription”, printed p.ix; Part III, Chapter 5, printed pp.227–342; Chapter 6, printed pp.343 ff. DOI: https://doi.org/10.20378/irb-51703. Full text: https://fis.uni-bamberg.de/server/api/core/bitstreams/78dfee78-f166-440d-86ca-efb2d0001faa/content


## 8. Repository migration and access check — 2026-12-13

A later University of Bamberg hub page states that the Bamberg language corpora have moved and lists a new University repository DOI for “Laki of Harsin (Belelli 2021)”: `10.48564/unibafd-5ny05-56352`. The hub page is therefore a newer discovery route than the original Multi-CAST URL cited in the monograph. The DOI is recorded here as a migration pointer, not as proof that the files were successfully retrieved in this session.

The current Multi-CAST collection record (version 2608, published August 2026) describes 21 language corpora and links separate audio archives for its listed corpora; the Laki corpus is not among the 21 entries shown on that collection page. Do not assume that the Laki materials are bundled in `multicast_2608.zip`. The hub page and the individual Laki dataset DOI should be treated as the authoritative routes to resolve the current repository location.

The accessible text extraction of the monograph used in this pass also ends around the printed pp.176–178 range. It provides the contents entry for Text 1 but not the complete Chapter 5 text beginning at printed p.231 or the fully glossed Chapter 6 text beginning at p.343. The alternate public PDF mirror exposed the same early-book range only. Thus the contents and metadata were verifiable, but the Nameyna narrative itself could not be source-audited from the retrieved text.

### Updated access status

- Original FD-Repo item `10.48564/unibafd-53x0k-zxv69`: record and file inventory visible; direct file download failed in this environment.
- New Bamberg migration pointer `10.48564/unibafd-5ny05-56352`: discovered on the university's corpus hub; target record not retrievable through the available web route in this pass.
- Multi-CAST archive version 2608: inspected; Laki is not one of its listed 21 corpora.
- Monograph Chapter 5 / Chapter 6: not present in the accessible extracted page range in this pass.
- Audio: not downloaded or listened to; no phonetic/transcription comparison performed.

Next evidence-gated action: obtain the actual `laki-harsin_all-texts.pdf` and corresponding WAV archive from the new Bamberg record (or user upload). Only then begin a line-by-line and time-aligned audit of *Nameyna*.

## 9. Clarification of the migration DOI — 2026-12-13

A re-check of the University of Bamberg's current corpus hub clarifies the status of the newer DOI. The hub lists `10.48564/unibafd-5ny05-56352` as the current University repository DOI for “The Laki variety of Harsin (Belelli 2021)”, but its Zenodo destination is still marked “TBA”. This is a migration/discovery pointer; it is not evidence that a replacement Zenodo record or downloadable files were successfully retrieved.

Keep the identifiers distinct:
- Original FD-Repo dataset record: `10.48564/unibafd-53x0k-zxv69`; its page still exposes the PDF and WAV ZIP inventory.
- New Bamberg hub DOI: `10.48564/unibafd-5ny05-56352`; listed by the current hub, with Zenodo destination still TBA.

The original record remains the only directly inspected item-level file inventory in this audit. No successful download, checksum recomputation, transcript extraction from the standalone corpus PDF, or listening to the WAV archive is claimed. Text 1 *Nameyna* therefore remains unaudited at line level. This clarification supersedes any wording that could imply the new DOI itself is a successfully retrieved dataset record.

Source: University of Bamberg, “Language and corpus resources of the Dept. of General Linguistics” hub, https://extern.fis.uni-bamberg.de/en/entities/researchdata/a32bba66-44ea-4a4b-aaff-92e00d7b32c8/ (accessed 2026-12-13).
