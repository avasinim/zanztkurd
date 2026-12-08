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


## Detailed review of Appendix Archive v1.6 — 2026-12-07

The 12-page Library file `Avasin_Laki_Appendices_382-387_Archive_v1.6.docx` was read in full. Important: the document is a versioned bundle containing the preserved v1.3 A-past correction, v1.4 archive and appendices 382–385, later addition 386, and appendix 387. It is not six equally verified finished lessons.

| Appendix | Topic | Evidence status in the archive | Editorial decision |
|---|---|---|---|
| 382 | Indefinite pronouns/adjectives and quantifiers | Working summary based on Belelli (2021), §3.6, pp. 111–118; sample examples are cited but archive explicitly requires direct PDF/context checking | Research draft; do not publish as a finished lesson |
| 383 | Place and direction adverbs | Working list; meanings of `vera` and some `va/=a` constructions explicitly need rechecking in source examples | Research draft; verify each form in context |
| 384 | Manner and time adverbs | Working list; several forms, including `ījürī/ajürī` and borrowed forms, require direct source verification | Research draft; not a final inventory |
| 385 | Comparative/equative/superlative adjective and adverb forms | Explicitly marked source-verified against Belelli (2021), §3.2.1, pp. 91–93; includes limits on corpus examples and irregular/historical forms | Strongest candidate for a source-checked teaching unit, but still needs learner-text adaptation, dialect label (Harsini), and exercise/language review |
| 386 | Degree and quantity adverbs | Added from Belelli (2021), §3.9.4, pp. 128–129; source-linked forms and functions are summarized, with explicit warning not to infer morphology beyond evidence | Source-backed research appendix; check original PDF examples before learner publication |
| 387 | Discourse particles | Source-linked to Belelli (2021), §§3.10–3.10.1, pp. 129–131; extensive functional list and discussion of `=īš`, allomorphy and discourse shifts; meanings are context-dependent | Source-backed research appendix, not a fully validated exhaustive inventory; needs contextual source/example audit |

### Preserved A-past correction (embedded v1.3)

The archive's first two pages preserve a critical correction: **Harsini lacks A-past clitic indexing** according to Mohammadirad (2020), §8.3.1.7.2, p. 385; do not transfer Kakevandi A-past patterns to Harsini. It also distinguishes verbal subject affixes from object clitics, e.g. `mi-wāz-im=ē` where `-im` indexes the subject and `=ē` the object. Preserve source transcription exactly and keep dialect scope explicit.

### Version integrity and scope

- Retain v1.6 as the latest bundle; do not overwrite embedded v1.3/v1.4 history.
- Appendix 385 is the only one in this 382–387 bundle explicitly declared verified against the cited source pages.
- Appendix 386 was added in v1.5; appendix 387 was added in v1.6.
- The document itself says it is not the complete archive for appendices 1–381; full original texts still need separate recovery.
- These are Harsini-focused research summaries. They must not be relabelled as universal Laki rules or silently converted from Latin research transcription into Avasin orthography.

### Practical course-planning consequence

For Course 2, appendix 385 can be considered a candidate for a carefully scoped Harsini pilot lesson after learner-level adaptation and quality review. Appendices 382–384 require source checking first; 386–387 require contextual examples and scope review. None should be counted as production-ready solely because an appendix file exists.


## Additional research appendices reviewed — 2026-12-07

### Research Appendix v0.5 (2 pages)

This is explicitly a source register and preliminary audit, not a finished lesson. It records four useful source leads:

1. Belelli (2022), “Laki Verbal Particles,” pp. 43–66: particles `ör`, `ər`, `(i)rā`, `ā`; the underlying spoken corpus is small and primarily Kakevandi (fieldwork 2014), with examples also from Harsin and Sarmaja-Hossein. The source warns that data are fragmentary and sometimes conflicting. Do not teach the four particles as a complete Laki-wide inventory.
2. Taghipour & Kahnemuyipour (2025), “Agreeing against the odds: When clitic clusters trigger agreement,” *Natural Language & Linguistic Theory* 43: 3027–3068, DOI 10.1007/s11049-025-09674-4. This is a new important source lead for split ergativity/agreement, but dialect/data and methodology must be read directly before deriving lesson rules.
3. Rasekh-Mahand (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” DOI 10.1515/9783111168852-007. Treat Češin nominal morphology, Ezafe, definiteness, plural and clitic data as a distinct variety; do not merge it with Harsini/Kakevandi.
4. Mirdehghan & Moradkhani (2010), “Personal Pronouns in the Kakavandi Laki Dialect of Harsin,” *Iranian Studies* 43(4): 513–531, DOI 10.1080/00210862.2010.495569. The appendix notes that only an abstract-level summary was used in that research pass; do not rely on details until the full article is read.

The appendix explicitly instructs that source transcription and Avasin teaching orthography remain separate, every example must carry dialect/source/page and original transcription, and no fabricated examples or universal rules be added.

### Research Appendix v1.4 (2 pages)

This is a focused Harsini clitic research note based on Mohammadirad (2020), §8.3.1.7, pp. 384–387. It documents independent and bound clitic forms, functions (adnominal possessor, object, prepositional complement, non-canonical subject), attachment positions, restrictions, and the distinction between subject verbal suffixes and object clitics. It reinforces the v1.3 correction that Harsini has no A-past clitic indexing and that Kakevandi patterns must remain separate. The appendix itself preserves source forms and labels the data as Harsini. It is a useful source-linked research note, but still requires learner-text adaptation and direct review of examples before being called a completed lesson.

### Updated evidence map

- **Strongest source-verified candidate:** Appendix 385 (Harsini adjective comparison), explicitly checked against Belelli (2021), §3.2.1, pp. 91–93.
- **Substantive, source-linked but still audit/adaptation required:** Appendix 386 (Harsini quantity/degree adverbs), 387 (Harsini discourse particles), Research Appendix v1.4 (Harsini clitics).
- **Drafts requiring direct example/context verification:** Appendices 382–384.
- **Source leads requiring full reading before lesson design:** Belelli 2022 verbal particles; Taghipour & Kahnemuyipour 2025 split ergativity/agreement; Rasekh-Mahand 2024 Češin; Mirdehghan & Moradkhani 2010 Kakevandi pronouns.

These appendices are evidence inputs for Course 2. They do not establish that the full original lesson sequence has been recovered, and none of these research notes should be counted as a production-ready course lesson without learner-facing text, exercises, references, language review, and explicit variety labels.


## Primary-source verification: Belelli 2022 and Taghipour & Kahnemuyipour 2025 — 2026-12-07

### Belelli (2022), “Laki Verbal Particles”

Primary institutional record checked: University of Naples L'Orientale IRIS record, handle `https://hdl.handle.net/11574/208937`. The record confirms author, year, chapter title, and that the post-print PDF is listed as restricted to the institution's internal network. The public record abstract identifies the paper's dialectological focus: verbal/postverbal particles plus quasi-homonymous postpositions are discussed as a feature of Laki-Kermanshahi varieties transitional to Southern Kurdish. The full chapter text was independently accessible through the University of Tuscia repository PDF endpoint recorded below.

The full-text extract at printed page 46 explicitly states that the description is based essentially on a small corpus of Kākāvandi oral material collected in 2014, supplemented by Aleshtar texts in Lazard (1992), lexicographic material (Kiyāni Kulivand 2011), and examples from Harsin and Sarmāje-Hosseinkhānī. The author explicitly says the available data remain fragmentary and sometimes contradictory, and calls for dedicated field research to check/revise provisional conclusions. The text identifies at least four commonly used particles: `ör`, `ər`, `(i)rā`, and `ā`; the wording “at least” and the stated data limitations must be retained in any teaching summary.

**Editorial status:** strong primary-source evidence for a research unit on verbal particles, but not a complete Laki-wide inventory and not a ready-made unified orthographic lesson. Every example must retain its source variety and original transcription. The chapter's dialectological discussion should not be turned into an unqualified claim that all Laki varieties share identical particle systems.

Public source URLs:
- Institutional record: `https://unora.unior.it/handle/11574/208937`
- Full-text repository endpoint: `https://dspace.unitus.it/server/api/core/bitstreams/e8569806-bf1c-46d6-b685-503ee26f1bd5/content`

### Taghipour & Kahnemuyipour (2025), “Agreeing against the odds: When clitic clusters trigger agreement”

Primary publisher record and full open-access article checked: *Natural Language & Linguistic Theory* 43, pp. 3027–3068; published 16 July 2025; DOI `10.1007/s11049-025-09674-4`. The article explicitly distinguishes present-stem clauses, which show accusative alignment, from past-stem clauses, which show ergative alignment. It argues that the split is conditioned by the verbal stem, not simply by grammatical tense or a perfective/imperfective contrast: the authors note that present/future perfect and past progressive clauses can also show the ergative pattern because they use the past stem.

The paper distinguishes Series I agreement suffixes from Series II clitics. In the presented analysis, Series I suffixes are verbal agreement markers; Series II clitics occur with direct/indirect objects, possessors, and ergative subjects. It argues that the clitic-cluster restriction (CCR) affects whether deficient pronouns remain low or raise to the edge of vP, which in turn affects agreement with T. The authors support the account with direct-object, prepositional-object, possessive, and complex-predicate patterns, and compare the results with Ardalani Kurdish.

**Dialect-scope caution:** the article's public text calls the language Laki but does not identify it as Harsini in the passages inspected; it cites earlier Laki work including Taghipour (2017). Therefore this study must be recorded as a separate Laki analysis with its own data/methodology audit. Do not use it to overturn the Harsini-specific Mohammadirad (2020) finding that Harsini lacks A-past clitic indexing. The two sources address different analyses/data contexts and the apparent contrast must remain explicit until the source data and varieties are reconciled.

**Editorial status:** high-value primary research for a Course 2 unit on stem-conditioned alignment and agreement, but the article's theoretical proposal must be distinguished from directly observed forms and from dialect-specific descriptive facts. No examples should be converted into Avasin orthography without a separately justified transliteration step.

Public source URLs:
- Publisher full text: `https://link.springer.com/article/10.1007/s11049-025-09674-4`
- DOI: `https://doi.org/10.1007/s11049-025-09674-4`

### Course-design consequence

These two sources justify planning two separate research-to-lesson units for Course 2:
1. Verbal particles and particle-verb constructions, with source/dialect labels and an explicit provisional-data warning.
2. Stem-conditioned alignment, agreement suffixes, and pronominal clitics, separating descriptive paradigms from the 2025 syntactic account and reconciling its data scope with the Harsini clitic archive before presenting a dialect-specific rule.

Neither source alone establishes the complete inventory of all Laki varieties. No production lesson or website catalog has been created by this source audit.


## Further primary-source leads: Taghipour 2024 dissertation and Mohammadirad 2024 — 2026-12-07

### Taghipour (2024), *Case and Phi-agreement in Laki: Parametrizing split-ergativity in Kurdish*

The University of Toronto PhD dissertation is confirmed by the University of Toronto alumni listing and a dissertation record linking to handle `http://hdl.handle.net/1807/140070`. The available abstract says the thesis examines five Kurdish dialects, with primary focus on argument structure, case and agreement in Laki. Its analysis proposes an aspect-based split associated with an anterior aspect head and a non-thematic ErgP; it also treats Laki deficient-object raising as driven by a Clitic Cluster Restriction.

This is not identical to the 2025 journal article's abstract and analysis, which describes the Laki split as conditioned by the verbal stem (present stem = accusative; past stem = ergative) and develops T/v as agreement loci. The 2025 article also discusses present/future perfect and past progressive data to argue that the split cannot be reduced to grammatical tense or perfective/imperfective aspect. This difference is an important research-history issue, not something to smooth over in a teaching lesson. The dissertation full text endpoint was not retrievable in the current web pass; its abstract and institutional alumni listing are verified, but chapter-level comparison remains outstanding.

Sources:
- University of Toronto PhD alumni listing: `https://www.linguistics.utoronto.ca/graduate-programs/phd-alumni`
- Dissertation handle: `https://hdl.handle.net/1807/140070`
- Abstract record: `https://dissertation.com/abstract/2322421`
- 2025 published article: `https://doi.org/10.1007/s11049-025-09674-4`

### Mohammadirad (2024), “External possession constructions in Laki”

The author's publications page confirms the article in *Linguistic Discovery* 18(1), pp. 1–25. The published abstract describes a Laki external-possession construction involving a 3SG bound pronoun originating historically from genitive/dative clitics. It reports that this construction is restricted to third person, occurs with stative predicates including copular constructions, and is strongly conditioned by the body domain rather than affectedness alone. This is a relevant Course 2 source for possessive constructions and clitic functions, distinct from ordinary adnominal possession and direct-object marking.

**Editorial status:** source lead verified bibliographically and at abstract level; full text, data variety, examples, and relationship to the Harsini/Kakavandi/Češin materials must be read before writing a lesson. Do not treat this abstract alone as a full grammar rule for every Laki variety.

Sources:
- Author's publications page: `https://masoudmohammadirad.github.io/publications.html`
- Author's CV bibliography: `https://masoudmohammadirad.com/CV_Masoud_Mohammadirad.pdf`

### New priority for Course 2 source review

Before drafting a general lesson on ergativity/agreement, compare Taghipour 2024 dissertation chapters with Taghipour & Kahnemuyipour 2025 article and with dialect-specific descriptions (especially Mohammadirad 2020 and Belelli 2021). For external possession, read Mohammadirad 2024 in full and compare its dialect scope with the Harsini and Češin clitic evidence. Keep bibliographic confirmation, abstract-level evidence, and full-text verified evidence as separate confidence levels.


## Correction and detailed extraction from Belelli (2022), pp. 43–60 — 2026-12-07

### Correction to the previous audit entry

The earlier audit paragraph incorrectly transcribed the second particle as `ər`. The primary text on p. 46 reads **`ēr`**. The four forms explicitly identified are `ör`, `ēr`, `(i)rā`, and `ā`. This correction supersedes the earlier spelling in this audit; do not propagate `ər` as Belelli's form. Preserve the author's diacritics in the source record.

### Dialectological distinction that must remain visible

Belelli (2022), p. 44 n.2, explicitly distinguishes “Laki proper” from Laki-Kermanshahi (L-Ker.) varieties: Laki proper has past-transitive agentive/alignment forms akin to Central Kurdish, while L-Ker. varieties show nominative-accusative alignment throughout their verbal system, as in Southern Kurdish. The article's examples deliberately identify individual varieties (Kākāvandi, Aleshtar, Harsin, Sarmāj-e Hosseinkhāni). Do not collapse these into one generic Laki paradigm. This also means a Course 2 unit on particles must mark each example's variety, not only call it “Laki.”

### Four particles: source-supported semantic notes

- **`ör`** (pp. 48–53): most productive in Kiyāni Kulivand's dictionary (nearly 100 verb combinations); prototypically ‘up’, but semantic range includes upward movement, away/aside, setting up a tent, drawing water, filling to a limit, telicity, and idiomatic shifts. Postverbal clitic placement is usual in the described materials; preverbal placement occurs notably in Aleshtar and may have dialectological significance. It can contrast with `hiz`; do not treat them as interchangeable.
- **`ēr`** (pp. 53–57): broadly ‘down’, but also ‘in(to)/inside’ and, with certain verbs, ‘out(ward)’/extraction; the author calls this unusual double-face orientation. It is attested in Laki and occasionally L-Ker.; Harsin L-Ker. more often uses preverbal `dir` for ‘out’. Do not reduce it to one English gloss.
- **`(i)rā`** (p. 58): scantily attested in textual corpora; dictionary examples suggest downward direction and abstract nuances such as abundance/firmness, but the article's single L-Ker. example for ‘around’ lacks corroborating primary examples. Confidence is low for broader semantic claims.
- **`ā`** (pp. 58–60): typically ‘back/return’; can indicate repetition, reiteration, reciprocity, return to a prior state, and ‘become’ with ‘be’. It is more flexible in VP placement and can appear on a preceding predicative complement. A related Harsin L-Ker. form `=ow` is reported with ‘open’ in one construction.

### Corpus and methodological caveats

The article states on p. 46 that the core description relies on a small 2014 Kākāvandi oral corpus; it supplements that with Aleshtar texts (Lazard 1992), dictionary material (Kiyāni Kulivand 2011), and examples from Harsin and Sarmāj-e Hosseinkhāni. The author says the data remain fragmentary and sometimes contradictory, and calls for dedicated field research to check/revise provisional conclusions. The list is “at least” four particles, not an exhaustive inventory. On pp. 60–62, the author further treats etymology and grammaticalization as hypotheses requiring wider lexical documentation and field research.

### Teaching decision

This source supports a **comparative research-based lesson**, not a universal four-item memorization chart. If adapted for learners, separate (a) the four source forms and gloss ranges, (b) variety-specific attestations, (c) postverbal vs preverbal placement, and (d) uncertainty/under-attestation. Retain the source's Latin transcription as evidence; do not automatically respell these items in Avasin orthography. No invented examples or generalized paradigms are permitted.


## Full-text review: Taghipour & Kahnemuyipour (2021) — 2026-12-07

Primary full text reviewed: Sahar Taghipour and Arsalan Kahnemuyipour, “Agreement with Deficient Pronouns in Laki: A Syntactic Repair to a Clitic Cluster Restriction,” in *Proceedings of the 38th West Coast Conference on Formal Linguistics*, pp. 417–426 (2021), Cascadilla Proceedings Project, document #3586.

**Data variety:** footnote 1 explicitly identifies the data as the Laki variety spoken in Kuhdasht, western Lorestan. It notes that classifications differ on whether Laki is grouped with Southern Kurdish; the paper's classification choice is not a universally settled label.

### Descriptive facts and examples

- The authors distinguish verbal agreement suffixes (Series I) from second-position vP enclitics (Series II). Series I are shown with present transitive/intransitive clauses and past intransitive clauses. The table gives -(e)m, -(i)n, -i/Ø, -(i)men, -(i)nān, -(e)n across person/number values.
- In past transitive clauses, subject agreement is generally shown with Series II enclitics on the first constituent in the vP. The table gives =(e)m, =(e)t, =i, =mān, =tān, =(ā)n.
- Series II forms are also illustrated as pronominal clitics for direct objects, prepositional objects and possessors. The authors explicitly note that clitic doubling is not allowed in the described variety.
- The authors state that present-vs-past labels are only an illustrative simplification: the split is not simply grammatical tense or a perfective/imperfective opposition. They point to past-stem verbs, including present perfect and past progressive forms, as showing the ergative pattern, and cite Taghipour (2017) for a temporal/stem-based account.
- Their syntactic proposal links deficient pronouns and the clitic-cluster restriction: two Series II clitics cannot be realized adjacently on the same host; in certain configurations a deficient pronoun raises to the vP edge and is realized as a Series I suffix through agreement with T. This is the authors' analysis, not a directly observable label in the examples.

### Critical limitations and relationship to later work

- The paper does not attempt to explain the positional distribution of agreement suffixes/enclitics in every context and leaves some questions for future research.
- Several judgements are marked as potentially speaker-variable or marginal; the authors discuss possible language-contact effects for some examples. Do not turn starred or variable judgements into universal prescriptions.
- This is Kuhdasht data, not evidence that Harsini has the same system. Keep it separate from the Harsini-specific Mohammadirad (2020) finding preserved in Appendix Archive v1.6 concerning absence of A-past clitic indexing in Harsini.
- The 2021 paper already discusses the stem-conditioned account and cites Taghipour (2017). Thus the 2025 paper's stem-conditioned description is not a wholly new observation; the later article develops a fuller account. The 2024 dissertation abstract's aspect-based formulation still requires chapter-level comparison before the research history can be reconciled.

**Editorial status:** full-text verified for a Kuhdasht-specific research unit on agreement suffixes, enclitics, deficient pronouns and CCR. It is not a universal Laki lesson and is not sufficient by itself to define a Harsini paradigm. Any teaching adaptation must retain the Kuhdasht label, source transcription, glosses, variable judgements and a clear separation between observed forms and syntactic analysis.

Source: https://www.lingref.com/cpp/wccfl/38/paper3586.pdf (no DOI is assigned in the proceedings record; cite the proceedings and document number rather than inventing one).

### Updated source-confidence register

- **Full text reviewed:** Taghipour & Kahnemuyipour (2021), Kuhdasht data; Belelli (2022), multi-variety verbal-particle study with explicitly fragmentary corpus; Taghipour & Kahnemuyipour (2025), publisher full text.
- **Abstract/bibliographic evidence only:** Taghipour (2024) dissertation (handle resolves to an inaccessible endpoint in this review); Mohammadirad (2024) external-possession article (author page abstract and bibliography confirmed, full article not yet read).
- **Harsini-specific source material:** Belelli (2021) grammar and recovered appendices; Mohammadirad (2020) clitic analysis as recorded in v1.6. Keep these dialect labels explicit and do not conflate them with Kuhdasht.

No production lesson or site catalog has been created by this source review.


## Follow-up verification: Taghipour (2024) and Mohammadirad (2024) — 2026-12-07

### Taghipour (2024) dissertation: abstract rechecked, full text still inaccessible

The dissertation record and University of Toronto PhD alumni listing independently confirm Sahar Taghipour's 2024 PhD, *Case and Phi-agreement in Laki: Parametrizing split-ergativity in Kurdish*. The abstract record was reopened and checked directly. It describes five Kurdish dialects and an aspect-based analysis in which ergative alignment is associated with an anterior aspect head; it further proposes a non-thematic ErgP and explains deficient-object raising in Laki through a Clitic Cluster Restriction. It explicitly emphasizes dialect-specific parameters and variation.

The linked handle `http://hdl.handle.net/1807/140070` was followed but the endpoint was inaccessible in this review environment. Therefore, no dissertation chapter, example table, or detailed argument has been verified. The 2024 dissertation remains **abstract-level evidence only**. Its aspect-based proposal should be compared with the stem-conditioned account in the 2021 Kuhdasht paper and the 2025 journal article, but no conclusion about theoretical revision or contradiction is justified until the dissertation's full text is read.

Sources:
- Abstract record: https://dissertation.com/abstract/2322421
- University of Toronto PhD alumni listing: https://www.linguistics.utoronto.ca/graduate-programs/phd-alumni
- Full-text handle (not accessible in this review): http://hdl.handle.net/1807/140070

### Mohammadirad (2024): abstract and conference evidence, journal full text not yet retrieved

The author's publications page confirms the article as Masoud Mohammadirad, “External possession constructions in Laki,” *Linguistic Discovery* 18(1), pp. 1–25 (2024). The abstract reports a Laki external-possession construction represented by a 3SG bound possessor on the verb, historically related to genitive/dative clitics. It states that this construction is restricted to third person, occurs regularly with stative predicates including copula constructions, and is especially accessible in the body domain; affectedness alone does not explain its distribution.

A publicly indexed *Book of Abstracts* for the 5th International Conference on Kurdish Linguistics contains an earlier conference abstract by Mohammadirad, “External possession in Laki,” with interlinear examples. It illustrates the bound possessor with possessed nouns functioning as subject, direct object, and indirect object, and reports a strong tendency for external realization with copula subjects and complements. This is useful corroborating conference material, but it is not the 2024 journal article's full text and must not be substituted for it. The journal full text, full example inventory, source-speaker/dialect metadata, and exact analysis remain outstanding.

Sources:
- Author's publications page: https://masoudmohammadirad.github.io/publications.html
- Author's paper listing: https://cambridge.academia.edu/MasoudMohammadirad/Papers
- Conference book of abstracts, “External possession in Laki”: https://static.uni-graz.at/fileadmin/veranstaltungen/kurdishlinguistics2021/PDFs/ICKL-5_Book-of-Abstracts.pdf (conference abstract, not journal article)

**Editorial status:** retain as an important candidate research unit on external possession and bound possessors, but do not yet draft a complete learner lesson from the abstract alone. Keep it separate from ordinary noun-phrase possession, direct-object clitics, and the Harsini-specific clitic description unless the article's own variety metadata supports comparison.

### Updated source-confidence register

- **Full text reviewed:** Taghipour & Kahnemuyipour (2021), Kuhdasht data; Belelli (2022), multi-variety verbal-particle study; Taghipour & Kahnemuyipour (2025), publisher full text.
- **Abstract / conference-abstract evidence only:** Taghipour (2024) dissertation; Mohammadirad (2024) external-possession article. The conference abstract provides example material but is not the journal article.
- **Harsini-specific descriptive base:** Belelli (2021) grammar and corpus; Mohammadirad (2020) clitic analysis as recorded in Appendix Archive v1.6. Do not conflate these data with Kuhdasht or with unspecified Laki data.

No production lesson, catalog, or live mapping has been created by this follow-up review.


## Full-text review: Mohammadirad (2024), “External possession constructions in Laki” — 2026-12-07

The full 25-page article in *Linguistic Discovery* 18(1), pp. 1–25, was recovered and reviewed through the author's Academia listing and a full-text ResearchGate copy. This supersedes the earlier abstract-only status. The article's full text gives the following source and dialect metadata and analysis.

### Corpus and dialect scope

- The study uses **12 narratives (approximately 70 minutes of speech) collected in 2017–2018**, plus translation tasks (article p. 3).
- The acknowledgements identify the consultants as **one native speaker of Laki Kakevandi** and **one native speaker of Laki Aleshtar** (p. 4 n.1). The paper therefore covers these two varieties, not a single undifferentiated “Laki” system.
- The author distinguishes “Proper Laki” (including Kakevandi/Aleshtar in this account) from northern transitional mixed Laki dialects that have lost tense-sensitive alignment and other typical Laki features through contact with Southern Kurdish varieties (p. 4 n.2).
- Some examples are explicitly sourced to earlier work, including Mohammadirad (2020a: 379–383) and Belelli (2020: 98); they must retain those individual source attributions. The study also cites Harsin material for selected examples, but its own narrative corpus consultants are Kakevandi and Aleshtar. Do not relabel the article's complete data set as Harsini.

### Two constructions must be kept distinct

**Type 1: past-transitive external possession**

- This continues a historical West Iranian pattern and is restricted to past transitive clauses.
- The possessum (PM) is the direct object; the external possessor (PR) is realized on the verb as a verbal person suffix.
- The person value of the external possessor is not restricted to third person.
- The article's Table 1 (p. 6) distinguishes verbal person suffixes from mobile person clitics. For example, forms in the suffix series include `-im`, `-īn`, `-ē(t)`, `-īmin`, `-īnān`, `-in`; the clitic series includes forms such as `=m`, `=t`, `=ē/=ī`, `=mān/=mon`, `=tān/=ton`, `=an/=n`. Preserve the source's dialect and allomorph labels; do not treat this short list as a universal paradigm for every Laki variety.
- The examples (6)–(8) are attributed to Mohammadirad (2020a: 383). The article explains that the past-transitive subject clitic and the possessor suffix have different functions and positions. This must not be conflated with the separate Harsini finding on A-past clitic indexing.

**Type 2: third-person-singular clitic external possession**

- This is the more distinctive Laki construction. The possessor is a bound 3SG clitic, usually `=ē` or `=y` after vowel-final stems (p. 8 n.8), historically related to Old Iranian genitive/dative clitics.
- It occurs across tense and transitivity, unlike Type 1. The possessor is realized on the verb, and an internal possessor clitic on the possessum is rejected in the relevant examples (13)–(15).
- Nominal possessors do not undergo this externalization in the same way; ordinary NP-internal possession remains the norm in the examples discussed.
- The 3SG clitic also appears in other functions in the article's examples: direct object, past-transitive agent, adpositional complement, and non-canonical subject/experiencer (examples 20–23). The author notes its reduced mobility and default attachment to the verb.

### Distribution and semantic constraints for Type 2

- External possession is reported with unaccusative subjects, selected direct objects, and selected oblique prepositional complements within the verb's argument structure. It is not reported with unergative or transitive subjects in the described patterns (pp. 10–15).
- Body parts and mental abstractions are especially accessible. Alienable objects, kinship terms, and other non-human possessums generally retain internal possession in the relevant non-copular examples (pp. 12–14).
- Crucially, copular and other stative predicates (“know”, “remain”, and perception verbs such as “see” and “hear”) also regularly allow Type 2 external possession (pp. 16–19). In these cases, affectedness alone cannot explain the construction. Copular complements may vary in alienability and still permit the pattern.
- The 3SG possessor restriction is descriptive; the author's explanations for why 3SG is selected are explicitly tentative and require further investigation (pp. 21–23). Do not teach the proposed frequency or grammaticalization explanations as settled facts.

### Editorial and teaching decisions

1. This article now qualifies as **full-text reviewed** and supports a carefully scoped Course 2 research-based unit on external possession.
2. The unit must teach Type 1 and Type 2 as distinct constructions, not one blended “external possession rule.”
3. Mark the data as Kakevandi and Aleshtari; identify individual examples borrowed from Belelli (2020) or Mohammadirad (2020a). The paper's own sample is small (12 narratives, two named consultants, plus elicitation/translation tasks), so avoid claiming exhaustive coverage.
4. Keep source transliteration and glosses intact. Do not rewrite the forms into Avasin orthography without a separately documented conversion rule and review.
5. Do not transfer these paradigms to Harsini. Compare with Belelli (2021) and the Harsini-specific Mohammadirad (2020) analysis only after matching the relevant dialect, construction type, and source examples.
6. The article's 3SG clitic `=ē/=y` should not be confused with the Type 1 verbal possessor suffixes or with the A-past subject clitic. Preserve the author's gloss distinctions (`POSS`, `A`, `O`, `R`, `NC`).

### Source and publication metadata

- Mohammadirad, Masoud. “External possession constructions in Laki.” *Linguistic Discovery* 18(1): 1–25. The author's publication record lists 2024; ResearchGate indexes the full-text upload as February 2025. Cite the journal volume/pages and author/year convention used by the journal record, and note the online indexing date only if publication timing is relevant.
- Full text: https://www.academia.edu/127720284/External_possession_constructions_in_Laki
- Full-text mirror: https://www.researchgate.net/publication/389065037_External_possession_constructions_in_Laki
- Author publication record: https://masoudmohammadirad.github.io/publications.html

### Updated source-confidence register

- **Full text reviewed:** Taghipour & Kahnemuyipour (2021), Kuhdasht; Belelli (2022), multi-variety verbal particles; Taghipour & Kahnemuyipour (2025), Laki split alignment/agreement; Mohammadirad (2024), external possession based on Kakevandi/Aleshtar narratives with selected cited examples.
- **Abstract-level only:** Taghipour (2024) dissertation. The abstract is accessible, but the University of Toronto handle remains inaccessible in this review environment. No chapter-level analysis is claimed.
- **Harsini-specific descriptive base:** Belelli (2021) grammar and corpus; Mohammadirad (2020) clitic analysis as recorded in Appendix Archive v1.6. Maintain strict dialect and construction distinctions.

No production lesson, catalog, or live mapping has been created by this source review.


## Recovery attempt and integration-point recheck — 2026-12-07

### Search for original lesson text

A new Library search was run for the original Laki Course 1 lessons 1–25, Course 2 drafts, and exact lesson/appendix references. The search returned the 2026-11-28 closeout snapshot and its duplicate Library copies, plus the 2026-12-06 continuation checkpoint/README; it did **not** surface a distinct full-text file containing the original lessons 1–25 or the missing lesson bodies. The closeout snapshot itself explicitly says lessons 1–25 were preparatory research notes requiring source audit and that lessons 1–34 must be recovered from earlier conversations/files rather than reconstructed from memory. It also says its lesson sequence is a continuity index, not a substitute for original texts. Therefore this search result is a documented retrieval limitation, not proof that no original text exists in any Library folder or conversation.

### Rechecked existing repository integration points on `main`

Files inspected read-only: `lessons/catalog.html`, `lessons/index.json`, `learning.html`, `script.js`, `COURSE-REGISTRY.md`, and `PROJECT-CONTINUITY.md`.

- South Ring already contains the Laki choice (`data-language="laki"`) in `lessons/catalog.html`. The Laki choice must be preserved; do not recreate or duplicate the South Ring or language card.
- `applyLanguageView(language)` in `lessons/catalog.html` currently sets `showCatalog` only for `central-course` and `phonetics`. Any other language, including Laki, displays the generic coming-soon panel. This is the exact current catalog-routing blocker.
- `lessons/index.json` currently defines the existing central-course lesson catalogue and its course registry; no Laki course data was found in the inspected JSON. Do not append placeholder Laki lesson entries or invented lesson counts.
- `learning.html` already has a Laki label and South Ring language-selection path. The current task is to verify the route behavior and connect it to the catalog once real lesson content and page mappings are available.
- `COURSE-REGISTRY.md` and `PROJECT-CONTINUITY.md` are currently centered on existing Kurdish/Kurmanji course registries and project continuity; no authoritative Laki two-course registry entry was found in the inspected text. A future additive Laki registry section is needed, with exact course names, dialect scope, source register, lesson IDs and approved counts only after source recovery and user confirmation.
- The current `lessons/index.json` is not a blank general-purpose registry: it includes central-course IDs, file paths, numbering rules and existing progression settings. Any Laki integration must be additive and must not alter existing mappings or numbering.

### Safety plan for eventual activation

1. Keep Laki as the existing South Ring selection.
2. Add a distinct Laki catalog data source/registry with two course IDs only after lesson inventory is evidenced.
3. Keep the two course lesson-number sequences independent; do not reuse `017.html`–`058.html` or existing central-course mappings by assumption.
4. Keep dialect metadata per lesson/source (Harsini, Kuhdasht, Kakevandi, Aleshtar, etc.) and do not collapse source forms into a universal Laki paradigm.
5. Test the selection route, catalog rendering, course filters, lesson opening, progression/unlock behavior, and language labels in a test branch only.
6. No merge to `main`, no Pages deployment, and no production-data change without final review and explicit user approval.

This update is a source-recovery and integration audit only; no production files were changed.


## Full-text review: Taghipour (2021), “Definiteness in Laki” — 2026-12-07

The full Cambridge Core article was recovered and reviewed (not merely the abstract): Sahar Taghipour, “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4), 548–575 (2021), DOI 10.1017/cnj.2021.32. Publisher full text: https://www.cambridge.org/core/journals/canadian-journal-of-linguistics-revue-canadienne-de-linguistique/article/definiteness-in-laki-its-interaction-with-demonstratives-and-number/3078DAA7002580658D038BA0AC860105

### Dialect and empirical scope

- Footnote 1 explicitly identifies the data as the Laki variety spoken in **Kuhdasht, western Lorestan**, drawing on Taghipour (2017). This is not Harsini evidence and must not be merged into the Harsini description.
- The paper treats Laki as Southern Kurdish for its classification, while explicitly noting that some classifications separate Laki from Southern Kurdish. Preserve this as the author's classification choice, not a settled universal classification.
- The paper thanks native speakers of Laki and Kermanshahi Kurdish; the Laki data scope is still explicitly Kuhdasht. Do not treat Kermanshahi comparison data as Laki evidence.

### Descriptive findings reported in the article

1. Laki nouns mark definiteness with `-a`. In modified definite noun phrases, the article reports a second phrase-final definite marker on the last modifier, alongside a DP-internal marker on the noun (pp. 548–555; examples are publisher-rendered as images in parts of the HTML).
2. The two markers have different properties: stress assignment and syllable sensitivity differ. The DP-internal marker is sensitive to the syllable count of its nominal host; the phrase-final marker is not. The phrase-final marker bears primary DP stress in anaphoric definite contexts (pp. 550–553).
3. The author argues that the DP-internal `-a` is not Ezafe. The article reports that Laki lacks Ezafe in the nominal domain in the relevant data; unlike Sorani, the linking element is not iteratively realized with each modifier (pp. 555–556).
4. The article distinguishes **anaphoric** and **deictic** definite DPs. It analyzes the demonstrative `i` ‘this’ as normally deictic, while `a` ‘that’ can express either deictic or anaphoric definiteness (pp. 562–566). A footnote records a constrained, apparently anaphoric use of `i` without the expected agreement pattern and leaves the issue for future research (p. 573 n.22); do not teach the basic generalization as exceptionless.
5. The article reports two number values, singular (unmarked) and plural (marked). In modified indefinite DPs the plural marker is on the noun; in modified anaphoric definite DPs the plural marker appears phrase-finally/on the last modifier under the author's analysis (pp. 559–562). In demonstrative DPs, number marking differs between deictic and anaphoric uses (pp. 567–569).
6. The syntactic account—D-to-N agreement, Num-to-D head movement, and feature checking—is the author's theoretical proposal, not a simple descriptive rule. A learner lesson should separate observed forms/distribution from the proposed syntactic explanation.

### Course-design decision

- This is a **full-text-reviewed primary source** and a strong candidate for a Course 2 unit on nominal definiteness, demonstratives, and number marking.
- The unit must be explicitly labelled **Kuhdasht Laki**, with separate columns for source form, gloss, translation, and Avasin orthographic adaptation (only after independent conversion review).
- The paper's examples are partly embedded as images in Cambridge HTML; before reproducing any paradigm, inspect the PDF/page images and transcribe the examples accurately. The text review alone does not certify every example form.
- Do not use the paper to assert that Harsini or every Laki variety has the same `-a` distribution, demonstrative inventory, or plural placement. Compare with Belelli (2021) Harsini and other dialect sources first.
- Recommended sequence: (a) definiteness markers and modified vs bare DPs; (b) demonstratives and deictic/anaphoric distinction; (c) plural placement and its interaction with definiteness; (d) a separate advanced note on the author's syntactic analysis. Exercises must use only transcribed source examples or clearly marked constructed examples that are independently checked with a native speaker.

### Updated source-confidence register

- **Full text reviewed:** Taghipour (2021), Kuhdasht nominal definiteness/demonstratives/number; Taghipour & Kahnemuyipour (2021), Kuhdasht clitic-cluster/agreement; Belelli (2022), mixed-variety verbal particles; Taghipour & Kahnemuyipour (2025), Laki split alignment/agreement; Mohammadirad (2024), Kakevandi/Aleshtar external possession.
- **Abstract and institutional record only:** Taghipour (2024) dissertation. University of Toronto alumni listing confirms title/year; the repository handle `https://hdl.handle.net/1807/140070` remains inaccessible in this review environment. The dissertation abstract describes an anterior-aspect-based account across five Kurdish dialects with a Laki-specific clitic-cluster analysis. The 2025 article instead foregrounds present-stem vs past-stem alignment. These formulations may be compatible or represent a development in the analysis; without the dissertation chapters, do not claim a contradiction or resolve it by inference.

No production lessons, catalogue entries, or live mappings were created by this source review.


## Primary-source full-text access and cross-dialect verification: Belelli (2021) — 2026-12-07

The complete 538-page open-access PDF of Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, was successfully opened from the University of Bamberg institutional repository and text-searched. This is a material upgrade from the earlier state where the source was bibliographically known but its full text was not yet inspected in the current review. PDF: https://extern.fis.uni-bamberg.de/files/78dfee78-f166-440d-86ca-efb2d0001faa/fisba51703.pdf ; DOI 10.20378/irb-51703. The book is CC BY 4.0 except cover, quotations and images (front matter, printed p. iii / PDF p. 4).

### Verified metadata and transcription cautions

- The book is a revised/updated version of Belelli's 2016 doctoral dissertation, based on research carried out 2013–2015 (acknowledgements, printed pp. i–ii; PDF pp. 7–8).
- The source explicitly describes Harsini as the variety spoken in Harsin; it provides phonology, morphosyntax, transcribed texts and a lexicon (contents and introduction).
- Belelli states that the chosen Harsini transcription is **provisional**, with possible inconsistencies; further research is required for a more stable transcription system (printed p. ix; PDF p. 15, lines 270–280). Therefore do not silently relabel its Roman transcription as an established orthography or convert it to Avasin spelling without a documented conversion layer.
- The seven text corpus and audio files are separately available through Bamberg's dataset repository. The repository confirms seven texts recorded in Harsin between 10 January and 27 February 2014, with PDF transcriptions and WAV recordings; the audio ZIP is 514 MB. This confirms the known seven-text scope but does not expand it into a broad representative corpus.

### Phonology: Harsini vowel inventory directly checked

- Belelli states that Harsini has **nine vowel phonemes** `/ī, ü, u, i, e, ö, o, a, ā/` (printed p. 54; PDF p. 74).
- Two additional vowel sounds qualitatively close to `/e/` and `/o/` occur as marginal phonemes in less integrated Persian loans. They are not to be added unqualified to the core nine-phoneme inventory.
- The author explicitly says that more acoustic analysis is needed; vowel length/pitch patterns and variation require further study (printed pp. 54–56; PDF pp. 74–76).
- This confirms the Harsini-specific nine-phoneme account. It does not erase the previously recorded Kuhdasht or Oxford Handbook inventory differences. Keep inventories labelled by source and variety.

### Nominal morphology: details checked against the source text

- Harsini definite suffix: stressed `-a`, with `-ka` after stems ending in /ā/; optional/omitted in some contexts and subject to stress distinctions (printed pp. 74–77; PDF pp. 94–97). Do not simplify this to an invariant suffix with no conditions.
- Harsini indefinite suffixes include `-e` and `-ī(k)` (contents and §3.1.3.2, printed pp. 77–80).
- Harsini plural: stressed `-al`, with allomorph `-l` after /ā/ and /a/; a marginal `-el` is also noted, but the author says the data are too limited to identify its distributional rules (printed pp. 80–83; PDF pp. 100–103).
- The source has a dedicated nominal Ezāfe particle `=i` (printed p. 83 onward; contents, PDF pp. 10–11 and examples such as `lak=i` on PDF p. 111). This is an important dialect comparison point: Taghipour's 2021 Kuhdasht analysis argues that the relevant DP-internal marker there is not Ezafe, whereas Belelli documents nominal Ezāfe in Harsini. These claims are variety-specific and should not be collapsed into a universal “Laki has/does not have Ezafe” rule.

### Adjective comparison: Appendix 385 confirmed and refined

- Harsini comparative is formed with stressed `-tir`; the allomorph `-tirik` reported for the Harsin region is confirmed from DoBeS corpus material (printed pp. 91–92; PDF pp. 111–112).
- Comparison standards are commonly introduced by `va` or `až` ‘from’; the comparative may occur before or after the standard. Without an explicit standard, the comparative can have intensive/attenuating value.
- Equative comparison uses the adjective in basic form with `jür` (possibly `čü`) ‘like/as’ (printed p. 92; PDF p. 112).
- Superlative is described as stressed `-tirīn`, analyzable as `-tir` + `-īn`; however, examples are explicitly scarce. The only cited occurrence in the available material is irregular/suppletive `be(h)tarīn` ‘best’, and variant `-tarīn` is noted (printed pp. 92–93; PDF p. 112).
- Therefore Appendix 385's broad source-verification status is upheld, but teaching materials must explicitly distinguish the well-supported comparative pattern from the much weaker superlative evidence. Do not invent a full superlative paradigm.

### Verbal system: high-risk claims independently rechecked

- The Harsini imperfect is described as modal prefix `ma-` + past stem + personal endings; Belelli says this construction is specific to the Laki-Kermanshahi dialect group compared with other Southern Kurdish varieties (printed p. 170; PDF pp. 190–191). This is not a universal Laki rule.
- The past subjunctive section explicitly says the available material lacks further examples and the information is provisional (printed p. 172; PDF p. 192). Do not publish a complete paradigm or categorical generalization.
- The Harsini Perfect and Pluperfect are formed periphrastically with present and past clitic copulas respectively; the main verb is generally identical to the past stem in the described Harsini material (printed pp. 173–176; PDF pp. 193–196). Any earlier learner lesson on these forms must be checked against the exact paradigms and examples before approval.
- The source contents show that Harsini has both nominal Ezāfe (§3.1.5.1) and verbal particles (§3.13.2.2); these are different grammatical phenomena and must not be conflated.

### Consequences for the two courses and existing archive

1. Course 1 phonology can now use a full primary Harsini source, but every inventory statement must identify Harsini and preserve the author's nine core phonemes plus two marginal loan phonemes distinction.
2. Course 2 can use source-checked Harsini material for definite/indefinite marking, plural allomorphy, Ezāfe, adjective comparison, and selected verbal constructions. Each lesson needs learner-level rewriting and exercises; source review does not itself make it publication-ready.
3. Cross-reference the Kuhdasht Taghipour (2021) nominal definiteness article carefully: its claim about no Ezafe in the relevant nominal domain is not evidence that Harsini lacks Ezafe. The sources document a real variety-specific difference.
4. The previously documented warnings for lessons 35–40, 73–77, and appendices 382–387 remain in force. This full-source access strengthens checking but does not recover the original Avasin lesson drafts or resolve their numbering conflicts.
5. The open corpus repository offers the seven Harsini transcriptions and associated WAVs. Only download/use recordings after selecting a specific text and documenting its metadata; do not imply that all 514 MB of audio has been downloaded or reviewed.

### Updated source-confidence register

- **Full text directly inspected in this review:** Belelli (2021) 538-page Harsini grammar; Taghipour (2021) Kuhdasht definiteness article; Taghipour & Kahnemuyipour (2021) Kuhdasht clitic/agreement paper; Belelli (2022) multi-variety verbal-particle chapter; Mohammadirad (2024) Kakevandi/Aleshtar external-possession article; Taghipour & Kahnemuyipour (2025) Laki agreement paper.
- **Abstract/metadata only:** Taghipour (2024) dissertation. The institutional handle still could not be opened; the abstract is not a substitute for reading the thesis chapters.

No production course files, lesson pages, catalog data, or main-branch files were changed by this source review.


## Corpus text selection and first source-level pilot: Nameyna — 2026-12-07

The full text of Belelli (2021), Chapter 5 and Chapter 6, was inspected through the indexed full-text copy. The Bamberg corpus landing page confirms that the associated primary dataset contains seven Harsini texts, PDF transcriptions and WAV recordings; the audio archive is 514 MB, so no claim is made that the audio ZIP has been downloaded or listened to in this pass. Dataset record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69 (DOI 10.48564/unibafd-53x0k-zxv69).

### Why Text 1: Nameyna is the best first pilot

- Chapter 5, Text 1: *Nameyna* (‘The felt-made girl’), begins on printed p.231. Chapter 6 provides the same Text 1 again with morpheme-by-morpheme interlinear glossing, beginning on printed p.343. This makes it the strongest available first text for checking transcription, segmentation, morphemes, glosses and translation against one another.
- It is a Tale of Magic / Wonder Tale. The author compares its composite plot with tale types 510B (Cinderella / Peau d’Asne) and 706 (father who wants to marry his daughter); these are folklore classifications, not linguistic categories.
- Recording date: 10 January 2014 (20 Dey 1392), in Harsin, in the private home of the narrator's female neighbour.
- Main narrator M.G. was approximately 50, native to the rural village of Parive, had lived in Harsin since early marriage, and had no elementary schooling. Secondary speaker S.S. (the neighbour) intervenes sixteen times in Harsini or Persian, asking for clarification or commenting on the story. A third speaker contributes one Persian sentence at the start.
- This metadata matters: do not flatten the whole text into an undifferentiated “Harsin city speaker” sample. Record narrator origin (Parive), residence (Harsin), speaker turns and code-switching separately. The book treats the selected corpus as Harsini, but the speaker's rural origin is explicitly stated.
- Chapter 5 uses annotation units of the form `[text number:paragraph number]`; each annotation corresponds to a segment of the audio, with a time reference at the beginning of each unit. For Text 1, speaker initials are indicated because more than one consultant intervenes. The transcription is broadly phonemic with some phonetic rendering; unresolved sound/transcription problems remain possible.
- Chapter 6 is a fully glossed sample of Text 1. Its interlinear abbreviations include BP (bound pronoun), SBJV, IND (indicative marker), DEF, ADD, COP, etc. The source explains that `=` marks enclitic boundaries and hyphens separate segmentable morphemes. Keep these conventions intact in the source layer.

### Early linguistic checks from the fully glossed text

- Opening line (printed p.343) is `dāstān badbaxtī wiž=im b-uš-im,` with the source gloss `story misfortune RFLX=BP.1SG SBJV-say.PRS-1SG`, translated by the author as “I shall tell the story of my own misfortune”. This is a useful introductory example of a bound pronoun plus subjunctive morphology, but it should not be converted into Avasin orthography without a separately reviewed conversion.
- The first narrative passage includes explicit Persian code-switching, bracketed/marked as unglossed source material. These segments must not be presented as native Laki vocabulary or silently omitted from an edited teaching transcript.
- The source uses a number of editorial uncertainty conventions: `{xxx}` for unclear material, `{? ...}` for provisional interpretation, `{# ...}` for speech errors/hesitations/fragments, and square brackets for listener-directed speech or translation clarification. Any extracted learner example must preserve or explicitly resolve those labels; never silently “repair” uncertain source data.
- The source's transcription is provisional (front matter), and the author says unresolved issues may remain. Chapter 5 further notes speech pauses, fragments and hesitations are represented to retain the style of elocution. This reinforces the need for a diplomatic source transcription alongside any edited teaching text.

### Course-design implications

1. Use Nameyna as the first corpus-based pilot for Course 1 reading/transcription methodology and selected Course 2 morphology demonstrations; do not make the entire folktale itself a basic spelling lesson.
2. Maintain a four-column evidence table for each extracted example: (a) exact source transcription, (b) morpheme segmentation/gloss, (c) author's translation, (d) proposed Avasin rendering with independent review status. Add annotation ID, audio timestamp, speaker initials, dialect/source provenance, and uncertainty flag.
3. For each teaching example, check the exact audio interval against the PDF transcription before marking it audio-verified. The current review has inspected the text and its metadata, not listened to the recording.
4. Nameyna is the strongest first candidate because it has full interlinear glossing; this does not establish that it is the most representative Harsini narrative or a representative sample of all Laki varieties.
5. Do not copy the full folktale into the Avasin site until copyright/licence scope for the separate corpus PDF and the exact reuse conditions are checked. The book's CC BY 4.0 statement excludes cover, quotations and images; the dataset is separately licensed/recorded and must be checked independently.

### Source access and limitation

- The corpus record was opened and its metadata and file inventory checked. The PDF transcription is listed as 1.4 MB and the WAV ZIP as 514.0 MB.
- The PDF download endpoint was not accessible through the current file-download runtime; therefore the full text was checked through the book's searchable/indexed full text, not by downloading the dataset PDF itself.
- No WAV was downloaded or listened to in this pass. Audio alignment remains an explicit next task, not a completed verification.
- The searchable book full text also exposes Chapter 5 narrative metadata and Chapter 6 glossed examples; cite Belelli (2021), Chapter 5 pp.227–374 and Chapter 6 pp.343–374, with exact page references for each eventual example.

No production catalog, lesson content, or main-branch file was changed.


### Small source-example matrix from Chapter 6 (not yet audio-verified)

These examples were inspected in the full-text rendering of Belelli (2021), Chapter 6, printed pp.343–355. They are retained here as source-layer evidence only; they are not yet approved Avasin learner examples.

| Text ID / source form | Source segmentation and gloss | Source translation / teaching relevance |
|---|---|---|
| [1:1] `dāstān badbaxtī wiž=im b-uš-im` | `story misfortune RFLX=BP.1SG SBJV-say.PRS-1SG` | “I shall tell the story of my own misfortune.” Candidate for a guided demonstration of bound pronoun + subjunctive morphology. |
| [1:13–14] `ya žin-īk=ö pyā-y / žinšü=an` | `PROX woman-INDF1=CONJ man-INDF1 / wife.husband=COP.PRS.3PL` | “This, a woman and a man / are wife and husband.” Candidate for nominal indefinite marking and copula, but source syntax and discourse context need review before teaching. |
| [1:15] `köwš-al=t=a` | `shoe-PL=BP.2SG=DEM` | Occurs in the clause about “these shoes of yours”; candidate to demonstrate plural suffix, bound second-person possessor and demonstrative particle as separate morphemes. Do not conflate `=a` here with the definite suffix `-a`. |
| [1:29] `nameyn-ī` | `of.felt-INDF1` | In the request to make a felt covering; useful as an attested noun + indefinite suffix example. |
| [1:38] `šöw=an=ī=a` | `night=DRCT=BP.3SG=IND` | A layered clitic sequence in a narrative clause; advanced analysis only, and the function of each segment must be retained exactly as the author glosses it. |

**Important source distinction:** the source marks enclitics with `=` and suffixes with `-`. The teaching material must preserve this contrast in its research transcription layer. The source transcription's `-a` definite marker, `=a` indicative/directional particles, and `=a` demonstrative particle are not interchangeable merely because their written forms resemble one another; each example must be parsed from its own grammatical context and source gloss.

**Audio alignment status:** the source book states that each Chapter 5 annotation unit corresponds to an audio segment and gives the beginning timestamp; Chapter 6 reuses the same Text 1 but provides interlinear glosses. Before marking any Chapter 6 example “audio-verified”, locate the matching Chapter 5 annotation ID and compare the actual WAV interval. No such audio comparison has yet been performed.


## Dataset inventory, audio segmentation and access status — 2026-12-07

The official Bamberg dataset record was opened directly and the file inventory was checked. The corpus contains a PDF transcription (1.4 MB) and a ZIP archive of seven separate WAV recordings (514.0 MB total). The preview of the ZIP exposes individual filenames and file sizes:

| Text | Title | Narrator(s) listed in book synopsis | Duration | WAV file size |
|---|---|---|---:|---:|
| 1 | Nameyna (The felt-made girl) | M.G. / S.S. | 10:00 | 105.9 MB |
| 2 | Čuwīna (The wooden girl) | F.P. | 10:11 | 107.8 MB |
| 3 | Šü kačaɫ (The bald groom) | S.S. | 4:45 | 50.4 MB |
| 4 | Mā(h) pīšānī (Moon-forehead) | S.S. | 9:30 | 100.7 MB |
| 5 | Mardi xīyāɫpardāz (The daydreamer) | M.J. | 4:26 | 47.1 MB |
| 6 | Žin līva (The crazy wife) | M.J. | 14:17 | 151.2 MB |
| 7 | Mīmī nařadö (The demonic aunt) | M.G. | 5:44 | 60.7 MB |
| | **Total** | | **58:53** | **623.8 MB nominal listed values; ZIP compressed archive is 514.0 MB** |

The nominal per-WAV sizes add to about 620 MB; the ZIP archive is 514.0 MB because it is compressed. Do not confuse the archive size with the uncompressed total.

### Audio access test

- The official record and preview page were accessible; the ZIP preview confirms that the first audio file is `laki-harsin_text-1.wav` (105.9 MB).
- The direct file-download endpoint for the full text PDF and the 514 MB audio ZIP was not accessible through the available download runtime during this pass. The preview lists the seven WAV names and sizes but does not expose a playable stream or direct per-file download.
- The old Multi-CAST resource URL is referenced by the book's institutional record, but was not accessible through the current web reader.
- Therefore **no WAV was downloaded or listened to**, and no audio-to-transcript alignment is complete. Do not label the Nameyna examples audio-verified.

### Practical pilot order

1. Keep Text 1 / Nameyna as the linguistic pilot because it is the only one with a fully glossed companion text in Chapter 6 (printed p.343 onward).
2. For the first actual listening test, Text 3 / Šü kačaɫ is the smallest WAV (50.4 MB; 4:45), making it the most efficient technical test of download, playback, and transcription workflow. It is not the first fully glossed example set, so use it only to test audio handling and basic transcription alignment, not to replace Nameyna as the morphology pilot.
3. If Text 3 download/playback works, then retrieve Text 1 and align the Chapter 5 annotation units `[1:n]` and timestamps against `laki-harsin_text-1.wav`.
4. Keep separate speaker turns, Persian code-switching, hesitations, unclear forms, and editorial uncertainty markers. Never silently normalize them into a single speaker's Laki text.

### Source citation and licence

The corpus record is a separate dataset from the book. Its own record identifies it as an open dataset and lists the PDF and WAV archive. The book record identifies CC BY 4.0 for the book. Do not assume the book's licence automatically governs every separate corpus asset; inspect the dataset's own rights/terms before republication or embedding recordings on the Avasin site.

Source record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
Audio ZIP preview: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/preview/laki-harsin_audio-files.zip?include_deleted=0
Text PDF preview: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/preview/laki-harsin_all-texts.pdf?include_deleted=0


## Repository integration audit: current Laki selection and preservation risks — 2026-12-07

The current `main` branch was re-read for the six integration files. No changes were made to them.

### Confirmed current UI state

- `lessons/catalog.html` already contains the South Ring selector `#southChoices` and the Laki button `data-language="laki"`; the user-facing selection exists and must not be recreated.
- `applyLanguageView(language)` currently sets `showCatalog` only for `central-course` and `phonetics`. A Laki selection therefore falls through to the generic `languageComing` message. This is the precise UI branch that must eventually be extended.
- The current `lessons/index.json` top-level course metadata describes the Central Kurdish phonetics/phonology course; it is not a Laki course manifest. Do not append Laki lessons into this central catalog or reuse its progression IDs.
- `COURSE-REGISTRY.md` and `PROJECT-CONTINUITY.md` contain fixed Central/Kurmanji course counts and mapping rules, but no Laki course definitions. The requested two Laki courses need a separately versioned registry section and unique course IDs, rather than silently changing the existing 58/38 course counts or mapping.
- `learning.html` is the learning portal; the actual Laki selector is in the existing catalog hub. Do not build a duplicate South Ring entry point.

### Source-text preservation risk in the existing global normalizer

`script.js` has a global visible-text normalizer which applies replacements including `/وو/g -> "و"` and `/ییی/g -> "یی"` to text nodes across the document, excluding `code`, `pre`, `kbd`, and `samp` elements. This is an intentional site-wide Avasin spelling policy for authored UI text, but it can corrupt verbatim research transcriptions if a future lesson places source forms in ordinary paragraph/list/table text. This directly conflicts with the Laki project requirement to preserve source transcriptions exactly.

Before publishing any Laki source material, the rendering layer must introduce an explicit source-preservation boundary (for example a dedicated `source-transcription` element/class that the normalizer skips, plus a separate Avasin-adaptation field). Do not globally disable or rewrite the normalizer for the whole site; that could alter existing courses. Also ensure IPA, source Latin transcription, morpheme segmentation, glosses, and Avasin-script adaptation are separately marked and styled.

### Safe integration plan (not yet implemented)

1. Recover original Laki lesson texts and resolve the documented 35–40 numbering conflict. Current Library search surfaced the 2026-11-28 closeout snapshot and 2026-12-06 continuation README, but not the missing verbatim lessons 1–34 or full original lesson sequence. The snapshot explicitly says those originals are not contained in it. Do not reconstruct them from the index.
2. Define two isolated course IDs and two course manifests for Laki; preserve the South Ring selector and route its existing `data-language="laki"` value to a new Laki catalog view only after the actual lesson inventory is approved.
3. Keep Laki lesson pages in a dedicated path/namespace, with independent progression keys and access checks. Do not reuse Central Kurdish `lessons/index.json` entries or existing `course-current` IDs.
4. Add a source-text wrapper/escape contract before adding corpus examples, so the global normalizer cannot mutate source transcription.
5. Test the selection, catalog, student access, progression, search/filter, mobile layout, and source-text exactness on the feature branch only. No production deploy or merge without explicit approval.

### Current decision

**No production UI changes yet.** The blocker is not the South Ring selector (it exists); the blockers are the missing original lesson texts, the unresolved lesson numbering, the lack of approved Laki course manifests, and the need for a source-transcription preservation boundary. This audit is grounded in the current `main` file contents and Library search; it does not claim the files do not exist anywhere outside the searched Library results.


## Archive recovery pass 2: Library folder and ZIP inventory — 2026-12-08

A second recovery pass inspected the actual Library folder tree and the raw bytes of the latest archive ZIP, rather than relying only on ranked search snippets.

### Folder inventory

- `/Avasin Laki Research Archive/` contains only `Avasin_Laki_Research_Archive_v1.3.docx`.
- `/Avasin/` contains the Laki Research and Laki Research Archive folders, with the Phonology Addendum v0.2, Research Appendix v0.1 and Research Log v0.3; no numbered original lesson sequence is present in that folder tree.
- `/Avasin Standard/Laki Research/` contains the v1.4–v1.6 appendix archives, the 2026-12-06 continuation checkpoint, the 2026-11-28 closeout files and their ZIPs. Its nested checkpoint/closeout folders contain the same checkpoint and archive package files; no individual numbered lesson files were listed.
- This is a bounded inventory of the inspected folders, not a claim that no lesson drafts exist elsewhere in all Library folders or earlier conversations.

### Latest ZIP manifest inspection

The raw `Avasin_Laki_Project_Archive_Update_2026-12-06.zip` was materialized and its ZIP directory was read successfully. It contains exactly 12 entries:

1. `Avasin_Laki_Project_Closeout_Audit_v2_2026-12-04.docx`
2. `Avasin_Laki_Project_Closeout_Snapshot_2026-11-28.docx`
3. `README_Avasin_Laki_Closeout_v2.txt`
4. `Avasin_Laki_Research_Archive_v1.3.docx`
5. `Avasin_Laki_Research_Archive_v1.0.docx`
6. `Avasin_Laki_Research_Appendix_v0.1.docx`
7. `Avasin_Laki_Research_Appendix_v1.2.docx`
8. `Avasin_Laki_Phonology_Addendum_v0.2.docx`
9. `Avasin_Laki_Research_Log_v0.3.docx`
10. `Avasin_Laki_Appendices_382-387_Archive_v1.6.docx`
11. `Avasin_Laki_Continuation_Checkpoint_2026-12-06.docx`
12. `README_Avasin_Laki_Update_2026-12-06.txt`

No original Course 1 lesson 1–34 text files or complete numbered lesson documents are included in this ZIP. This confirms the ZIP's manifest only; it is not a full integrity test of every embedded document's content.

### Important recovered Lesson 1 planning note

`Avasin_Laki_Research_Log_v0.3.docx` is now read in full. It includes a **plan**, not a finished learner lesson, titled “وانەی یەکەم: زمان، شێوەزار و شێوازی توێژینەوە” (language, dialect, and research method). Its proposed sections are:

- Define language/dialect concepts using an explicitly identified general-linguistics source.
- Introduce Harsini and locate Harsin using Belelli (2021), Part I.
- Contrast Harsin and Kuhdasht data using separate locality-specific sources.
- Explain corpus, transcription and sound files.
- Have learners identify a source example and record its locality, page/file and data type.

The same file explicitly says full PDF reading, audio/transcript alignment, and full reading of Moradi (2015) and Taghipour (2017) were not yet done in that research pass. The plan therefore cannot be treated as an approved finished lesson, nor as proof of the original Lesson 1 text. It also signals a curriculum decision to resolve: whether this research-method orientation is an introductory unit before orthography/phonology, or a separate orientation appendix. Do not silently substitute it for the user's agreed course scope.

### Recovery decision

- The latest ZIP is a continuity/research package, not a verbatim lesson archive.
- The original Course 1 lesson sequence 1–34 remains unrecovered from the inspected Library folders and package.
- The Research Log v0.3 Lesson 1 outline is preserved as a provisional planning note only.
- No lesson has been reconstructed or renumbered, and no catalog or production code has been changed.


## 2026-12-07 — Recovery check: lesson 17–40 repository snapshot is not the Laki course

A Library search surfaced `Pasted text(3).txt`, a PowerShell audit transcript containing a `lessons/index.json` catalog with course id `phonetics-phonology-kurdik`, title `فۆنێتیک و فۆنۆلۆجی کوردیک`, author `سابیر ژاکاو`, and language `ckb`. Its listed lessons 17–40 belong to the general Kurdish phonetics/phonology course, not to the two planned Laki courses. This is a useful recovery lead for resolving a numbering collision, but it must not be imported into the Laki catalog.

Repository main was read directly for:
- `lessons/section-07/lesson-017.md` (writing systems; explicitly discusses Kurdish writing, not Laki-specific orthography)
- `lessons/section-07/lesson-032.md` (syllable structure)
- `lessons/section-10/lesson-034.md` (historical phonetics/phonology)
- `lessons/section-10/lesson-035.md` (vowels)

These files confirm that lesson numbers 34–40 are already used by the general Kurdish phonetics/phonology curriculum. They are not evidence of recovered Laki lessons 34–40. Preserve the existing repository curriculum and its numbering; do not overwrite, rename, or repurpose these paths for Laki. The earlier Course 2 sequence 35–40 in the Laki continuity notes is a separate numbering record and remains unresolved until original Laki chat/file evidence is recovered.

No production files or course content were changed. This is an audit-only clarification.


## 2026-12-07 — Full continuation checkpoint recovered; numbering conflict clarified, not resolved

The Library file `Avasin_Laki_Continuation_Checkpoint_2026-12-06.docx` was retrieved and read in full (4 pages; Library ref `turn10file0`). This provides the clearest available record of the current lesson sequence 20–40 and explicit confidence/status notes.

### Checkpoint lesson map
- 20: Harsini adverbs (manner, time, place, quantity), Belelli 2021 §3.9, pp.126–128; examples require checking.
- 21: discourse particles, especially `=īš`; source evidence needed.
- 22: adpositions/prepositions and constructions, §3.11, pp.131–142; examples/translations need checking.
- 23: conjunctions/coordination particles (`=ö`, `=īš`, `ham...ham`, `či...či`, `na...na`, `yā`); recorded as drafted.
- 24: verbal system and present/past stems, §3.13 and §3.13.1; marked forms and irregular stems need checking.
- 25: complex verbs, nominal component + light verb, §3.13.2.1; examples need checking.
- 26: verbs with verbal particles, §3.13.2.2; meanings and positions need checking.
- 27: modal prefixes `-ma` and `-bi`; recorded as drafted.
- 28: negative prefixes `-ni` and `-na`; recorded as drafted.
- 29: present and past person endings, §3.13.5, pp.159–161; compare source tables.
- 30: Present Indicative, §3.13.6.1, pp.162–165; present in earlier record, omitted from current sequence before 32–33.
- 31: Present Subjunctive, §3.13.6.2, pp.165–166; earlier record, not directly represented in current sequence.
- 32: Imperative and Prohibitive, §3.13.6.3, pp.167–169; tables require detailed checking.
- 33: Preterite, §3.13.7.1, pp.169–170; do not reuse old table without source check.
- 34: Imperfect, §3.13.7.2, pp.170–172; analysis of `-ā-` in one example unclear.
- 35: Past Subjunctive, §3.13.7.3, p.172 onward; source corpus evidence absent; source attribution includes Fattah (2000); table needs detailed review.
- 36: Present Perfect, §3.13.8.1, pp.173–175; auxiliary table and analysis must be checked against primary source.
- 37: Pluperfect, §3.13.8.2, pp.175–176; high risk of form error; not approved.
- 38: Infinitive and Past Participle, §3.13.9, pp.176–177; suffixes/examples need checking.
- 39: verbal-system summary, §3.13.10, p.178; summary, not new evidence table.
- 40: Coordination, §3.14.1, pp.195–196; examples and section references need checking.

### Explicit numbering conflict
The 2026-11-28 closeout snapshot maps 35–40 to complement clauses, adverbial clauses, conditionals, word formation, conversion and compounds. The 2026-12-06 checkpoint maps 35–40 to the verbal sequence above. The checkpoint explicitly says these records conflict, neither should be deleted automatically, and lesson 41 must not be authored until the numbering is reconciled. It also notes lessons 73–77 from an earlier record contain verbal paradigms, strengthening the possibility that the recent 35–40 are progress labels rather than a final canonical course order. This does not resolve the conflict; it records the exact competing evidence.

### Additional safeguards
- Checkpoint says lessons 24–39 need line-by-line checking against Belelli 2021, especially Present Perfect and Pluperfect.
- The 2026-11-28 snapshot says lessons 1–25 were preparatory research notes, not approved learner-facing lessons; lesson 26–34 and other earlier material must still be recovered/audited.
- The checkpoint's progress table is a continuity record, not the full lesson texts. No new lesson content has been reconstructed from it.
- Preserve source transcriptions; separate gloss, translation, analysis, variety, page/example and confidence. Keep Sorani research scaffolding separate from actual Laki learner prose.

No production files were changed; audit-only addition.


## 2026-12-07 — Primary-source verification: Harsini verbal sequence, pp.172–177

Primary source: Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, §§3.13.7.3–3.13.9.2, printed pp.172–177. Full-text search results from the University of Naples repository PDF were inspected. These are source findings for Harsini only; they do not establish universal Laki paradigms.

### Lesson 35 candidate — Past Subjunctive (§3.13.7.3, p.172–173)
- Belelli reports Fattah (2000:389) for the form: modal prefix `bi-` + Past stem + infix `-ā-` + personal endings.
- The displayed paradigm includes five verbs (sit, do, give, come, have) and six persons. Complex verbs may optionally omit the modal prefix. Negation uses `na-`, replacing `bi-` when present; morphophonological changes occur before stems beginning /b, d, h, w, y/.
- Function: past-time counterfactual, mainly in the protasis of conditional sentences expressing past irreality; not for orders, suggestions or prayers.
- Crucial limitation: Belelli explicitly says the available material lacks further examples and the information must be treated as provisional. Example (348) is cited from Fattah 2000:763, not from the Harsini corpus. Therefore this is a source-reported analysis, not a robustly corpus-confirmed Harsini paradigm. Keep the attribution and limitation visible in any lesson; do not present as fully verified corpus pattern.

### Lesson 36 candidate — Present Perfect (§3.13.8.1, pp.173–175)
- Harsini forms the Perfect periphrastically from Past stem + personal endings + 3SG present clitic copula. This is explicitly different from a simplistic participle + copula account: Belelli says the main verb is generally identical to the Past stem in Harsini, although historically derived from a resultative participle.
- The source provides a five-verb paradigm (sit, do, give, come, have). In 3SG, /ī/ appears between a consonant-final Past stem and the present clitic copula; Belelli says the nature of this vowel is debatable and leaves it unanalyzed. Final /s/ of the 3SG clitic copula surfaces only with further suffixation.
- Example (349): `dī-m=as=e`, glossed `see.PST-1SG=COP.PRS.3SG=BP.3SG`, ‘I have seen her’.
- Semantics: commonly past events with present consequences; in Harsini this form is normally preferred over the Preterite for past events generally, especially when temporal reference is underspecified.
- Pedagogical restriction: reproduce the complete paradigm only after direct image/PDF table verification. Preserve the source's `=a`, `=as`, `=e` distinctions and do not conflate clitic copula with Avasin spelling conventions.

### Lesson 37 candidate — Pluperfect (§3.13.8.2, pp.175–176)
- Formation: Past stem + conjugated Past clitic copula.
- Source provides a five-verb paradigm (sit, do, give, come, have). Example (351), `kat=ün`, glossed `fall.PST=COP.PST.3PL`, ‘they had fallen’ (Fattah 2000:379); example (352) is from the Harsini corpus at [laki_conv_1, 31:19–31:21].
- Core function: event preceding the moment in the past expressed by a Preterite reference point.
- Important overlap: some Harsini Pluperfect forms appear to translate as Past Subjunctives, especially in possible conditional protases or other contexts requiring the Subjunctive with past-time reference (example 353, corpus [6:166]). This interaction must be taught as an analytical note, not flattened into a single tense-equivalence rule.
- Table needs careful transcription verification before publication.

### Lesson 38 candidate — Infinitive and Past Participle (§3.13.9, pp.176–177)
- Harsini has two non-finite nominal forms based on the Past stem: Infinitive and Past Participle.
- Infinitive: Past stem + `-(i)n`; the vowel is realized only after consonant-final stems. It behaves as a verbal noun, can take nominal suffixes and possessive bound pronouns, and can function as subject, direct object or indirect object, with complements. Example (354): `āyl āwird-in za(h)mat=a`, gloss `child bring.PST-INF effort=COP.PRS.3SG`, ‘Delivering a child is hard work’ (Fattah 2000:513). Belelli notes infinitives seem to occur as main verbs in purpose adverbial clauses.
- Past Participle: Fattah (2000:385ff.) reports suffixes `-ī/-e` after consonant-final stems, `-ā` after stems ending /y/, and zero after vowel-final stems (formally identical to the bare Past stem). Normally adjectival, sometimes nominal; frequency in the available Harsini material is low. Example (355) is one of few occurrences and has a Present Gerund-like epithet function.
- Keep the participle rule explicitly attributed to Fattah as reported by Belelli; don't imply Belelli's own corpus independently establishes a productive full paradigm.

### Status and editorial decisions
- These source pages substantially improve the evidence for the 35–38 verbal-topic sequence, but do not recover the original Avasin learner-facing lesson texts.
- Lesson 35 remains provisional and secondary-source-dependent; Lesson 36 and 37 have direct source descriptions and paradigms but need accurate table transcription; Lesson 38 has a direct source description, while the Past Participle suffix account is explicitly attributed to Fattah and low-frequency in corpus.
- All evidence is Harsini. Do not generalize to all Laki or transfer Kakavandi/Kuhdasht forms.
- The numbering conflict with the 2026-11-28 snapshot remains unresolved; these source sections confirm topic content, not canonical course numbering.

Web sources inspected:
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=193 (Past Subjunctive and Perfect)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=195 (Perfect continuation and usage)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=196 (Pluperfect and Infinitive)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=198 (Past Participle)


## 2026-12-07 — Primary-source audit of checkpoint lessons 24–34 (Belelli 2021, §§3.13–3.13.7)

Primary source: Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, printed pp.144–172. Full-text indexed passages from the University of Naples repository and the author's accessible book record were reviewed. These findings concern Harsini specifically, not all Laki dialects. This verifies topic/evidence status, not recovery of the original Avasin learner-facing lesson texts.

### Lesson 24 — Verbal system and present/past stems (§§3.13–3.13.1, pp.144–149)
- The system is based on a binary opposition between Present and Past stems. Present stem forms Present Indicative, Present Subjunctive and Imperative/Prohibitive; Past stem forms Preterite, Imperfect, Past Subjunctive, Perfect and Pluperfect; Infinitive and Past Participle are also based on Past stem.
- Past stem can be inferred from the Infinitive; Present stem is not generally predictable from either Past stem or Infinitive. Some initial consonants undergo morphophonological changes after modal/negative prefixes: /b,d/ lenition/coalescence, /v/ -> /w/, /h/ deletion.
- Only few Past stems occur in the corpus; unattested forms inferred from comparison or secondary literature are explicitly marked provisional with an asterisk. Any lesson must distinguish attested from reconstructed forms.
- Status: strong source framework; individual paradigms still need transcription and attestation labels.

### Lesson 25 — Complex verbs with nominal components (§3.13.2.1, pp.152–155)
- The source distinguishes complex verbs with nominal components from simple verbs. The verbal component carries inflection; nominal element contributes lexical meaning. The modal prefix on the verbal component may be facultative/omitted in some constructions, as also seen in Present Subjunctive and imperative examples.
- Do not turn the source's examples into a productive universal template without checking each construction; separate nominal component, verbal component, inflection and source gloss.
- Status: source section identified; lesson's original examples and full inventory still need line-by-line transcription.

### Lesson 26 — Verbs with verbal particles (§3.13.2.2, pp.155–157)
- Verbal particles form a separate subsection from nominal-component complex verbs. Particle placement and meaning are construction-specific. The broader literature documents at least four Laki verbal particles, but the Belelli Harsini grammar must be treated separately from mixed Kākāvandi and other dialect data (see prior audit on Belelli 2022).
- Status: source section identified; do not merge Belelli Harsini examples with the mixed-dialect inventory of Belelli 2022 or call that inventory exhaustive.

### Lesson 27 — Modal prefixes (§3.13.3, pp.157–159)
- Belelli distinguishes modal prefix `ma-` for Indicative and Imperfective, and `bi-` (realized `b-` before vowels/semivowels) for Subjunctive and Imperative. `bi-` is frequently omitted with complex verbs and is incompatible with `dāštin` ‘to have’ in the regular Present Subjunctive pattern.
- Prefixes trigger stem-initial morphophonological changes for /b,d,h,w,y/. The source notes these forms and changes should not be confused with underlying unattested stems.
- Status: clear descriptive source, but preserve allomorphy and restrictions; no simplified “one prefix per tense” rule.

### Lesson 28 — Negative prefixes (§3.13.4, p.159)
- `ni-` combines with `ma-` to negate Present Indicative and Imperfect: e.g. `ni-ma-ka-m` ‘I don't do’, `ni-ma-kird-im` ‘I wasn't doing/I didn't do’.
- `na-` (allomorph `n-` before vowels/semivowels) negates other tenses and moods, excluding `bi-`. Prefixes can trigger stem-initial changes. No occurrence of `ma-` as a Prohibitive marker was found in the available Harsini corpus; Belelli says absence cannot be decisively excluded.
- Status: directly described; avoid presenting `ma-` as a confirmed Harsini Prohibitive marker.

### Lesson 29 — Personal endings (§3.13.5, pp.159–161)
- Present Indicative and Present Subjunctive endings (Table 12) differ slightly after vowel-final vs consonant-final stems; 2SG/3SG final /t/ realization depends on following clitic context. Imperative/Prohibitive has only 2SG and 2PL (Table 13), with a 2PL variant `-an`.
- Crucial dialectological warning: Belelli describes Harsini as having straightforward neutral alignment throughout its verbal system and explicitly says it lacks tense/transitivity split in the variety described. Do NOT import Kuhdasht Laki split-ergative paradigms from Taghipour into Harsini. This is a key distinction between Harsini and other Laki varieties.
- Status: source tables are clear but must be transcribed accurately, with conditioning environments and Harsini scope.

### Lesson 30 — Present Indicative (§3.13.6.1, pp.162–165)
- Built on Present stem with Indicative modal prefix `ma-` and personal endings; the chapter describes Present/Future uses and stem-conditioned morphophonology. Keep the marker and stem changes separate from the endings.
- Status: source-backed; original lesson table requires direct transcription and examples should retain their source references.

### Lesson 31 — Present Subjunctive (§3.13.6.2, pp.165–167)
- Built with `bi-` + Present stem + personal endings; `na-` replaces `bi-` in negative forms. The verb `dāštin` ‘to have’ is irregular: Past stem + Past clitic copula; this form is indistinguishable from Pluperfect.
- Subjunctive is mainly used in dependent clauses expressing eventuality, potentiality, necessity, obligation, volition or doubt. The source also gives examples with the regular pattern.
- Status: source-backed; retain irregularity and distinguish the exceptional ‘have’ paradigm.

### Lesson 32 — Imperative and Prohibitive (§3.13.6.3, pp.167–169)
- Only 2SG and 2PL forms are described. Imperative: `bi-` + Present stem + imperative endings (2SG zero, 2PL `-in/-an`); Prohibitive: `na-` replaces `bi-`. Prefix may be omitted with some complex verbs.
- Status: source-backed; do not add 1st/3rd person imperative paradigms unsupported by this section.

### Lesson 33 — Preterite (§3.13.7.1, pp.169–170)
- Built on Past stem with personal endings (Table 14). Preserve distinction between Present and Past ending sets and the stem-initial effects of prefixes. Table must be transcribed directly; do not reuse earlier unsourced lesson tables.
- Status: source-backed section and paradigm; detailed transcription still required.

### Lesson 34 — Imperfect (§3.13.7.2, pp.170–172)
- Built from `ma-` + Past stem + infix `-ā-` + personal endings. The source has a clear example `ma-rasy-ā-m` ‘I was arriving/reaching’ (Fattah 2000:378).
- One Harsini corpus example `ma-wāry-ā-ø` ‘it was hailing’ is explicitly uncertain: /ā/ might be Imperfect infix, postverbal particle `=ā`, or part of the stem; source also notes an alternative exclamatory/repetitive analysis. Do not present this example as unambiguous proof of the infix.
- Imperfect expresses prolonged, continuous or habitual past events, roughly comparable to English Past Progressive. Belelli notes the Harsini corpus has few occurrences.
- Status: source-backed construction with low corpus frequency and one explicitly ambiguous example.

### Critical dialect and curriculum decisions
1. Belelli's Harsini is described as neutral alignment without tense/transitivity split; Taghipour's Kuhdasht Laki work on split ergativity belongs to a different variety and must not be used to fill Harsini tables.
2. The checkpoint lessons 24–34 are a sensible sequence of topics, but the original Avasin learner-facing texts are not recovered by this audit. Treat as evidence-backed topic records only.
3. Lesson 25/26 examples, Lesson 29/33 tables, and Lesson 30 full paradigm still require exact transcription and review before teaching publication.
4. Lessons 35–38 reviewed in the preceding section remain separately qualified; no numbering conflict is resolved by source verification.

Web sources inspected:
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=165 (verb system, stems, Present Subjunctive, Imperfect, Past Subjunctive)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=166 (verbal stems and unpredictable forms)
- https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon (indexed sections on prefixes, endings, and verbal constructions)
- https://unora.unior.it/handle/11574/204065 (publisher/institutional record and scope of Harsini monograph)


## 2026-12-07 — Exact table transcription checkpoint: Harsini personal endings and Preterite (Tables 12–14)

Primary-source search-indexed text was inspected against Belelli (2021), printed pp.160–161 and 169–170. This is a working transcription of the published tables, not yet a visual glyph-by-glyph proof against the PDF page image. Retain the source's consonant/vowel conditioning and variant brackets.

### Table 12 — Present tense endings (Present Indicative and Subjunctive), p.160

| Person | Singular | Plural |
|---|---|---|
| 1 | `-im [-m]` | `-īm(in) [-ym(in)]` |
| 2 | `-ī(t) [-y(t)]` | `-ītin [-ytin]` |
| 3 | `-e(t)/-ī(t) [-y(t)]` | `-in [-n]` |

- Bracketed suffixes are variants after vowel-final stems; the source says 3SG bracketed form is restricted to stems ending /ā/.
- With stems ending /a/, the 3SG ending `-e(t)/-ī(t)` replaces the final stem vowel.
- Final /t/ in 2SG and 3SG endings is normally realized when followed by a clitic, often absent word-finally. Preserve the source's conditional description; do not reduce these to free variants.

### Table 13 — Imperative/Prohibitive endings, p.161

| Person | Singular | Plural |
|---|---|---|
| 2 | `-ø` | `-in/-an [-n]` |

- The source explicitly says the variant `-an` is attested for 2PL. With stems ending /ā/ or /a/, the bracketed variant `-n` is used.
- No 1st- or 3rd-person Imperative/Prohibitive endings are listed in this table.

### Table 14 — Past tense endings, p.161

| Person | Singular | Plural |
|---|---|---|
| 1 | `-im [-m]` | `-īm(in) [-ym(in), -min]` |
| 2 | `-ī(t) [-y(t), -t]` | `-ītin [-ytin, -tin]` |
| 3 | `-ø` | `-in [-n]` |

- In the Past, 3SG suffix is zero. These endings cross-reference the Subject of an intransitive verb or Agent of a transitive verb without distinction in Harsini.
- Bracketed forms occur after vowel-final stems; do not mix the Past table with the Present table even where forms look similar.

### Preterite paradigm, §3.13.7.1, p.169

The source's five-verb sample paradigm is reproduced here as a verification aid:

| Person | sit (PST `nīšt-`) | do (PST `kird-`) | give (PST `dā- > yā-`) | come (PST `(h)āt-`) | have (PST `dāšt- > yāšt-`) |
|---|---|---|---|---|---|
| 1SG | `ništim` | `kirdim` | `dām` | `hātim` | `dāštim` |
| 2SG | `nīštī(t)` | `kirdī(t)` | `dāy(t)` | `hātī(t)` | `dāštī(t)` |
| 3SG | `nīšt` | `kird` | `dā` | `hāt` | `dāšt` |
| 1PL | `nīštīm(in)` | `kirdīm(in)` | `dāym(in)` | `hātīm(in)` | `dāštīm(in)` |
| 2PL | `nīštītin` | `kirdītin` | `dāytin` | `hātītin` | `dāštītin` |
| 3PL | `nīštin` | `kirdin` | `dān` | `hātin` | `dāštin` |

- The Preterite is Past stem + Table 14 endings; negative form uses `na-`, e.g. `na-zānis-im` ‘I did not know’ [4:158].
- Semantically, it reports completed events; in Harsini, the Present Perfect is generally preferred for past events, especially when the time is unspecified. The Preterite can also be used for events completed at speech time and occasionally for imminent future completion.

### Imperfect table — caution, pp.170–171

- The displayed paradigm uses `ma-` + Past stem + Table 14 endings, with five sample verbs. For ‘give’ and ‘have’, forms include `meyām` and `meyāštim` etc.; the source footnote says Fattah's account of double affixation for Past stems ending /ī/ and /y/ is provisional.
- Do not silently normalize forms like `meyām` to an invented regular `ma-yā-` sequence; transcribe the published forms and annotate the source's provisional analysis.

### Editorial status
- Exact endings and Preterite paradigm now captured as a source-based working transcription. Before a learner-facing table is approved, compare the PDF page images for macrons, parentheses, slash-separated variants and allomorph conditions.
- These are Harsini forms and cannot be substituted into Kuhdasht, Kākāvandi or other Laki varieties without separate evidence.

Web evidence:
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=180 (negative prefixes and personal endings; table context)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=182 (Table 13 and Table 14; imperative/past endings)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=190 (Preterite paradigm and negative example)
- https://unora.unior.it/handle/11574/204065 (official open-access record; Harsini scope)


## 2026-12-07 — Paradigm transcription: Present Indicative and Present Subjunctive (lessons 30–31)

Working transcription of Belelli (2021), §3.13.6.1–3.13.6.2, printed pp.162–166. Source text indexed at the publisher repository/accessible full text. Preserve long vowels, parentheses and stem labels; compare page images before final learner publication.

### Present Indicative, §3.13.6.1, p.163
Formation: `(=a) ma-` + Present stem + Table 12 endings. The source gives the following paradigm:

| Person | sit (PRS `nīš-`) | do (PRS `ka-`) | give (PRS `de- > e-`) | come (PRS `ā(y)-`) | have (PRS `dir-`) |
|---|---|---|---|---|---|
| 1SG | `manīšim` | `makam` | `mem` | `mām` | `dirim` |
| 2SG | `manīšī(t)` | `makey(t)` | `mey(t)` | `māy(t)` | `dirī(t)` |
| 3SG | `manīše(t)/manīšī(t)` | `make(t)` | `me(t)` | `māy(t)` | `dirī(t)` |
| 1PL | `manīšīm(in)` | `makeym(in)` | `meymin` | `māym(in)` | `dirīm(in)` |
| 2PL | `manīšītin` | `makeytin` | `meytin` | `māytin` | `dirītin` |
| 3PL | `manīšin` | `makan` | `men` | `mān` | `dirin` |

- The modal prefix does not apply to the Present Indicative of `dāštin` ‘to have’; its Present stem is irregular `dir-` (historically > `*yir-`), with negative forms `nerim, nerī(t), nerī(t), nerīm(in), nerītin, nerin` formed with `na-` rather than the regular `ni-ma-` pattern.
- The verb ‘to go’ is irregular in 3SG: `maču`; other persons follow the listed pattern `mačim, mačī(t), mačīm(in), mačītin, mačin`.
- Complex verbs: verbal component conjugates regularly; `=a` normally attaches to nominal component, except when it ends in /a/ or /ā/; optional after other vowel-final nominal components. Postverbs normally follow personal endings.
- Main uses: ongoing/habitual events, events occurring at speech time, and generic truths.

### Present Subjunctive, §3.13.6.2, pp.165–166
Formation: `bi-` + Present stem + Table 12 endings. Source paradigm:

| Person | sit (PRS `nīš-`) | do (PRS `ka-`) | give (PRS `de- > e-`) | come (PRS `ā(y)-`) |
|---|---|---|---|---|
| 1SG | `binīšim` | `bikam` | `bem` | `bām` |
| 2SG | `binīšī(t)` | `bikey(t)` | `bey(t)` | `bāy(t)` |
| 3SG | `binīše(t)/binīšī(t)` | `bike(t)` | `be(t)` | `bāy(t)` |
| 1PL | `binīšīm(in)` | `bikeym(in)` | `beym(in)` | `bāym(in)` |
| 2PL | `binīšītin` | `bikeytin` | `beytin` | `bāytin` |
| 3PL | `binīšin` | `bikan` | `ben` | `bān` |

- Negative Subjunctive uses `na-` in place of `bi-`, e.g. `na-řas-e` ‘would not reach’ [1:132].
- In complex verbs with nominal components, `bi-` on the verbal component is optional and often omitted.
- The Subjunctive of ‘to have’ is irregular and uses Past stem + Past clitic copula; source notes this is indistinguishable from Pluperfect. Preserve this cross-reference; do not make a regular Present-stem paradigm for ‘have’.
- Functional domain: dependent clauses of eventuality, potentiality, necessity, obligation, volition and doubt.

### Pedagogical quality gate
- Do not use the tables as an unlabelled “Laki universal” paradigm. These are Harsini forms.
- Keep source transcription separate from Avasin orthographic adaptation. Do not transliterate long vowels or suffix boundaries into a new orthography until conversion rules have been reviewed.
- Paradigms are now available as source-based working transcriptions; visual verification against original PDF table images remains outstanding.

Web evidence:
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=184 (Present Indicative)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=187 (Present Subjunctive)
- https://unora.unior.it/handle/11574/204065 (official Harsini book record)


## 2026-12-07 — Primary-source audit of checkpoint lessons 20–23 (Belelli 2021, §§3.9–3.12)

Primary source: Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, printed pp.126–143. Full text reviewed from the accessible book copy and institutional record. These descriptions and examples are Harsini-specific and corpus-bound. This audit confirms source evidence and lesson boundaries; it does not recover the original Avasin learner-facing lesson texts.

### Lesson 20 — Adverbs (§3.9, pp.126–128)
- The category is deliberately broad and permeable: adjectives and nouns used adverbially, plus many adverbial expressions; it overlaps formally with prepositions. Adverbs function at clause/discourse level, and some modify adjectives/adverbs. Adjectives can be used adverbially when their quality applies to processes.
- Manner: common adjective-adverbs include `qašaŋ` ‘properly/well’, `xās` ‘well/properly’, `řās` ‘right’, `zü` ‘quickly’; demonstrative forms `ījürī/ejürī` ‘this way’ and `ajürī` ‘that way’; reduplicated forms `zīzī`, `töntön`, `yaka yak` can convey intensity/distribution. `va/=a xwiš(h)āɫī` ‘happily’ is an adverbial construction.
- Time: forms include `zü` ‘early’, `dīr` ‘late’, `īmšöw` ‘tonight’, `iska` ‘now’, borrowed `alʔān`, `hālā`, `avaɫ`, `āxir`, `baʕd`, `baʕdan`, and expressions `dögila/duwāra` ‘again’, `so/sob(h)` and `šöso` ‘next day/morning/tomorrow’. The form `har` has several grammatical/pragmatic functions and must not be assigned one fixed gloss.
- Place: `ařyā/ařya` ‘back’, `ařer` ‘(to) here’, `era` ‘here’, `vera` ‘(to/from) here’, `wira` ‘there’, and phrases such as `va/=a sar` ‘up’, `va/=a nām` ‘inside’, `va/=a xwor` ‘down’. Several place adverbs also function as secondary prepositions or complex predicate elements.
- Quantity/degree: `eqira` ‘this much’, `aqira` ‘that much’, `har čī` ‘however much’, `qirī` and `ye zaře` ‘a bit’, `fira` ‘much’, `lāaqaɫ` ‘at least’, `faqat` ‘only’. Some are Arabic loans.
- Editorial caution: the examples are documented in Harsini texts; distinguish native forms, borrowed forms, reduplication, and phrase constructions. Avoid treating the list as exhaustive or all examples as native Laki roots.

### Lesson 21 — Discourse particles and additive clitic (§3.10–3.10.1, pp.129–130)
- Belelli defines discourse particles as a heterogeneous class containing nouns, adjectives, adverbs, interjections, clitics and complex expressions. Many are Arabic/Persian loans. Their meaning is highly context-dependent and often pragmatically rather than lexically defined.
- Corpus examples include `āfarīn` ‘well done’, `anü` ‘then/but’, `dī` ‘so/then/well/anymore/thus/indeed’, `har` ‘just/only/exactly’, `řāsī` ‘by the way/truth be told’, `guyā` ‘apparently’, `yaʕnī` ‘that is to say’, `mas(aɫ)an` ‘for example’, `xu` ‘well/fine’, affirmative forms `a, ārī, āre, baɫe`, negative `na` and `xeyr`, interjections `āf, uf, hī, hu, ā, āy, ey, ay`, and expressions invoking God. Treat meanings as contextual glosses, not exact one-to-one dictionary equivalents.
- Additive clitic `=īš` (rarer `=īž`) can mean ‘and, also, even, as for, indeed’; attaches to nouns, adjectives, adverbs, pronouns and verbs. Allomorphs are conditioned by the preceding sound: after /a/ usually `=yš/=yž`; after /ö, ī, y/ normally `=š/=ž`; after /w/ either series; after /e/ variants occur; after consonants the consonant may drop, yielding `=ī`.
- It may mark topic shift or additive focus; can combine with Persian `(h)am`; forms such as `yöwš/öwš` are tentatively analyzed as pronoun + additive clitic. Preserve the author's tentative status.
- Status: source-rich but pragmatic meanings require contextual teaching; do not make a memorization list with rigid equivalences.

### Lesson 22 — Adpositions (§3.11, pp.131–142)
- Harsini has primary prepositions, secondary prepositions and a small set of circumpositions. Many prepositions are polysemous and overlap with adverbs.
- Primary `va` has a wide range (‘from, to, at, in, with, by, made of’), expressing location, source, direction, goal/recipient, manner, means, instrument and material. It is often cliticized as `=a`, which Belelli glosses `=DRCT`; it normally attaches to the preceding verb but can attach to non-verbal elements. Do not equate every `=a` with the demonstrative `=a` or the nominal definiteness suffix `-a`: context and position matter.
- Other primary prepositions: `až` ‘from’ (sometimes phonologically reduced), `ařā` ‘to/for’, `čü` ‘as/like’ (only one dubious occurrence), `bī` ‘without’ (context unclear), `az` (one possible occasional variant of `až`), `bi` ‘to/by’ and `bā` ‘with’ (probably Persian-influenced/borrowed), and `dar` ‘in’ (one occurrence). Do not teach rare single-attestation forms as productive core grammar.
- Bound pronouns cause special forms with prepositions: `va` and `=a` can show an epenthetic /n/ before clitics; `ařā` has forms such as `ař=e`, `ařā=y`, and 3PL `ařyān`. Preserve the exact source constructions.
- Secondary prepositions are grammaticalized nouns/adjectives/adverbs, including temporal `var až` ‘before’, `qabl a` ‘before’, `baʕd a` ‘after’; spatial phrases `va/=a bān` ‘on/over’, `va/=a bin` ‘under/to/from’, `va/=a diɫ` ‘inside’, `va/=a döwr` ‘around’, `va/=a lā` ‘beside/near’, `va/=a nām` ‘inside’, `va/=a nwā` ‘in front of’, `va/=a pišt` ‘behind’, `va/=a sar` ‘on/over’, `va/=a šān` ‘next to’, `va/=a šun` ‘after/in search of’, `va/=a tu` ‘into’, `va/=a var` ‘before/in front of’, `va/=a žīr` ‘under’, and `ařā xātir` ‘because of/for the sake of’.
- Complex secondary prepositions include `vagard/agard/ard` ‘with’, `varin/arin` ‘from/to/with/for/after’ (noted in combination with bound pronouns), and `vere` ‘towards/to’; `jür` and `mes(ɫ)e` ‘like/as’ are probably occasional Persian loans.
- Circumpositions combine a preposition with a postposed clitic `=(a)rā`, `=(i)rā`, `=arā`, or `=ā`. The postposed element may add movement/figurative meaning; isolated uses are unclear. Belelli says these forms are presumably related to verbal particles but the relationship is opaque. Keep as an advanced research note, not a fully generalized rule.
- Editorial caution: this is a high-density lesson. Split into primary prepositions, secondary/spatial-temporal constructions, and circumpositions, or keep the last as an advanced appendix. Preserve distinction between preposition `va`, clitic `=a`, demonstrative `=a`, and nominal suffix `-a`.

### Lesson 23 — Conjunctions (§3.12, p.143)
- Most frequent coordinator is clitic `=ö` ‘and’, usually repeated after each term in an enumeration; simple juxtaposition with pause and optional `=ö` before the last term is also possible. It may be reinforced by additive `=īš`.
- Correlative conjunctions: `(h)am … (=ö) (h)am` ‘both … and’; `či … (=ö) či` ‘whether … or’ / ‘both … and’; `na … (=ö) na` ‘neither … nor’; `yā` ‘or’, including repeated `yā … (=ö) yā` ‘either … or’.
- Clause-level conjunctions and adversative connectives are treated further in §3.14; e.g. `valī` ‘but/however’ appears in coordination of clauses. Do not overload this word/phrase coordination lesson with all clause-subordination material.
- Status: source section clearly supports the core lesson; the earlier draft list should be compared to these exact forms and their optional `=ö` placement.

### Source and teaching status
1. Lessons 20–23 now have direct source-linked topic evidence, but no original learner-facing lesson texts were recovered in this pass.
2. Harsini scope applies throughout; do not generalize these lexical lists and morphosyntactic patterns to all Laki dialects.
3. Source transcription is provisional in places; preserve the author's uncertainty and example IDs. Avasin orthographic adaptation must be a separate reviewed layer.
4. Particularly important contrast: `-a` definite suffix, `=a` demonstrative particle and `=a` directional clitic/preposition all occur in the same grammar but have different functions. Parse each occurrence morphosyntactically, never normalize by spelling alone.

Web sources inspected:
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=147 (Adverbs, pp.126–128)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=150 (Discourse particles and additive clitic)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=152 (Adpositions)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=164 (Conjunctions)
- https://unora.unior.it/handle/11574/204065 (official open-access Harsini monograph record)


## 2026-12-07 — Course 1 primary-source audit foundation: Harsini phonetics/phonology (Belelli 2021, §§2.1–2.6)

Primary source: Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, Chapter 2, printed pp.39–70. The original Avasin lesson texts 1–19 were searched for in the Library using exact title/topic queries; the search returned duplicates of the 2026-11-28 closeout snapshot, not original lesson files. Therefore this section creates a source-audit map, NOT recovered original lesson texts and NOT a new lesson-number assignment.

### Source map and evidence by topic

| Source section | Printed pages | Evidence and editorial boundary |
|---|---:|---|
| §2.1 Consonants | 39–53 | Harsini consonant inventory, phonetic realization, minimal pairs, comparison, gemination. Several sounds have uncertain or marginal phonemic status. |
| §2.2 Vowels | 54–58 | Harsini vowel inventory and realization, minimal/near-minimal pairs. Author explicitly calls for further acoustic analysis. |
| §2.3 Diphthong-like sequences | 59–60 | Source uses “diphthong-like sequences”; avoid converting every sequence into a phonemic diphthong. |
| §2.4 Syllable structure/clusters | 60–62 | Attested syllable patterns and constraints on initial, medial and final clusters; semivowels complicate cluster analysis. |
| §2.5 Morphophonology | 63–68 | Vowel coarticulation/coalescence, epenthesis, deletion; many processes are conditioned by morpheme boundaries and speech rate. |
| §2.6 Stress | 69–70 | Stress largely predictable but differs by word type and morphology; suffixes can attract stress while many clitics remain unstressed. |

### Consonant inventory — Table 4, p.39 (source description)
- The text reports 24 consonants: /p, b, t, d, k, g, q, č, j, f, v, s, z, š, ž, x, h, m, n, ŋ, l, ɫ, r, ř/. It marks /ŋ, ɫ, ř/ as uncertain in phonemic status.
- Two semivowels /w, y/ are listed separately.
- Three marginal phonemes /ʔ, ġ, ʕ/ are identified, predominantly in loanwords. Their realization varies with speaker sociolinguistic history and Persian literacy/register. Parentheses in the table mark marginal phonemes; asterisk marks uncertain status.
- The source's table extraction layout is imperfect in plain text; do not reconstruct a full place/manner chart from flattened lines without visually checking the PDF table.
- Gemination is attested in some Harsini materials but does not appear to have a straightforward distinctive role. The possible exception is tap /r/ vs trill /ř/ (e.g. xořamī vs pař); treat phonemic status cautiously.

### Vowel inventory — Table 5, p.54–55
- The source identifies nine core vowel phonemes: /ī, ü, u, i, e, ö, o, a, ā/. The symbols /e/ and /o/ are parenthesized in the inventory as marginal/less secure in the core system; two marginal sounds occur in less integrated Persian loans. Preserve the author's precise table notation.
- Vowel quality is described as more reliably contrastive than length; length is not consistently marked in core phonetic representations and requires caution. The author says a more detailed acoustic analysis is needed.
- The source gives minimal and near-minimal contrasts, including /ī/–/e/ (šīr ‘milk’ vs šer ‘lion’), /ü/–/ö/ (dü ‘smoke’ vs dö ‘two’), /u/–/o/, /a/–/ā/, /i/–/ī/ (dir ‘out’ vs dīr ‘late’), and several other quality contrasts. Preserve source forms and glosses; do not turn all pairs into universal Laki examples.
- /ü/ is described as a close front rounded vowel, absent word-initially; /ī/ and /ü/ can vary in some lexical items despite contrast elsewhere. The grapheme <ü> can also represent a labio-palatal approximant [ɥ] in transcription. This is a key reason not to treat source transcription letters as an Avasin orthographic proposal without conversion rules.
- The short central /i/ is unstable and often deleted in unstressed interconsonantal position (§2.5.3); do not automatically treat every written i as a full stable vowel.

### Diphthong-like sequences — §2.3, pp.59–60
- The source deliberately describes sequences as “diphthong-like”, not as an unqualified phonemic diphthong inventory. Semivowel /w/ and /y/ can be analyzed differently depending on context and transcription; some sequences are ambiguous between Cw/Cuw (or Caw) and Cy/Ciy, especially before low vowels.
- The author says glide insertion and related phenomena have not been investigated in detail; transcriptions aim at readability and do not consistently mark all phonetic details. Any lesson should teach this as a source-specific descriptive issue, not a closed list of phonemic diphthongs.

### Syllable structure and consonant clusters — §2.4, pp.60–62
- Table 6 lists V, VC, VCC, CV, CVC, CVCC as basic attested syllable patterns; CV and CVC are most frequent. Marginal types CVCCC, CCV, CCVC and CCVCC may be included, many involving semivowels.
- A single-vowel syllable is uncommon; all vowels except /ü/ can occur word-initially, while /u/ and /ö/ are very rare in that position. A non-phonemic glottal stop [ʔ] is normally realized before a vowel-initial syllable after a pause.
- Word-initial clusters are in principle disallowed except when an unstressed vowel (usually /i/) is deleted in rapid speech. Attested examples include /br/, /pɫ/, /dr/, /kl/, /pr/, /gɫ/, /tr/, /fɫ/, /kr/, /pf/, /fr/, /pš/ and clusters involving semivowels /gw, nw, py, gy/.
- Three-consonant sequences are rare; the source gives only one attested syllable coda case, deyšt ‘outside’, and says a continuant must occur in such sequences.
- Do not teach the cluster list as unrestricted productive phonotactics; label attested vs marginal and note speech-rate vowel deletion.

### Morphophonological processes — §2.5, pp.63–68
- Vowel coarticulation/coalescence is conditioned by adjacent vowel quality, consonant environment and morpheme boundary. The prefixes ma-, bi-, na- can trigger deletion of initial /h/ or lenition of /v, b, d/ in the following verbal stem; resulting vowel/semivowel sequences may undergo secondary changes.
- Source lists rules such as V (except /ī/) + /ī/ → /Vy/, /a/ + /a/ → /a/, /a/ + /y/ → /ey/, and context-specific /w/ sequences yielding /öw/, /ow/ or /öü/. These are source transcription/phonology descriptions; never apply them mechanically to unrelated words or dialects.
- Epenthesis: in Harsini, hiatus after a 2SG Imperative ending in /a, ā/ plus a bound pronoun/clitic can be broken by inserted /t/; the usual 2SG imperative ending itself is zero. This differs from /r/ epenthesis reported in many Southern Kurdish varieties.
- Deletion: short unstressed /i/ is commonly deleted between consonants, including in clitics, personal markers and verbal stems. Example transcription may retain optional vowel in parentheses; do not normalize it away without source note.
- Belelli notes the transcription does not analytically mark all coarticulation/coalescence and that a more consistent graphic solution requires further research. Avasin orthographic proposal must remain a separate editorial layer.

### Stress — §2.6, pp.69–70
- Lexical stress is largely predictable; polysyllabic monomorphemic words and proper names are generally stressed on the final syllable (e.g. nizī́k, bowá, mamá). A few disyllabic adverbs/function words show initial stress, and focus can override default stress.
- Compounds may have secondary stress on the final syllable of the first element.
- Certain suffixes attract primary stress: definite -a/-ka, plural -al, comparative/superlative -tir/-tirīn, nominal tir ‘another’, and ordinal -im/-om. When multiple stress-attracting morphemes occur, stress falls on the last available host.
- Many clitics/particles are unstressed, including indefinite -e/-ī(k), =a particles (directional/demonstrative/indicative), bound personal pronouns, enclitic copula, =īš/=īž, =ö, Ezāfe =i, and compounding =a. This provides a direct source warning against treating orthographic spacing as stress boundaries.
- Verbal stress is more variable: ma- and bi- are usually unstressed; stress can fall on the stem or personal ending; negative ni- usually attracts primary stress. Do not teach one blanket stress rule for all lexical and inflected forms.

### Reconciliation of source inventory differences
- Belelli 2021: Harsini nine core vowel phonemes (with notation/phonetic uncertainty noted above).
- Geravand et al. 2021: Kuhdasht study reports nine simple vowels and six diphthongs (already registered in prior audit; separate dialect).
- Oxford Handbook source previously recorded an eight-vowel count; the full relevant passage and exact dialect methodology still require direct page review.
- These figures cannot be combined into a single “Laki has X vowels” statement. Each must retain dialect, analytical criteria, and source citation.

### Status and next gate
1. Original Avasin Course 1 lessons 1–19 remain unrecovered: Library search surfaced only duplicated closeout snapshots, not the original lesson texts. No new lesson numbering or reconstructed lesson prose is claimed here.
2. The source-backed Harsini phonology map is now recorded for §2.1–§2.6. Before converting it into learner-facing content, visually verify Tables 4–6 and all examples, especially uncertain phoneme notation and vowel length.
3. Avasin writing rules and source IPA/transcription must be held in separate layers. Do not silently convert Belelli's Latin transcription to Avasin script.
4. Do not call this Course 1 audit complete: other Laki varieties, the exact original lesson sequence, and the Oxford eight-vowel source still require recovery/review.

Web sources inspected:
- https://unora.unior.it/handle/11574/204065 (official book record and full-text access)
- https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf (Belelli 2021, Chapter 2, pp.39–70)
- https://www.kurdipedia.org/files/books/2024/607287.PDF?ver=133756984737875514 (searchable PDF copy used to inspect table/text sections)
- https://fd-repo.uni-bamberg.de/records/53x0k-zxv69 (separate Harsini corpus and audio dataset)


## 2026-12-07 — Course 1 comparative source check: Kuhdasht phonology (Geravand et al. 2021)

Source: Ramieh Geravand, Gholamhossein Karimi Doostan, Vahid Gholami & Omid Varzandeh (2021), “Phonological System of Laki Dialect in Kouhdasht: A Survey,” *Journal of Iranian Dialects & Linguistics* 5(2), pp.295–314. The publisher/index records and abstracts were recovered through Magiran. The full article body/PDF was not accessible in this pass; all details below are abstract-level only and must not be presented as a complete source audit.

### Confirmed from the published abstract
- Study scope is explicitly Laki of Kuhdasht, not Harsin/Harsini.
- Method is described as analytic-descriptive; data gathered in field recordings from speakers aged 30–70, supplemented by one author's native-speaker linguistic intuition and written sources.
- Data are transcribed in IPA.
- Authors report 27 consonants, nine simple vowels, and six “compound vowels” (abstract terminology; do not silently relabel as six phonemic diphthongs without checking the article's analysis).
- Syllable template is reported as C(C)V(C)(C); no onset or coda cluster exceeds two consonants.
- In singleton onsets, /L, ŋ, r/ are reported as disallowed. In two-consonant onsets, the second consonant can only be /w/ or /y/ according to the abstract.

### Comparison with Belelli (2021) Harsini
- Both sources report nine simple/core vowels, but this superficial count does not establish identical phoneme inventories or identical phonetic realization.
- Geravand et al. additionally report six compound vowel sequences; Belelli (2021) uses the cautious label “diphthong-like sequences” and discusses analytical ambiguity involving glides. Do not equate the two categories until the Kuhdasht article's definitions, examples and contrast tests have been checked.
- Consonant totals differ: Kuhdasht abstract reports 27; Belelli's Harsini inventory lists 24 core consonants plus two semivowels, with several uncertain/marginal segments. Counting conventions may differ; do not claim a dialect contrast in the number of consonants until the full charts are compared.
- Syllable template notation differs: Kuhdasht C(C)V(C)(C) vs Harsini source's inventory of common and marginal V/VC/VCC/CV/CVC/CVCC patterns. These may be compatible at a broad level, but their treatment of word-initial vowels, glides, and marginal clusters requires direct table comparison.

### Editorial decision
1. Treat Kuhdasht and Harsini as two separately documented varieties in Course 1.
2. A comparison lesson can safely state the abstract-level findings above, with explicit citation and a warning that detailed inventory and examples remain unverified.
3. Do not publish a 27-item consonant chart, a nine-vowel chart, or a six-diphthong table from the abstract alone.
4. Before teaching the Kuhdasht inventory, recover pp.295–314 and inspect the consonant/vowel charts, minimal pairs, speaker metadata, and the authors' distinction between simple and compound vowels.
5. Keep IPA source forms distinct from Avasin orthographic proposal; do not infer grapheme correspondences from this phonological abstract.

Sources inspected:
- Magiran English record/abstract: https://www.magiran.com/paper/2292099/phonological-system-of-laki-dialect-in-kouhdasht-a-survey?lang=en
- Magiran journal issue record with Persian and English abstracts: https://www.magiran.com/volume/174441

Audit status: abstract verified; full article unreviewed. This does not close the Kuhdasht phonology audit.


## 2026-12-07 — Course 1 comparative source check: Nurabadi vowel system (Mirdehghan et al. 2015)

Source: Mahinnaz Mirdehghan, Mohammad Nuri & Niloufar Hoseini Kargar (2015), “A Comparative Descriptive Analysis of Simple Vowels in Laki Nurabadi and Persian,” *Zabanshenakht* 5(10), pp.147–166. Magiran's issue record and abstract were recovered. Full article body and its vowel chart were not available in this pass; treat all following content as abstract-level only.

### Confirmed from abstract
- The variety under study is explicitly Nurabadi Laki, compared with standard written Persian; this is not Harsini or Kuhdasht data.
- The study focuses on simple vowels/monophthongs and emphasizes the distinctive role of vowel length.
- The authors report 16 contrastive simple-vowel units, grouped as:
  - Back rounded: /u/, /:ɔ/, /ɔ/, /:ɑ/, /ɑ/.
  - Front unrounded/spread: /i/, /:I/, /I/, /ε/, /a:/, /a/.
  - Front rounded: /У/, /:ø/, /ø/.
  - Central: /ә/, /ɜ/.
- The abstract contrasts this 16-unit analysis with a six-vowel Persian system.

### Comparison and caution
- This result differs substantially from the nine-core-vowel Harsini account in Belelli (2021), and from the nine-simple-vowel plus six compound-vowel report for Kuhdasht in Geravand et al. (2021).
- The difference must not be reduced to “one source is wrong”: the studies concern different Laki varieties, and their analytical criteria, acoustic evidence, treatment of length, and phonemic vs phonetic categories may differ.
- The Nurabadi abstract describes 16 “distinctive” simple vowels and emphasizes length, but without the full article we cannot verify the minimal-pair evidence, speaker sample, exact transcription conventions, acoustic measurements, or whether every listed contrast is phonemic under the same criteria.
- Do not use this abstract to create a definitive Nurabadi vowel chart or teach a 16-vowel paradigm. It is a high-priority source lead for the comparative phonology unit.

### Editorial decision
1. Register Nurabadi as a separate documented vowel system, not as an extension of Harsini or Kuhdasht.
2. In Course 1, teach that published analyses report different inventories across varieties and methods; the correct academic approach is to identify variety, data and analytical criteria before stating a count.
3. Recover and inspect pp.147–166, especially vowel chart, length contrasts and minimal-pair tables, before adapting any examples.
4. Keep IPA and source notation unchanged in the research layer; any Avasin-script representation requires a separately justified grapheme-to-phoneme mapping.

Sources inspected:
- Magiran issue record and bilingual abstract: https://www.magiran.com/volume/107319
- Magiran keyword index reproducing the article's title and abstract: https://www.magiran.com/keyword/101111/%D9%88%D8%A7%DA%A9%D9%87-%D9%87%D8%A7%DB%8C-%D8%B3%D8%A7%D8%AF%D9%87
- ResearchGate author/publication listing: https://www.researchgate.net/profile/Mahinnaz-Mirdehghan-Farashah

Audit status: abstract verified; full article unreviewed. This does not close the Nurabadi vowel audit.


## 2026-12-07 — Recheck of Nurabadi vowel source record and access status

A second retrieval pass located the same 2015 Nurabadi article through the publisher index (Magiran), Elmnet, Virascience, and the corresponding author's ResearchGate publication list. ResearchGate marks the item “Full-text available”, but opening its publication record through the available reader failed; no article PDF or full body was obtained. Magiran's issue index reproduces the abstract and bibliographic record (Zabanshenakht / Zabanshenakht, vol. 5, issue 10, 2015, pp.147–166); Elmnet and Virascience reproduce the same abstract, not the paper body.

### Important transcription/interpretation caution
- The published abstract classifies 16 contrastive “simple vowels” in Nurabadi and explicitly emphasizes phonemic vowel length. It groups them by back/front/central and rounded/unrounded quality.
- The abstract's IPA-like text is inconsistently rendered across indexing sites: e.g. colon-length marks, capital/lowercase I, and the rounded front vowel symbol appear differently. This is likely partly a font/encoding extraction issue. Do not normalize these symbols or construct a definitive IPA chart from search-index text.
- The abstract itself is not enough to determine whether each long/short pair is represented by length contrast, quality contrast, or a combined distinction in every item; the full paper's tables and examples are required.
- ResearchGate's “full-text available” status is only a platform metadata flag, not proof that this audit retrieved or inspected the text.

### Retrieval log
- Magiran issue index (abstract and pages): https://www.magiran.com/volume/107319
- Elmnet bibliographic/abstract mirror: https://elmnet.ir/doc/1539057-71163
- Virascience abstract and citation record: https://www.virascience.com/en/article/68685/
- ResearchGate author publication listing: https://www.researchgate.net/profile/Mahinnaz-Mirdehghan-Farashah

Audit status remains: abstract cross-checked across multiple indexes; full text not obtained. No learner-facing chart or exercise authorized from this record alone.

## 2026-12-07 — Course 1 orthography foundation: no established standard; distinguish scripts, transcription and Avasin proposal

### Primary research source
Ahmadi, Sina; Anastasopoulos, Antonios; Azin, Zahra; Belelli, Sara (2023), “Approaches to Corpus Creation for Low-Resource Language Technology: the Case of Southern Kurdish and Laki,” EACL 2023 FieldMatters workshop, ACL Anthology paper 2023.fieldmatters-1, arXiv preprint 2304.01319.

The paper explicitly states that Laki has no standard writing system or orthography. It notes that Persian script and Kurdish-adapted scripts are optional representational choices rather than conventionalized choices for Laki. The authors explain that, for their Harsin Laki corpus, they used a conventional transcription system grounded in Iranian linguistics; the corpus texts were manually transcribed, divided into annotation units and translated, with one text interlinearized. They state that the transcription can be transliterated because it is consistent.

### Implications for Avasin Course 1
1. The Avasin spelling framework must be introduced as a proposed educational orthography, not as an already accepted or community-wide Laki standard.
2. Keep three layers distinct: (a) phonetic/phonological IPA; (b) a research transcription such as Belelli's Latin-based Harsini transcription; (c) Avasin's proposed learner-facing writing system. They serve different purposes and must not be silently converted into one another.
3. Do not infer that a script is standardized merely because it is used in a particular book, online page, dictionary, or local publication. Record the actual source and dialect for each written sample.
4. Orthographic design should be justified by the intended sound distinctions, readability, consistency, typing/search support, and the documented variation among Laki varieties. Any disputed grapheme mapping should be marked as a proposal or open decision.
5. Preserve original source spelling and transcription alongside any Avasin rendering so later reviewers can reverse-check each form.

### Further corroborating source
Belelli (2021), The Laki Variety of Harsin: Grammar, Texts, Lexicon, introductory transcription notes and Table 2, explains the conventions used to transliterate Persian-script material and the author's Latin transcription conventions. The author explicitly notes that some arbitrary choices were necessary and may cause minor inconsistencies; source forms are normally retained as found, with limited normalization for cited Fattah examples. This is a researcher-specific transcription convention, not a community standard.

### Important nuance / source limitation
A newer 2025 ACL paper found in the search results includes a compact language profile claiming that Laki “employs the Kurdish Perso-Arabic script” and names the grapheme ۆ as characteristic. This broad statement does not demonstrate a universally accepted Laki orthography and appears in a general-purpose language appendix, whereas the Laki corpus paper is directly about orthographic practice and explicitly documents the absence of a standard. Treat the 2025 statement as a broad script-use description, not as evidence that Avasin should adopt a fixed script without dialect/community validation.

Sources:
- ACL Anthology full paper: https://aclanthology.org/2023.fieldmatters-1.pdf (especially printed pp.54–55; orthography discussion)
- arXiv record: https://arxiv.org/abs/2304.01319
- Belelli 2021 full book: https://doi.org/10.20378/irb-51703
- 2025 ACL paper containing the broad script description: https://aclanthology.org/2025.acl-long.1451.pdf (appendix A.4; use cautiously as a secondary summary)

Audit status: the absence of an established standard is directly supported by the 2023 corpus paper; the final Avasin grapheme inventory and mapping still require an explicit design decision and source-by-source testing.



## 2026-12-07 — Orthography research: documented script practices and Avasin design requirements

This entry distinguishes actual script use in particular resources from a conventionalized Laki-wide orthography. The 2023 corpus-creation paper remains the strongest direct statement that Laki lacks a standard orthography. The following evidence describes practices found in individual scholarly and community resources, not proof of a shared standard.

### Evidence map
1. **Belelli (2021), Harsin corpus and grammar:** uses a researcher-defined Latin transcription for Harsini linguistic analysis, with a stated set of transliteration conventions and occasional normalization. It is not a Persian-script learner orthography and must remain a source transcription layer.
2. **Ahmadi et al. (2023), Harsin corpus creation:** explicitly says Laki has no standard writing system/orthography; explains why the authors selected a consistent transcription system for corpus work. This directly supports the “Avasin proposal” label.
3. **Community and online writing:** individual Laki texts may appear in Persian-derived or Kurdish-adapted Perso-Arabic script, and some online materials use Latin transliteration. Their existence demonstrates script use, not agreement on a fixed grapheme inventory, spelling rules, or dialect-wide conventions.
4. **General-purpose language profiles:** brief descriptions that say Laki “uses Kurdish Perso-Arabic script” are too broad to override the direct corpus study's explicit observation that Laki has no standardized orthography. At most, such descriptions indicate a script family used in some contexts.

### Avasin design requirements (provisional; not yet a final alphabet)
- **Requirement A — phonological coverage:** the grapheme system must account for contrastive sounds in each explicitly supported variety; where varieties differ, note the variant rather than silently forcing one spelling.
- **Requirement B — source reversibility:** retain the original audio/transcription and a documented mapping so every Avasin form can be traced back to its source.
- **Requirement C — one-to-one clarity where feasible:** avoid a grapheme doing multiple unrelated jobs unless the distinction is reliably inferable; avoid assigning multiple graphemes to one phoneme without a stated reason.
- **Requirement D — dialect labels:** each example must name the variety (e.g. Harsini, Kuhdashti, Nurabadi) and source, rather than imply a pan-Laki norm.
- **Requirement E — digital usability:** test keyboard entry, Unicode normalization, search, sorting, rendering on mobile/desktop, copy/paste and ZWNJ behavior before publication.
- **Requirement F — community validation:** collect feedback from speakers and educators from more than one Laki locality; scholarly phonological adequacy alone does not establish community acceptance.
- **Requirement G — preserve linguistic distinctions:** do not erase vowel length/quality contrasts or consonant distinctions merely to simplify spelling; any neutralization must be an explicit, justified pedagogical decision.

### What is not decided yet
- No final Avasin alphabet/grapheme table is approved in this audit.
- No complete mapping from Belelli IPA/Latin transcription to Avasin script has been approved.
- No pan-Laki spelling for dialect-specific forms has been established.
- No conclusion is made that Persian-derived script or Latin script is inherently preferable; the decision must be evaluated against the project's audience, dialect coverage, learning objectives and speaker feedback.

### Next evidence gate
Before finalizing the Course 1 orthography unit, compile a small parallel sample from each source variety: original source transcription, IPA where available, proposed Avasin spelling, morpheme/gloss/translation, dialect, and page/audio location. Then test the provisional grapheme choices against the recorded contrasts and ask speakers/educators from the represented varieties to review them.

Audit status: design requirements recorded; actual grapheme inventory remains open. This entry is a design framework, not an adopted alphabet.



## 2026-12-07 — Refined evidence on real-world Harsini writing practices (Belelli 2021, introductory section p. xi)

A direct search result from the full book text exposed an important nuance that should be added to the earlier “no standard orthography” finding. Belelli (2021: xi) says Harsini lacks a written norm and a well-grounded literary tradition, and is not normally used for writing. Occasional written representations do exist in poetry booklets and online conversations (websites, blogs, forums, social networks). In most observed cases, the script is Arabic-based and most often adapts Persian orthographic conventions; in a few cases, the Arabic-based script used for Kurdish is applied.

### Reconciliation with Ahmadi et al. (2023)
- Ahmadi et al. say there is no standard Laki writing system/orthography and that using Persian script or Kurdified scripts remains optional rather than conventionalized.
- Belelli's Harsini-specific observation provides a more concrete description of actual use: occasional writing exists, predominantly Persian-convention Arabic script, with a few Kurdish-adapted Arabic-script cases.
- These statements are compatible: **script use exists, but a stable, accepted orthographic norm does not**.
- Scope matters: Belelli's observation is specifically about Harsini. It should not be automatically extended to all Laki varieties, nor should a few social-media examples be treated as a standardized corpus.

### Implications for the Avasin design process
1. Course 1 should explain that Laki is sometimes written in Arabic-based script, often following Persian conventions, and sometimes in a Kurdish-adapted script; these are documented practices, not a single agreed spelling standard.
2. Do not frame the choice as “Latin vs Arabic” only. The relevant comparison includes Persian-convention Arabic script, Kurdish-adapted Arabic script, and Latin-based linguistic transcription; each has different audiences and functions.
3. For any proposed Avasin Arabic-script rendering, test whether it can represent documented Harsini contrasts and compare it with actual local usage rather than importing a generic Kurdish or Persian alphabet wholesale.
4. Keep Belelli's Latin transcription for linguistic traceability and retain original source forms. Do not replace source spellings with an Avasin form without a transparent conversion table.
5. The Avasin course may explain multiple practices, but its own proposed spelling must be clearly labelled as a proposal pending dialect/community review.

Source:
- Belelli 2021, introductory transcription/context section, printed p. xi: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Ahmadi et al. 2023, orthography discussion, printed p.55: https://aclanthology.org/2023.fieldmatters-1.pdf

Audit status: Harsini writing-practice description now directly verified at book p. xi; a comparative survey of writing practices in other Laki localities remains outstanding.


## 2026-12-07 — Ahmadi et al. (2023): corpus methodology and orthography decision boundary

The full ACL Anthology paper (FieldMatters 2023, pp.52–63; DOI 10.18653/v1/2023.fieldmatters-1.7) was checked beyond the abstract, including its Harsin fieldwork description and writing-system discussion (printed pp.54–56).

### Directly supported findings
- The authors explicitly state that Laki has no standard writing system or orthography. They say using Persian script or Kurdified scripts for Laki remains optional rather than conventionalized.
- For their Laki corpus, they document oral texts in the variety spoken in Harsin city, identified as Laki-Kermanshahi / Laki-Kirmashani and described as intermediate between Southern Kurdish and Lorestani Laki (following Belelli 2021).
- The corpus comprises seven traditional narratives (five folktales and two anecdotes), recorded from four speakers native to Harsin or nearby Parive. The texts were manually transcribed in a conventional transcription system based on Iranian linguistics, divided into numbered annotation units and translated into English; one text was additionally interlinearized with morpheme-by-morpheme glosses.
- The authors say that transliteration of the corpus is possible because the phonetic transcription is consistent. This describes a research-data workflow, not an endorsement of a pan-Laki learner spelling.
- The paper contrasts this with Southern Kurdish radio scripts: those source scripts were handwritten in Persian orthography and then typed into a Central Kurdish Perso-Arabic script for corpus comparison. That procedure concerns Southern Kurdish radio material, not the Laki Harsin narratives. Do not accidentally attribute the radio-script workflow to Laki.
- The project dataset is reported as seven Laki documents / 6,340 tokens (project page metadata); this is a small documented corpus, not representative of all Laki varieties.

### Correction and teaching consequences
1. The three script/transcription layers must be named accurately: (a) occasional community writing in Arabic-based script (Belelli's Harsini observation), (b) researcher-defined Latin/phonetic transcription for linguistic documentation (Belelli/Ahmadi corpus), and (c) any Avasin learner-facing proposal. These are not interchangeable.
2. Avoid saying that all observed Laki writing uses a single Persian-style script; Belelli reports that as the majority of occasional Harsini cases, alongside a few Kurdish-adapted Arabic-script cases. Ahmadi et al. say neither script choice is conventionalized for Laki generally.
3. Do not infer the phoneme-to-grapheme mapping of Avasin from the Latin corpus transcription alone. First establish which dialect contrasts the course promises to cover, then test each candidate grapheme against recorded audio and the source's phonological analysis.
4. The Harsin corpus can supply a controlled pilot dataset, but it is small and dialect-specific. Keep speaker, narrative, annotation-unit and audio references with each example; do not generalize its spelling or vocabulary to Nurabadi, Kuhdashti, Kakavandi, or all Laki.
5. The Laki corpus is not the same as the paper's Southern Kurdish handwritten-radio corpus. Maintain separate source and script metadata.

### Source
Ahmadi, Sina, Zahra Azin, Sara Belelli & Antonios Anastasopoulos. 2023. “Approaches to Corpus Creation for Low-Resource Language Technology: the Case of Southern Kurdish and Laki.” *Proceedings of the Second Workshop on NLP Applications to Field Linguistics*, pp.52–63. DOI: 10.18653/v1/2023.fieldmatters-1.7.
- ACL Anthology full paper: https://aclanthology.org/2023.fieldmatters-1.7/
- PDF: https://aclanthology.org/2023.fieldmatters-1.7.pdf
- Author-hosted searchable PDF: https://sinaahmadi.github.io/docs/articles/ahmadi2023fieldmatters.pdf

Audit status: full paper checked for the orthography and corpus-methodology claims above. This does not constitute a community-validated orthography or an approved Avasin alphabet.


## 2026-12-07 — Comparative vowel evidence gate: Harsin, Kuhdasht and Nurabad

A fresh retrieval attempt was made for the full texts of Geravand et al. (2021) and Mirdehghan, Nuri & Hoseini Kargar (2015). Magiran exposes the abstracts and bibliographic records but requires subscription for the full Geravand paper; the Nurabad article's full text and vowel tables were not exposed by the accessible journal/author pages in this pass. Therefore, the following is a carefully bounded comparison, not a full-text verification of the latter two papers.

### Evidence currently available

| Variety | Reported vowel result | Evidence level | What remains unknown |
|---|---|---|---|
| Harsin / Harsini | 9 core vowel phonemes: /ī, ü, u, i, e, ö, o, a, ā/; two additional vowel qualities occur marginally in less integrated Persian loans | Full book text, Belelli 2021, §2.2, pp.54–58 | Some phonetic detail and acoustic contrasts need further study as Belelli herself notes |
| Kuhdasht | 9 simple vowels + 6 “compound vowels” (the abstract's wording) | Abstract only, Geravand et al. 2021, pp.295–314 | Full vowel chart, IPA values, minimal pairs, and whether “compound” corresponds to diphthong/sequence analysis |
| Nurabad / Nurabadi | 16 contrastive simple-vowel units grouped as back rounded, front unrounded/spread, front rounded, and central; the abstract emphasizes vowel length | Abstract only, Mirdehghan et al. 2015, pp.147–166 | Full inventory table, acoustic/phonetic criteria, minimal-pair evidence, sample size and length notation |

### Methodological comparison and limits
- The Harsini count is explicitly a phonemic inventory; its author distinguishes marginal loanword sounds and warns that acoustic analysis is needed.
- The Kuhdasht abstract reports consonant and vowel inventories based on field recordings from speakers aged 30–70, one author's native-speaker intuition, and written sources. It says IPA was used. It does not expose the full vowel chart in the accessible record.
- The Nurabadi abstract specifically compares simple vowels with Standard Written Persian and emphasizes distinctive vowel length. Its 16-unit result must not be silently equated with Harsini's nine phonemes: dialect, transcription, phonological analysis, and length contrasts may differ.
- “Six compound vowels” in the Kuhdasht abstract must not be rewritten as six phonemic diphthongs without the paper's definitions and examples. Belelli's Harsini chapter instead labels the relevant material “diphthong-like sequences”; retain that terminology for Harsini.
- The reported counts are not directly commensurable until the original charts, examples, minimal pairs, speaker metadata, and analytical criteria are compared.

### Curriculum decision
1. Do not publish a single pan-Laki vowel chart or teach “Laki has N vowels” as a universal fact.
2. The first phonology unit should introduce the concept of dialect-specific vowel systems and teach the Harsini inventory only under an explicit Harsini label if that is the selected pilot variety.
3. Keep Kuhdasht and Nurabadi as comparison notes marked “abstract-level evidence; full tables not yet checked”. Do not create example words or minimal pairs from the abstract.
4. Avasin orthographic graphemes must not be chosen solely from vowel counts. Each proposed grapheme needs a mapping to documented sound contrasts, source audio, and a decision about whether the course is Harsini-specific or multi-variety.
5. The next evidence task is to obtain the full Geravand and Mirdehghan papers lawfully, inspect the vowel charts and examples, and then compare with Belelli's Harsini pp.54–60. Until then, the inventory remains open.

### Sources checked
- Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, §2.2, pp.54–60. DOI 10.20378/irb-51703. Full text: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Geravand, Ramieh, Gholamhossein Karimi Doostan, Vahid Gholami & Omid Varzandeh. 2021. “Phonological System of Laki Dialect in Kouhdasht: A Survey.” *Journal of Iranian Dialects & Linguistics* 5(2):295–314. Abstract and access conditions: https://www.magiran.com/paper/2292099/phonological-system-of-laki-dialect-in-kouhdasht-a-survey?lang=en
- Mirdehghan, Mahinnaz, Mohammad Nuri & Niloufar Hoseini Kargar. 2015. “A Comparative Descriptive Analysis of Simple Vowels in Laki Nurabadi and Persian.” *Zabanshenakht* 5(10):147–166. Bibliographic record and abstract: https://www.magiran.com/volume/107319

Audit status: Harsini inventory full-text checked; Kuhdasht and Nurabadi abstract-only; no final Avasin vowel grapheme inventory approved.

## 2026-12-07 — Full-text review: Mirdehghan, Nuri & Hoseini Kargar (2015), Nurabadi vowels

The previously abstract-only source is now upgraded to **full-text inspected**. An author-uploaded public full-text copy was located on ResearchGate; the journal's Magiran record independently confirms the article title, authors and bibliographic pagination (Zabanshenakht 5(10), 2015, pp.147–166). The uploaded PDF's internal running page numbers appear as 163–182, so cite the journal pagination in the bibliography and use section/table labels for pinpointing until the pagination discrepancy is resolved from the original journal issue.

### Scope and method
- The paper explicitly studies the Laki spoken in Nurabad city; its introductory discussion situates Nurabadi communities across several provinces, but the research informants are identified as speakers of Nurabad city.
- The method is described as both library-based and field-based. Data are collected using one author's linguistic knowledge as a native speaker of Nurabadi Laki and compared with Standard Written Persian.
- The paper does not clearly report a participant count, speaker demographics, recording protocol, or an acoustic measurement procedure in the inspected methods section. Do not describe this as a large instrumental/acoustic study or claim that all 16 categories are independently established by a multi-speaker sample.
- The authors explicitly note earlier descriptions were incomplete and that earlier inventories differed. They cite an earlier work by Eydam (1367/1988) reporting 8 vowels and 24 consonants, and another account by Mirchaghari (1369/1990) reporting 8 vowel phonemes (6 simple + 2 compound). This historical disagreement is itself relevant evidence; it does not mean the earlier authors were necessarily describing identical samples or using identical criteria.

### Full-text findings
- The article proposes 16 contrastive simple-vowel units for Nurabadi, grouped as:
  - back rounded: /u, ɔː, ɔ, ɑː, ɑ/;
  - front spread/unrounded: /i, Iː, I, ɛ, aː, a/;
  - front rounded: /y, øː, ø/;
  - central: /ə, ɜ/.
  Preserve the paper's notation as printed; its PDF text extraction inconsistently renders some IPA glyphs (notably I, ɛ, y, ø, ə), so the original page image should be checked before using the exact chart in a learner-facing resource.
- The authors describe the inventory with articulatory features (front/back, rounded/unrounded, open/close, length) and give examples for the vowel categories.
- Crucially, the article does not rely only on a count: it includes comparison tables and sets of near/minimal-pair examples (Tables 3–10) intended to demonstrate contrasts among vowels, including front-rounded vowels and distinctions involving /ɔ/, /ø/, /ɛ/, /ɑ/, and long/short /ɑː~ɑ/.
- The article's examples include words transcribed in a Latin/IPA-like notation and Persian glosses. They are source data, not Avasin orthography. Do not copy examples into course material until their original PDF glyphs, Persian glosses and vowel length marks have been visually checked.
- The study compares Nurabadi vowel categories with Standard Written Persian and argues that the Nurabadi system includes contrasts not found in Persian. The Persian comparison is a reference baseline, not evidence that the same 16-way system applies to other Laki varieties.

### Critical interpretation
1. The source now provides full-text, source-level evidence for the 16-unit proposal and includes contrastive examples. It is no longer accurate to label it “abstract only”.
2. It remains a single-dialect analysis with a method that relies in part on one author's native-speaker linguistic knowledge; speaker count and independent acoustic validation are not clearly documented in the inspected methods section.
3. The paper's own historical review reports other Nurabadi inventories (8 vowels in one source; 6 simple + 2 compound in another). Record this disagreement rather than presenting the 16-vowel account as uncontested.
4. The 16 units are described as simple vowels, with length treated as distinctive. Do not reinterpret them as 16 vowel qualities without accounting for the paper's length contrasts.
5. The evidence supports a Nurabadi-specific comparison module and an important warning about length. It does not support a universal Laki vowel chart or immediate grapheme selection for Avasin.

### Course decision
- Update evidence status: **full text reviewed; exact chart glyphs and example spellings still require page-image verification**.
- Keep the Nurabadi vowel material as a distinct comparison unit. It may be used for teaching once the chart and example table images have been checked and the examples have been independently reviewed.
- Preserve the dialect, original transcription, source gloss, translation, and Avasin rendering as separate fields.
- Next: visually verify the chart and Tables 3–10; seek lawful full text for Geravand et al. (2021) Kuhdasht, which remains abstract-only because Magiran explicitly requires subscription for the paper.

### Sources
- Mirdehghan, Mahinnaz, Mohammad Nuri & Niloufar Hoseini Kargar. 2015. “A Comparative Descriptive Analysis of Simple Vowels in Laki Nurabadi and Persian.” *Zabanshenakht* 5(10):147–166. Magiran bibliographic record: https://www.magiran.com/paper/1542356/a-comparative-descriptive-analysis-of-simple-vowels-in-laki-nurabadi-and-persian?lang=en
- Author-uploaded full text: https://www.researchgate.net/publication/388728773_A_Comparative_descriptive_analysis_of_simple_vowels_in_Laki_Nurabadi_and_Persian

Audit status: full text reviewed. Page-image verification of IPA chart and example tables remains open; no Avasin vowel graphemes approved.


## 2026-12-07 — Corrected page-level comparison: Harsini and Nurabadi vowel evidence

This entry refines the preceding Nurabadi full-text note and supersedes any broader claim there that Tables 3–10 have all been visually checked.

### Harsini: direct book evidence

Belelli (2021), §2.2, printed pp.54–58, explicitly identifies nine core Harsini vowel phonemes: /ī, ü, u, i, e, ö, o, a, ā/. Two additional vowel qualities close to /e/ and /o/ are described as marginal in less integrated Persian loanwords. Belelli says Harsini vowel contrasts are better distinguished qualitatively than quantitatively; vowel length is not straightforwardly contrastive in the same way as vowel timbre and is not overtly marked in the core phoneme representation. The author also says a deeper acoustic analysis is warranted. These are Harsini-specific findings, not a pan-Laki inventory.

### Nurabadi: verified scope and result

Mirdehghan, Nuri & Hoseini Kargar (2015), “A Comparative Descriptive Analysis of Simple Vowels in Laki Nurabadi and Persian,” *Zabanshenakht* 5(10), pp.147–166, explicitly proposes 16 contrastive simple-vowel units for the Nurabad variety and emphasizes the distinctive role of vowel length. Its abstract groups the proposed units into back-rounded, front-spread/unrounded, front-rounded and central categories. The article's full text was inspected in the author-uploaded copy; its methods describe library and field work and rely partly on one author's native-speaker knowledge. The inspected method does not clearly report participant count, speaker demographics, a recording protocol, or instrumental acoustic measurements. The authors also review earlier, different Nurabadi vowel counts (including an eight-vowel account and a six-simple-plus-two-compound account). Thus the 16-unit analysis is a documented proposal, not an uncontested consensus.

### Exact verification boundary

- Nurabadi Tables 3–6 were inspected in the accessible article text and the relevant comparison examples were checked against that text.
- The PDF text extraction contains unstable or corrupted IPA glyphs. The exact IPA spellings and Persian glosses must not be copied into learner material until verified from clean page images.
- Tables 7–10 and the complete appendix have **not** been verified in this pass. The earlier wording suggesting that all Tables 3–10 had been checked is too broad and is corrected here.
- The article's journal pagination is pp.147–166; the author-uploaded PDF appears to use a different internal running pagination. Use section/table identifiers as well as the journal citation until this discrepancy is resolved.
- The Nurabadi examples remain source transcription, not Avasin orthography. Do not silently normalize, transliterate, or invent missing glyphs.

### Course and orthography decision

1. Keep separate source-labelled inventories: Harsini (Belelli: nine core phonemes) and Nurabadi (Mirdehghan et al.: proposed sixteen contrastive simple-vowel units).
2. Do not add these counts together, average them, or present either as the universal number of Laki vowels.
3. Do not choose Avasin graphemes from the inventory count alone. First verify the contrastive examples and audio for each intended variety, then decide which contrasts the course promises to represent.
4. If Course 1 starts with Harsini, label its core vowel lesson Harsini and present Nurabadi as a separate comparative note with its evidence limitations. If the course claims multi-variety coverage, a community and source-based mapping is still required.
5. Preserve source IPA/transcription, audio reference, gloss, translation, dialect label and proposed Avasin spelling as separate fields.

### Sources

- Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, §2.2, pp.54–58. DOI: 10.20378/irb-51703. Full text: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Mirdehghan, Mahinnaz, Mohammad Nuri & Niloufar Hoseini Kargar. 2015. “A Comparative Descriptive Analysis of Simple Vowels in Laki Nurabadi and Persian.” *Zabanshenakht* 5(10):147–166. Magiran record: https://www.magiran.com/volume/107319. Author-uploaded full text: https://www.researchgate.net/publication/388728773_A_Comparative_descriptive_analysis_of_simple_vowels_in_Laki_Nurabadi_and_Persian

Audit status: Harsini vowel inventory checked in the full book; Nurabadi full text inspected and Tables 3–6 text checked; exact glyphs, Tables 7–10 and appendix remain open. No Avasin vowel grapheme inventory is approved.


## 2026-12-07 — Kuhdasht phonology source re-check (Geravand et al. 2021)

The Magiran bibliographic record and accessible abstract for Ramieh Geravand, Gholamhossein Karimi Doostan, Vahid Gholami & Omid Varzandeh, “Phonological System of Laki Dialect in Kouhdasht: A Survey,” *Journal of Iranian Dialects & Linguistics* 5(2), 2021, pp.295–314, were rechecked.

### What the abstract directly supports
- The target is the Laki variety of Kouhdasht.
- The authors describe an analytic-descriptive study using field recordings from speakers reported as aged 30–70, alongside one author's native-speaker linguistic intuition and written sources.
- The data were transcribed using IPA.
- The abstract reports 27 consonants, nine simple vowels and six “compound vowels” (retain the abstract's wording; do not silently relabel these as six phonemic diphthongs).
- It reports syllable structure C(C)V(C)(C), with no more than two consonants in onset or coda clusters.
- It states that /L, ŋ, r/ cannot occur as single-consonant onsets; where the onset has two consonants, the second is /w/ or /y/.

### Evidence boundary
- This is still **abstract-level verification**. The accessible Magiran page exposes the abstract and bibliographic record, not the full paper's vowel chart, definitions, examples or detailed method.
- No claim is made that the six “compound vowels” are phonemic diphthongs; their phonetic/phonological status must be established from the full paper.
- The abstract does not give a participant count, speaker-by-speaker metadata, recording protocol, acoustic measurements, or minimal-pair tables.
- The reported age range and native-speaker intuition must not be inflated into a claim of a representative or instrumentally validated sample.

### Comparative and course decision
Keep three separate evidence rows:
1. Harsini: nine core vowel phonemes in Belelli (2021), full-book evidence, with the author's explicit caution about the need for further acoustic analysis.
2. Nurabadi: sixteen proposed contrastive simple-vowel units in Mirdehghan et al. (2015), full text inspected; page-image verification of exact IPA glyphs and Tables 7–10/appendix remains incomplete.
3. Kuhdasht: nine simple vowels plus six “compound vowels” in Geravand et al. (2021), abstract only.

These inventories are not directly commensurable. Course 1 must not present one universal Laki vowel chart. A Harsini pilot may teach the Harsini system under its explicit variety label; comparative notes for Nurabadi and Kuhdasht must preserve their own evidence level and terminology.

### Source
Magiran record and abstract: https://www.magiran.com/paper/2292099/phonological-system-of-laki-dialect-in-kouhdasht-a-survey?lang=en

Audit status: Kuhdasht abstract rechecked; full article remains inaccessible in this pass. No Avasin vowel graphemes approved.


## 2026-12-07 — Further full-text verification: Nurabadi vowel Tables 7–10

The author-uploaded full-text copy of Mirdehghan, Nuri & Hoseini Kargar (2015) was re-opened and its extracted text was checked directly around the later vowel comparison tables. This adds textual verification beyond Tables 3–6; it does **not** substitute for checking every IPA glyph against page images.

### Tables 7–10: directly visible in the full-text extraction

- **Table 7** presents an open-syllable comparison among /ɔ, ø, ɛ, ɑ/ and repeats the corresponding four-way set already used in Table 5 (e.g. /sɔ/, /sø/, /sɛ/, /sɑ/). The table and surrounding discussion treat these as vowel-quality contrasts. Because the table appears to reuse the Table 5 forms, do not count it as a new independent minimal-pair set.
- **Table 8** presents a closed-syllable comparison among /u, a, ɑ/ with forms extracted as /qɑp/, /qap/ and /qup/. The source text extraction is imperfect; exact IPA glyphs and Persian gloss alignment need page-image verification before quoting.
- **Table 9** contrasts /dɑː/ ‘mother’ with /dɑ/ ‘gave’, explicitly illustrating a long/short contrast in an open syllable.
- **Table 10** contrasts /ʎɑːf/ ‘bed’ with /ʎɑf/ ‘flood’, illustrating a long/short contrast in a closed syllable.

The article's discussion around Tables 9–10 explicitly says the long /ɑː/ differs from /ɑ/ by duration, and presents the two examples as evidence of distinctive vowel length. The source's exact vowel symbols are not consistently preserved by HTML/PDF text extraction, so these forms are normalized here only as a provisional readable representation of the contrast, not as a diplomatic transcription.

### Evidence status correction

- Tables 3–10 are now **textually inspected in the author-uploaded full-text copy**.
- Tables 3–6 and 7–10 have not all been independently rechecked from clean page images in this pass. Some IPA glyphs and gloss alignments remain uncertain due to extraction corruption.
- Therefore, the earlier statement that Tables 7–10 remain wholly unverified is superseded; they are text-inspected, while page-image verification remains incomplete.
- This remains one Nurabadi-focused descriptive study. It does not settle the dialect's inventory for all speakers or all Laki varieties.

### Teaching consequence

The strongest teachable point from Tables 9–10 is not a particular Avasin spelling but the source's claim that vowel duration can distinguish lexical items in Nurabadi. A learner-facing unit should show the original source forms and glosses only after the two table images have been checked, and should keep the long/short contrast distinct from vowel-quality contrasts.

### Source
Mirdehghan, Mahinnaz, Mohammad Nuri & Niloufar Hoseini Kargar. 2015. “A Comparative Descriptive Analysis of Simple Vowels in Laki Nurabadi and Persian.” *Zabanshenakht* 5(10):147–166. Author-uploaded full-text copy (ResearchGate): https://www.researchgate.net/publication/388728773_A_Comparative_descriptive_analysis_of_simple_vowels_in_Laki_Nurabadi_and_Persian. Relevant extracted text: Tables 7–10 and accompanying discussion in the full text.

Audit status: Tables 3–10 text-inspected; exact IPA glyphs/glosses and independent page-image verification remain open. No Avasin vowel graphemes approved.


## 2026-12-07 — Page-image audit of Nurabadi vowel system, Tables 7–29 and Appendix note

The publicly available author-uploaded PDF was opened directly and page images were inspected for the abstract/inventory, Tables 7–10, later contrast tables, and the conclusion/appendix note. This supersedes the earlier weaker statement that only extracted text was available for Tables 7–10.

### Directly checked from PDF page images

- The abstract page (internal PDF page 0; journal printed page 163) visibly gives the four groups and 16 contrastive simple-vowel units. The grouped notation is:
  - back rounded: /u, ɔː, ɔ, ɑː, ɑ/;
  - front spread: /i, Iː, I, ɛ, aː, a/ (the abstract's exact glyph for the long high/front vowel should be preserved from the PDF; some text layers render it as capital I);
  - front rounded: /y, øː, ø/;
  - central: /ə, ɜ/.
- Tables 7–8 are visibly present on the PDF page corresponding to journal p.171–172: Table 7 repeats the open-syllable four-way contrast set /sɔ, sø, sɛ, sɑ/; Table 8 gives a closed-syllable comparison among /ɑ, a, u/ with forms visually rendered as /qɑp/, /qap/, /qup/.
- Tables 9–10 are visually verified on the same PDF page: /dɑː/ ‘mother’ versus /dɑ/ ‘gave’; /ʎɑːf/ ‘bedding/bed’ versus /ʎɑf/ ‘flood’. These support the paper's claim that duration can be contrastive.
- Tables 11–14 are visible in the following pages and compare central vowels /ə/ and /ɜ/ with rounded/back and front vowels.
- Tables 15–19 are visible on the pages corresponding to printed pp.174–175. Table 17 contrasts a short and long front vowel in /ʧɛn/ versus /ʧɛːn/ (glosses in Persian: ‘row/line’ and ‘going’); the precise vowel glyph differs between the abstract's chart and the body text extraction, so do not silently harmonize the transcription.
- Tables 20–24 are visible on the pages corresponding to printed pp.176–177, including word-initial /a, ɛ, ɑ/ contrasts; final-vowel contrasts such as /da, dɑː, du, dū, dē, dø, di/; and /tal/ versus /taːl/ and /vaɾ/ versus /vaːɾ/ for length.
- Tables 25–29 are visible on the pages corresponding to printed pp.178–179, including contrasts among /y, u, ø, ɛ, ɔ, ɑ/ and the long /øː/ contrasts. Table 29 includes /nør/ versus /nøːr/ and further contrasts with /nɛr/ and /naːr/.
- The article conclusion restates the four groups and explicitly lists long vowels /ɔː, ɛː, øː, ɑː, aː/ as participating in the system's distinctive length contrasts. This list should be checked against the abstract and chart before creating a normalized phoneme table because the abstract/body use inconsistent or unstable symbols for one front-vowel length contrast.

### Important appendix correction: no diphthongs claimed for Nurabadi

The PDF's footnote 3 (printed p.182) explicitly states that the study finds **no compound vowels/diphthongs in the Nurabadi variety**. It discusses forms such as /əw/ (‘he’) as potentially analyzable as two separate phonemes, /ə/ plus consonantal /w/, rather than a diphthong. This is the authors' analysis for the Nurabadi data. Do not attribute Kuhdasht's abstract-level “six compound vowels” or Harsini's “diphthong-like sequences” to Nurabadi.

### Internal source inconsistency and limits

- The abstract, vowel chart, body discussion and conclusion are not perfectly consistent in the exact IPA glyph used for at least one front vowel/length pair. Text extraction further corrupts some glyphs. The 16-unit total and the four broad groups are clear, but a diplomatic transcription of every symbol needs a final specialist review against the original typography and preferably the authors.
- Some tables reuse earlier word sets (notably Tables 5 and 7); do not count repeated forms as independent new minimal pairs.
- The Persian glosses in the tables are legible in the page images, but any learner-facing Laki gloss/translation still needs separate native-speaker review. Do not infer a full semantic field from a single Persian gloss.
- The study's method (printed p.166) says it uses library and field research and the linguistic knowledge of one author, a native Nurabadi speaker, in comparison with Standard Written Persian. It does not report a clear multi-speaker sample size or instrumental acoustic measurement protocol in the method section inspected.
- Journal citation pagination is pp.147–166; the uploaded PDF's internal printed pagination is pp.163–182. Cite the journal pagination in the bibliography and identify table/section/page with the internal-PDF discrepancy noted.

### Course decision

1. Nurabadi evidence is now **page-image checked for the abstract and Tables 7–29**, including the major length contrasts. It is not merely abstract-level or text-extraction-only.
2. Keep the 16 as contrastive vowel units in the authors' analysis, not 16 distinct vowel qualities.
3. Keep the front long-vowel IPA notation flagged for editorial verification; do not normalize it into the Avasin alphabet.
4. Record the authors' explicit no-diphthong analysis for Nurabadi, while keeping Kuhdasht's six “compound vowels” and Harsini's diphthong-like sequences as separate source-specific descriptions.
5. The article provides no audio corpus or acoustic dataset in this paper that would let the course independently reproduce the vowel measurements. Do not claim that listening/acoustic validation has been completed.

### Sources checked

- Full-text author-uploaded PDF: https://www.researchgate.net/profile/Mahinnaz-Mirdehghan-Farashah/publication/388728773_A_Comparative_descriptive_analysis_of_simple_vowels_in_Laki_Nurabadi_and_Persian/links/67a3bbf9207c0c20fa79bfae/A-Comparative-descriptive-analysis-of-simple-vowels-in-Laki-Nurabadi-and-Persian.pdf
- PDF page images inspected: abstract/inventory (internal p.0), Tables 7–10 (internal pp.8–9), Tables 11–29 (internal pp.9–16), conclusion and Appendix note (internal pp.16–18).

Audit status: page-image checked abstract and Tables 7–29; Nurabadi's no-diphthong note verified; exact IPA inconsistency for a front vowel-length symbol remains flagged. No Avasin grapheme inventory approved.


## 2026-12-07 — Harsini primary audio corpus identified and evidence plan updated

A separate University of Bamberg research-data record was located for Belelli's Harsini documentation. It confirms that the associated corpus contains WAV sound files and PDF transcriptions for seven texts recorded in Harsin between 10 January and 27 February 2014. The record identifies the resource as a supplement to Belelli (2021), not as a separate dialect survey.

### What this adds

- The Harsini vowel description in Belelli (2021) is accompanied by a traceable primary speech corpus, rather than only a secondary inventory table.
- The corpus is geographically and socially bounded: seven texts, recorded in Harsin over a short period. It must not be described as representative of every Laki variety or all Harsini speakers.
- The existence of WAV files does not mean they have been downloaded, listened to, segmented, or acoustically measured in this project. Those tasks remain outstanding.
- The corpus transcription PDFs can be used to locate candidate lexical items and align them with audio, subject to checking the original transcription conventions and the relevant recording.
- Any future listening notes should record text ID, speaker ID where documented, timestamp/segment, transcription as published, audible realization, gloss, and confidence. Do not silently substitute Avasin spelling for the source transcription.

### Controlled next step for the Harsini pilot

1. Obtain the corpus overview and transcription PDFs from the Bamberg record; inspect the corpus metadata before selecting examples.
2. Select a small set of vowel examples already discussed in Belelli §2.2, including potential minimal/near-minimal pairs.
3. Locate each form in the corresponding WAV file and note exact time boundaries; if no alignment is available, mark it as manually located.
4. Compare the source's phonemic analysis with the audible token without assuming that one token proves a phonemic contrast.
5. Keep acoustic measurements (e.g. duration/formants) separate from auditory judgments; do not report measurements unless performed on the actual WAV files with reproducible settings.
6. Only after this evidence review should Course 1 decide whether to teach a contrast as a core Harsini phonological feature or as a phonetic tendency/variation.

### Source

Belelli, Sara. 2021. *The Laki variety of Harsin: Corpus and sound files*. Bamberg: University of Bamberg. DOI: 10.48564/unibafd-53x0k-zxv69. Research-data record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69. The record describes seven texts, WAV audio and PDF transcriptions, recorded in Harsin from 10 January to 27 February 2014.

Audit status: Harsini audio corpus and transcription resource located and bibliographically verified; no audio file has yet been downloaded, listened to, segmented or acoustically analyzed in this project.


## 2026-12-07 — Harsini corpus metadata and recording-method verification

A fresh check of the University of Bamberg dataset record and Belelli's open dissertation provides more precise information than the initial corpus-discovery note.

### Repository metadata (direct record check)

The Bamberg record identifies the resource as an open dataset and lists:
- laki-harsin_all-texts.pdf — 1.4 MB;
- laki-harsin_audio-files.zip — 514.0 MB;
- laki-harsin_corpus-overview.pdf — 132.2 kB.
The record describes seven Harsini texts recorded in Harsin from 10 January to 27 February 2014. The record's total listed file payload is 515.5 MB. This verifies availability and file naming, not that the files have been retrieved or listened to in this project.

### Recording and transcription method (dissertation text)

Belelli reports that recordings were made as linear WAV at 44 kHz using an Olympus LS-11 recorder with built-in microphones. Recording interactions were conducted in Persian; the researcher attempted to minimize intervention, while acknowledging sporadic Persian code-mixing and code-switching. Seven texts were selected based on content, recording quality and fluency, with a total duration of 58 minutes and 53 seconds. Rough transcription and English translation were produced in situ; uncertain passages were later checked with native speakers. Audio processing included noise reduction, removal of unmeaningful silences and volume adjustment. A consistent Latin-script transcription system was then developed and the texts entered into FLEx.

### Implications for phonology teaching and audio validation

- This is a valuable documented speech sample, but it is a small, selected corpus of seven texts rather than a balanced sociolinguistic sample.
- The recording format and nominal sample rate are known. However, the source does not establish in the inspected methods section that all files are untouched raw recordings; it explicitly reports audio processing. Preserve the published WAV as the corpus source and document any derived/filtered copy separately.
- The total 58:53 duration is corpus-level duration, not 58:53 of isolated vowel tokens or controlled elicitation.
- Because Persian was used in researcher–consultant interaction and occasional code-switching is reported, candidate Laki examples must be checked in context; code-switched tokens should not be used as evidence for Laki phonemic contrasts without justification.
- In-situ rough transcription and later native-speaker checking are valuable, but the transcription must still be aligned to the corresponding audio before it is treated as an exact pronunciation model.
- The corpus can support a careful Harsini pilot and example verification; it cannot by itself justify a universal Laki inventory or an Avasin-wide spelling decision.

### Download/access status in this project

The public record exposes preview/download controls and exact file names. An attempted direct retrieval of the 1.4 MB PDF through the available download route was not successful in this working session. No claim is made that the overview PDF, text PDF or 514 MB audio archive has been downloaded. The next concrete step is to retrieve the overview PDF through the record's preview/download interface, inspect its text list and speaker metadata, then obtain only the relevant audio files rather than downloading the full archive without a selection plan.

### Sources

- University of Bamberg, FD-Repo dataset record, “The Laki variety of Harsin,” DOI 10.48564/unibafd-53x0k-zxv69. Record lists the overview PDF, texts PDF and audio ZIP, with file sizes and dates: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, methodology section on recordings and text selection. Open dissertation record: https://unora.unior.it/handle/11574/204065
- Book PDF text search result showing the recording setup, duration and selection procedure: https://fis.uni-bamberg.de/server/api/core/bitstreams/78dfee78-f166-440d-86ca-efb2b0001faa/content

Audit status: corpus metadata and recording method checked against institutional record and dissertation; no corpus files downloaded or audio analyzed yet.


## 2026-12-07 — Text-level metadata recovered from Belelli (2021), Table 15

The full text of Belelli (2021) is now searchable at an accessible author-hosted copy. Table 15 (printed p.227; book PDF page around 228) gives the exact seven-text synopsis. This provides a concrete sampling frame for the Harsini pilot.

| Text | Title | Speaker(s) | Sex/age as reported | Genre | Duration |
|---|---|---|---|---|---|
| 1 | Nameyna (The felt-made girl) | M.G. / S.S. (version 1) | F/50; F/62 | Tale of magic | 10:00 |
| 2 | Čuwīna (The wooden girl) | F.P. | F/46 | Tale of magic (version 2) | 10:11 |
| 3 | Šü kačaɫ (The bald groom) | S.S. | F/62 | Tale of magic | 04:45 |
| 4 | Mā(h) pīšānī (Moon-forehead) | S.S. | F/62 | Tale of magic | 09:30 |
| 5 | Mardi xīyāɫpardāz (The daydreamer) | M.J. | M/50 | Anecdote/joke | 04:26 |
| 6 | Žin līva (The crazy wife) | M.J. | M/50 | Anecdote/joke | 14:17 |
| 7 | Mīmī nařadö (The demonic aunt) | M.G. | F/50 | Tale of magic | 05:44 |
| | Total | | | | 58:53 |

### Metadata interpretation and limits

- Table 15 reports four speaker identifiers across the seven texts: M.G. (female, 50), S.S. (female, 62), F.P. (female, 46), and M.J. (male, 50). These are the metadata values as printed in the book; do not infer a larger sample size from the seven texts.
- Text 1 includes more than one consultant; Belelli says speaker initials are marked per utterance only in this text. Therefore the Text 1 recording must be handled turn-by-turn rather than treated as one speaker's uninterrupted sample.
- The fieldwork discussion says Texts 1, 3, 4 and 7 were collected during home visits; Texts 5 and 6 were recorded during the second visit at the Jahānbakhshi family home. The book identifies the principal consultant for Text 1 as M.G., originally from the rural village of Parive and resident in Harsin after marriage; Text 2's consultant F.P. is native to Harsin. Texts 1 and 7 therefore should be labelled with speaker origin/residence distinctions where relevant, not simply assumed to represent only city-born Harsin speakers.
- The seven texts are predominantly traditional narratives and folktales, mostly monologues. Belelli explicitly notes the lack of everyday conversations, broadcasts and descriptions of real-life events/customs/crafts, and warns that this typological uniformity can bias lexical coverage and provide only a partial image of the language.
- Belelli also explicitly states that the transcription and phonological description relied primarily on her own auditory discrimination, and that adequate acoustic analysis was lacking. Future laboratory measurements and/or checks with trained native speakers were proposed. This independently confirms that our project must not describe the published inventory as acoustically validated.
- The text units use identifiers such as [1:12] and each has a corresponding audio start-time reference. This gives a traceable route for locating candidate tokens once the relevant WAVs are retrieved. The transcriptions are described as broadly phonemic with some motivated phonetic rendering; unresolved sound issues may remain.

### Controlled token selection plan (updated)

1. Begin with Text 2 (single Harsin-native consultant F.P., 10:11) and Texts 3–4 (same S.S., 62, 14:15 combined) to compare repeated speaker tokens across different narrative contexts.
2. Use Texts 5–6 (same male speaker M.J., 50, 18:43 combined) as a limited gender/speaker comparison, not as a balanced sociolinguistic sample.
3. Treat Texts 1 and 7 (M.G., 50, from Parive/resident Harsin) as a separate origin/residence annotation group; Text 1 also has a second consultant S.S.
4. First verify the overview and audio file naming, then locate forms by text paragraph ID and the printed audio start-time markers. Record a timestamp range for every selected token.
5. Exclude or separately flag Persian code-switching, unclear speech, overlap, and processed/edited segments. Do not treat narrative tokens as minimal pairs unless the phonological and semantic evidence independently supports that analysis.

### Source

Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. Bamberg Studies in Kurdish Linguistics 2. Table 15, p.227; §§1.5–1.6, pp.33–37; §5.1, pp.227–228. Accessible text: https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon. Relevant source lines in web extraction include the table synopsis, annotation/audio timestamp conventions, and explicit discussion of corpus limitations.

Audit status: all seven text titles, speaker labels, reported sex/age, genre and duration transcribed from Table 15; corpus limitations and annotation-time linkage checked in the book text. Actual corpus audio remains not downloaded/listened to in this session.


## 2026-12-07 — Bamberg corpus DOI cross-reference and current access hub

A further source check found that the University of Bamberg's 2026 language/corpus hub lists the Harsin Laki corpus under DOI 10.48564/unibafd-5ny05-56352. The same hub explicitly says it is an access hub and should not itself be cited; it directs users to the resource DOI. The previously documented FD-Repo record remains accessible under DOI 10.48564/unibafd-53x0k-zxv69 and still exposes the actual files and their checksums/sizes.

This should be recorded as a DOI/access-route cross-reference, not as evidence that the underlying corpus has been expanded or replaced:
- Hub page, data as of 2026-12-04: lists “The Laki variety of Harsin (2021)” and DOI 10.48564/unibafd-5ny05-56352.
- Existing dataset record: DOI 10.48564/unibafd-53x0k-zxv69, Published 2021, Version v1; seven Harsin texts; files listed as laki-harsin_all-texts.pdf (1.4 MB), laki-harsin_audio-files.zip (514.0 MB), and laki-harsin_corpus-overview.pdf (132.2 kB).
- The old dataset record reports creation/modification on 2025-07-25. Its current file list and checksums remain visible.
- Direct resolution of the 5ny05 DOI could not be independently inspected in this session. Therefore do not assume it is a new corpus version, nor assume the old file URLs are obsolete. Verify the destination before changing citation practice or download links.

Preferred workflow: cite Belelli (2021) and the dataset-specific record that exposes the files; optionally include the hub as a discovery route, not as the primary dataset citation. Do not cite the hub record directly, in accordance with its own instruction.

Sources checked:
- Bamberg corpus hub, “Language and corpus resources of the Dept. of General Linguistics,” lines 54–62 and 85–90, data as of 2026-12-04: https://extern.fis.uni-bamberg.de/en/entities/researchdata/a32bba66-44ea-4a4b-aaff-92e00d7b32c8/
- Dataset-specific FD-Repo record, DOI 10.48564/unibafd-53x0k-zxv69, lines 0–30 and 58–108: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

Audit status: DOI cross-reference documented; direct destination of the 5ny05 DOI not verified; no corpus files downloaded and no audio analyzed.


## 2026-12-07 — Recheck of Harsin corpus access identifiers

A fresh check confirms two distinct official records/routes:
- The dataset-specific FD-Repo record remains available at DOI 10.48564/unibafd-53x0k-zxv69. It identifies the 2021 Harsin Laki corpus, seven recorded texts, and lists the three files with sizes and MD5 checksums.
- The University of Bamberg's current language/corpus hub lists the same named 2021 resource under DOI 10.48564/unibafd-5ny05-56352.
- The hub description repeats the same seven-text recording window and Harsin location. This supports that the hub entry refers to the same corpus resource, but does not establish that the file payloads are byte-identical or that the new DOI resolves to an updated dataset.
- A direct attempt to open https://doi.org/10.48564/unibafd-5ny05-56352 failed in the current web retrieval environment. Therefore the destination, file manifest, checksums, and version of the new DOI remain unverified.

Verified file list on the older dataset-specific record:
1. laki-harsin_corpus-overview.pdf — 132.2 kB; MD5 509d35231cc04a212007f17972550160
2. laki-harsin_all-texts.pdf — 1.4 MB; MD5 c24f6468370b2204cfe4fd5a48f1722b
3. laki-harsin_audio-files.zip — 514.0 MB; MD5 04e40f0909c669c787340b944cc41f5c

Operational conclusion: keep the old dataset-specific record as the verified file citation until the new DOI's destination is manually or technically confirmed. Do not call the new DOI a new corpus version. Do not claim any files have been downloaded or listened to. The overview PDF retrieval and audio analysis remain pending.

Sources checked:
- Dataset-specific record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Current Bamberg language/corpus hub: https://extern.fis.uni-bamberg.de/en/entities/researchdata/a32bba66-44ea-4a4b-aaff-92e00d7b32c8/
- Direct DOI resolution attempt: https://doi.org/10.48564/unibafd-5ny05-56352 (not accessible in this retrieval session).

Audit status: old record and file manifest rechecked; hub DOI confirmed as listed; new DOI destination not verified; no file download or audio analysis.


## 2026-12-07 — Text 2 selected as the first Harsini audio-alignment pilot

The full book text for Belelli (2021), Chapter 5, was rechecked. Text 2, **Čuwīna** (“The wooden girl”), is the best first pilot among the seven texts for a single-speaker alignment exercise:
- Recorded in Harsin on 24 January 2014.
- Consultant F.P., female, age 46 as reported; native to Harsin and resident in the city at recording time; elementary education.
- Recorded in a relative's private home in Harsin.
- Genre: tale of magic.
- Duration in Table 15: 10:11.
- Unlike Text 1, the book does not report multiple consultants alternating in Text 2. This makes it operationally simpler for a first speaker-consistent sample, though it remains one speaker and one narrative.

### Verified text-to-audio anchors

The printed transcription identifies each annotation unit by text number and paragraph number, and gives the corresponding audio start time in parentheses. The beginning of Text 2 is now verified in the book text:
- [2:1] 00:00
- [2:2] 00:05
- [2:3] 00:09
- [2:4] 00:17
- [2:5] 00:26
- [2:6] 00:31
- [2:7] 00:33
- [2:8] 00:37
- [2:9] 00:42
- [2:10] 00:51
- [2:11] 00:57

These are paragraph start times, not exact word-level boundaries. Do not treat them as precise vowel-token intervals. For acoustic measurement, each candidate word must be located in the corresponding WAV and its actual onset/offset measured; surrounding context and speaker turns must be preserved.

### Why Text 2 is first, not the whole corpus

Text 2 is selected because it is a single-consultant Harsin-native recording with clear introductory metadata and timestamped annotation units. It is not representative of all Laki, and it does not provide a controlled elicitation design. Initial pilot should:
1. retrieve only the relevant audio asset after verifying the corpus archive's internal filename mapping;
2. locate the first 11 timestamped units;
3. exclude code-switching, unclear strings and non-native speech if any occur;
4. select repeated candidate vowel environments only after listening and checking the transcription;
5. record WAV filename, time range, orthographic/transcription form, gloss, environment, and confidence for each token.

### Access identifier correction

The current FD-Repo hub page (published 7 June 2026) is explicitly an access hub and says not to cite the hub itself. It lists Harsin under DOI 10.48564/unibafd-5ny05-56352, but clicking that DOI was inaccessible in this session. The older dataset-specific record remains directly accessible at DOI 10.48564/unibafd-53x0k-zxv69 and exposes the three files and checksums. Thus the new DOI is confirmed as a hub-listed access identifier only; its destination and file payload are still unverified. Do not describe the old record as superseded.

Sources:
- Belelli 2021, Chapter 5, Text 2, printed pp.253–255 onward; online text extraction: https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
- Belelli 2021, Table 15, printed p.227; Text 2 metadata and duration.
- FD-Repo hub, published 2026-06-07, lines 13–15 and 36–42: https://fd-repo.uni-bamberg.de/records/gwpts-v7x40
- Dataset-specific FD-Repo record, lines 11–30: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

Audit status: Text 2 metadata and first 11 paragraph start times verified against book text; exact word boundaries, WAV filename mapping, audio download and listening remain pending.


## Text 2 (Čuwīna) — continuation of transcript audit, 2026-12-07

### Newly verified paragraph anchors [2:48]–[2:60]

The full searchable text of Belelli (2021), Chapter 5, Text 2, was reopened and checked at printed pp.260–263. The following are paragraph-start timestamps, not word-level boundaries:

| Unit | Start |
|---|---:|
| [2:48] | 03:34 |
| [2:49] | 03:41 |
| [2:50] | 03:46 |
| [2:51] | 03:50 |
| [2:52] | 03:54 |
| [2:53] | 04:01 |
| [2:54] | 04:06 |
| [2:55] | 04:13 |
| [2:56] | 04:24 |
| [2:57] | 04:27 |
| [2:58] | 04:32 |
| [2:59] | 04:39 |
| [2:60] | 04:43 |

These values were checked against the text's parenthetical timestamps and paragraph identifiers. See Belelli 2021, printed pp.260–263, online full text:
https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon

### Candidate lexical forms for later audio verification

The following are transcription-based candidates from [2:48]–[2:60], not yet verified by listening to the WAV:

- [2:48] `pišīe`, `kala`
- [2:49] `duwāra`, `möwsetea`
- [2:50] `nāzīlīnāzān`
- [2:51] `duru`
- [2:52] `xwiškilam`
- [2:53] `č(ih)el`
- [2:56] `ru(ž)`
- [2:57] `šīša`
- [2:58] `āxar`
- [2:59] `hözča`
- [2:60] `nīya`

Use these only as candidate tokens; do not infer vowel phoneme status from orthographic symbols alone. The transcription table in Belelli's Table 1 maps `ī` to [i], `i` to [ɘ], `e` to [e], `a` to [a], `ā` to [ɑ], `o` to [o], `ö` to [ø], `u` to [u], and `ü` to [y]. The author explicitly describes the transcription as provisional and notes that further research is needed to settle issues. Therefore, preserve this mapping when citing the book, but label it as Belelli's Harsini transcription convention, not as an Avasin orthographic standard.

### Correction to earlier candidate notes

A previous working note used [ɪ] as a shorthand for the book's `i`. That is not the mapping in Belelli's Table 1. The book maps `i` to [ɘ]. Replace any such [ɪ] shorthand in this Text 2 audit with [ɘ] when referring to Belelli's convention. This correction is limited to the transcription key; it does not assert an acoustic realization independently measured from the recording.

### Evidence boundary and remaining tasks

- Verified: Text 2 metadata; printed transcription; paragraph IDs and paragraph-start timestamps through [2:60]; Table 1 transcription-symbol mapping.
- Not verified: ZIP internal filename corresponding to Text 2; WAV download; playback/listening; exact word onsets/offsets; acoustic formant or duration measurements; speaker-level acoustic claims.
- Next: obtain the corpus ZIP or individual Text 2 WAV, identify the matching recording from the corpus manifest, listen to the relevant intervals, then annotate word boundaries and confidence. Do not treat paragraph timestamps as word boundaries.


## Text 2 (Čuwīna) — complete transcript audit through [2:107], 2026-12-07

### Paragraph-start anchors [2:61]–[2:107]

Checked directly against Belelli (2021), Chapter 5, Text 2, printed pp.263–271. These are paragraph/annotation-unit start times, not word boundaries:

| Unit | Start |
|---|---:|
| [2:61] | 04:50 |
| [2:62] | 04:58 |
| [2:63] | 05:06 |
| [2:64] | 05:15 |
| [2:65] | 05:22 |
| [2:66] | 05:29 |
| [2:67] | 05:46 |
| [2:68] | 05:51 |
| [2:69] | 05:58 |
| [2:70] | 06:04 |
| [2:71] | 06:07 |
| [2:72] | 06:21 |
| [2:73] | 06:30 |
| [2:74] | 06:39 |
| [2:75] | 06:44 |
| [2:76] | 06:50 |
| [2:77] | 06:58 |
| [2:78] | 07:00 |
| [2:79] | 07:08 |
| [2:80] | no separate parenthetical start time visible in the printed extraction |
| [2:81] | 07:24 |
| [2:82] | 07:28 |
| [2:83] | 07:33 |
| [2:84] | 07:37 |
| [2:85] | 07:46 |
| [2:86] | 07:52 |
| [2:87] | 07:58 |
| [2:88] | 08:07 |
| [2:89] | 08:13 |
| [2:90] | 08:16 |
| [2:91] | 08:24 |
| [2:92] | 08:29 |
| [2:93] | 08:36 |
| [2:94] | 08:43 |
| [2:95] | 08:51 |
| [2:96] | 08:55 |
| [2:97] | 09:00 |
| [2:98] | 09:02 |
| [2:99] | 09:05 |
| [2:100] | 09:14 |
| [2:101] | 09:22 |
| [2:102] | 09:27 |
| [2:103] | 09:30 |
| [2:104] | 09:39 |
| [2:105] | 09:46 |
| [2:106] | 09:49 |
| [2:107] | 10:00 |

Source: Belelli 2021, Chapter 5, Text 2, printed pp.263–271, searchable full text:
https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
The author states that each annotation unit corresponds to a section of the audio file and gives the start time in minutes and seconds; segmentation is based mainly on semantic cues and speech pauses. This is still paragraph-level alignment, not word-level alignment.

### Candidate tokens from the continuation (transcription-only)

The following tokens are useful for a future listening pass. They are not yet confirmed against audio:

- [2:61]: `nöw(i)tī`, `šīša ʕomrima`, `alʔān`, `movāzibat=yān=a`, `kas`
- [2:62]–[2:63]: `wižim`, `nīšānī`, `šīša ʕomrim`, `hā`, `fāmīlīš`
- [2:64]–[2:66]: `yawāšīž`, `kwilyāna`, `tüta`, `āsimān`, `āzāda`
- [2:67]–[2:70]: `zargara`, `najjāra`, `lebāse`, `taɫā`
- [2:71]–[2:76]: `čuwīna`, `jaʕba`, `āvi řavāna`, `pādišā`
- [2:77]–[2:80]: `badbaxtim`, `ismim`, `čuwīnea`
- [2:81]–[2:88]: `ʕarusīa`, `lebās`, `taɫāʔī`, `maqrib`, `mašriqa`
- [2:89]–[2:96]: `sardār`, `angoštarīšī`, `birsāq`, `qašaŋ`
- [2:97]–[2:103]: `bargašta`, `xwiš(h)āɫ`, `čuwīnīka`, `dögila`, `dasea`
- [2:104]–[2:107]: `dāstān`, `taʕrīfa`, `atrāfīān`, `xwiš(h)āɫī`

These forms should not be used as evidence for vowel contrasts without considering morphology, stress, coarticulation, possible Persian/Arabic loan origin, and the author's transcription notes. The author explicitly marks some passages as unclear/tentative (e.g. [2:64], [2:65], [2:71], [2:85], [2:90], [2:91], [2:96], [2:106]); exclude uncertain material from a clean phonetic sample unless independently resolved.

### End of Text 2 and duration check

The narrative concludes at [2:107], whose start time is 10:00. Table 15 gives Text 2 a duration of 10:11. This is consistent with the final paragraph beginning near the end of the recording; it does not provide a precise end boundary for the final words.

### Evidence correction / scope

- The earlier audit's candidate list through [2:60] is retained as transcription-derived, not audio-confirmed.
- The printed transcript confirms paragraph anchors from [2:1] through [2:107] with one unmarked individual start time at [2:80] in the extracted text.
- The source's Table 1 mapping remains the authority for interpreting its romanization: `ī` [i], `i` [ɘ], `e` [e], `a` [a], `ā` [ɑ], `o` [o], `ö` [ø], `u` [u], `ü` [y].
- The source itself describes its transcription as provisional; some vowel coarticulation/coalescence is not analytically represented. Do not equate every printed vowel letter with a stable phonemic contrast or measured acoustic target.
- No WAV has been downloaded or listened to in this session. No word-level timestamps, F1/F2 values, vowel durations, or acoustic measurements have been produced.

### Next operational step

Use the corpus access page and manifest to identify the WAV corresponding to Text 2, then listen around the paragraph anchors above. Only after matching the file should word onsets/offsets and acoustic measurements be added. If the archive's naming scheme cannot be resolved from its manifest, do not infer a filename from the story title.


## Corpus access migration check — 2026-12-07

A fresh check of the University of Bamberg's former Multi-CAST resource location found an explicit migration notice: “THE BAMBERG LANGUAGE CORPORA HAVE MOVED!” The notice lists the Laki of Harsin corpus (Belelli 2021) under the new University of Bamberg DOI:

- New access identifier: https://doi.org/10.48564/unibafd-5ny05-56352
- The migration notice lists no Zenodo DOI yet (shown as TBA).
- The same notice is served from the former Multi-CAST host and states that corpus resources have moved.

The old dataset-specific record remains accessible:
https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
It still lists:
- `laki-harsin_all-texts.pdf` (1.4 MB; MD5 c24f6468370b2204cfe4fd5a48f1722b)
- `laki-harsin_audio-files.zip` (514.0 MB; MD5 04e40f0909c669c787340b944cc41f5c)
- `laki-harsin_corpus-overview.pdf` (132.2 kB; MD5 509d35231cc04a212007f17972550160)

However, the old record's download endpoint and PDF preview did not yield file bytes in this session, and the new DOI destination was not retrievable through the available browser. Therefore:
- The migration to the new DOI is confirmed by the University of Bamberg migration notice.
- The new record's current file manifest, version, checksums and direct download links remain unverified.
- Do not assume the old record is deleted or that its file payload has changed.
- Do not claim that the 514 MB archive has been downloaded or inspected.

Useful sources:
- Old dataset-specific FD-Repo record and file manifest: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Migration notice on the former Multi-CAST host: https://multicast.aspra.uni-bamberg.de/data/docs/corpora/translated-texts/jinghpaw/mc_jinghpaw_translated-texts.pdf
- Bamberg corpus access hub (metadata-only; do not cite as a dataset record): https://fd-repo.uni-bamberg.de/records/gwpts-v7x40

Next: resolve the new DOI from the migration notice, inspect its current manifest and identify whether Text 2's audio is supplied individually or only in the archive. Match it using the official overview/manifest, not an inferred filename.


## Text 2 audio provenance and retrieval lead — 2026-12-07

A fresh full-text search of Belelli (2021) confirmed the dissertation's statement that the corpus sound files were made available online through the former Multi-CAST Kurdish resources page:
https://multicast.aspra.uni-bamberg.de/resources/kurdish/#laki

The dissertation also states that the recordings were made in linear WAV format at 44 kHz using an Olympus LS-11 recorder with built-in microphones. This describes the recording setup generally; it does not identify the individual WAV filename for Text 2 or prove the archive's current technical properties.

The official old FD-Repo record was opened directly and its file links inspected:
https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Link 7: `laki-harsin_audio-files.zip` (514.0 MB), MD5 `04e40f0909c669c787340b944cc41f5c`
- Link 9: `laki-harsin_corpus-overview.pdf` (132.2 kB), MD5 `509d35231cc04a212007f17972550160`
- Link 5: `laki-harsin_all-texts.pdf` (1.4 MB), MD5 `c24f6468370b2204cfe4fd5a48f1722b`

The corpus overview PDF preview was opened but did not expose document text or file metadata in the browser session. The direct download URL for the overview PDF was also inaccessible to the available download client. No archive or audio bytes were retrieved.

Important distinction: the dissertation's former Multi-CAST URL is a retrieval lead, not proof that the old URL still serves the audio after the 2026 corpus migration. The current Bamberg hub lists the new DOI 10.48564/unibafd-5ny05-56352 and explicitly describes the corpus as containing sound files and transcriptions, but the new DOI record's file manifest is not yet visible to the current retrieval tools.

Sources:
- Belelli 2021 full text, research methods and recording setup; Text 2 metadata and Table 15: https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
- FD-Repo old dataset record and exact file links/checksums: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Current Bamberg access hub, Laki of Harsin DOI and corpus description: https://fd-repo.uni-bamberg.de/records/gwpts-v7x40

Next retrieval attempt should resolve the new DOI's file manifest or obtain the 514 MB archive from the repository. Verify the archive checksum before extraction; then inspect its directory listing and identify the Text 2 WAV using the official overview/transcript metadata. Do not infer the filename from the narrative title.


## 2026-12-07 — Final recheck of the current Bamberg access hub

The current FD-Repo hub was opened again on 2026-12-07. It is explicitly marked as a **metadata-only access hub** and instructs readers not to cite the hub record directly. Its Laki entry identifies Sara Belelli's 2021 Harsin corpus, repeats the seven-text recording window (10 January–27 February 2014, Harsin), and lists DOI 10.48564/unibafd-5ny05-56352 as the University of Bamberg access identifier.

A direct attempt to open the corresponding FD-Repo record at `https://fd-repo.uni-bamberg.de/records/5ny05-56352`, and the DOI link itself, failed in this retrieval session. Thus the new record's file manifest, version, checksums and download links remain unverified. The older dataset-specific record at DOI 10.48564/unibafd-53x0k-zxv69 remains the only record inspected here that exposes concrete file names, sizes and checksums.

**Citation and retrieval decision:** retain the older dataset-specific record as the verifiable file-manifest reference for now; use the new DOI only as the hub-listed access identifier, not as evidence of a new corpus version or changed payload. Do not cite the metadata-only hub as the dataset itself. No files have been downloaded, extracted or listened to; the Text 2 WAV remains unidentified.

Sources checked on 2026-12-07:
- Current FD-Repo hub, published 2026-06-07, lines 0–15 and 36–42: https://fd-repo.uni-bamberg.de/records/gwpts-v7x40
- Old dataset-specific record and visible file manifest: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- New record direct URL (not accessible in this retrieval session): https://fd-repo.uni-bamberg.de/records/5ny05-56352

Audit status: current hub rechecked; new DOI destination still inaccessible; old file manifest remains the verifiable reference; no audio bytes obtained and no acoustic analysis performed.


## 2026-12-07 — Recheck of the live Bamberg FIS hub identifier

The University of Bamberg Research Information System (FIS) hub was opened directly. Its current page identifies the **hub itself** with DOI `10.48564/unibafd-83ck2-y1379` (lines 54–62), and explicitly says the hub is an access route and should not be cited directly. The Laki entry remains separately listed with DOI `10.48564/unibafd-5ny05-56352` (lines 85–90), describing the same seven Harsin texts and sound files/transcriptions.

This resolves a potential identifier confusion: `83ck2-y1379` is the collection hub DOI, whereas `5ny05-56352` is the Laki corpus DOI. A direct browser open of the Laki corpus record at `https://fd-repo.uni-bamberg.de/records/5ny05-56352` and its DOI resolver still fails in this session. The older dataset-specific record `53x0k-zxv69` remains the only directly inspectable record here with the exact three-file manifest and MD5 values.

Sources checked:
- Current Bamberg FIS hub, DOI at lines 54–62 and Laki entry at lines 85–90; data as of 2026-12-04: https://extern.fis.uni-bamberg.de/en/entities/researchdata/a32bba66-44ea-4a4b-aaff-92e00d7b32c8/
- Old dataset-specific record and file manifest: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Direct new corpus record URL (not accessible in this session): https://fd-repo.uni-bamberg.de/records/5ny05-56352

Audit status: hub-vs-corpus DOI distinction verified; new corpus record manifest still inaccessible; no WAV/archive bytes downloaded and no audio analyzed.


## 2026-12-07 — Structured metadata recheck of the Bamberg access hub

The official Bamberg FIS page exposes a machine-readable JSON representation of its hub record. That JSON independently confirms:
- the hub's own DOI is `10.48564/unibafd-83ck2-y1379`;
- the hub record's lastModified field is `2026-06-26T09:18:01.116+00:00`;
- the Laki Harsin entry describes seven recorded texts and repeats corpus DOI `10.48564/unibafd-5ny05-56352`;
- the Zenodo destination is still explicitly shown as `TBA`;
- the hub JSON contains no attached files (`"files": []`).

This is structured metadata for the **hub**, not the corpus record itself. It therefore does not reveal the corpus's current file manifest, download URLs, version history or checksums. The page itself says not to cite the hub as the resource record. The JSON is useful for auditability and to distinguish the hub's metadata from the linked corpus metadata, but it does not resolve audio access.

Official sources:
- Hub page: https://extern.fis.uni-bamberg.de/en/entities/researchdata/a32bba66-44ea-4a4b-aaff-92e00d7b32c8/
- Hub JSON: https://extern.fis.uni-bamberg.de/entities/researchdata/a32bba66-44ea-4a4b-aaff-92e00d7b32c8/item.json

Audit status unchanged: no audio bytes obtained, no local checksum, no archive extraction, no playback and no acoustic analysis.


## 2026-12-07 — Cross-check of the current FIS corpus entity and JSON

The current read-only FIS entity page for “The Laki variety of Harsin” (handle `uniba/116797`) explicitly displays the **older dataset DOI** `10.48564/unibafd-53x0k-zxv69`, cites Belelli 2021, and describes the seven-text WAV/PDF corpus. Its linked machine-readable JSON independently confirms the same DOI and handle, with `lastModified: 2026-08-13T14:12:09.306+00:00`. Crucially, this FIS JSON has `"files": []`; it is a metadata entity, not the file manifest.

The separate FD-Repo access hub (published June 7, 2026) lists the same corpus under DOI `10.48564/unibafd-5ny05-56352` and explicitly labels the Zenodo destination `TBA`. Its own instructions say not to cite the hub directly. Following the new DOI from the hub was inaccessible through this web retrieval session.

**Interpretation:** official sources currently expose two identifiers in two different records:
1. the FIS research-data entity / older dataset record: `53x0k-zxv69`;
2. the newer access-hub listing for the Laki resource: `5ny05-56352`.

The evidence does not establish whether the second DOI redirects to a replacement record, is an alias, or identifies a distinct repository record with identical files. Do not state that the old record was replaced, that the payload is unchanged, or that the new record has the old file manifest. The old FD-Repo record remains the only verified source for the published filenames, sizes and MD5 values.

Sources checked:
- FIS entity page: https://extern.fis.uni-bamberg.de/entities/researchdata/ec6e0cfa-a5e0-44bc-8172-be38374fd764/
- FIS entity JSON: https://extern.fis.uni-bamberg.de/entities/researchdata/ec6e0cfa-a5e0-44bc-8172-be38374fd764/item.json
- FD-Repo hub: https://fd-repo.uni-bamberg.de/records/gwpts-v7x40
- Old dataset-specific record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

No corpus audio bytes were obtained; no archive extraction, checksum verification, playback or acoustic analysis was performed.


## 2026-12-07 — Audio ZIP preview reveals exact Text 2 WAV filename

A new inspection step succeeded: opening the official FD-Repo **Preview** link for `laki-harsin_audio-files.zip` produced a directory listing of all seven WAV files. The listing explicitly contains:
- `laki-harsin_text-1.wav` — 105.9 MB
- `laki-harsin_text-2.wav` — 107.8 MB
- `laki-harsin_text-3.wav` — 50.4 MB
- `laki-harsin_text-4.wav` — 100.7 MB
- `laki-harsin_text-5.wav` — 47.1 MB
- `laki-harsin_text-6.wav` — 151.2 MB
- `laki-harsin_text-7.wav` — 60.7 MB

This confirms the exact archive member filename for the second corpus text: `laki-harsin_text-2.wav`. It matches the second text, “Čuwīna (The Wooden Girl),” identified in Belelli (2021). The preview establishes the archive's member names and displayed sizes, but it does not provide the WAV bytes or prove that this particular WAV was downloaded or listened to.

Official preview URL:
https://fd-repo.uni-bamberg.de/records/53x0k-zxv69/preview/laki-harsin_audio-files.zip?include_deleted=0

Source page: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

**Status update:** exact Text 2 filename is now verified from the official ZIP preview. Audio retrieval, local checksum validation, playback, acoustic measurements and word-level alignment remain outstanding.


## 2026-12-07 — Fresh main-branch activation baseline and corpus hosting status

A fresh read-only fetch of `main` reconfirmed the implementation boundary:
- `lessons/catalog.html` already contains the South Ring Laki choice (`data-language="laki"`) and the Laki label.
- `applyLanguageView(language)` still sets `showCatalog` only for `central-course` or `phonetics`. Therefore selecting Laki does not load a Laki lesson catalog; it falls through to the generic coming-soon message.
- `lessons/index.json` has no Laki catalog entry.
- `COURSE-REGISTRY.md` and `PROJECT-CONTINUITY.md` have no Laki course definitions.
- No production code was changed by this read-only audit.

A fresh search of the official Bamberg access-hub page again shows the Laki resource under DOI `10.48564/unibafd-5ny05-56352`, with the Zenodo field still `TBA`. This does not provide a second download mirror. The older dataset-specific record remains the only verified manifest source; the exact Text 2 archive member name was established from its ZIP preview, but the WAV bytes remain unavailable to this session.

**Next implementation gate:** do not activate the existing Laki selector until lesson text, dialect scope, source citations, and the two-course catalog structure are verified. The current state is research-only; no course page or lesson JSON was created from incomplete evidence.


## 2026-12-07 — Primary grammar source licensing and reuse conditions

The current University of Bamberg publication record for Sara Belelli's *The Laki variety of Harsin: grammar, texts, lexicon* confirms:
- DOI: `10.20378/irb-51703`
- Publisher: University of Bamberg Press, 2021
- Series: Bamberg Studies in Kurdish Linguistics 2
- Length: xiv + 516 pages
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)
- The official publication record links the research-data collection as `uniba/116797`.

The official University of Naples repository also exposes the book as an open-access PDF (listed at 5.74 MB) and repeats the corpus-audio resource pointer. This provides a stable source for lesson research and proper attribution. CC BY 4.0 permits reuse and adaptation subject to attribution, license notice/link, and indication of changes; it does not turn the author's Harsini description into a universal Laki standard.

**Curriculum handling:** cite Belelli (2021), include DOI and license, preserve dialect attribution (Harsin/Harsini), and clearly mark paraphrases, translations, adapted examples and any Avasin orthographic normalization as editorial changes. Do not copy the whole book or imply the author's provisional transcription is an accepted pan-Laki spelling norm.

Sources:
- Official Bamberg publication record: https://extern.fis.uni-bamberg.de/entities/publication/504e3859-755f-490b-a357-4c64b24719b3/
- Official University of Naples repository record and PDF: https://unora.unior.it/handle/11574/204065
- Publisher series record: https://www.uni-bamberg.de/ubp/verlagsprogramm/reihen/bamberg-studies-in-kurdish-linguistics/

The newer corpus DOI destination `10.48564/unibafd-5ny05-56352` remains inaccessible through this web retrieval session. No audio download or playback is claimed.


## 2026-12-07 — Comparative morphology paper and corpus-methods cross-check

Two primary academic sources were checked in full/at abstract-and-table level for curriculum planning.

### Belelli 2024 — nominal morphology
Sara Belelli, “Laki Nominal Morphology in Historical and Comparative Perspective,” *Studia Iranica* 53(1), 2024, pp. 7–37, DOI `10.2143/SI.53.1.3295459`. The publisher page confirms the bibliographic details and abstract. The study explicitly frames Laki nominal morphosyntax against historical retention, areal convergence and contact-induced change, including Southern Kurdish, Gorani-Hawrami and Northern Lori. This is an important warning against explaining every shared form as proof of direct genealogical affiliation.

Publisher page: https://poj.peeters-leuven.be/content.php?id=3295459&journal_code=SI&url=article

The full article download link is available from the publisher page, but this audit has only verified the publisher metadata and abstract; do not claim a full-text review. Detailed forms and analyses must be checked in the article before turning them into learner-facing rules.

### Ahmadi, Azin, Belelli & Anastasopoulos 2023 — corpus and orthography
Sina Ahmadi, Zahra Azin, Sara Belelli & Antonios Anastasopoulos, “Approaches to Corpus Creation for Low-Resource Language Technology: the Case of Southern Kurdish and Laki,” *Field Matters* (2023). Open PDF: https://aclanthology.org/2023.fieldmatters-1.7.pdf

Verified details:
- The paper describes the Harsini field corpus as seven traditional narratives (five folktales and two anecdotes), recorded as monologues from four speakers (three women and one man) native to Harsin or nearby Parive.
- It explicitly states that Laki has no standard writing system or orthography; Persian script and Kurdified scripts are optional rather than conventional.
- It describes Laki-Kermanshahi as an intermediate cluster between Southern Kurdish and Lorestani Laki, and notes a continuum from Sahne toward Harsin.
- It warns that Harsini and other Laki-Kermanshahi varieties share some traits with Southern Kurdish, while Harsini is morphologically/lexically closer to Laki proper than Sahne.
- Its comparative table reports Laki nominal forms including definite `-e, -ke`, plural `-ele`, indefinite `-ê, -î, -îk`, and indefinite plural `-el`; these are comparative table forms, not yet a verified universal paradigm and must be checked against the underlying dialect sources before teaching.
- It contrasts Laki-Kermanshahi features such as Harsini 2nd-person endings `-ī(t)/-ītin` with Laki proper `-ī(n)/-īnān, -īnō(n)`; 3rd-person plural clitic `=yān` with Laki proper `=ān, =ō(n)`; and the absence of agentivity marking in past transitive conjugation in Laki-Kermanshahi compared with Laki proper. These are comparative observations from the paper, not universal rules.
- The paper gives corpus statistics for seven Laki narratives: 6,340 tokens and 2,074 types. This is still a small, genre-restricted corpus.

**Curriculum consequence:** the two-course plan must not collapse Harsini/Laki-Kermanshahi and Laki proper into one undifferentiated paradigm. Each lesson must name the target variety, distinguish source-attested forms from comparison, and avoid treating optional script practices as an already standardized orthography. Avasin writing conventions must be presented as a pedagogical proposal unless independently validated by speaker-community practice.

Sources:
- 2023 paper, pp. 53–56 and corpus-methods section: https://aclanthology.org/2023.fieldmatters-1.7.pdf
- 2024 publisher abstract and bibliographic record: https://poj.peeters-leuven.be/content.php?id=3295459&journal_code=SI&url=article

Evidence limit: the 2023 paper was inspected through the open PDF text; the 2024 publisher abstract and record were checked, not the complete article text. No new audio retrieval, playback or acoustic analysis was performed.


## 2026-12-07 — Source-verified Harsini noun-phrase module

The open full text of Belelli (2021), Chapter 3, §3.1, was checked directly (printed pp. 71–88; PDF lines around 3735–4535). This supports a provisional sequence for the Harsini-specific part of Course 2.

### Source-attested structural facts
1. **Gender:** Harsini does not morphologically distinguish grammatical gender. Biological sex/gender can be expressed lexically, including lexical pairs and appositional nouns (§3.1.1, pp.71–72).
2. **Unmarked nouns:** the bare form is formally singular but can receive definite/indefinite or generic plural interpretations from discourse context (§3.1.2, pp.73–74). Do not teach “bare noun = always singular definite.”
3. **Definiteness:** stressed suffix `-a` marks a discourse-recoverable/known referent. After a noun ending in /ā/, the allomorph `-ka` is used. After /a/, the suffix can coalesce with the final vowel; the suffix is often omitted where context already identifies the referent. The author also reports a vocative use, and flags some uncertain edge cases (§3.1.3.1, pp.74–77).
4. **Indefiniteness/singularity:** unstressed `-e` and `-ī` occur, with no fully established distribution rule in the available data. `-īk` (or `-k` after /ī/) is commonly used before further suffixing material, though the author notes variation and exceptions. The quasi-article `ye` ‘one/a’ can occur before a noun phrase, often alongside an indefinite suffix (§3.1.3.2, pp.77–80).
5. **Plural:** stressed `-al` is the main plural suffix; allomorph `-l` occurs after /ā/ and /a/. A marginal `-el` occurs in limited corpus examples, especially with bound pronouns, but evidence is too small to formulate a reliable rule. Definite plural forms show interaction between plural and definite suffixes (§3.1.4, pp.80–83).
6. **Ezāfe and compounding:** the contents identify Ezāfe `=i` (§3.1.5.1, p.83) and a separate compound marker `=a` (§3.1.5.2, pp.85–86). The compound marker links a head noun with an attributive modifier; it must not be conflated with definite suffix `-a` or the separate demonstrative particle `=a`.
7. **Other NP particles:** relative particle `=ī` and demonstrative particle `=a` are treated separately (§3.1.6, pp.86–88).

### Critical distinctions for teaching
- Keep stress visible in the explanation: stressed definite `-á` versus unstressed indefinite suffixes.
- Distinguish suffix boundaries (`-`) from enclitic boundaries (`=`) in the scholarly examples; the author explicitly explains this notation in the transcription/glossing notes.
- Do not turn the author's tentative or low-frequency forms into categorical rules. In particular, the distribution of `-e/-ī`, `-īk`, `-el`, and the exceptional analyses around `-a` require a caution label.
- Keep the transcription symbols and their IPA values exactly as the book defines them; do not silently normalize them into Avasin orthography.
- Examples must retain their corpus/example IDs and dialect label Harsini; translations and any Avasin-script renderings must be separately marked as editorial adaptations.

### Proposed lesson architecture (planning only; not learner-facing copy)
- N1. Bare nouns, grammatical gender, and contextual number/definiteness.
- N2. Definite suffix `-a/-ka`, stress, vowel interaction, and vocative use.
- N3. Indefinite suffixes `-e/-ī/-īk` and quasi-article `ye`; documented variation and limits.
- N4. Plural `-al/-l`, restricted `-el`, and definite plural formation.
- N5. Ezāfe `=i` versus compound marker `=a`; structural contrast and examples.
- N6. Relative `=ī` and demonstrative `=a`; avoid homograph conflation.
- N7. Integrated noun-phrase reading using fully cited Harsini corpus examples.

Source: Sara Belelli (2021), *The Laki variety of Harsin: Grammar, texts, lexicon*, Chapter 3 §3.1, printed pp.71–88, DOI 10.20378/irb-51703. Open full text: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

Evidence limit: this module is a source-based course outline, not approved learner-facing lessons. It covers Harsini only; it is not a universal Laki paradigm. No changes to course catalogs, production code, or main branch.


## 2026-12-07 — Harsini adjectives and degree comparison (full-text verification)

The open full text of Belelli (2021), Chapter 3 §3.2 and §3.2.1, printed pp.89–93, was checked. This extends the Harsini-specific noun-phrase outline into a cautious adjective module.

### Adjective syntax and class
- The adjective class is not inflected for grammatical gender or number in Harsini.
- Attributive adjectives generally follow the head noun and can be linked by simple juxtaposition, Ezāfe `=i`, or the compound/annexation construction involving `=a`.
- Adjectives can sometimes precede the noun; a linking vowel `-a-` is then realized between adjective and noun.
- Coordinated adjectives may be juxtaposed or joined by Ezāfe or enclitic conjunction `=ö`.
- Predicative adjectives precede the relevant copula or conjugated ‘be/become’ form.
- The boundary between adjective and noun is permeable: adjectives can be substantivized, nouns can function adjectivally, and adjectives can function adverbially. The source gives corpus examples for each; retain IDs when adapting.

### Degree comparison
1. **Comparative:** stressed suffix `-tir`; regional allomorph `-tirik` is attested in Harsin-region data. Qualifiers such as `fira` ‘very’, `xeylī` ‘very’, and `kamī` ‘a little’ may precede the comparative.
2. **Standard of comparison:** commonly introduced by `va` or `až` ‘from’; the standard may precede or follow the comparative adjective. Without an explicit standard, the comparative may convey an intensive or attenuating reading.
3. **Equative:** adjective remains in its basic form; standard is introduced by `jür` (or possibly `čü`) ‘like/as’. The source explicitly marks `čü` as uncertain/possible in this construction.
4. **Superlative:** stressed suffix `-tirīn`, analyzable as `-tir` + `-īn`. It precedes the nominal head without Ezāfe. The corpus has very few clear superlative examples; `be(h)tarīn` ‘best’ is an irregular/suppletive example and must not be used to imply a regular paradigm is richly attested.
5. **Absolute superlative/intensification:** basic adjective plus adverbs such as `fira` or `xeylī`; reduplication can also express intensive meaning (e.g. lexicalized examples).
6. Some comparative/superlative pairs preserve alternative inherited bases (e.g. `xu/xās`, `beh`, `bīš`); teach only with explicit source notes and not as a fully productive pattern without further evidence.

### Lesson design proposal (not learner-facing copy)
- A1. Adjective position and agreement: no gender/number inflection in Harsini; attributive vs predicative.
- A2. Noun–adjective linking: juxtaposition, Ezāfe `=i`, compound marker `=a`; distinguish these structures.
- A3. Comparative `-tir/-tirik`, qualifiers and standard phrases `va/až`.
- A4. Equative comparison with `jür`; flag `čü` as tentative.
- A5. Superlative `-tirīn`, adjective placement, irregular `be(h)tarīn`, and scarcity of corpus examples.
- A6. Category flexibility: adjective-to-noun/adverb uses, with corpus examples and IDs.

### Source and evidence limits
Sara Belelli (2021), *The Laki variety of Harsin: Grammar, texts, lexicon*, §3.2–3.2.1, printed pp.89–93, DOI 10.20378/irb-51703. Open full text: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

This is evidence for Harsini, not a pan-Laki rule set. The author notes the scarcity of superlative examples; do not fabricate additional examples or generalize the Harsini morphology to Laki proper, Nurabadi, Kuhdasht, or other varieties. Keep source transcription, morpheme glossing, and Avasin orthographic adaptation visibly separate. No audio was downloaded or listened to; no acoustic analysis was performed.


## 2026-12-07 — Harsini plural morphology and numeral agreement

Primary source: Sara Belelli (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Chapter 3, §§3.1.4 and 3.8, pp. 80–82 and the numeral discussion around p. 122. The work documents Harsini specifically; do not generalize its patterns to every Laki variety.

### Plural marking in Harsini

- The regular plural suffix is stressed **-al**; its allomorph is **-l** after stems ending in /ā/ and /a/. Examples in the source: *āyl-al* ‘children’ and *čirāwā-l* ‘horses’.
- A marginal **-el** variant occurs in Texts 2 and 4, apparently only with bound pronouns in the available data. Belelli explicitly says the evidence is too limited to establish its distribution.
- Definite plurals combine the plural suffix with definite **-a**; because the definite suffix attracts stress, the plural vowel /a/ is reduced, yielding a form such as *āyl-il-á*.
- The plural marker may surface on the noun or, in some modified definite noun phrases, on the final modifier. The book notes conflicting evidence about its distribution; teach this as a phrase-level pattern with carefully sourced examples, not as an unconditional rule.
- Persian/Arabic plural endings such as **-ān, -āt, -jāt, -hā** are attested in limited lexical or semantic environments. Do not present them as the productive native Harsini plural marker.

### Numerals and counted nouns

Belelli's numeral discussion reports that cardinal numerals precede the counted noun and the counted noun normally remains singular: *haštād ruž* ‘eighty days’, *čihel šöw* ‘forty nights’, *haf(t) kwinā* ‘seven holes’. A classifier/enumerative word may intervene. Approximation can be expressed with **ye** before a numeral phrase, with successive numerals (e.g. ‘two or three’), and distributive expressions can repeat the numeral with **=a**. The numeral ‘two’ can also take Persian-like **-ān** with a partitive sense. Keep these constructions distinct from noun plural suffixation.

### Editorial and teaching decisions

1. Label all these rules **Harsini (Harsin)** and cite Belelli (2021), §§3.1.4 and 3.8.
2. Keep the productive Harsini plural **-al/-l** separate from marginal **-el** and borrowed/lexical plural endings.
3. Teach numeral + singular noun as a separate construction; do not mechanically add the plural suffix after a cardinal numeral.
4. Preserve source transcription and glosses in research notes. Any Avasin-script rendering must be marked as editorial normalization, not as the source's orthography.
5. The evidence supports a draft lesson architecture only; it does not yet authorize a pan-Laki learner rule.

### Sources checked

- Belelli (2021), open full text: https://unora.unior.it/handle/11574/204065
- Harsin corpus metadata: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Taghipour (2021), *Definiteness in Laki: Its interaction with demonstratives and number*, Cambridge Journal of Linguistics. This is separate comparative evidence and must not be conflated with Harsini: https://www.cambridge.org/core/journals/canadian-journal-of-linguistics-revue-canadienne-de-linguistique/article/definiteness-in-laki-its-interaction-with-demonstratives-and-number/3078DAA7002580658D038BA0AC860105


## 2026-12-08 — Demonstratives, deictic marking, and dialect separation

### Harsini demonstratives (Belelli 2021, §3.4, pp. 87–90)

- Harsini has proximal and distal demonstrative adjectives: proximal **ī/e**, distal **a**.
- Demonstrative adjectives are invariable for number and occur immediately before the noun or noun phrase they modify.
- A demonstrative particle **=a** normally follows the nominal; with a multiword noun phrase it occurs at the phrase edge. The source documents exceptions, including some vowel-final proximal forms and cases involving conjunctions. The available examples are too limited to turn these exceptions into a broad phonological rule.
- Demonstrative pronouns have separate singular and plural forms: proximal **ya** (sg), **yāna/yānala** (pl); distal **ava** (sg), **awāna/awānala** (pl). Preserve Belelli's transcription; do not silently normalize these forms into Avasin orthography.
- Keep demonstrative adjectives distinct from demonstrative pronouns, and keep the demonstrative particle **=a** distinct from the definite suffix **-a** and the nominal linker **=a** described elsewhere in the book. Their similar surface shape does not establish that they are the same morpheme.

### Kuhdasht Laki: independent research evidence (Taghipour 2021)

Sahar Taghipour (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4):548–575, DOI 10.1017/cnj.2021.32, explicitly bases its data on the Laki variety spoken in Kuhdasht (western Lorestan), not Harsin.

- The article analyzes two types of definite noun phrases: anaphoric and deictic.
- Kuhdasht has two DP-initial demonstratives **i** ‘this’ and **a** ‘that’; the author argues that their distribution differs in the kinds of definiteness they express.
- In the article's analysis, the DP-final **-a** after demonstratives is not automatically identified with the anaphoric definite marker; the author leaves its gloss cautious while developing the analysis.
- Number marking interacts with definiteness: in modified indefinite DPs the plural marker appears on the noun, while in modified definite DPs it appears on the last modifier. This is a Kuhdasht result and must not be conflated with Belelli's Harsini paradigms.
- This is a formal syntactic analysis, not a pan-Laki prescriptive grammar.

### Course implications

1. A Harsini lesson may teach **ī/e, a, =a**, and the pronoun paradigms only with Harsini labels and source examples.
2. A separate comparative note may present Taghipour's Kuhdasht analysis, explicitly naming Kuhdasht.
3. Do not equate every written **-a / =a**: distinguish the source's morphological analyses and syntactic positions.
4. Do not combine the Harsini and Kuhdasht plural-placement rules into one universal Laki rule.
5. The research supports a source-labelled draft lesson plan; it does not establish a unified Laki demonstrative or definiteness standard.

### Sources checked

- Belelli (2021), full open monograph: https://unora.unior.it/handle/11574/204065
- Belelli (2021), demonstrative adjective section: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=109
- Taghipour (2021), article and DOI: https://doi.org/10.1017/cnj.2021.32
- Taghipour (2021), open PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/3078DAA7002580658D038BA0AC860105/S0008413121000323a.pdf


## 2026-12-08 — Harsini independent and bound personal pronouns

Primary source: Sara Belelli (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §§3.3.1–3.3.2, pp. 95–99. All forms below are the author's Harsini transcription; they are not Avasin orthographic recommendations.

### Independent personal pronouns (Table 7)

| Person | Singular | Plural |
|---|---|---|
| 1 | **mi(n), ma** | **īma** |
| 2 | **tö(n)** | **homa** |
| 3 | **öw** | **awāna** |

- Independent pronouns can function as subjects, direct objects, complements of adpositions, and the second element in annexation/possessive constructions.
- A full pronoun subject is often omitted because person agreement is already marked on the verb. When present, it commonly contributes emphasis or contrast.
- Independent pronouns can co-occur with a pronominal clitic in dislocation/topic constructions.
- Independent and bound pronouns can alternate in several functions; Belelli describes the choice as pragmatically conditioned, with independent forms favoring stronger contrast or topic switch.

### Bound personal pronouns (Table 8)

| Person | Singular | Plural |
|---|---|---|
| 1 | **=im**, after vowels **=m** | **=mān** |
| 2 | **=it**, after vowels **=t** | **=tān** |
| 3 | **=ī/=e**, contextually **=y** | **=yān** |

- These are enclitics attached to nouns, reflexive markers, verbs, adpositions, numerals and quantifiers.
- The 1SG and 2SG short allomorphs **=m** and **=t** occur after vowels.
- The 3SG form has conditioned variants: after a stem ending in /ā/, it is normally **=y**; after /a/, it replaces the final vowel; after other vowels, **=e** is reported. The author notes some uncertainty in the analysis where another vocalic clitic follows.
- Functions include adnominal possession, direct object, adpositional complement and certain participant-marking environments. Do not reduce all these functions to “possessive suffixes”.
- Harsini bound pronouns are not A-past agreement markers. This must remain distinct from Kakavandi Laki, where clitics have different distribution and may mark the A argument in past transitive clauses.

### Dialect comparison and limits

- Rasekh-Mahand's chapter on Češin Laki reports similar-looking bound forms but different distributions and functions; these cannot be merged with Harsini or Kakavandi paradigms.
- Mirdehghan & Moradkhani (2010) specifically study Kakavandi Laki personal pronouns; their findings are not a substitute for Harsini evidence.
- The Harsini corpus is limited; paradigm tables should be presented as the documented Harsini system, not a universal Laki paradigm.

### Teaching architecture

1. Independent pronouns: person and number.
2. Subject omission and verbal agreement.
3. Bound pronouns: person/number forms and enclitic status.
4. Allomorphy after vowels, especially 3SG.
5. Functions of bound pronouns: possession, object, adposition.
6. Independent/bound alternation and information structure.
7. Comparative note: Harsini vs Kakavandi vs Češin, with each dialect clearly labeled.

### Sources checked

- Belelli (2021), §§3.3.1–3.3.2: https://unora.unior.it/handle/11574/204065
- Mirdehghan & Moradkhani (2010), “Personal Pronouns in the Kakavandi Laki Dialect of Harsin”: https://doi.org/10.1080/00210862.2010.495569
- Rasekh-Mahand, “The Laki of the Ahl-e Haqq community in Češin”: https://uplopen.com/chapters/5960


## 2026-12-08 — Harsini verbal system: stem architecture and finite/non-finite forms

Primary source: Sara Belelli (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.13, especially §§3.13.3–3.13.10, pp. 157–178. The description is specifically Harsini.

### Two-stem architecture

The Harsini verbal system is organized around a Present stem and a Past stem.

- Present stem: Present Indicative, Present Subjunctive, Imperative and Prohibitive.
- Past stem: Preterite (Simple Past), Imperfect, Past Subjunctive, Present Perfect, Pluperfect, Infinitive and Past Participle.
- The system combines tense, mood and aspect with modal prefixes, negative prefixes and personal endings. Do not treat all these as interchangeable “tense suffixes”.

### Source-attested examples in Belelli's summary (§3.13.10)

For the verb ‘sell’:
- Present Indicative 1SG: **mafirušim** ‘I sell’.
- Present Subjunctive 1SG: **bifirušim** ‘I would sell’.
- Imperative 2SG: **bifiruš** ‘Sell!’
- Imperative 2PL: **bifirušin/bifirušan** ‘Sell!’
- Preterite 1SG: **firutim** ‘I sold’.
- Past Subjunctive 1SG: **bifirutām** ‘I would have sold’.
- Imperfect 1SG: **mafirutim** ‘I was selling’.
- Present Perfect 1SG: **firutima(s)** ‘I (have) sold’.
- Pluperfect 1SG: **firutüm** ‘I had sold’.
- Infinitive: **firutin** ‘to sell’.
- Past Participle: **firute/firutī** ‘sold’.

These are the author's Harsini forms and glosses. Preserve the source transcription in research records; any Avasin-script version is an editorial adaptation and must be identified as such.

### Important limitations and distinctions

- The source reports a low frequency of Past Participles in the available corpus; do not overstate their productivity from this sample.
- The book distinguishes simple and complex verbs, modal and negative prefixes, personal endings, and compound verbal constructions. Course materials should keep these separate.
- The two-stem summary is a useful Harsini teaching framework, not evidence that every Laki variety has identical paradigms.
- Harsini should not be assigned the Kakavandi-style past-transitive A-clitic system. Rasekh-Mahand's comparative chapter notes that Harsini and related northern transitional varieties have lost tense-sensitive alignment in contrast to Kakavandi/Aleshtari patterns; the specific Harsini bound-pronoun inventory is documented separately by Belelli.
- Separate studies of Laki split agreement and deficient pronouns use different dialect datasets and theoretical analyses. They are comparative research, not a replacement for the Harsini descriptive paradigm.

### Suggested lesson sequence

1. Verb stems: Present vs Past.
2. Personal endings and person agreement.
3. Present Indicative.
4. Present Subjunctive.
5. Imperative and Prohibitive.
6. Preterite.
7. Imperfect and Past Subjunctive.
8. Present Perfect and Pluperfect.
9. Infinitive and Past Participle.
10. Simple vs complex verbs; modal and negative prefixes.
11. Harsini vs Kakavandi alignment: a clearly separated comparative lesson.

### Sources checked

- Belelli (2021), §3.13: https://unora.unior.it/handle/11574/204065
- Official open-access record and CC BY 4.0 licence: https://fis.uni-bamberg.de/handle/uniba/51703
- Rasekh-Mahand, “The Laki of the Ahl-e Haqq community in Češin,” comparative discussion of Harsini and Kakavandi: https://uplopen.com/chapters/5960
- Taghipour & Kahnemuyipour, “Agreement with Deficient Pronouns in Laki”: https://www.lingref.com/cpp/wccfl/38/paper3586.pdf
- Mohammadirad (2020), *Laki Verbal Morphosyntax*: https://www.kurdipedia.org/files/books/2024/607385.PDF


## 2026-12-08 — Harsini verbal negation and personal endings

Primary source: Belelli (2021), §§3.13.4–3.13.5, pp. 159–161, with cross-reference to §2.5.1 for morphophonological alternations.

### Negative prefixes

Harsini uses two negative prefixes in the documented verbal system:

- **ni-** combines with modal **ma-** to negate Present Indicative and Imperfect forms. Source examples: **ni-ma-ka-m** ‘I do not do’; **ni-ma-kird-im** ‘I was not doing / I did not do’.
- **na-** negates the other tenses and moods; it excludes modal **bi-** when that prefix would otherwise occur.
- Prefixation can trigger stem-initial changes, especially with stems beginning /b, d, h, w, y/. The surface form may not transparently preserve the unprefixed stem.
- The book reports no attestation of **ma-** as a Prohibitive negator in its available Harsini material, a strategy found in some neighboring varieties. This absence is not proof that the form is impossible in Harsini.

### Personal endings and alignment

Belelli describes Harsini as having straightforward neutral alignment throughout its verbal system, with no tense/transitivity split of the type reported for some other Laki varieties. Personal endings mark person/number on finite verbs. Do not import Kakavandi/Aleshtari A-argument clitic alignment into Harsini.

### Stem alternations are part of the paradigm

The author emphasizes that modal and negative prefixes can change the initial consonant of a stem and may cause secondary vowel/glide coalescence. Stems beginning /b/ or /d/ can undergo lenition; initial /v/ may become /w/; initial /h/ may delete. Therefore, a learner-facing paradigm must show both the unprefixed stem and the attested prefixed surface forms, rather than mechanically concatenating morphemes.

### Teaching cautions

1. Teach **ni-** and **na-** as distinct negative strategies with their documented tense/mood distributions.
2. Do not claim that **ma-** is the established Harsini Prohibitive marker; the corpus evidence is explicitly inconclusive.
3. Teach morphophonological alternations alongside the prefixes; do not treat them as spelling irregularities.
4. Keep Harsini neutral alignment distinct from past-transitive A-clitic alignment described for Kakavandi/Aleshtari.
5. The detailed personal-ending paradigm should be transcribed directly from Belelli's Table 9 before learner-facing publication; do not reconstruct any unclear cell from memory or secondary summaries.

### Sources checked

- Belelli (2021), §§3.13.4–3.13.5, open monograph: https://unora.unior.it/handle/11574/204065
- PDF section with negative prefixes and personal endings: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=180
- Harsini monograph repository record and licence: https://fis.uni-bamberg.de/handle/uniba/51703


## 2026-12-08 — Verified Harsini personal-ending tables (Tables 12–14)

Primary source: Belelli (2021), §§3.13.5, pp. 159–162; PDF text and tables checked directly.

### Correction to earlier planning note

The personal-ending paradigms are in **Tables 12, 13 and 14**, not Table 9. Table 9 is the reflexive-marker paradigm. The earlier reference to “Table 9” as the personal-ending table was incorrect and is corrected here.

### Table 12 — Present Indicative and Present Subjunctive

| Person | Singular | Plural |
|---|---|---|
| 1 | **-im**; after vowel **-m** | **-īm(in)**; after vowel **-ym(in)** |
| 2 | **-ī(t)**; after vowel **-y(t)** | **-ītin**; after vowel **-ytin** |
| 3 | **-e(t)/-ī(t)**; after vowel **-y(t)** | **-in**; after vowel **-n** |

For 3SG, the bracketed **-y(t)** variant is restricted to stems ending in /ā/. With stems ending in /a/, the ending replaces the final stem vowel. Final /t/ in 2SG and 3SG is regularly pronounced before a following clitic but commonly absent word-finally.

### Table 13 — Imperative/Prohibitive

| Person | Singular | Plural |
|---|---|---|
| 2 | **-ø** | **-in/-an**; after /ā/ or /a/: **-n** |

The 2PL variant **-an** is attested. Do not invent 1st- or 3rd-person imperative cells.

### Table 14 — Past tenses

| Person | Singular | Plural |
|---|---|---|
| 1 | **-im**; after vowel **-m** | **-īm(in)**; after vowel **-ym(in), -min** |
| 2 | **-ī(t)**; after vowel **-y(t), -t** | **-ītin**; after vowel **-ytin, -tin** |
| 3 | **-ø** | **-in**; after vowel **-n** |

Past 3SG has a zero ending. For the 1SG, 2SG and 2PL forms, the first bracketed variant applies after stems ending in /ā/. With stems ending in /ī/ or /y/, suffix and stem vowels can coalesce. The /t/ of 2SG is normally retained after stems ending in /ī/, even word-finally.

### Alignment and interpretation

Belelli explicitly describes Harsini as having neutral alignment throughout the verbal system, with personal endings indexing the Subject of intransitives or the Agent of transitives. The book contrasts this with tense-sensitive alignment in neighboring Laki varieties. Do not teach the Harsini past endings as an A-clitic system.

### Verified paradigm examples

- Present: **makam** ‘I do’; **makey(t)** ‘you (sg) do’; **make(t)** ‘he/she does’; **makan** ‘they do’.
- Past: **kirdim** ‘I did’; **kirdī(t)** ‘you (sg) did’; **kird-ø** ‘he/she did’; plural forms follow Table 14.
- Present stem alternation examples: **PRS ka-** for the verb ‘do’; **PRS de- > e-** for ‘give’; **PRS ā(y)-** for ‘come’. These must be taught as stem alternations, not generated by suffix rules alone.

### Sources

- Belelli (2021), full open monograph, §§3.13.5–3.13.7: https://unora.unior.it/handle/11574/204065
- Direct PDF pages around pp. 159–162: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=181
- Searchable text and page metadata: https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon

### Publication safeguards

These tables are the Harsini descriptive paradigm, not a pan-Laki standard. Retain the source's Latin transcription in the research appendix. Any learner-facing Avasin-script transliteration must be separately reviewed and explicitly marked as editorial normalization. The author describes the transcription as provisional.


## 2026-12-08 — Harsini compound past forms: Perfect and Pluperfect

Primary source: Belelli (2021), §3.13.8, pp. 173–176, with the clitic-copula paradigms in §3.13.11.1. The forms below are Harsini-specific.

### Present Perfect (Perfect)

The construction is periphrastic:

**Past stem + personal endings (Table 14) + 3SG Present clitic copula**

The Present clitic copula is attached to the completed verbal form; it is not a separate full-word auxiliary in the examples. The source's paradigms for five verbs are:

| Person | ‘sit’ | ‘do’ | ‘give’ | ‘come’ | ‘have’ |
|---|---|---|---|---|---|
| 1SG | ništima | kirdima | dāma | hātima | dāštima |
| 2SG | nīštī(t)a | kirdī(t)a | dāy(t)a | hātī(t)a | dāštī(t)a |
| 3SG | nīštīa | kirdīa | dāya | hātīa | dāštīa |
| 1PL | nīštīm(in)a | kirdīm(in)a | dāym(in)a | hātīm(in)a | dāštīm(in)a |
| 2PL | nīštītina | kirdītina | dāytina | hātītina | dāštītina |
| 3PL | nīština | kirdina | dāna | hātina | dāština |

Important phonological/analytical cautions:
- In 3SG, /ī/ is realized between a consonant-final Past stem and the Present clitic copula. Belelli marks the analysis of this vowel as uncertain/not fully analyzed.
- The final /s/ of the 3SG Present clitic copula is realized only when another suffix follows. Example: **dī-m=as=e** ‘I have seen her’.
- Although called Present Perfect, Harsini often uses this form for past events generally, especially when temporal reference is not sufficiently specified. Its use is therefore broader than a narrow English “have done” equivalent.

### Pluperfect (Past Perfect)

The construction is:

**Past stem + conjugated Past clitic copula**

| Person | ‘sit’ | ‘do’ | ‘give’ | ‘come’ | ‘have’ |
|---|---|---|---|---|---|
| 1SG | ništüm | kirdüm | dāüm | hātüm | dāštüm |
| 2SG | nīštüt | kirdüt | dāüt | hātüt | dāštüt |
| 3SG | nīštü(t) | kirdü(t) | dāü(t) | hātü(t) | dāštü(t) |
| 1PL | nīštümin | kirdümin | dāümin | hātümin | dāštüm(in) |
| 2PL | nīštütin | kirdütin | dāütin | hātütin | dāštütin |
| 3PL | nīštün | kirdün | dāün | hātün | dāštün |

The Pluperfect locates an event before a past reference point, often one expressed by a Preterite. Example from the corpus: **kat=ün** ‘they had fallen’. In conditional protases and other subjunctive-requiring environments, some Pluperfect forms can convey Past Subjunctive-like meanings; do not collapse the two categories into one.

### Do not confuse these with the copula's own perfect forms

The paradigms above are compound forms of lexical verbs. Belelli separately gives the Perfect and Pluperfect of the copular verb ‘be/become’ in §3.13.11.1. Those forms have their own affirmative/negative paradigms (e.g. Perfect 1SG **bīma**, negative **nöüma**; Pluperfect 1SG **büm**, negative **nöüm**) and should be taught in a separate copula lesson, not substituted for the lexical-verb patterns above.

### Curriculum and evidence limits

1. Teach Preterite, Present Perfect and Pluperfect as distinct constructions.
2. Teach the Present clitic copula and Past clitic copula before asking learners to build these compound paradigms.
3. Explain that Harsini Perfect usage often covers general past-time reference; avoid one-to-one translation rules from English.
4. Keep the Pluperfect's past-before-past function distinct from its documented subjunctive-like uses in certain contexts.
5. The Past Participle is not the regular surface base of these Harsini constructions: the lexical base is generally identical to the Past stem, despite its historical relationship to a resultative participle.
6. These paradigms are Harsini documentation, not a pan-Laki standard.

### Sources checked

- Belelli (2021), §3.13.8, pp. 173–176, searchable text and paradigms: https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
- Direct PDF, Perfect and Pluperfect discussion: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=194
- Direct PDF, Pluperfect paradigm: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=196
- Belelli (2021), official repository record and open-access PDF: https://unora.unior.it/handle/11574/204065


## 2026-12-08 — Harsini non-finite forms and copula paradigms

Primary source: Belelli (2021), §§3.13.9 and 3.13.11.1–3.13.11.2, pp. 176–183. All forms below are explicitly Harsini; do not generalize them to every Laki variety.

### Infinitive

The Infinitive is formed from the Past stem with **-(i)n**. The vowel /i/ is realized only after consonant-final stems. It is a verbal noun and can take nominal suffixes and possessive bound pronouns, occur as subject/direct object/indirect object, and retain complements.

Source example:
- **āwird-in** ‘bringing’ (PST ‘bring’ + INF), in **āyl āwird-in za(h)mat=a** ‘Delivering a child is hard work’ (literally ‘bringing a child is effort’).

Infinitives also appear to function as the predicate of purpose adverbial clauses (§3.14.2.3); Belelli phrases this observation cautiously.

### Past Participle

The Past Participle is formed from the Past stem with endings conditioned by the stem-final segment:
- **-ī / -e** after consonant-final stems;
- **-ā** after stems ending in /y/;
- zero suffix after vowel-final stems, where the form coincides with the bare Past stem.

It normally functions adjectivally and can also be nominal. It may retain complements. The corpus contains few examples, so its productivity and full distribution should not be overstated.

Attested example:
- **gwiɫ=a** ‘laughing’ (PST.PTCP) in a description of a person from whose mouth flowers emerge. In this context the participle has a Present-Gerund-like interpretation; it is not a basis for claiming that all Harsini participles are progressive.

### Present clitic copula

| Person | Form | Attested/conditioned variants |
|---|---|---|
| 1SG | **=im** | **=m** |
| 2SG | **=ī(t)** | **=y(t), =t** |
| 3SG | **=a(s)** | **=s(a)**; **=ya** is uncertain |
| 1PL | **=īmin** | **=ymin, =min** |
| 2PL | **=ītin** | **=ytin, =tin** |
| 3PL | **=in** | **=n** |

The bracketed/variant forms are conditioned by the preceding vowel. In particular, after /a/ or /ā/, the first listed alternative is used in the relevant persons; for 3SG after /a/, Belelli attests **=sa**, not Fattah's **=ya**. A possible **=ya** after /ā/ remains unconfirmed. For 1SG and 3PL after other vowels, /i/ is generally retained but may be dropped in rapid speech. Initial /a/ variants are attested for 1SG and 3PL, but their conditioning is not established.

The Present clitic copula can itself serve as the predicate of ‘be’ clauses and is also used to build the lexical-verb Perfect. Its 3SG form occurs in the Harsini Perfect construction.

### Negative Present copula

The negative Present Indicative copula is **not enclitic**. Belelli records:

| Person | Negative form |
|---|---|
| 1SG | **nī(i)m** |
| 2SG | **nī(t)** |
| 3SG | **nīya** |
| 1PL | **nīmin** |
| 2PL | **nītin** |
| 3PL | **nī(i)n** |

Do not derive these by simply attaching a negative prefix to the positive clitic copula; the source treats them as full negative forms.

### Past clitic copula

| Person | Form |
|---|---|
| 1SG | **=üm** |
| 2SG | **=üt** |
| 3SG | **=ü(t)** |
| 1PL | **=ümin** |
| 2PL | **=ütin** |
| 3PL | **=ün** |

The Past clitic copula forms the Pluperfect of lexical verbs. In the available Harsini material, these Past clitic forms are not attested as the main predicate of ordinary past ‘be’ clauses; the full Preterite of **bīn** ‘be/become’ is used instead.

### The verb ‘be/become’ (bīn)

The lexical verb **bīn** has Past stem **bī-** and Present stem **bu-**. It expresses both ‘be’ and ‘become’, but the Present Indicative forms are normally used for ‘become’, since present ‘be’ is usually expressed by the clitic copula.

Belelli provides reconstructed paradigms for several cells and explicitly warns that many forms are unattested in the corpus and require native-speaker verification. The initial /b/ undergoes lenition after modal and negative morphemes; the resulting glide and vowel coalescence affect the surface forms. Therefore:
- treat the published full paradigm as provisional where marked/reconstructed;
- do not present unattested forms as corpus examples;
- verify uncertain pronunciation and contractions with Harsini speakers before learner publication.

### Teaching and publication safeguards

1. Teach Infinitive as a nominalized verbal form, not merely an English-style dictionary label.
2. Keep Past Participle evidence limited; its corpus frequency is low.
3. Teach the Present clitic copula, negative Present copula and Past clitic copula as three distinct paradigms.
4. Keep the lexical verb **bīn** separate from the copulas.
5. Label reconstructed forms and uncertain allomorphs explicitly; native-speaker validation is required before turning them into fixed learner drills.
6. Preserve the source's Latin transcription in research notes. Avasin-script transliteration is a separate editorial operation, not a claim that Belelli used that orthography.

### Sources checked

- Belelli (2021), §§3.13.9–3.13.11.2, open monograph: https://unora.unior.it/handle/11574/204065
- Infinitive, p. 176: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=197
- Past Participle, p. 177: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=198
- Present and Past clitic copula, pp. 179–181: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=200
- Verb ‘be/become’ and provisional paradigms, pp. 181–183: same open PDF, §§3.13.11.2.


## 2026-12-08 — Harsini Present Subjunctive, Imperative and Prohibitive

Primary source: Belelli (2021), §3.13.6.2–3.13.6.3, pp. 167–169. Forms are Harsini-specific.

### Present Subjunctive

The regular formation is:

**bi- + Present stem + personal ending (Table 12)**

Belelli's paradigms for four verbs:

| Person | ‘sit’ | ‘do’ | ‘give’ | ‘come’ |
|---|---|---|---|---|
| 1SG | **binīšim** | **bikam** | **bem** | **bām** |
| 2SG | **binīšī(t)** | **bikey(t)** | **bey(t)** | **bāy(t)** |
| 3SG | **binīše(t)/binīšī(t)** | **bike(t)** | **be(t)** | **bāy(t)** |
| 1PL | **binīšīm(in)** | **bikeym(in)** | **beym(in)** | **bāym(in)** |
| 2PL | **binīšītin** | **bikeytin** | **beytin** | **bāytin** |
| 3PL | **binīšin** | **bikan** | **ben** | **bān** |

The Subjunctive is used for unrealized or uncertain events: possibility, doubt, desire, condition, intention and potentiality. In independent clauses it can express exhortation/obligation in the first person and injunction in the third person. It is common in dependent clauses after modal expressions of necessity, possibility and volition.

For complex verbs with nominal components, **bi-** may optionally be omitted on the verbal element. This is a construction-specific option, not a general rule to delete the prefix from simple verbs.

### Negative Present Subjunctive

The negative prefix **na-** replaces **bi-**; it does not simply follow it. Example from the source:
- **na-řas-e** ‘so that it would not reach me’.

Before stems beginning in /b, d, h, w, y/, **na-** can trigger changes to the initial consonant and secondary changes in the stem. Teach the attested surface form together with the underlying stem.

### Irregular Subjunctive of ‘have’ (dāštin)

The Present Subjunctive of **dāštin** is exceptional: it is formed from the Past stem plus the Past clitic copula, and is formally identical to the Pluperfect.

| Person | Affirmative | Negative |
|---|---|---|
| 1SG | **dāštüm** | **n(y)āštüm** |
| 2SG | **dāštüt** | **n(y)āštüt** |
| 3SG | **dāštü(t)** | **n(y)āštü(t)** |
| 1PL | **dāštümin** | **n(y)āštümin** |
| 2PL | **dāštütin** | **n(y)āštütin** |
| 3PL | **dāštün** | **n(y)āštün** |

The source explains that **na-** causes lenition or complete deletion of the initial consonant. Do not regularize this verb using the ordinary **bi- + Present stem** template.

### Imperative

The Imperative has only 2SG and 2PL and is formed with **bi- + Present stem + imperative ending**.

| Person | ‘sit’ | ‘do’ | ‘give’ | ‘come’ |
|---|---|---|---|---|
| 2SG | **binīš** | **bika** | **be** | **bā** |
| 2PL | **binīšin/binīšan** | **bikan** | **be(a)n** | **bān** |

With complex verbs containing nominal components, **bi-** can be omitted. An attested example is **dō huř diris kan** ‘Prepare two saddlebags’.

### Prohibitive

The negative prefix **na-** supersedes **bi-** in all documented Prohibitive forms.

| Person | ‘sit’ | ‘do’ | ‘give’ | ‘come’ |
|---|---|---|---|---|
| 2SG | **nanīš** | **naka** | **ne** | **nā** |
| 2PL | **nanīšin/nanīšan** | **nakan** | **n(e)an** | **nān** |

The distinction between 2PL Imperative/Prohibitive and 3PL Subjunctive may be ambiguous in form; context can be necessary to identify the intended mood/person. Third-person injunctions, suggestions and prayers are expressed by the Subjunctive, not by an invented third-person Imperative.

When an Imperative/Prohibitive is followed by a clitic, an intervening /t/ may appear after vowel-final stems, or /a/ after consonant-final stems. Belelli notes that the status of these elements as euphonic/epenthetic remains unclear. Do not encode them as a fully regular rule without qualification.

### Important reconciliation with the negation section

The general negative-prefix distribution previously recorded remains:
- **ni-** with modal **ma-** for Present Indicative and Imperfect;
- **na-** for the other tenses/moods, including the Present Subjunctive and Prohibitive, replacing **bi-**.
This section adds the mood-specific paradigms and examples; it does not change that distribution.

### Teaching safeguards

1. Teach the Subjunctive by function as well as by form; it is not simply a future tense.
2. Keep the four-verb paradigm source-attested and Harsini-specific.
3. Teach **na-** as replacing **bi-**, with stem-initial morphophonological effects.
4. Present **dāštin** as irregular and explicitly note its formal identity with the Pluperfect.
5. Restrict Imperative/Prohibitive to 2SG and 2PL; use Subjunctive for third-person injunctions.
6. Mark ambiguous 2PL/3PL forms and clitic-linked epenthetic segments as context-dependent or unresolved.
7. Keep Avasin-script transliteration separate from the source's Latin transcription.

### Sources checked

- Belelli (2021), Present Subjunctive and Imperative/Prohibitive, pp. 167–169: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=188
- Direct paradigm text for Present Subjunctive and irregular **dāštin**: https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
- Belelli (2021), Prohibitive paradigm and clitic-linked examples, p. 168: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=189
- Official open-access monograph record: https://unora.unior.it/handle/11574/204065


## 2026-12-08 — Harsini complex verbs, light verbs, particles, causatives and passives

Primary source: Belelli (2021), §§3.13.1.3–3.13.2.2, pp. 150–157. This section documents Harsini only.

### 1. Complex verb types

Belelli distinguishes two broad patterns:
1. A nominal component followed by a simple/light verb.
2. A simple verb combined with a preverb or a postverbal particle.

The nominal component can be a noun (action, abstract or concrete/instrumental), adjective, adverb or prepositional phrase. It carries most of the lexical meaning; the light verb contributes the verbal structure and inflection. This is a highly productive word-formation strategy in Harsini, and many nominal components are Arabic- or Persian-derived.

### 2. Frequent light verbs with nominal components

| Past stem / Present stem | Basic meaning | Attested semantic combinations (component + verb) |
|---|---|---|
| **kird- / ka-** | do, make | **kār** ‘work’; **daŋ** ‘call’; **šü** ‘marry’; **eʕlām** ‘announce’; **pāk** ‘clean’; **āzād** ‘free’; **tamām** ‘complete’; **gwim** ‘lose’ |
| **bī- / bu-** (surface variants wī-/wu-) | become | **tamām** ‘end’; **řad** ‘pass’; **gwim** ‘get lost’ |
| **āwird- / ār-** | bring | **šāns** ‘be lucky’; **xiř** ‘turn around’; **va/=a gīr** ‘find’ |
| **hāt- / ā(y)-** | come | **va/=a gīr** ‘be found’ |
| **kat- / kat-** | fall | **va/=a gīr** ‘be found by chance’; **va/=a miney** ‘follow/search for’; **va/=a řī** ‘start/set out’; **etefāq** ‘happen’ |
| **dā- / de-** (surface yā-/e-) | give | **sar** ‘visit’; **guš** ‘listen’; **diru** ‘lie’; **xafat** ‘despise/humiliate’; **āgir** ‘set fire’; **edāma** ‘continue’; **sidā** ‘call’; **qarār** ‘establish/place’; **va/=a gīr** ‘catch/imprison’ |
| **girt-, gird- / gir-** | take, get | **bāɫ** ‘take flight’; **āzīyatī** ‘be in mourning’; **va/=a nwā** ‘block’ |
| **xword- / xwa-** | eat | **guɫ** ‘be deceived’ |
| **dāšt- / dir-** (surface yāšt-/y(i)r-) | have | **dus** ‘like’; **fāyīda** ‘be useful/avail’ |
| **čī- / č-** | go | **va/=a beyn** ‘be destroyed’; **va/=a das** ‘lose/be lost’ |
| **nyā- / n-** | put, place | **va/a= dār** ‘cook/put on the stove’; **va/a= řuwāɫ** ‘chase’ |
| **dī- / bīn-** (surface yī-/wīn-) | see | **xāw** ‘dream’ |
| **kišyā- / kīš-** | draw | **tey** ‘mop’ |
| **āyšt- / āž-** | throw | **řü** ‘demand/urge’ |

These are lexical pairings, not a productive rule that any nominal can combine freely with any light verb. The same nominal component may occur with different light verbs and yield different meanings or valency.

### 3. Inflection and modal prefix in complex verbs

Complex verbs inflect on their verbal component like simple verbs. The key distinction is that the modal prefix **bi-**, obligatory with simple verbs in Subjunctive/Imperative constructions, is optional and often omitted with complex verbs containing nominal components.

Attested example:
- **mi ařā=t ča diris ka-m?** — ‘What shall I make for you?’
  The verbal component **ka-** carries the 1SG ending; the nominal component is **diris**.

Do not turn this optionality into a blanket rule for all complex verbs, especially those with verbal particles rather than nominal components.

### 4. Verbal particles

A second complex-verb type combines a simple verb with a semantically opaque particle. These particles add spatial or manner-related nuances. Harsini commonly uses postverbal particles where many other Southern Kurdish varieties use preverbs; this is described as a characteristic of the Laki-Kermānshāhi subgroup, with Sahne noted as a partial exception.

| Particle | Typical nuance | Source example / gloss |
|---|---|---|
| **=ör** | movement upwards | **ma-pař(-e)=ör** ‘jumps up’; **ma-gir-e=ör=ī** ‘picks it up’ |
| **=(e)r** (possibly =(a)r) | movement outwards | **āwird-im=as=er=e** ‘I brought her father out’ (idiomatic ‘I cursed her’) |
| **=(i)rā / =(a)rā** | movement downwards or around | **gird-im=e=rā** ‘I encircled/besieged it’ |
| **=ā** | movement backwards, repetition or change of state | **hāt-im=as=ā** ‘I have come back’; **bi-ka-t=ā** ‘unpack/open!’ |
| **=(a)r** | with **dā-/de-**, ‘hit/beat/strike’ | lexical particle function noted by the author |
| **=ow** | one attestation with **kird-/ka-**, ‘open’ | **kird-ø=ow** ‘he opened’ |

The particle meanings are described as typical tendencies, not rigid one-to-one translations. Do not equate every postverbal particle with a single Kurdish preverb.

### 5. Preverbs and evidential caution

The preverb **dir** ‘out’ is reported by Fattah (2000) as rarely used in Harsini (e.g. **dir čī(i)n** ‘go out’, **dir hātin** ‘come out’, **dir āwirdin** ‘take out’). Belelli notes that the examples are not supported by additional primary data in the corpus at her disposal. Keep this as a secondary-source note, not a core productive Harsini rule.

### 6. Causative / transitivizing morphology in simple verbs

For some simple verbs, a causative/transitivizing derivation adds **-in-** to the Present stem and corresponds to a Past stem in **-ān-**. The resulting verbs are transitive and conjugate regularly.

Source examples:
- **gīrd-** ‘go around/search’ → **gīrdin- / *gīrdān-** ‘bring around, turn’.
- **š(i)k-** ‘break (intransitive)’ → **š(i)kin- / šikān-** ‘break (transitive)’.

The author cautions that not every derived form has a straightforward factitive ‘cause to X’ meaning; many are simply transitive counterparts of intransitive verbs. The more accurate functional description is therefore often **transitivizing -n-**, not a universal causative.

Not all verbs participate: verbs with unpredictable stems generally lack this counterpart, and the derivation is lexically restricted.

### 7. Passive morphology in simple verbs

Passive forms are sparsely attested in the Harsini corpus. The documented pattern for simple transitive verbs is:
- Present passive stem: active Present stem + **-ir-**.
- Corresponding Past passive stem: ends in **-yā-**.

Source illustration:
- Active ‘cut’: Past **biřī-**, Present **biř-** (with attested surface forms affected by initial lenition).
- Passive ‘be cut’: Past **biřyā-**, Present **biřir-**; attested Present Subjunctive 3SG **böwřire**.

The **-ir-** passive Present marker is specifically associated with the Laki-Kermānshāhi group; most other Southern Kurdish varieties use **-ya-**. A proposed alternative passive Past pattern in **-iryā-** for a small set of verbs, including ‘put/place’, is explicitly not confirmed by the primary data. Do not teach it as established.

For complex verbs, passive/valency changes are often lexical: the speaker selects a different light verb rather than applying a uniform passive suffix.

### 8. Correction and learner-publication safeguards

- Complex-verb pairings are lexical entries and must be individually verified; do not generate unattested combinations.
- Distinguish nominal-component complex verbs from verbal-particle constructions.
- Distinguish genuine causatives from transitivizing counterparts.
- The Harsini passive corpus is limited; mark the pattern as documented but sparsely attested.
- Preserve starred/reconstructed stems as reconstructions, not attested forms.
- An earlier conversational example **na-kwiš-a=m** was not substantiated by the source passage checked for this section; do not reuse it as a Belelli example unless independently located and verified.
- Keep source Latin transcription distinct from any future Avasin-script editorial transliteration.

### Sources checked

- Belelli (2021), §§3.13.1.3–3.13.2.2, pp. 150–157: https://unora.unior.it/handle/11574/204065
- Direct PDF, complex verbs and particles, pp. 152–157: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf#page=173
- Direct PDF, causative/passive stems, pp. 150–152: same open monograph, §§3.13.1.3–3.13.1.4.
- University of Bamberg open-access record and CC BY 4.0: https://fis.uni-bamberg.de/handle/uniba/51703


## 2026-12-08 — Harsini progressive periphrasis, aspectual expressions and modality

Primary source: Belelli (2021), §§3.13.12–3.13.13, pp. 189–193. This section documents Harsini and must not be generalized to all Laki varieties.

### 1. Progressive periphrasis

Belelli describes two ways of expressing progressive meaning:

- The Harsini Imperfect commonly conveys an event in progress, duration or repetition in the past.
- Alternatively, a periphrastic construction emphasizes the development of an event in the present or past. It is comparable in broad function to colloquial Persian progressive constructions.

The periphrasis uses the conjugated verb **dāštin** ‘to have’ as an auxiliary, followed by a conjugated form of the lexical verb.

**Present-time progressive:** both auxiliary and lexical verb are in the Present Indicative.

Source-attested examples:
- **dir-ī m-āy** — ‘(she) is coming’ [6:179].
- **mi alʔān dir-im movāzibat=yān=a ma-ka-m** — ‘Now I’m taking care of them’ [2:61].
- **dir-im kār=a ma-ka-m** — ‘I am working’ (Fattah 2000: 505).

**Past-time progressive:** the auxiliary is in the Preterite and the lexical verb is in the Imperfect.

Source-attested example:
- **dāšt-im kār=a ma-kird-im** — ‘I was working’ (Fattah 2000: 505).

Belelli explicitly states that this progressive periphrasis does **not** permit negation. Do not construct negative examples by mechanically adding a negative prefix.

### 2. Repetition and imminent action

Two further constructions convey aspectual meanings:

- Repetition/continuity can be expressed with the emphatic adverbial particle **har** ‘repeatedly, continuously, again and again’, prefixed to the main verb:
  - **har=a m-uš-e** — ‘he keeps saying’ [1:119].
  - **har=a ma-paz-ī** — ‘she cooks and cooks’ [7:17].
- ‘Be about to do something’ can be expressed by placing the conjugated Present form of ‘want’ before a Subjunctive verb:
  - **m-e b-āy** — ‘he is about to come back’ [2:13].

The author also notes possible serialization of **āwirdin** ‘bring’ and perhaps **girtin** ‘take’ with inchoative/aspectual nuances, but says these instances have not been investigated in detail. Treat this as an observation requiring further analysis, not a finished productive rule.

### 3. Modal constructions: general rule

Harsini modality is expressed through:
- fully conjugated modal verbs; and
- fixed forms of verbal origin that function like modal adverbs/particles.

Belelli states that all the modal constructions described in this section require a Subjunctive verb in the dependent clause. With impersonal modal particles, the agent/subject is identified by the dependent verb's personal ending unless an independent pronoun is present. Negation is marked on the dependent verb.

### 4. Obligation, necessity and possibility

**bāad / bās** express ‘have to’, ‘be necessary’ and ‘must’:
- **mi tö bāad bi-wāz-im** — ‘I have to marry you’ [2:32].
- **bās b-e-y=a das ava** — ‘You have to give it to her’ (literally, ‘into her hands’) [1:61].

**šāad** expresses ‘maybe’, ‘perhaps’ or possibility:
- **šāad qismat=ī va ya bu=a** — ‘Maybe her destiny is (to be) with this one’ [3:41].

The impersonal construction with the 3SG form of **bīn** ‘be/become’, optionally accompanied by a Subjunctive, expresses possibility/capability:
- **ʕarusān ni-mow nān bi-xw-e** — ‘Dolls cannot eat’ [1:129].
- Example [1:1] is glossed by Belelli as a question equivalent to ‘is it possible?’; its transcription/gloss should be rechecked before it is adapted for teaching.

For ability/capability, the conjugated verb **tünis(t)-** (Present stem **tün-**) ‘can, be able to’ is used:
- **ma-tün-ī b-ār-ī** — ‘You can take it’ [2:10].
- **har ke ma-č-u ni-ma-tün-ī ī eždehā bi-kwiš-e** — ‘Whoever goes cannot kill this dragon’ [3:78].

### 5. Volition and fixed obligation marker

Volition (‘want’) is expressed by Present stems **xā-** and **eyt-/e-**:
- **xā-** is attested only once in the available corpus and is tentatively considered possibly modelled on colloquial Persian.
- **eyt-/e-** occurs in the remaining reported examples.
- **mi das ya ni-ma-xā-m** — ‘I don’t want (anything from) the hands of this one’ [3:66].
- **mi har a dit=a m-eyt-im** — ‘I want exactly that girl’ [2:88].

Only the Past stem **xās(t)-** is attested for the past:
- **na-xās(t)-im=a dī edāma b-e-m** — ‘I didn’t want to continue’ [1:99].

The fixed form **me**, corresponding to 3SG Present Indicative of ‘want’, also expresses necessity/obligation; its dependent verb is Subjunctive:
- **me bi-č-ī=a tamüsī imām_řizā** — ‘You have to go cleaning at the Imam Rezā shrine’ [1:108].

### 6. Letting and permission

**bīlā**, derived from the verb **hīšt-** (Present **īl-**) ‘leave, let’, functions as a fixed particle with hortative/permission meaning. The conjugated forms of the same verb can express the same meaning. The dependent verb is Subjunctive in both cases:
- **e bīlā va_ʕonwān kolfat-ī era kār bi-k-e** — ‘Let her work here as a servant’ [2:78].
- **bīlā min=īš bi-č-im=a ʕarusī-a** — ‘Let me go to the wedding too’ [2:81].
- **ne-yl-ø era bi-xaf-e** — ‘Don’t let him sleep here!’ [5:21].

### 7. Harsini evidence limits and teaching safeguards

1. Keep the Present progressive and Past progressive templates distinct: Present auxiliary + Present Indicative lexical verb; Preterite auxiliary + Imperfect lexical verb.
2. Do not negate the progressive periphrasis; the source explicitly says it does not permit negation.
3. Do not confuse the Past Imperfect's progressive/habitual meaning with the auxiliary periphrasis; they are related alternatives, not identical forms.
4. Preserve **har** as an adverbial particle of repetition/continuity, not a tense prefix.
5. Keep the ‘about to’ construction separate from ordinary volition: **me + Subjunctive** can signal imminence, while **me** also has a fixed obligation use; context distinguishes them.
6. All modal constructions in this section select a Subjunctive dependent verb. Do not replace it with an Indicative in invented exercises.
7. Mark **xā-** as rare in the available corpus and **eyt-/e-** as the more broadly attested Present volition form.
8. Keep **bāad/bās**, **šāad**, **bīn**, **tün-**, **me**, and **bīlā** functionally distinct; they are not interchangeable equivalents of one generic ‘must/can/want’.
9. Source transcription is preserved in Latin script. Avasin orthographic adaptation and learner examples require separate editorial/native-speaker review.

### Sources checked

- Belelli (2021), §3.13.12–3.13.13, pp. 189–193; full indexed passage with examples (383)–(403): https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
- Official open-access monograph record: https://unora.unior.it/handle/11574/204065
- Direct PDF, monograph pagination around pp. 189–193: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

## 2026-12-08 — Harsini expressions of physical, mental and emotional states

Primary source: Belelli (2021), §3.13.14, pp. 193–195. The construction described here is Harsini-specific.

### 1. Construction type

Some expressions of physical, mental and emotional states use a non-canonical argument structure:

- The Experiencer (the person who feels, likes, dislikes, understands, etc.) is represented by a bound personal pronoun attached to another word in the construction.
- The verb agrees with the state/condition, which behaves as the grammatical Subject.
- The bound pronoun can co-occur with a coreferential full noun phrase or independent pronoun.
- The main verb is often a copula or a conjugated form of **bīn** ‘become’.

This means the Experiencer should not automatically be analysed as the ordinary grammatical subject simply because it is the semantic person involved.

### 2. Source-attested meanings and examples

**Dislike:**
- **awāna bad=yān=a m-āy** — ‘They dislike her’ [4:117].
- **bowažin=ī bad=ī=an=ī=a m-āy** — ‘Her stepmother dislikes her’ [3:6].

**Like/love:**
- **xwaš=(i)m=a=yān=a m-āy** — ‘I like them!’ [1:120].
- **xwaš=(y)ān=a yak hāt-ī=a** — ‘They liked each other’ [laki_conv_1, 15:00–15:01].

**Hunger and thirst:**
- **gwisna=s=ī tešna=s=ī** — ‘She is hungry and thirsty’ [3:13].

**Pay attention / take care:**
- **tö hawās=(i)t=a darpeykar-il-a bu** — ‘Pay attention to the house’ [6:168].
  Belelli analyses the predicate with the Subjunctive of ‘be’.

**Understand:**
- **lakī hālī=(y)ān=a mow valī ni-ma-tün-in b-uš-in** — ‘They understand Laki but cannot speak it’ [laki_conv_1, 2:39–2:41].

### 3. Teaching and analysis safeguards

1. Teach this as a constructional pattern for particular state predicates, not as a universal rule that all Harsini verbs take Experiencer clitics.
2. Distinguish the semantic Experiencer from the grammatical Subject controlling verbal agreement.
3. Preserve bound-pronoun attachment and allomorphy in source examples; do not detach clitics casually in transcription.
4. Do not infer a productive paradigm from the small list of lexicalized examples.
5. The examples include both narrative corpus citations and conversational corpus citations; preserve their provenance.
6. The section provides a set of attested meanings, not a complete dictionary of Harsini psychological predicates.
7. Keep this Harsini pattern distinct from similar constructions in other Laki varieties until comparative evidence is checked.

### Sources checked

- Belelli (2021), §3.13.14, pp. 193–195; examples (404)–(410): https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
- Official open-access monograph record: https://unora.unior.it/handle/11574/204065
- Direct PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

### Research status after this addition

The Harsini verbal-system audit now covers the progressive periphrasis, repetition/imminence, modality and state/Experiencer constructions in addition to the previously documented tense, aspect, mood, copula, complex-verb, particle, causative and passive topics. This is still a source-audit document, not a completed Laki learner curriculum. The next useful research step is to check syntax in §3.14—especially complement, relative, adverbial and conditional clauses—while preserving the Harsini scope and the source's confidence qualifications.


## 2026-12-08 — Harsini syntax: coordination, complementation and relative clauses

Primary source: Belelli (2021), §§3.14.1–3.14.2.2, pp. 195–202. These observations describe Harsini.

### 1. Coordination of clauses

The conjunctions used to coordinate words and phrases also join clauses and full sentences. Belelli records:
- **=ö** ‘and’.
- **na … (=ö) na** ‘neither … nor’.
- **či … (=ö) či** ‘whether … or’ / ‘both … and’, depending on context.
- **yā** ‘or’; **yā … (=ö) yā** ‘either … or’.
- **valī** ‘but, however’ as an adversative connective.

Clauses may also be joined by discourse particles/adverbs such as **=īš** ‘too’, **anü** ‘then’, **faqat** ‘only’, **āxir** ‘finally’, **řāsī** ‘by the way’, and **yaʕnī** ‘that is to say’. Coordination can also be achieved by juxtaposition, with or without a noticeable pause.

Attested illustrations:
- **kwič(i)k-a m-e=a dar=ī=ö ma-č-u** — ‘He places the rock at its entrance and goes away’ [4:136].
- **na jin=am na āyimīzā-yk=am** — ‘I’m neither a sprite nor a human being’ [1:46].

### 2. Subordination: general principles

The most frequent generalized complementizer is **ki**, with variants **ka, gi, ga**. It introduces complement clauses, relative clauses and several adverbial clauses. It can combine with conjunctions, pronouns, adverbs and prepositions to form more complex subordinating expressions.

An important feature is that subordinating markers are often omitted. The clauses then appear juxtaposed, and their relation must be inferred from context.

Belelli's broad mood tendency is semantic:
- **Indicative** when the event is presented as real/factual.
- **Subjunctive** when there is eventuality, contingency or uncertainty.
- **Imperfect** commonly for irreality.

The author cautions that tense selection is generally motivated by meaning rather than by a rigid sequence-of-tense rule.

### 3. Complement clauses

Subject and object complement clauses may be introduced by **ki** (or a variant), or occur without an overt complementizer.

After verbs of saying, observing, verifying, believing or feeling, the dependent verb is normally Indicative:
- **ma-zān-im (ki) kwil=yān kār=a ma-ka-n** — ‘I know that they all work’ (Fattah 2000: 701).
- **mardim m-uš-in (ki) Hasan čwār māɫ dir-ī** — ‘People say that Hasan has four houses’ (Fattah 2000: 701).

The Subjunctive is preferred after a main predicate expressing doubt, necessity, hope, decision or habit, and after impersonal expressions of supposition, necessity or judgement. If the event is regarded as already accomplished or its certainty is emphasized, the Indicative may occur instead. Counterfactual complement clauses generally use the Imperfect.

The complementizer can also introduce direct speech after a verb of saying/thinking; the introductory verb may be implicit.

### 4. Relative clauses

Relative clauses follow their antecedent and are introduced by **ki** or a variant. A pronoun or demonstrative may repeat or cross-reference the antecedent inside the relative clause.

Belelli distinguishes restrictive clauses, which identify or delimit the head noun, from non-restrictive clauses, which add supplementary information. An intermediate type includes some cleft constructions, where the relative clause is essential to the sentence but has non-restrictive characteristics.

The head of a restrictive relative clause may optionally carry the relative marker **=ī**. The marker is often omitted, especially when the head is accompanied by a demonstrative adjective. The relative marker is formally identical to other morphemes, including the indefinite marker and a 3SG bound pronoun; interpretation therefore depends on syntactic context.

Examples:
- **a kwiř=a ki dī-t=e birā=m=a** — ‘That boy whom you saw is my brother’ (Fattah 2000: 710).
- **nām qār-al=ī gi dir-in** — ‘inside the caves that they have’ [4:126].
- **har_kī ma-nīš-ī farār=a ma-k-e** — ‘Whoever sits down runs away’ [4:109].

In restrictive clauses the complementizer is closely attached in pronunciation to the nominal head, almost like a clitic. In non-restrictive clauses the head is separated by a short pause and is not overtly marked. Indefinite relative clauses can use forms such as **har ke/har kī** ‘whoever’, **har čī** ‘whatever’, **har kām** ‘each one’ and **har je** ‘wherever’; the complementizer is usually omitted.

## 2026-12-08 — Harsini adverbial and conditional clauses

Primary source: Belelli (2021), §§3.14.2.3–3.14.2.4, pp. 202–211. This material is Harsini-specific.

### 1. Adverbial clauses: functional range

Belelli documents adverbial clauses of time, purpose, consequence, cause, concession and comparison. The available corpus contains no attested adverbial clauses of comparison. This is a corpus limitation, not proof that Harsini cannot express comparison through such clauses.

### 2. Temporal clauses

Temporal clauses may use **ki** after a nominal element in the dependent clause; this can express simultaneity:
- **šöw ki ma-xaf-e xāw=a mö-ün-ī** — ‘When he sleeps at night, he dreams’ [5:40].

Other temporal conjunctions and phrases include:
- **tā** ‘until, as long as, while’; also ‘as much as/as far as’.
- **iska (ki)** ‘as soon as’.
- **baʕd (a ya) ki** ‘after’.
- **vaxtī (ki)** ‘when’.
- **zamānī (ki)** ‘when’.
- **až vaxtī (ki)** ‘from the time/since’.
- **tā vaxtī (ki)**, **tā zamānī (ki)**, **tā möwqey (ki)** ‘until the time when’.

Temporal clauses can also be juxtaposed without an overt conjunction. Where the temporal event is understood to precede the main event, a Pluperfect may be used. The Subjunctive may mark eventuality or uncertainty.

### 3. Purpose clauses

Purpose clauses can be introduced by **ki** or **tā** (the latter usually without an overt complementizer). The dependent verb is in the Subjunctive:
- **šöso kwiř pādišā m-āy ki čirāwā āw d-e** — ‘The next morning, the king’s son comes to give water to the horse’ [1:41].
- **āyl-al-a b-īl-ø=a jā tā bi-č-īm bi-gīrd-īmin** — ‘Leave the children here so that we may go and have a walk’ [4:120].

Belelli also discusses apparent purpose/goal constructions with an Infinitive, but phrases the analysis cautiously. The examples include **kird-in** ‘doing’ after a verb of sitting/going. Do not turn this into an unrestricted infinitival-purpose rule without further analysis.

### 4. Consequence clauses

Consequence clauses may be introduced by **ki**, by **va jürī (ki)** ‘in such a way that’, or by simple juxtaposition. The Subjunctive is used when the dependent event is presented as eventual or not yet realized.

Attested example:
- **ī šü=a aqira kwišt-e=as-a=m […] ni-m-ā-m** — ‘This husband of mine has beaten me so much that […] I won’t come back’ [6:85–86].

### 5. Causal clauses

Causal clauses may use **ki**, but Belelli reports more frequent conjunctional expressions:
- **čü(n) (ki)** ‘since, because’.
- **ařā (ya ki)** ‘for, because’.
- **bi xātir (ya ki)** ‘for, because’.

The complementizer may be omitted in these multiword expressions. Example:
- **čün gi šü kird-ī=a bi-č-im a šü=y=a bi-kwiš-im** — ‘Since she got married, I shall go and kill this husband of hers’ [Laki_conv_1, 15:25–15:28].

### 6. Concessive clauses

The few attested concessive clauses use **har čī** ‘whatever, however much’. The complementizer can theoretically follow but is absent from the examples in the corpus:
- **pādišā har_čī ma-gīrd-ī va gīr ni-m-āy** — ‘However much the king might search, (the camel) would not be found’ [6:136].

The Subjunctive is used if the dependent event is presented as eventual.

### 7. Conditional clauses

The most common conditional conjunction is **a(ga)r** ‘if’. The mood and tense depend on the semantic type of condition.

**Realizable or possible present/immediate-future condition:**
- The protasis (if-clause) normally uses Present Subjunctive.
- The main clause uses Present Indicative with future/habitual meaning, or an Imperative.

Example:
- **agar si dit-a=t b-e-y …** — ‘If you give me your three daughters …’ [2:18].

Present Indicative in the protasis is rare but appears possible in conversational data.

If a realizable future condition must be completed before the main event, the protasis may use a Past form, usually Preterite or Pluperfect, functioning as a Past Subjunctive.

**Counterfactual condition in the past:**
- The protasis uses Past Subjunctive.
- The main clause uses Imperfect.

Example:
- **a(ga)r bi-zānis(t)-ā-m=a ma-hāt-im** — ‘If I had known, I would have come’ (Fattah 2000: 736).

Belelli explicitly says it remains unclear whether Imperfect can also occur in the protasis with a counterfactual meaning; an example from Fattah is ambiguous between a real past situation and a counterfactual reading. Do not teach this alternative as settled.

Other conditional expressions:
- **va šartī (ki)** ‘on condition that’.
- **ma(ga)r (ya ki)** ‘unless’.
- **arā na** ‘if not, otherwise’.

### 8. Teaching safeguards and open issues

1. Teach **ki** as a highly frequent general complementizer, not as a marker restricted to one clause type.
2. Keep overt subordination separate from parataxis; absence of **ki** does not mean the clauses have no semantic relation.
3. Teach mood choice as semantically motivated, not as a mechanical tense-agreement formula.
4. Distinguish restrictive, non-restrictive and intermediate relative clauses; preserve the pause/intonation distinction described by the source.
5. Do not assume every **=ī** is a relative marker; it is formally ambiguous with other morphemes.
6. Purpose clauses select Subjunctive in the documented finite constructions; infinitival examples are fewer and cautiously analysed.
7. Do not invent comparison adverbial examples: none are attested in the corpus.
8. Keep the two conditional patterns separate: realizable present/future vs past counterfactual.
9. Mark the possible counterfactual Imperfect in the protasis as unresolved.
10. Preserve the source's Latin transcription, example provenance and Harsini dialect label; do not silently recast examples into Avasin orthography.

### Sources checked

- Belelli (2021), §§3.14.1–3.14.2.4, pp. 195–211; examples (411)–(463): https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
- Official open-access monograph record and bibliographic details: https://unora.unior.it/handle/11574/204065
- Direct PDF and contents/pagination: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

### Research status after this addition

The audit now covers the Harsini syntax chapter's coordination, complement clauses, relative clauses, adverbial clauses and conditional clauses. The next research block is Chapter 4 (word formation): derivation, reduplication and compounding. The syntactic notes remain research material and do not yet constitute learner-ready Laki lessons.

## 2026-12-08 — Word formation: comparative source check and dialect limits

Primary source: Belelli (2021), Chapter 4, “Word formation,” beginning at p. 213. The chapter treats derivation, reduplication and compounding in Harsini. The examples below retain the source's Latin transcription.

### 1. Harsini derivation: source-backed inventory

The source distinguishes suffixation from prefixation and explicitly reports that suffixation is more widespread.

**Suffixes documented in §4.1:**
- `-wāna, -wānik`: a limited set of nouns for accessories/jewellery, e.g. `kilik` ‘finger’ → `kilkawāna` ‘ring’; `mil` ‘neck’ → `milwānik` ‘necklace’.
- `-ar, -ān`: agent/action nouns from Present stems, including `-kar` ‘doer’, `-dar` ‘giver’, `-xwar` ‘eater’; some resulting forms participate in further suffixation or composition.
- `-ānī`: noun from noun, e.g. `lif` ‘member of a couple’ → `lifānī` ‘twin’.
- `-(y)atī`: a small number of nouns, e.g. `āzīyatī` ‘mourning’.
- `-āna`: nouns and adjective/adverbs, e.g. `čaq` ‘snap’ → `čaqāna` ‘finger snapping’.
- `-akī`: adjectives/adverbs from nouns, adjectives or adverbs, e.g. `šöw` ‘night’ → `šöwakī` ‘at night’.

The source separately lists occasional or borrowed suffixes such as `-ā`, `-īya` and `-an` as unproductive in Harsini. They must not be presented as freely productive native rules.

**Prefixes documented in §4.1:**
- `hām-`: shared possession of the quality/property expressed by the base; examples include `sā` ‘shadow’ → `hāmsā` ‘neighbour’.
- `nā-`: negative/opposite meaning, e.g. `xwaš` ‘good, happy’ → `nāxwaš` ‘sick’; `řāhat` ‘comfortable’ → `nāřāhat` ‘uncomfortable’.
- `lā-`: occurs in occasional, highly lexicalized loans; not a productive general rule.
- `bī-` ‘without’ and `bā-` ‘with’ occur in forms such as `bīkār` ‘unemployed’, `bīčāra` ‘hopeless’, `bāxavar` ‘informed’ and `bāhuš` ‘intelligent’. Belelli notes that these forms may also be analysed as compounds, so their classification is not always unambiguous.

### 2. Reduplication: structural patterns

Belelli §4.2 reports reduplicated complex lexemes, mostly adjectives/adverbs but also nouns. Their meanings commonly involve repetition, distribution or intensity.

Attested patterns include:
- Direct juxtaposition: `tön` ‘quick’ → `töntön` ‘very quickly’; `zü/zī` ‘early’ → `zīzī` ‘very early’.
- Sound imitation: `taktak` ‘knock’, `čiřčiř` ‘drip’, `wāpwāp` ‘bow-wow’, `qwitqwit` ‘cluck-a-luck’, `myowmyow` ‘meow-meow’.
- Linking vowel or conjunction: `kiz` ‘burning sensation’ → `kizakiz`; `qwit` ‘cackle/cluck’ → `qwitöqāt`. The source treats the linker in `düredür` as uncertain; do not identify it confidently with Persian Ezafe.
- Change within the repeated element: vowel change (often to /ā/) or initial consonant change (often to /m/), sometimes with a linker. The source also records a form whose second element is an Arabic broken plural: `řasm` ‘tradition’ → `řasmřosüm` ‘customs and traditions’.

These are source-attested Harsini patterns, not a complete productive template for every Laki dialect.

### 3. Compounding: classification

Belelli §4.3 distinguishes:
- **Copulative compounds:** two coordinated elements contribute jointly to the meaning; some are juxtaposed and others use `=ö`.
- **Determinative compounds:** one element specifies or modifies the other. The ordering of head and modifier is not uniform across all examples.

Some compounds may accept further derivational morphology. The boundaries between prefix-like elements and compound constituents are not always clear; in particular, `bī-` and `bā-` forms require cautious analysis.

### 4. Comparative check: Češin Laki

Rasekh-Mahand (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” DOI 10.1515/9783111168852-007, is an independent fieldwork-based description of another Laki variety. It compares selected nominal features with Harsini and Kakavandi, but it does **not** provide a parallel systematic account of derivational suffixes, reduplication and compound classes. It therefore cannot be used to confirm that the full Harsini Chapter 4 inventory is shared by Češin.

The paper does, however, refer to Belelli's observation of an “open compound construction” among features shared by Laki and Kurdish varieties. This is a useful comparative lead, not evidence that every Harsini copulative/determinative pattern is identical in Češin. Rasekh-Mahand also emphasizes internal variation across Laki varieties; its data show that nominal morphology and clitic behaviour can differ between Češin, Harsini and Kakavandi.

### 5. Comparative conclusion and editorial decisions

1. **Confirmed for Harsini:** the derivational, reduplicative and compound patterns listed above, with the productivity restrictions and ambiguities stated by Belelli.
2. **Not yet confirmed Laki-wide:** the exact suffix inventory, the productivity of each affix, the full reduplication templates, and the distribution of copulative versus determinative compounds.
3. **Comparative lead only:** open-compound construction is mentioned as a broader Laki/Kurdish feature, but its structural details need a dialect-by-dialect source audit.
4. **Do not conflate processes:** lexical compounding in Chapter 4 must be distinguished from complex predicates formed with verbal particles/light verbs in Chapter 3 and in Belelli's separate work on Laki verbal particles.
5. Keep all source examples in their original Latin transcription. Avasin orthographic adaptation requires a separate, explicitly labelled editorial and native-speaker validation step.

### Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Chapter 4, “Word formation,” pp. 213 onward. Official open-access record: https://unora.unior.it/handle/11574/204065 ; direct PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” DOI: https://doi.org/10.1515/9783111168852-007 ; open chapter PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Belelli, Sara (2024), “Laki Nominal Morphology in Historical and Comparative Perspective,” *Studia Iranica* 53(1), 7–37, DOI: https://doi.org/10.2143/SI.53.1.3295459. This is relevant to nominal morphology and historical comparison, not a substitute for a direct Chapter 4 dialect comparison.

### Research status after this addition

The Harsini word-formation chapter has now been audited at the level of derivation, reduplication and compounding, and a separate Češin source has been checked for what it does—and does not—corroborate. The research record remains a source-linked audit, not a completed learner-facing Laki lesson or a validated unified Laki standard. A next useful block is to inspect the separate literature on Laki verbal particles and open/complex predicates, keeping it distinct from lexical word formation.

## 2026-12-08 — Laki verbal particles: separate audit of complex predicates

Primary source: Sara Belelli (2022), “Laki Verbal Particles,” in *Studies in Iranian Linguistics and Philology*, pp. 43–66. This article is a separate study of verbal particles and complex predicates; it should not be collapsed into Chapter 4 lexical word formation.

### 1. Corpus and evidence limits

Belelli states that the description is based primarily on a small corpus of Kākāvandi Laki oral materials collected in Lorestān and Kermānshāh in 2014. It is supplemented with Aleshtar materials from Lazard (1992), lexicographic entries (especially Kiyāni Kulivand 2011), and examples from Laki-Kermānshāhi varieties of Harsin and Sarmāje-Hosseinkhāni. The author explicitly says that the available data are fragmentary and sometimes contradictory, and that further dedicated fieldwork is needed.

Accordingly, the four particles below are a documented frequent set in the varieties covered by this study, not a fully established universal inventory for every Laki-speaking community.

### 2. Morphosyntactic behaviour

The four particles identified are **ör, ēr, (i)rā and ā**. In Kākāvandi and Laki-Kermānshāhi data, they commonly attach as clitics to the end of a conjugated verb and are glossed `=PSTV`. Preverbal variants also occur, especially in the Aleshtar materials. Infinitives in lexicographic citation forms tend to show preverbal placement.

The article distinguishes these verbal particles from formally similar bound postpositions. The postpositions do not normally occur independently; they combine with prepositions to form circumpositional constructions and attach to the end of a modified nominal. Formal similarity does not mean that the verbal and nominal functions are identical.

### 3. Individual particles

**ör — upward direction, extension and telicity**
- Its prototypical spatial meaning is ‘up/upwards’, especially with motion verbs.
- It can express upward movement, lifting or moving something aside, reaching a limit/goal, and in some combinations a telic or idiomatic meaning.
- Example from Harsin: `ma-paṛ(-ē)=ör` in a sentence translated ‘This one jumps up, onto the woman’s neck.’
- Example from Kākāvandi: `dā=y-ōr` in a context translated ‘We would set up/pitch a tent.’
- The author notes that the spatial contribution can become weak or opaque in many complex predicates. Some combinations with light verbs such as ‘do’ have more idiomatic meanings.
- Aleshtar examples show preverbal `ōwr`; this positional difference may have dialectological significance but requires further investigation.

**ēr — downward, inward and outward readings**
- Its basic value contrasts with `ör`: movement down from a higher place.
- It also has inward/into and inside readings, depending on the verb and the container-like landmark.
- With verbs expressing extraction, it can indicate movement outward from a container; some figurative extensions are also recorded.
- Example from Kākāvandi: `m-āž-in=ī=ēr` ‘they throw it down/in.’
- Example from Harsin: `ōwird-im=as=ēr` is used figuratively for ‘I cursed her father’ (literally analysed by the author as bringing him out).
- The article notes that Harsin/Laki-Kermānshāhi can more often use a preverbal `dir` for ‘out’, so the distribution is not uniform.

**(i)rā — limited attestation**
- This particle has sparse attestation in the textual corpora, even though lexicographic lists report it with a broader set of verbs.
- Lexicographic descriptions associate it with downward direction, abundance, firmness or force, but the article emphasizes that primary-text evidence is scarce.
- One Harsin example from Fattah is `gird-im=ē=rā`, translated ‘I besieged/surrounded the house.’
- The author mentions a possible ‘around’ reading in this example but explicitly notes the lack of further primary-data examples. Do not teach a broad productive ‘around’ rule from this single token.

**ā — return and aspectual development**
- Its basic spatial value is ‘back’, especially with a limited set of motion verbs.
- Example from Harsin: `hāt-im=as=ā` ‘I have come back.’
- It can also contribute repetition, reiteration, reciprocity or return to a previous state.
- With ‘be’, it can express becoming or returning to a state: a Kākāvandi example is translated ‘He came back to life.’
- In one Harsin complex with `kird` ‘do’, the particle contributes the meaning ‘open’ (e.g. `dar qār kird=ow`, ‘he opened the entrance of the cave’). This is a lexicalized/semantically specialized combination, not a general translation rule for the particle.
- Belelli regards `ā` as the most advanced in grammaticalization among the four particles, with a stronger aspectual function and more flexible placement in the verb phrase.

### 4. Editorial distinctions for the Laki courses

1. Teach verbal particles as a distinct topic in the morphology/grammar course, not as ordinary derivational suffixes.
2. Keep the four forms' source-specific spellings and attachment positions intact in research records.
3. Distinguish the verbal-particle complex predicate from noun/adjective compounds and from nominal-plus-light-verb complex predicates.
4. Label each example by variety and source: Kākāvandi, Aleshtar, Harsin/Laki-Kermānshāhi, or Sarmāje-Hosseinkhāni.
5. Mark `(i)rā` as low-confidence/low-attestation in corpus data; do not generate exercises implying a complete productive paradigm.
6. Do not infer that every postverbal particle has one fixed English equivalent. Spatial meaning, aspectual extension and lexicalized meaning depend on the verb and context.
7. Do not assume that postverbal placement is universal: Aleshtar sources include preverbal examples.
8. Preserve the distinction between verbal particles and formally similar bound postpositions used in circumpositions.

### Sources checked

- Belelli, Sara (2022), “Laki Verbal Particles,” in *Studi di Linguistica e Filologia Iranica / Studies in Iranian Linguistics and Philology*, pp. 43–66. PDF: https://dspace.unitus.it/server/api/core/bitstreams/e8569806-bf1c-46d6-b685-503ee26f1bd5/content
- Belelli (2021), *The Laki variety of Harsin*, especially §3.13 and the Harsin examples cited in the 2022 article: https://unora.unior.it/handle/11574/204065
- Kiyāni Kulivand (2011), cited by Belelli (2022) for lexical combinations of particles and verbs; the lexicon should be consulted directly before treating its lists as attested conversational usage.

### Research status after this addition

The audit now separates three related but non-identical domains: (a) lexical derivation/reduplication/compounding in Belelli (2021), Chapter 4; (b) complex predicates involving verbal particles and light verbs; and (c) nominal compounds and bound postpositions. The verbal-particle article itself warns that its corpus evidence is fragmentary. A next research step is to cross-check the 2022 article's four-particle analysis against the original Harsin and Kākāvandi source passages and then compare it with the relevant Laki-Kermānshāhi dialect descriptions, without treating dictionary lists as equivalent to corpus evidence.

## 2026-12-08 — Primary-example cross-check: verbal particles in Harsin and Kākāvandi

This entry cross-checks the 2022 particle analysis against the Harsini grammar's §3.13.2.2 and the cited primary-text/conversation examples. It refines the earlier summary: source spellings and dialect labels must be retained separately.

### 1. ÖR: examples and evidential strength

**Harsin (Belelli 2021, Text 5, example 5:46; repeated as Belelli 2022, example 1):**
- `ī=a sar mil žin-a ma-paṛ(-ē)=ör`
- Glossed ‘This one (the child) jumps up onto the woman’s neck.’
- The particle reinforces the upward trajectory of `paṛīn` ‘fly, jump’; the PP identifies the higher landmark.

**Harsin (Belelli 2021, Text 5, example 5:28; repeated in Belelli 2022, example 3):**
- `řün-a ma-gir-ē=ōr=i`
- Glossed ‘He picks up/puts aside the butter.’
- The source analyses the meaning as ‘up and away/aside’ rather than a simple vertical movement.

**Kākāvandi (Darb-e Gonbad 1, 00:19–00:21; Belelli 2022, example 4):**
- `yē čādir-ī hatar dō māl-al-mān dā=y-ōr`
- Glossed ‘We would set up/pitch a tent, like a tent for two households.’
- This is a separate Kākāvandi example, not a Harsin example.

**Kākāvandi (Darb-e Gonbad 1, 00:41–00:47; Belelli 2022, example 5):**
- A construction with `bi-cīn-y-ōr`, translated as collecting/gathering items ‘up’ to a full amount/limit.
- Belelli analyses the particle's contribution as telic: it profiles reaching a final endpoint/goal.

**Lexicographic vs corpus evidence:** Kiyāni Kulivand (2011) lists `ör` with nearly one hundred verbs, making it the most productive particle in that lexicon. That large list is not equivalent to nearly one hundred independently verified spontaneous corpus examples. The primary-text evidence above supports several semantic extensions, but the article says that in many complex predicates the particle's contribution is weak, opaque or idiomatic.

### 2. ĒR / =(e)r: source spellings and dialect differences

**Harsin (Belelli 2021, Text 6, example 6:48; discussed in Belelli 2022, example 17):**
- `min=īš bow(a)=ē ōwird-im=as=ēr=ē`
- Glossed ‘I cursed her father too’, literally analysed as ‘I brought her father out.’
- The Harsini grammar's §3.13.2.2 writes the particle as `=(e)r` in its summary and example (303), while the 2022 article uses `ēr` in its cross-variety discussion. These are source transcription conventions; do not silently normalize them into one Avasin spelling.

**Kākāvandi (Belelli 2020, §23; Belelli 2022, example 13):**
- `ē sar=ā m-āž-in=ī=ēr`
- Glossed ‘From the upper edge of the gravepit, they throw it down/in.’
- This supports a downward/inward interpretation in Kākāvandi.

**Aleshtar (Lazard 1992, IV.7 and IV.16; Belelli 2022, examples 14a–15):**
- `ēr` is used for ‘inside/in(to)’ with a container-like landmark, and also ‘out of’ with an extraction verb.
- This is important: the particle's spatial interpretation depends on the verb and the container/landmark relation; it cannot be taught as a single invariant translation ‘down’.

**Harsin and the outward direction:** Belelli reports that Harsin more commonly uses preverbal `dir` for ‘out/exit’ in Fattah (2000: 436–442). Belelli (2021) explicitly says the postverbal particle account for outward movement is not supported by additional examples in her own primary data. Therefore the Harsin `=(e)r` example should not be used to claim that all outward constructions in Harsin require this particle.

### 3. (I)RĀ: evidence remains especially weak

- Belelli (2022) says the particle has scant attestation in Laki and Laki-Kermānshāhi textual corpora.
- Kiyāni Kulivand's dictionary lists many combinations and meanings such as downward movement, abundance or firmness, but these are lexicographic descriptions.
- The one cited Harsin/Laki-Kermānshāhi example from Fattah (2000: 448), `māt-a gird-im=ē=rā`, means ‘I besieged/encircled the house.’
- Belelli explicitly cautions that the proposed ‘around’ reading is not supported by further primary Laki examples.
- Harsini grammar §3.13.2.2 prints the form as `=(i)rā/=(a)rā`; retain this form in the Harsini-specific record.

### 4. Ā: return, repetition and change of state

**Harsin (Belelli 2021, Text 6, example 6:113):**
- `hāt-im=as=ā` — ‘I have come back.’

**Harsin (Belelli 2021, Text 4, example 4:134):**
- `dar qār kird=ow` — ‘He opened the entrance of the cave.’
- The Harsini grammar treats this `=ow` example as a rare/special combination with `kird-`; do not automatically rewrite it as `=ā`.

**Kākāvandi (Belelli 2020, §21):**
- A construction with `mow=ā` describes becoming upright/straight again after falling.
- **Kākāvandi (Belelli 2020, §12):** `zenī bi=as=a` is glossed ‘He came back to life.’
- The 2022 article analyses `ā` as more grammaticalized than the other three particles, with repetition, reiteration, reciprocity, return to a previous state and some change-of-state functions.

### 5. Corrected teaching and archive rules

1. **Do not merge dialect examples:** Harsin, Kākāvandi, Aleshtar and Sarmāje-Hosseinkhāni examples must be labelled individually.
2. **Do not merge transcriptions:** preserve Harsini `=(e)r` where the 2021 grammar uses it and `ēr` where the 2022 article uses it. Record the source convention alongside each example.
3. **Distinguish source types:** corpus example, published narrative text, conversation recording, older elicited/descriptive example and dictionary entry are different evidence classes.
4. **Do not overstate productivity:** the nearly 100 `ör` combinations come from a lexicon; the particle's semantic contribution in actual corpus constructions can be weak or opaque.
5. **Do not teach `ēr` as only ‘down’:** documented values include down, in/inside and out, conditioned by the verb and spatial configuration.
6. **Keep `(i)rā` provisional:** the proposed ‘around’ value rests on one Harsin citation and needs more primary data.
7. **Keep `ā` and `=ow` distinct:** the Harsin ‘open’ example is written `=ow` in the 2021 grammar, not simply normalized to `=ā`.
8. **No audio verification claim:** this audit checked published transcriptions and the cited timestamps/metadata; it did not download, listen to or align the 514 MB Harsin audio archive.

### Sources checked

- Belelli, Sara (2022), “Laki Verbal Particles,” §§1.2, 2.1–2.4, pp. 46–60; examples 1–25: https://dspace.unitus.it/server/api/core/bitstreams/e8569806-bf1c-46d6-b685-503ee26f1bd5/content
- Belelli, Sara (2021), *The Laki variety of Harsin*, §3.13.2.2, pp. 155–157; examples (301)–(310): https://unora.unior.it/handle/11574/204065
- Harsin corpus dataset, seven recorded texts and transcription PDFs, DOI 10.48564/unibafd-53x0k-zxv69: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

### Status after cross-check

The cross-check supports the existence of the four particles in the studied Laki/Laki-Kermānshāhi materials, but not a uniform four-particle paradigm with identical meanings and positions in every variety. The strongest direct Harsin examples for `ör`, `=(e)r` and `ā` are now tied to the Harsini grammar's text/example references. The `(i)rā` ‘around’ analysis remains explicitly weak. This remains research evidence, not learner-ready standardized orthography.

## 2026-12-08 — Comparative dialectology: Laki verbal particles vs Southern Kurdish preverbs

### 1. Main dialectological claim

Belelli (2022: 44) identifies the use of peculiar postverbal particles, alongside a related set of quasi-homonymous postpositions, as a feature that groups most Laki-Kermānshāhi varieties with Laki and distinguishes them from their closest neighbours: Southern Kurdish (SK), Gorani-Hawrami and Northern Lori. The author explicitly notes a partial exception: the Laki-Kermānshāhi variety of Sahne commonly uses SK-like preverbs.

This is a distributional/dialectological claim, not a claim that the particles have no historical or semantic parallels elsewhere. The same article traces cognate spatial elements across Iranian languages, and notes that related forms can develop along different semantic paths.

### 2. Correspondences documented by Belelli

| Laki particle | Local meaning reported | Comparison in the majority of SK varieties | Caution |
|---|---|---|---|
| `=ör` | upward movement; extension to lifting, reaching a limit/goal and idiomatic meanings | `(h)al-` / `(h)at-` (transcription varies by source) | Not a one-to-one lexical equivalent; some combinations differ in meaning |
| `=(e)r` | outward movement in the Harsini summary; broader article discusses context-sensitive spatial readings | `dar-` | Harsini also has preverbal `dir`, but Belelli says the suggested contrast is not supported by additional examples in her primary data |
| `=(i)rā/=(a)rā` | usually downward or around in the Harsini grammar's summary | `dā-` | The proposed ‘around’ reading is weakly attested in Laki primary texts |
| `=ā` | backward movement, repetition, return/change of state | `=aw(a), =awā, =ava, =ow` and variants | Aspectual and lexicalized readings have developed; Harsin also has one `=ow` example with `kird-` |

The correspondences are explicitly presented for comparison with the common SK preverbs; they should not be turned into translation equations or taught as exact equivalents in all dialects.

### 3. Evidence from a broader Laki–SK continuum

Ahmadi, Azin, Belelli and Anastasopoulos (2023), in “Approaches to Corpus Creation for Low-Resource Language Technology: the Case of Southern Kurdish and Laki,” describe a continuum within Laki-Kermānshāhi varieties: Laki-like features become more numerous moving from Sahne toward Harsin, while SK-like traits increase in the opposite direction. They identify Harsin as morphologically and lexically closest to Laki proper, and Sahne as closest to Southern Kurdish.

Among the features they list as Laki-like in Harsini and other Laki-Kermānshāhi varieties are:
- phonemic /v/ in `vitin` ‘say’, compared with SK `witin`;
- phonemic /ð/ in `dōm` ‘tail’, compared with SK `dom/dim` variants;
- second-person plural free pronoun `homa`;
- discontinuous Indicative marker `=a ma-`, with Sahne noted as an exception having `a-` like some SK varieties;
- use of postverbal particles such as `ōr` where common SK varieties use a preverb such as `hal-`;
- different adpositional forms, e.g. Laki `va` ‘to, at’ vs SK `wa`, and Laki `wiž` reflexive vs SK `xwa` and variants.

The same paper documents countervailing SK-like features in Laki-Kermānshāhi:
- second-person verbal endings `-ī(t)/-ītin` differ from the Laki forms `-ī(n)/-īnān, -īnō(n)`;
- third-person plural clitic `=yān` differs from Laki `=an, =ō(n)`;
- Laki-Kermānshāhi varieties share with SK the absence of past-transitive agent-marking forms that characterize Laki proper and Central Kurdish.

This reinforces the need to distinguish Laki proper from the transitional Laki-Kermānshāhi continuum instead of assuming that Harsini grammar represents every Laki dialect.

### 4. Important distinction: verbal particles vs ordinary preverbs

The comparative contrast is primarily about **placement and construction type**:
- In the varieties described by Belelli, particles generally cliticize to the end of the conjugated verb; Aleshtar data also contain preverbal variants.
- Common SK varieties more typically use preverbal elements such as `hal-`, `dar-` and `dā-`.
- With the same lexical verb, a Laki postverbal particle and an SK-like preverb can yield different or only partially overlapping meanings. Belelli gives the contrast between `hiz girtin` ‘rise/wake up’ and `ōr girtin` ‘pick up/put aside’, and between `hiz dā(y)n` ‘pick up/collect’ and `ōr dā(y)n` ‘erect/set up a tent; draw water’.

Thus the course should teach the particle as part of a verb-particle complex predicate, with meaning established from attested combinations, not as a free preposition or a mechanically interchangeable prefix.

### 5. Teaching implications for the two Laki courses

**Course 1 — introductory spelling/phonology:**
- Do not teach dialectological particle distinctions as spelling rules.
- Retain the source's Latin scholarly transcription in research notes.
- Any eventual Avasin-script representation must be based on a separately approved sound-to-grapheme mapping and native-speaker review.

**Course 2 — morphology and grammar:**
- Include a unit on verbal particles and complex predicates.
- Introduce the Laki vs Laki-Kermānshāhi vs SK continuum before presenting the four particles.
- Label each example by dialect and source; distinguish Harsin, Kākāvandi, Aleshtar and Sahne.
- Explain the broad correspondences with SK preverbs but avoid one-to-one translation claims.
- Include a caution that the Sahne variety is a partial exception to the usual Laki-Kermānshāhi postverbal pattern.
- Separate lexicalized combinations from transparent spatial uses and from aspectual uses.
- Do not teach a universal particle paradigm until more dialect-specific field data are available.

### 6. Sources checked

- Belelli, Sara (2022), “Laki Verbal Particles,” pp. 43–66, especially pp. 44–47, 51–53, 59–60 and §3: https://dspace.unitus.it/server/api/core/bitstreams/e8569806-bf1c-46d6-b685-503ee26f1bd5/content
- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.13.2.2, pp. 155–157: https://unora.unior.it/handle/11574/204065
- Ahmadi, Sina, Zahra Azin, Sara Belelli and Antonios Anastasopoulos (2023), “Approaches to Corpus Creation for Low-Resource Language Technology: the Case of Southern Kurdish and Laki,” *Proceedings of the Second Workshop on NLP Applications to Field Linguistics*, pp. 52–63, especially §2.2 and Table 1: https://aclanthology.org/2023.fieldmatters-1.pdf
- Belelli, Sara (2024), “Laki Nominal Morphology in Historical and Comparative Perspective,” *Studia Iranica* 53(1), 7–37, DOI 10.2143/SI.53.1.3295459: https://doi.org/10.2143/SI.53.1.3295459 (useful broader comparative framework, not direct evidence for verbal-particle paradigms).

### Research status after this addition

The audit now records the particle system as a dialectological feature within a continuum, rather than a universal marker for every Laki variety. The strongest comparison is between Harsini/Laki-Kermānshāhi postverbal particles and common SK preverbs, with Sahne as a documented exception and Laki proper distinguished by other morphosyntactic features. This evidence supports course planning but does not yet validate a unified Avasin orthographic representation or a full dialect-wide learner paradigm.

## 2026-12-08 — Ezafe, juxtaposition and open-compound marker: Harsin vs Češin

### 1. Harsini: ezafe exists, but juxtaposition dominates

Belelli (2021), §3.1.5.1, pp. 83–85, documents an ezafe clitic `=i` in Harsini. It can connect a nominal head to a dependent nominal, adjective, participle, numeral, adverb/adverbial phrase, pronoun or prepositional phrase. The relation may express qualification, possession, affiliation, specification or location.

Crucially, the author reports that simple juxtaposition is the dominant pattern in Harsini and that native speakers rarely realize the ezafe particle in speech. Examples from the corpus:
- `dit döwim` — ‘the second daughter’ (juxtaposition)
- `kwiř pādišā` — ‘the king’s son’ (juxtaposition)
- `dit=i döwim` — ‘the second daughter’ (with ezafe)
- `kwiř=i pādšā` — ‘the king’s son’ (with ezafe)
- `kāwiř=i zīyād` — ‘many sheep’
- `xišt=i tiɫā` — ‘a gold ingot’

Belelli notes substantial variation between speakers and within the same speaker; the causes are not established. Persian influence on the frequency of the comparable construction is raised as a possibility, not established as the sole explanation.

### 2. Harsini: distinguish ezafe =i from compound marker =a

The same section describes `=a` as a compound/open-compound linker, not as the same morpheme as ezafe `=i`. Its canonical structure is head noun + `=a` + determiner (usually adjective, less often noun), followed by the definite marker:
- `dit=a büčk-aɫ-a` — ‘the younger daughter’.

Belelli says the conditions selecting `=a` rather than `=i` are not fully clear. Definiteness and degree of semantic integration may matter. The construction also occurs with demonstrative adjectives. Therefore, a learner explanation must not label every linking vowel or every `=a` as ezafe.

The Persian-like `=e` is separately reported in a small number of cases, apparently borrowed as a fixed unit or occurring through code-switching/code-mixing; the author does not treat it as a productive Harsini ezafe allomorph.

### 3. Češin Laki: no ezafe particle in the reported field data

Rasekh-Mahand (2024), §4.1, pp. 239–240, reports that the speakers in the Češin field data do not use an ezafe particle; they simply juxtapose the head and dependent element. Examples include:
- `māšin barā-k=am` — ‘my brother’s car’
- `kor gujer=am` — ‘my last son’
- `nāma Ali` — ‘Ali’s letter’
- `nana Ahmad` — ‘Ahmad’s mother’

The paper compares Češin with Harsin and Southern Kurdish and explicitly says that Harsin has traces of ezafe but juxtaposition is dominant there too. Its conclusion is specific to the documented Češin speakers and data; it should not be generalized to every Laki variety.

### 4. Comparative matrix

| Feature | Harsini (Belelli 2021) | Češin (Rasekh-Mahand 2024) |
|---|---|---|
| Head + modifier without linker | Common; dominant tendency | Reported as the normal pattern |
| Overt ezafe | `=i` exists; rarely realized in speech; speaker variation | Not used in the reported field data |
| Open-compound linker | `=a`, distinct from ezafe; structure and conditioning partly unclear | Demonstrative `=a` is documented; do not assume it has the same syntactic distribution as Harsini compound marker |
| Persian-like `=e` | Rare/fixed or code-mixed examples; not productive according to Belelli | Not reported in the cited section |
| Evidence type | Seven-text Harsin corpus and field documentation | Natural field data, 89 minutes of audio/video, with elicitation where needed |

### 5. Course implications

**Course 1 — introductory writing/phonology**
- Do not turn the scholarly Latin clitic notation `=i` into an Avasin spelling rule without an approved sound-to-grapheme analysis.
- Do not insert visible ezafe vowels into every noun phrase: the documented Harsini speech pattern often has no overt linker.
- Keep dialect and transcription labels attached to every example.

**Course 2 — morphology and grammar**
- Teach nominal linking as a variable construction: juxtaposition, ezafe `=i` (where attested), and the distinct open-compound linker `=a`.
- Compare Harsin and Češin explicitly; the evidence supports dialect variation, not a universal Laki rule.
- Distinguish the compound marker `=a` from demonstrative `=a` and from definiteness markers by syntactic position and function.
- Note that Harsini ezafe may be omitted and that speaker-level variation remains unexplained.
- Before a generalized Laki lesson is written, add primary documentation from Kākāvandi and other varieties, particularly a direct check of Mohammadirad (2020) for Kākāvandi.

### 6. Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.1.5.1–3.1.5.2, pp. 83–85; §3.2, p. 89. DOI: 10.20378/irb-51703. PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 239–240. DOI: 10.1515/9783111168852-007. PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Aliyari Babolghani, Salman (2019), “Is Laki a Kurdish Dialect?” (comparative context; not used here as the primary source for the ezafe claims).

### Research status

This comparison falsifies a blanket statement that Laki either always has or never has ezafe. Harsini has a documented but variably realized `=i` ezafe, with juxtaposition dominant; Češin data report no ezafe particle and use juxtaposition. Harsini also has a distinct `=a` open-compound marker. The distinction between Harsini compound `=a` and Češin demonstrative `=a` requires careful syntactic analysis and must not be collapsed into one morpheme merely because the surface form is similar.

## 2026-12-08 — Critical follow-up: Kuhdasht Laki and the disputed status of ezafe

### 1. New primary comparative finding

Sahar Taghipour (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4), 548–575, DOI 10.1017/cnj.2021.32, explicitly argues that the Laki variety spoken in Kuhdasht (western Lorestan) **lacks ezafe in its nominal domain**. In modified or possessed noun phrases, no linking element appears between the head and its modifier/possessor. The author also rejects an analysis of the noun-internal `-a` as ezafe: the distribution is non-iterative, unlike ezafe in languages such as Sorani, and the marker is analysed as part of the Laki definiteness system.

This is important counter-evidence to any generalization from Harsini. It is not safe to say “Laki has ezafe” or “Laki has no ezafe” without specifying the variety and the data source.

### 2. Scope of Taghipour's data

Taghipour's footnote 1 explicitly identifies the data as the variety spoken in **Kuhdasht city**, not Harsin, Češin or explicitly Kākāvandi. The article follows a classification treating Laki as a Southern Kurdish variety, while acknowledging classification debate. Its conclusions about the absence of ezafe and the analysis of double definiteness must therefore be attributed to the Kuhdasht variety investigated.

Taghipour's analysis:
- Laki definite nouns can show a DP-internal definite marker and a phrase-final definite marker in modified definite noun phrases.
- The two markers are not analysed as an ezafe linker plus a definite suffix.
- The DP-internal `-a` is analysed as definite agreement between D and N in anaphoric definite DPs.
- The phrase-final marker realizes D.
- Double definiteness and number movement are restricted to anaphoric definite DPs; demonstratives distinguish anaphoric and deictic interpretations.

These are syntactic analyses proposed by the author, not simply surface transcription facts. Teach them as an academic analysis with attribution, not as uncontested universal Laki rules.

### 3. Reconciliation with Belelli (2021) and Rasekh-Mahand (2024)

The sources now show a dialect-specific picture:

| Variety | Source and data scope | Ezafe finding | What must not be inferred |
|---|---|---|---|
| Harsini | Belelli 2021, field corpus from Harsin and Parive | A generalized `=i` is available but rarely realized; juxtaposition dominates; strong speaker and within-speaker variation | Do not generalize to all Laki-Kermānshāhi or Laki proper |
| Kuhdasht Laki | Taghipour 2021, variety spoken in Kuhdasht city | No nominal ezafe linker; DP-internal `-a` is not ezafe but part of definiteness marking | Do not transfer the analysis automatically to Harsin, Češin or Kākāvandi |
| Češin Laki | Rasekh-Mahand 2024, field data from the Ahl-e Haqq community | Speakers in the reported data use juxtaposition and no ezafe particle | Do not generalize from this community to all Laki |
| Kākāvandi Laki | Belelli 2020 grammatical sketch and Darb-e Gonbad texts; the ezafe issue has not yet been independently extracted and checked here | **Unresolved in this audit** | Do not assume it matches Harsin or Kuhdasht |

### 4. Correction to earlier audit wording

Earlier audit entries compared Harsini and Češin and described Harsini `=i` as ezafe. That description remains valid for the Harsini data. However, the broad introductory sentence “Laki has a documented but variably realized `=i` ezafe” must be understood as **Harsini-specific**, not a language-wide generalization. Taghipour's Kuhdasht data supply a direct counterexample to a universal ezafe analysis.

The previous suggestion that the next step would be a direct Kākāvandi check remains open; this follow-up did not establish Kākāvandi ezafe behaviour. Belelli (2021) explicitly says the Kākāvandi dialect was beyond the scope of the book's main grammatical description, even though a few Kākāvandi samples were recorded.

### 5. Course implications

**Course 1 — introductory writing/phonology**
- No orthographic representation for ezafe should be prescribed from these sources alone.
- Keep the source forms and dialect labels visible in the research archive.
- Do not add a written linker to learner text where the documented variety has none.

**Course 2 — morphology and grammar**
- Introduce the noun phrase through dialect-labelled patterns, not a single “Laki ezafe rule”.
- Contrast Harsini's optional/variable `=i` with Kuhdasht and Češin juxtaposition.
- Present Taghipour's double-definiteness account separately from the ezafe analysis.
- Mark Kākāvandi as an evidence gap until Belelli (2020) and other direct Kākāvandi materials are checked.
- In any future lesson, distinguish the surface form `-a` as a definite marker from Harsini compound marker `=a`; identical-looking forms need not be the same morpheme.

### 6. Sources checked

- Taghipour, Sahar (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4), 548–575, especially §§1–4 and footnote 1. DOI: https://doi.org/10.1017/cnj.2021.32
- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.1.5.1–3.1.5.2, pp. 83–85. DOI: https://doi.org/10.20378/irb-51703
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 239–240. DOI: https://doi.org/10.1515/9783111168852-007
- Belelli, Sara (2020), “Una leggenda in laki da Darb-e Gonbad (Lorestān, Iran),” *Annali Sezione Orientale* 80(1–2), 80–109, DOI: https://doi.org/10.1163/24685631-12340094. This is a Kākāvandi text and dialectological note, but the ezafe question remains to be checked directly.

### Research status

The current evidence supports a three-way contrast: variable ezafe in Harsini; no nominal ezafe in the Kuhdasht variety described by Taghipour; and no ezafe in the reported Češin field data. Kākāvandi remains unresolved. The audit therefore rejects a single generalized Laki ezafe rule and requires variety labels for every nominal-linking claim.

## 2026-12-08 — Kākāvandi nominal ezafe: primary-source verification

Sara Belelli (2020), “Una leggenda in laki da Darb-e Gonbad (Lorestān, Iran),” §2.2 “Nome,” p. 85, directly describes the nominal phrase in Kākāvandi Laki (LK). The article's Darb-e Gonbad sample comes from fieldwork in 2013–2014; the author identifies the local speech as Kākāvandi Laki.

The source states that Kākāvandi ezafe is a central vowel clitic `=i`, exceptionally realized in particularly careful speech. More commonly, the dependent element is juxtaposed after the head without a linker.

Examples:
- `ē tirafal=i māāšt=a` — ‘(from) these parts of Māhidāšt’ (overt ezafe).
- `māl fīlṭānakas` — ‘the house of a certain person’ (juxtaposition, no overt linker).

### Updated comparison

| Variety | Source | Finding |
|---|---|---|
| Harsini | Belelli 2021, §3.1.5.1, pp. 83–85 | `=i` exists but is rarely realized; juxtaposition dominates; speaker variation |
| Kākāvandi (Darb-e Gonbad) | Belelli 2020, §2.2, p. 85 | `=i` exceptionally realized in careful speech; juxtaposition more common |
| Kuhdasht city variety | Taghipour 2021 | Author argues nominal ezafe is absent; internal `-a` belongs to definiteness marking |
| Češin (Ahl-e Haqq community) | Rasekh-Mahand 2024, §4.1, pp. 239–240 | No ezafe particle in the reported field data; juxtaposition |

### Geographic caution

Darb-e Gonbad is in Kuhdasht County, but Belelli explicitly documents Kākāvandi Laki there. This must not be conflated with Taghipour's Kuhdasht city variety merely because both are within the broader county/region. The dialect label and actual field site matter.

### Course implications

- Course 1: do not prescribe a written ezafe vowel as a general spelling rule. Keep `=i` as source clitic notation until the Avasin sound-to-grapheme mapping is separately approved.
- Course 2: teach nominal linking as dialect-specific variation. Compare Harsini and Kākāvandi (both rare/controlled `=i`, juxtaposition dominant) with Kuhdasht city and Češin (no ezafe in the cited descriptions).
- Retain the original scholarly transcription and gloss for each example; do not convert it to Avasin script without a separate phonological and orthographic review.

### Source

Belelli, Sara (2020), “Una leggenda in laki da Darb-e Gonbad (Lorestān, Iran),” *Annali Sezione Orientale* 80(1–2), 80–109, §2.2, p. 85. DOI: https://doi.org/10.1163/24685631-12340094. Author post-print: https://unora.unior.it/retrieve/dfd1bedd-7165-d55a-e053-3705fe0af723/Una%20leggenda%20in%20Laki_%28post-print%29_Sara%20Belelli.pdf

### Research status

Kākāvandi is no longer an evidence gap for ezafe: the primary description directly records `=i`, exceptionally realized in careful speech, while juxtaposition is more common. The four-variety comparison is supported by direct descriptions but remains dialect-bounded; it does not establish a uniform rule for all Laki.

## 2026-12-08 — Definiteness, demonstratives and number: separating three nominal systems

### 1. Kuhdasht Laki: two types of definite DP

Taghipour (2021), based on the Laki variety spoken in Kuhdasht city, distinguishes **anaphoric** and **deictic** definite noun phrases.

- Anaphoric definiteness identifies a referent already familiar in the discourse or known to the speaker and hearer.
- Deictic definiteness identifies a referent by pointing to it in the speech situation (for example, an entity physically present and visible).

The author argues that the two types have different syntactic and prosodic behaviour. In the analysis, the double marking found in modified anaphoric definite DPs is not simply two interchangeable definite suffixes: the DP-final marker realizes D, while the DP-internal marker is analysed as a reflex of agreement between D and N. This is the author's formal syntactic account, not an uncontested description of every Laki dialect.

### 2. Double definiteness is restricted, not universal

In the Kuhdasht data:
- A bare definite noun phrase has one DP-final definite marker.
- A modified anaphoric definite DP can show a DP-internal marker on the noun and a DP-final marker on the last modifier.
- With multiple modifiers, the DP-final marker occurs on the last modifier, not on every modifier.
- The two markers have different stress and host-sensitivity properties.
- The author argues that the double-marking pattern is restricted to anaphoric definite DPs; it is not the general pattern for all definite or demonstrative phrases.

The paper explicitly warns against treating the Laki pattern as identical to Scandinavian double definiteness despite the surface similarity.

### 3. Demonstratives in the Kuhdasht data

Taghipour identifies two DP-initial demonstratives:
- `i` ‘this’: deictic only in the analysis.
- `a` ‘that’: can have a deictic or an anaphoric interpretation.

The distinction is semantic and syntactic:
- Deictic ‘that’ points to an entity in the immediate context; the DP-final marker is not stressed in the same way, and the DP-internal agreement marker is absent.
- Anaphoric ‘that’ refers to an entity already familiar from prior discourse or shared knowledge; it patterns with anaphoric definite DPs and can show double marking.
- ‘This’ is analysed as deictic only.

Thus demonstrative identity alone is not enough to determine the structure; the intended reading matters.

### 4. Number marking interacts with definiteness

Taghipour reports that Laki has singular and plural; singular is unmarked. In modified indefinite DPs, the plural marker `-al` appears on the noun. In modified definite DPs of the anaphoric type, the plural marker appears phrase-finally on the last modifier. In demonstrative DPs, the position depends on the reading: deictic demonstratives pattern with indefinite DPs (plural on the noun), while anaphoric `a` ‘that’ patterns with anaphoric definite DPs (plural phrase-finally).

This is a central morphosyntactic interaction, not merely a phonological alternation of a plural suffix.

### 5. Češin: definite suffix -a, plural -ela, demonstrative particle =a

Rasekh-Mahand (2024), §4.1, pp. 236–240, documents a related but distinct system in Češin:
- Stressed suffix `-a` marks definite nouns/NPs whose referents are recoverable in discourse or identifiable to the hearer; generic nouns lack it.
- Definite plural is `-ela`, analysed as plural `-al` plus definite `-a`; it is used with count nouns and not mass nouns.
- A separate unstressed demonstrative particle `=a` attaches at the end of a noun or whole NP determined by a demonstrative adjective.
- In complex NPs, the demonstrative particle occurs at the very end, after the dependent modifier.
- The article's examples include `a boy=a` ‘that bride’, `i daftar=a` ‘this notebook’, and `a gol-el=a` ‘those flowers’.

Crucial editorial distinction: the stressed definite suffix `-a` and the unstressed demonstrative particle `=a` are described in separate subsections and have different functions. Do not merge them into one morpheme because their written forms resemble one another.

### 6. Harsini: keep Belelli's analysis separate

Belelli (2021) documents Harsini definite and indefinite markers, demonstratives and an open-compound construction. Harsini also has a demonstrative-related `=a` construction and a separate compound linker `=a` discussed in the nominal chapter. Similar surface notation does not establish that the Harsini, Češin and Kuhdasht markers are all the same morpheme. Their position, stress, host, syntactic environment and interpretation must be compared separately.

### 7. Comparative status matrix

| Feature | Kuhdasht city (Taghipour 2021) | Češin (Rasekh-Mahand 2024) | Harsini (Belelli 2021) |
|---|---|---|---|
| Definite singular | `-a` in the article's analysis | stressed `-a` | definite markers described in §3.1 |
| Definite plural | `-al` distribution depends on DP type; phrase-final in anaphoric modified DPs | `-ela` (< PL `-al` + DEF `-a`) | plural and definiteness described separately |
| Demonstratives | `i` ‘this’; `a` ‘that’, deictic/anaphoric distinction | demonstrative adjective plus final `=a` particle | demonstrative system in §3.2 |
| Double definiteness | restricted to anaphoric definite DPs in the author's analysis | not established by the cited chapter | do not infer Taghipour's analysis for Harsini |
| Ezafe | no nominal ezafe in the variety described by Taghipour | no ezafe particle in the reported field data; juxtaposition | variable `=i`, juxtaposition dominant |
| Plural location | noun in indefinite/deictic; phrase-final in anaphoric definite | suffix `-ela` on count nouns | separate Harsini pattern; compare directly before generalizing |

### 8. Course implications

**Course 1 — introductory writing/phonology**
- Do not represent the various scholarly `-a`, `=a`, `-al` and `-ela` forms as one simple spelling rule.
- Keep stress and clitic/suffix status visible in research documentation.
- Avasin orthographic forms require a separate approved phoneme-to-grapheme mapping; the scholarly Latin notation is not itself an Avasin spelling standard.

**Course 2 — morphology and grammar**
- Separate nominal definiteness, demonstrative deixis, anaphoric reference, plural marking and ezafe into distinct but interacting topics.
- Teach the Taghipour double-definiteness account as Kuhdasht-specific and explicitly attribute the formal analysis to the author.
- Contrast the Češin stressed definite `-a` with its unstressed demonstrative particle `=a`.
- Do not assume that Harsini or Kākāvandi has the same demonstrative and number system as Kuhdasht.
- Add a dedicated lesson subsection on how plurality is realized in definite vs indefinite NPs, only after each variety's examples have been checked.

### 9. Sources

- Taghipour, Sahar (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4), 548–575, especially §§2, 5.3, 6 and 6.2. DOI: https://doi.org/10.1017/cnj.2021.32
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 236–240. DOI: https://doi.org/10.1515/9783111168852-007
- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §§3.1–3.2, pp. 77–95. DOI: https://doi.org/10.20378/irb-51703

### Research status and caution

The nominal system cannot be reduced to a single suffix or a universal “Laki definite article” rule. Kuhdasht, Češin and Harsini sources describe overlapping but non-identical patterns. In particular, identical-looking `-a` and `=a` forms can have distinct grammatical functions. The current audit records the Kuhdasht analysis as a variety-specific proposal and the Češin forms as a separate field description; it does not transfer either system to all Laki varieties.


## 2026-12-08 — Nominal-system cross-check: indefinite marking, plural position and demonstrative =a

### 1. Kuhdasht: indefinite marking is not the absence of marking

A direct check of Taghipour (2021), §§2 and 5, clarifies a point that should not be simplified in teaching notes:

- The article reports the definite suffix `-a`.
- Indefinite DPs are marked by a phrase-final suffix `-i`; the absence of the definite markers is not, by itself, the article's diagnostic for an indefinite DP.
- In modified indefinite DPs, plural `-al` remains on the noun.
- In modified anaphoric definite DPs, plural marking is realized phrase-finally on the last modifier.
- Demonstrative DPs must be classified by their interpretation before predicting the position of plural marking.

These are descriptions of the Kuhdasht-city variety investigated by Taghipour, not a pan-Laki paradigm.

### 2. Češin: three separate nominal markers must remain distinct

Rasekh-Mahand (2024), §4.1, pp. 236–240, directly documents the following in the Češin field data:

- Stressed definite suffix `-a` on a noun/NP.
- Definite plural `-ela` (analysed as PL `-al` + DEF `-a`), with count-noun restrictions.
- Unstressed demonstrative particle `=a` at the right edge of a demonstrative NP; it follows the modifier in a complex NP.
- Indefinite marking by `yak`, `ew`, and/or suffix `-ī`, depending on the construction.

The surface resemblance between stressed `-a` and unstressed `=a` does not license treating them as one morpheme. Their prosody, syntactic position and function differ in the source description.

### 3. Comparative correction and teaching control

The previous audit's core contrast remains supported, but every table and lesson must label the variety:

| Topic | Kuhdasht city | Češin | Harsini |
|---|---|---|---|
| Definite marking | `-a`; double marking in a restricted anaphoric pattern | stressed `-a` | Belelli's own Harsini paradigm; do not import the Kuhdasht analysis |
| Indefinite marking | phrase-final `-i` in Taghipour's description | `yak`, `ew`, and suffix `-ī` | Belelli §3.1; check exact form and distribution before comparison |
| Definite plural | `-al` position depends on DP type | `-ela` | Harsini plural system needs its own source-based comparison |
| Demonstrative marker | `i` ‘this’, `a` ‘that’; interpretation-sensitive | demonstrative adjective + final unstressed `=a` | Belelli §3.2; distinguish demonstrative and compound uses |
| Ezafe | Taghipour argues no nominal ezafe linker | no ezafe particle in the reported field data | variable/rare `=i`; juxtaposition dominates |

### 4. Editorial rule for Course 2

Do not teach a single combined “definite/indefinite/ezafe suffix” chart. Teach these as separate grammatical categories, then show how they interact in each documented variety. Keep the Latin source forms, stress marks, clitic boundaries and glosses intact in the research layer. Any conversion into Avasin script requires a separate, explicitly approved orthographic analysis.

### 5. Sources checked

- Taghipour, Sahar (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4), 548–575, §§2, 5.2–5.3 and 6; DOI: https://doi.org/10.1017/cnj.2021.32. Cambridge Core: https://www.cambridge.org/core/journals/canadian-journal-of-linguistics-revue-canadienne-de-linguistique/article/definiteness-in-laki-its-interaction-with-demonstratives-and-number/3078DAA7002580658D038BA0AC860105
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 236–240; DOI: https://doi.org/10.1515/9783111168852-007. Open PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §§3.1–3.2, pp. 77–95; DOI: https://doi.org/10.20378/irb-51703.

### Research status

This cross-check strengthens the evidence for dialect-specific nominal systems and clarifies the role of indefinite markers and plural placement. It does not establish a unified Laki nominal paradigm. Harsini, Kuhdasht-city and Češin data remain separately labelled; further Kākāvandi comparison is needed for definiteness and demonstratives, beyond the already checked ezafe description.


## 2026-12-08 — Harsini plural morphology: suffixes, allomorphy and definite plurals

### 1. Core plural marker

Belelli (2021), §3.1.4, describes Harsini plural marking on count nouns and substantivized elements through stressed suffix `-al`. An allomorph `-l` occurs after stems ending in /ā/ and /a/.

Primary examples:
- `āyl-al` ‘children’ (Text 1:103).
- `čirāwā-l` ‘horses’ (Text 1:48).

Mass/uncountable nouns referring to collective, unitary or abstract entities normally do not occur in the plural. Unmarked nouns may be interpreted as singular or generic plural according to context; indefinite markers can also contribute to singular interpretation.

### 2. Definite plurals and stress

The plural suffix frequently combines with definite `-a`, forming definite plurals. Since the definite suffix attracts stress, the /a/ vowel of the plural suffix is reduced to /i/ in the resulting sequence. Belelli's example:
- `sar āyl-il-á` ‘the head of the children/kids’ (Text 1:134).

This is a morphophonological interaction between plural and definiteness, not evidence that the plural suffix is simply `-il` in every environment.

### 3. Marginal variation

Belelli also reports a marginal `-el` variant, apparently in the available corpus only with bound pronouns:
- `dit-el=e` ‘his daughters’ (Text 2:3).
- `žin-el=yān` ‘their wives’ (Text 4:165).

The author explicitly cautions that the available data are too limited to identify the conditions governing this variation. Do not present `-el` as a fully productive alternative without further evidence.

### 4. Demonstrative plural forms

Harsini plural demonstrative pronouns include `yānala` ‘these ones’ and `awānala` ‘those ones’. The source describes the forms as involving demonstrative material and plural morphology; their internal structure should be taught from the relevant demonstrative section, not collapsed into the ordinary noun plural suffix alone.

### 5. Comparative caution

Taghipour (2021) documents a different distribution of plural marking in Kuhdasht Laki: in modified indefinite DPs the plural marker is on the noun, while in modified definite DPs it appears on the last modifier. This syntactic mobility should not be imported into Harsini without evidence. The two sources describe different varieties and different analytical problems.

A broader comparative discussion in Belelli (2022) notes that plural types such as `-ala(ga)` occur in Laki-Kermanshahi and several southern dialect groups, while `-agān` is found in other Southern Kurdish subgroups. This supports regional variation, not a single pan-Laki suffix. The broad comparison is secondary context; the Harsini examples above remain grounded in the 2021 grammar.

### 6. Course implications

**Course 1 — introductory writing/phonology**
- Do not turn the scholarly Latin suffixes `-al`, `-l`, `-el` into Avasin spelling rules.
- Preserve the source's stress and morph boundaries in the research layer.
- Any Avasin-script representation requires a separately approved sound-to-grapheme analysis.

**Course 2 — morphology and grammar**
- Introduce Harsini `-al` as the regular plural marker for count nouns.
- Explain the conditioned `-l` allomorph and the interaction with definite `-a`.
- Label `-el` as marginal and corpus-limited.
- Separate ordinary nominal plural from plural demonstrative pronouns.
- Contrast Harsini suffixal marking with Taghipour's phrase-level plural placement in modified Kuhdasht DPs; do not generalize one variety's pattern to another.

### 7. Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.1.4, pp. 80–82, examples (59)–(63); §3.4.2 for plural demonstrative pronouns. DOI: https://doi.org/10.20378/irb-51703. Official record and PDF: https://unora.unior.it/handle/11574/204065
- Taghipour, Sahar (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4), 548–575. DOI: https://doi.org/10.1017/cnj.2021.32
- Belelli, Sara (2022), comparative discussion of plural suffixes and Southern Kurdish dialect groupings, *Laki Verbal Particles* volume context / related comparative material, p. 97 in the cited PDF extract. https://www.kurdipedia.org/files/books/2022/452963.PDF

### Research status

Harsini plural morphology is now documented with primary examples, conditioned allomorphy, definite-plural stress interaction and a cautious marginal variant. The corresponding Kākāvandi and Češin plural paradigms still require independent extraction before a cross-variety generalization can be made.


## 2026-12-08 — Češin plural morphology: definite plural -ela and comparison with Harsini

### 1. Primary description of Češin

Rasekh-Mahand (2024), §4.1, pp. 238–239, describes the definite plural suffix in the Laki of the Ahl-e Haqq community in Češin as `-ela`. The author analyses it as plural `-al` plus definite `-a`, with stress on the definite component and reduction of the unstressed plural vowel.

Primary examples:
- `koř-ela` ‘the boys’ (example 8).
- `dār-ela` ‘the trees’ (example 9).
- `ku-ela` ‘the mountains’ (example 10).
- `ča-la` ‘the wells’ (example 11).
- `nana-la` ‘the mothers’ (example 12).

The source states that this definite plural marks count nouns and does not occur on mass nouns. When the plural marker follows stems ending in /a/ or /ā/, the form is further reduced to `-la`.

### 2. Comparison with Harsini

Belelli (2021), §3.1.4, pp. 80–81, describes Harsini plural marking as stressed `-al`, with allomorph `-l` after /ā/ and /a/. When combined with definite `-a`, the plural vowel is reduced under the stress pattern, as in `āyl-il-á` ‘the children/kids’ (example 63).

The two descriptions therefore share a related morphological analysis, but the surface forms and paradigmatic presentation should remain variety-labelled:
- Harsini: ordinary plural `-al`, conditioned `-l`; definite plural illustrated by `-il-á`.
- Češin: definite plural `-ela`, reduced to `-la` after /a, ā/.

Do not collapse these into one spelling form or assume identical full paradigms. The sources differ in scope and in the categories they explicitly illustrate.

### 3. Contrast with Kuhdasht city

Taghipour (2021) describes a different interaction between number and DP structure in the Kuhdasht-city variety: plural marking can occur on the noun in indefinite and deictic patterns, but phrase-finally on the last modifier in modified anaphoric definite DPs. This is a syntactic distributional analysis, not merely an allomorph of the Harsini/Češin suffix. Keep it separate.

### 4. Kākāvandi evidence status

The currently checked Kākāvandi source (Belelli 2020, Darb-e Gonbad text) established the nominal ezafe pattern, but the plural paradigm has not yet been independently extracted and verified from that article. Kākāvandi plural marking therefore remains an open evidence item in this audit. Do not infer it from Harsini or Češin.

### 5. Course implications

**Course 1 — introductory writing/phonology**
- Do not turn `-al`, `-l`, `-ela`, `-la` or `-il-á` into Avasin orthographic rules.
- Retain the source transcription, stress and morpheme boundaries.

**Course 2 — morphology and grammar**
- Teach Harsini and Češin as related but separately documented paradigms.
- Explain the interaction between plural marking, definiteness and stress.
- State the count/mass noun restriction reported for Češin.
- Keep Taghipour's phrase-final plural placement in Kuhdasht as a distinct syntactic pattern.
- Leave Kākāvandi marked as unresolved until direct examples are checked.

### 6. Sources checked

- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 238–239, examples (8)–(12). DOI: https://doi.org/10.1515/9783111168852-007. Open PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.1.4, pp. 80–81, examples (59)–(63). DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065
- Taghipour, Sahar (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4), 548–575. DOI: https://doi.org/10.1017/cnj.2021.32

### Research status

A direct source-based comparison now exists for Harsini and Češin plural morphology. Their forms share a related PL/DEF analysis but are not identical in surface realization. Kuhdasht has a distinct phrase-level number-placement pattern in modified anaphoric DPs. Kākāvandi plural morphology remains unverified. No pan-Laki plural rule is justified by the current evidence.


## 2026-12-08 — Indefiniteness in Harsini, Češin and Kuhdasht: suffixes and phrasal placement

### 1. Harsini: -e / -ī, conditioned -īk, and ye

Belelli (2021), §3.1.3.2, pp. 77–79, describes two unstressed indefinite suffixes, `-e` and `-ī`. They may mark indefiniteness and, in some contexts, singularity:
- `put-ī` ‘a bin’ (Text 2:42).
- `dit-ī` ‘a daughter’ and `kwiř-ī` ‘a son’ (Text 4:112).
- `mādar-e` ‘a mother’ (Text 1:121).

After a noun ending in /a/, the suffix merges with the final vowel and surfaces as /e/: `parda → parde`, `jaʕba → jaʕbe`, `kala → kale`. In the corpus, `-e` and `-ī` appear to be in free variation; `-ī` is somewhat more frequent, but the author cannot establish precise distributional rules.

Before another suffixing element, the form `-īk` is common; the final /k/ may be absent in some attested combinations, so it is not an exceptionless rule. Compare `dit-īk=a` (Text 1:20) and `dit-ī=a` (Text 1:21), both ‘a daughter’ with following clitic material.

If an indefinite noun is modified, the indefinite suffix follows the modifier and behaves as a phrasal affix:
- `pišī gwijīn-e` ‘a little kitten’ (Text 2:44).
- `jawān=i bīkār-ī` ‘an unemployed young man’ (Text 5:6).

The quasi-article `ye`, derived from `yak` ‘one’, may occur before a noun or noun phrase: `ye küza` ‘a jug’. It frequently combines with an indefinite suffix for reinforcement, as in `ye žin-īk` ‘a woman’ and `ye pyā-ī` ‘a man’ (Text 7:1).

Indefinite suffixes can also follow quantifiers and indefinite expressions without necessarily indicating singularity, e.g. `čan midat-ī` ‘some time’ and `har āw-ī` ‘whichever water’. Thus, do not equate every occurrence of the suffix with a single English ‘a/an’.

### 2. Češin: parallel suffixes and post-modifier marking

Rasekh-Mahand (2024), §4.1, pp. 238–239, explicitly states that the indefinite markers in Češin are identical to those described for Harsin by Belelli (2021:77). The article illustrates:
- `ye det-ī` ‘a daughter’ and `ye koř-ī` ‘a son’ (example 5).
- `e māł det-ī hāt` ‘a girl came out of a house’ (example 6).
- `māł xās-ī` ‘a good house’ (example 7), with the indefinite suffix after the modifier.

This is a valuable direct statement of similarity, but the short Češin section does not independently reproduce the full Harsini alternation and clitic-conditioned `-īk` details. Those details should be attributed to Harsini unless additional Češin evidence is found.

### 3. Kuhdasht city: -i and the structure of the DP

Taghipour (2021), §5.2, describes indefinite nouns in the Kuhdasht-city variety as marked by `-i`. In a modified indefinite DP, the indefinite marker occurs only at the phrase-final edge, on the modifier; it does not appear on the noun itself. The paper contrasts this with anaphoric definite DPs, where double definiteness is possible, and with the number-marking alternations described in §5.3.

This resembles the phrasal placement described for Harsini and Češin, but the sources analyze different dialects and provide different levels of morphological detail. Do not treat the Kuhdasht pattern as proof that all varieties share one identical indefinite suffix paradigm.

### 4. Important formal ambiguity

In Harsini, the indefinite suffix `-ī` is formally indistinguishable from the relative particle `=ī` and the 3SG bound pronoun `=ī` in some environments (Belelli 2021, §3.1.6.1, pp. 86–87). Identification therefore depends on syntactic position and function, not merely on the vowel sequence. Keep morpheme boundaries and glosses in the source examples.

### 5. Comparative summary

| Variety | Indefinite marking | Modified indefinite DP | Additional evidence |
|---|---|---|---|
| Harsini | `-e / -ī`; conditioned `-īk`; `ye` quasi-article | suffix follows modifier | free variation reported; `-e` after /a/; clitic-conditioned variants |
| Češin | `-ī`; `ye` + suffix | suffix follows modifier | author says markers identical to Harsin; limited examples |
| Kuhdasht city | `-i` | suffix appears on modifier, not noun | analyzed within DP structure; keep separate from Harsini allomorphy |

### 6. Course implications and cautions

- Teach the Harsini `-e/-ī/-īk` facts as a Harsini-specific description, not as a universal Laki spelling rule.
- In Češin, the source explicitly confirms `-ī`, `ye`, and post-modifier placement; do not silently import every Harsini detail.
- In Kuhdasht, teach the phrase-final distribution and its relation to DP structure separately.
- Distinguish indefinite suffixes from the formally similar Harsini relative particle and 3SG bound pronoun.
- Preserve the original Latin transcription in research notes. It is not Avasin orthography.

### 7. Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.1.3.2, pp. 77–79; §3.1.6.1, pp. 86–87. DOI: https://doi.org/10.20378/irb-51703. Official PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 238–239, examples (5)–(7). DOI: https://doi.org/10.1515/9783111168852-007. PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Taghipour, Sahar (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” §§5.2–5.3, *Canadian Journal of Linguistics* 66(4), 548–575. DOI: https://doi.org/10.1017/cnj.2021.32

### Research status

Indefinite marking is now directly documented comparatively for Harsini, Češin and Kuhdasht. Harsini and Češin share the broad `-ī` pattern and post-modifier marking; Harsini additionally has a described `-e` variant, clitic-conditioned `-īk`, and a `ye` quasi-article. Kuhdasht uses `-i` in a distinct DP analysis. No unified pan-Laki indefinite paradigm is established by these sources.


## 2026-12-08 — Definite suffixes -a/-ka, vocative uses, and homophonous =a particles

### 1. Harsini: definite suffix -a/-ka

Belelli (2021), §3.1.3.1, pp. 74–76, describes stressed `-a` as a definite suffix attached to nouns and noun phrases whose referents are recoverable in discourse or already known to the hearer. Example:
- `birsāq-á` ‘the fritter’ (Text 2:95).

After stems ending in /a/, the suffix coalesces with the final vowel; definiteness is then recoverable from context, e.g. `kalá` ‘the head’ (Text 2:48). The allomorph `-ka` is used after stems ending in /ā/, e.g. `dā-ka` ‘the mother’ (Text 1:102), `tiɫā-ka` ‘the gold’ (Text 2:71). In one attested form, the final vowel of `čirāwā` is deleted before `-ka`: `čirāw-ka` ‘the horse’ (Text 1:43).

The suffix is often omitted even where semantics might favor definiteness; unmarked nouns can receive definite interpretations under suitable discourse/pragmatic conditions. Thus the marker is not mechanically obligatory in every definite context.

### 2. Vocative use is not identical to ordinary definiteness

Belelli reports that `-a/-ka` is also frequently used as a vocative marker, optionally following a noun used to address someone:
- `kwiř-a` ‘O son!’ (Texts 1:49, 1:86).
- `birā-ka=m` ‘My friend!’ (literally ‘my brother’; Text 7:71).

In vocative use, stress may shift from the usual final syllable to the first syllable of the noun. This stress shift helps distinguish address from ordinary definite reference. Belelli also reports Fattah's `-aka` vocative example `gyānakam`, but notes that this is not independently supported by further Harsini corpus examples.

### 3. Češin: -a, conditioned -(a)ka, and vocative -aka

Rasekh-Mahand (2024), §4.1, pp. 236–237, describes stressed `-a` as the definite suffix in Češin:
- `gerdu-a` ‘the walnut’ (example 1), contrasted with bare `gerdu` ‘walnuts’ (generic; example 2).

The `-(a)ka` variant occurs with nouns ending in /ā/, e.g. `dā-ka` ‘mother-DEF’. The author also records a demarcative/address function for `-(a)ka`, especially with kinship terms:
- `berā-ka=m` ‘My brother!’ (example 3).
- `koř-aka=m` ‘My son!’ (example 4).

These are glossed VOC, not DEF. Therefore the same or similar phonological material can have a vocative function in address contexts; do not gloss every `-aka` as definite.

Rasekh-Mahand cites Fattah (2000:246, 259) for broader regional variation: `-aka/-aga` and `-a` occur as variants across Southern Kurdish varieties, with a north–south tendency in their distribution. This is a comparative generalization, not proof of a uniform Laki paradigm.

### 4. Kuhdasht: the -a analysis differs

Taghipour (2021), §§2 and 5–6, analyses the Kuhdasht-city data differently from a simple single-suffix account. In a modified anaphoric definite DP, an unstressed DP-internal `-a` occurs on the noun and a stressed DP-final `-a` occurs on the last modifier. In a bare definite DP, the stressed phrase-final `-a` appears alone. The author argues that the two positions have different grammatical properties, and that double marking is restricted to anaphoric definiteness.

Demonstratives add another contrast:
- `i` ‘this’ is deictic in the author's analysis.
- `a` ‘that’ can be deictic or anaphoric.
- Demonstrative DPs require a phrase-final `-a`, but its stress and the presence/absence of noun-internal marking differ by interpretation.

This is an analysis of Kuhdasht-city data. Do not automatically impose it on Harsini or Češin, where the descriptive sources use their own dialect-specific accounts.

### 5. Homophonous =a elements must be kept separate

Harsini sources distinguish several elements that may look like `=a` or `-a` in transcription:
- Definite suffix `-a/-ka`: stressed; marks definite reference.
- Indicative particle `=a`: unstressed; occurs in verbal constructions.
- Demonstrative particle `=a`: a distinct particle in demonstrative constructions.
- Compound marker `=a`: links the head noun to a following modifier in an open-compound construction, e.g. `dit=a büčk-aɫ-a` ‘the younger daughter’ (Belelli 2021, §3.1.5.2, p. 85).
- Vocative use of `-a/-ka`: identified by address context and, in Harsini, often by stress shift.

Do not infer morpheme identity from spelling alone. Stress, syntactic position, dialect, and discourse function are essential diagnostics.

### 6. Comparative summary

| Variety | Definite form | Conditioning / distribution | Vocative or homophonous forms |
|---|---|---|---|
| Harsini | stressed `-a`; `-ka` after /ā/ | `-a` coalesces after /a/; marker may be omitted in context | `-a/-ka` also used vocatively; separate unstressed `=a` particles and compound marker |
| Češin | stressed `-a`; `-(a)ka` after /ā/ | definite reference recoverable in discourse; generic bare nouns unmarked | `-(a)ka` also demarcative/vocative with kinship terms |
| Kuhdasht city | DP-final `-a`; additional noun-internal `-a` in modified anaphoric DPs | position, stress and demonstrative interpretation determine pattern | demonstrative `i/a` interact with deictic/anaphoric definiteness |

### 7. Course implications

- Course 1 must not convert scholarly Latin `-a/-ka` into Avasin orthography or an orthographic standard.
- Course 2 should distinguish definite suffix, vocative use, compound marker, indicative particle and demonstrative particle.
- Teach the Harsini and Češin allomorph patterns with their dialect labels and stem-final vowel conditions.
- Present Taghipour's DP-internal/DP-final analysis as a specific scholarly analysis of Kuhdasht, not a universal Laki rule.
- Keep stress notation in the evidence examples; stress is a diagnostic, not decoration.
- Where the source itself says the suffix is optional or the example is marginal, retain that qualification.

### 8. Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.1.3.1, pp. 74–76; §3.1.5.2, p. 85; §3.13.3. Official PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 236–237. DOI: https://doi.org/10.1515/9783111168852-007. PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Taghipour, Sahar (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” §§2, 5–6, *Canadian Journal of Linguistics* 66(4), 548–575. DOI: https://doi.org/10.1017/cnj.2021.32

### Research status

Definite marking is now documented for Harsini, Češin and Kuhdasht, including conditioned `-ka/-(a)ka`, vocative uses, and homophonous `=a` particles. The sources do not justify collapsing these forms into one morpheme or one pan-Laki rule. The Harsini, Češin and Kuhdasht analyses remain explicitly dialect-labelled.


## 2026-12-08 — Bound personal pronouns as possessors: Harsini and Češin, with Kākāvandi contrast

### 1. Harsini bound-pronoun inventory

Belelli (2021), §3.3.2, pp. 96–97, Table 8, lists the following bound personal pronouns:

| Person | Singular | Plural |
|---|---|---|
| 1 | `=im` [`=m`] | `=mān` |
| 2 | `=it` [`=t`] | `=tān` |
| 3 | `=ī/=e` [`=y`] | `=yān` |

The shorter 1SG `=m` and 2SG `=t` forms occur after vowels. The clitics attach to multiple lexical classes, including nouns, reflexive markers, verbs, adpositions, numerals and quantifiers; they are not exclusively possessive suffixes.

Primary possessive examples:
- `bowa=m` ‘my father’ (Text 2:104).
- `dā=t` ‘your mother’ (Text 7:34).
- `xwišk-il-a=m` ‘my sisters’ (Text 2:104).

The last example has the order noun + plural + definite + possessor clitic. This is a useful direct illustration that the possessor clitic follows nominal number/definiteness morphology in this Harsini form.

Belelli also notes that the vowel /i/ in a bound pronoun may be deleted when another clitic follows, as in `xwaš=(i)m=a=yān=a` (Text 1:120). The sequence demonstrates clitic stacking and morphophonological reduction; it should not be simplified into one undifferentiated suffix.

### 2. Češin bound-pronoun inventory

Rasekh-Mahand (2024), §4.1, pp. 240–242, Table 1, gives the following Češin forms:

| Person | Singular | Plural |
|---|---|---|
| 1 | `=m` | `=mān` |
| 2 | `=it` | `=tān` |
| 3 | `=ē/=ey` | `=yān` |

Primary possessive examples (example 23):
- `nana=m` ‘my mother’.
- `bow=at` ‘your father’.
- `māl=ey` ‘your room’ (3SG possessor in the source's gloss).
- `dit=mān` ‘our daughter’.
- `māl=tān` ‘your (PL) room’.
- `qāliya=tān` ‘their carpet’.

The paper states that these clitics function as adnominal possessors, object markers, adpositional complements, and, in a small number of clauses, indirect participants. They are not used as A-past markers in the Češin variety described in the chapter.

### 3. Important contrast with Kākāvandi

Rasekh-Mahand (2024:241), citing Mohammadirad (2020:377, 379), notes that Kākāvandi Laki has a 3SG clitic `=ē` (the cited inventory lists only this form for 3SG), and that Kākāvandi clitics also function as A-past markers in a tense-sensitive alignment pattern. This differs from the Harsini and Češin descriptions, where the bound pronouns are not used as A-past markers.

This contrast is especially important: a clitic's form may resemble a possessor marker across varieties, but its syntactic distribution and role in past-tense alignment can differ. Do not infer the Kākāvandi system from Harsini or Češin.

### 4. Independent pronouns versus bound pronouns

Belelli (2021:95–96) explains that independent pronouns can occur as the second element in an annexation construction, commonly expressing possession, affiliation or a partitive relation. In certain functions, independent pronouns alternate with bound pronouns; the choice is pragmatically conditioned, with independent forms available for stronger contrast or topic switch.

Therefore the two strategies should not be treated as freely interchangeable in every context:
- Bound clitic: compact, enclitic possessor/argument marker.
- Independent pronoun: full nominal element, with pragmatic and syntactic distribution of its own.

### 5. Possessive clitics are not the same as definite or demonstrative -a

The Češin chapter separately describes demonstrative particle `=a`, which attaches to the right edge of a demonstrative noun phrase and follows plural marking (e.g. `a gol-el=a` ‘those flowers’, example 21; `i kor lař=a` ‘this slim boy’, example 22). This particle is not a possessive clitic and must not be conflated with the definite suffix `-a`.

Similarly, in Harsini, the same-looking sequences can contain a definite suffix, demonstrative particle, indicative particle or personal clitic. Distinguish them by syntactic host, stress, position and function.

### 6. Comparative summary

| Feature | Harsini | Češin | Kākāvandi |
|---|---|---|---|
| 1SG possessor | `=im/=m` | `=m` | inventory requires separate source verification |
| 2SG possessor | `=it/=t` | `=it` | inventory requires separate source verification |
| 3SG clitic | `=ī/=e/=y` | `=ē/=ey` | `=ē` reported |
| 1PL / 2PL / 3PL | `=mān/=tān/=yān` | same forms | require separate source verification |
| Adnominal possession | yes | yes | yes, but not fully tabulated here |
| A-past clitic function | no in Belelli's Harsini account | no in Rasekh-Mahand's Češin account | yes, reported for Kākāvandi |
| Other functions | objects, adpositions, verbs and other hosts | objects, adpositions, indirect participants | tense-sensitive alignment also relevant |

### 7. Course implications

- Course 2 should introduce bound pronouns as a broader clitic system, not simply as possessive endings.
- Teach the Harsini and Češin paradigms separately, preserving their 3SG variants.
- Include the Harsini allomorphy after vowels and the possibility of vowel deletion in clitic clusters.
- Preserve the order plural + definite + possessor where attested, as in `xwišk-il-a=m`.
- Explain that Kākāvandi has a different reported alignment function; never generalize the Harsini/Češin restriction to all Laki.
- Course 1 should not convert the scholarly Latin clitic notation into Avasin orthographic rules without a separately established orthographic analysis.

### 8. Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.3.2, pp. 96–97, Table 8 and examples (101)–(106); §3.3.1, pp. 95–96. DOI: https://doi.org/10.20378/irb-51703. Official PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 240–242, Table 1 and examples (23)–(27). DOI: https://doi.org/10.1515/9783111168852-007. PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Taghipour, Sahar and Arsalan Kahnemuyipour (2019), “Hybrid Alignment in Laki Agreement,” *Proceedings of the 2019 Annual Conference of the Canadian Linguistic Association*. This paper is based on Kuhdasht-city Laki and is a separate source for possessive and object clitic behaviour: https://cla-acl.ca/pdfs/actes-2019/Taghipour-Kahnemuyipour-CLA-2019.pdf

### Research status

Possessive clitics are directly documented in Harsini and Češin, with broadly similar person/number inventories but distinct 3SG variants. Kākāvandi is reported to differ in its 3SG clitic and in the use of clitics for A-past marking. A complete Kākāvandi possessive paradigm has not been verified in the primary source during this pass. No unified pan-Laki clitic paradigm is established.


## 2026-12-08 — Object clitics, dummy preposition hosts, and a fuller Kākāvandi paradigm

### 1. Češin direct-object clitics

Rasekh-Mahand (2024), §4.1, pp. 242–243, explicitly states that bound personal clitics mark direct objects in Češin whether or not the object is independently expressed as a noun phrase. However, the author does not analyze them as fully grammaticalized object-agreement markers because their use is not obligatory.

Examples:
- `xerř-m=ē` ‘I bought it’ (example 29).
- `ben=et di-m` ‘I saw you’ (example 30).
- `di-m ben=etān` ‘I saw you (PL)’ (example 31; retain the source's gloss as printed, though the surface clitic is the plural form).
- `ona ben=em xeri-n` ‘They bought me (something)’ (example 32).

A notable Češin feature is the dummy preposition `ben`, which has no inherent lexical meaning in these examples and serves as a host for object clitics. The author describes this as an independent development apparently not observed in Harsini or other Laki dialects in the region. This is a key dialect-specific fact and must not be generalized to all Laki.

### 2. Češin indirect participants and experiencers

The same clitic inventory also marks indirect participants, including experiencers:
- `e māl-a=tān xoš=em hat` ‘I liked your house’ (example 27). The 1SG clitic `=em` marks the experiencer, while the verb is 3SG.
- `hers ben=et gert=i` ‘He became angry’ (example 28), literally ‘anger took over me’; the experiencer clitic is introduced by a preposition.

This confirms that one formal clitic series can serve possessive, object, adpositional-complement and experiencer functions. The syntactic function is determined by construction and host, not by the clitic form alone.

### 3. Kākāvandi: full paradigm and syntactic functions

Mohammadirad (2020), doctoral thesis, §8.3.1.6.1–8.3.1.6.2, pp. 378–379, Table 50, provides a fuller paradigm than the brief comparison in Rasekh-Mahand (2024):

| Person | Singular | Plural |
|---|---|---|
| 1 | `=(i)m` | `=(i)mān` |
| 2 | `=(i)t` | `=(i)tān` |
| 3 | `=ē` | `=(ā)n / =(a)n` |

The 3PL clitic is often reduced to a single consonantal form. Mohammadirad lists four functions: adnominal possessor, O-pronominal NP, adpositional complement, and A-past NP. In his analysis, only the A-past function has obligatory clitic indexing.

Examples from the thesis:
- `dā=y` ‘her mother’ (possessor, example 969).
- `tamis=ān-ā` ‘clean them’ (object clitic, example 970).
- `a bin=ān` ‘to them’ (adpositional complement, example 971).
- `māhī-a=m hwārd` ‘I ate the fish’ (A-past clitic, example 972).

The thesis also documents an unusual NP-level endoclitic pattern in Kākāvandi: `kor=m-ē dī` ‘I saw a boy’ (example 201), where the 1SG A-clitic interrupts the noun and the following indefinite marker. By contrast, the clitic does not interrupt the noun and definite suffix in `kor-a=m dī` ‘I saw the boy’. Preserve this as a source-specific morphophonological observation, not a productive writing rule.

### 4. Corrected comparison and scope

The earlier brief note that Kākāvandi has 3SG `=ē` was accurate but incomplete. The full Table 50 additionally records 3PL `=(ā)n/=(a)n` and vowel-variable 1SG/2SG forms. This audit now records the full paradigm and the documented functions.

The contrast remains:
- Harsini (Belelli 2021): bound clitics do not function as A-past markers in the described system.
- Češin (Rasekh-Mahand 2024): clitics mark possessors, objects, adpositional complements and some indirect participants; not A-past markers in the described variety.
- Kākāvandi (Mohammadirad 2020): clitics also index A-past NPs, and this function is obligatory in the thesis account.

Do not simplify this into a single “Laki clitic rule”: dialect, construction, clitic host, and alignment function all matter.

### 5. Course implications

- Course 2 should include a dedicated subsection on direct-object clitics and the distinction between pronominal object marking and obligatory agreement.
- Teach the dummy host `ben` only as a documented feature of the Češin data.
- Contrast the Češin object examples with Kākāvandi's A-past indexing; do not infer one from the other.
- Include the full Kākāvandi paradigm only with a clear Kākāvandi label.
- Treat Kākāvandi endoclitic examples as an advanced descriptive observation, not as an orthographic convention.

### 6. Sources checked

- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 242–243, examples (27)–(32). DOI: https://doi.org/10.1515/9783111168852-007. PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Mohammadirad, Masoud (2020), *Pronominal clitics in Western Iranian languages: Description, mapping, and typological implications*, §8.3.1.6, pp. 377–383, especially Table 50 and examples (969)–(972), (201). Thesis PDF: https://masoudmohammadirad.com/Mohammadirad_PHD_thesis.pdf

### Research status

Direct-object clitic marking and dummy `ben` hosts are documented for Češin; the clitics are not obligatory object-agreement markers in the author's analysis. Kākāvandi now has a directly checked full clitic paradigm and explicit object, adpositional, possessive and A-past examples. The earlier dialect comparison is refined accordingly. Harsini's separate account remains distinct.


## 2026-12-08 — Clitic placement domains, host selection, and stacking: Harsini vs Kākāvandi

### 1. Harsini: enclitic attachment across lexical categories

Belelli (2021), §3.3.2, pp. 96–100, describes Harsini bound pronouns as enclitics attaching to nouns, reflexive markers, verbs, adpositions, numerals and quantifiers. Their host is therefore not restricted to the verb.

Examples:
- `bowa=m` ‘my father’ — noun host.
- `wiž=im` — reflexive marker plus 1SG clitic (the full paradigm is in Table 9, p. 101).
- `ča ařā=tān` ‘what for you (PL)’ — adposition host.
- `m-ār-et=e` ‘he brings him’ — verbal host, with an object clitic following the verb.
- `xwaš=(i)m=a=yān=a` ‘I like them’ — a stacked sequence containing 1SG clitic, directional particle, 3PL clitic, and indicative particle.

The 1SG `=im` and 2SG `=it` have shorter allomorphs `=m` and `=t` after vowels. The vowel /i/ is usually deleted when a bound pronoun is followed by another clitic. For 3SG, `=ī` and `=e` alternate after consonants; after a word ending in /ā/, the form is normally `=y`; after /a/, the clitic replaces the final vowel. Belelli notes that the `=ī/=e` alternation is not fully explained by the corpus.

### 2. Harsini: object clitic and the preceding vowel element

In direct-object function, the bound pronoun may be preceded by an /a/ element glossed NA by Belelli, rather than being attached directly to the verb:
- `mö-ün-in-a=m` ‘they will see me’ (Text 2:71, example 116).

The author explicitly leaves the status of this /a/ unresolved: it could be a directional particle, a euphonic element, or part of the bound pronoun under a possible pronunciation pattern. Do not silently analyze it as a definite marker or as a regular object prefix.

### 3. Kākāvandi: VP-based domain and a grammaticalized 3SG clitic

Mohammadirad (2020), §8.3.1.6.3, p. 379, classifies Kākāvandi clitic placement as VP-based. The 3SG clitic `=ē`, however, is described as having reached the endpoint of rightward drift and as grammaticalized on the verb. This means that the placement system cannot be reduced to the statement “every clitic attaches to the nearest noun” or “every clitic attaches to the verb”: the syntactic function and the stage of grammaticalization matter.

The thesis separately documents an NP-level endoclitic in `kor=m-ē` ‘I saw a boy’ (example 201, p. 129): the A-past clitic interrupts the noun and its following indefinite marker. This is a rare morphophonological configuration and should be treated as an attested construction, not a general orthographic template.

### 4. General typology is not a dialect-specific rule

Mohammadirad's comparative framework distinguishes three broad cliticization domains across Western Iranian: clause, VP, and verb. In VP-based systems, clitics tend toward the left edge of the VP, while some systems allow clitics to attach to verbal morphological elements; in verb-based systems, the verb itself is the domain. The thesis also discusses rightward drift and the historical reanalysis of former second-position clitics.

These are comparative typological categories, not a licence to assign every Laki variety the same placement rule. The Harsini description is based on Belelli's own corpus and grammar; Kākāvandi is described separately in Mohammadirad's thesis. Češin's article gives several host types and functions but does not provide an equally detailed full placement analysis in the sections checked here.

### 5. Cluster ordering: record the evidence, avoid overgeneralization

Mohammadirad proposes a cross-linguistic argument hierarchy for clitic clusters in Iranian languages (A > O > R > POS). This is a comparative hypothesis in the thesis, not a fully established cluster-order rule for every Laki dialect. Harsini's `xwaš=(i)m=a=yān=a` illustrates a concrete multi-clitic sequence, but its members include more than personal clitics and should not be used alone to infer the order of all possible person clitics.

A systematic Laki-specific cluster study would need controlled examples with two or more bound arguments in the same clause, across dialects and tense/aspect constructions. The currently checked corpus does not justify a complete universal ordering table for Laki.

### 6. Comparative summary

| Variety | Attested host/domain facts | Important qualification |
|---|---|---|
| Harsini | Enclitics on nouns, reflexives, verbs, adpositions, numerals and quantifiers; object clitic can follow verb | /a/ before some object clitics has unresolved analysis; allomorphy and vowel deletion are context-sensitive |
| Češin | Possessor on noun; adpositional complement on preposition; object clitic can use dummy `ben`; several indirect-participant constructions | Detailed placement domain and full multiple-clitic restrictions not established in the checked article |
| Kākāvandi | VP-based clitic placement; 3SG `=ē` grammaticalized on verb; rare NP endoclitic | A-past clitic placement and NP endoclitic pattern must not be generalized to all Laki |

### 7. Course implications

- Course 2 should distinguish the **syntactic domain** of clitic placement from the **phonological host** to which a clitic is attached.
- Teach Harsini host diversity and its allomorphy with source examples.
- Mark the /a/ before some Harsini object clitics as unresolved in the source.
- Teach Kākāvandi VP-based placement and the grammaticalized 3SG verbal clitic as dialect-specific facts.
- Keep the Kākāvandi NP endoclitic example as an advanced descriptive note only.
- Do not teach the cross-Iranian A > O > R > POS hierarchy as a proven pan-Laki rule without Laki-specific paradigms and elicitation.

### 8. Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.3.2, pp. 96–100, examples (101)–(120), and §3.3.3, Table 9, p. 101. DOI: https://doi.org/10.20378/irb-51703. Text: https://www.academia.edu/72528583/The_Laki_variety_of_Harsin_grammar_texts_lexicon
- Mohammadirad, Masoud (2020), *Pronominal clitics in Western Iranian languages: Description, mapping, and typological implications*, §1.2 and abstract (clitic domains and hierarchy); §3.4.4, p. 129 (Kākāvandi NP endoclitic); §5 (clitic placement domains); §8.3.1.6.3–8.3.1.6.4, pp. 379–382 (Kākāvandi placement and multiple cliticization). PDF: https://masoudmohammadirad.com/Mohammadirad_PHD_thesis.pdf
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 240–243. DOI: https://doi.org/10.1515/9783111168852-007. PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf

### Research status

Harsini host diversity, allomorphy, clitic stacking and unresolved object-host /a/ are directly checked in Belelli. Kākāvandi VP-based placement, verbal grammaticalization of 3SG `=ē`, and the NP endoclitic example are directly checked in Mohammadirad. Češin functions and host types are directly described, but its full clitic placement restrictions remain a research gap. A universal Laki clitic-order rule is not established.


## 2026-12-08 — Reflexive and reciprocal expressions: Harsini evidence and dialect limits

### 1. Harsini reflexive form and person marking

Belelli (2021), §3.3.2, pp. 100–103, documents the reflexive marker `wiž`. It is generally followed by a bound personal pronoun specifying person and number:

| Person | Singular | Plural |
|---|---|---|
| 1 | `wiž=im` | `wiž=mān` |
| 2 | `wiž=it` | `wiž=tān` |
| 3 | `wiž(=ī)` | `wiž=yān` |

The personal clitic is optional only in 3SG in the paradigm described. This reflexive marker is distinct from the ordinary free personal pronouns and from the bound pronoun paradigm considered separately above.

### 2. Coreference: the normal pattern and documented extensions

The general rule in the Harsini description is that a reflexive is coreferential with the syntactic subject (or subjects) of its clause. Its functions include:
- direct object of a transitive verb with reflexive interpretation;
- complement of an adposition;
- possessor in an annexation construction, with or without an overt linking particle.

Examples in Belelli:
- `lebās čuwīn-al var wiž=ī=a m-ār-e=r` — ‘she takes off the wooden clothes’ (Text 2:82): reflexive in an adpositional phrase.
- `öw=š dāstān wiž=ī kwil taʕrīf=a ma-k-e` — ‘she, then, tells her whole story’ (Text 2:104): reflexive possessor in the noun phrase.
- `bi-č-in ařā ābādī=a wiž=yān` — ‘to go back to their own village’ (Text 7:55): reflexive possessor linked by the compound marker `=a`.

The author notes that in the two corpus cases with an overt linking morpheme, `=a` is used instead of the ezafe particle `=i`; the acceptability of ezafe in this construction requires checking against a larger dataset. This should not be turned into an exceptionless rule.

### 3. Reflexives as emphatic subjects

The corpus also contains counterexamples to the basic subject-coreference generalization: reflexive forms can themselves occur as subjects, with emphatic meaning. Example (124) has `wiž=yān=a` as the subject of ‘come back home’, translated ‘they themselves come back home’. The reflexive may also co-occur with a coreferential noun or independent pronoun, as in example (125), ‘you yourself do not know’.

This is a distinct emphatic use. It should not be confused with ordinary reflexive object marking, nor used to claim that the coreference generalization is absent.

### 4. Topic-oriented reference

Belelli reports a tendency for `wiž` to extend beyond strict syntactic-subject coreference to reference associated with a discourse topic. Example (126) uses `wiž=im` in a phrase translated ‘my own weight’; example (127) contrasts ‘for me’ and ‘for yourself’. The source describes this as a marked tendency, not a fully generalized rule.

### 5. Reciprocal meanings: two different strategies

Two forms must be kept separate:

1. Fattah (2000: 292), as cited by Belelli, records an invariant reciprocal pronoun `yaktir(ik)ī`. Belelli explicitly says that it is not attested in the Harsini corpus available for the 2021 grammar. It is therefore a reported form from an earlier source, not a verified productive form in Belelli's Harsini dataset.
2. Belelli does attest a reciprocal use of the numeral `yak` ‘one’ in the Harsini textual and recorded conversational material. Example (128) describes Shirin and Farhad as two people who loved `yak` ‘one another’, with a following clause about not reaching one another. The reciprocal interpretation comes from the construction and context, not from treating `yak` as a dedicated invariant reciprocal pronoun.

A second example (129) uses `yak=arā` in a repeated-action construction translated ‘again and again / one after another’; it should not automatically be classified as the same syntactic reciprocal construction as example (128).

### 6. Dialect comparison and limits

The source notes that other Southern Kurdish varieties may use `xwa/xo` as a reflexive form, while Gorani varieties in Zarda and Gawrajuyi have forms such as `wē` and `īštan`. These comparisons are useful for historical and areal context, but they are not evidence that these forms belong to Harsini Laki or to all Laki varieties.

The checked Češin chapter documents personal clitics and their functions but does not, in the relevant section, establish a comparable full reflexive paradigm. No reflexive form for Češin should be supplied by analogy from Harsini without additional direct evidence. Likewise, the Kakavandi pronoun studies should be consulted independently before assigning `wiž` or another form to that variety.

### 7. Course implications

- Introduce `wiž` as the reflexive marker documented in Harsini, with the six person-number combinations above.
- Teach subject coreference as the normal pattern, then separately introduce emphatic-subject and topic-oriented extensions as advanced observations.
- Distinguish reflexive uses in object, adpositional and possessive positions.
- Keep the reciprocal numeral construction with `yak` separate from the reported but unattested-in-this-corpus `yaktir(ik)ī`.
- Do not teach Harsini `wiž` as a universal Laki reflexive form until parallel dialect-specific evidence is collected.
- Preserve the source's Latin transcription in research notes; do not mechanically convert it into Avasin orthography without a documented phonological and orthographic mapping.

### 8. Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.3.2, pp. 100–103, Table 9 and examples (121)–(129). DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Fattah, Ismaïl Kamandâr (2000), as cited by Belelli (2021: 101–103), for the reported variant `vij` and invariant reciprocal `yaktir(ik)ī`. These forms are not independently re-evaluated here.
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, pp. 240–243, consulted for the scope of its pronoun and clitic description. DOI: https://doi.org/10.1515/9783111168852-007.

### Research status

The Harsini `wiž` paradigm, its syntactic functions, emphatic-subject use, topic-oriented extension, and the reciprocal use of `yak` are directly documented in Belelli (2021). The invariant `yaktir(ik)ī` and variant `vij` are reported secondarily from Fattah (2000), not attested in the corpus described by Belelli. A comparable Češin or Kakavandi reflexive paradigm remains unverified in the sources checked for this section.


## 2026-12-08 — Independent personal pronouns: Harsini and Češin, with Kakavandi source limits

### 1. Harsini independent paradigm

Belelli (2021), §3.3.1, pp. 93–96, gives the following independent personal pronouns:

| Person | Singular | Plural |
|---|---|---|
| 1 | `mi(n)`, variant `ma` | `īma` |
| 2 | `tö(n)` | `homa` |
| 3 | `öw` | `awāna` |

The final /n/ in 1SG and 2SG is optional. The forms without /n/ are most frequent; /n/ is more likely to remain before another morphological element, such as an enclitic copula, additive morpheme or conjunction. The source notes that Harsini has no dedicated third-person personal pronoun formally distinct from the demonstrative system: 3SG `öw` and 3PL `awāna` overlap formally or functionally with distal demonstrative forms.

### 2. Harsini syntactic functions and discourse choice

Independent pronouns can function as:
- subject;
- direct object;
- complement of a preposition, expressing roles such as instrument, comitative, source, goal or recipient;
- second element of an annexation construction, including possessive and partitive relations.

In several non-subject functions, independent pronouns alternate with bound personal pronouns. Belelli describes independent forms in these positions as pragmatically selected variants, especially where contrast or a topic switch is intended. Thus, the choice is not simply a free stylistic replacement: information structure is relevant.

Examples include:
- `mi bi-č-im` ‘I shall go’ (1SG subject).
- `ya hin min=a` ‘this thing is mine’ (1SG in a predicative/possessive construction).
- `mi bi-wāz-im=a tö` ‘I shall claim you’ (independent pronoun in a clause with a second-person participant).
- `hidīya mi bi-gir-ø` ‘Take my present’ (independent pronoun as the second element of an annexation construction).

### 3. Češin independent paradigm

Rasekh-Mahand (2024), §4.1, p. 241, gives the following free pronouns:

| Person | Singular | Plural |
|---|---|---|
| 1 | `me(n)` | `Ima` |
| 2 | `to(n)` | `homa` |
| 3 | `ow` | `awāna` |

The same table lists the corresponding bound forms:
- 1SG `=m`, 1PL `=mān`;
- 2SG `=it`, 2PL `=tān`;
- 3SG `=ē/=ey`, 3PL `=yān`.

These forms are strikingly similar to the Harsini forms in the available descriptions, but similarity of paradigms does not establish that every syntactic distribution is identical. The Češin article describes its clitics as possessors, object markers, adpositional complements and indirect participants, while distinguishing them from the A-past marker function reported for Kakavandi.

### 4. Kakavandi: a distinct specialist study exists

Mirdehghan and Moradkhani, “Personal Pronouns in the Kakavandi Laki Dialect of Harsin (Kermanshah, Iran),” *Iranian Studies* 43(4), 2010, pp. 513–531, DOI 10.1080/00210862.2010.495569, is specifically devoted to independent and dependent pronouns in Kakavandi. Its abstract identifies subject, object, oblique and possessive functions, and reports agreement patterns with both ergative and non-ergative features.

The full text was not available in the sources checked for this section. Therefore, no complete Kakavandi independent-pronoun paradigm is reconstructed here from Harsini, Češin or the separate clitic thesis. That table must be transcribed from the article itself or another directly verified Kakavandi source before it is used in course material.

### 5. Comparative findings

| Feature | Harsini | Češin | Kakavandi |
|---|---|---|---|
| 1SG free pronoun | `mi(n)`, `ma` | `me(n)` | Full paradigm not verified here |
| 2SG free pronoun | `tö(n)` | `to(n)` | Full paradigm not verified here |
| 3SG free pronoun | `öw` | `ow` | Full paradigm not verified here |
| 1PL / 2PL / 3PL | `īma / homa / awāna` | `Ima / homa / awāna` | Full paradigm not verified here |
| Discourse alternation | Independent vs bound forms may mark contrast/topic shift | Article records free and bound sets; finer pragmatic conditions need more evidence | Specialist study treats syntactic positions and functions; full text required |
| Third-person relation to demonstratives | Formal/functional overlap explicitly noted | Requires independent detailed analysis | Not inferred |

### 6. Course implications

- Present free pronouns and bound pronouns in separate tables.
- Explain that Harsini 1SG `mi(n)` has the attested variant `ma`; do not erase the variant.
- Explain optional final /n/ in Harsini 1SG and 2SG.
- Teach the Harsini overlap between third-person pronouns and demonstratives as a dialect-specific fact.
- Use the Češin table as a separate dialect record, not as proof that all Laki varieties share identical paradigms.
- Leave the Kakavandi free-pronoun table pending direct access to Mirdehghan and Moradkhani (2010). Do not fill missing cells by analogy.

### 7. Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.3.1, pp. 93–96, Table 7 and examples (89)–(100). DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” §4.1, p. 241, Table 1. DOI: https://doi.org/10.1515/9783111168852-007. PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf
- Mirdehghan, Mahinnaz, and Simin Moradkhani (2010), “Personal Pronouns in the Kakavandi Laki Dialect of Harsin (Kermanshah, Iran),” *Iranian Studies* 43(4), 513–531. DOI: https://doi.org/10.1080/00210862.2010.495569. Abstract and bibliographic record: https://www.tandfonline.com/doi/abs/10.1080/00210862.2010.495569

### Research status

Harsini and Češin free-pronoun paradigms are directly documented in the checked sources. Harsini optional final /n/, discourse-sensitive alternation with bound forms, and third-person overlap with demonstratives are explicitly described by Belelli. Kakavandi has a dedicated peer-reviewed study, but its full paradigm is not transcribed here because the full text was not available for verification.


## 2026-12-08 — Harsini interrogatives and indefinite expressions: forms, syntax, and animacy

### 1. Scope and source quality

This section is based on Belelli (2021), §§3.5–3.6, pp. 107–118, with examples from the Harsini text corpus and some forms explicitly attributed to Fattah (2000). It describes Harsini, not a standardized pan-Laki interrogative or indefinite paradigm. Belelli states that interrogative pronouns/adjectives and adverbs can occur in both direct and indirect questions.

### 2. Interrogative pronouns and adjectives

| Form | Meaning | Category / qualification |
|---|---|---|
| `kī` | who? | interrogative pronoun |
| `ča` | what? | interrogative pronoun |
| `čī` | what? | pronominal form attested only before enclitic 3SG copula `=a` in the corpus |
| `če` | what? / which? | interrogative adjective; normally the modified noun bears an indefinite suffix |
| `kām` | which one? | only one Harsini example, cited from Fattah (2000) |

Examples:
- `kī sar āyl-il-a mö-w(i)ř-ī?` ‘Who (could) slaughter the children?’ (Text 1:105).
- `b-ün-im tö kī=t` ‘Let me see who you are’ (Text 2:103).
- `ča me-yt-ī=a nām=im?` ‘What do you want from my name?’ (Text 6:59).
- `če hösn-ī dir-ītin homa?` ‘What virtue do you have?’ (Text 4:86).
- `ya čī=a?` ‘What is this?’ (Text 1:92).
- `kām=yān birā-ka=t=a?` ‘Which of them is your brother?’ (Fattah 2000:682, cited by Belelli).

The adjective `če` can also be exclamatory: `če āw xu-īk=a ya!` ‘What good water this is!’ The noun phrase contains the indefinite suffix on the adjective `xu`, in accordance with the source's phrasal marking analysis.

### 3. Interrogative adverbs

| Form | Meaning | Notes |
|---|---|---|
| `čü` | how? | manner |
| `čijürī` | how? | manner/state |
| `čan(ī)` | how much? / how many? | quantity |
| `ku, kura` | where? | location |
| `key` | when? | time |
| `ařā` | why? | reason |
| `ařā ku/kura` | to where? | with preposition ‘to’ |
| `vere ku/kura` | in which direction? | with directional preposition |
| `va ku` | from where? | source |
| `va kī` | from whom? | source/person |
| `ařā ča` | what for? / why? | purpose/reason |
| `va pey če` | for what purpose? / after what? | complex prepositional phrase |

Examples:
- `ī šotor=a čü dözī-t=a?` ‘How did you steal this camel?’
- `sar=im čijürī=a?` ‘How is my head?’
- `dit hā-ø kura?` ‘Where is the girl?’
- `ni-ma-zān-im [...] key ver(a) hāt-ø` ‘I don't know [...] when she came back here.’
- `tö ařā īqira pakar=ī?` ‘Why are you so sad?’
- `tö va ku hāt-ī?` ‘Where did you come from?’
- `ařā ča bi-č-īmin?` ‘Why shall we go?’

The forms `kām` and `mar` are particularly weakly attested in the Harsini corpus: `kām` occurs in one example attributed to Fattah; `mar` occurs once as a rhetorical question particle, roughly ‘isn't it true that…?’, conveying surprise, indignation or possibility. They must be labeled as limited attestations, not as high-frequency core forms.

### 4. Indefinite pronouns and animacy

Belelli identifies an animacy contrast in parts of the indefinite system, parallel to the interrogative distinction:
- `kas(ī)` ‘someone / somebody’, and in negative clauses ‘nobody’;
- `hin(ī)` or `ye hin(ī)` ‘something / this and that’;
- `har kī / har ke` ‘whoever, anybody’;
- `har čī / har če` ‘whatever, anything’.

This is a partial lexical distinction, not a complete grammatical gender or noun-class system.

### 5. Main indefinite forms recorded in Harsini

| Form | Meaning | Grammatical note |
|---|---|---|
| `kas(ī)` | somebody; nobody in negative clauses | pronoun |
| `ahad(ī)` | someone / nobody in relevant negative contexts | in corpus, attested in combinations with `hüč/hīč` |
| `yak(ī), yek(ī)` | one, somebody, someone | pronoun; can also be distributive or reciprocal by construction |
| `fiɫān / fiɫānī` | such-and-such, a certain person/thing | `fiɫān` pronoun/adjective; `fiɫānī` pronoun |
| `yāru` | fellow, a certain person | pronoun |
| `ye čī` | something | quasi-article `ye` + ‘thing’ |
| `hin / ye hin(ī)` | thingy, something, this and that | indefinite entity; can also enter possessive construction |
| `har` | any, every, whichever | adjective; suffix presence can affect reading |
| `har čī / har če` | whatever, anything | pronoun/adjective |
| `har ke / har kī` | whoever, anybody | pronoun |
| `har kām` | whichever, anyone, each one | limited examples |
| `hardik` | both | pronoun/adjective |
| `har dö` | both | only one adjectival occurrence |
| `hüč / hīč` | nothing, anything, none, any | occurs in negative and complex indefinite expressions |

Examples:
- `mi dī kas n-er-im` ‘Well, I have nobody’ (Text 2:61).
- `kas-ī b-āy b-öwr-et=e` ‘Someone would come and take it’ (Text 5:36).
- `yak-ī m-uš-e` ‘One says’ (Text 2:9).
- `ye čī` ‘something’ (Text 6:44).
- `har_čī ma-k-e` ‘Whatever he does…’ (Text 1:43).
- `har_kī ma-nīš-ī` ‘Whoever sits down…’ (Text 4:109).
- `čan midat-ī` ‘some time’ (Text 1:95).

### 6. Indefinite suffixes and phrase structure

Some indefinite pronouns combine directly with the suffixes `-e` and `-ī(k)`. With indefinite adjectives, the suffix normally attaches to the noun or noun phrase being modified. Indefinite adjectives usually precede the nominal.

The quasi-article `ye`, derived from `yak` ‘one’, precedes a noun or noun phrase:
- `ye küza` ‘a jug’;
- `ye qāšoq řün` ‘a spoon of butter’.

It often combines with an indefinite suffix:
- `ye žin-īk` ‘a woman’;
- `ye pyā-ī` ‘a man’.

Indefinite suffixes can also co-occur with quantifiers such as `hüč` ‘any’, `čan` ‘some’ and `har` ‘every/whichever’, without necessarily expressing singularity. For `har`, Belelli notes a tendency: with an indefinite suffix, the meaning is commonly ‘whatever/whichever’; without it, ‘each/every’. This is a tendency described from the corpus, not an exceptionless rule.

### 7. The form `tir` ‘other, another, else’

Belelli treats `tir` separately in §3.6.1 (p. 118): it attaches prosodically to a noun and expresses ‘other/another/else’. A variant `tirik` is reported by Fattah and is attested in materials from the DoBeS archive. The suffix's exact morphological segmentation and relation to preceding indefinite marking require careful source-specific treatment; do not simply classify every preceding vowel as an indefinite suffix.

### 8. Course implications

- Build the interrogative lesson around the difference between person (`kī`), thing (`ča/čī`), property/selection (`če/kām`), manner, quantity, place, time and reason.
- Keep `ča`, `čī` and `če` distinct; their categories and corpus distributions are not interchangeable.
- Teach the preposition + interrogative combinations as phrase-level constructions, not as unrelated single words.
- Introduce indefinite expressions by animacy and syntactic function, with negative contexts explicitly shown for `kas`.
- Distinguish the quasi-article `ye` from the numeral `yak`, even though the former is historically derived from the latter.
- Do not infer a productive paradigm from single attestations such as `kām`, `mar` or `har dö`.
- All examples remain in Belelli's Latin scholarly transcription. Avasin-script spellings need a separate, evidence-based conversion stage.

### 9. Sources checked

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.5, pp. 107–111; §3.6, pp. 111–118; §3.6.1, p. 118. DOI: https://doi.org/10.20378/irb-51703. Official open-access PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Fattah, Ismaïl Kamandâr (2000), examples and lexical forms cited secondarily by Belelli for `kām`, `mar`, `vere ku/kura`, `va kī`, and the variant `tirik`. These individual forms are not independently rechecked against the full Fattah text in this section.

### Research status

The Harsini interrogative inventory, direct/indirect question use, animacy contrast, and principal indefinite expressions are directly checked against Belelli (2021). A few forms are explicitly single occurrences or secondarily cited from Fattah (2000); these are marked as limited evidence. No equivalent complete interrogative/indefinite paradigms for Češin or Kakavandi are asserted here.


## Research section 17 — Harsini interrogatives and indefinites: forms, animacy and clause use

### Scope and source control

This section records the interrogative and indefinite systems documented for Harsini by Sara Belelli (2021), §§3.5–3.6, pp. 107–119. It is a dialect-specific descriptive record, not a pan-Laki paradigm. Belelli explicitly notes that interrogative words include pronouns (many also usable adjectivally) and adverbs, and that they occur in both direct and indirect questions. Interrogatives and indefinites partially preserve an animacy distinction: compare animate **kī** ‘who?’ with **ča/čī** ‘what?’ and related forms. The source's Latin transcription is retained here; it is not an Avasin orthographic proposal.

### 1. Interrogative pronouns and adjectives

- **kī** ‘who?’ is the animate interrogative pronoun. It occurs in direct questions and embedded/indirect questions. Example (146): **kī sar āyl-il-a mö-w(i)ř-ī?** ‘Who (could) slaughter the children?’ Example (147): **b-ün-im tö kī=t** ‘Let me see who you are.’
- **ča** ‘what?’ is an interrogative pronoun. Example (148): **ča me-yt-ī=a nām=im?** ‘What do you want from my name?’
- **če** ‘what?/which?’ is an interrogative adjective, not simply interchangeable with the pronoun **ča**. A noun modified by **če** is normally followed by an indefinite suffix. Example (149): **če hösn-ī dir-ītin homa?** ‘What virtue do you have?’
- **čī** is reported as a pronominal form attested only before the enclitic third-person singular copula **=a** in the corpus: **ya čī=a?** ‘What is this?’ This restriction describes the available Harsini material; it should not be elevated to an exceptionless rule for all Laki.
- **čü** ‘how?’ is another interrogative adverb. Example (152) asks how someone stole a camel: **ī šotor=a čü dözī-t=a?**

The distinction between **ča** (pronoun) and **če** (adjective) is especially important for analysis and teaching. The indefinite suffix after a noun modified by **če** is part of the attested construction, not an optional spelling addition.

### 2. Interrogative adverbs and prepositional combinations

The Harsini inventory also includes spatial and reason/purpose interrogatives. The documented forms combine with prepositions to specify direction, source or purpose:

- **ku / kura** ‘where?’; with **ařā** ‘to’, **ařā ku / ařā kura** means ‘where to?’ Example (163): **ařā ku=a ma-č-ī?** ‘Where are you going?’
- **vere ku / vere kura** asks ‘towards which direction?’
- **va ku** asks ‘from where?’ or in context ‘to where?’ Example (167): **tö va ku hāt-ī?** ‘Where did you come from?’
- **va kī** asks ‘from/to whom?’
- **ařā ča** means ‘what for?’ or ‘why?’
- **va pey če** means ‘for what purpose?’ or ‘after what?’

These forms show that interrogative meaning is not carried by a single isolated word alone: prepositions contribute spatial or purposive relations. The source also records the interrogatives in indirect questions, so a course description should not restrict them to sentence-initial direct questions.

### 3. Indefinite pronouns and animacy

Belelli describes Harsini indefinites as pronouns and adjectives, simple and complex. Many forms overlap or resemble one another and may also function as adverbs or relative pronouns. The animacy contrast is visible in pairs such as **kasī** ‘somebody’ versus **hinī** ‘something’, and **har kī / har ke** ‘whoever, anybody’ versus **har čī / har če** ‘whatever, anything’.

Attested examples include:

- **kas(ī)** ‘one, somebody, someone’; in negative sentences it can mean ‘nobody’. Example (171): **mi dī kas n-er-im** ‘Well, I have nobody.’ Example (172): **kas-ī b-āy b-öwr-et=e** ‘Someone would come and take it.’
- **ahad(ī)** is described as comparable to **kas(ī)** in meaning and function. In the texts examined, it occurs only in combination with **hüč/hīč** ‘nothing, anything, none, any’, producing complex indefinites.
- **yak(ī), yek(ī)** ‘one, somebody, someone’. Examples include **yak-ī m-uš-e** ‘one says’ and **yek-ī m-āy** ‘someone comes’. The form **yak** can also have a distributive reading ‘each (one)’ and, in some contexts, a reciprocal interpretation; each use must be diagnosed from context rather than assumed from the form alone.
- **hüč** ‘any’ occurs with an indefinite-marked noun in a negative clause: **hüč xwidā-ī n-er-im** ‘I’m wretched!’ (literally, ‘I don’t have any God’).
- **čan midat-ī** ‘some time’ and **har āw-ī** ‘whichever (kind of) water’ illustrate indefinite suffixes with quantifiers where singularity is not necessarily implied.

### 4. Interaction with indefinite suffixes

Indefinite suffixes **-e** and **-ī(k)** may attach directly to indefinite pronouns. With indefinite adjectives, they attach to the noun or noun phrase being modified. Indefinite adjectives normally precede the nominal they modify. The quasi-article **ye**, historically related to **yak** ‘one’, precedes a noun or noun phrase and may reinforce indefiniteness or singularity; it often co-occurs with an indefinite suffix, as in **ye žin-īk** ‘a woman’ and **ye pyā-ī** ‘a man’.

Crucially, the suffix does not always signal a single countable individual: the source's **čan midat-ī** ‘some time’ and **har āw-ī** ‘whichever water’ show that the interpretation depends on the quantifier and construction. This prevents a simplistic equation of every indefinite suffix with singular ‘a/an’.

### 5. Cautions and course implications

1. Keep **kī** ‘who’ distinct from **ča/čī** ‘what’; the source explicitly describes an animacy distinction.
2. Teach **ča** as a pronoun and **če** as an adjective, with the usual indefinite marking on the modified noun phrase.
3. Mark **čī** before **=a** as a corpus observation, not a universal prohibition on other environments.
4. Present **ku/kura** and preposition + interrogative combinations as adverbial constructions, not as members of the personal-pronoun paradigm.
5. Separate **kasī**, **yakī**, **hüč**, **har kī/har čī**, and **čan** by meaning and syntactic function; do not flatten them into one generic ‘someone/something’ class.
6. Preserve the difference between indefinite pronouns and indefinite adjectives, even where their surface forms overlap.
7. Do not copy these Harsini forms into a general Laki lesson without comparative evidence from other varieties such as Češin and Kakavandi.
8. The examples below are scholarly Latin transcription and glosses. They must not be silently converted into Avasin spelling or treated as a standardized Laki orthography.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, §§3.5–3.6, pp. 107–119, especially examples (146)–(172). DOI: https://doi.org/10.20378/irb-51703. Official open-access record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

### Research status

The Harsini interrogative and indefinite examples above are directly attested in Belelli's published grammar. No parallel complete paradigm for Češin or Kakavandi has been established in this section. The section therefore documents Harsini only and leaves cross-dialect equivalence open.


## Research section 18 — Harsini cardinal and ordinal numerals

### Scope and evidence

This section summarizes Sara Belelli (2021), §3.7, pp. 121–124. The cardinal list combines forms attested in the Harsini text corpus with forms obtained by direct elicitation and DoBeS Archive materials; the book explicitly distinguishes these evidence types through text references. The following is a description of Harsini, not a standardized pan-Laki numeral system. The source's Latin transcription is retained and must not be silently converted into Avasin orthography.

### 1. Cardinal numerals

The published inventory includes:

| Value | Harsini form | Evidence note |
|---:|---|---|
| 0 | sifr | listed |
| 1 | yak | corpus [1:98]; variant ye has quasi-article use |
| 2 | dö | corpus [1:66] |
| 3 | si | corpus [1:107] |
| 4 | čwār | corpus [4:127] |
| 5 | panj | listed |
| 6 | šaš / šīš | corpus [7:65], [4:127] |
| 7 | haf(t) | corpus [1:93] |
| 8 | haš(t) | listed |
| 9 | nö | listed |
| 10 | da | listed |
| 11 | yā(n)za | listed |
| 12 | dwā(n)za | listed |
| 13 | sinza | listed |
| 14 | čwārda | listed |
| 15 | pānza | listed |
| 16 | šānza | listed |
| 17 | hivda | listed |
| 18 | hižda | listed |
| 19 | nuzda | listed |
| 20 | bīs | corpus [1:73] |
| 30 | sī | listed |
| 40 | č(ih)el | corpus [2:53] |
| 50 | panjā | listed |
| 60 | šas(t) | listed |
| 70 | haftā(d) | listed |
| 80 | haštā(d) | corpus [2:53] |
| 90 | navad | listed |
| 100 | sad | listed |
| 200 | döüs | listed |
| 300 | sīsad | listed |
| 400 | čwārsad | corpus [4:93] |
| 500 | pānsad | listed |
| 1,000 | hizār | corpus [4:88] |
| 1,000,000 | hizārhizār / milyān | listed alternatives |

The table above records the forms as printed in the source; parenthesized consonants and slash variants are retained rather than regularized. Not every listed item has a corpus citation, because the author supplements corpus attestations with elicitation and archive materials.

### 2. Compound numerals and word order

In compound cardinal numerals, the larger element precedes the smaller one. The elements are joined by the conjunction **=ö**, as in **sī-ö-šaš** ‘thirty-six’. In rapid speech, this conjunction may reduce to an indefinite vowel-like sound /i/ or disappear. An example in the source is **čwārsadpanjā** ‘four hundred fifty’.

Cardinal numerals precede the counted noun and do not take ezāfe in this construction. The counted noun follows in the singular, even when the numeral denotes a plural quantity:

- **haštād ruž** — ‘eighty days’
- **čihel šöw** — ‘forty nights’
- **haf(t) kwinā** — ‘seven holes’

An enumerative classifier may occur between numeral and noun; the Harsini classifier **gila** is treated separately in §3.8. Approximation can be expressed by placing **ye** before a numeral phrase, as in **ye haštād řuž** ‘about eighty days’, or by using a sequence of adjacent numerals, as in **dö si řuž** ‘two or three days’. The source also gives **dö si gila dit** ‘a couple of daughters’ and **si čwār gila āyl** ‘three or four children’.

Distributive meaning is formed by repeating the numeral, usually with **=a** between the repeated forms: **yaka_yak=a** ‘one by one’. The form **duān** is also documented as a variant of **dö** ‘two’; although it can have a partitive sense, the author notes that at least one example does not clearly support a partitive interpretation. The word for ‘half’ is **nism**.

### 3. Ordinal numerals

The productive ordinal suffix is **-im**, with an occasional variant **-om**. With compound numerals, the suffix attaches to the final element. Examples:

- **dit döwim** — ‘second daughter’
- **ye māhi čārdahome** — ‘a moon of the fourteenth (night)’
- **čārdahim / čārdahom** — ‘fourteenth’
- **panjāhim / panjāhom** — ‘fiftieth’

The ordinal ‘first’ is **yakim / yakom**, or the Arabic loan **avaɫ**. The ordinal of **si** ‘three’ is **siwim**. To avoid hiatus, a glottal fricative is realized after numerals ending in /a/ or /ā/; a homorganic glide occurs after numerals ending in /ö/ or /ī/, as in **döwim/döwom** ‘second’ and **sīyim/sīyom** ‘thirtieth’.

Ordinals can function as adjectives or adverbs. In adjectival use, they follow the noun they modify, with or without ezāfe. Fattah (2000: 304) reports another series with **-īn** added after **-im/-om** (e.g. **haftimīn/haftomīn** ‘seventh’). Belelli notes that these forms are not attested in the materials available for her study; they therefore must not be taught as verified Harsini forms on the basis of this book.

### 4. Grammatical implications and teaching cautions

1. Do not infer plural morphology on the counted noun from the numerical meaning: Harsini cardinal numerals normally precede a singular counted noun.
2. Distinguish the cardinal construction from ordinal adjective order: cardinals precede the noun; ordinals follow it.
3. Teach **=ö** in compound numerals and its possible reduction/deletion in rapid speech as a phonological/prosodic observation, not as arbitrary spelling variation.
4. Keep approximation (**ye** + numeral; adjacent-number sequences) separate from exact counting.
5. Keep distributive repetition (**yaka_yak=a**) separate from ordinary compound numerals.
6. Do not present every form in the cardinal list as corpus-attested: the author supplements the corpus with elicitation and DoBeS data.
7. Do not teach the **-īn** ordinal series as established Harsini usage; it is cited from Fattah but absent from Belelli's available materials.
8. The forms and rules in this section describe Harsini and require independent comparison before being generalized to Češin, Kakavandi, Kuhdasht or Laki more broadly.
9. All examples here use the author's scholarly Latin transcription, not Avasin spelling.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, §3.7.1–3.7.2, pp. 121–124. DOI: https://doi.org/10.20378/irb-51703. Official open-access record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Fattah, Ismaïl Kamandâr (2000), *Les dialectes kurdes méridionaux: étude linguistique et dialectologique*, cited by Belelli for the unattested secondary ordinal series and some comparative forms.

### Research status

The Harsini cardinal and ordinal inventories and their principal syntactic patterns are documented directly in Belelli (2021). No equivalent full paradigms for Češin or Kakavandi are established in this section. Cross-dialect comparison remains open; no missing forms have been supplied by analogy.


## Research section 19 — Harsini classifiers and measure expressions

### Scope and source

Sara Belelli (2021), §3.8, pp. 124–125, describes enumerative classifiers and measure words in Harsini. The construction places a classifier or measure expression between a numeral (or the indefinite adjective **čan** ‘some’) and a singular counted noun. Although classifiers are semantically nouns, they function like uninflected particles: they do not take ezāfe in this construction and may often be omitted without a major change in meaning. This is a Harsini description; forms cited from Fattah (2000) but absent from Belelli's corpus must remain explicitly unverified for the corpus.

### 1. Corpus-attested classifier: gila

The only classifier attested in Belelli's Harsini corpus is **gila** ‘piece, unit’. It is frequent with small objects and occurs occasionally with animals and humans. Attested examples include:

- **dö gila huř birsāq** — ‘two saddlebags of fritters’ [Text 1:67].
- **si gila dit** — ‘three daughters’ [Texts 7:1, 7:2].
- **si čwār gila āyl** — ‘three or four children’ [Text 5:45].

The source notes that **gila** is reported by Fattah (2000:323) as much more common than the comparable **dāna** ‘grain’ (from Persian *dāne*), which is occasionally used in other varieties of the region, such as Pāyravand. Do not treat **dāna** as corpus-attested Harsini on this evidence.

### 2. Other classifiers reported in the literature, not attested in this corpus

Belelli quotes the following from Fattah (2000:321ff.) as forms reported with reference to Harsini, but none is attested in her own samples:

- **sar** ‘head’: used to count cattle; diminutive forms **sarik/sarig** or **sarka** ‘small head’ can count small vegetables or objects.
- **sīx** ‘spit (for roasting meat)’: used almost exclusively with **kabāw** ‘roasted meat’.
- **liŋ** ‘leg’: counts one item from a pair, especially clothing.
- **lam** ‘stomach, belly’: a classifier characteristic of the Laki-Kermanshahi group; used in a childbirth expression. Example cited from Fattah: **panj lam āyl āwird-ø** ‘she gave birth to five children’ (literally ‘five belly child bring.PST-3SG’).
- **das** ‘hand’: generalized classifier for clothing or objects in a collection.

The following are described as more recent Persian-influenced additions in regional vernaculars and are likewise unattested in Belelli's Harsini sample:

- **tak** ‘single unit’, comparable to **liŋ** for one item of a pair.
- **tā** ‘unit’, generalized for countable nouns.
- **nafar** ‘person’ and **tan** ‘body’, used for counting humans.

These forms must be labelled “reported by Fattah; not attested in Belelli's corpus”, not presented as directly observed Harsini corpus data.

### 3. Measure words

Measure words share the same syntactic position as classifiers: between the numeral and the singular counted noun, without ezāfe. Belelli lists:

- **man** — a traditional weight measure of approximately three kilograms.
- **kīlu** — kilo.
- **mitr** — metre.
- **qāšoq** — spoon.

Corpus examples:

- **ye man xwirī** — ‘a man of wool’ [Text 1:28].
- **ye qāšoq řün** — ‘a spoon of butter’ [Text 5:33].

As a general rule, classifiers and measure words are mutually exclusive in a single quantity expression. The corpus expression **dö gila huř birsāq** is an explicit counterexample, however, so the restriction must be taught as a general tendency rather than an absolute rule.

### 4. Syntax and teaching implications

1. The basic pattern is numeral/quantifier + classifier or measure word + singular noun.
2. No ezāfe particle occurs between the classifier/measure word and the counted noun in these constructions.
3. **gila** is the only classifier directly attested in Belelli's Harsini corpus; the remaining classifier inventory is reported from Fattah and must be labelled accordingly.
4. Do not assume classifiers are required: the source says they may be omitted without significant change in meaning.
5. Keep classifier **gila** distinct from measure words such as **man** and **qāšoq**.
6. Do not claim classifier and measure word combinations are impossible: the corpus has a counterexample.
7. Do not generalize the Harsini inventory to Češin, Kakavandi or all Laki without independent evidence.
8. The examples use scholarly Latin transcription, not Avasin orthography.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, §3.8, pp. 124–125, examples and discussion. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Fattah, Ismaïl Kamandâr (2000), *Les dialectes kurdes méridionaux: étude linguistique et dialectologique*, pp. 321–324, as cited and critically qualified by Belelli (2021).

### Research status

The construction and **gila** examples are directly documented in Belelli's Harsini corpus. Other classifiers are reported through Fattah but are not attested in Belelli's sample. Measure-word examples are corpus-attested. Cross-dialect equivalence remains unestablished in this section.


## Research section 20 — Harsini adverbs: manner, time, place, quantity and degree

### Scope

Based on Belelli (2021), §3.9, pp. 126–129. The author defines the adverb class broadly: it includes adjectives and nouns used adverbially, as well as multiword adverbial expressions. Its boundaries overlap with prepositions. Adverbs may modify clauses/discourse or modify adjectives and other adverbs. Some time/place adverbs retain nominal properties: they can occur with prepositions, demonstratives, ezāfe or plural marking. Harsini adverbs also include Persian- and Arabic-origin loans. This is a Harsini description, not a pan-Laki inventory.

### 1. Manner

Most manner adverbs are adjective-adverbs, i.e. adjectives used to describe the manner of an action. Corpus examples include **qašaŋ** ‘properly, well’, **xās** ‘good, fine, well, properly’, **řās** ‘right’, **amānatī** ‘on deposit’, **zü** ‘quickly’, and **nāxwidāgā(h)** ‘unwittingly, accidentally’.

Other patterns:

- Demonstrative-based: **ījürī/ejürī** ‘this way, like this’; **ajürī** ‘that way, like that’.
- Indefinite-based: **har nuʕ** ‘in every way’.
- Arabic-origin adverbs: **hatman** ‘surely’, **ʕamdan** ‘intentionally’, **kwil(l)an** ‘totally, completely’, **hödudan** ‘approximately, more or less’.
- Reduplication: **zīzī** ‘very quickly, at full speed’; **töntön** ‘very quickly’; **yaka yak** ‘one by one’. Reduplication generally adds intensifying or distributive meaning.
- Preposition + abstract noun: **va/=a xwiš(h)āɫī** ‘happily’.

Some manner adverbs can take the comparative marker **-tir**. Do not assume every adjective can be used adverbially: the quality must be applicable to a process expressed by a verb.

### 2. Time

Adjectives can function as time adverbs, e.g. **zü** ‘early’ and **dīr** ‘late’. Other time adverbs have nominal/deictic characteristics:

- **īmšöw** ‘tonight’;
- **īla** ‘this time, then’;
- **anjā** ‘then’;
- **iska** ‘now’.

The inventory also includes Persian/Arabic-origin forms such as **alʔān** ‘now’, **hālā** ‘now’, **avaɫ** ‘at first, initially’, **āxir** ‘at last, finally’, **baʕd/baʕdan** ‘then, afterwards’, and **belaxara** ‘finally’.

Other expressions include **pas** ‘then’, **dī** ‘then’, **dögila/duwāra** ‘again’, **so/sob(h)** and **šöso** ‘the next day/morning, tomorrow’, **ye dafʕa** ‘suddenly’, and **har** with a repetitive/continuative adverbial use. Belelli stresses that **har** has multiple functions: indefinite adjective, discourse particle, and emphatic/reiterative adverbial particle. Its function must be diagnosed from context, not inferred from form alone.

The Persian-like plural ending **-hā** may mark adverbial time expressions, as in **modat(h)ā** ‘for some/a long time’. A comparable function is reported for Harsini plural **-al**, e.g. **zim(is)sānal** ‘in wintertime’, but Belelli attributes this example to Fattah (2000), not to her corpus.

### 3. Place

Place adverbs are mostly noun-adverbs, sometimes containing demonstrative or indefinite material. Examples include **īlā** ‘this way/side’, **alā** ‘that way/side’, and **har je** ‘wherever’. Many can also function as prepositions or occur in complex predicates.

Attested forms include:

- **ařyā/ařya** ‘back’;
- **ařer** ‘(to) here’; **ařetā** ‘back’;
- **dīm** ‘behind’;
- **era** ‘here’; **vera** ‘(to/from) here’; **wira** ‘there’;
- **va/=a deyšt** ‘outside’; **va/=a dimā** ‘back’;
- **va/=a sar** ‘up(wards)’; **va/=a nām** ‘inside’;
- **va/=a nwā** ‘before, over’; **va/=a xwor** ‘down(wards)’;
- **maqrib** ‘west(wards)’.

The plural marker **-al** may contribute approximation in place adverbs: **wirala** ‘thereabout’. Reduplication can also form place expressions, e.g. **va/=a düredür** ‘from afar’.

### 4. Quantity and degree

Quantity/degree adverbs may precede adjectives and form absolute superlatives. Some are demonstrative-based (**eqira** ‘this much’, **aqira** ‘that much’) or indefinite-based (**har čī** ‘however much’). Other examples include **qirī** ‘a bit’, **ye zaře** ‘a bit’, and **fira** ‘much’. Arabic-origin items include **lāaqaɫ** ‘at least’ and **faqat** ‘only’.

### 5. Analytical cautions and course implications

1. Do not treat the Harsini adverb class as a sharply bounded word class: it overlaps with adjectives, nouns and prepositions.
2. Separate manner, time, place and quantity/degree by function, while noting that one form may have multiple uses.
3. Teach adjective-adverbs as adjectives used adverbially, not as evidence that the adjective has necessarily changed lexical category.
4. Keep reduplicated forms distinct from ordinary compounds; reduplication often adds intensity or distribution.
5. Treat **har** as polyfunctional and resolve its role from syntax and discourse context.
6. Mark **zim(is)sānal** as an example reported via Fattah, not as a Belelli corpus token.
7. Place expressions may behave nominally and combine with prepositions, demonstratives, ezāfe or plural marking; do not assume all are simple invariant adverbs.
8. Loanword origin (Persian/Arabic) is a descriptive observation, not a reason to exclude a form from the synchronic Harsini inventory.
9. These forms are documented for Harsini; no generalization to all Laki varieties is made here.
10. All examples preserve the scholarly Latin transcription and are not an Avasin orthographic standard.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, §3.9, pp. 126–129. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- Fattah, Ismaïl Kamandâr (2000), *Les dialectes kurdes méridionaux: étude linguistique et dialectologique*, p. 654, cited by Belelli for **zim(is)sānal**.

### Research status

The main adverbial classes and examples are documented in Belelli's Harsini grammar. The source distinguishes corpus examples from forms cited through earlier literature. No full equivalent inventory for Češin or Kakavandi is established here; cross-dialect comparison remains open.


## Research section 21 — Harsini discourse particles and adpositions

### Scope and source

Based on Belelli (2021), §§3.10–3.11, pp.129–142. The description below is specifically Harsini. Belelli notes that adpositions are a rich and diversified class in Harsini, including primary prepositions, secondary prepositions and a small set of circumpositions. Many prepositions are polysemous; their interpretation depends on the semantic relation and the construction. The author also notes that the presence or absence of particular prepositions can be relevant to the geolinguistic characterization of the Laki-Kermanshahi group, but this does not license treating every Harsini item as pan-Laki.

### 1. Discourse particles: additive =īš

Discourse particles form a heterogeneous class: nouns, adjectives, adverbs, interjections, clitics and complex expressions may serve discourse-pragmatic functions. Many forms are of Arabo-Persian origin. They provide contextual clues and can signal speaker–hearer relations, stance toward an utterance, or relations across a text.

The additive clitic **=īš** means ‘also, too, as well’. It can attach to different hosts, including nominal and pronominal elements. In coordination it can reinforce the conjunction, e.g. **žin=ö pyā=yš** ‘women and men too / women and men’, with the additive clitic attached to the second conjunct. Another example **öw=š xu dī heywān-īk=a** is translated ‘Well then, it is an animal’, illustrating a discourse use with a pronominal host. Do not equate every occurrence of =īš with a simple lexical ‘also’: discourse context matters.

### 2. Primary prepositions

Primary prepositions are relatively few and generally simple, but many are polysemous.

- **va**: ‘from, to, at, in, with, by, (made) of’. Spatially it can mark location, source and direction; figuratively it can introduce source/origin, goal, recipient or addressee. It also marks manner, means, instrument and material. Examples include **va tārīkī** ‘in darkness’, **va Harsīn** ‘from Harsin’, and **va pař** ‘with a feather’.
- **až**: ‘from’, especially source/origin; occasionally used instead of **va**. Its initial consonant may be dropped in pronunciation, making it difficult to distinguish from the directional particle **=a**.
- **ařā**: ‘to, for’, introducing goal, recipient or benefactive.
- **čü**: ‘as, like’; only one occurrence in the corpus, and its interpretation is described as uncertain.
- **bī**: ‘without’; the attested context is unclear.
- **az**: a single attestation as a variant of **až**, perhaps influenced by Persian; not a productive alternate established by the evidence.
- **bi**: ‘to, by’; probably a Persian-influenced form, occasionally used instead of **va** for goal/recipient/addressee.
- **bā**: ‘with’; probably borrowed from Persian, occurring instead of the more common **vagard** for accompaniment.
- **dar**: ‘in’; likely Persian borrowing, attested once.

The preposition **va** is often cliticized to a preceding element and realized as **=a**. This creates a major analytical ambiguity: the same surface sequence **=a** may also be a demonstrative, indicative particle or another grammatical element. Its role must be identified from syntax, stress and meaning, not from spelling alone.

Before bound pronouns, some prepositions show an inserted nasal element /n/, e.g. **va-n=ī**. Similar behavior is reported with the cliticized form **=a** in particular source/instrument constructions. The preposition **ařā** regularly takes the relevant vowel-initial form of the bound-pronoun series.

### 3. Secondary and complex prepositions

Secondary prepositions are often built from a noun/adverb plus a primary preposition or ezāfe particle. Attested examples include:

- **va/=a pišt** ‘behind’;
- **va/=a sar** ‘on, over, for, to’;
- **va/=a šān** ‘next to’;
- **va/=a šun** ‘after, in search of’;
- **va/=a tah** ‘at/to/from the bottom of, under’;
- **va/=a tu** ‘in, inside, into’;
- **va/=a var** ‘on, in front of, before’;
- **va/=a žīr** ‘under’;
- **ařā xātir** ‘because of, for the sake of’.

Other lexicalized complex prepositions include **vagard, agard, ard** ‘with’; **varin, arin** ‘from, to, with, for, after’ (the /n/-final form is described in combination with bound pronouns); and **vere** ‘towards, to’, whose attestation in the available material is limited. Secondary forms **jür** and **mes(ɫ)e** mean ‘like, as’; Belelli treats them as likely occasional Persian loans.

Some combinations have limited or single attestations. For example, **va/=a tah** occurs once and appears to be followed by ezāfe. Do not present every listed meaning as equally frequent or every construction as fully productive.

### 4. Circumpositions

Circumpositions consist of a preposition (simple or complex) followed by a clitic/postposed element attached to the end of the modified nominal. The preposition carries most of the semantic content; the postposed element can emphasize movement or contribute a figurative sense. Attested patterns include:

- **va/=a … =(a)rā**;
- **va/=a … =(i)rā**;
- **va/=a mil … =arā**;
- **va/=a … =ā**, with a possible **=ava** variant in two examples.

Examples include **āw=irā** ‘into the water’, **mašad=irā** ‘to Mashhad’, and **šöso=rā … alʔān** ‘from morning until now’. The postposed particles may occur alone in a few examples, but their function there is unclear. Belelli suggests a possible relationship between these postpositions and verbal particles, while explicitly noting that the relationship remains opaque.

### 5. Analytical cautions and course implications

1. Teach **va** as a highly polysemous preposition whose interpretation depends on the relation and construction, not as a one-to-one equivalent of a single English/Kurdish preposition.
2. Distinguish the preposition **va** from its cliticized realization **=a**, and distinguish both from homophonous demonstrative/indicative particles.
3. Keep rare forms (**čü**, **az**, **dar**, **bī**) labeled as limited or unclear attestations; do not infer productivity from one example.
4. Separate primary prepositions from secondary/complex prepositions and circumpositions; they have different internal structures.
5. The final postposition in a circumposition is not simply another preposition; it attaches to the end of the nominal constituent.
6. Record bound-pronoun interaction, including nasal insertion with **va** and **=a**, as a morphophonological pattern requiring examples, not as a universal rule for all prepositions.
7. Treat **=īš** as an additive/discourse clitic with pragmatic range, not only as a conjunction.
8. The author notes potential geolinguistic significance for some prepositions, but cross-dialect conclusions require direct comparative evidence.
9. All examples here are in scholarly transcription and must not be mistaken for an Avasin orthographic prescription.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, §§3.10–3.11, pp.129–142. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full text: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

### Research status

The Harsini inventory of primary prepositions, secondary prepositions and circumpositions is documented from Belelli's grammar. Some forms are rare, have one attestation, or have uncertain interpretation. No equivalent full paradigms for Češin or Kākāvandi are established in this section; comparative work remains open.


## Research section 22 — Harsini coordination and subordination: clause-level syntax

### Scope and source

Based on Belelli (2021), §3.14, pp.195–210, with the conjunction inventory in §3.12, pp.143–144. The account is specifically about the Harsini variety documented in the book. The source distinguishes coordination (grammatically equivalent units) from subordination (a dependent clause related to a main clause). It emphasizes that subordinating link-words may be omitted, leaving parataxis; in such cases, the relationship is inferred from context. Tense and mood choice is semantically motivated rather than governed by a rigid sequence-of-tense rule.

### 1. Coordination of clauses and sentences

The conjunctions used to coordinate words and phrases also join clauses and sentences:

- **=ö** ‘and’ coordinates clauses. Example (411): ‘He puts the rock at its entrance and goes away.’
- **na … (=ö) na** ‘neither … nor’ coordinates negative alternatives. Example (412): ‘I am neither a sprite nor a human being.’
- **či … (=ö) či** ‘whether … or’ / ‘both … and’ can coordinate alternatives or paired constituents. Example (413) uses it with two subjunctive verbs: ‘whether they get it or not, they must maintain this tradition.’
- **yā** ‘or’ can occur alone, or be repeated as **yā … (=ö) yā** ‘either … or’. Example (414): ‘they are ten or twelve households.’
- **valī** ‘but, however’ is an adversative connective joining clauses/sentences of equal rank. Example (415) occurs in a conditional narrative and contrasts the consequences of two alternatives.

Coordinated clauses may also be juxtaposed without an overt conjunction, with or without a noticeable pause. Example (416) describes a sequence of actions (‘she fries it, puts it in a packet, and throws it to the bottom of the saddlebag’). Thus, absence of an overt conjunction does not mean that clauses are unrelated.

### 2. Subordination: general properties

Subordinating link-words include simple conjunctions and complex conjunctional phrases. The generalized complementizer **ki** and variants **ka, gi, ga** are by far the most frequent. They introduce subject and object complement clauses, relative clauses, and adverbial clauses with temporal, causal or consecutive meanings. They also combine with conjunctions, pronouns, adverbs and prepositions to form more specific subordinators.

Subordinating elements are often omitted, producing parataxis. Where a subordinator is absent, the semantic relation must be recovered from context. Mood selection follows a broad semantic contrast:

- **Subjunctive** is used when the dependent event is eventual, contingent, uncertain, possible, desired or otherwise non-factual.
- **Indicative** is used when the event is presented as real or factual.
- **Imperfective** can express irreality, particularly in counterfactual constructions.

These are general tendencies, not mechanical rules: the source notes that tense and mood are selected according to meaning.

### 3. Complement clauses

Subject and object complement clauses can be introduced by **ki** (or its variants) or occur without an overt complementizer.

- After verbs of saying, observing, verifying, knowing, believing or feeling, the dependent verb is normally **Indicative**. Examples include **ma-zān-im (ki) …** ‘I know (that) …’ and **mardim m-uš-in (ki) …** ‘people say (that) …’.
- After a main verb expressing doubt, and after expressions of necessity, hope, decision, habit or volition, the **Subjunctive** is preferred.
- Impersonal expressions of supposition, necessity, decision or evaluation also normally take the Subjunctive. If the event is already accomplished or its certainty is emphasized, the Indicative may occur instead.
- Complement clauses can introduce direct speech after a verb of saying/thinking; the introductory verb can also be implicit.

Do not teach **ki** as obligatory: omission and parataxis are documented. Do not teach the Subjunctive as a universal complement-clause marker: the main-clause meaning and the speaker's presentation of the event determine the choice.

### 4. Relative clauses

Relative clauses are introduced by **ki** (or variants) and follow their antecedent. The antecedent may be repeated or cross-referenced inside the relative clause by a personal or demonstrative pronoun.

The source distinguishes:

- **Restrictive/determinative** relatives, which identify or delimit the nominal head.
- **Non-restrictive/appositive** relatives, which add supplementary information.
- An intermediate type in cleft constructions, where a relative clause supplies essential information but is not a straightforward restrictive modifier.

The head of a restrictive relative clause may optionally carry the relative particle **=ī** (realized **=y** before /a/ and /ā/ and not realized after /ī/). The particle is often omitted. A demonstrative adjective on the head normally excludes the relative particle, although an example with both is attested. In restrictive relatives, **ki** is closely attached in pronunciation to the nominal head; non-restrictive relatives are separated by a short pause and the head is not overtly marked.

Indefinite relative clauses can be introduced by **har ke/har kī** ‘whoever’, **har čī** ‘whatever/whichever’, **har kām** ‘each one’, **har je** ‘wherever’, or a noun preceded by **har**. The complementizer can follow these expressions but is often omitted. Indicative is used for factual readings; Subjunctive is preferred for contingency or doubt.

### 5. Adverbial clauses

Belelli identifies temporal, purposive, consequential, causal, concessive and comparative relations. The source reports no adverbial clauses of comparison in the available Harsini material; this is an absence in the documented corpus, not proof that the construction is impossible.

**Temporal clauses**

- **ki** can introduce concomitant time (‘when’), placed after a nominal element in the dependent clause.
- **tā** introduces ‘until, as long as, while’; it can also mean ‘as much as/as far as’.
- **iska (ki)** means ‘as soon as’.
- **baʕd (a ya) ki** means ‘after’.
- **vaxtī (ki)** and **zamānī (ki)** mean ‘when’; they can combine with prepositions, e.g. **až vaxtī (ki)** ‘since’, **tā vaxtī (ki)** ‘until’, **tā zamānī (ki)** ‘until’.
- Temporal clauses may be paratactic. When the temporal event precedes the main event, a Pluperfect may be used; Subjunctive may emphasize eventuality or uncertainty.

**Purpose clauses**

- **ki** or **tā** can introduce purpose (‘so that’); the dependent verb is Subjunctive.
- Some purpose-like constructions use an Infinitive, but the source treats these examples cautiously (‘seem to involve’ an infinitive), so do not present this as an unrestricted rule.

**Consequence clauses**

- **ki** or **va jürī (ki)** ‘in a way that’ may introduce a result/consequence clause; parataxis is also possible.
- The Subjunctive occurs when the consequence is eventual or not presented as an established fact.

**Causal clauses**

- **ki** alone can introduce a causal clause.
- More frequent causal linkers include **čü(n) (ki)** ‘since, because’, **ařā (ya ki)** ‘for, because’, and **bi xātir (ya ki)** ‘because, on account of’.

**Concessive clauses**

- The attested concessive linker is **har čī** ‘whatever, however much, much as’. The complementizer may follow but is absent in all examples in the available corpus.
- The Subjunctive is used when the dependent event is presented as eventual.

### 6. Conditional clauses

The most frequent conditional conjunction is **a(ga)r** ‘if’. The tense and mood in the protasis (condition) and apodosis (result) vary according to the semantics of the conditional.

1. **Realizable or possible present/immediate-future condition:** the protasis normally uses Present Subjunctive; the apodosis uses Present Indicative (often future or habitual in meaning) or Imperative.
2. **Condition in a future context but temporally prior to the result:** the protasis may use a Past tense, generally Preterite or Pluperfect functioning with a Past-Subjunctive interpretation. A rare Present Indicative protasis is also attested.
3. **Past counterfactual:** the protasis uses Past Subjunctive and the apodosis Imperfective. The source notes uncertainty about whether Imperfective can replace Past Subjunctive in the protasis; this point must remain provisional.

The book explicitly warns that the Past Subjunctive is sparsely attested in Harsini material. Do not overstate the paradigm or turn the observed pattern into an exceptionless formula.

### 7. Analytical cautions and course implications

1. Separate coordination from subordination: equal-rank units versus dependent clauses.
2. Teach **ki** as a highly frequent generalized complementizer, not as the only possible subordinator and not as obligatory.
3. Explain parataxis: clause relations can be conveyed without an overt conjunction.
4. Present Indicative/Subjunctive selection semantically, not as a rigid tense-agreement sequence.
5. Separate restrictive and non-restrictive relatives; explain the optional relative head marker **=ī** and its homophony with other morphemes.
6. Teach temporal, purpose, result, causal and concessive clauses as distinct functions, with their attested linkers.
7. Do not invent comparative adverbial clauses: none are attested in the available Harsini material according to the source.
8. Treat Past Subjunctive and counterfactual patterns as provisional because evidence is limited.
9. The source's Latin examples are scholarly transcription, not Avasin orthography; no pan-Laki generalization is made.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, §3.12, pp.143–144; §3.14, pp.195–210. DOI: https://doi.org/10.20378/irb-51703. Official repository record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

### Research status

Clause coordination, complement clauses, relative clauses, adverbial clauses and conditional clauses are documented from Belelli's Harsini grammar. Some constructions are optional, paratactic or sparsely attested. A parallel full comparison with Češin and Kākāvandi remains to be established.


## Research section 23 — Harsini word formation: derivation, reduplication and compounding

### Scope and source

Based on Belelli (2021), Chapter 4, §§4.1–4.3, pp.213–226. This chapter documents Harsini lexical formation, including category change, affixation, reduplication and compounding. The author stresses that although many suffixes occur, only a limited subset is productive. Compounding is described as the most productive mechanism of lexical innovation in Harsini. This is a description of Harsini, not a unified Laki word-formation rulebook.

### 1. Derivation: suffixation

**-ī** forms abstract or concrete nouns from nouns and adjectives: **döz** ‘thief’ → **dözī** ‘theft’; **ʕarus** ‘bride’ → **ʕarusī** ‘wedding’; **xwaš** ‘good, happy’ → **xwašī** ‘happiness’; **dirīž** ‘long’ → **dirīžī** ‘length’. It also forms activity nouns after occupation names (e.g. **kwilfatī** ‘housekeeping’) and relational adjectives from place/noun bases (e.g. **harsīnī** ‘pertaining to Harsin’). The relational-adjective use is described as highly productive.

**-ī(n)** forms material or colour adjectives from nouns: **zař** ‘gold’ → **zařī** ‘golden’; **nama(d)** ‘felt’ → **nameyn** ‘felt-made’; **ču** ‘wood’ → **čuwī(n)** ‘wooden’. The nasal is not present in every form. Figurative extensions are possible, e.g. **saŋ** ‘stone’ → **sangīn** ‘made of stone; heavy’.

**-in** forms adjectives from nouns, adjectives or adverbs: **bān** ‘top’ → **bānin** ‘upper’; **čirk** ‘dirt’ → **čirkin** ‘dirty’.

**-a** forms concrete nouns from nouns, adjectives and numerals, and can form action nouns from verbal stems: **sifīd** ‘white’ → **sifīda xā** ‘egg white’; **č(ih)el** ‘forty’ → **čil(l)a** ‘period of forty days’; **xan-** ‘laugh (Present stem)’ → **xana** ‘laughter, smile’. It can follow **-īn** adjectives: **čuwīn** ‘wooden’ → **čuwīna** ‘wooden thing’; **nameyn** ‘felt-made’ → **nameyna** ‘felt-made thing’.

Diminutive, hypocoristic and endearment suffixes include **-aɫa, -üla, -ik/-ka, -ak, -ča, -čik/-čka, -jik**. Examples: **büčik** ‘small’ → **büčkaɫa** ‘tiny’; **mama(d)** → **mamüla** (affectionate form of Mohammad); **qālī** ‘carpet’ → **qālīča** ‘small carpet/rug’. Crucially, some forms with these suffixes are lexicalized and no longer transparently diminutive: **činjik** ‘core/kernel’, **malüčik** ‘sparrow’, **tütik** ‘puppy’, **mamak** ‘breast’. The form should not be mechanically interpreted as “small X”.

Other suffixes in the Harsini lexicon include:

- **-gar, -čī**: occupation/agent nouns, e.g. **zařgar** ‘goldsmith’, **qāčāxčī** ‘smuggler’; some are of Turkic origin.
- **-(a)vān**: reported by Fattah (2000), nearly unproductive; e.g. **gāvān** ‘cattle breeder’.
- **-(i)ssān**: place nouns, e.g. **bīmārissān** ‘hospital’, **lakissān** ‘Lakestān’; also season names **zim(is)sān** ‘winter’, **tāw(is)sān** ‘summer’.
- **-dā(n)**: container nouns, e.g. **āyldān** ‘womb’ from **āyl** ‘child’.
- **-man**: possession of a quality, e.g. **döwɫaman** ‘rich’.
- **-sān**: similarity, e.g. **ʕarusān** ‘doll’ (literally ‘bride-like’).
- **-wāna, -wānik**: limited accessory/jewellery nouns, e.g. **kilkawāna** ‘ring’, **milwānik** ‘necklace’.
- **-ar, -ān**: agent/action nouns from Present verbal stems, e.g. **-kar** ‘doer’, **-dar** ‘giver’, **-xwar** ‘eater’, **-gīrān** ‘taking’, **-banān** ‘application/blockage’.
- **-ānī**: nouns from nouns, e.g. **lifānī** ‘twin’.
- **-(y)atī**: a small number of nouns, e.g. **āzīyatī** ‘mourning’.
- **-āna**: nouns and adjective-adverbs, e.g. **čaqāna** ‘finger snapping’.
- **-akī**: adjectives/adverbs from nouns, adjectives or adverbs, e.g. **šöwakī** ‘at night’.

Many other suffixes are rare, unproductive or part of borrowed words. The inventory above must not be presented as a set of equally productive rules.

### 2. Derivation: prefixation

Prefixation is less widespread than suffixation; the number of derivational prefixes is smaller, and derived words generally remain in the same lexical category as their base.

- **hām-** indicates sharing a quality or property, often with a noun base: **sā** ‘shadow’ → **hāmsā** ‘neighbour’ (literally, one sharing the same shadow); **zāmā** ‘groom’ → **hāmzāmā** ‘brother-in-law’. A Persian-like variant **ham-** is also attested in some forms.
- **nā-** expresses negation or the opposite quality: **xwaš** ‘good/happy’ → **nāxwaš** ‘sick’; **řāhat** ‘comfortable’ → **nāřāhat** ‘uncomfortable/upset’.
- **lā-**, of Arabic origin, occurs in occasional lexicalized loans, e.g. **lāaqaɫ** ‘at least’; it is not a productive general negative prefix.
- Prepositional elements **bī-** ‘without’ and **bā-** ‘with’ attach to nominal bases: **bīkār** ‘unemployed’, **bīčāra** ‘hopeless/miserable’, **bāxavar** ‘informed’, **bāhuš** ‘intelligent’. The analysis may overlap with compounding.

### 3. Reduplication

Reduplication forms mostly adjectives and adverbs, but also nouns. It commonly expresses repetition, distribution or intensity.

- Simple juxtaposition: **tön** ‘quick’ → **töntön** ‘very quickly’; **zü/zī** ‘early’ → **zīzī** ‘very early’.
- Echoic/onomatopoeic forms: **taktak** ‘knock’, **čiřčiř** ‘drip’, **wāpwāp** ‘bow-wow’, **qwitqwit** ‘cluck’, **myowmyow** ‘meow’. Echoic reduplication is described as very productive and a source of playful coinages.
- Linking material: a vowel **-a-** or conjunction **=ö** may connect the repeated elements: **kiz** ‘burning sensation’ → **kizakiz** ‘continuous/intense burning’; **qwit** ‘cluck’ → **qwitöqāt** ‘continuous/intense clucking’. One form **düredür** ‘afar’ has **-e-**, but the source leaves its analysis uncertain.
- Changed second element: the second member may show a changed vowel (often /ā/) or initial consonant (often /m/). These forms can express a generic plural sense ‘X and the like’, e.g. **taɫāmaɫā** ‘gold and the like’, **ʕaxdömaxd** ‘marriage contracts and the like’, **qāčāqömāčāq** ‘smuggling and the like’.
- Distributive repeated expressions with clitic **=a**: **māɫa māɫ** ‘from house to house’, **viɫāta viɫāt** ‘from village to village’, **šara šar** ‘from town to town’, **yaka yak** ‘one by one’. A full **va** may occur between repeated forms in limited examples, e.g. **xana va xana** ‘from smile to smile’.

### 4. Compounding

Belelli identifies compounding as the most productive mechanism of lexical innovation in Harsini and divides compounds into **copulative** and **determinative** types.

**4.1 Copulative compounds**

Two elements (usually nouns or adjectives) are coordinated and both function as semantic heads. The elements are often synonymous or complementary; the resulting binomial can express a whole or totality.

- Noun + noun: **žin** ‘wife’ + **šü** ‘husband’ → **žinšü** ‘married couple’; **das** ‘hand’ + **pā** ‘foot’ → **daspā** ‘hands and feet’; **šöw** ‘night’ + **so** ‘morning’ → **šöso** ‘next morning/tomorrow’.
- Adjective + adjective: **tak** ‘single’ + **tanyā** ‘alone’ → **taktanyā** ‘all alone’; **kam** ‘little’ + **kwitī** ‘piecemeal’ → **kamkwitī** ‘partially’.
- The elements may be linked by **=ö**; in some cases the linker is optional and variants occur without meaningful difference, e.g. **damřü ~ damöřü** ‘face’.
- Prepositional elements may participate in a small number of compounds, e.g. **baraftāw** ‘sunflower’ (with **bar** ‘in front of/towards’ + **aftāw** ‘sun’).

No copulative compounds with verbal stems, infinitives or participles are attested in the material described by Belelli.

**4.2 Determinative compounds**

These have a semantic head and a qualifier. Belelli distinguishes **dependent** and **descriptive** compounds.

- **Dependent determinative compounds** express a case relation, often genitive-like, between the head (noun, adjective or verbal stem) and qualifier (noun, adjective or adverb). The qualifier may precede or follow the head; a linking vowel is rare. Many kinship and anatomical terms belong here. Examples: **šübirā** ‘brother-in-law’ (husband’s brother), **birāžin** ‘sister-in-law’ (brother’s wife), **bowažin** ‘stepmother’, **kafdas** ‘palm’, **mič das** ‘wrist’, **kwinā pit** ‘nostril’, **pišt čam** ‘eyelid’, **sarā** ‘spring/headwater’. Compounds with **gā(h)** ‘place’ and **xāna** ‘house’ as heads include **tafrīgā(h)** ‘place of leisure’ and **mirdašurxāna** ‘mortuary’.
- Dependent compounds may combine a nominal element with a verbal element: **šīrxwar** ‘newborn/nursling’ (milk + ‘eater’), **fātakar** ‘person who celebrates a funeral’, **xanabanān** ‘henna ceremony’, **ziɫatirik** ‘fear/terror’ (literally ‘gallbladder explosion’). Kinship terms with the Past stem **zā-** ‘give birth’ include **hāɫuzā**, **mīmzā**, **birārzā**, **ditarzā**, **kwiřarzā**.
- **Descriptive determinative compounds** have a head noun accompanied by an appositional noun or qualifying adjective. The qualifier can precede or follow, and compound marker **-a-** may or may not appear. Examples: **dasabirā** ‘half-brother/best friend’, **māŋašöw** ‘moonlight night’, **kaɫašer** ‘rooster’ (lion-head), **dā kaɫiŋ** ‘grandmother’, **bowa kaɫiŋ** ‘grandfather’, **pīramard** ‘old man’, **pīražin** ‘old woman’, **badbaxt** ‘poor/miserable’, **lampiř** ‘pregnant’ (full belly).

### 5. Analytical cautions and course implications

1. Distinguish derivation (affixation/category change), reduplication and compounding; they are separate word-formation mechanisms.
2. Do not label every listed suffix productive. Belelli explicitly says only a limited number are productive; some are rare, lexicalized or borrowed.
3. Teach **-ī** with its distinct nominal and relational-adjective functions; do not collapse them into one meaning.
4. Distinguish **-ī(n)** material/colour adjectives from **-in** adjectives and from the various nominal **-a** formations.
5. Diminutive-looking suffixes can be lexicalized without diminutive meaning; lexical items such as **tütik** must not be analyzed mechanically as ‘small puppy’ unless the source supports it.
6. Prefixation is less widespread; **nā-**, **hām-**, **bī-**, **bā-** and borrowed **lā-** have different meanings and productivity.
7. Reduplication expresses several semantic patterns: intensity, iteration, sound imitation, generic plurality and distribution. These must be taught as distinct functions.
8. Compounding is the most productive mechanism in the Harsini description. Separate copulative compounds (two semantic heads) from determinative compounds (head + qualifier).
9. In determinative compounds, word order can vary and the linking element is often absent; do not force a single fixed order.
10. Examples and spellings are Belelli's scholarly transcription, not Avasin orthography. No all-Laki generalization is made.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, Chapter 4, §§4.1–4.3, pp.213–226. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

### Research status

Derivation, reduplication and both major compound types are documented in Belelli's Harsini grammar. The account explicitly distinguishes productive patterns from rare, lexicalized and borrowed formations. Comparative coverage for Češin and Kākāvandi remains incomplete; no unified Laki word-formation paradigm is claimed.


## Research section 24 — Comparative framework: Harsini, Češin, Kakavandi and the Laki–Southern Kurdish continuum

### Purpose and methodological caution

This section establishes a cautious comparative baseline for future course writing. It does not claim that the three documented varieties exhaust Laki variation or that their features define a single uniform system. The sources differ in scope and method: Belelli (2021) is a broad grammar, text corpus and lexicon of Harsini; Rasekh-Mahand (2024) is a fieldwork-based sketch of selected nominal and alignment features in Češin; Mirdehghan and Moradkhani (2010) focus specifically on personal pronouns in Kakavandi. A feature absent from a short article or limited corpus must be recorded as “not documented here”, not “absent from the dialect”.

### 1. Geographic and classificatory context

Harsini is the variety spoken in Harsin, in south-east Kermānshāh Province. Belelli places it within the Laki-Kermānshāhi group but argues that it is transitional between Southern Kurdish and Laki “proper”, with many traits closer to Laki “proper” than to geographically more distant Southern Kurdish varieties. The book describes Harsini as a specific local variety, not as the entirety of Laki.

The 2023 corpus-creation study by Ahmadi, Azin, Belelli and Anastasopoulos describes Laki-Kermanshahi varieties as an intermediate continuum: Laki-like traits increase from Sahne toward Harsin, while Southern-Kurdish-like traits increase in the opposite direction. It identifies Harsin as showing the highest morphological and lexical similarity to Laki “proper” and Sahne as closest to Southern Kurdish. This is a continuum hypothesis based on the literature and data reviewed, not a complete survey of every village.

Češin is a Laki-speaking village near Hamedān, surrounded by Persian- and Turkish-speaking communities. Rasekh-Mahand's fieldwork began in 2021 and included 89 minutes of audio/video recordings plus elicitation with native consultants. The paper compares selected Češin features with Harsini, Kakavandi and Southern Kurdish; it does not offer a full grammar of Češin.

### 2. Initial comparative matrix: nominal morphology

| Feature | Harsini (Belelli 2021) | Češin (Rasekh-Mahand 2024) | Kakavandi | Status |
|---|---|---|---|---|
| Definite marker | stressed **-a**, **-ka** after /ā/; optional in some contexts | stressed **-a**, **-(a)ka** after /ā/; also vocative/demarcative uses | not fully surveyed in the sources used here | Similar broad pattern in Harsin and Češin; distribution and discourse use need separate treatment |
| Indefinite marking | unstressed **-e**, **-ī**; **ye** as quasi-article; detailed alternations | **-ī**, **ye**, and reported **ew** as an additional indefinite determiner | not fully surveyed here | Shared **-ī/ye** evidence; do not assume identical full system |
| Definite plural | **-al + -a**, realized **-il-á** in stress context; corpus allomorphy | **-ela**, reduced **-la** after /a, ā/ | not established by this comparison | Harsin and Češin both show PL+DEF structure, but surface allomorphs differ |
| Ezafe | juxtaposition dominant; some traces of Ezafe particle | article reports no Ezafe particle in its Češin data; head and dependent juxtaposed | not surveyed here | Similar juxtaposition tendency, but corpus and author descriptions differ |
| Demonstrative particle | unstressed **=a** after demonstrative-marked NP | unstressed **=a** at the right edge of demonstrative NP | not surveyed here | Similar construction documented in Harsin and Češin |

### 3. Initial comparative matrix: personal clitics and alignment

| Feature | Harsini | Češin | Kakavandi | Analytical implication |
|---|---|---|---|---|
| Independent pronouns | full paradigm documented | full paradigm documented | specific pronoun study exists | compare forms only with equivalent paradigms and transcription conventions |
| Bound pronouns: possessor | yes | yes | yes | shared function, with variant forms |
| Direct object clitics | documented | documented; not obligatory, not fully grammaticalized object agreement | documented | function and host placement differ |
| Adpositional complement | documented | documented | documented | broad shared function, but individual prepositions and forms vary |
| A-past marking | not in Belelli's Harsini analysis | not in Rasekh-Mahand's Češin analysis | reported as an A-past function; obligatory in Mohammadirad's analysis | a significant contrast; do not merge clitic systems into one pan-Laki paradigm |
| Alignment | Harsini has ergative patterns in past transitive clauses | predominantly accusative, with some possible remnants of tense-sensitive alignment, especially 3rd person | tense-sensitive alignment described | the alignment contrast requires a dedicated verb/clitic comparison, not inference from pronoun forms alone |

### 4. Selected comparative facts with source support

**Definiteness and vocative.** Češin uses stressed **-a** for definite nominals and **-(a)ka** after /ā/. The latter also occurs in kinship terms of address, e.g. **berā-ka=m** ‘my brother!’ and **koř-aka=m** ‘my son!’. This resembles Harsini **-a/-ka**, but the vocative/demarcative distribution should be recorded independently.

**Indefiniteness.** Rasekh-Mahand describes Češin **ye** and **-ī**, and reports **ew** as a second indefinite determiner type in the variety. The article says the indefinite markers **-ī** and **ye** are identical to Harsini; this does not establish that all Harsini allomorphy and distribution occur in Češin.

**Plural.** Češin **-ela** is analyzed as PL **-al** + DEF **-a**, with reduction to **-la** after final /a/ and /ā/. Harsini also has PL **-al** and definite suffix **-a**, but its stress-conditioned surface forms and corpus distribution are described separately. The shared morphological analysis should not erase the difference in surface realization.

**Ezafe.** Belelli reports that Harsini often juxtaposes head and dependent elements, with traces of an Ezafe particle. Rasekh-Mahand reports simple juxtaposition without an Ezafe particle in the Češin data. This is a potentially shared tendency, but the evidential statements are not identical.

**Personal clitics.** Rasekh-Mahand explicitly contrasts Češin and Harsini with Kakavandi: in Harsini and Češin the clitics are not A-past markers, while in Kakavandi they can mark the A argument in past transitive clauses. The Češin article describes its alignment as accusative overall, with possible remnants of tense-sensitive alignment particularly in the third person. The Harsini grammar describes ergative patterns in past transitive clauses. These statements are variety-specific and should be retained as separate analyses.

### 5. Classification and comparison principles

The literature does not offer a universally agreed genetic classification of Laki. Belelli's 2024 historical-comparative study argues that classification based only on phonological features is insufficient and evaluates nominal morphosyntax in terms of shared retention, areal convergence and contact-induced change, including comparison with Southern Kurdish, Gorani-Hawrami and Northern Lori. Accordingly:

1. A shared suffix does not by itself prove a shared recent innovation; it may be inherited, retained or contact-induced.
2. A feature shared by Harsini and Češin must not automatically be assigned to all Laki dialects.
3. A feature reported for Laki-Kermanshahi varieties should not automatically be attributed to Laki “proper”.
4. A single missing example in a limited corpus is not evidence that a construction is impossible.
5. Keep phonological, morphological, syntactic, lexical and sociolinguistic evidence distinct before drawing classification conclusions.
6. Record the source, dialect label, sample size/corpus scope, transcription and confidence for every comparative feature.

### 6. Implications for the two Laki courses

For the introductory orthography/phonology course, use a selected variety or explicitly label dialect variants before proposing grapheme correspondences. The Harsini scholarly transcription cannot be converted mechanically into a unified Avasin spelling without a separate phonological and orthographic decision process.

For the morphology/grammar course, present core structures with variety labels (e.g. Harsini, Češin, Kakavandi), followed by comparison notes. Avoid a synthetic “average Laki” paradigm that combines Harsini definite plurals, Češin clitic behavior and Kakavandi A-past marking into a form attested in no single variety.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065.
- Rasekh-Mahand, Mohammad (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” DOI: https://doi.org/10.1515/9783111168852-007. Open chapter PDF: https://uplopen.com/chapters/5960/files/5d24b8b4-9693-4c2d-96c9-e00bf9e0fbae.pdf.
- Belelli, Sara (2024), “Laki Nominal Morphology in Historical and Comparative Perspective,” *Studia Iranica* 53(1), 7–37. DOI: https://doi.org/10.2143/SI.53.1.3295459.
- Ahmadi, Sina, Zahra Azin, Sara Belelli and Antonios Anastasopoulos (2023), “Approaches to Corpus Creation for Low-Resource Language Technology: The Case of Southern Kurdish and Laki.” PDF: https://sinaahmadi.github.io/docs/articles/ahmadi2023fieldmatters.pdf.
- Mirdehghan, Mahinnaz and Simin Moradkhani (2010), “Personal Pronouns in the Kakavandi Laki Dialect of Harsin (Kermanshah, Iran),” *Iranian Studies* 43(4), 513–531. DOI: https://doi.org/10.1080/00210862.2010.495569.

### Research status

A preliminary, source-attributed comparison of Harsini and Češin nominal morphology and personal clitics is established, with a narrower Kakavandi comparison for pronominal clitics and alignment. The next step is a feature-by-feature evidence table with page/section references and a separate list of unresolved questions; no unified orthography or grammar is derived from this comparison yet.


## Research section 25 — Harsini adverbs: manner, time, place, quantity and degree

### Scope and source

Based on Belelli (2021), §3.9, pp.126–128. The author defines the adverb class broadly: it includes adjectives and nouns used adverbially, as well as many adverbial expressions. Adverbs overlap formally with prepositions; they may be simple or compound and generally function at clause or discourse level, while some modify adjectives or other adverbs. Adjective-adverbs typically express manner; some can take comparative **-tir**. Many time/place adverbs and a few manner adverbs have nominal properties: they can occur with prepositions and demonstratives, take Ezafe, or be pluralized. The class is open to borrowing, including Persian forms with **-āna/-akī** and Arabic forms with **-an**.

### 1. Manner adverbs

Most manner adverbs are adjectives used adverbially, where the quality can apply to an action or process:

- **qašaŋ** ‘properly, well’
- **xās** ‘good, fine, well, properly’
- **řās** ‘right’
- **amānatī** ‘on deposit’
- **zü** ‘quickly’
- **nāxwidāgā(h)** ‘unwittingly, accidentally’

Less frequent formations include demonstrative-based forms **ījürī/ejürī** ‘this way, like this’ and **ajürī** ‘that way, like that’, and indefinite-based **har nuʕ** ‘in every way’.

Borrowed Arabic-origin forms include **hatman** ‘surely’, **ʕamdan** ‘intentionally’, **kwil(l)an** ‘totally, completely, overall’ and **hödudan** ‘approximately, more or less’.

Reduplication can form manner adverbs with intensifying or distributive meanings: **zīzī** ‘very quickly, at full speed’, **töntön** ‘very quickly’, **yaka yak** ‘one by one’.

A further pattern uses preposition **va** or cliticized **=a** before an abstract noun, e.g. **va/=a xwiš(h)āɫī** ‘happily’.

### 2. Time adverbs

Adjectives can function as time adverbs: **zü** ‘early’, **dīr** ‘late’. Other temporal adverbs have nominal/deictic properties: **īmšöw** ‘tonight’, **īla** ‘this time, then’, **anjā** ‘then’, **iska** ‘now’.

Many forms are Arabic-origin borrowings: **alʔān**, **hālā** ‘now’; **avaɫ** ‘at first, initially’; **āxir**, **belaxara** ‘finally’; **baʕd**, **baʕdan** ‘then, afterwards’.

Other attested expressions include **pas**, **dī** ‘then’; **dögila**, **duwāra** ‘again’; **so/sob(h)** and **šöso** ‘the next day/morning, tomorrow’; **ye dafʕa** ‘suddenly’; and **har** with a repetitive or continuous reading in some contexts. The author cautions that **har** has multiple functions: indefinite adjective, intensifying discourse particle, and emphatic adverbial particle stressing repetition. These uses must be distinguished syntactically and pragmatically.

A Persian-like plural ending **-hā** can function as a temporal adverbial marker, e.g. **modat(h)ā** ‘for some/a long time’. The Harsini plural marker **-al** has a comparable function in **zim(is)sānal** ‘in wintertime’ (reported from Fattah 2000).

### 3. Place adverbs

Adjectives are occasionally used as place adverbs, but the class mainly consists of noun-adverbs. Some contain demonstratives, e.g. **īlā** ‘this way/side’, **alā** ‘that way/side’, or indefinites, e.g. **har je** ‘wherever’. Some can be preceded by prepositions. Many place adverbs also function as prepositions or enter complex predicates; these are overlapping categories, not mutually exclusive lists.

Attested forms include:

- **ařyā/ařya** ‘back’
- **ařer** ‘(to) here’; **ařetā** ‘back’
- **dīm** ‘behind’
- **era** ‘here’; **vera** ‘(to/from) here’; **wira** ‘there’
- **va/=a deyšt** ‘outside’
- **va/=a dimā** ‘back’
- **va/=a sar** ‘up(wards)’
- **va/=a nām** ‘inside’
- **va/=a nwā** ‘before, over’
- **va/=a xwor** ‘down(wards)’
- **maqrib** ‘west(wards)’

The plural suffix **-al** can derive an approximate locative adverb, e.g. **wirala** ‘thereabout’. Reduplication can also form place expressions, e.g. **va/=a düredür** ‘from afar’.

### 4. Quantity and degree adverbs

Quantity adverbs can precede adjectives and form absolute superlatives (see §3.2.1). Demonstrative-derived examples include **eqira** ‘this much’ and **aqira** ‘that much’; indefinite **har čī** means ‘however much’.

Other attested forms include **qirī** ‘a bit’, **ye zaře** ‘a bit’, and **fira** ‘much’. Arabic-origin borrowings include **lāaqaɫ** ‘at least’ and **faqat** ‘only’.

### 5. Analytical cautions and course implications

1. Do not define adverbs only as a closed class of invariant words: Harsini adverbial functions are frequently performed by adjectives, nouns and multiword expressions.
2. Separate manner, time, place and quantity/degree by semantic function, while noting that one form may belong to more than one lexical/grammatical class.
3. Teach adjective-adverbs as a syntactic use of adjectives, not automatically as a separate derivational suffix class.
4. Keep demonstrative-based, indefinite-based, reduplicated and borrowed forms distinct.
5. The form **har** is polyfunctional; do not translate it as ‘always/again’ in every occurrence.
6. Place adverbs overlap with prepositions and complex predicates; their syntactic role must be identified in context.
7. **-al** and Persian-like **-hā** have adverbial uses in some temporal/locative expressions; this does not mean they are general adverb-forming suffixes.
8. The listed forms are documented for Harsini and must not be automatically generalized to all Laki varieties.
9. All examples here retain Belelli's scholarly Latin transcription, not Avasin orthography.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, §3.9, pp.126–128. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.

### Research status

Manner, time, place, quantity and degree adverbs are documented from the Harsini grammar. Their category boundaries are permeable and several forms overlap with demonstratives, indefinites, prepositions and discourse particles. A systematic comparison with Češin and Kakavandi remains open.


## Research section 26 — Harsini adpositions: primary and secondary prepositions and circumpositions

### Scope and source

Based on Belelli (2021), §3.11, pp.131–142. The Harsini adposition system is rich and diversified. It includes primary prepositions, secondary prepositions and a small set of circumpositions. Prepositions can be simple or complex, with nouns, adjectives or adverbs combined with a primary preposition or Ezafe. Belelli notes that the presence or absence of particular prepositions shared with Laki is relevant to the geolinguistic definition of the Laki-Kermanshahi group; this is a comparative observation, not a claim that every item is exclusive to Laki.

### 1. Primary prepositions

Primary prepositions are relatively few, generally simple, and often polysemous.

**va** is the most semantically versatile item. Spatially it can mark position, source/provenience and direction; figuratively it can introduce Source/Origin, Goal, Recipient or Addressee. It can also express Manner, Means, Instrument or Material. Attested examples include **va tārīkī** ‘in the darkness’, **va harsīn** ‘from Harsin’, **xana va xana** ‘(from) smile to smile’, **va pař** ‘with a feather’, and **ye lebās-e va ču** ‘a dress made of wood’. The preposition **va** is frequently cliticized to a preceding element and realized as **=a**. It also participates in complex prepositions.

**až** means ‘from’ and introduces source/origin; in some contexts it is interchangeable with **va**. Its initial consonant may be lost in some forms/contexts.

**ařā** means ‘to, for’ and commonly marks Goal, Recipient or Benefactive.

Other primary forms in the corpus are rare or uncertain: **čü** ‘as/like’ (single occurrence); **bī** ‘without’ (context unclear); **az** as a variant of **až** (single occurrence); **bi** ‘to/by’, probably influenced by Persian; **bā** ‘with’, probably Persian; **dar** ‘in’, probably Persian and attested only once. Their low frequency or uncertain status means they should not be presented as equally established productive Harsini prepositions.

Some prepositions show nasal insertion before a bound pronoun, e.g. **va-n=ī**; the exact conditioning and paradigm require careful treatment rather than a blanket rule.

### 2. Secondary prepositions

Secondary prepositions are complex expressions, often formed with **va/=a** plus a noun or other lexical element. Attested examples include:

- **va/=a pišt** ‘behind’
- **va/=a sar** ‘on, over, for, to’
- **va/=a šān** ‘next to’
- **va/=a šun** ‘after, in search of’
- **va/=a tah** ‘under’
- **va/=a tu** ‘in, inside, into’
- **va/=a var** ‘in front of, before’
- **va/=a žīr** ‘under’
- **ařā xātir** ‘because of’
- **vagard, agard, ard** ‘with’
- **varin, arin** (complex directional/relational forms; exact gloss depends on context)
- **vere** ‘towards, to’
- **jür**, **mes(ɫ)e** ‘like, as’

Some forms are limited, possibly occasional Persian loans, or only attested in restricted combinations. For instance, **vere** is reported only with **lā** in a complex expression meaning ‘to the presence of’ or with the interrogatives **ku/kura** in the available material. **jür** and **mes(ɫ)e** are also treated as likely occasional Persian loans. Therefore, distinguish frequent, corpus-attested constructions from rare or uncertain forms.

### 3. Circumpositions

Circumpositions consist of a preposition (simple or complex) as the first element and a clitic particle attached to the end of the modified nominal. The preposition carries most of the semantic content; the postposed element can emphasize movement/location or contribute a figurative meaning. Attested patterns include:

- **va/=a … =(a)rā**
- **va/=a … =(i)rā**
- **va/=a mil … =arā**
- **va/=a … =ā**
- a possible **va/=a … =ava** variant in two examples, where **=ava** may reflect a Southern Kurdish postposition rather than the ordinary Harsini **=ā**.

Examples include **āw=irā** ‘into the water’, **mašad=irā** ‘to Mashhad’, and **šöso=rā … alʔān** ‘from morning until now’. In some examples the postposed particle occurs alone, but its function is unclear; do not treat such isolated cases as proof that the particle is freely usable as an independent adposition.

Belelli suggests that **=(i)rā**, **=(a)rā** and **=ā** may be related to verbal particles discussed in §3.13.2.2, but explicitly notes that the relationship is opaque. This is a research question, not a settled derivational account.

### 4. The ambiguity of =a

The surface form **=a** can represent the cliticized preposition **va**, but it is also homophonous with other Harsini particles (including demonstrative, indicative and compound-related elements) and with the definite/vocative suffix in relevant forms. The correct analysis must use syntax, stress, host type and discourse context. A course must not label every written **=a** as a preposition or every **-a** as a definite suffix.

### 5. Analytical cautions and course implications

1. Teach **va**, **až** and **ařā** as the core primary prepositions, but preserve their multiple semantic roles.
2. Do not assign a single English/Sorani equivalent to polysemous **va**; identify its relation in each example (source, goal, location, instrument, material, etc.).
3. Keep primary prepositions, secondary prepositions and circumpositions as separate structural categories.
4. Label rare, unclear or likely borrowed forms as marginal; do not make them central productive paradigms.
5. Treat nasal insertion before bound pronouns as an observed pattern requiring more evidence, not an unrestricted sound rule.
6. The postposed circumposition clitics are not independent postpositions in the ordinary examples; they attach to the right edge of the nominal constituent.
7. Do not claim a settled relationship between circumposition clitics and verbal particles: the source itself leaves this opaque.
8. Disambiguate **=a** by syntax and context; its homophony is not evidence that the grammatical functions are identical.
9. These descriptions concern Harsini. Comparative claims about all Laki varieties require independent dialect evidence.
10. Examples retain the scholarly transcription of the source and are not Avasin orthographic forms.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, §3.11, pp.131–142. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- Belelli, Sara (2022), “Laki Verbal Particles,” *Studi di Linguistica e Filologia Iranica / Studies in Iranian Linguistics and Philology*, pp.43–66. The study notes formal and functional parallels between Laki postpositions used in circumpositions and verbal particles, while treating the exact relationship as unresolved. PDF: https://dspace.unitus.it/server/api/core/bitstreams/e8569806-bf1c-46d6-b685-503ee26f1bd5/content.

### Research status

The Harsini primary/secondary/circumpositional system is documented from the grammar. Core items, marginal forms, clitic placement and unresolved links with verbal particles are now distinguished. A full cross-dialect comparison of adpositions remains pending.


## 33. Harsini lexicon: dialect evidence, lexical variation and loanword caution

### 1. Scope and source structure

Belelli (2021), Chapter 7, is explicitly devoted to the Harsini lexicon: §7.1 “Some remarks on the lexicon of Harsini” begins on p.375; §7.2 introduces the glossary from p.379; lexical forms begin on p.383; a list of bound morphemes begins on p.459; and an English–Harsini index begins on p.467. The book is a documentation of the Harsin variety, not a comprehensive dictionary of every Laki dialect.

The study's fieldwork and corpus design matter for interpreting lexical evidence: the author describes data collection in Harsin during field trips in 2014, and the companion Bamberg dataset contains seven recorded Harsini texts with audio and transcription PDFs. A word in the glossary, a word heard in one text, and a form elicited directly are not identical kinds of evidence; they should be labelled separately whenever the source permits.

### 2. Lexicon as a dialectological signal

Belelli notes that Laki-Kermānshāhi varieties share additional commonalities with neighbouring Laki dialects in morphology and lexicon, compared with more geographically distant Southern Kurdish varieties. Within the Laki-Kermānshāhi continuum, typical Laki traits decrease moving northwards and westwards from Harsin and Chehr, while similarities with neighbouring Southern Kurdish varieties increase. Harsin is described as having the greatest number of commonalities with Laki “proper”, including additional lexical items; Sahne is described as aligning more often with common Southern Kurdish features.

This is evidence for a gradient dialect continuum, not a binary classification rule. The author also warns that Harsin contains more than one linguistic variety: Harsini and Kākāvandi Laki are both spoken in the city and should not be conflated. Therefore, a lexical item recorded in Harsin must not automatically be assigned to all residents or to all Laki.

### 3. Illustrative lexical comparisons

The book provides examples in which Harsini lexical forms align with Laki forms or differ from common Southern Kurdish forms. These are comparative illustrations, not a complete list of lexical correspondences:

- ‘you (plural)’: Harsini **homa**, Laki **homa**, compared with a common Southern Kurdish form **īwa**.
- ‘groom’: Harsini **zāmā**, with Laki forms including **zāmā** (and a Gawraju form **zāwā**), while several Southern Kurdish varieties have **zāwā**; the source also notes regional and Persian-influenced variants.
- ‘eye’: Harsini **čam**, Laki **čam**, compared with common Southern Kurdish **čaw/čow**, though Ilām has **č(y)am**.
- ‘donkey’: Harsini **xar**, Laki **xar**, and several Southern Kurdish varieties **xar**, while Gorani has **har**.

These examples show why a single lexical form cannot by itself establish the historical classification of a variety. Some correspondences are shared across multiple branches, and some vary regionally.

### 4. Loanwords and phonological integration

The phonology chapter notes that some marginal consonants occur predominantly in loanwords, and that Arabic- and Persian-origin words can retain features that are reduced or absent in more integrated forms. For example, the source discusses simplification of consonant gemination in integrated loans, including **avaɫ** ‘first’ (Persian *avval*), **mama(d)** ‘Mohammad’ (Persian *mohammad*), **šalāq** ‘whip’ (Persian *šallāq*) and **kala** ‘head, skull’ (Persian *kalle*). It also notes that the transcription of certain Arabic-origin forms may preserve historical spelling cues that do not always correspond to a pronounced segment.

For lexicographic work, this means:
1. Do not infer the immediate donor language solely from a word's ultimate etymology.
2. Distinguish borrowed vocabulary from inherited cognates only when the cited evidence supports that distinction.
3. Record phonetic integration and variation rather than assuming a loanword has one invariant pronunciation.
4. Keep the author's Latin transcription as source notation; do not convert it into Avasin orthography without a separately established mapping.

### 5. Methodological rules for the Laki course archive

- Label each lexical item by documented variety (e.g. Harsini, Kākāvandi, Češin) and by source.
- Record page number, text number or corpus token where available.
- Separate corpus-attested forms from elicited forms and forms cited from earlier literature.
- Mark uncertain etymologies and possible Persian/Arabic/Turkic contact influence as hypotheses, not facts.
- Do not use the Harsini glossary as a universal Laki wordlist.
- Do not treat a form's presence in Harsin as proof that it belongs specifically to Harsini: the source highlights coexisting Harsini and Kākāvandi communities.
- Build a comparative lexicon only when the same meaning and variety are independently documented in each source.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, Bamberg Studies in Kurdish Linguistics 2, especially §§1.4–1.5, §2.1.3, §2.1.4 and Chapter 7, pp.375–467. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full text: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- Belelli, Sara (2021), *The Laki variety of Harsin: Corpus and sound files*, Bamberg, DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69. Dataset record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69.

### Research status

This section adds a source-grounded framework for reading Harsini lexical evidence and for recording dialect labels, corpus provenance and loanword uncertainty. It does not yet provide a complete comparative glossary, nor does it establish a complete inventory of loanword strata for Laki. Those require direct examination of Chapter 7's glossary and additional independent dialect dictionaries and corpora.


## 34. Harsini adjective comparison: comparative formation and standards

### 1. Comparative suffixes

Belelli (2021), §3.2.1, p.91, describes the Harsini comparative as formed by adding the stressed suffix **-tir** to an adjective. The study also confirms Fattah's (2000:271–343) report of an allomorph **-tirik** in the Harsin region, with evidence from the DoBeS corpus. The existence of both forms should be recorded, but the evidence cited here does not justify treating them as freely interchangeable in every phonological or grammatical environment.

### 2. Degree modifiers

A comparative adjective may be preceded by an adverbial degree qualifier, including:
- **fira** ‘very’;
- **xeylī** ‘very’;
- **kamī** ‘a little’.

The corpus example **kam-ī qöl-tirik=a** is translated by Belelli as ‘a bit coarser’. The example is especially useful because it shows a degree modifier preceding the comparative form.

### 3. Marking the standard of comparison

The standard of comparison is commonly introduced by the prepositions **va** or **až**, both of which can express ‘from’. The standard may occur before or after the comparative adjective. If no explicit standard is present, the comparative form can receive an intensive or attenuating interpretation rather than a fully explicit comparison between two entities.

Belelli's example **wiž=ī badmaza-tir nīya** is translated ‘(The water) itself does not taste that bad’ (literally, ‘is not worse-tasting’). This illustrates that comparative morphology does not always require an overt second term.

### 4. Dialectological significance and cautions

The cited corpus passage includes a speaker's comment comparing the accent of Laki from Lorestān with Harsini. It reports a perception that the Lorestān accent sounds somewhat coarser, while also showing that the speaker distinguishes their own variety from that variety. This is metalinguistic evidence from a particular interaction, not an objective phonetic measurement and not a universal judgement about either variety.

Course implications:
1. Present **-tir** as the documented Harsini comparative suffix.
2. Record **-tirik** as a regionally reported form confirmed by corpus evidence, while leaving its precise distribution open.
3. Teach **va/až** as common introducers of the comparison standard, without assuming that every occurrence has only this function.
4. Distinguish overt comparison from intensive or attenuating uses where the standard is omitted.
5. Do not transfer the Harsini pattern to every Laki variety without independent evidence.
6. Retain the source's Latin transcription; examples are not Avasin orthographic spellings.

### Source

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.2.1 “Degrees of comparison”, p.91; DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full text: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- Fattah (2000:271–343), as cited and discussed by Belelli for the regional **-tirik** form.

### Research status

This section documents Harsini comparative formation, degree modification and common marking of the comparison standard. It does not establish a full comparative paradigm across Laki dialects; further dialect-specific sources are needed.


## 35. Harsini superlative, equality comparison and intensive degree

### 1. Superlative suffix -tirīn

Belelli (2021), §3.2.1, pp.91–93, states that the Harsini superlative is formed with the stressed suffix **-tirīn**, segmentable as comparative **-tir** plus **-īn**. Examples given by the author include **nizīktirīn** ‘closest’ and **dürtirīn** ‘furthest’. The superlative adjective precedes its nominal head, with no ezāfe particle between adjective and noun.

The source emphasizes that superlative examples in the available materials are scarce. The only corpus occurrence reported there is **be(h)tarīn řī** ‘the best way’. This is irregular: it is suppletive (there is no corresponding basic adjective in the paradigm as presented) and uses the variant suffix **-tarīn**, compared by the author with Persian **-tarin**. It must not be presented as a fully productive regular exceptionless pattern.

### 2. Alternative comparative and superlative bases

Some adjectives have alternative forms built on inherited comparative bases that do not occur independently in contemporary Harsini:
- ‘good, fine, well’: **xu/xās**; comparative **xutir/xāstir** and superlative **xutirīn/xāstirīn**; alternative forms **be(h)tir** ‘better’ and **be(h)tirīn** ‘best’, based on an inherited element **beh**.
- ‘much, many, a lot’: **zīyād/fira**; comparative **zīyātir/firatir**; alternative **bīštir** ‘more, further’, based on inherited **bīš**.

These are lexicalized alternatives, not evidence that every adjective has an unattested independent base or can form the same pattern.

### 3. Absolute superlative and reduplication

An absolute superlative or very high degree can be expressed with the basic adjective preceded by degree adverbs such as **fira** ‘very’ and **xeylī** ‘very’. In the corpus example **xeylī tamis=a xeylī xu=a sar=it**, the repeated degree adverb intensifies the predicates; the source translation is ‘Your head is very clean; it is very good’.

Reduplication can also convey an intensive or superlative-like meaning. Belelli cites **zīzī** ‘very quickly, at full speed’ and **düredür** ‘afar, far away’. These examples should be taught as lexicalized/intensive reduplicative formations, not as a universal rule that any adjective can be reduplicated to form a superlative.

### 4. Equality comparison

For comparison of equality, the adjective remains in its basic form. The standard is introduced by **jür** (or possibly **čü**) ‘like, as’. Examples include:
- **pyā-ke=yš jür mi sāde=a** — ‘The man, well, is simple like me’.
- **ye nafar jür mi dānā** — ‘A person as wise as me’.

The source marks the analysis of **čü** as possible rather than certain; therefore, **jür** is the secure teaching example, while **čü** should remain a qualified note.

### 5. Course implications and correction

This section completes the Harsini comparison system that was only partly described in the preceding section:
1. Comparative: stressed **-tir**; regionally reported **-tirik** is confirmed in the DoBeS corpus.
2. Superlative: stressed **-tirīn**, with limited direct corpus evidence and some lexical irregularity.
3. Equality: basic adjective + standard introduced by **jür** (possibly **čü**).
4. Absolute high degree: **fira/xeylī** + basic adjective.
5. Intensive meaning may also be expressed by lexicalized reduplication.
6. The earlier section's statement that -tirīn would be a topic for future work is now superseded by this source-checked section; superlative formation is documented, though corpus attestations remain scarce.
7. Do not generalize these Harsini patterns to all Laki varieties without separate evidence. All forms here preserve Belelli's Latin scholarly transcription and are not Avasin orthography.

### Source

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.2.1 “Degrees of comparison”, pp.91–93. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.

### Research status

The Harsini comparative, superlative, equality and absolute/intensive comparison patterns are now documented from the primary grammar. Superlative evidence is explicitly limited; a comparative paradigm for Češin and Kākāvandi remains pending independent source verification.


## 36. Harsini stress assignment in suffixation: comparative -tir, superlative -tirīn and nominal -tir

### 1. Stress is morphologically conditioned

Belelli (2021), §2.6, p.69, explains that Harsini lexical stress is largely predictable, but suffixation changes the stress pattern. Several suffixes attract primary stress, including the definite suffix **-a/-ka**, plural **-al**, comparative and superlative **-tir/-tirīn**, and ordinal **-im/-om**. By contrast, the indefinite suffix **-e/-ī(k)** and a range of clitics and particles are unstressed.

The source gives the comparative example **bàdmaza-tír** ‘more disgusting’ and contrasts it with other suffixal forms. When more than one morpheme capable of carrying stress occurs in one phonological word, stress falls on the last available host. Examples include **köwš-il-á** ‘the shoes’ and **maxār-àl-ī-tír** ‘some other caverns’. This is important: stress is not assigned simply to the lexical root, and a course must not mark every suffix as unstressed.

### 2. The vowel /ī/ before -tir is a separate analytical issue

Belelli (2021), §3.6.1, p.120, discusses an /ī/ (or /y/ after /ā/ and /a/) that is often, but not invariably, inserted between the element being determined and **-tir**. Earlier analyses had treated this vowel as ezāfe or as an indefinite marker. Belelli argues that the indefinite-marker analysis fits Harsini better: ezāfe is rarely realized in this variety and, when present, does not have the vowel quality /ī/. The source also points to the interchangeable positions of **-tir** and **-ī** in **yaktirī/yakītir** ‘another one, someone else’ as relevant evidence.

This is a qualified analysis, not a fully settled account of every occurrence. The vowel should be recorded as an observed segment with the author's preferred analysis, not silently deleted or automatically labelled ezāfe.

### 3. Homophonous -tir has two related functions

The form **-tir** is used not only to form comparative adjectives, but also as a nominal/phrasal affix meaning ‘other, another, else’. Examples include:
- **dit-tir** ‘another daughter’;
- **maxār-al-ī-tir** ‘some other caverns’;
- **dö āyl-tirik** ‘two other children’.

Belelli suggests a semantic connection: ‘more X’ may extend to ‘another X’. The nominal element attaches prosodically to the noun or phrase it determines and is treated tentatively as a stressed phrasal affix. The author notes that earlier literature analyses the form differently, so this is not a universally agreed morphological classification.

### 4. Dialect-specific teaching implications

1. Teach stress as morphologically conditioned; explicitly contrast stressed suffixes and unstressed clitics/suffixes.
2. Show that the last eligible stress-bearing morpheme can attract primary stress when multiple such morphemes occur.
3. Distinguish adjectival comparative **-tir** from nominal ‘other/another’ **-tir**, even though they are formally homophonous and may be historically/semantically related.
4. Record the intervening /ī/ or /y/ before nominal **-tir** with its distribution and the source's preferred indefinite-marker analysis; do not identify it as ezāfe by default.
5. Keep **-tirik** as a regionally documented variant, but do not assume it is freely interchangeable with **-tir** in all environments.
6. All examples preserve the scholarly Latin transcription and are Harsini-specific, not Avasin orthography or a pan-Laki rule.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §2.6 “Stress patterns”, p.69; §3.2.1 “Degrees of comparison”, pp.91–93; §3.6.1 “Other indefinites”, pp.119–120. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- Harsini corpus and sound files: Belelli (2021), DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69.

### Research status

This section integrates stress assignment with the two functions of **-tir** and the intervening /ī/ discussed in the grammar. The phonological and morphological status of every individual token still requires corpus-level checking; no claim is made that the same stress or suffix distribution applies across all Laki varieties.


## 37. Harsini verbal stem architecture: present and past stems

### 1. Two principal stems

Belelli (2021), §3.13, p.144, describes the Harsini verbal system as organized around a binary opposition between a **Present stem (PRS)** and a **Past stem (PST)**. Tense, mood and aspect constructions are built on these two stems, with additional contributions from modal prefixes, negative prefixes and personal endings.

The Present stem is the base for:
- Present Indicative;
- Present Subjunctive;
- Imperative and Prohibitive.

The Past stem is the base for:
- Preterite (Simple Past);
- Imperfect;
- Past Subjunctive;
- Present Perfect and Pluperfect, when combined with the relevant copula;
- Infinitive and Past Participle, as non-finite formations.

The study conventionally uses the Past stem as the main dictionary citation form, even though dictionaries often list verbs by their Infinitive.

### 2. Predictability is asymmetric

The Past stem can generally be inferred from the Infinitive (§3.13.9.1), but the Present stem is not easily predictable from either the Past stem or the Infinitive, and vice versa. Consequently, a learner's dictionary or course glossary should record both stems rather than expecting the learner to derive one reliably from the other.

The source also warns that only a limited number of Past stems are directly attested in the available corpus. Some unattested stems have been reconstructed from comparable verbs or secondary literature and are explicitly marked with an asterisk. Such reconstructed forms must remain labelled provisional; they must not be presented as corpus-attested facts.

### 3. Prefix-triggered morphophonology

When modal or negative prefixes attach to stems beginning with certain consonants, the stem onset may change:
- initial /b/ or /d/ can undergo lenition, followed by coalescence between the prefix vowel and the resulting glide;
- initial /v/ generally becomes the glide /w/;
- initial /h/ is normally deleted after modal and negative prefixes, with secondary vowel coalescence.

The grammar notes that these alternations can obscure the underlying stem. The reconstructed intermediate stages in the source are analytical representations, not necessarily forms audible as such in ordinary speech. Past stems can undergo analogous prefix-triggered processes, although unprefixed forms often make comparison easier.

### 4. Implications for a Laki learning resource

1. Store Present and Past stems as separate lexical fields.
2. Keep the Infinitive as a related form, not as a substitute for the two stems.
3. Mark reconstructed or unattested forms explicitly; do not silently normalize an asterisked reconstruction into a verified paradigm.
4. Teach prefix-triggered lenition, glide formation and /h/ deletion as morphophonological processes, with the original stem shown beside its prefixed surface form.
5. Keep this description labelled Harsini until corresponding evidence is independently documented for Češin, Kākāvandi and other Laki varieties.
6. Retain the source's Latin scholarly transcription; no Avasin orthographic conversion is implied.

### Source

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.13 and §3.13.1, pp.144–149; especially §3.13.1.1 on predictable stems. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- Belelli, Sara (2021), *The Laki variety of Harsin: Corpus and sound files*, DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69. The dataset contains seven Harsini texts with recordings and transcription PDFs.

### Research status

This section establishes the architecture of the Harsini verbal system and the methodological need to document both stems. It does not reproduce the full verb-by-verb stem inventory; that requires a separate extraction and checking of §3.13.1 tables and the Chapter 7 glossary.


## 38. Harsini predictable verb-stem correspondences: empirical classes

### 1. Past stem ending in /ī/ or /y/

When the Past stem ends in /ī/ or /y/, the Present stem is normally formed by removing that final segment:
- **namī- → nam-** ‘grab, catch’;
- **xiřī- → xiř-** ‘buy’;
- **řasī- → řas-** ‘arrive, reach’;
- **pazī- → paz-** ‘cook’ (the Past stem is reconstructed and marked provisional in the source).

The grammar also documents verbs with less straightforward onset alternations, including **dözī- → *döz-** ‘steal’ and **biřī- → *biř-** ‘cut’; the asterisk and parenthesized material in the source mark reconstructed underlying stages, not ordinary directly attested forms.

### 2. Past stem ending in -yā-

When the Past stem ends in **-yā-**, the Present stem normally corresponds to the form without that vocalic sequence. A weak /i/ in the Present stem is normally deleted when unstressed:
- **kīšyā- → kīš-** ‘drag, draw’;
- **turyā- → tur-** ‘get angry’ (Past stem reconstructed);
- **nyā- → n-** ‘put, place’;
- **šikyā- → š(i)k-** ‘break’ (reconstructed Past stem; the corpus Present form is **maškī**).

The source explicitly excludes the morphological passive patterns of §3.13.1.4 from this generalization.

### 3. Past stem ending in /d/ or /t/

When the Past stem ends in /d/ or /t/, the Present stem normally omits that final consonant:
- **mird- → mir-** ‘die’;
- **girt-/gird- → gir-** ‘take, get’;
- **kwišt- → kwiš-** ‘kill’;
- **nīšt- → nīš-** ‘sit’;
- **xaft- → xaf-** ‘sleep’.

Some forms, such as **bird- → *bir-** ‘take’, include reconstructed stages or prefix-related alternations and must be read with the source's notation.

### 4. Past stem ending in -is(t)- or -s(t)-

When the Past stem ends in **-is(t)-** or **-s(t)-**, the Present stem normally corresponds to the form without this sequence. The /t/ in the Past stem is generally not pronounced, though careful speech may retain it:
- **zānis(t)- → zān-** ‘know’;
- **xās(t)- → xā-** ‘want’ (the Harsini Past form is reported as a single primary-data occurrence and is therefore limited evidence);
- **tünis(t)- → tün-** ‘be able, can’ (reconstructed);
- **bas(t)- → bas-** ‘tie’ (reconstructed).

### 5. Irregular and unpredictable pairs

Belelli separates these regular correspondences from unpredictable stem pairs involving vowel alternation, contraction and suppletion (§3.13.1.2). Therefore, the four patterns above are empirical tendencies for Harsini, not an algorithm that derives every Present stem. The grammar also notes verbs with high variability in neighbouring Southern Kurdish dialects and limited Harsini corpus attestations; for some of these, Past and Present stems coincide, but the evidence and forms are discussed individually.

### 6. Prefixal sound changes are a separate layer

The correspondences above describe the relation between unprefixed Past and Present stems. When modal or negative prefixes attach, initial /b/ and /d/ may undergo lenition and coalescence, /v/ may become /w/, and /h/ may delete. These prefix-conditioned surface changes must not be mistaken for the basic Past–Present stem correspondence.

### 7. Lexicographic and teaching protocol

For every verb entry:
1. Record the infinitive, Past stem and Present stem separately.
2. Assign a stem class only when the correspondence is supported by the source.
3. Preserve asterisked reconstructions as provisional and visually distinct from attested forms.
4. Record the citation/example number and dialect label.
5. Keep unpredictable or suppletive pairs in a separate class rather than forcing them into a regular rule.
6. Treat all forms here as Harsini source transcription, not as Avasin spelling or a pan-Laki paradigm.

### Source

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.13.1–§3.13.1.2, pp.145–150. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- Harsini corpus and sound files: Belelli (2021), DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69.

### Research status

This section records the empirical predictable stem classes and their limitations. It does not yet provide a complete verb inventory; irregular pairs, causatives, passives and individual corpus attestations require separate extraction from the following subsections and lexical appendix.


## 39. Harsini unpredictable verbal stems: vowel alternation, contraction and suppletion

### 1. Why these verbs require lexical listing

Belelli (2021) §3.13.1.2, pp.149–150, identifies several Harsini Present–Past stem pairs that cannot be derived by the regular correspondences in §3.13.1.1. The source groups them under vowel variation, contraction of the Past stem and suppletion. Many frequent basic verbs belong here, including ‘be’, ‘see’, ‘give’, ‘have’, ‘leave’, ‘hurt’, ‘want’ and ‘request/propose marriage’.

The forms below preserve the source's scholarly transcription and its distinction between attested forms and reconstructed forms. An asterisk means that a form or intermediate stage is unattested or reconstructed; it must not be presented as an ordinary attested citation form.

### 2. Strongly suppletive or substantially different pairs

| Past stem (PST) | Present stem (PRS) | Meaning | Evidence note |
|---|---|---|---|
| bi- (> wɨ-) | bu- (> *ʔwu-) | be, become | Present example mow [1:1]; underlying stages reconstructed |
| dī- | *bīn- (> *wīn-) | see | Present example mōūnī [1:88]; Present stem reconstructed |
| dā- (> yā-) | de- (> *ye-) | give | Present example me [2:93]; intermediate stages reconstructed |
| dāšt (> *yāšt-) | dir- (> *y(i)r-) | have | Present example nerī [1:50]; stages reconstructed |
| *(h)īšt- | īl- (> yl-) | leave, let | Present example meylīm [1:108]; Past stem reconstructed |
| *dažī-, dažyā- (?) | īž- (> yž-) | hurt | Present example meyžī [7:81]; Past forms uncertain/reconstructed |

These examples show why the two stems must be stored independently in a Harsini lexical database. In particular, a Present stem may begin with a different consonant from its Past counterpart, and prefix-triggered phonological changes may further obscure the underlying form.

### 3. ‘Want’ and the risk of false equivalence

The source gives a particularly cautious analysis for ‘want’:
- Present stem: eyt- / e-.
- A Past stem xāš(t)- is attested only once in the primary Harsini data, and its relationship to the Present stem is described as doubtful.
- xwāšt- is attested with a different lexical meaning: ‘request/claim as wife; propose marriage; marry (said of men)’.
- Fattah (2000:363) attributes twāšt- to the Present stem et- in Harsini, while Lazard (1992b:223–224) attributes hēšt- to ey- ‘want’ in the Laki of Aleshtar.

These are not interchangeable forms for a single verified Harsini paradigm. The evidence is dialect-specific and partly conflicting; a learning resource must keep the Harsini attestation, the secondary-source proposals and the Aleshtar comparison separate.

### 4. Lexical consequences

1. Do not generate the Past stem of these verbs mechanically from the Present stem, or the Present stem from the Past stem.
2. Record both stems as independent lexical facts and attach a source note to each.
3. Distinguish the attested inflected example from a reconstructed stem listed in the table.
4. Keep homonymous or historically related forms with different meanings in separate lexical entries unless the source demonstrates a shared paradigm.
5. Do not treat the Aleshtar and other Southern Kurdish comparisons as Harsini forms.
6. Do not convert the scholarly Latin forms into Avasin orthography without a separately validated correspondence table.

### 5. Relation to causative and complex verbs

Belelli notes that verbs with unpredictable stems generally lack a corresponding causative counterpart. This is not an absolute ban on causativization across Laki: valency-changing patterns are partly lexical, and complex verbs can express valency differences through the choice of light verb. Thus, causative formation must be checked verb by verb rather than applied as an automatic rule.

### Source

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.13.1.2, pp.149–150; compare §3.13.1.1, pp.145–149, and §3.13.2.1 on complex verbs. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- Belelli, Sara (2021), *The Laki variety of Harsin: Corpus and sound files*, DOI: https://doi.org/10.48564/unibafd-53x0k-zxv69; seven Harsini texts with audio and transcription PDFs.

### Research status

This is a focused extraction of the principal unpredictable stem pairs in the grammar. The next verification task is to cross-check each listed form against the text examples and lexical appendix, and then separately audit passive and causative stem formation. The evidence remains Harsini-specific.


## 40. Harsini passive morphology: the prefixal passive pattern

### 1. Scope and analytical distinction

Belelli (2021), §3.13.1.4, treats passive formation as a distinct morphological pattern in the Harsini verbal system. It should not be confused with the ordinary Present–Past stem correspondences in §§3.13.1.1–3.13.1.2, nor with the causative and complex-verb patterns. The passive formation is prefixal and has its own stem alternations; therefore, the general rule that predicts a Present stem by removing a segment from a Past stem does not automatically apply to passive forms.

### 2. A prefixal passive formation

The grammar describes a passive pattern built with a prefix attached to the verbal stem. The resulting form is subject to morphophonological changes at the stem boundary. In particular, the source treats passive formations separately from the general /-yā-/ Past-stem class, explicitly warning that the latter generalization does not include the passive forms.

For reliable lexical documentation, the passive must therefore be represented as a related but distinct paradigm member, not as an unmarked Present stem and not as an automatic productive rule inferred from every transitive verb.

### 3. Evidence and limits

The passive discussion is based on a limited set of Harsini verbal forms in the grammar. The available description does not warrant claiming that every transitive verb has a regular passive, or that the same passive morphology is established for all Laki varieties. The existence of a passive formation in Harsini is supported; its productivity and distribution across the full lexicon require verb-by-verb evidence.

### 4. Lexical and pedagogical protocol

1. Record a passive form only where the source provides it or where a text example confirms it.
2. Keep the passive form distinct from the ordinary Present and Past stems.
3. Preserve source notation for reconstructed or uncertain forms.
4. Do not infer a passive paradigm for every transitive verb.
5. Do not generalize this Harsini pattern to Češin, Kākāvandi, Kuhdasht or Laki as a whole without independent evidence.
6. In a learner-facing lesson, introduce the concept only after presenting the ordinary two-stem system and clearly label the passive as a separate morphological construction.

### Source

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.13.1.4, “Passive verbs”; compare §3.13.1.1, pp.145–149, for the explicit exclusion of passive forms from the regular Past-stem /-yā-/ correspondence. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.

### Research status

This section records the source's analytical separation of passive morphology from regular stem alternations. It deliberately does not supply a full passive paradigm or claim broad productivity where the present evidence does not justify it. A subsequent extraction should list each passive example individually, with its source page, base verb, stem form and attestation status.


## 41. Harsini causative/transitivizing morphology and passive formation: verified paradigms

### 1. Simple-verb causatives: a secondary conjugation

Belelli (2021) §3.13.1.3, p.150, describes a secondary conjugation for simple-verb causatives. The causative Present stem is formed from the original Present stem by adding the formative **-in-**; the corresponding Past stem ends in **-ān-**. The resulting verbs conjugate regularly and are transitive.

The source's illustrative pair is:
- Non-causative: PST ***girdī-**, PRS **gird-**, ‘go round, search’.
- Causative/transitivized: PST ***girdān-**, PRS **girdin-**, example **magirdine** [1:17], ‘bring around, turn’.

The asterisks on the Past stems are retained from the source: these forms are reconstructed rather than directly attested in the cited primary data. The Present example forms are corpus-attested.

### 2. Semantic caution: not every -in- form is strictly factitive

Belelli explicitly cautions that not every verb with this so-called causative formation has a properly factitive meaning (‘make someone do/be X’). Many are simply transitive counterparts of intransitive verbs whose meaning is inherently passive or reflexive. The author therefore argues that **-n- is primarily a transitivizing formative**, even though the traditional label ‘causative’ is retained.

This distinction is important for teaching: the morphology marks a valency change, but the exact semantic relation between the base and derived verb must be checked lexically.

### 3. Productivity is constrained

Not all verbs participate in this derivation. Valency-changing strategies operate between morphology and lexicon. In complex verbs, a change in valency can instead be conveyed by selecting a different light verb. The source does not license a rule that mechanically derives an -in- causative for every intransitive verb.

### 4. Passive of simple transitive verbs

The passive forms are scantily attested in the Harsini corpus, but Belelli identifies a secondary conjugation:
- Passive Present stem: active Present stem + **-ir-**.
- Corresponding passive Past stem: ends in **-yā-**.
- Passive verbs otherwise conjugate regularly.

The documented example is:
- Active ‘cut’: PST **biřī-**, PRS ***biř-**; corpus example **möwřī** [1:102].
- Passive ‘be cut’: PST **biřyā-**, PRS ***biřir-**; corpus example **böwřire** [1:90].

The source explains that the underlying forms in parentheses/with asterisks reflect phonological processes (including onset changes) and reconstruction. The passive Present formant **-ir-** is specifically characteristic of the Laki-Kermanshahi dialect group; Fattah reports **-ya-** in many other Southern Kurdish varieties. Do not treat these as interchangeable pan-Laki variants.

### 5. A proposed exceptional passive Past stem in -iryā-

Fattah (2000:491ff.) proposes that a small number of basic verbs may include the passive formant **-ir-** in the Past stem as well, producing a Past stem in **-iryā-**. Belelli cannot confirm this generalization with additional primary data. One Harsini occurrence may fit the proposal:
- Active ‘put, place’: PST **nyā-**, PRS **n-**, example **mane** [1:93].
- Possible passive ‘be put, appear’: PST ***niryā-**, PRS **nir-**, example **manire** [4:30].

This should be recorded as a tentative analysis, not a fully established productive rule.

Fattah also reports occasional extension of passive Past **-iryā-** to verbs that otherwise have passive Past stems in **-yā-** in Laki-Kermanshahi and some Southern Kurdish varieties. Belelli states that the observation cannot be validated from the primary Harsini data.

### 6. Passive of complex verbs is lexical, not morphological

For complex verbs, the passive counterpart is not formed by mechanically attaching the simple-verb passive morphology. Instead, the language can select an appropriate light verb to express the passive or intransitive counterpart. This is a lexical strategy and must be documented as part of each complex verb's lexical entry.

### 7. Recommended lexical database fields

For each simple verb, record:
1. Active Past stem.
2. Active Present stem.
3. Derived -in- Present stem, if attested.
4. Corresponding -ān- Past stem, marking reconstructions.
5. Passive Present stem in -ir-, if attested.
6. Passive Past stem in -yā-, if attested.
7. Corpus citation, page, text number and example number.
8. Semantic note: strictly causative, transitivizing, passive, reflexive-like or uncertain.
9. Dialect label and evidence status.

For complex verbs, record the nominal/preverb/particle component and the selected light verb, including any attested intransitive or passive counterpart.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.13.1.3 “Causatives” and §3.13.1.4 “Passives”, pp.150–152; §3.13.2.1 “Verbs with nominal components”, p.153 onward. DOI: https://doi.org/10.20378/irb-51703. Official repository record: https://unora.unior.it/handle/11574/204065. Full PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- Fattah (2000), pp.491–502, as discussed and critically evaluated by Belelli (2021). The cited extensions are secondary-source claims and are not all independently confirmed by the Harsini primary corpus.

### Research status

This section records the specific Harsini causative/transitivizing and passive patterns, including the limits of corpus evidence. The -in-/-ān- derivation is not an unrestricted factitive rule; passive -ir-/-yā- is sparsely attested; the exceptional -iryā- Past pattern remains tentative. These facts must remain dialect-tagged and must not be presented as a unified paradigm for all Laki.


## 42. Harsini complex verbs with nominal components: light-verb inventory and valency

### 1. Structure of the complex verb

Belelli (2021) §3.13.2.1, pp.153–154, distinguishes complex verbs formed from a nominal or otherwise non-verbal component plus a simple light verb. The first component can be:
- a noun, including an action noun, an abstract noun for a state or quality, or a concrete instrument noun;
- an adjective;
- an adverb;
- a prepositional phrase.

The non-verbal component carries most of the lexical meaning. The light verb contributes the verbal character and grammatical inflection, while often losing much of its independent lexical meaning. This is a highly productive lexical-formation strategy in Harsini; many components are borrowed from Arabic or Persian.

### 2. Main light verbs and their functions

| Past stem / Present stem | Basic meaning | Typical complex-verb function and source examples |
|---|---|---|
| kird- / ka- | do, make | kār ‘work’; daŋ ‘call’; šü ‘marry’; eʕlām ‘announce’; azīat ‘disturb’; pāk ‘clean’; āzād ‘free’; tamām ‘complete’; gwim ‘lose’ |
| bī- / bu- | become | Often intransitive or passive-like counterpart to kird-/ka-: tamām ‘end’; řad ‘pass’; gwim ‘get lost’ |
| āwird- / ār- | bring | šāns ‘be lucky’; xiř ‘turn around’; va/=a gīr ‘find’ |
| hāt- / ā(y)- | come | Often intransitive/passive-like counterpart to āwird-/ār-: va/=a gīr ‘be found’ |
| kat- / kat- | fall | va/=a gīr ‘be found by chance’; va/=a miney ‘follow, go in search of’; va/=a řī ‘start, set out’; etefāq ‘happen’ |
| dāšt- / dir- | have | dus ‘like’; fāyīda ‘avail, be useful’ |
| čī- / č- | go | va/=a beyn ‘be destroyed’; va/=a das ‘lose, be lost’ |
| nyā- / n- | put, place | va/=a dār ‘cook, put on the stove’; va/=a řuwāɫ ‘chase’ |
| dī- / bīn- | see | xāw ‘dream’ |
| kišyā- / kīš- | draw | tey ‘mop’ |
| āyšt- / āž- | throw | řü ‘demand, urge’ |

The source's tilde notation denotes the slot for the complex component; it is not a suffix or an independent verb. In this table the component is written as the lexical element combining with the light verb.

### 3. Valency alternations through light-verb choice

Several light verbs form semantically related pairs:
- kird-/ka- ‘do, make’ often forms a transitive verb;
- bī-/bu- ‘become’ often forms an intransitive or passive-like counterpart;
- āwird-/ār- ‘bring’ and hāt-/ā(y)- ‘come’ can similarly distinguish transitive and intransitive/passive-like meanings.

The same non-verbal component may occur with different light verbs and produce related but distinct lexical verbs. This is a lexical pattern, not a mechanical passive suffix. The grammar also notes that complex verbs otherwise inflect like simple verbs; one peculiarity is that the modal prefix bi-, obligatory with simple verbs in the described construction, can be omitted optionally with complex verbs.

### 4. Distinguishing nominal-component verbs from verbal-particle verbs

A separate class of complex verbs combines a simple verb with a semantically opaque verbal particle. These particles add a spatial or manner-related shade of meaning and are discussed in §3.13.2.2, not §3.13.2.1. A lexical database should therefore keep separate fields for:
- nominal/adjectival/adverbial/prepositional complex component;
- light verb;
- verbal particle, if present;
- preverb, if present.

Do not treat the component in a nominal-light-verb construction as a verbal particle.

### 5. Implications for the Laki course and lexicon

1. List a complex verb as a lexical unit, while recording its component and light verb separately.
2. Record transitive, intransitive and passive-like counterparts as distinct attested forms.
3. Do not infer that every component can combine with every light verb.
4. Mark borrowed Arabic/Persian components as lexical loans where the source identifies them; their presence does not make the whole construction non-Laki.
5. Preserve the distinction between Harsini-specific evidence and comparison with other Laki or Southern Kurdish varieties.
6. Keep the source's Latin transcription separate from Avasin orthographic representation.

### Source

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §3.13.2.1, pp.153–154. DOI: https://doi.org/10.20378/irb-51703. Official repository record: https://unora.unior.it/handle/11574/204065. Full PDF, especially printed p.153: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.
- The same grammar's §3.13.2.2, printed p.155, treats verbal-particle verbs as a distinct second category of complex verbs.

### Research status

The light-verb inventory and its example components are extracted from the Harsini grammar. The table is not a complete dictionary of all complex verbs, and the semantic pairings are tendencies described by the source, not universal equations. Dialect scope remains Harsini unless independently verified elsewhere.


## 43. Laki verbal particles: form, position and semantic contribution

### 1. Scope and source limitations

Belelli (2022), “Laki Verbal Particles,” identifies at least four verbal particles of common use in the available Laki and Laki-Kermanshahi materials: **ör, ēr, (i)rā, and ā**. The author explicitly describes the evidence as fragmentary and sometimes contradictory. The main basis is a small corpus of Kākāvandi oral materials recorded in 2014, supplemented by Harsin and Sarmāje-Hosseinkhānī examples, Aleshtar texts in Lazard (1992), and lexical sources. This is not a complete inventory for all Laki varieties.

### 2. Position and clitic behaviour

In Kākāvandi and Laki-Kermanshahi data, the particles commonly occur after the conjugated verb and attach prosodically to it; they are therefore described as postverbal particles or postverbs. Preverbal variants also occur, especially in Aleshtar material. Preverbal placement is also common in infinitive citation forms in lexicographical lists. The source distinguishes these verbal particles from formally similar bound postpositions, which attach to noun phrases and participate in circumpositional constructions.

### 3. Particle ör: upward direction and endpoint

The prototypical spatial contribution of **ör** is upward movement or orientation. With motion verbs it can specify a trajectory towards a higher landmark. In some examples the meaning extends beyond literal upward motion to reaching an endpoint, completing a process, or filling something to a limit.

A Harsin example cited from Belelli (2021, Text 5:46) is:

- ma-pař(-ē)=ör — ‘jumps up, onto [the woman’s neck]’.

The particle reinforces the upward trajectory already compatible with the motion verb. Kākāvandi examples also show an endpoint/culmination reading with collecting or filling. These extensions are semantic developments described from the attested examples, not a rule that every occurrence of ör means “complete”.

### 4. Particle ēr: downward direction

**ēr** is described as the polar counterpart of **ör**, with a prototypical downward or lower-directed trajectory. A Kākāvandi example cited by Belelli (2020, §23) is:

- m-āž-in=ī=ēr — ‘they throw it down/in’.

The particle profiles movement from a higher point towards a lower one. Similar-looking forms in preverbal position must be analyzed carefully: the article also discusses preverbal elements such as dir, and these should not automatically be equated with the postverbal particle ēr.

### 5. Particle (i)rā: limited evidence

The particle **(i)rā** is sparsely attested as a verbal-particle component in the textual corpora. Lexicographical sources list it with verbs meaning ‘bring down’ and ‘throw/drop down’, and with some more abstract nuances such as force, abundance or firmness. Belelli stresses that these broader meanings lack sufficient direct primary-text examples. One Laki-Kermanshahi example may suggest an ‘around’ reading, but it is isolated and not supported by a wider set of primary data. Accordingly, the downward meaning is a tentative prototype, not an exhaustive definition.

### 6. Particle ā: return and aspectual development

Belelli’s conclusion characterizes **ā** as ‘back’ and suggests that it has advanced further than ör and ēr along a path from spatial particle to aspectual marker. The author proposes a possible horizontal opposition between (i)rā and ā, if the historical and comparative connection of (i)rā with downward-direction forms can be established. This remains a hypothesis: the paper explicitly notes that the evidence for (i)rā is too limited for a firm conclusion. Do not teach a fully symmetrical four-particle directional paradigm.

### 7. Distinguishing verbal particles from preverbs and postpositions

The article discusses formally similar elements in several grammatical positions. For teaching and lexical documentation, keep separate:
1. postverbal particles attached to conjugated verbs;
2. preverbal elements, whose status and relation to postverbs must be checked in context;
3. bound postpositions attached to noun phrases;
4. ordinary adpositions and circumpositions;
5. nominal light-verb components described separately in Belelli (2021, §3.13.2.1).

The position and syntactic host are essential diagnostics. Similar spelling alone does not prove that two elements have the same grammatical function.

### 8. Research and course decisions

- Record each example with its variety, source, text/page and whether it is primary corpus data or lexicographical/secondary evidence.
- Keep Kākāvandi, Harsin, Sarmāje-Hosseinkhānī and Aleshtar evidence distinguishable.
- Treat ör/ēr as the clearest directional opposition in the article.
- Treat the semantic extensions of ör as context-sensitive.
- Keep (i)rā provisional because its textual attestation is scarce.
- Describe ā as a likely return/aspectualizing particle, but retain the author's uncertainty about its historical pairing with (i)rā.
- Do not convert the Latin research transcription into Avasin orthography without a separately verified mapping.

### Source

- Belelli, Sara (2022), “Laki Verbal Particles,” in *Studi di linguistica e filologia iranica / Studies in Iranian Linguistics and Philology*, pp. 43–66, especially §§1.2–4. Official record: https://unora.unior.it/handle/11574/208937. Full text: https://dspace.unitus.it/server/api/core/bitstreams/e8569806-bf1c-46d6-b685-503ee26f1bd5/content.

### Research status

This section records the article's four-particle analysis while preserving its explicit limits. The clearest claims concern the postverbal position and the upward/downward contrast between ör and ēr. The semantic range of (i)rā and the proposed development of ā require further primary-text and dialect-specific verification. The material is a source-linked research appendix, not yet a learner-ready lesson.


## 45. Audio and corpus provenance: Kākāvandi, Harsini, and DoBeS recordings

### 1. Distinguish the recordings before attempting audio alignment

Belelli (2022), §1.2, states that the analysis of verbal particles is essentially based on a small corpus of Kākāvandi Laki oral materials collected during fieldwork in 2014 in Lorestān and Kermānshāh. These data are supplemented by Aleshtar texts in Lazard (1992), lexicographical sources, and examples from the Laki-Kermanshahi varieties of Harsin and Sarmāje-Hosseinkhāni. The author explicitly says that the available data remain fragmentary and sometimes contradictory.

The article's footnote identifies a DoBeS recording called Laki_conv_1 as a source for the Sarmāje-Hosseinkhāni variety. It must not be labelled as a Kākāvandi recording.

### 2. What Laki_conv_1 and Laki_conv_2 contain

Belelli (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, describes the two DoBeS recordings:
- **laki_conv_1**: a 21-minute, 18-second interview/conversation with a 36-year-old woman born and raised in Sarmāj-e Hosseinkhāni; her variety is close to Harsini.
- **laki_conv_2**: a 45-minute, 50-second conversation with a male speaker from the region north and east of Kermānshāh city, associated with Pāyravand vernaculars.

The dissertation says that these recordings were collected earlier by Parvin Mahmoudveysi as part of the documentation project “Gorani, an endangered language of West Iran.” The author later accessed them and used selected excerpts after summary transcription and translation. These recordings are therefore useful comparative evidence for Laki-Kermanshahi varieties, but they are not interchangeable with the Kākāvandi corpus.

DoBeS archive object:
https://archive.mpi.nl/islandora/object/tla%3A1839_00_0000_0000_0018_03DC_B

### 3. Kākāvandi Darb-e Gonbad source

Belelli (2020), “Una leggenda in laki da Darb-e Gonbad (Lorestān, Iran),” presents a Kākāvandi Laki oral legend selected from field research conducted in winter 2013–2014. The speaker is identified as Seyyede Valiye Musavi, a native Laki speaker from the Darb-e Gonbad area; the recording was made while the family was residing in Kermānshāh. This is a separate Kākāvandi source and must not be conflated with the DoBeS interview Laki_conv_1.

The verbal-particle article gives time-aligned examples from Darb-e Gonbad recordings, for example Darb-e Gonbad 1, 00:19–00:21 and Darb-e Gonbad 1, 00:41–00:47. These timestamps are primary evidence references in the article. They do not, by themselves, establish that a freely downloadable audio file for every cited recording is currently accessible.

### 4. Corpus and evidence hierarchy

| Source | Variety | Medium/evidence | Appropriate use |
|---|---|---|---|
| Belelli 2022 Kākāvandi field corpus | Kākāvandi | Oral recordings, selected time-coded examples in article | Primary evidence for particle use where the recording can be accessed |
| Belelli 2020 Darb-e Gonbad legend | Kākāvandi | Recorded oral legend and published transcription/translation | Textual and dialectal cross-check; do not assume its recording is identical to DoBeS Laki_conv_1 |
| DoBeS Laki_conv_1 | Sarmāje-Hosseinkhāni / Laki-Kermanshahi | Conversation, 21:18 | Comparative evidence; not Kākāvandi |
| DoBeS Laki_conv_2 | Pāyravand area | Conversation, 45:50 | Comparative evidence; separate variety |
| Belelli 2021 Harsin corpus | Harsini | Seven WAV recordings and PDF transcriptions | Harsini comparison, not Kākāvandi |

### 5. Safe next steps for audio-aligned research

1. Obtain the actual audio objects and metadata for the exact Kākāvandi recordings cited as Darb-e Gonbad 1, 2 and 3; do not infer their identity from the DoBeS Laki_conv_1 link.
2. Confirm whether each audio file is publicly accessible and what its reuse/licensing conditions are before copying or redistributing it.
3. Match only the cited time intervals to the published interlinear examples; retain the article's speaker/variety labels.
4. Record the particle token, conjugated verb, host clitics, syntactic context, time interval, and confidence of segmentation.
5. Where the recording cannot be accessed, preserve the published transcription as a secondary text citation and mark audio verification as pending.
6. Do not claim that a sound file has been listened to or aligned unless that operation has actually been completed.

### Sources

- Belelli, Sara (2022), “Laki Verbal Particles,” §1.2 and footnote 7; examples with Darb-e Gonbad time intervals. https://dspace.unitus.it/server/api/core/bitstreams/e8569806-bf1c-46d6-b685-503ee26f1bd5/content
- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, discussion of DoBeS recordings laki_conv_1 and laki_conv_2, pp.34–35. https://doi.org/10.20378/irb-51703
- Belelli, Sara (2020), “Una leggenda in laki da Darb-e Gonbad (Lorestān, Iran),” *Annali Sezione Orientale* 80(1–2), 80–109. DOI: https://doi.org/10.1163/24685631-12340094
- DoBeS archive object: https://archive.mpi.nl/islandora/object/tla%3A1839_00_0000_0000_0018_03DC_B

### Research status

This section corrects a potential source-provenance confusion: laki_conv_1 is Sarmāje-Hosseinkhāni, not Kākāvandi. The Kākāvandi Darb-e Gonbad material is a separate oral corpus. The article provides timestamps for selected examples, but no claim is made here that the underlying recordings have been downloaded, listened to, or aligned. Audio access and rights must be verified before an audio annotation project begins.


## 46. Verified audio-access boundary: Harsini dataset versus Kākāvandi field recordings

### 1. Harsini audio is openly deposited as a separate dataset

The University of Bamberg FD-Repo record for “The Laki variety of Harsin” is explicitly marked **Dataset Open**. It contains seven Harsini texts recorded in Harsin between 10 January and 27 February 2014, with:
- laki-harsin_all-texts.pdf (1.4 MB), the transcribed texts;
- laki-harsin_audio-files.zip (514.0 MB), the WAV recordings;
- laki-harsin_corpus-overview.pdf (132.2 kB), the overview.

The repository page exposes a direct “Download” link for the ZIP and gives its MD5 checksum as 04e40f0909c669c787340b944cc41f5c. This is a verified public deposit for Harsini, not for Kākāvandi. The corpus is citable as Belelli, Sara (2021), *The Laki variety of Harsin: Corpus and sound files*, University of Bamberg, DOI 10.48564/unibafd-53x0k-zxv69.

### 2. Kākāvandi Darb-e Gonbad: what the publication verifies

Belelli (2020), “Una leggenda in laki da Darb-e Gonbad,” states in footnote 1 that the published text was selected from a corpus collected during linguistic fieldwork in winter 2013–2014. The informant is identified as Seyyede Valiye Musavi, a native Laki speaker of the Kākāvandi community; the recording was made in Kermānšāh, where the family had been living.

The article's abstract and introduction establish that the text is Kākāvandi Laki and that it concerns the shrine of Šāhzāde Mohammad at Darb-e Gonbad. The publication provides a transcription and linguistic commentary. The accessible article page examined for this audit does not itself expose a direct downloadable WAV object or a public dataset record for this particular legend.

### 3. Do not infer access from citations or timestamps

Belelli (2022) gives time-coded examples from the Kākāvandi oral corpus, and cites the 2020 Darb-e Gonbad publication. A timestamp in a scholarly article proves that the author analyzed a recording; it does not prove that the corresponding raw audio file is publicly downloadable now. Likewise, the open Harsini WAV deposit cannot be substituted for a Kākāvandi recording simply because both were collected in the same broad fieldwork period.

### 4. Practical audio workflow

- Use the Bamberg FD-Repo deposit for Harsini-only audio verification and phonetic comparison.
- Use the published Darb-e Gonbad transcription as a citable text source for Kākāvandi until the exact audio object and its metadata are independently located.
- For Kākāvandi particle claims, preserve Belelli's time-coded citations but mark direct audio re-listening as pending.
- Do not copy or redistribute deposited audio until the applicable rights and reuse terms are checked.
- Keep variety, speaker, recording date/location, source citation, file identity, timestamp, and annotation confidence in separate metadata fields.

### Sources

- University of Bamberg FD-Repo, “The Laki variety of Harsin,” dataset page, file inventory and checksums: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Belelli, Sara (2020), “Una leggenda in laki da Darb-e Gonbad (Lorestan, Iran),” *Annali, Sezione orientale* 80(1–2), 80–109, DOI 10.1163/24685631-12340094. Author post-print: https://unora.unior.it/retrieve/dfd1bedd-7165-d55a-e053-3705fe0af723/Una%20leggenda%20in%20Laki_%28post-print%29_Sara%20Belelli.pdf
- Belelli, Sara (2022), “Laki Verbal Particles,” §1.2 and examples in §§2.1–2.4: https://dspace.unitus.it/server/api/core/bitstreams/e8569806-bf1c-46d6-b685-503ee26f1bd5/content

### Research status

The Harsini audio dataset and its downloadable WAV archive are verified. The published Kākāvandi Darb-e Gonbad text and recording circumstances are verified, but a direct public WAV download for the exact Kākāvandi recording has not been located in the examined records. No audio has been downloaded, played, or aligned in this step.


## 47. Harsini morphophonological processes: coalescence, epenthesis, and deletion

### 1. Vowel coarticulation and coalescence

Belelli (2021), §2.5.1, documents conditioned vowel changes at morpheme boundaries and in verbal forms with modal and negative prefixes. The outcomes depend on the quality of adjacent vowels and on the identity of the attached morpheme.

The documented patterns include:
- A word-final vowel followed by morpheme-initial /ī/ (e.g. 3SG bound pronoun, copula forms, additive =īš/=īž, relative =ī, indefinite -ī/-īk) may produce a vowel-plus-glide sequence: V (except /ī/) + /ī/ → /Vy/.
- /ī/ + /ī/ → /ī/, sometimes realized extra-long.
- /a/ + /e/ → /e/, including when the 3SG clitic =e or indefinite suffix -e follows a noun ending in /a/.
- /a/ + /a/ → /a/, including before plural -al, demonstrative/directional =a, and definite -a.
- /a/ + /y/ → /ey/ in relevant environments, including before additive clitics and in certain prefixed verbal forms.
- Before a stem-initial /w(i)/, the prefixes ma-, na- or bi- can yield /öw/ after /a/ or /i/, and /ow/ after /a/ + /w(u)/.
- /a/ + /wī/ may be realized as /öü/, with contraction in pronunciation.

The author notes that these processes complicate transcription: the published texts generally prioritize readability and do not analytically mark every deleted vowel or every coalescence. The proposed representations are therefore descriptive and partly provisional, not a fully regular spelling algorithm.

### 2. Epenthesis

Two consonantal insertions are discussed in §2.5.2.

First, a hiatus can arise when a second-person singular imperative ending in /a/ or /ā/ is followed by a bound pronoun or clitic particle. A /t/ may be inserted to break the vowel sequence. The author cautions that this /t/ may be analogical to final /t/ found in some person endings and copula forms, rather than a fully independent and stable epenthetic segment.

Second, /n/ is inserted or retained between vowels in some combinations involving personal pronouns, prepositions and occasionally numerals. Examples include tö-n=īž=a ‘you too’ and va-n=ī ‘to him/her’. The author leaves open whether every such /n/ is epenthetic or whether some instances preserve an older consonant in the pronoun or preposition.

Belelli explicitly contrasts the Harsini /t/ pattern in some imperative forms with /r/ insertion reported for many other Southern Kurdish varieties. This is a dialectal contrast and must not be generalized to all Laki.

### 3. Deletion

The short central vowel /i/ [ɘ] is particularly unstable. It is usually deleted in unstressed position between consonants. This affects:
- pronominal clitics, e.g. the optional vowel in xwaš=(i)m=a=yān=a ‘I like them’;
- person markers and copula sequences;
- verbal stems, e.g. ma-š(i)k-an-in=ī, where the short vowel may be absent in the surface form.

This deletion is conditioned by stress and phonological environment. It does not mean that every written or underlying /i/ should be omitted in a learner's spelling.

### 4. Prefix-triggered alternations

The modal prefixes ma- and bi- and the negative prefix na- can precede stems beginning with /h/, /v/, /b/, /d/, /w/ and /y/. In these contexts, initial /h/ may be deleted and /v/, /b/ or /d/ may undergo lenition in intervocalic position. The resulting glide or vowel sequence can then trigger further coarticulation or coalescence.

The grammar cross-refers these patterns to the verbal stem descriptions. They should therefore be taught as interactions between phonology and morphology, rather than as unrelated lists of spelling exceptions.

### 5. Editorial and teaching cautions

- Distinguish underlying morpheme sequence from surface pronunciation.
- Do not automatically delete short /i/ in orthographic forms merely because it is often absent in unstressed speech.
- Do not insert /t/ or /n/ mechanically in every vowel hiatus; the author describes conditioned and partly uncertain patterns.
- Keep Harsini forms and the comparison with other Southern Kurdish varieties separate.
- Avasin orthographic rules must be established independently from this scholarly Latin transcription; the latter is evidence for pronunciation and morphology, not a ready-made writing standard.
- When building course examples, show both the morpheme segmentation and the attested surface form where the source provides them.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §§2.5.1–2.5.3, pp.63–68. DOI: https://doi.org/10.20378/irb-51703
- Official open PDF, Chapter 2: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- University of Bamberg publication record: https://fis.uni-bamberg.de/handle/uniba/51703

### Research status

This section documents vowel coarticulation/coalescence, /t/ and /n/ insertion, short /i/ deletion, and prefix-triggered consonant alternations in Harsini. Some analyses are explicitly tentative in the source. These findings are not yet converted into Avasin spelling rules and should not be generalized to every Laki variety.


## 48. Harsini consonants: phonemic inventory, marginal sounds, and conditioned variants

### 1. Inventory and levels of certainty

Belelli (2021), §2.1, lists 24 consonants for Harsini: /p, b, t, d, k, g, q, č, j, f, v, s, z, š, ž, x, h, m, n, ŋ, l, ɫ, r, ř/. The author explicitly marks /ŋ/, /ɫ/ and /ř/ as having uncertain phonemic status. Two semivowels /w, y/ are also described. Three additional consonants /ʔ, ġ, ʕ/ are marginal and occur predominantly in loanwords.

This distinction is essential: the list is not simply a set of 29 equally stable consonant phonemes. The core inventory, uncertain-status segments, semivowels and marginal loanword sounds must be kept separate.

### 2. Marginal sounds and loanword adaptation

- /ġ/ [ɣ] has unstable status and lacks unambiguous minimal-pair support except possibly word-initially. In many words corresponding to Persian /ġ/, Harsini has /q/; the occurrence of [ɣ] may correlate with register, code-switching and the speaker's Persian literacy.
- /ʕ/ [ʕ] is marginal, occurs word-initially in a small set of mostly Arabo-Persian items, and is usually lost medially. Its loss can lengthen the preceding vowel. In some transcriptions, the symbol is retained to identify the source lexeme even when [ʕ] is not pronounced.
- /ʔ/ [ʔ] is limited and may be heard in careful pronunciation of Arabo-Persian loans, especially intervocalically. It is often absent in more integrated loans and may be replaced by a glide.

These are not reliable evidence for a general native consonant contrast across all Laki varieties.

### 3. Conditioned consonant realizations

The description documents several conditioned variants:
- /p, t, k/ can be slightly aspirated in syllable-initial position before vowels.
- Historical /b/ and /d/ can lenite between vowels or after vowels; outcomes range from full stop retention through approximant-like realization to zero. The change is inconsistent and lexically conditioned.
- Historical /g/ can similarly lenite, with alternations such as agard/ard ‘with’ and agar/ar ‘if’; full /g/ is retained in other words.
- /q/ is normally a voiceless uvular stop word-initially, but can have fricative realizations approaching /x/ between vowels or word-finally.
- /h/ is stable initially and intervocalically in many items, but may be deleted medially or finally, often with compensatory lengthening of the preceding vowel or a glottal stop.
- /n/ is realized as [ŋ] before /g/; the sequence /ng/ is often reduced to [ŋ] word-finally. In a small group of numerals, /n/ may surface as nasalization of the preceding /ā/.
- /l/ can have a palatalized realization in Harsini, especially in the plural suffix -al and in words such as gila, kwil and maʕlüm.
- The status of dark /ɫ/ is tentative; it does not occur word-initially.
- /r/ [ɾ] and /ř/ [r] are distinguished in the description, but the trill is also the regular word-initial realization. The analysis treats the phonemic status of /ř/ cautiously outside that position.

### 4. Implications for teaching and Avasin orthography

- Do not turn every phonetic variant into a separate grapheme.
- Do not treat marginal loanword sounds as core native phonemes without evidence from the target variety.
- Preserve the distinction between uncertain phonemic status and established allophony.
- Do not infer that the Harsini alternations /b, d, g/ apply mechanically to every word; the source repeatedly notes lexical and contextual inconsistency.
- The palatalized realization of /l/ and the uncertain status of /ŋ, ɫ, ř/ require direct comparison with other Laki varieties before any pan-Laki spelling decision.
- The Latin transcription is a scholarly analytical notation, not an Avasin orthographic proposal.

### Sources

- Belelli, Sara (2021), *The Laki variety of Harsin: grammar, texts, lexicon*, §§2.1–2.1.4, pp.39–53. DOI: https://doi.org/10.20378/irb-51703
- Official open PDF, Chapter 2: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- University of Bamberg publication record: https://fis.uni-bamberg.de/handle/uniba/51703

### Research status

This section summarizes the Harsini consonant inventory and the author's explicit cautions about marginal, uncertain and conditioned sounds. It is not a universal Laki consonant chart. Acoustic verification and cross-dialect comparison remain necessary before using these distinctions to define Avasin grapheme choices.

## 49. Harsini vowel system: phonetic realization and minimal-pair evidence

### 1. Inventory and analytical status

Belelli (2021), §2.2, identifies nine core Harsini vowel phonemes: /ī, ü, u, i, e, ö, o, a, ā/. Two additional lax vowel sounds qualitatively close to [e] and [o] occur as marginal phonemes in less integrated Persian loans. The author stresses that vowel quality is more reliably contrastive than length; length is not marked systematically in the core phonetic inventory, although it is sometimes represented in phonetic transcriptions.

### 2. Core phonetic values and distribution

- /ī/ [i]: close front unrounded; typically long, but shorter in open unstressed syllables and word-finally. It can be difficult to distinguish from some realizations of /e/; the transcription may not identify every token with certainty.
- /ü/ [y]: close front rounded; absent word-initially. It is often long in closed stressed syllables. Some words show variation between /ü/ and /ī/; <ü> can also represent a labio-palatal approximant [ɥ] in the transcription.
- /u/ [u]: close back rounded; typically long, shorter in open unstressed syllables and word-finally; very rare or absent word-initially.
- /i/ [ɘ]: central unrounded near-close/close-mid vowel with realizations [ɪ̈, ɘ, ə]. It may be extremely short and is frequently deleted in unstressed syllables adjacent to a stressed syllable.
- /e/ [e]: close-mid front unrounded; usually long, but shorter in open unstressed syllables and word-finally. A slightly diphthongized [ej] realization occurs, but in the absence of clear contrasting pairs it is provisionally analyzed under /e/. A lax [e̞] occurs in less integrated Persian loans.
- /ö/ [ø]: close-mid front rounded; usually half-long or short and restricted to a small set of monosyllables, e.g. döz ‘thief’, öw ‘he/she’, tö ‘you’.
- /o/ [o]: close-mid back rounded, with a range from [o] to [ʊ]. A common medial realization is [wɘ], especially after syllable-initial velars /k, g, x/ or uvular /q/. A lax [o̞] occurs in less integrated Persian loans.
- /a/ [a]: open front unrounded; usually short, may be longer in closed stressed syllables, and is often weakened in unstressed position before a stressed syllable.
- /ā/ [ɑ]: open back unrounded; usually long, but shorter in open unstressed syllables, word-finally, and in /āy/ and /āw/. Near semivowels or nasals it may be rounded or raised toward [ɒ] or [ɔ].

### 3. Minimal and near-minimal pairs

The source provides contrasts showing that the vowel qualities distinguish lexical items:

Height and height-related contrasts:
- /ī/ : /e/: šīr ‘milk’ – šer ‘lion’.
- /ü/ : /ö/: dü ‘smoke’ – dö ‘two’.
- /ī/ : /a/: līvī ‘colostrum milk cheese’ – līva ‘crazy’.
- /e/ : /a/: vere ‘towards’ – vera ‘(to/from) here’.
- /u/ : /o/: guɫ ‘trick, deceit’ – goɫkārī ‘flower-growing’.

Backness contrasts:
- /ü/ : /u/: čü ‘how?’ – ču ‘wood’; kü ‘mountain’ – ku ‘where?’.
- /ö/ : /o/: böwī ‘bride’ – bowe ‘his/her father’.
- /a/ : /ā/: jamʕ ‘assembly, together’ – jām ‘goblet’.

Roundness and other contrasts:
- /ī/ : /ü/: dīr ‘late’ – dür ‘far’; kī ‘who?’ – kü ‘mountain’.
- /e/ : /ö/: de ‘he/she/it may give’ – dö ‘two’.
- /i/ : /ī/: dir ‘out’ – dīr ‘late’; si ‘three’ – sī ‘thirty’ (also ‘black’).
- /i/ : /e/: si ‘three’ – se ‘black’.
- /i/ : /o/: si ‘three’ – so ‘morning’.
- /i/ : /a/: piř ‘full’ – pař ‘feather’.
- /ü/ : /a/: sür ‘marriage’ – sar ‘head’.
- /ö/ : /a/: döm ‘tail’ – dam ‘mouth’.
- /o/ : /a/: koɫiŋ ‘pickaxe’ – kaɫiŋ ‘big, elder’.
- /ī/ : /ā/: žīr ‘under’ – žār ‘poor’.
- /ü/ : /ā/: dür ‘far’ – dār ‘tree’.
- /ö/ : /ā/: lö ‘(river)bank’ – lā ‘side’.
- /o/ : /ā/: so ‘morning’ – sā ‘shadow’.

These are minimal or near-minimal pairs as classified by the author; not every pair should be presented as a perfectly controlled experimental contrast.

### 4. Implications for phonology and spelling

- Do not reduce the nine-vowel Harsini analysis to a simple five-vowel system.
- Do not treat length as the only contrast: vowel quality and rounding are central to the documented distinctions.
- Keep /i/ [ɘ] separate from /ī/ [i]; the short central vowel is especially unstable and often deleted in unstressed speech.
- Keep /ü/ [y] distinct from /u/ [u], and /ö/ [ø] distinct from /o/ [o].
- Do not elevate the lax loanword [e̞] and [o̞] to unrestricted native phonemes without additional evidence.
- The author explicitly says that a deeper acoustic analysis is needed; several realizations and distributions remain provisional.
- These are Harsini findings. They do not determine the inventory or grapheme choices for all Laki varieties, nor do they directly define Avasin orthography.

### Sources

- Belelli, Sara (2021), The Laki variety of Harsin: grammar, texts, lexicon, §2.2–2.2.2, pp.54–58. DOI: https://doi.org/10.20378/irb-51703
- Official open PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- University of Bamberg Harsini audio and transcription corpus: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

### Research status

This section records the nine-vowel Harsini analysis, phonetic variation and the author's minimal/near-minimal pairs. It is not a pan-Laki vowel chart. Acoustic verification and comparison with other Laki varieties are still needed before deriving Avasin grapheme rules.
## 50. Harsini consonant contrasts: minimal and near-minimal pairs

### 1. Purpose and evidence quality

Belelli (2021), §2.1.2, lists minimal and near-minimal pairs from the available Harsini materials to support consonant contrasts. The examples are grouped by voicing, place, manner, nasality, lateral/rhotic distinctions and other contrasts. They are documentation-based examples, not the result of a controlled laboratory perception experiment. Some pairs support phonemic status only tentatively, especially for /ġ/, /ŋ/ and /ɫ/.

### 2. Voicing contrasts

- /p/ : /b/: pül ‘money’ – bül ‘ash’; pā ‘foot’ – bā ‘come!’
- /t/ : /d/: tīr ‘arrow’ – dīr ‘late’; tā ‘until’ – dā ‘mother’; tö ‘you’ – dö ‘two’
- /k/ : /g/: kuɫ ‘back’ – guɫ ‘deceit, trick’
- /č/ : /j/: ču ‘wood’ – ju ‘canal’; čam ‘eye’ – jamʕ ‘assembly, together’
- /f/ : /v/: farq ‘difference’ – vark ‘lamb’
- /s/ : /z/: sard ‘cold’ – zard ‘yellow’; sar ‘head’ – zař ‘gold’
- /š/ : /ž/: šīr ‘milk’ – žīr ‘under’

### 3. Place contrasts

- /p/ : /t/: pā ‘foot’ – tā ‘until’
- /t/ : /č/: tü ‘berry’ – čü ‘how?’
- /č/ : /k/: čam ‘eye’ – kam ‘little’; čuɫ ‘empty’ – kuɫ ‘back’
- /k/ : /q/: kār ‘work’ – qār ‘cave’; eškāɫ ‘complication’ – ešqāɫ ‘rubbish’
- /b/ : /d/: bār ‘load’ – dār ‘tree’
- /d/ : /j/: dā ‘mother’ – jā ‘place’; dām ‘I gave’ – jām ‘cup, goblet’
- /j/ : /g/: jā ‘place’ – gā ‘cow, calf’
- /f/ : /s/: haf ‘seven’ – has ‘there is’
- /f/ : /š/: pifī ‘(animal) lung’ – pišī ‘cat’
- /s/ : /š/: sā ‘shadow’ – šā ‘king’; bus ‘stop!’ – buš ‘say!’
- /š/ : /x/: šā ‘king’ – xā ‘egg, testicle’
- /x/ : /h/: xar ‘donkey’ – har ‘each, every’
- /v/ : /z/: var ‘in front, before’ – zař ‘gold’
- /z/ : /ž/: nāz ‘delicate, sweet’ – nāž ‘don’t throw!’
- /m/ : /n/: šām ‘dinner’ – šān ‘shoulder’; mān ‘they come’ – nān ‘bread’

### 4. Manner and other consonant contrasts

- Stop/fricative: /t/ : /s/ tā ‘until’ – sā ‘shadow’; /d/ : /z/ dī ‘then’ – zī ‘quickly’, bād ‘wind’ – bāz ‘falcon’.
- Affricate/fricative: /č/ : /š/ čü ‘how?’ – šü ‘husband’.
- Stop/fricative: /k/ : /x/ ku ‘where?’ – xu ‘well, fine’; /g/ : /x/ gā ‘ox/cow/calf’ – xā ‘egg’; /q/ : /x/ qār ‘cave’ – xār ‘thorn’.
- Nasal/stop: /m/ : /b/ mār ‘snake’ – bār ‘load’; mīmī ‘aunt’ – bībī ‘old lady’; /n/ : /d/ bān ‘upper part, top’ – bād ‘wind’.
- Rhotic/lateral: /ř/ : /l/ pař ‘feather’ – pal ‘leaf’ (also ‘feather’); kwiř ‘boy’ – kwil ‘all’. /r/ : /ɫ/ bār ‘load’ – bāɫ ‘wing’; gur ‘tomb’ – guɫ ‘deceit, trick’.
- /q/ : /ġ/: qazā ‘food’ – ġazā ‘fate, destiny’. The source cautions that /ġ/ lacks unambiguous contrastive evidence except possibly word-initially.
- /r/ : /ř/: parī ‘fairy’ – pařī ‘he/she/it jumped’; hur ‘houri’ – huř ‘saddlebag’.
- /l/ : /ɫ/: kwil ‘all’ – gwiɫ ‘flower’.
- /n/ : /ŋ/: mān ‘they come’ – māŋ ‘moon/month’; tan ‘body’ – taŋ ‘narrow, tight’; dan ‘they shall give’ – daŋ ‘call’.
- /m/ : /ŋ/: dam ‘mouth’ – daŋ ‘call’; /g/ : /ŋ/: sag ‘dog’ – saŋ ‘stone’.

### 5. Interpretive cautions

- The source calls these minimal or near-minimal pairs; retain that qualification rather than presenting every pair as a perfectly matched minimal pair.
- /ġ/ is marginal and strongly affected by loanword integration, speaker register and Persian literacy.
- /ŋ/ may be a predictable allophone of /n/ before homorganic velars or the outcome of /ng/ reduction; its phonemic status remains uncertain despite isolated contrasting examples.
- /ɫ/ is unstable in the Harsini material; its status requires caution.
- /ř/ may be a positional variant of /r/ word-initially, but contrasts with /r/ elsewhere in the source's analysis.
- Do not infer that every contrast listed is equally frequent or stable in every speaker's speech.
- These are Harsini contrasts, not a pan-Laki inventory and not a direct Avasin grapheme list.

### Sources

- Belelli, Sara (2021), The Laki variety of Harsin: grammar, texts, lexicon, §2.1.2, pp.48–50. DOI: https://doi.org/10.20378/irb-51703
- Official open PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf
- University of Bamberg Harsini corpus and audio: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69

### Research status

This section records the source's consonant minimal/near-minimal pairs and the qualifications required for uncertain segments. It is suitable as research evidence for later dialect comparison, not as a ready-made pan-Laki phoneme chart.
## 51. Cross-dialect phonological comparison: Harsin, Kuhdasht, and Kakavandi

### 1. Scope and comparability

This section compares published phonological descriptions of Harsini, Kuhdasht Laki and Kakavandi Laki. The sources use different field methods, transcription conventions and analytical criteria. Counts of phonemes and vowel sequences are therefore not automatically commensurable. A reported difference may reflect dialect variation, analytical segmentation, corpus coverage or the treatment of semivowels and diphthongs.

### 2. Harsini

Belelli (2021), based on recorded Harsin speech and a transcribed corpus, analyzes nine core vowel phonemes and 24 consonants. Three consonants (/ŋ, ɫ, ř/) have uncertain phonemic status; /w, y/ are semivowels; /ʔ, ġ, ʕ/ are marginal and occur mainly in loanwords. The book explicitly notes that its phonetic and transcription analysis remains provisional and would benefit from further acoustic measurement and checks by trained native speakers.

### 3. Kuhdasht

Geravand, Karimi Doostan, Gholami and Varzandeh (2021), in ‘Phonological System of Laki Dialect in Kouhdasht: A Survey’, report 27 consonants, nine simple vowels and six compound vowels. Their analysis gives the syllable template C(C)V(C)(C), with no more than two consonants in onset or coda clusters. They report that /L, ŋ, r/ cannot occur as the single onset consonant, and that when a two-consonant onset occurs, the second consonant is /w/ or /y/ rather than an ordinary consonant.

The study is described as analytic-descriptive and uses field recordings from speakers aged approximately 30–70, the native-speaker intuition of one author, and written sources. The abstract does not provide the full segment-by-segment inventory or the six compound-vowel list; these details must be checked in the complete article before any lesson or orthographic table is prepared.

### 4. Kakavandi

Mirdehghan and Moradkhani (2010), ‘Personal Pronouns in the Kakavandi Laki Dialect of Harsin (Kermanshah, Iran)’, includes limited phonological notes rather than a complete phonological monograph. The authors note an additional semivowel /w/ relative to Persian and list diphthongs /ow, aw, ey, øw, ew/ (the published text's extraction has one damaged symbol in this list). Belelli (2021) also notes that loss of initial /x/ is more prevalent in Kakavandi and other Laki varieties than in Harsini, and that palatalization of /l/ is more sharply audible in Kakavandi.

These are useful comparative observations, but they do not establish a complete Kakavandi vowel or consonant inventory. The dedicated article on personal pronouns should not be misrepresented as a full phonological description.

### 5. Comparison table

| Feature | Harsini | Kuhdasht | Kakavandi |
|---|---|---|---|
| Vowel analysis | 9 core vowel phonemes | 9 simple + 6 compound vowels | Limited note: diphthong-like sequences reported; full inventory not established here |
| Consonant analysis | 24 core consonants; 3 uncertain; 3 marginal | 27 consonants reported | Full inventory not established by the cited pronoun article |
| Semivowels | /w, y/ | /w, y/ implicated in onset clusters | Additional /w/ noted relative to Persian |
| Syllable structure | Onset/coda restrictions described separately | C(C)V(C)(C) | Insufficient evidence in cited source for a full template |
| Dialect-specific observations | Harsini /x/ usually retained initially; /l/ palatalization limited | /L, ŋ, r/ excluded from single-consonant onset per study | Initial /x/ loss and stronger /l/ palatalization noted in comparison |

### 6. Methodological conclusions

- Do not average the consonant counts (24 and 27) or assume one inventory is simply more complete; the analyses may classify marginal segments and semivowels differently.
- Do not equate ‘nine simple vowels plus six compound vowels’ with a fifteen-phoneme vowel inventory. The Kuhdasht source distinguishes simple and compound sequences; their phonological status needs inspection in the full paper.
- Keep Harsini /ŋ, ɫ, ř/ uncertain unless evidence establishes their phonemic status in the relevant variety.
- Treat the Kakavandi /w/ and diphthong note as limited evidence, not a complete inventory.
- Preserve the reported contrast in initial /x/ retention and /l/ palatalization as a comparative research question; do not encode it as a universal rule.
- Avasin grapheme decisions must be based on the target Laki variety and the user's orthographic standard, not by importing one dialect's transcription.

### Sources

- Belelli, Sara (2021), The Laki variety of Harsin: grammar, texts, lexicon, §§2.1–2.4. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065
- Geravand, Ramieh; Gholamhossein Karimi Doostan; Vahid Gholami; Omid Varzandeh (2021), ‘Phonological System of Laki Dialect in Kouhdasht: A Survey’, Journal of Iranian Dialects & Linguistics 5(2), 295–314. Abstract/record: https://www.magiran.com/paper/2292099/phonological-system-of-laki-dialect-in-kouhdasht-a-survey?lang=en
- Mirdehghan, Mahinnaz and Simin Moradkhani (2010), ‘Personal Pronouns in the Kakavandi Laki Dialect of Harsin (Kermanshah, Iran)’, Iranian Studies 43(4), 513–531. DOI: https://doi.org/10.1080/00210862.2010.495569

### Research status

This section establishes a cautious first comparison across three Laki varieties. The Kuhdasht article's full segment tables and the Kakavandi full phonological inventory remain unverified in the consulted sources. No pan-Laki phoneme inventory or Avasin spelling rules are inferred from these partial comparisons.
## 52. Tarkashvandi Laki phonology: a separate inventory and morphophonological evidence

### 1. Source identification and scope

A repository search result from Virascience lists a thesis titled ‘بررسی نظام آوایی گویش لکی ترکاشوندی در چارچوب واجشناسی زایشی’ (A study of the phonological system of the Tarkashvandi Laki dialect within generative phonology). The retrieved thesis abstract/summary reports a field-based description of the Tarkashvandi variety, but the author name, exact university record and full text have not yet been independently verified. Therefore, the numerical findings below are provisional secondary metadata and must not be treated as a final citation until the thesis itself is located.

### 2. Provisional findings reported in the thesis summary

The summary reports 37 phonemes in total: 25 consonants and 12 vowels. It classifies the vowel system as seven front vowels, four back vowels and one central vowel, and states that the dialect has no diphthongs. It further describes several conditioned allophones and assimilation processes, including vowel nasalization before nasal consonants, place assimilation of /n/, nasal or lateral release of homorganic stops, rounding before rounded vowels, labiodental realization of /m/ before a labiodental fricative, velarization of /n/ before velars, and devoicing of voiced consonants before voiceless consonants.

### 3. Reported morphophonological alternations

The summary also describes alternations associated with inflectional suffixes:
- A plural morpheme has two forms conditioned by the final segment of the stem; after consonants one form occurs, while after vowels another form may appear with an inserted glide.
- A copular marker may require an inserted /j/ after most vowel-final stems, but /w/ after back rounded vowels.
- The definite and indefinite markers show coalescence or glide insertion depending on the final vowel of the stem.
- Person/number endings on intransitive verbs may trigger /j/ insertion between adjacent vowels; in some transitive forms, an initial vowel of the ending may be deleted.

These details are especially relevant to the spelling course because they illustrate the need to distinguish morphophonological alternation from underlying morpheme identity. However, the exact symbols are partially garbled in the secondary search extraction, so no precise suffix shapes are reproduced here.

### 4. Comparison with Harsini and Kuhdasht

| Variety | Reported consonants | Reported vowels | Key caution |
|---|---:|---:|---|
| Harsini | 24 core; 3 uncertain; 3 marginal | 9 core | Primary book-length documentation; author marks several segments provisional |
| Kuhdasht | 27 | 9 simple + 6 compound | Article abstract available; full segment tables not yet checked |
| Tarkashvandi | 25 | 12 | Thesis details currently known only through a secondary metadata summary; author/full text need verification |

The contrast between 12 Tarkashvandi vowels with no diphthongs and the Kuhdasht report of nine simple plus six compound vowels is not necessarily contradictory: the sources may use different criteria for vowel phonemes, vowel sequences and semivowels. It must be resolved by reading the primary thesis and article, not by averaging the counts.

### 5. Research requirements before using this material

- Locate the primary thesis record and verify the author's full name, date, university, department and repository URL.
- Obtain the original vowel and consonant charts and transcribe the IPA carefully; the secondary summary contains corrupted symbols.
- Determine whether the 12 vowels are phonemic monophthongs, phonetic vowel qualities or a mixture of phonemes and allophones.
- Check the claim that there are no diphthongs against the author's treatment of /j/ and /w/ sequences.
- Verify every suffix allomorph from the primary source before using it in teaching material.
- Keep the Tarkashvandi variety separate from Harsini, Kakavandi and Kuhdasht until a controlled comparison is possible.

### Sources

- Search-indexed thesis record/summary: https://www.virascience.com/thesis/author/125979/ (secondary discovery record; exact thesis metadata not independently confirmed).
- Geravand et al. (2021), ‘Phonological System of Laki Dialect in Kouhdasht: A Survey’, Journal of Iranian Dialects & Linguistics 5(2), 295–314: https://www.magiran.com/paper/2292099/phonological-system-of-laki-dialect-in-kouhdasht-a-survey?lang=en
- Belelli, Sara (2021), The Laki variety of Harsin: grammar, texts, lexicon: https://unora.unior.it/handle/11574/204065

### Research status

This is a provisional research lead, not an accepted dialect profile. It is archived to prevent losing a potentially important Tarkashvandi source, but its claims must be checked against the original thesis before being used in a course, a comparative chart or Avasin orthographic decisions.