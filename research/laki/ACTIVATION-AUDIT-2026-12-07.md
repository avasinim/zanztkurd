# Avasin Laki Courses — Activation Audit

**Date:** 2026-12-07  
**Working branch:** `feat/laki-courses-activation-2026-12-07`  
**Base:** `main`  
**Status:** Repository audit recorded; no production activation.

## Confirmed site structure

- The South Ring (`بازنەی باشور`) already exists in `lessons/catalog.html`.
- The Laki choice (`data-language="laki"`) already exists inside `#southChoices`.
- The current catalog controller only enables the catalog for `central-course` and `phonetics`. Laki therefore falls through to the generic coming-soon message.
- The current `lessons/index.json` contains the existing central/Kurmanji catalog data, not a Laki course registry.
- `COURSE-REGISTRY.md` and `PROJECT-CONTINUITY.md` currently document the existing central and Kurmanji courses; they do not define the two Laki courses.

## Existing Laki research material found on earlier test branches

- Branch `feat/laki-appendices-397-400-test-2026-11-26` contains `laki-research.html` and `research/laki/appendices-397-400.md`.
- These are explicitly marked as test/research material, not a complete published curriculum.
- The appendices cover causal, purpose, temporal, and conditional clauses (397–400).
- Research safeguards in those files correctly limit generalization to Harsini Laki and prohibit invented corpus examples.
- Branch `feat/laki-research-refresh-from-main-2026-11-27` also contains the Laki research page and appendix material. These branches are references for recovery, not production-ready course data.

## Intended course identities

1. `ڕێنووسی سەرەتایی و لەکی`
2. `ڕێزمان و مۆرفۆلۆجی لەکی`

## Safety boundaries

- Do not modify `main` directly.
- Do not change existing Kurmanji or central-course content, catalog mappings, or production data.
- Do not publish placeholder lesson cards or guessed lesson counts.
- Do not treat the research appendix page as the complete Laki curriculum.
- Preserve source transliteration and mark the scope of Harsini evidence; do not generalize to all Laki varieties without comparative evidence.
- Do not merge or deploy without final review and explicit approval.

## Next implementation steps

1. Recover and inventory the actual Laki lesson texts and their source references from prior project materials.
2. Deduplicate and validate the lesson inventory; separate Course 1 (orthography) from Course 2 (grammar/morphology).
3. Verify every linguistic example against Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, and other cited sources; label theoretical examples clearly.
4. Build a Laki-specific catalog data source and course pages without changing the existing central/Kurmanji mappings.
5. Update the Laki selection handler so only `laki` opens the Laki catalog.
6. Run catalog, navigation, progress, access-control, and regression tests before proposing a pull request.

**Current verified result:** Laki is present as a South Ring selection, but its course catalog and lesson content are not yet wired into the live catalog. No production files were changed by this audit.

## Latest continuity checkpoint recovered from the Library (2026-12-06)

The Library contains `Avasin_Laki_Continuation_Checkpoint_2026-12-06.docx`. It records:
- Course 1: introductory Laki orthography and phonology, with the orthography treated as an Avasin educational proposal unless a broader standard is evidenced.
- Course 2: Laki morphology and grammar, including nominal morphology, pronouns/clitics, verbal inflection, syntax, and word formation.
- Lesson progress in the latest sequence: lessons 20–40 are indexed, but the checkpoint explicitly says this is a progress index, not complete lesson text.
- Lessons 35–40 conflict with the 2026-11-28 snapshot's lesson numbering. The conflict must be resolved from the original chat/archive before lesson 41 is authored or course numbering is published.
- Lessons 35–40 and earlier verbal paradigms require source-by-source checking. Present Perfect and Pluperfect are specifically flagged as high-risk for errors.
- The checkpoint requires separation of actual Laki learner text from Sorani research notes. Sorani-language scaffolding must not be presented as a completed Laki-language lesson.
- The checkpoint states that the previous Closeout Pack v2 (2026-12-04) is retained byte-for-byte in the 2026-12-06 archive update.

