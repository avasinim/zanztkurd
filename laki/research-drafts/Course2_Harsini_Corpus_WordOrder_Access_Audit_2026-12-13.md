# Course 2 — Harsini Corpus Access and Word-Order Sampling Protocol

**Date:** 2026-12-13  
**Purpose:** Record the current access state and define a reproducible corpus sample before making claims about Harsini constituent order.  
**Status:** ACCESS VERIFIED; CORPUS CONTENT NOT YET RETRIEVED; NO WORD-ORDER COUNTS PRODUCED.

## 1. Official corpus record

The University of Bamberg FD-Repo record describes a corpus of seven Harsini texts recorded in Harsin in 2014. It lists:
- `laki-harsin_all-texts.pdf` — 1.4 MB; MD5 `c24f6468370b2204cfe4fd5a48f1722b`.
- `laki-harsin_audio-files.zip` — 514.0 MB; MD5 `04e40f0909c669c787340b944cc41f5c`.
- `laki-harsin_corpus-overview.pdf` — 132.2 kB; MD5 `509d35231cc04a212007f17972550160`.

Original record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69  
Corpus DOI shown by the original record: https://doi.org/10.48564/unibafd-53x0k-zxv69

The University of Bamberg's current corpus hub (created 2026) lists a replacement DOI for the Laki resource: `10.48564/unibafd-5ny05-56352`. The hub says the corpus resources have moved. The replacement record could not be opened or downloaded in this session; it is recorded as a new retrieval route to test, not as verified file access.

Hub page: https://fd-repo.uni-bamberg.de/records/gwpts-v7x40  
Replacement DOI: https://doi.org/10.48564/unibafd-5ny05-56352

## 2. Retrieval attempts in this session

1. Opened the original FD-Repo record and verified the seven-text description, file names, sizes and checksums.
2. Followed the PDF download link. The web retrieval service reported that the file URL was not accessible.
3. Attempted a direct download of the same official PDF URL in the working container. The download failed.
4. Inspected the current Bamberg corpus hub and found the new DOI above.
5. Attempted to open the replacement DOI and its likely FD-Repo record URL. Neither yielded an accessible record in this session.

**Result:** No corpus PDF bytes were obtained. No checksum was computed locally. No transcription, corpus locator, WAV file or acoustic event was independently inspected. This document does not claim that a corpus sample has been analysed.

## 3. Sampling protocol once the PDF is accessible

For each of the seven texts, extract every eligible finite clause or a clearly documented systematic sample. Preserve the source transcription verbatim and annotate:

- text ID and line/page locator;
- clause type: independent, interrogative, complement, relative, adverbial, conditional;
- predicate type: intransitive, transitive, ditransitive, copular/experiencer;
- overt subject NP/pronoun and its position;
- direct object and indirect object/recipient, where present;
- verb and any clitic or verbal particle;
- surface order (e.g. SOV, SVO, OVS, dislocated, unclear);
- topic/focus status only when supported by discourse context;
- tense/aspect/mood and alignment construction;
- confidence and ambiguity notes.

Do not count a dislocated pronoun as a canonical argument position without recording the dislocation. Do not combine Experiencer constructions with ordinary transitive clauses. Do not treat prepositional complements as direct objects. Separate corpus evidence from examples quoted only in the grammar.

## 4. Questions to answer — not assumptions

1. What is the distribution of subject–object–verb order in ordinary transitive clauses?
2. Do intransitive clauses show a consistent subject position relative to the verb?
3. How are recipients and themes ordered in ditransitive clauses?
4. Do interrogatives, subordinate clauses and relative clauses differ from independent declaratives?
5. How frequent are left/right dislocation and overt pronouns, and what discourse conditions are actually recoverable?
6. Does order vary by text, speaker, predicate type or tense/alignment?

No categorical SOV rule is to be asserted unless the sample, exclusions and counts support it. If the seven texts are too small or genre-restricted, report that limitation.

## 5. Relation to the existing book-based audit

Read together with:
`Course2_Harsini_ArgumentStructure_Alignment_InformationStructure_SourceAudit_2026-12-13.md`.

That audit already records book-located examples of subject agreement, optional overt pronouns, frequent left/right dislocation, object/oblique pronouns and tense-sensitive alignment. Those examples are not a substitute for a fresh, systematic pass through the separate corpus transcription.

## 6. References

- Belelli, Sara. 2021. *The Laki Variety of Harsin: Corpus and Sound Files*. University of Bamberg. DOI: 10.48564/unibafd-53x0k-zxv69 (original record).
- University of Bamberg, *Language and corpus resources of the Dept. of General Linguistics* (2026 hub), listing the replacement Laki corpus DOI 10.48564/unibafd-5ny05-56352.
- Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. DOI: 10.20378/irb-51703.


## 7. Retrieval recheck — official hub and legacy record (2026-12-13)

A second web check established the following distinction:

- The University of Bamberg hub record `gwpts-v7x40` is explicitly **Collection Metadata-only**. It lists the Laki corpus and points to replacement DOI `10.48564/unibafd-5ny05-56352`, but the DOI target could not be opened by the retrieval service in this session. The hub itself reports zero bytes of data and says to follow the DOI to the resource.
- The legacy record `53x0k-zxv69` remains publicly indexed and still displays the three downloadable files, including `laki-harsin_all-texts.pdf` (1.4 MB) and its MD5. Its record page and PDF.js preview route open, but the preview remains at 0% and the direct file endpoint returns an inaccessible response. A direct container download of that exact endpoint also failed.
- Therefore, the newer DOI is a verified **catalogue route**, not verified file access. The legacy record is a verified **file listing and preview route**, not successful retrieval of the PDF bytes.

Verified public pages:
- Hub: https://fd-repo.uni-bamberg.de/records/gwpts-v7x40
- Legacy corpus record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Legacy PDF preview: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/preview/laki-harsin_all-texts.pdf?include_deleted=0
- Replacement DOI: https://doi.org/10.48564/unibafd-5ny05-56352

No local checksum verification, transcription inspection, locator cross-check or audio listening has occurred. The access status remains **metadata and endpoint verified; file bytes unavailable**.


## 8. Exact legacy PDF link test (2026-12-13)

The legacy record was opened again and the exact `Download` link for `laki-harsin_all-texts.pdf` was followed. The repository page resolves the file link to:

`https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/files/laki-harsin_all-texts.pdf?download=1`

The web retrieval service explicitly reports that this URL is not accessible. This confirms that the failure is at the file endpoint, not merely a failure to discover the download link. The record itself still labels the dataset Open and lists the PDF with MD5 `c24f6468370b2204cfe4fd5a48f1722b`.

No bytes were retrieved and no checksum was locally computed. The next practical action is a request to the repository support address `fdm@uni-bamberg.de` asking for a working access route or confirmation of the current DOI/endpoint. This is a proposed request only; no email has been sent.


## 9. Repository support routing clarified (2026-12-13)

A fresh check of the University of Bamberg's official IT-Service page identifies a more specific technical contact for the FD-Repo platform: `fdm.its@uni-bamberg.de`. The central Research Data Management (FDM) service remains `fdm@uni-bamberg.de` and is the appropriate general contact for access, data-management and repository guidance. The IT-Service page explicitly associates `fdm.its@uni-bamberg.de` with technical support for `fd-repo.uni-bamberg.de`.

Official contact pages:
- Central FDM service: https://www.uni-bamberg.de/ub/forschen-und-publizieren/forschungsdatenmanagement/
- FD-Repo technical support listing: https://www.uni-bamberg.de/its/wir/struktur/it-forschungs-und-projektunterstuetzung/

Recommended escalation, not yet performed:
1. Send the access/availability question to `fdm@uni-bamberg.de`.
2. If the problem is a broken download or repository endpoint, copy `fdm.its@uni-bamberg.de` or send a separate technical support request with the exact failing URL.
3. Include the legacy record DOI `10.48564/unibafd-53x0k-zxv69`, replacement hub DOI `10.48564/unibafd-5ny05-56352`, filename and published MD5.
4. Ask whether the replacement DOI points to a new record containing the files or is only a catalogue-level redirect.

The seven-text Harsini corpus description and file listing remain visible on the legacy public record. No PDF/audio bytes have been retrieved; no local checksum or content verification has been performed. No email has been sent.

## 10. Fresh access-status recheck — 2026-12-15

A fresh web inspection of the official legacy FD-Repo record confirms that the dataset page remains publicly accessible and labels the dataset Open. It still lists the transcription PDF, audio ZIP and corpus overview, including the published MD5 values. The page describes seven Harsini texts recorded in Harsin in 2014. However, following the exact PDF Download link again returns an inaccessible file endpoint in the retrieval service. The replacement DOI `10.48564/unibafd-5ny05-56352` is listed by the University of Bamberg's current language/corpus hub, but its DOI target remains inaccessible in this retrieval session; the hub table labels its Zenodo counterpart TBA. This is not evidence that the files have been retrieved or mirrored elsewhere.

Freshly verified public pages:
- Legacy record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- University of Bamberg corpus hub: https://extern.fis.uni-bamberg.de/en/entities/researchdata/a32bba66-44ea-4a4b-aaff-92e00d7b32c8/
- Replacement DOI: https://doi.org/10.48564/unibafd-5ny05-56352
- Exact PDF endpoint tested: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/files/laki-harsin_all-texts.pdf?download=1

**Updated conclusion:** metadata and public file listing are confirmed; PDF/audio bytes remain unavailable in this workflow. No local checksum, transcription, WAV, token, locator or acoustic event has been independently verified. Therefore no word-order counts or new word-order generalizations are licensed. The earlier sampling protocol remains valid and should be executed only after obtaining the transcription PDF.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**