This checkpoint supersedes any assumption that lesson text 1–490 is already present in the repository. The archive is a continuity and preservation package, not proof that all lessons are complete or publication-ready.


## Additional Library recovery — 2026-12-07

The following source-control documents were located and read in the Library:

- `Avasin_Laki_Research_Archive_v1.3.docx` — records appendix topics 77–160, the two-course outline, source boundaries, and a warning that the appendix table is a progress record rather than a complete copy of every original text. It explicitly says the full texts of appendices 77–160 were not all consolidated in that document.
- `Avasin_Laki_Phonology_Addendum_v0.2.docx` — records a real disagreement in reported vowel inventories: Harsin (Belelli 2021) reports 9 vowel phonemes; Kuhdasht (Geravand et al. 2021) reports 9 simple vowels plus 6 diphthongs; an Oxford Handbook chapter reports 8 vowels. The addendum says the full source PDFs and audio still need inspection. These counts must remain source- and variety-labelled, not collapsed into a single universal Laki inventory.
- `Avasin_Laki_Research_Log_v0.3.docx` — confirms the Harsin corpus metadata (seven texts recorded in Harsin in 2014) but explicitly records that the corpus PDF/audio had not yet been downloaded and aligned in that research pass. It also distinguishes verified bibliographic metadata from uncompleted source reading.
- `Avasin_Laki_Appendices_382-387_Archive_v1.6.docx` — latest preserved correction for Harsini clitic/A-past analysis; keep Harsini and Kakavandi evidence separate.
- `Avasin_Laki_Project_Closeout_Snapshot_2026-11-28.docx` and `Avasin_Laki_Continuation_Checkpoint_2026-12-06.docx` — preserve the numbering conflict and the warning that much lesson work is Sorani-language research scaffolding rather than final Laki-language teaching text.

### Recovery limitation

Library search located the 2026-12-06 README naming `Avasin_Laki_Project_Archive_Update_2026-12-06.zip` and stating that it preserves `Avasin_Laki_Project_Closeout_Pack_v2_2026-12-04.zip` byte-for-byte, but the ZIP archive itself was not returned as a readable/searchable Library item in this recovery pass. Therefore its internal manifest and contents have **not** been independently inspected here. Do not claim the ZIP has been opened or integrity-checked.

### Current inventory conclusion

The recovered DOCX files are valuable research-control and continuity records, not the full original lesson archive. They do not authorize constructing missing lesson text from summaries. Before course activation, the remaining task is to recover the original lesson texts and appendices, then classify each item as verified / needs revision / incomplete evidence / research note only. The Laki site catalog must remain unactivated until this evidence inventory is adequate.


## Lesson-level evidence recovered — Lessons 73–77

The Library also contains `Avasin_Laki_Lessons_73-77_Audit_Addendum_v0.1.docx`. It is a source-audit note, not the original lesson texts. It records the following Harsini-specific checks against Belelli (2021), especially §§3.13.1–3.13.10, pp. 144–178:

- **73 — Verb stems:** present and past stems are distinct; present stems are not generally predictable from the past stem. Starred/unattested forms must not be presented as verified.
- **74 — Present indicative and preterite:** preserve the difference between present and past stems and their personal endings; the Harsini present can also express future meaning. Do not mix the third-person singular zero ending in the preterite with present endings.
- **75 — Imperfect:** the recorded `ma-` construction is described as a feature of Kermanshah Laki dialects in the source; do not generalize it to all Laki or Kurdish.
- **76 — Present subjunctive, imperative and prohibitive:** preserve the distinction between `bi-` and `na-` constructions and the person restrictions; irregular verbs such as ‘be/have’ need separate treatment.
- **77 — Past subjunctive:** the source evidence is explicitly provisional and limited, particularly for counterfactual conditions. Do not publish a complete paradigm or universal rule from this note.

The addendum explicitly requires comparing the original lessons with source pages/tables and recording dialect, page, example number, gloss, and confidence. It does not replace the original lesson text and contains no newly invented Laki examples.

**Implication for course recovery:** these lesson numbers are a separate audit trail and must not be confused with the unresolved 35–40 numbering conflict. Preserve both records until original lesson files/chat text establish the canonical sequence.


## Newly recovered archive inventory — 2026-12-07

### Appendices 330–406

Located and read `Avasin_Laki_Appendices_330-406_Archive_v1.0.docx` (4 pages). This is a continuity/index archive: it explicitly states that it is **not** a verbatim copy of all lesson texts and that the full lesson texts must be recovered separately from earlier conversations. It indexes topics 330–406, including:

- 330–341: Harsini prosody, morphophonology, syllables/phonotactics, phonemes/allophones, vowel system and sequences, stress and morphology.
- 342–356: noun phrase, Ezafe, adjectives/comparison, pronouns, demonstratives/interrogatives/indefinites, numerals/classifiers, adverbs, discourse particles, adpositions and conjunctions.
- 357–381: verbal stems and inflection, causative/passive, complex verbs, modal/negative prefixes, personal endings, tense/mood forms, copula/progressive/modality, coordination and subordination.
- 382–406: relative/adverbial/conditional clauses, derivation, reduplication, compounding, morphology in texts, clitics, clitic placement/functions, reflexives, demonstratives, interrogatives and indefinites.

The archive itself flags several controls: Harsini must not be generalized to all Laki; Belelli's transcription is research transcription, not the Avasin orthographic standard; the seven-text Harsin corpus is limited; several examples and paradigms need direct PDF/source checks; lessons 394 and 395–399 need further review; lesson 406 is only a draft and overlaps the older appendix 382 topic. The duplicate 406/382 record must be reconciled, not silently deleted or renumbered.

### Appendices 382–387

Located and read `Avasin_Laki_Appendices_382-387_Archive_v1.6.docx`. This is a substantive source-linked appendix archive for Harsini, including detailed work on adjective comparison, degree/quantity adverbs, and discourse particles (among other entries in the range). It cites Belelli (2021) with section/page references and preserves the earlier clitic/A-past correction. These appendices are research analyses with source transcriptions; they are not automatically finished learner lessons in Laki. Retain v1.6 unchanged as the latest preserved version.

### Current recovered material classes

1. **Continuity indexes / snapshots:** course plans and topic-number registers, including the 2026-11-28 snapshot and 330–406 archive.
2. **Source-audit addenda:** lesson 73–77 audit and clitic/phonology research appendices.
3. **Substantive source-linked research appendices:** notably 382–387 v1.6 and earlier numbered research appendices.
4. **Original full lesson texts:** still not recovered as a complete, verified set. No basis yet to generate a complete production catalog or declare a lesson count.

### Numbering and editorial controls

- Preserve the distinct lesson progress registers (20–40, 35–40, 73–77, 330–406) as independent records until original lesson text establishes canonical numbering.
- Resolve duplicate/overlapping topics such as 406 and 382 from original records before catalog assignment.
- Do not infer that every indexed number is a complete lesson, or that appendices 382–387 represent the whole 382–387 lesson sequence.
- No production catalog, course pages, or live mappings were changed during this recovery.


## Search for later numbered archives — 2026-12-07

A Library search for later numbered Laki archives (including lesson/appendix ranges 407–490, 300–329, and original Course 1 lessons 1–25) did not surface a distinct full-text archive for those ranges in the returned results. The search did surface the closeout snapshot, research appendices, and continuation checkpoint, but those sources explicitly describe gaps and continuity indexes rather than complete verbatim lesson sets.

This is a search result, not proof that no such file exists anywhere in the Library or earlier chats. Current recoverable evidence therefore remains:
- course-level plan and continuity snapshots;
- lesson topic index 330–406;
- substantive research appendices including 382–387;
- lesson audit notes 73–77;
- a checkpoint indexing recent work through lesson 40 with unresolved numbering conflict.

No lesson 407–490 text has been imported into the site repository, and no claim is made that the previously discussed 487–490 topics have been recovered as full lesson files. Continue searching Library and prior conversation artifacts before writing or publishing those lessons.
