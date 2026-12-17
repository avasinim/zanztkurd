# Avasin Laki Project — Consolidated Work Archive

**Snapshot date:** 2026-12-13  
**Repository:** `avasinim/zanztkurd`  
**Working branch:** `feat/avasin-laki-pathway-activation-2026-12-12`  
**Project status:** research and pathway draft; no learner-facing Laki lesson is approved for publication.

## 1. Purpose and preservation rules

This archive consolidates the work registered in `laki/curriculum-status.json`, the Course 1 research audits and teacher-facing pilots, and the Course 2 Harsini source audits. It is a continuity record, not a claim that the two courses are finished.

- Keep all work on the feature branch. Do not edit `main`, merge PR #144, or publish the draft pathway without explicit approval.
- Do not add a Laki lesson to `lessons/index.json` until it has a complete learner-facing Laki text, source references, evidence-specific review (source/page-image accuracy; direct supplied-audio token checks where usable; genre/performance qualification; variety attribution only where supported; learner-text editorial review; and original lesson-sequence reconciliation), a learner page, and tested progression metadata. Recruiting a speaker is not a blanket prerequisite.
- Harsini evidence is not automatically evidence for Kuhdasht, Kakavandi, Češin or every Laki variety. Keep variety labels attached to every claim.
- Preserve scientific source transcription, glosses, locators, asterisks, parentheses and uncertainty. Do not silently normalize source data into Avasin spelling.
- Treat Avasin orthography as an educational proposal, not a universally accepted Laki standard.
- Preserve the user's spelling requirements: no triple ی; retain specified forms such as فێرکاریی، کوردیی، لەکیی; preserve نیم‌مەودا (U+200C); do not mechanically duplicate و; and retain the requested spellings فێربون، ڕێنوسی، تەنیا، جودا، لێکچوون، لە سەر، دەست‌کاری.

## 2. Course and pathway state

### Course 1 — ڕێنووسی سەرەتاییی لەکی

- The recovered project record lists 25 preparatory topics, but the original verbatim learner-facing lesson texts and a fully audited topic-to-lesson mapping have not been recovered.
- Eight Harsini-specific teacher-facing pilot scaffolds are recorded (see Section 3).
- These pilots are research/teaching scaffolds, not student-ready Laki prose, not corpus-verified, and not publishable.
- Course 1's canonical lesson count and final sequence remain unresolved.

### Course 2 — ڕێزمان و مۆرفۆلۆژیی لەکی

- The working outline contains 24 proposed themes; it is not an approved canonical syllabus.
- Historical records disagree about the sequence for lessons 35–40. Both versions must be retained until the original conversation/export is recovered; do not silently renumber.
- Lessons 671–695 are a separate supplementary nominal-derivation strand, not canonical website lesson IDs and not the full Course 2 sequence.
- Extensive Harsini source audits have been made from Belelli (2021), Chapter 3 and related sections (see Section 4). They remain research notes, not learner-facing Laki lessons.

### Website integration

- The Laki landing page, South Ring entry routes and sitemap inclusion are recorded on the feature branch.
- The landing page identifies the two proposed courses and states that learner-facing pages are not yet published.
- No Laki learner lessons are registered in the live `lessons/index.json`.
- The live GitHub Pages deployment has not been updated by this draft work.
- Draft PR #144 remains unmerged.

## 3. Course 1 — Harsini phonology and orthography work

### Source base

Primary reference:

Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. Bamberg Studies in Kurdish Linguistics 2. University of Bamberg Press. DOI: https://doi.org/10.20378/irb-51703. Official repository record: https://unora.unior.it/handle/11574/204065.

The accessible full-text PDF extraction has been used for the documented book-page audits. This does not mean that the separate Bamberg corpus audio/transcription files have been downloaded, listened to or checksum-verified.

### Eight teacher-facing pilots

| Pilot | Topic | Evidence and limits |
|---|---|---|
| 01 | Phone, phoneme and Harsini vowel contrasts | Selected minimal/near-minimal pairs from §2.2.2, pp.58–59; includes teacher plan and formative check. Six examples in the pilot are not exhaustive. |
| 02 | Harsini vowel inventory | Nine core vowel phonemes /ī, ü, u, i, e, ö, o, a, ā/; distinguishes marginal sounds in less integrated loans and preserves source caveats. |
| 03 | Harsini consonant system | 24 listed consonants, two semivowels and three marginal phonemes; uncertain phonemic status of /ŋ, ɫ, ř/ retained. |
| 04 | Harsini syllable structure | Frequent V, VC, VCC, CV, CVC, CVCC patterns; marginal semivowel-related patterns and cluster-analysis caveats retained. |
| 05 | Short /i/ deletion | Short central /i/ usually deleted in unstressed position between consonants; optional (i), translations and source corpus locators retained in four examples. |
| 06 | Vowel coarticulation/coalescence | Conditioned patterns from §2.5.1, pp.63–67; reconstructed forms, phonetic forms, asterisks and uncertain transcription kept distinct. |
| 07 | /n/ epenthesis/retention | Source discusses /n/ in some vowel sequences with pronouns, prepositions and occasionally numerals; exact examples/environments remain a verification gate. |
| 08 | Lexical and morphological stress | General stress patterns and stress-attracting suffixes/clitics summarized from §2.6, pp.69–70; exact stress-marked examples and distinctive pairs still require page-level transcription. |

### Additional Course 1 source audits

- Consonant inventory and conditioned realizations; consonant contrasts; comparative developments; gemination.
- Nine-vowel inventory and phonetic realizations; minimal/near-minimal vowel contrasts.
- Vowel sequences and syllable structure, including the unresolved analysis of some semivowel sequences.
- Morphophonology: coarticulation/coalescence, /t/ and /n/ epenthesis/retention, short /i/ deletion and stress.
- Kuhdasht phonology is kept separate. The available abstract reports 27 consonants, nine simple vowels and six compound sequences, but the full article's tables have not been independently inspected in the latest access check. Do not build a learner IPA chart from the abstract alone.
- Comparative Harsini/Kakavandi/other variety remarks are labelled by variety and source; no pan-Laki rule is inferred from one variety.

### Important source examples and qualifications

- Belelli's vowel pairs are described as minimal **or near-minimal**; retain this qualification.
- Harsini short /i/ deletion is described as occurring in unstressed position **between consonants**, not between vowels.
- The source's /t/ example `bi-ka-t=ā!` is attributed to Fattah (2000:460); Belelli discusses more than one possible analysis. Do not present the /t/ as a settled independent imperative suffix.
- The source's `<öü>` sequence and some reconstructed forms remain provisional.
- The phonological status of /ŋ, ɫ, ř/ is treated cautiously by the source.
- Book-located examples are not to be called independently corpus-verified.

## 4. Course 2 — Harsini grammar and morphology source audits

The following research areas are recorded in the branch manifest and source notes. They are Harsini-specific unless an explicitly separate comparative source is named.

### Nominal and non-verbal categories

- Numerals and classifiers (§§3.7–3.8, pp.121–125), distinguishing corpus-attested `gila` from forms mentioned secondarily but not attested in the sampled corpus.
- Adverbs and discourse particles (§§3.9–3.10.1, pp.126–130), including flexible adverb categories, discourse functions and =īš allomorphy.
- Adpositions (§§3.11–3.11.3, pp.131–142): primary/secondary prepositions, circumpositions and qualified analysis of possible postpositions.
- Conjunctions (§3.12, pp.143–144): clitic =ö, paired conjunctions, yā, valī and discourse particles.

### Verbal morphology and constructions

- Present/Past stem architecture (§§3.13–3.13.1.4, pp.144–152), predictable and unpredictable stem pairs, prefix-conditioned morphophonology, causative/transitivizing -in-/-ān-, and sparsely attested passive -ir-/-yā-.
- Complex verbs (§§3.13.2–3.13.2.2, pp.152–157): nominal components with light verbs, inflection, optional bi-, and postverbal particles. Corpus examples are distinguished from Fattah secondary citations and other Southern Kurdish comparisons.
- Modal and negative prefixes (§§3.13.3–3.13.4, pp.157–159): ma-/m-, bi-/b-, ni-ma-, na-/n-, and the distribution of =a; unsupported forms are excluded.
- Personal endings (§3.13.5, pp.159–162): neutral alignment, Present, Imperative/Prohibitive and Past ending sets, allomorphy and clitic-conditioned final -t.
- Present-stem finite constructions (§§3.13.6.1–3.13.6.3, pp.162–168): Present Indicative, Present Subjunctive, Imperative and Prohibitive, irregular 'go'/'have', negation and intervening clitics.
- Past-stem finite constructions (§3.13.7, pp.169–173): Preterite and na- negation; Laki–Kermanshahi ma-Imperfect; Past Subjunctive evidence limits preserved.
- Present Perfect and Pluperfect (§§3.13.8.1–3.13.8.2, pp.173–176): source paradigms and uncertainties in clitic copula forms retained.
- Infinitive and Past Participle (§3.13.9, pp.176–177): -(i)n formation, nominal behaviour, secondary-source suffix patterns and low-attestation cautions.
- Verbal-system summary, copula and existential constructions (§§3.13.10–3.13.11.3, pp.178–188): Present/Past clitic copula, negative copula, qualified bīn forms and hā- locative-existential patterns.
- Progressive/periphrastic constructions (§3.13.12, pp.189–190): Imperfect functions, present/past auxiliary combinations, har and other qualified constructions.
- Modality (§3.13.13, pp.190–193): possibility, ability, volition, obligation and letting/hortative constructions, with source limits retained.
- Physical, mental and emotional states (§3.13.14, pp.193–195; §3.3.2 p.100): Experiencer clitics and state predicates; comparative Češin evidence is not imported into Harsini.
- Syntax (§3.14, pp.195–212): coordination, parataxis, complementizer ki and variants, complement/relative/adverbial/conditional clauses; ambiguous examples and secondary citations remain qualified.
- Argument structure, alignment and information structure (§§2.2–2.3, 3.3.2, 3.4 and relevant verbal sections): agreement, optional overt pronouns, dislocation, object/oblique pronouns, Experiencer clitics and tense-sensitive alignment. No blanket SOV claim is asserted.

### Nominal derivation supplementary strand

The separate lesson-theme records 671–695 cover suffixes/prefixes and nominal derivation, including -dā(n), -(i)ssān, hām-, -gar, -čī, -(a)vān, -ar/-ān, -(y)atī, -āna, -akī, -man, -sān, -ānī, -wāna/-wānik, plus review, productivity, semantic grouping, derivation vs. inflection, noun structure, base+suffix analysis, category change and synchronic/diachronic distinctions. These are supplementary teaching/research IDs only; do not treat them as the approved Course 2 sequence.

### Course 2 sequence reconciliation

Two recovered historical records conflict for lessons 35–40:
- The 2026-11-28 closeout snapshot records complement/adverbial/conditional clauses, word formation, conversion and compounds.
- The 2026-12-06 continuation checkpoint records Past Subjunctive, Present Perfect, Pluperfect, Infinitive/Past Participle, verbal-system summary and coordination.

Both are preserved in the project register. The 24-theme syllabus-to-evidence map is a proposal, not approved numbering or proof of completed learner lessons.

## 5. Corpus access and evidence limitations

- The Bamberg metadata record lists seven Harsini recordings/texts associated with Harsin (2014); the legacy record and replacement DOI metadata have been located.
- The legacy PDF preview did not load document content (0%); direct download failed in the recorded retrieval attempts.
- The replacement DOI metadata hub was identified but the corpus files were not retrieved.
- No corpus audio has been listened to, no local checksums verified, and no new word-order counts or corpus annotation performed.
- The University of Bamberg support contact `fdm@uni-bamberg.de` was identified; no email has been sent.
- Therefore, source-book examples may be book-verified but must not be labelled corpus-verified unless a future independent check is completed.

## 6. Core bibliography and source links

1. Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. Bamberg Studies in Kurdish Linguistics 2. University of Bamberg Press. DOI: https://doi.org/10.20378/irb-51703. Official record: https://unora.unior.it/handle/11574/204065.
2. Geravand, Karimi Doostan, Gholami & Varzandeh. 2021. “Phonological System of Laki Dialect in Kouhdasht: A Survey.” *Journal of Iranian Dialects & Linguistics* 5(2):295–314. Current full text access is not confirmed; abstract-only claims must remain provisional.
3. Fattah. 2000. Cited secondarily by Belelli for selected Harsini grammatical/phonological examples. Do not imply direct inspection of Fattah unless a separate copy is consulted.
4. Bamberg Harsini corpus metadata: https://fd-repo.uni-bamberg.de/records/gwpts-v7x40. Replacement DOI: https://doi.org/10.48564/unibafd-5ny05-56352. File access remains unverified.

## 7. Repository safety and publication checklist

- [x] Archive the research and progress state in a dated repository document.
- [x] Keep changes on the feature branch.
- [x] Preserve the no-publication rule for incomplete lessons.
- [ ] Recover original Course 1 learner-facing Laki lesson texts and reconcile the 25-topic preparatory record.
- [ ] Resolve Course 2 lessons 35–40 numbering only after original source recovery.
- [ ] Inspect source page images for exact stress-marked examples and distinctive stress pairs.
- [ ] Retrieve and inspect Bamberg corpus PDF/audio; verify checksums and corpus locators before claiming corpus verification.
- [ ] Complete qualified Harsini speaker review.
- [ ] Draft learner-facing lesson texts in Laki (not Sorani research prose).
- [ ] Build/test learner pages and progression metadata only after the above gates.
- [ ] Obtain explicit user approval before merging PR #144 or publishing to `main`.

## 8. Next recommended work

1. Inspect Belelli (2021) printed pp.69–70 and transcribe exact stress-marked examples and distinctive pairs with locators/glosses.
2. Complete source-backed exercises for Course 1 pilots 07–08 only after exact examples are verified.
3. Continue the Course 1 evidence map without treating the pilots as finished learner lessons.
4. Keep Course 2 Harsini research audits organized by source section, and only then turn reviewed material into Laki-language teaching text.

---
**Archive integrity note:** This file is a consolidated human-readable snapshot. The authoritative evolving register remains `laki/curriculum-status.json`; individual research files remain the detailed source records. This archive does not replace them.


## 9. Continuation addendum — Lesson 09 (2026-12-13)

A teacher-facing Course 1 Lesson 09 pilot was added: `laki/research-drafts/Course1_Lesson09_Harsini_T_Epenthesis_Pilot_2026-12-13.md`. It documents the Harsini /t/ segment described in Belelli (2021) §2.5.2, pp.67–68, in the environment of a 2SG imperative ending in /a, ā/ plus a bound pronoun/clitic. It preserves the sole cited example `bi-ka-t=ā!`, the gloss ‘défais!, ouvre! [unpack!, open!]’, and the attribution to Fattah (2000:460) as a secondary citation. Belelli's competing epenthesis and analogy explanations are both retained. No further examples, paradigm, corpus-attestation claim or learner-facing exercise was invented. The printed page image and qualified Harsini speaker review remain pending. The manifest now registers this ninth teacher-facing pilot; none is a completed learner-facing Laki lesson.

**Lesson 09 commit:** `bb7cfe4d73eb152a8aac572d238043529c6b5423`.


## 10. Continuation addendum — source examples verified for Lessons 07–09 (2026-12-13)

An alternate indexed full-text copy of Belelli (2021) made printed pp.67–70 accessible after the official repository PDF endpoint failed in this session. The source text was cross-checked against the book's page numbers and section numbering. This is a book-text verification; it is **not** an independent check of the separate Bamberg corpus audio or PDF transcripts.

### Lesson 07 — /n/ insertion or retention

Belelli §2.5.2, pp.67–68, examples (17)–(19):
- `tö-n=īž=a ma-xw-e` ‘He’s going to eat you as well’ [4:151].
- `mi va-n=ī movāzibat bi-ka-m` ‘I would take care of it’ [2:58].
- `har si-n=īš kwiř=in` ‘all three, well, are boys’ [laki_conv_1, 3:20].

The author says /n/ is inserted (or perhaps retained in the case of personal pronouns) to break a vowel sequence after suffixation of certain personal pronouns, prepositions and occasionally numerals. The source gloss label `EU?` is retained; its expansion must be checked against the abbreviation list before teaching. This supersedes the earlier archive statement that the examples were not transcribed.

### Lesson 08 — lexical, morphological and verbal stress

Belelli §2.6, pp.69–70, examples now recorded in the Lesson 08 addendum:
- lexical examples: `nizī́k`, `bowá`, `mamá`; initial-stressed `yáʕnī`, `válī`, `báɫe`; vocatives `bā́bā`, `ā́qā`; compound `qwirā̀n.xwán`.
- stress-attracting suffixes: `-a/-ka`, `-al`, `-tir/-tirīn`, nominal `tir`, and ordinal `-im/-om`; examples include `kwiř-á`, `dit-ál`, `bàdmaza-tír`, `dit-tír`, `döwím`.
- distinctive stress pairs: `kirdín` ‘to do’ vs. `kírdin` ‘they did’; `badbaxtī́` ‘misfortune’ vs. `badbáxtī` ‘you are miserable’; `kārī́` ‘hard-working’ vs. `kā́rī` ‘a job’.
- verbal stress is construction-sensitive: `ma-` and `bi-` are generally unstressed in their described uses; `ni-` usually attracts stress; `na-` is not reported to attract stress in subjunctive forms; `bi-` and `na-` may be stressed in imperatives; Preterite, Perfect and Pluperfect have distinct patterns.

**Unresolved transcription:** searchable text copies disagree on the exact accent/segmentation of the negative Imperfect example for ‘I wasn’t doing’. The Lesson 08 file deliberately omits a normalized token pending printed-page image verification. Do not copy a guessed form into learner material.

### Lesson 09 — /t/ and the competing analogical account

Belelli §2.5.2, pp.67–68, examples (14)–(16):
- 2SG Imperative: `bi-ka-t=ā!`, attributed to Fattah (2000:460), ‘défais!, ouvre! [unpack!, open!]’.
- Further verbal forms cited in support of a possible analogy: `bi-xw-et=e`, `bi-kwiš-et=e` in [2:15]; and `na-firut=üt=e` [laki_conv_1, 31:24–31:25].

These latter forms illustrate final /t/ in verbal agreement/copula contexts; they are not further tokens of the exact 2SG imperative hiatus environment. The author leaves open whether the /t/ in `bi-ka-t=ā!` is epenthetic or analogical. Do not collapse these into one uniform /t/-insertion paradigm.

### Repository updates and evidence boundary

The three lesson pilots and the curriculum manifest have been updated with the examples and qualifications above. All remain teacher-facing research scaffolds. No new learner-facing Laki prose, corpus audio claim, or publication was created. The feature branch remains the only target; `main`, the live lesson index and PR #144 were not changed or merged.

**Key sources:** Belelli 2021, §2.5.2, pp.67–68; §2.6, pp.69–70. Official record: https://unora.unior.it/handle/11574/204065. Alternate indexed text used for retrieval: https://www.kurdipedia.org/files/books/2024/607287.PDF#page=90.


## 11. Continuation addendum — gloss clarification and formative tasks (2026-12-13)

The full book PDF is now accessible as a 538-page searchable document. Relevant sections were checked at printed pp.67–70 and p.94, and the abbreviation table at p.xiv.

### New clarification for Lesson 07

The abbreviation table defines `EU` as “euphonic”; `EU?` marks the author's uncertainty about that gloss/analysis. Section 3.3.1 p.94 explains that 1SG and 2SG independent pronouns may have optional final /n/, most frequently realized without it except before another morphological element. The source gives `tön=īž=a` there, corresponding to example (17) `tö-n=īž=a` in §2.5.2. The two notations must remain source-specific and must not be normalized into one form. This refines the earlier lesson note: example (17) relates to optional final /n/ on the 2SG pronoun; examples (18) and (19) show /n/ in a preposition and numeral environment.

Source-grounded teacher tasks were added: identify the host category in examples (17)–(19), interpret `EU?`, and explain why the pattern is not a universal hiatus rule.

### New clarification for Lesson 08

The full PDF text resolves the negative Imperfect example as `nīmakirdìm` ‘I wasn’t doing’; the earlier searchable copies were incomplete/inconsistent. It also confirms `bixwé` ‘he/she/it would eat’ and `xaft=ǘ` ‘he had slept’. The source distinguishes stress patterns by construction: indicative `ma-`, subjunctive `bi-`, negative `ni-`, subjunctive negative `na-`, Imperative, Preterite, Perfect and Pluperfect. A blanket rule about verbal prefixes would be inaccurate.

Source-grounded teacher tasks now cover distinctive stress pairs, stress-bearing suffix/prefix/clitic positions and correction of the overgeneralization that all prefixes are unstressed.

### New clarification for Lesson 09

A classification task now distinguishes the 2SG Imperative example `bi-ka-t=ā!` from the agreement/copula forms `bi-xw-et=e`, `bi-kwiš-et=e` and `na-firut=üt=e`, which motivate the possible analogical account but are not tokens of the same imperative environment.

### Repository state

All three research-draft files were updated and fetched back for verification. The curriculum manifest and this archive are to be updated in the same continuation pass. These are source-based teacher exercises, not learner-facing Laki prose. No audio or independent corpus recording has been checked; no draft has been published or added to the live lesson index.

**Source:** Belelli 2021, §2.5.2 pp.67–68; §2.6 pp.69–70; §3.3.1 p.94; abbreviation table p.xiv. Searchable PDF: https://www.kurdipedia.org/files/books/2024/607287.PDF.


## 12. Continuation addendum — page-level work on Lessons 05–08 (2026-12-13)

### Lesson 05 — short central /i/ deletion

The full searchable PDF text confirms §2.5.3, printed p.68, examples (20)–(23). The complete example (21) includes `tö hawās=(i)t=a` [`haˈwɑːsta`] followed by `darpeykar-il-a bu`; the earlier summary table had abbreviated the sentence. The four complete examples, glosses, phonetic transcriptions and locators are now recorded in the Lesson 05 file. Teacher-copy tasks test the optional vowel notation, the unstressed interconsonantal environment, and the need to preserve the full example context. The source says the short central /i/ is usually deleted, not invariably deleted.

### Lesson 06 — conditioned vowel coarticulation/coalescence

The full searchable PDF text confirms §2.5.1, printed pp.63–67, examples (1)–(13). A page-level map now connects each of the summarized environments to source examples, including:
- V (except /ī/) + /ī/ → /Vy/;
- /ī/ + /ī/ → /ī/, with possible extra-long realization;
- /a/ + /e/ → /e/ and /a/ + /a/ → /a/;
- /a/ + /y/ → /ey/;
- /a, i/ + /w(i)/ → /öw/ and /a/ + /w(u)/ → /ow/ in specified prefix/stem environments;
- /a/ + /wī/ → /öü/ in the specified prefix/stem environment.

Examples, reconstructed-form asterisks, phonetic brackets and the source's question mark in example (13) are retained. Teacher-copy exercises match pattern to example, distinguish reconstructed from phonetic notation and prevent use of the table as an orthographic conversion chart.

### Correction to Lesson 08 stress token

A final line-level check of printed p.70 corrects the negative Imperfect example to `nímakirdìm` ‘I wasn’t doing’ (not `nīmakirdìm`). The source's stress mark is on the initial `í`; retain the continuous source token. The same page confirms `bixwé` and `xaft=ǘ`.

### Repository state and limitations

Lesson 05 and Lesson 06 were updated with page-level example maps and source-grounded teacher tasks. Lesson 08 was corrected to the exact negative Imperfect token. All drafts remain teacher-facing and are not learner-ready Laki prose. The book's searchable text has been checked; the separate corpus PDF/audio and speaker pronunciation have not been independently checked.

**Source:** Belelli 2021, §2.5.1 pp.63–67; §2.5.3 p.68; §2.6 p.70. Searchable PDF: https://www.kurdipedia.org/files/books/2024/607287.PDF.


## 13. Source-transcription reconciliation after page-image review (2026-12-13)

Printed page images for Belelli 2021 pp.63–70 were inspected. The images confirm layout, example order and surrounding text, but several small IPA and acute-accent glyphs are not reliably distinguishable at the rendered resolution. Therefore, the searchable full-PDF text is retained as the controlling exact transcription wherever image glyphs are ambiguous.

### Lesson 06 correction

Exact IPA for examples (8)–(13) was reconciled with the PDF text extraction: `[møwˈriː]`, `[ˈbøwrɘɾeː]`, `[ˈnøwti]`, `[now]`, `[møɥ'nɘn]`, and `['nøɥniːtɘn]`. The prior visually inferred alternatives were discarded. Asterisks, parentheses and the question mark in example (13) remain unchanged.

### Lesson 08 correction

The exact stress-marked forms are retained as in the searchable PDF: `bowá`, `báɫe`, `bíka!`, `badbaxtī́`, and `kārī́`. The source says both `bi-` and `na-` may carry stress in Imperative forms. A prior attempt to infer different accent positions from the low-resolution screenshot was unreliable and has been withdrawn. The Lesson 08 teacher key continues to classify the source's `bíka!` and `náka!` examples as the two imperative prefix-stress possibilities.

This correction supersedes the earlier visual-reading interpretation in the continuation notes. No change was made to the primary source forms in Lessons 05, 07 or 09. The full searchable PDF text remains the exact transcription authority when the rendered page image is ambiguous.

**Source:** Belelli 2021, printed pp.63–70; full searchable PDF https://www.kurdipedia.org/files/books/2024/607287.PDF.


## 14. Checklist completion record (2026-12-13)

The printed-page image check gates in the Lesson 05 and Lesson 06 research pilots have been marked complete after retrieving the page images for Belelli 2021 pp.63–68. Lesson 05 now records the p.68 image/text cross-check; Lesson 06 records the pp.63–66 image check and the rule that searchable PDF text controls ambiguous IPA glyphs. The remaining speaker-review, corpus cross-check, learner-prose and publication gates remain open.

Latest checklist commits:
- Lesson 05: `a935d98971eca1ab2246a218a26c9a29de81073b`
- Lesson 06: `f609f638a229b46da170e892cd6333227868bc9e`

No learner-facing lesson was published; no change to `main` or the live lesson index.


## 15. Course 1 Lessons 01–04 printed-page image review (2026-12-13)

The following source pages were inspected as PDF page images and compared with the research pilots:

- **Lesson 01:** Belelli §2.2.2, printed p.58. The page confirms the “minimal or near-minimal pairs” wording and the selected vowel contrast examples. Do not upgrade the source's wording to claim every pair is strictly minimal. Commit: `8df940901f3563a34d19583fdf5bbc9770a98fc3`.
- **Lesson 02:** Table 5 and vowel descriptions on printed pp.54–57. The images confirm the nine-member core inventory, two marginal loanword vowel sounds, and the author's cautions about vowel length/timbre, /ī/ and /e/, /ü/ distribution, and /i/ instability. Commit: `a739af9dabb37c90d9b93ed92760f2d8e8a6407d`.
- **Lesson 03:** Table 4 and printed pp.39–40. The images confirm the 24-item consonant list, two semivowels, three marginal items and the uncertain phonemic status of /ŋ, ɫ, ř/. The detailed allophone review on pp.41–50 remains open. Commit: `89914140285e8cae4460df6c2c72eb8838dfd0ae`.
- **Lesson 04:** Table 6 and printed pp.60–62. The page images confirm the six basic templates, frequency of CV/CVC, and marginal examples: `deyšt` ‘outside’ (CVCCC), `pyā` ‘man’ (CCV), `xwor` ‘down’ (CCVC), and `gwirg` ‘wolf’ (CCVCC). These examples have been added to the pilot. Commit: `9b054a0c4da74a956f6b631fcf8d854e4a5227b6`.

These are source-page checks only. They do not replace qualified Harsini speaker review, audio/corpus verification, or final Laki-language drafting. Lesson 03's pp.41–50 detailed realizations are not marked complete. No pilot was added to the live lesson index; no change to `main` or publication.


## 16. Lesson 03 detailed consonant page-image audit (2026-12-13)

Printed pp.41–50 of Belelli (2021), §§2.1.1–2.1.3, were inspected as page images. The Lesson 03 pilot now contains a page-by-page evidence map for /ʔ/, stops/affricates, fricatives, nasals, laterals, vibrants, semivowels, consonant contrast examples and comparative remarks. The map explicitly preserves:

- /ŋ/ as uncertain and potentially a predictable allophone of /n/ before homorganic velars and in /ng/ sequences;
- /ɫ/ and /ř/ as having uncertain phonemic status;
- marginal /ʔ, ġ, ʕ/ as distinct from the uncertain items;
- conditioned /b/ lenition and =īš/=īž alternation;
- the author's qualification that initial /x/ to /h/ weakening is less developed in primary Harsini evidence than some earlier accounts suggest;
- the “minimal or near-minimal” wording for the consonant contrast list.

Lesson 03 page-image audit commit: `2e81e119a20803f1c217ed9601e3df3ee03c4b9a`.

This completes the page-image check of the cited Chapter 2 consonant section pp.39–50 for the Lesson 03 pilot. It does not complete speaker review, corpus/audio validation, or learner-facing Laki drafting.

 
## 17. Course 1 Lessons 01–09 evidence matrix and record reconciliation (2026-12-13)

Created `laki/research-drafts/Course1_Lessons01-09_SourceEvidence_Matrix_2026-12-13.md` (commit `3df3b1d5622b3ffdb5d2a4b11f5c021be4564100`). The matrix explicitly separates book-text verification, page-image inspection, independent corpus/audio verification and qualified speaker review. It records lesson-by-lesson source sections/pages and does not infer completion of one verification type from another.

### Corrections to superseded notes

- Lesson 01: removed an outdated sentence saying screenshot-level page-image verification remained outstanding; selected contrast examples on printed p.58 were already image-checked. Corpus and speaker review remain pending.
- Lesson 04: marked the Table 6 / pp.60–62 image-check gate complete, matching the prior verified work and archive record.
- Lesson 07: clarified that the original evidence-gate/no-examples statements were superseded by the full searchable-book transcription in §§9–12. The examples and teacher tasks are book-text checked, not independently corpus/audio or page-image checked.
- Lesson 09: clarified that pp.67–68 searchable text is checked, but page images are still pending; the imperative example remains a secondary citation to Fattah (2000:460) as reported by Belelli, not a corpus-verified token.

### Matrix snapshot

- Lessons 01–05: source text and relevant page-image checks complete, with scope limited to the pages/examples specified in the matrix.
- Lesson 06: source text complete; page-image check partial (pp.63–66 recorded; p.67 image check not recorded).
- Lesson 07: source text complete; page-image, corpus/audio and speaker checks pending.
- Lesson 08: source text complete; page images inspected for context, but small acute-accent glyphs remain ambiguous; searchable text controls exact accent marks.
- Lesson 09: source text complete; page-image, corpus/audio and speaker checks pending.
- Independent corpus/audio verification and qualified Harsini speaker review remain pending across all nine pilots.

All nine pilots remain teacher-facing research scaffolds. No learner-facing Laki prose has been approved; no pilot was added to the live lesson index; no change to `main`, production data or PR merge.



## 18. Printed-page image audit — Lessons 06, 07 and 09 (2026-12-13)

Reopened the complete Belelli (2021) PDF and inspected the printed page images for pp.66–68 (PDF pages 86–88).

### Lesson 06 — vowel coalescence
- Printed p.66 image checked. It displays the final examples (9)–(13), the /a/ + /wī/ → /öü/ discussion, and the author's explicit caution that some vowel coarticulation/coalescence phenomena complicate transcription and require further research.
- The printed p.67 image begins §2.5.2 Epenthesis; it is not additional Lesson 06 vowel-coalescence evidence. Therefore the matrix now records Lesson 06 page-image coverage as pp.63–66, not pp.63–67.

### Lesson 07 — /n/ insertion or retention
- Printed pp.67–68 images checked.
- Page 67 visually confirms the /n/ discussion and example (17), “tö-n=īž=a ma-xw-e”.
- Page 68 visually confirms examples (18) “mi va-n=ī movāzibat bi-ka-m” and (19) “har si-n=īš kwiř=in”.
- The source explicitly leaves open insertion vs possible retention for personal pronouns. Do not turn this into a universal hiatus rule.
- The pilot now records the image check in §13. Independent corpus/audio and speaker review remain pending.

### Lesson 09 — /t/ in the 2SG imperative environment
- Printed p.67 image checked.
- Image confirms the stated environment, example (14) “bi-ka-t=ā!”, its gloss and the attribution to Fattah (2000:460).
- The same page visually confirms that Belelli presents both a possible epenthesis analysis and a possible analogy to final /t/ in agreement/copula forms. Examples (15)–(16) support the analogical possibility; they are not more tokens of the exact 2SG imperative environment.
- The pilot now records the image check in §11. The imperative form remains secondary-source evidence, not an independently corpus-verified token.

### Matrix update and remaining gates
Updated laki/research-drafts/Course1_Lessons01-09_SourceEvidence_Matrix_2026-12-13.md (commit 93c89dd52d54ea9ac59a1dc6b19673b2cdf0edfd) to record:
- Lesson 06 page-image check complete for pp.63–66; p.67 starts the next section.
- Lesson 07 page-image check complete for pp.67–68.
- Lesson 09 page-image check complete for p.67.

Independent corpus/audio verification and qualified Harsini speaker review remain pending across all nine pilots. Learner-facing Laki prose and publication remain blocked. No pilot was added to lessons/index.json; main, production data and PR merge remain untouched.



**Matrix row correction:** The Lesson 09 row was subsequently corrected in commit `17f0d25dba0b57dfd103a123a4fd977d16d873e4` to mark the printed p.67 image check complete. The Lesson 09 page image verifies the source's presentation but does not convert the Fattah-cited example into an independently corpus-attested token.


## 19. Official Harsini corpus access route identified (2026-12-13)

The University of Bamberg FD-Repo record for “The Laki variety of Harsin” was reopened and its file manifest inspected: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69 (DOI 10.48564/unibafd-53x0k-zxv69). It explicitly lists:
- laki-harsin_all-texts.pdf — 1.4 MB, transcription PDF; listed MD5 c24f6468370b2204cfe4fd5a48f1722b.
- laki-harsin_audio-files.zip — 514.0 MB, WAV audio archive; listed MD5 04e40f0909c669c787340b944cc41f5c.
- laki-harsin_corpus-overview.pdf — 132.2 kB; listed MD5 509d35231cc04a212007f17972550160.

The record describes a selection of seven Harsini texts recorded in Harsin in January–February 2014. This corrects the earlier operational note that the files could not be located: the official repository manifest and download controls are present. However, the PDF and audio ZIP have **not** yet been successfully downloaded into the project workspace or independently inspected in this work session. Therefore no corpus locator, transcription or audio has been marked verified. The direct repository file download endpoint was not retrievable through the current tools; the official record page remains the reliable acquisition route. Do not claim MD5 verification.

The newer University of Bamberg data hub also lists the Laki resource under replacement DOI 10.48564/unibafd-5ny05-56352; preserve the legacy record DOI above as the currently inspected file-manifest reference until the new record is successfully resolved.



## 17. Printed-page image audit — pp.67–68 (2026-12-13)

A fresh visual inspection of the primary-source PDF page images was completed for printed pp.67–68 (Belelli 2021). The existing Lesson 07 and Lesson 09 image-check statuses are confirmed:

- **Lesson 09 / p.67 / example (14):** `bi-ka-t=ā!` and its gloss are visible; the example is attributed to Fattah (2000:460). Belelli leaves open an epenthetic vs. analogical account of /t/. Examples (15)–(16) are contextual analogy evidence, not further instances of the exact 2SG imperative pattern.
- **Lesson 07 / pp.67–68 / examples (17)–(19):** forms, glosses and printed corpus locators are visible. The source explicitly qualifies the analysis as /n/ insertion, or perhaps retention in personal pronouns, after certain suffixation contexts. Footnote 99 contrasts Harsini /t/ with /r/ in many Southern Kurdish varieties; do not generalize this as a pan-Laki rule.
- **Lesson 05 / p.68 / examples (20)–(23):** the short /i/ deletion examples are also visible and consistent with the separate Lesson 05 audit.
- **Lesson 06 correction:** §2.5.1 vowel coalescence is documented on pp.63–66. Printed p.67 starts §2.5.2 *Epenthesis*, so p.67 is not a pending image-check for Lesson 06.

This is page-image verification, not independent corpus/audio validation. No corpus file was downloaded or listened to in this audit, and qualified Harsini speaker review remains pending. The Course 1 evidence matrix was updated to remove the obsolete Lesson 06 p.67 gate.


## 18. Harsini corpus repository access reconciliation (2026-12-13)

The University of Bamberg's current language-resource hub lists the Harsini corpus under DOI `10.48564/unibafd-5ny05-56352`. The legacy FD-Repo item remains indexed at `https://fd-repo.uni-bamberg.de/records/53x0k-zxv69` and visibly lists:

- `laki-harsin_all-texts.pdf` — 1.4 MB; published MD5 `c24f6468370b2204cfe4fd5a48f1722b`.
- `laki-harsin_audio-files.zip` — 514.0 MB; published MD5 `04e40f0909c669c787340b944cc41f5c`.
- `laki-harsin_corpus-overview.pdf` — 132.2 kB; published MD5 `509d35231cc04a212007f17972550160`.

The record describes seven Harsini texts recorded in Harsin during 2014. The current hub lists the new DOI, while the accessible legacy page still exposes the files and old DOI. In this session, the transcription-PDF download attempt failed. No corpus file was saved, no checksum independently verified, and no audio listened to. The corpus/audio gate therefore remains pending. Next access route: contact the repository support at `fdm@uni-bamberg.de` or use the official hub DOI from a browser session that can resolve the current repository record. No email has been sent.


## 19. Corpus access correspondence draft (2026-12-13)

Created `laki/research-drafts/Bamberg_Harsini_Corpus_Access_Request_Draft_2026-12-13.md`, an English draft to `fdm@uni-bamberg.de`. It asks the repository team to confirm the canonical DOI, current download location/access conditions for the transcription PDF and WAV archive, and preferred corpus citation. **The message is a draft only and has not been sent.** No contact with the university has been made.


## 20. Harsini speaker review protocol for Course 1 (2026-12-13)

Created `laki/research-drafts/Course1_Harsini_Speaker_Review_Protocol_2026-12-13.md`. This is a review instrument, not evidence that a speaker has reviewed the material. It defines a five-outcome rating scale (confirmed / variation / uncertain / disagreement / not applicable), a per-example record, and separate review tasks for Lessons 01–09. It requires preserving Belelli's source form, source IPA, speaker's own form and proposed Avasin educational spelling as distinct layers; keeping Harsini separate from other Laki varieties; recording uncertainty; and obtaining informed permission before recording or quoting a reviewer. No reviewer has been recruited or contacted, and no review has been performed.


## 21. Itemized Harsini speaker elicitation sheet — Lessons 01–03 (2026-12-13)

Created `laki/research-drafts/Course1_Lessons01-03_Harsini_Speaker_Elicitation_Sheet_2026-12-13.md`. The worksheet itemizes the six selected Lesson 01 vowel contrasts and two additional source contrasts, notes the additional `sī` source entry, provides a blank nine-vowel elicitation table for Lesson 02, and separates Lesson 03's 24 consonants, two semivowels, three marginal phonemes and three uncertain-status consonants. It also gives contextual pronunciation prompts and a per-item response log. It contains no fabricated speaker responses and does not claim that a speaker has been contacted or that corpus audio has been checked.


## 22. Itemized Harsini speaker elicitation sheet — Lessons 04–06 (2026-12-13)

Created `laki/research-drafts/Course1_Lessons04-06_Harsini_Speaker_Elicitation_Sheet_2026-12-13.md`. The worksheet captures all six basic syllable patterns and four marginal semivowel-related patterns from Lesson 04, the four complete short-/i/-deletion examples and contextual prompts from Lesson 05, and the source example map (1)–(13) for vowel coalescence from Lesson 06. It explicitly preserves source notation, reconstructed-form asterisks, optional segments, phonetic brackets, question marks, and the distinction between source forms and spontaneous speaker forms. It contains no speaker responses; no speaker has been recruited or contacted and corpus audio remains unverified.


## 23. Itemized Harsini speaker elicitation sheet — Lessons 07–09 (2026-12-13)

Created `laki/research-drafts/Course1_Lessons07-09_Harsini_Speaker_Elicitation_Sheet_2026-12-13.md`. The worksheet captures the three /n/ examples and the optional-pronoun cross-reference (preserving `tön=īž=a` in §3.3.1 versus `tö-n=īž=a` in §2.5.2), the lexical/morphological/clitic/verbal stress examples and three distinctive stress pairs, and the /t/ imperative example plus separate analogical-support forms. The /t/ item is clearly attributed secondarily to Fattah (2000:460); the other forms are not misrepresented as more imperative tokens. No speaker responses are present; no speaker has been contacted; corpus text/audio verification remains outstanding.


## 24. Course 1 Harsini fieldwork master pack (2026-12-13)

Created `laki/research-drafts/Course1_Harsini_Fieldwork_Master_Pack_2026-12-13.md`. This is a coordination document linking the review protocol and all three detailed elicitation sheets for Lessons 01–09. It adds a lesson coverage checklist, reviewer intake/consent record, unchanged A–E rating scale, suggested session sequence, per-item master log, release gates, and explicit outstanding-evidence statements. It does not claim that a reviewer has been recruited, that fieldwork has occurred, or that corpus audio has been checked.


## 25. Harsini corpus and speaker outreach pack (2026-12-13)

Created `laki/research-drafts/Harsini_Corpus_and_Speaker_Outreach_Pack_2026-12-13.md`. It contains two repository email drafts using the previously recorded Bamberg support contacts, a voluntary Harsini speaker recruitment notice, a short direct invitation, first-contact safeguards and an empty contact log. It explicitly states that no message has been sent, no speaker contacted or recruited, no consent obtained, and no corpus files verified. The pack does not invent an author email or promise compensation.


## 26. Course 1 Lessons 01–09 evidence status audit (2026-12-13)

Created `laki/research-drafts/Course1_Lessons01-09_Evidence_Status_Audit_2026-12-13.md`. The audit maps all nine Harsini pilots to Belelli (2021) sections/pages and records which book-text/page-image checks are already documented, what each source supports, and what remains unverified. It explicitly separates book evidence, page-image inspection, speaker review, corpus/audio verification and editorial proposals. It preserves critical distinctions for Lessons 01, 02–03, 04–09, including minimal/near-minimal wording, Harsini/Kuhdasht separation, uncertain phonemic status, marginal syllable patterns, non-categorical /i/ deletion, provisional coalescence notation, the two distinct /n/ forms, stress transcription limits, and the secondary Fattah citation for the /t/ imperative. It does not claim speaker review, corpus access, corpus timecodes, Fattah consultation or learner-facing approval.


## 27. Cross-file transcription and evidence-note reconciliation — Lessons 08–09 (2026-12-13)

Re-fetched the nine Lesson 01–09 pilot files and the existing evidence audit from the active feature branch. A targeted consistency pass found two stale editorial notes and corrected them:

- Lesson 08: the earlier “not …” comparisons for `bixwé` and `xaft=ǘ` repeated the same strings and were not real alternative readings. Those misleading comparisons are withdrawn. The note now states the source forms directly. The `nímakirdìm` acute-accent mark remains controlled by searchable PDF text because the page-image glyph is too small to distinguish reliably; page-image inspection is not falsely described as a definitive accent reading.
- Lesson 09: an early evidence note still said the printed p.67 image had not been checked, contradicting the later verification section. The stale note is reconciled: searchable pp.67–68 text checked; printed p.67 image checked; `bi-ka-t=ā!` remains a secondary citation via Belelli to Fattah (2000:460), not an independently corpus-verified token.

The Lesson 07 distinction remains unchanged: `tön=īž=a` in §3.3.1 and `tö-n=īž=a` in §2.5.2 are retained in their respective source contexts. No learner-facing Laki text was created. No speaker review or independent corpus/audio verification was performed. Changes are confined to the active feature branch; main and PR merge/publish state were not changed.


## 28. Cross-sheet source-notation consistency — Lessons 04–06 (2026-12-13)

Re-fetched the three detailed speaker elicitation sheets, master fieldwork pack, review protocol and nine-lesson evidence audit. A focused comparison found one source-notation omission in the Lessons 04–06 worksheet: the focused row for reconstructed form `*na-wīn-ītin?` had dropped the source's question mark, although the full pattern-map row retained it and the worksheet instructions explicitly require preserving question marks. The focused row has now been corrected to `*na-wīn-ītin?`.

The other reviewed high-risk distinctions remain intact: Lesson 07 retains `tö-n=īž=a` and `tön=īž=a` in their respective source contexts; Lesson 08 retains searchable-text stress forms including `nímakirdìm`, `bixwé`, and `xaft=ǘ`; Lesson 09 keeps `bi-ka-t=ā!` as a secondary citation via Belelli to Fattah (2000:460). The three sheets remain blank; no speaker responses or consent records exist. No learner-facing Laki prose was created and no release status was advanced.


## 29. Reusable speaker item response form — Lessons 01–09 (2026-12-13)

Created `laki/research-drafts/Course1_Harsini_Speaker_Item_Response_Form_2026-12-13.md`, a reusable print-ready form intended to be copied once per source item. It includes coded reviewer/session metadata, a consent matrix separating participation/audio storage/anonymized quotation/teaching use, verbatim source transcription fields, separate speaker production and interpretation fields, A–E outcome and confidence, recording/timecode traceability only when consented, editorial disposition and completion checks. It explicitly prohibits dialect inference from surname/origin, normalizing source notation, treating one speaker as a universal authority, or recording without consent. It cross-references the nine lesson-specific elicitation prompts and the review protocol.

The form is a blank instrument only. No reviewer has been recruited, no response or consent has been collected, and no recording has been made. No learner-facing Laki prose was created; no lesson release status changed. Work remains on the feature branch; main and merge/publish state remain untouched.


## 30. Cross-speaker comparison matrix (2026-12-13)

Created `laki/research-drafts/Course1_Harsini_CrossSpeaker_Comparison_Matrix_2026-12-13.md`. This blank analysis template links the individual response form to item-level comparison across coded speakers. It separates source forms/IPA from speaker productions and interpretations; defines non-numeric A–E comparison rules; provides a detailed per-item speaker table; tracks nine lesson-specific risk areas; records evidence gaps and editorial decisions; and includes release gates and privacy/data-handling safeguards. It explicitly prohibits majority-vote reasoning, treating one speaker as universal authority, mixing Harsini with other Laki varieties, or placing direct identifiers/private audio in the public repository.

No speaker data, consent, recordings or review results were added. This is a blank instrument only. No learner-facing lesson text was drafted or published. Feature branch only; main and merge state untouched.


## 31. Fieldwork consent-scope consistency audit (2026-12-13)

A cross-document audit compared the master pack, speaker review protocol, individual response form, three lesson elicitation sheets and cross-speaker matrix. It found that the response form separated five permission scopes (participation, audio recording, secure coded-audio storage, anonymized research-note quotation and anonymized teaching use), while the protocol and master intake/session instructions did not yet enumerate all five consistently. Updated the protocol and master pack to match the response form. The revised wording makes clear that permission for one purpose does not imply permission for another, and that direct contact details, if genuinely required, stay separately stored with restricted access.

This is a documentation consistency correction, not evidence that consent has been obtained. No reviewer has been recruited or contacted; no consent, response or recording exists. The forms remain blank. No learner-facing lesson text was drafted or published.


## 32. User-supplied Laki audio corpus pathway (2026-12-13)

Created `laki/research-drafts/User_Supplied_Laki_Audio_Corpus_Protocol_2026-12-13.md`. This establishes a research route for user-supplied songs, recitations, declamations and narration without making recruitment of a speaker a mandatory prerequisite. It defines evidence labels (direct audio observation, supplied transcript, published source, IPA analysis, morphological analysis, performance effect and unknown), metadata and consent handling, timestamped verbatim transcription, confidence ratings, genre/dialect safeguards, and privacy rules.

The first user-supplied MP3 was received in the conversation. Its previously reported technical properties are retained only as file metadata. No transcript, timestamped lexical token, IPA, dialect attribution, or linguistic rule has been verified from the recording. The audio binary, private path and identifying metadata were not added to the public repository. No permission for public redistribution is assumed.

Updated `laki/curriculum-status.json` with the audio-evidence policy and current sample status. Speaker recruitment is no longer a blanket blocker for supplied-audio research; however, no lesson is marked audio-verified until its actual tokens are checked against the recording. Song/recitation performance effects and the absence of spontaneous conversational data remain explicit limitations.

No learner-facing Laki lesson was published or added to the live lesson index. No changes to `main`, production data, or PR merge/publish state were made.


## 33. Audio segment ledger and release-gate consistency (2026-12-13)

Created `laki/research-drafts/User_Supplied_Laki_Audio_Segment_Ledger_Template_2026-12-13.md`, a blank timestamped evidence ledger for supplied songs, recitations, declamations and narration. It separates raw heard form, alternative hearing, IPA, segmentation, gloss, translation, phonological/morphological observation, performance caveat and confidence. It also separates permissions for analysis, secure storage, anonymous research quotation, teaching examples and public redistribution. No transcript or linguistic claim is pre-filled.

Audited the pathway rule against the Course 1 status note and archive publication gate. Removed the blanket requirement to recruit or obtain review from a speaker as a universal release prerequisite. Replaced it with evidence-specific review: source/page-image accuracy; direct supplied-audio token checks where usable; genre/performance qualification; variety attribution only where supported; learner-facing Laki editorial review; and reconciliation with the original lesson sequence. A lesson must still not be called audio-verified unless its relevant tokens were checked against the actual recording.

The first MP3 remains registered as received only. No verbatim transcript, IPA, lexical token, dialect attribution, or linguistic rule has been verified from it. The audio binary and private path remain outside the public repository. No learner-facing lesson was published; no change to `main`, production data, or PR merge state was made.


## 34. Audio transcription and annotation standard (2026-12-13)

Added `laki/research-drafts/Avasin_Laki_Audio_Transcription_Annotation_Standard_2026-12-13.md`. The standard requires parallel, non-collapsed layers for audio locator, raw hearing, published source transcription, IPA, morphological segmentation, gloss, literal translation, idiomatic translation, Avasin educational spelling and analyst notes. It defines uncertainty notation, performance-register observations, scoped variety attribution, independent confidence ratings, minimum token review and separate permissions for analysis, storage, quotation, teaching and redistribution.

The standard explicitly prohibits inferring phonemic vowel length from sung duration, deriving a dialect label from a filename or performer name alone, and treating one artistic token as a dialect-wide rule. It records the first MP3 as metadata-only: no verified transcript, IPA, lexical token, variety attribution or linguistic rule is asserted. The binary and private path remain outside the public repository.

Registered the standard in `laki/curriculum-status.json`. This is a research-process improvement only; it does not constitute audio transcription, lesson completion, learner-facing publication, or authorization to merge or publish the branch.


## 35. Next-gate contradiction correction (2026-12-13)

A cross-check of `laki/curriculum-status.json` found that the top-level `nextGate` still said speaker review remained required, despite the newer audio-evidence policy and the user's explicit statement that no speaker is available and that songs/recitations can be supplied. This was an inconsistent legacy instruction.

Updated `nextGate` to prioritize the user-supplied recording workflow: active-session file access, timestamped segmentation, verbatim hearing with uncertainty retained, and separate IPA/morphological/translation layers. Speaker recruitment is explicitly not required. The Bamberg Harsini corpus is now optional, variety-specific corroboration—not a prerequisite—and may only be used after access, checksum and permission checks. The gate preserves the distinction between performance-register audio evidence, learner-facing Laki prose, and original lesson-sequence recovery.

No new audio token was transcribed in this correction. The first supplied MP3 remains unverified at the linguistic level because its bytes were not available in the active runtime for listening/segmentation. No public audio or transcript was uploaded; no learner-facing lesson was published; `main` and PR merge state were not changed.


## 36. Harsini lesson evidence-audit gate aligned with supplied audio (2026-12-13)

The Course 1 Lessons 01–09 evidence audit still listed recruiting a self-identified Harsini speaker as a mandatory next verification step. This contradicted the user's stated available evidence (songs and recitations) and the user-supplied audio protocol. The audit was revised: timestamped supplied-audio analysis now takes the next place in the workflow; speaker review is optional corroboration where feasible, with separate consent. The audit explicitly retains performance-register limitations and prohibits variety-wide conclusions from a single performance or filename/artist attribution.

No new audio token, IPA form or dialect fact was added. The first supplied MP3 remains metadata-only pending actual audio access and listening. This is a workflow correction, not an evidence upgrade or lesson publication.


## 37. Manifest-wide active speaker-gate reconciliation (2026-12-13)

A broader recursive review of `laki/curriculum-status.json` found legacy active fields that still contradicted the supplied-audio policy even after the top-level `nextGate` correction. Updated the current `latestEvidenceAudit.remainingGates`, `integration.nextGate`, speaker protocol release wording, item-response form's next step, and active Lesson 08/09 consistency/evidence-status notes. Qualified Harsini review is now consistently described as optional corroboration. The active workflow prioritizes user-supplied audio when bytes are available, while preserving source checks, learner-facing Laki prose, orthography review and original-sequence recovery as separate gates.

Historical archive snapshots and old findings were not rewritten; they remain dated records of earlier project states. No new audio was processed and no linguistic claim was added. The MP3 remains metadata-only pending actual audio access.


## 38. Historical Course 1 25-topic sequence recovery audit (2026-12-13)

Inspected the full 2026-11-28 Closeout Snapshot from the Library. It confirms that Course 1 Lessons 1–25 had previously been drafted as preparatory research notes, but it does not preserve the verbatim titles or a numbered list of all 25 topics. It provides only a broad thematic summary. The nine newer Harsini-focused teacher-facing pilots were crosswalked to that broad summary but deliberately kept as a separate research track; no claim was made that they reproduce the historical lesson numbers or order.

Created `laki/research-drafts/Course1_Historical_25_Topic_Sequence_Recovery_Audit_2026-12-13.md` and registered it in `laki/curriculum-status.json`. The audit records recoverable themes, current pilot coverage, unknown historical mappings, and safeguards against invented lesson titles or silent renumbering. Next recovery targets are the older research archive, phonology addendum, research log, and original conversation/file records.

This is a partial recovery, not a recovered 25-lesson syllabus. No learner-facing lesson was published; `main`, production data and `lessons/index.json` remain unchanged.


## 39. Primary Library archive recovery — Research Archive v1.3 and early Lesson 1 plan (2026-12-13)

Located and read the full seven-page Library copy of `Avasin_Laki_Research_Archive_v1.3.docx`. It confirms that appendices 77–84 are a phonology research block (sound system, vowels/consonants, sound–letter relation, syllables, clusters and stress), but does not enumerate Course 1 Lessons 1–25. It explicitly describes the appendix register as topic summaries rather than complete texts. The related `Avasin_Laki_Phonology_Addendum_v0.2.docx` is a vowel-count reconciliation/design note, not a numbered 25-lesson list.

Located and inspected `Avasin_Laki_Research_Log_v0.3.docx`, section 6. It preserves an early “Plan of Lesson One” titled “Language, dialect and research method,” with four parts: general linguistic definitions; introduction to Harsini/Harsin using Belelli (2021); distinction between Harsin and Kuhdasht data using separate local studies; and data recording, corpus, transcription and sound files. This is a genuine recovered early lesson plan, but not verbatim learner-facing prose and not proven to be the definitive Lesson 1 in every later revision.

Updated the Course 1 historical sequence recovery audit and curriculum manifest. Current research pilots 01–09 remain a separate later research track. Explicitly keep distinct: Course 1 lesson numbers 1–25, appendix numbers 77–84, Course 2 appendix numbers 85–160, and current pilot numbers 01–09. The complete historical 25-lesson sequence remains unrecovered.


## 40. Earlier Library versions v1.0 and Appendix v0.1 inspected (2026-12-13)

Read the full Library copies of `Avasin_Laki_Research_Archive_v1.0.docx` (3 pages) and `Avasin_Laki_Research_Appendix_v0.1.docx` (4 pages), and rechecked `Avasin_Laki_Research_Log_v0.3.docx`.

- Archive v1.0 (26 Nov 2026), section 4, proposes Course 1 as `ڕێنووسی و فۆنۆلۆژیی لەکی`; it lists broad themes (phonetics/phonology, sound inventory, vowels/consonants, syllables/clusters, stress, sound-writing relation and Avasin orthographic proposal), not 25 numbered lessons.
- Appendix v0.1 (25 Nov 2026), section 5, records preliminary `CUR-LAK-001` as `ڕێنووسی سەرەتاییی لەکی` and explicitly says lesson numbers and titles still require source verification. No 25-item list is present.
- Research Log v0.3 (25 Nov 2026), section 6, gives the detailed early Lesson 1 plan: “Language, dialect and research method,” four parts, source-location exercise and assessment constrained to taught content. It remains a plan, not full learner-facing prose.
- These two early Course 1 title formulations are retained as dated variants, not silently harmonized. The complete historical 25-lesson sequence and the mapping of current Harsini pilots 01–09 to historical lesson numbers remain unrecovered.

Updated the historical sequence recovery audit and curriculum manifest. No learner-facing lesson was published; no change to `main`, production data or `lessons/index.json`.


## 41. Direct inventory of Closeout Pack v2 and 2026-11-28 ZIP (2026-12-13)

Materialized and inspected both preserved Library ZIP packages and text-extracted every included DOCX:
- `Avasin_Laki_Project_Closeout_Pack_v2_2026-12-04.zip` (349,952 bytes): Closeout Audit v2, Snapshot, Research Archive v1.3 and v1.0, Research Appendix v0.1 and v1.2, Phonology Addendum v0.2, Research Log v0.3, Appendices 382–387 Archive v1.6, README.
- `Avasin_Laki_Project_Archive_2026-11-28.zip` (237,129 bytes): Snapshot, Research Archive v1.3, Research Appendix v1.2, Phonology Addendum v0.2, Research Log v0.3, Appendices 382–387 Archive v1.6, README.

Neither package includes separate Course 1 Lesson 1–25 files or a complete numbered list of their titles. The 2026-11-28 Snapshot confirms that preparatory notes for Lessons 1–25 existed but preserves only a thematic summary. Closeout Audit v2 explicitly lists appendices 77–381 as material still needing recovery.

This negative result is bounded to the two packages and their included documents. It does not establish that no earlier conversation or other Library file contains additional material. No lesson title was invented or assigned a speculative number. The audit and manifest were updated. No changes to `main`, production data or live lesson index.


## 42. Research Archive v1.1/v1.2 — recovered appendix register map (2026-12-13)

Full text of both Library archive versions was inspected. They provide the following appendix register:

- 77–84: Course 1 phonology (sounds, vowels/consonants, sound-letter relations, syllables, clusters, stress).
- 85–101: Course 2 nominal morphology.
- 102–128: Course 2 verbal system and syntax.
- 129–132: Course 2 word formation, reduplication and compounds.
- 133–155: Course 2 further morphology/verb forms, with phonology/stress review notes.
- 156: modality (ability, necessity, desire, permission).
- 157: physical, psychological and experiential states.
- 158–160: coordination, subordination, complement/adverbial/conditional clauses and synthesis.

Crucial caveat in v1.1/v1.2: appendix contents 77–160 were recorded by topic/summary from prior project conversations; the complete texts were not consolidated into those archive files. The register is a recovery index, not the missing appendix texts.

The same archives add Appendix 163 (comparative basis of Harsin, Kakavandi and Kuhdasht) and Appendix 164 (Kakavandi pronoun-system source audit). These are later comparative/morphosyntactic research appendices, not Course 1 Lessons 1–25.

The Course 1 recovery audit and curriculum manifest now preserve this range map and the course boundary. The full numbered Course 1 Lessons 1–25 sequence and verbatim appendix texts remain unrecovered. No lesson numbers have been inferred from appendix numbers.


## 43. Course 2 Lessons 35–40 numbering conflict — checkpoint comparison (2026-12-14)

Read the full four-page Library file `Avasin_Laki_Continuation_Checkpoint_2026-12-06.docx` and compared it with section 3 of the full `Avasin_Laki_Project_Closeout_Snapshot_2026-11-28.docx`.

The 2026-11-28 snapshot assigns Course 2 Lessons 35–40 to complement clauses, adverbial clauses, conditionals, word formation, conversion and compounds. It then assigns Lessons 41–46 to nominal morphology topics and Lessons 73–77 to verbal topics.

The 2026-12-06 checkpoint assigns Lessons 35–40 instead to Past Subjunctive, Present Perfect, Pluperfect, Infinitive/Past Participle, verbal-system summary and Coordination, with Belelli (2021) section/page locators. The checkpoint explicitly calls out the conflict, prohibits automatic merging/deletion, and says numbering must be resolved before Lesson 41. It also warns that these lessons and earlier verbal paradigms remain drafts needing line-by-line source verification.

Decision: keep both dated sequences as conflicting records. Do not select a canonical numbering, renumber, merge, or continue to Lesson 41 until the original lesson artifacts/conversation records and source-page evidence are reconciled. This is a Course 2 issue and must not be confused with Course 1 historical Lessons 1–25. The checkpoint is a continuity record, not academic approval or proof of completion.

No lesson was published; no change to main, production data or the live lesson index.


## 44. Course 2 Lessons 20–40 continuation index and source-status audit (2026-12-14)

Read the full four-page `Avasin_Laki_Continuation_Checkpoint_2026-12-06.docx` (Library file) and extracted its Lessons 20–40 continuity table, per-lesson source locators, and status notes. Recorded the full sequence in `laki/research-drafts/Course2_Lessons20-40_Continuation_Sequence_Evidence_Audit_2026-12-14.md` and registered it in the manifest.

The checkpoint says Lessons 20–34 are continuity records, not full lesson texts; it records specific checks needed for adverbs, particles, adpositions, conjunctions, verb stems, complex verbs, prefixes, personal endings and tense/mood forms. Lessons 35–40 are Past Subjunctive, Present Perfect, Pluperfect, Infinitive/Past Participle, verbal-system summary and Coordination, but the checkpoint explicitly marks their tables/examples for verification. Lesson 35 is noted as based on Fattah (2000) with no corpus evidence; Lesson 37's paradigm is explicitly not approved due to form-error risk.

The 2026-11-28 snapshot still assigns 35–40 to clause types and word formation. The checkpoint also identifies older Lessons 73–77 as verbal topics requiring line-by-line source verification, without resolving how they relate to the newer 35–39 sequence. Decision remains unresolved: preserve both records, recover original lesson/chat artifacts, compare against Belelli (2021), and do not renumber or proceed to Lesson 41 yet.

No learner-facing lesson was published; no main-branch, production-data or live lesson-index change was made.

## 45. Belelli source-text audit of Course 2 Lessons 35–39 (2026-12-14)

Inspected Sara Belelli (2021), Chapter 3, §§3.13.7.3–3.13.10, printed pp.172–178, through the full searchable text. Recorded a focused audit in laki/research-drafts/Course2_Lessons20-40_Continuation_Sequence_Evidence_Audit_2026-12-14.md and registered it in the manifest.

Findings: Lesson 35 Past Subjunctive is attributed to Fattah (2000:389), supported by one cited example, and explicitly called provisional by Belelli due to lack of further examples. Lesson 36 Perfect/Present Perfect is Past stem + personal endings + 3SG Present clitic copula; the 3SG /ī/ is marked not analyzed, and final /s/ occurs only with further suffixation. Lesson 37 Pluperfect is Past stem + conjugated Past clitic copula; some contexts can translate like Past Subjunctive. Lesson 38 gives Infinitive -(i)n and a Past Participle suffix distribution attributed to Fattah (2000:385ff.), with few Harsini attestations. Lesson 39 is a synopsis using firutin, not a new independent evidence source.

Limitation: this pass inspected searchable book text, but did not independently verify every diacritic in the paradigms against page images (especially pp.173–176). The table-cell glyph audit remains open; Lesson 40 Coordination was not covered. No learner-facing lesson was published and no branch/main/production/live-index release was made.

## 46. Recovered parallel index Avasin_Laki_Appendices_330-406_v1.0 (2026-12-14)

Found and read all four pages of the Library file Avasin_Laki_Appendices_330-406_Archive_v1.0.docx (dated 2026-12-07). It is a topic/index archive, not verbatim lesson prose. It records appendices 369–373 as Past Subjunctive, Present Perfect, Pluperfect, Infinitive/Past Participle, and Tense–Mood–Aspect System. This corroborates the topic order of checkpoint Lessons 35–39, while preserving the distinct numbering (369–373 vs 35–39). It records 378–380 as Coordination, Additive/Disjunctive Coordination, and Coordinate Clauses/Clause Linking, consistent by topic with checkpoint Lesson 40 Coordination. It records 381–387 as Subordination/Complement Clauses, Relative Clauses, Adverbial Clauses, Conditional Clauses, Derivation, Reduplication, and Compounding. These overlap with the 2026-11-28 snapshot's older Lessons 35–40 topic grouping, but do not map one-to-one: relative clauses and reduplication are separate appendix topics, while conversion is not explicit in 385–387.

Reconciliation status: a third numbering layer explains the topic relationships but does not settle exact chronology or lesson-number equivalence. Keep lesson numbers and appendix index numbers separate; do not silently renumber. The appendix itself says it is not verbatim lesson text and that source forms/paradigms require direct PDF checks. No lesson publication or main/production/live-index change.


## 47. Lesson 40 Coordination — direct source audit (2026-12-14)

Checked Belelli (2021), §3.14.1, printed pp.195–196, examples (411)–(416), through the searchable full text. The section states that conjunctions described in §3.12 for words/phrases also coordinate grammatically equivalent clauses and sentences. Harsini evidence includes: additive clitic conjunction =ö ‘and’ (411); negative na…(=ö) na ‘neither…nor’ (412); paired/alternative či…(=ö) či (413); disjunctive yā / yā…(=ö) yā (414); adversative valī ‘but/however’ (415); and asyndetic juxtaposition (416). The source also mentions discourse particles/adverbs such as =īš, anü, faqat, āxir, řāsī and yaʕnī as resources for linking clauses after a pause. They must not all be reclassified as conjunctions.

This is Harsini-specific evidence, not a Laki-wide rule. The source transcriptions, segmentations, example numbers and glosses are retained in the Course 2 evidence audit. Lesson 40 remains a source-backed outline only, not learner-facing Laki prose. Its number is not equated with appendix index 378–380; the historical numbering conflict remains open.


## 48. Source audit: Subordination and Complement Clauses (§§3.14.2–3.14.2.1)

Checked Belelli (2021), printed pp.197–199, examples (417)–(422), using the searchable official open-access text. The generalized complementizer is ki, with source-reported variants ka, gi, ga. It introduces subject/object complements, relatives and several adverbial clause types, and may be omitted, leaving paratactic juxtaposition. The source's general semantic tendency is Subjunctive for eventuality/contingency/uncertainty, Indicative for reality, and Imperfect for irreality; tense selection is semantically motivated rather than governed by rigid agreement.

For complement clauses, the source documents optional ki and Indicative after predicates of knowing, saying, hearing, observation, verification, belief or feeling (examples 417–419); Subjunctive preference after doubt and verbal expressions of necessity, hope, decision or habit (420–421); Subjunctive after impersonal predicates of supposition/necessity/decision/judgement; Indicative when accomplishment or certainty is emphasized; Imperfective generally for counterfactual complements; and ki introducing direct speech after an introductory saying/thinking verb, which may itself be implicit (422).

Evidence is Harsini-specific. Preserve ki/ka/gi/ga as reported variants without assuming universal interchangeability. Do not impose obligatory ki or rigid tense concordance. This is a research outline, not finished learner-facing Laki prose. Appendix index 381 is not equated with a canonical course lesson number.


## 49. Source audit: Relative Clauses (§3.14.2.2)

Checked Belelli (2021), §3.14.2.2, printed pp.199–202, examples (423)–(431), plus §3.1.6.1 for the relative particle. Evidence is Harsini-specific. Relative clauses follow their antecedent and are introduced by ki or a reported variant; the antecedent may be cross-referenced by a personal pronoun or demonstrative. Restrictive relatives may mark their head with enclitic =ī, but this is optional and often omitted; it is normally absent with demonstrative heads, although one example records both a demonstrative and the relative marker. The particle has the allomorph =y before /a/ and /ā/ and is not realized after /ī/. It is formally homophonous with indefinite -ī and the 3SG bound pronoun =ī, so interpretation requires context.

Non-restrictive/appositive relatives provide supplementary information; the antecedent is separated by a short pause and is never overtly marked by =ī. Cleft constructions form an intermediate type: essential to the sentence but described as non-restrictive, with possible insertion of the main verb between head and relative clause. Indefinite relatives use forms such as har ke/har kī, har čī, har kām, har je, or a noun with har; ki is possible but most often omitted. Indicative is used for factual relative clauses; Subjunctive is preferred with contingency or doubt.

Do not teach =ī as obligatory or conflate its homophonous functions. Preserve restrictive, non-restrictive, cleft and indefinite types, including prosodic evidence. This is a research audit, not learner-facing Laki prose. Appendix index 382 is not canonical course lesson numbering.


## 50. Source audit: Adverbial Clauses (§3.14.2.3)

Checked Belelli (2021), §3.14.2.3, printed pp.202–208, examples (432)–(453). This is Harsini evidence only. The section surveys time, purpose, consequence, cause, concession and comparison; conditional clauses are treated separately in §3.14.2.4.

Temporal clauses: bare ki can mark concomitance after a nominal element; tā means ‘until/as long as/while’ and also ‘as much/as far as’; iska (ki) ‘as soon as’; baʕd (a ya) ki ‘after’; vaxtī (ki) and zamānī (ki) ‘when’; and prepositional phrases such as až vaxtī (ki), tā vaxtī (ki), tā zamānī (ki), tā möwqey (ki). Temporal relations can also be expressed by parataxis. Pluperfect is attested where the temporal event precedes the main event; Subjunctive may emphasize eventuality/uncertainty.

Purpose clauses use ki or tā; the finite dependent verb is described as always Subjunctive (444–445). Some examples seem to involve the Infinitive (446–448), but the author's wording is cautious; preserve this distinction. Consequence clauses use ki, va jürī (ki) ‘in a way that’, or parataxis (449). Cause clauses use ki, more frequently čü(n) (ki), ařā (ya ki), and bi xātir (ya ki) (450–452). The few concessive clauses use har čī ‘whatever/however much’; a complementizer is optional but absent from all attested examples (453). Although comparison is listed as a possible semantic relation, the author explicitly states that no adverbial clauses of comparison are attested in the available Harsini material.

Do not invent comparative constructions; do not make optional complementizers obligatory; distinguish purpose Subjunctive from Infinitive constructions; keep conditional clauses separate. Appendix index 383 is not canonical lesson numbering. This remains a research audit, not learner-facing Laki prose.


## 51. Source audit: Conditional Clauses (§3.14.2.4)

Checked Belelli (2021), §3.14.2.4, printed pp.208–211, examples (454)–(463), against the full searchable text and official repository record. Evidence is Harsini-specific. The most frequent conditional conjunction is a(ga)r ‘if’. Verb selection depends on the semantics of the condition.

Three patterns are distinguished: (1) realizable/possible present or immediate-future condition: protasis normally Present Subjunctive, apodosis Present Indicative (future or habitual) or Imperative (454–455); Present Indicative in the protasis is rare but apparently possible (456). (2) In a future context where the realizable condition is ideally prior to the apodosis, the protasis may use Preterite or Pluperfect, functioning in effect as Past Subjunctive (457–458). (3) Past counterfactual: protasis Past Subjunctive, apodosis Imperfective (459).

The author says it is unclear whether Imperfective can replace Past Subjunctive in the counterfactual protasis; example (460) is ambiguous between a real past and counterfactual reading. Other conjunctional phrases: va šartī (ki) ‘on the condition that’ (461), ma(ga)r (ya ki) ‘unless’ (462), and arā na ‘if not, otherwise’ (463).

Keep protasis/apodosis distinct, teach the three semantic patterns separately, and preserve the source's uncertainties. This is Harsini evidence only, not a general Laki rule or learner-facing prose. Appendix index 384 is not canonical Course 2 lesson numbering. Chapter 4 Word Formation follows: Derivation §4.1 p.213, Reduplication §4.2 p.218, Compounding §4.3 p.220.


## 52. Source audit: Derivation (§4.1)

Checked Belelli (2021), Chapter 4 §4.1, printed pp.213–218, using the searchable full text and official repository record. Evidence is Harsini-specific. The author notes that suffixation is more widespread than prefixation and that, although many suffixes occur, only a limited subset is productive.

Major suffixes: -ī forms abstract/concrete nouns, activity nouns and highly productive relational/origin adjectives; -ī(n) forms material/colour adjectives; -in forms adjectives; -a forms concrete nouns and action nouns and can combine with -īn. Diminutive/hypocoristic/endearment forms include -aɫa, -üla, -ik/-ka, -ak, -ča, -čik/-čka and -jik, but many resulting lexemes are lexicalized and no longer have transparent diminutive meaning.

Other suffixes include -gar/-čī (trade/agent), -(a)vān (almost unproductive profession nouns), -(i)ssān (place nouns), -dā(n) (container nouns), -man (possession), -sān (similarity), -wāna/-wānik (limited accessory terms), -ar/-ān (agent/action nouns from Present stems), -ānī (noun formation), -(y)atī (few nouns), -āna (nouns and adjective-adverbs), and -akī (adjectives/adverbs). Occasional borrowed suffixes -ā, -īya and -an are unproductive.

Prefixation is less widespread: hām- expresses shared possession of a quality; nā- expresses negation/opposition; lā- occurs in occasional Arabic-origin lexicalized loans. bī- ‘without’ and bā- ‘with’ attach to nominal bases, but the author notes these may alternatively be analyzed as copulative compounds. Preserve this analytical ambiguity.

Do not infer productivity from a single lexicalized word, do not merge homophonous endings by appearance alone, and preserve source forms (including mašey and taɫāʔī). This is Harsini evidence only; Avasin spellings are separate editorial adaptations. This remains a research audit, not learner-facing prose. Appendix index 385 does not settle canonical Course 2 lesson numbering. Next: §4.2 Reduplication, pp.218–220.

## 53. Source audit: Reduplication (§4.2) (2026-12-14)

Checked Belelli (2021), Chapter 4 §4.2, printed pp.218–220, using the full searchable text and official open-access book record. Recorded Harsini-specific patterns: unchanged juxtaposition for repetition/intensity (töntön, zīzī); onomatopoeic forms (taktak, čiřčiř, wāpwāp, qwitqwit, myowmyow); linked forms with -a-, =ö, and one uncertain -e- example; Arabic broken plural as a second element (řasmřosüm); internal vowel and initial /m/ alternations, often with generic ‘X and the like’ meaning; productive echoic forms (xiftilīxiftān, nāzīlīnāzān); and distributive phrases using =a (māɫa māɫ, viɫāta viɫāt, šara šar, sarbāna sarbān, yaka yak). Fattah's full preposition va between repeated terms is noted, but Belelli confirms only one Harsini corpus example (xana va xana) and leaves its relation to clitic =a uncertain.

Preserve the distinction among repetition/intensity, sound imitation, generic plurality and distribution. Do not invent forms from productive patterns. Preserve the uncertainty on kišmiš (?) and on the status of -e-. This is a Harsini research audit, not learner-facing Laki prose. Appendix index 386 is not canonical Course 2 lesson numbering. No lesson publication, main-branch change, production-data change or live lesson-index change.


## 54. Source audit: Compounding (§4.3) (2026-12-14)

Checked Belelli (2021), Chapter 4 §4.3, printed pp.220–225, using the full searchable text and the official University of Bamberg Press record. Recorded Harsini-specific evidence in the Course 2 audit and curriculum manifest.

Compounds are divided into copulative and determinative/descriptive. Copulative compounds coordinate two semantic heads, often synonymous or complementary, commonly conveying unity/totality. Attested forms include noun+noun (damřü, žinšü, darpeykar, šöso, daspā [?]) and adjective+adjective (taktanyā, kamkwitī). Some use optional conjunction clitic =ö (fitöfāmīl, qāčöqwil; damřü ~ damöřü); a smaller number contain a prepositional element (baraftāw). No copulative compounds with verbal-origin elements are attested in the available material.

Determinative compounds comprise dependent and descriptive types. Dependent compounds express a case relation, usually genitival, between head and qualifier; qualifier may precede or follow, and vocalic linkers are rare. Evidence includes kinship/anatomical terms, compounds with gā(h)/xāna, noun/adjective/adverb + verbal elements (šīrxwar, fātakar, xanabanān, ziɫatirik), and kinship compounds with zā- ‘give birth’ (hāɫuzā, āmuzā, mīmzā, pīšazā, birārzā, ditarzā, kwiřarzā). Some compounds take derivational -a or -ī. Descriptive compounds pair a head with an appositional noun or qualifying adjective, with or without -a-; examples include dasabirā, māŋašöw, kaɫašer, dā kaɫiŋ, pīramard, pīražin, kamdas, badbaxt, řīčarmī and lampiř.

Preserve the distinctions among the three structures, avoid obligatory-linker and fixed-word-order rules, and retain source uncertainties/qualifications (daspā [?], Harsini xwar vs regional SK āftāw, borrowed āmu, historical -r, and alternative analyses of gā(h)/xāna). Source forms must remain separate from Avasin orthographic adaptations. Harsini-only research outline; not learner-facing prose. Appendix index 387 is not canonical Course 2 lesson numbering. No publication, main-branch change, production-data change or live lesson-index change.



## 55. Chapter 4 cross-section reconciliation (§§4.1–4.3) (2026-12-14)

Reconciled the three Belelli (2021) source audits, printed pp.213–225, into a comparative research taxonomy. Derivation (§4.1) is affixation, with uneven productivity and lexicalized/borrowed items; reduplication (§4.2) is a separate process involving repetition, sound-symbolism, echoic forms, linkers and internal alternations; compounding (§4.3) combines lexical elements as copulative, dependent determinative or descriptive determinative structures.

Recorded boundary cases: derivational suffix -a is distinct from linking -a- and distributive clitic =a; bī-/bā- formations may permit prefix or copulative-compound analysis; verbal derivational suffixes and verbal-origin compound elements must not be conflated; the source's occasional use of “compound” for reduplicated forms does not justify merging §4.2 with §4.3. Productivity and lexicalization must be tracked item by item.

Recommended per-example evidence fields: exact source form/segmentation, source gloss and locator, proposed mechanism, productivity, Harsini variety label, uncertainty/alternative analysis, and separately stored Avasin educational adaptation. Appendix indices 385–387 do not resolve Course 2 lesson numbering. This remains a Harsini-specific research instrument, not learner-facing Laki prose. Next gate: compare audits with the existing Harsini Word Formation draft and compound-gloss QA for duplicates/conflicts. No publication, main-branch change, production-data change or live lesson-index change.



## 56. Harsini Word Formation V4.11 integration QA (2026-12-14)

Rechecked V4.11 lesson and its cross-artifact QA note against the reconciled Belelli 2021 Chapter 4 §§4.1–4.3 research taxonomy. Open items: narrow -dā(n) to the attested āyl → āyldā(n) ‘womb’ example unless further evidence is found; resolve döwɫaman/döwlaman against the printed source page image; V4.11's declared glossary V1.4 alignment is stale because V1.5 is the latest retrieved glossary; and the teacher/student assessment pair does not directly test =ö. Boundary checks also require keeping derivational -a, linker -a- and clitic =a distinct; preserving possible bī-/bā- alternative analyses; and keeping reduplication separate from §4.3 compounding. Draft remains HOLD; no learner use, test administration, publication, merge or deployment. Next: page-image check, full V4.11–V1.5 diff, then synchronized lesson and assessment corrections.


## 57. Source-internal transcription variation: döwɫaman / döwlaman (2026-12-14)

Targeted inspection of Belelli (2021)'s searchable full text confirms that the book itself uses both forms: `döwɫaman` on printed p.214 (base for `döwɫamanī`) and in the Chapter 7 lexicon; `döwlaman` on printed p.216 in the derivation of `-man`. The book's transcription key distinguishes `l` /l/ and `ɫ` /ɫ/. The retrieved V1.5 glossary and V4.11 both use `döwɫaman`, matching p.214 and the lexicon. Corrected the previous QA wording: this is source-internal variation, not a demonstrated V4.11/V1.5 disagreement. Both source variants remain in the research record; no normalization was made. Printed page-image inspection is complete; an explicit learner-facing headword policy remains open.


## 58. Controlled V4.11 / V1.5 / assessment synchronization patch (2026-12-14)

Re-read the Harsini Word Formation V4.11 lesson, glossary V1.5, teacher assessment bank and student copy. Morphology table comparison: 24 grouped lesson rows, 86 more granular glossary morphology/example entries, 20 exact shared morphology headings. The differences chiefly reflect grouping and the glossary's expanded lexical index; no line-for-line synchronization is claimed. Updated lesson metadata to say comparative review against V1.5 was performed but full synchronization is not certified. Narrowed -dā(n) in lesson and glossary to the attested āyl → āyldā(n) example; no general productivity claim. Revised Question 7 identically in teacher and student copies to test =ö and distinguish onomatopoeic qwitqwit, reduplicative qwitöqāt, and copulative compound qāčöqwil. Preserved 12 questions and 20 points. Remaining holds: printed page-image check for source-internal döwɫaman/döwlaman, learner-facing Laki adaptation, and independent pedagogical review. No publication, merge or deployment.


## 59. -dā(n) source-analysis wording clarification (2026-12-14)

Rechecked Belelli's searchable text for §4.1. The source explicitly says `-dā(n)` forms container nouns from nouns, followed by one example `āyl → āyldā(n)` ‘womb’ (printed p.216). Corrected the earlier over-narrow patch: lesson and glossary now preserve the author's general functional analysis, while clearly noting that one cited example alone does not establish unrestricted productivity. This supersedes the earlier phrasing that reduced the suffix to only the attested lexical item. Printed page-image inspection is now complete. The draft remains HOLD.


## 60. Printed-page image verification: -man and -dā(n) (2026-12-14)

Inspected the actual printed page images in Belelli (2021). Printed p.214 visibly gives `döwɫaman` as the base of `döwɫamanī`; printed p.216 visibly gives `döwla(t) → döwlaman` in the `-man` paragraph. This confirms source-internal variation; previous records saying p.217 are corrected to p.216. The same p.216 image confirms the general analysis of `-dā(n)` as forming container nouns from nouns and the example `āyl → āyldā(n)` ‘womb’. Closed the page-image verification gate for these forms. Both variants remain in the research record; no normalization. Remaining HOLD items: learner-facing Laki adaptation, explicit editorial headword policy, and independent pedagogical review.


## 61. Reconciliation of historical status wording after image verification (2026-12-14)

Reconciled earlier QA/audit/manifest statements that still described the source page-image checks as pending. The actual printed-page images confirm `döwɫaman` on p.214 and `döwlaman` on p.216; p.217 was an earlier page-reference error. The p.216 image also confirms the `-dā(n)` general analysis and its example. These image checks are closed. Remaining holds are the learner-facing Laki adaptation, explicit editorial choice for the displayed headword while retaining both source variants in research, and independent pedagogical review.


## 62. Assessment short-answer marking rubric (2026-12-14)

Read back the teacher assessment bank and student copy. The question wording for Questions 1–12 aligns in the retrieved files; the 8×1 + 4×3 scoring remains 20 points. Identified that the teacher bank's generic short-answer rubric did not specify how to award partial credit on Q9–Q12. Added a 3-point item-level marking guide to the teacher bank only, covering (Q9) `sā` ‘shadow’ and `hām-` shared-possession analysis; (Q10) Harsini/Harsin scope and non-generalization; (Q11) two defensible source uncertainties with explanation; and (Q12) corpus evidence versus secondary citation (Fattah via Belelli). Student copy unchanged; no answer key exposed. Q11 allows other examples only when the actual uncertainty is explained. This is a marking-consistency improvement, not a pilot or approval. HOLD remains.


## 63. Reconciliation of stale first-pass QA findings (2026-12-14)

A cross-check of the QA note and evidence audit found that historical first-pass statements still described four issues as open even though later controlled patches had resolved them. Corrected the active QA and audit wording. Current status: (1) `-dā(n)` retains Belelli's general container-noun analysis, while one direct example is not overstated as unrestricted productivity; (2) V4.11 metadata now says comparative review against V1.5, without claiming complete synchronization; (3) Question 7 directly tests `=ö` in both teacher and student copies, preserving the 12-question/20-point structure; (4) `döwɫaman` p.214 and `döwlaman` p.216 are visually confirmed, with only a learner-facing headword policy remaining. These are not current open verification issues. Current HOLD gates are Laki learner-facing adaptation, editorial headword choice, and independent pedagogical review. No learner publication, merge or deployment.


## 64. Opening-unit learner-text adaptation map (2026-12-14)

Created `laki/research-drafts/Laki_Learner_Text_Adaptation_Map_Word_Formation_v1_0_2026-12-14.md`. This is a controlled editorial bridge for the opening of the Harsini word-formation lesson, not a learner-facing translation. It maps the core concepts (Derivation, Reduplication, Compounding), supplies only source-audited Harsini illustrations, and distinguishes affixes, the `-a-` linker, and clitics `=a` / `=ö`. It also provides a four-unit paragraph adaptation plan, a terminology register, Avasin orthography/evidence safeguards, and an acceptance checklist. No Laki technical equivalents or sentences were invented: all learner-facing Laki wording remains marked TO VERIFY. The three active project gates remain: actual Laki learner prose with review, explicit editorial headword policy for `döwɫaman/döwlaman`, and independent pedagogical review. No live lesson registration, publication, merge or deployment.


## 63. Harsini word-formation learner adaptation map — 2026-12-14

Created `laki/research-drafts/Harsini_Word_Formation_Learner_Adaptation_Map_v1_0_2026-12-14.md` and registered it in `laki/curriculum-status.json`.

The map divides the Sorani V4.11 draft into its introduction, derivation, reduplication, compounding, the -a- / =a distinction, and summary/assessment. For each unit it records source-supported content, the adaptation work required, and risks that must not be introduced into Laki learner prose. It preserves Harsini as the evidence variety, separates source transcription/segmentation/gloss/translation/analysis, and keeps -a, -a-, =a and =ö distinct. It also retains the source-confirmed variants döwɫaman (p.214 and lexicon) and döwlaman (p.216) pending an explicit editorial headword decision.

**Disposition: HOLD.** This is an editorial adaptation map, not a Laki lesson or linguistic approval. No Laki examples, paradigms or terminology were invented. Next gate: review terminology and produce only a small, source-bounded learner-facing Laki sample for independent linguistic/editorial review.


## 64. Adaptation-map internal reference correction — 2026-12-14

A consistency check against the actual V4.11 lesson headings found that the adaptation map's row label "§5 -a- and =a" implied a standalone section that does not exist. Corrected it to identify the linker/clitic distinctions across §§4.2–4.3. The row now distinguishes morphological linker `-a-`, conjunction clitic `=ö`, and distributive clitic `=a`; it explicitly prevents treating them as one morpheme. The manifest records this correction. The adaptation map remains editorial-only and HOLD; no Laki learner prose was invented or approved.


## 65. Three-process boundary QA — 2026-12-14

Extended the learner adaptation map with a controlled comparison of Derivation, Reduplication and Compounding in V4.11 against Belelli (2021), Chapter 4 §§4.1–4.3. The review confirms the core distinction but identifies multi-process words and boundary cases that must not be forced into one category.

Key editorial hold points:
- The verbal-origin elements -kar, -dar, -xwar, -gīrān and -banān appear in derivational inventory material and in analyses of compounds. Their status must be resolved occurrence by occurrence against the source, not generalized.
- The clitic =ö can connect reduplicated elements (qwitöqāt) or copulative compound constituents (qāčöqwil); the clitic itself does not classify the construction.
- Preserve the distinct functions of -a-, =a and =ö.
- Retain the source's ambiguity around bī-/bā- rather than forcing all examples into derivation.
- qwitqwitkara illustrates stacked processes: an echoic/reduplicated base plus further word-building material.

The map was updated and the manifest now records these findings and the next gate: source-by-source classification of each verbal-origin element before any learner-facing Laki prose is drafted. **HOLD remains active**; no Laki lesson text, new Laki forms, or linguistic approval was created.


## 66. Verbal-origin suffixes and compound constituents — 2026-12-14

A source-level occurrence audit was created for Belelli (2021), Chapter 4 §§4.1 and 4.3. It corrects an over-narrow wording in the previous terminology review: -kar, -dar, -xwar, -gīrān and -banān are included in the §4.1 derivational suffix discussion, while specific complete words containing them are analyzed as compounds in §4.3. These are compatible levels of analysis, not a contradiction.

Occurrence record:
- -kar: suffix discussion; fātakar; qwitqwitkara (echoic base + -kar + -a).
- -dar: suffix discussion; multi-constituent (māɫ)hāɫunīšāndara.
- -xwar: suffix discussion; šīrxwar.
- -gīrān: suffix discussion; dasgīrānī with outer -ī.
- -banān: suffix discussion; xanabanān; preserve the source's uncertain/limited gloss.

The V4.11 lesson and V1.5 glossary were corrected to show both levels explicitly. The standalone audit and cross-artifact QA record the same finding; manifest and adaptation map point to the audit. No learner-facing Laki prose or new Laki forms were produced. **HOLD remains active.**


## 67. Correction: suffix labels for -kar/-dar/-xwar/-gīrān/-banān — 2026-12-14

Direct review of Belelli (2021), §4.1, printed pp.216–217, requires a correction to Archive section 66 and the earlier standalone QA. The source explicitly identifies **-ar and -ān** as suffixes forming agent/action nouns from Present stems. It then lists -kar ‘doer’, -dar ‘giver’, -xwar ‘eater’, -gīrān ‘taking’ and -banān ‘application, blockage’ in the continuation of that discussion, without explicitly calling each of those five a suffix. In §4.3.2, printed pp.223–225, specific whole-word compounds contain forms identified as agent nouns/action nouns.

The previous blanket statement “the five forms are suffixes in §4.1” is withdrawn. The corrected description is “agent/action-related forms listed after the -ar/-ān suffix discussion”; classify each whole compound using the source's own wording. The lesson, glossary, standalone audit, cross-artifact QA, adaptation map and manifest were updated accordingly. HOLD remains active.


## 68. Printed-page image verification: derivational -a and -ī versus compound linker -a- — 2026-12-14

Inspected the actual PDF page images for printed pp.224–225 (PDF page indices 244–245). Printed p.224 explicitly says agent nouns can take suffix -a to form concrete nouns, with qwitqwitkara and (māɫ)hāɫunīšāndara; it explicitly calls -ī a derivational suffix in dasgīrānī and nāmzadī. Printed p.225 describes -a- as a compound marker/linker between descriptive-compound elements, with or without the linker. The same page says suffix -a is apparently attached to the end of zuwān gwij(i)ra; the author's qualification must remain. Distinguish derivational -a, internal compound linker -a-, and open-compound =a (§3.1.5.2). This image check is complete for these two pages only; learner-facing HOLD remains.


## 69. Printed-page image verification completed for pp.220–223 — 2026-12-14

Inspected actual page images for printed pp.220–223 (PDF page indices 240–243). Recorded p.220's distributive =a constructions separately from the corpus phrase xana va xana ‘from smile to smile’; p.221's uncertain daspā (?), optional =ō, and absence of attested verbal-origin elements in copulative compounds in the available material; p.222's dependent head/qualifier relation, rare -a-/-ā- linkers, and suffixal analysis of some gā(h)/xāna formations; p.223's source glosses fātakar ‘person who celebrates a funeral’, xanabanān ‘henna-ing ceremony’, šīrxwar ‘newborn, nursling’, ziɫatirik ‘fear, dread, terror [lit. explosion of the gallbladder]’, plus footnote 139's distinct Persian-like hanābandān in the DoBeS Archive. Lesson wording for fātakar was aligned to the source gloss rather than narrowing it to “reciter of Fatiha”. With section 68, image inspection of printed pp.220–225 is complete. Learner-facing HOLD remains.


## 70. Additional p.222–223 morphology boundary: gā(h)/xāna — 2026-12-14

The page images show dependent-compound formations with gā(h) ‘place’ and xāna ‘house’ as heads, but the author notes these are often analyzed as nominal derivations with gā(h) and xāna as actual suffixes. The lesson/glossary now include tafrīgā(h) ‘place of leisure’ and mirdašurxāna ‘mortuary/morgue’ with this dual analytical perspective preserved. This becomes an explicit learner-facing editorial issue: terminology must not erase the source's two levels of analysis. HOLD remains.


## 71. Structural/editorial QA of the word-formation lesson draft — 2026-12-14

Read back the full V4.11 lesson draft after source-image verification. Repaired the derivational-suffix Markdown table to a consistent three-column structure; numbered the eight dependent-compound subgroups sequentially; removed an unsupported specific verb etymology from the `xanabanān` analysis while retaining the source gloss ‘henna-ing ceremony’; corrected `mirdašurxāna` to ‘mortuary/morgue’ rather than cemetery; and aligned `fātakar` with the source gloss ‘person who celebrates a funeral’. Read-back checks passed. The draft is still Sorani explanatory prose, not learner-facing Laki; HOLD remains.


## 72. Printed-page image audit of derivation and reduplication — 2026-12-14

Inspected printed pp.213–219. Added three source-attested -ī examples from p.213: xu(b) → xubī, kwilfat → kwilfatī, döwɫaman → döwɫamanī. Corrected p.215's qāɫī → qāɫīča, preserving emphatic ɫ. Corrected the base of p.219's düredür to dūr ‘far’, preserved the source's uncertainty over medial -e-, and retained kišmiš (?) as uncertain. Teacher assessment Q11 now identifies dūr; student copy unchanged. Combined with earlier verified pp.220–225, printed image inspection of Chapter 4 pp.213–225 is now complete. Learner-facing HOLD remains.


## 73. Final p.225 transcription and gloss corrections — 2026-12-14

Printed p.225 image confirms `kalašer` with plain l and base `kala`, not `kaɫa`; `dasabirā` means ‘half-brother, best friend’, not half-sister; and surface form `pīražin` is unhyphenated while the morphological analysis includes linker `-a-` (`pīr + -a- + žin`). Lesson and glossary updated. Combined image audit of Chapter 4 pp.213–225 is complete. Learner-facing HOLD remains.


## 74. Superseding visual correction for p.222–223 lexical details — 2026-12-14

The printed images establish three corrections: p.222 has `(gwil)` ‘flower’ with plain l; p.223 `fāta` means ‘opening chapter (Ar. sūra) of the Quran’, not specifically Fatiha; and `-banān` is explicitly an action noun from ‘to block, tie, apply’, forming `xanabanān` ‘henna-ing ceremony’. This supersedes section 71's earlier statement that no specific verb base was supported. Lesson and glossary updated; the earlier note remains only as historical record. HOLD remains.


## 75. p.222 footnote 138 lexical qualification — 2026-12-14

Printed p.222 footnote 138 states that the usual Harsini word for ‘sun’ is xwar; āftāw/aftāw and variants are attested in other Southern Kurdish dialects. The lesson/glossary now preserve this qualification for `(gwil) baraftāw` and do not generalize aftāw as the ordinary Harsini lexeme for ‘sun’.


## 76. Glossary V1.5 table integrity correction — 2026-12-14

Read-back of the consolidated glossary found malformed rows in the first morphology table around `-banān`, `-xwar`, `gā(h)`, and `xāna`. Repaired each to the five-column table schema. The `-banān` row separates action-noun function from the whole-word gloss `xanabanān`; `-xwar` is linked to `šīrxwar` without calling it a proven suffix; `gā(h)` and `xāna` are separate rows retaining dual compound/nominal-derivation analysis. All tables rechecked: 35 rows/5 columns, 59 rows/5 columns, 29 rows/4 columns. Structural QA only; learner-facing HOLD remains.


## 77. Printed p.222 correction: tafrī(h) + gā(h) — 2026-12-14

The source gives `tafrī(h)` ‘amusement, leisure’ + `gā(h)` ‘place’ → `tafrīgā(h)` ‘place of leisure’. Corrected the lesson and glossary from the inaccurate segmentation `tafrīg + gā(h)` to `tafrī(h) + gā(h)`, preserving the source's parenthesized `h`. Learner-facing HOLD remains.


## 78. Superseding correction of emphatic lateral — printed pp.222 and 225 — 2026-12-14

Re-inspection of the actual page images supersedes earlier plain-l notes. p.222 reads `(gwiɫ)` ‘flower’ with emphatic ɫ. p.225 reads `kaɫašer` ‘rooster [lit. lion-head]’ with emphatic ɫ, although its first constituent is `kala` ‘head’. Lesson and glossary now preserve `kala + šer → kaɫašer`; prior `gwil`/`kalašer` plain-l readings are withdrawn.


## 79. Superseding p.219 transcription correction — 2026-12-14

The printed p.219 image reads `dür` ‘far’ → `düredür` ‘afar, far away’; the prior `dūr` reading was mistaken. Lesson, glossary, and teacher key corrected to `dür`. The medial `-e-` remains uncertain in the source; that uncertainty is retained. The earlier `dūr` notation is superseded.


## 80. Superseding p.215 lateral correction — 2026-12-14

The printed p.215 image reads `qālī` ‘carpet’ → `qālīča` ‘small carpet, rug’ with plain `l`, not `ɫ`. Lesson and glossary corrected. This supersedes section 72's earlier `qāɫī` reading. Keep distinct from emphatic-l forms `gwiɫ` (p.222) and `kaɫašer` (p.225).


## 81. p.219 kišmiš uncertainty preserved — 2026-12-14

The printed source gives `kišmiš` ‘raisin’ followed by `(?)`. Lesson and glossary now preserve the gloss and uncertainty; no segmentation or certain reduplication classification is assigned.


## 82. Separate source contexts for döwlaman and döwɫaman — 2026-12-15

A row-level semantic check found that the active lesson/glossary table had combined two separate source examples as though both were outputs of the `-man` derivation. The printed p.216 example is `döwla(t) → döwlaman` in the `-man` discussion. The printed p.214 example is `döwɫaman → döwɫamanī` in the `-ī` discussion. Corrected the active lesson and glossary so the p.214 form is no longer presented as a second `-man` output. Both source spellings remain preserved in their respective derivational contexts. QA and manifest updated; the choice of a learner-facing headword remains an editorial decision. HOLD remains.


## 83. Superseding interpretation of agent/action suffix inventory — 2026-12-15

Printed p.216 identifies `-ar` and `-ān` as suffixes forming agent and action nouns from Present stems of verbs; printed p.217 continues the suffix inventory with `-kar`, `-dar`, `-xwar`, `-gīrān`, and `-banān`, each written with a leading hyphen and given a gloss. This corrects the overly conservative interpretation recorded earlier in the lesson and QA, which had treated these five only as agent/action-related forms without established suffix status. The actual p.217 image confirms suffix notation. The lesson, glossary, standalone audit, cross-artifact QA and manifest were updated. Their suffix status in §4.1 remains distinct from the compound analysis of complete words in §4.3.2; no mechanical derivation from `-ar/-ān` is asserted. HOLD remains.


## 84. Translation precision for -(a)vān — 2026-12-15

Printed p.216 describes the Fattah-cited `-(a)vān` suffix as “almost unproductive”. Corrected the Sorani rendering in the lesson and glossary from the ambiguous phrase `نزیکەیی و کەم‌بەرهەم` to `نزیکەی بێ‌بەرهەم`, with the English source wording retained for precision. Its examples `gā → gāvān` and `bāq → bāqavān` remain attributed to Fattah (2000:814), not independently attested in Belelli's Harsini corpus. QA and manifest updated. Learner-facing HOLD remains.


## 85. Printed p.225 compound-linker and gloss reconciliation — 2026-12-15

The row-by-row check against the printed p.225 image found that the active lesson and glossary explicitly segmented `pīražin` as `pīr + -a- + žin` and used it alongside `māŋašöw` as an explicit `-a-` example. The source gives `māŋ + šöw → māŋašöw` and `pīr + žin → pīražin` without explicit segmentation of `-a-` in either individual example. Its surrounding general statement says descriptive compounds may occur with or without compound marker `-a-`, but does not assign the marker to these two forms. Removed the unsupported example-level segmentation from lesson and glossary, corrected the lesson quiz to ask about the general function of `-a-`, and updated adaptation map, QA and manifest. Also corrected `kwiř pādišā` to ‘prince, king’s son’ (`شاژادە؛ کوڕی پاشا`), restored the source’s ‘tomorrow’ sense for `šöso`, and retained the source gloss `tickle` for `xitīmitī`. HOLD remains.


## 86. Cross-section consistency repair: descriptive-compound linker — 2026-12-15

A read-back of the complete V4.11 lesson found a stale sentence in the copulative-compound section that still treated `māŋ-a-šöw` and `pīr-a-žin` as explicitly segmented examples of `-a-`. This contradicted the corrected §4.3.2 discussion and the p.225 source verification. The lesson now states that `-a-` is discussed as a general compound marker/linker, while the individual source examples remain `māŋ + šöw → māŋašöw` and `pīr + žin → pīražin` without asserted example-level segmentation. The glossary already had no matching stale segmentation string. `=ö` remains distinct from `-a-` and `=a`. No new Laki form or learner-facing prose was created; HOLD remains.


## 87. Kinship compound glossary alignment — 2026-12-15

Rechecked kinship forms against the source-verification transcription (§3.4, source pp.222–223). Corrected five glossary analyses: `mīmī → mīmzā`, `pīš → pīšazā`, `birā → birārzā`, `dit → ditarzā`, and `kwiř → kwiřarzā`. Removed the unsupported explicit segmentations `pīš + a + zā`, `birā + r + zā`, `dit + ar + zā`, and `kwiř + ar + zā`. The source's general statement that some first elements carry an old oblique `-r` remains preserved, but it is not expanded into unverified per-form morpheme boundaries. The source-attested `mīmī` base is retained. The lesson already uses source-faithful base-to-form arrows and needs no edit. QA section 27 records the evidence boundary. No learner-facing Laki prose was created; HOLD remains.


## 88. Dependent-compound semantic head/qualifier audit — 2026-12-15

Reviewed source-verification §4.3 against lesson V4.11 and glossary V1.5. Added a cautious role analysis for the five clear kinship compounds: `šübirā` (head `birā`, qualifier `šü`), `birāžin` (head `žin`, qualifier `birā`), `bowažin` (head `žin`, qualifier `bowa`), `hāɫužin` (head `žin`, qualifier `hāɫu`), and `mamužin` (head `žin`, qualifier `mamu`). These are explicitly labeled editorial semantic analyses, not source quotations or morpheme segmentation.

Did not assign definitive head/qualifier roles to anatomical/relational compounds (`kwiř pādišā`, `kaf köwš`, `kaf das`, `mič das`, `kwinā pit`, `ban kilik`, `pišt čam`, `žīr baqaɫ`, `sarčupī`, `sarā`) because the source supplies lexical glosses but not an itemized role analysis. Added this boundary to QA. Reaffirmed the dual analysis of `gā(h)` and `xāna`: dependent-compound members in the discussion, but also analyzed as actual nominal derivational suffixes in some forms. No lesson/glossary labels changed and no learner-facing Laki prose was created. HOLD remains.

## 89. gā(h)/xāna head-position and dual-analysis audit — 2026-12-15

Rechecked printed p.222 transcription in source-verification §3.1 against lesson V4.11 and glossary V1.5. Confirmed right-headed structures: `tafrī(h)` + `gā(h)` → `tafrīgā(h)` (place of leisure), and `mirda` + `šur-` (Present stem ‘wash’) + `xāna` → `mirdašurxāna` (mortuary/morgue). The head is the rightmost constituent (`gā(h)` or `xāna`); the preceding element(s) qualify it.

Confirmed that the artifacts preserve the source's dual presentation: these are compound lexemes in this discussion, while the author notes that `gā(h)` and `xāna` can be analyzed as derivational suffixes in some forms. Kept `tafrī(h)` exactly as printed (not normalized to `tafrīg`) and retained `šur-` as the Present stem ‘wash’. No lesson/glossary changes needed; QA-only confirmation recorded. HOLD remains.

## 90. Dependent compounds: qualified-before-qualifier and owner-head subgroup — 2026-12-15

Rechecked source-verification §3.2 (printed p.222) against glossary V1.5 and lesson V4.11. The source's subgroup heading explicitly marks qualified-before-qualifier order. For this subgroup, the first element is the semantic head and the second is its qualifier: `kwiř pādišā`, `kaf köwš`, `kaf das`, `mič das`, `kwinā pit`, `ban kilik`, `pišt čam`, `žīr baqaɫ`, `sarčupī`, and `sarā`. The source's lexical glosses support these roles; do not generalize this ordering to other dependent compounds.

Source §3.2 then separately marks `sā` and less integrated `sāhib` ‘owner’ as heads in `sā māɫ` and `sāhib ʕazā`, with the following noun as qualifier. Updated glossary notes accordingly. Corrected `sarā` base notation to `sar + āw/āv` exactly as source §3.2 writes it (surface `sarā`) and added `sar + čupī` for `sarčupī`. Lesson already reflects the two order subgroups and required no change. QA section 30 records evidence and limits. HOLD remains.

## 91. Verbal-origin compound subgroup: suffix inventory versus whole-word compound analysis — 2026-12-15

Reconciled the §4.1 suffix inventory (printed pp.216–217) with dependent compounds in §4.3.2 (printed p.223). The p.217 image confirms `-kar`, `-dar`, `-xwar`, `-gīrān`, and `-banān` as suffixes in the §4.1 inventory, each printed with a leading hyphen and a gloss. Earlier QA wording that denied their established suffix status is superseded.

The source also analyzes complete lexical forms as dependent compounds in §4.3.2. Preserve both levels: `šīr + -xwar → šīrxwar` (‘newborn, nursling’), `fāta + -kar → fātakar` (‘person who celebrates a funeral’), and `xana + -banān → xanabanān` (‘henna-ing ceremony’). Here `-xwar` is an agent noun from ‘eat’, `-kar` an agent noun from ‘do’, and `-banān` an action noun from ‘block, tie, apply’. `ziɫa + tirik- → ziɫatirik` is different: `tirik-` is the Present stem ‘explode/break’, not a suffix. Keep the whole-word gloss and literal gloss distinct; do not infer productivity or additional morphemes from these four lexical items.

Glossary V1.5 was clarified for `šīrxwar` and `fātakar` so the hyphenated suffix form matches the source inventory. Lesson V4.11 already aligned; no change needed. QA §31 explicitly supersedes earlier contradictory notes. HOLD remains.

## 92. ڕاستکردنەوەی تێبینیی کۆنی learner adaptation map — 2026-12-15

لە پشکنینی بەراوردیی map ـی فێرخوازدا دەرکەوت تێبینییە کۆنەکانی §7.2 خاڵی 1 و §7.4 خاڵی سێیەم و §7.5 لەگەڵ پشکنینی نوێی سەرچاوە ناکۆکن. §4.1ی چاپکراو (pp.216–217) بە ڕوونی `-kar`, `-dar`, `-xwar`, `-gīrān`, `-banān` وەک suffix دەناسێنێت؛ §4.3.2 لە ئاستی وشەی تەواودا compound analysis دەکات. map ـەکە بە §7.20 ڕاست کرایەوە و تێبینییە کۆنەکان بە ڕوونی supersede کران. هیچ دەقی فێرخواز یان وانەی سەرەکی نەگۆڕدرا؛ HOLD هەر بەردەوامە.


## 93. پشکنینی جیاوازیی دو زنجیرەی `döwɫaman` و `döwlaman` — 2026-12-15

بەپێی دەقی سەرچاوەی Belelli (2021)، §4.1، p.214 فۆرمی `döwɫaman` «rich, wealthy» بۆ زیادکردنی `-ī` و `döwɫamanī` «richness» دەهێنێت؛ `ɫ`ی emphatic پارێزراوە. لە p.216دا `döwla(t)` «richness» + `-man` → `döwlaman` «rich» هاتووە؛ `l`ی ئاسایی و `(t)`ی بنەی چاپکراو پارێزراون. ئەمانە دوو زنجیرەی جیاوازن، نەک دوو ئەلتەرناتیڤی نووسینی یەک فۆرم. QA §32 و نەخشەی گواستنەوە §7.21 ئەم بڕیارەیان تۆمار کرد؛ فەرهەنگ و وانە پێشتر هاوتا بوون و نەگۆڕدران. بۆ دەقی فێرخواز هەردوو زنجیرەکە بە جیا پیشان بدرێن؛ هیچ فۆرمێک بە سەردێڕی یەکگرتووی هەردوو دانەنرێت. HOLD بەردەوامە.


## 94. پشکنینی تەواوی پاشگری `-ī` و پاشگری `-man` — 2026-12-15

سەرچاوەی Belelli (2021)، §4.1، pp.213–216، نموونەکانی `döz → dözī`، `ʕarus → ʕarusī`، `xwaš → xwašī`، `dirīž → dirīžī`، `xu(b) → xubī`، `tawānā → tawānāy`، `kwilfat → kwilfatī`، `döwɫaman → döwɫamanī`، `harsīn → harsīnī` و `maša(d) → mašey` لەخۆدەگرێت. وانەی V4.11 ئەم لیستەی سەرەکییەی پێشتر هەبوو؛ فەرهەنگ V1.5 بە زیادکردنی `xubī`، `tawānāy`، `kwilfatī` و `döwɫamanī` تەواو کرایەوە. `tawānāy` بە شێوەی چاپکراو پارێزرا و هیچ segmentation ـی بێ‌بەڵگەی بۆ دانەنرا. `döwla(t) → döwlaman` لە p.216 نموونەی جیاوازی `-man` ـە و لە `döwɫaman → döwɫamanī` جیا دەکرێتەوە. جیاوازیی ناوی ئەبستراکت، ناوی چالاکی و هاوەڵناوی پەیوەندی لە تۆماری فێرخوازدا ڕوون کراوەتەوە. HOLD بەردەوامە.


## 95. پشکنینی پاشگرەکانی هاوەڵناوی ماددە و ڕەنگ — 2026-12-15

§4.1ی Belelli (2021)، p.215، `-ī(n)` بە دروستکەری هاوەڵناوی ماددە/ڕەنگ لە ناو دەناسێنێت؛ نموونەکان: `zař → zařī`، `taɫā → taɫāʔī`، `nama(d) → nameyn`، `ču → čuwī(n)`، `saŋ → sangīn`. پاشگری جیاوازی `-in` لە `bān → bānin` و `čirk → čirkin`دا هاوەڵناو دروست دەکات. وانە V4.11 جیاوازییەکەی پێشتر پاراستووە؛ فەرهەنگ V1.5 بە زیادکردنی `taɫāʔī`، `nameyn`، `čuwī(n)`، `sangīn` و `čirkin` تەواو کرایەوە. نیشانەکانی سەرچاوە وەک `(d)` و `(n)` پارێزراون و هیچ segmentation ـی بێ‌بەڵگە زیاد نەکرا. HOLD بەردەوامە.


## 96. ڕاستکردنەوەی نادڵنیاییی پاشگری `-a` لە `zuwān gwij(i)ra` — 2026-12-15

لە پشکنینی بەراوردی وانە V4.11 و فەرهەنگ V1.5دا، فەرهەنگ segmentation ـی `zuwān gwij(i)ra`ی وەک `zuwān + gwijar + -a` بە شێوەی دڵنیا پیشان دەدا. بەڵام سەرچاوە لە p.225 بە وشەی «apparently» تەنیا زیادبوونی `-a` لە کۆتاییی compound پێشنیار دەکات. فەرهەنگ ڕاست کرایەوە بۆ `zuwān + gwij(i)r + (-a?)` و تێبینیی نادڵنیایی زیاد کرا. هەروەها لە `(māɫ)hāɫunīšāndara`دا `dar` بۆ `-dar` ڕێکخرایەوە، چونکە سەرچاوە ئەوە وەک پاشگری ناوی ئەنجامدەر دەناسێنێت. نموونەکانی p.224 `qwitqwitkara` و `(māɫ)hāɫunīšāndara` لە `-a`ی دروستکەری ناوی کۆنکرێت جیاکرانەوە لە `-a-`ی ناوخۆی compound و `=a`ی clitic. وانە پێشتر ڕاست بوو؛ تەنیا فەرهەنگ و تۆماری پاشکۆ نوێ کرانەوە. HOLD بەردەوامە.


## 97. پشکنینی فراوانی کارکردی پاشگری `-a` — 2026-12-15

Rechecked Belelli (2021), §4.1, pp.214–215, and §4.3.2, p.224. The source distinguishes several attested uses of the same suffix `-a`: concrete nouns from nouns/adjectives/numerals (`sifīd → sifīda xā`; `č(ih)el → čil(l)a`); an action noun from the Present stem `xan-` (‘laugh’) → `xana`; concrete nouns after material adjectives in `-ī(n)` (`čuwīn → čuwīna`; `nameyn → nameyna`; printed `zardīna xā`); and concrete nouns after agent nouns, `qwitqwit + -kar + -a → qwitqwitkara` and `(māɫ)+hāɫu+nīšān+-dar+-a → (māɫ)hāɫunīšāndara`.

These are functions of derivational suffix `-a`, not the internal compound linker `-a-` or clitic `=a`. The learner lesson already includes the p.214 examples and the p.224 agent-noun examples; the glossary's `-a` row was expanded to cover all source examples. Preserve the source's exact parentheses and surface forms; do not infer further segmentation for `zardīna xā` or claim unrestricted productivity. HOLD remains.


## 98. پشکنینی پێشگرەکانی هەرسینی هەرسین — 2026-12-15

Verified Belelli (2021), §4.1, pp.217–218. `hām-` expresses shared possession of the quality/property of the base; examples are `sā → hāmsā`, `zāmā → hāmzāmā`, `böwī → hāmböwī`. A Persian-like borrowed variant `ham-` occurs in `hamsāda`, `hamsāya`; the source calls it a “suffix” within the prefix discussion, so the terminology inconsistency is recorded, not silently normalized. `nā-` forms privative/opposite adjectives (`xwaš → nāxwaš`, `řāhat → nāřāhat`). Arabic `lā-` is confined to occasional highly lexicalized loans (`aqaɫ → lāaqaɫ`). `bī-` ‘without’ and `bā-` ‘with’ occur in `bīkār`, `bīčāra`, `bāxavar`, `bāhuš`; source says these complex lexemes may be analyzed either as prefixation or as copulative compounds. Glossary updated to preserve both analyses; learner lesson already includes all examples and was not changed. The source's cross-reference to §4.2.1 for copulative compounds conflicts with the actual §4.3.1 heading and is recorded as a source inconsistency. HOLD remains.


## 99. پشکنینی پاشگرە بچووکایەتی و نازناو — 2026-12-15

پشکنینی بەراوردیی §4.1ی Belelli (2021)، pp.213–218، لەگەڵ وانە V4.11 و فەرهەنگ V1.5 تەواو کرا. لیستی `-aɫa`, `-üla`, `-ik/-ka`, `-ak`, `-ča`, `-čik/-čka`, `-jik` و نموونەکانی `büčik → büčkaɫa`، `mama(d) → mamüla`، `sar → sarik/sarka`، `pā → pāčik/pāčka` و `qālī → qālīča` لە بەرهەمەکاندا هاوتان. شێوەی `qālīča` بە `l`ی ئاسایی پارێزراوە. نموونەی زیادەی وانەش وەک `činjik`, `malüčik`, `tütik`, `mārmülik`, `xirtīnik`, `tatik`, `qomqomak`, `žīržīrnak`, `mamak` تۆمار کراون؛ بەڵام لەوانەوە یاسای گشتیی بەرهەمهێنان یان هاوتاییی واتاییی هەموو پاشگرەکان دانانرێت. ئاگاداریی سەرچاوە لەبارەی بنەی بەکارهێنەنەکراو بە تەنیا و لاوازیی واتای بچووکایەتی پارێزراوە. وانە و فەرهەنگ پێویستیان بە دەستکاری نەبوو؛ تۆماری QA §38 نوێ کرایەوە. HOLD هەر بەردەوامە.


## 100. پشکنینی پاشگرەکانی ناوی ئەنجامدەر و ناوی کردار — 2026-12-15

پشکنینی بەراوردیی Belelli (2021)، §4.1 و §4.3.2، تەواو کرا. `-ar` و `-ān` بۆ دروستکردنی ناوی ئەنجامدەر و ناوی کردار لە بنەی ئێستای کردار باس کراون؛ ڕەچەڵەکی فارسیی `-ān` وەک ئەگەری نووسەر پارێزراوە. پاشگرەکانی `-kar`, `-dar`, `-xwar`, `-gīrān`, `-banān` لە بەردەوامیی لیستی §4.1دا بە نیشانەی پاشگر و gloss ـی تایبەتیان هاتوون. لە §4.3.2دا وشەی تەواوی وەک `šīrxwar`, `fātakar`, `xanabanān` و `(māɫ)hāɫunīšāndara` بە compound analysis شیکراونەتەوە؛ ئەم دوو ئاستەی شیکردنەوە ناکۆک نین. `dasgīrānī` پاشگری دواتری `-ī` لە `-gīrān` جیا دەکاتەوە، و `ziɫatirik` بە نموونەی جیاواز پارێزراوە چونکە `tirik-` بنەی ئێستای کردارە، نەک پاشگر. تۆماری سەرچاوە بە 2.6 فراوان کرا؛ وانە و فەرهەنگ پێشتر هاوتا بوون و نەگۆڕدران. QA §39 زیاد کرا. هیچ فۆرمی نوێ یان یاسای بەرهەمهێنانی بێ‌بەڵگە زیاد نەکرا. HOLD بەردەوامە.


## 101. پشکنینی پاشگرەکانی ناوی شوێن، قاپ و کەلوپەل — 2026-12-15

بەپێی Belelli (2021)، §4.1، p.216، `-(i)ssān` بە بنەی کرداری ‘to place, set’ پەیوەستە و ناوی شوێن دروست دەکات؛ نموونەکان `bīmārissān`, `lakissān`, `lořissān` ـن، و سەرچاوە هەمان پاشگر لە ناوی وەرزەکانی `zim(is)sān` ‘winter’ و `tāw(is)sān` ‘summer’دا دەبینێت. وانە هەموو پێنج فۆرمەکەی هەبوو؛ فەرهەنگ دوو ناوی وەرزی نەگرتبوو، بۆیە زیاد کران.

`-dā(n)` ناوی قاپ لە ناوەوە دروست دەکات؛ نموونەی چاپکراو `āyl` ‘child’ → `āyldā(n)` ‘womb’ ـە. پێناسەی گشتیی سەرچاوە پارێزراوە، بەڵام یەک نموونە بەڵگەی بەرهەمهێنانی بێ‌سنوور نییە. `-wāna/-wānik` بە بنەی کرداری ‘to bind, tie’ پەیوەستن و ژمارەیەکی سنووردار ناوی کەلوپەل و زیوەر دروست دەکەن: `kilik → kilkawāna` ‘ring’ و `mil → milwānik` ‘necklace’.

تۆماری سەرچاوە بە 2.7 فراوان کرا؛ ڕیزی پاشگری وانە ڕوون کرایەوە؛ فەرهەنگ دوو نموونەی وەرزی و پەیوەندیی بنەی کرداری زیاد کرد؛ QA §40 تۆمار کرا. هیچ فۆرمی نوێی لەکی یان یاسای بەرهەمهێنانی بێ‌بەڵگە زیاد نەکرا. HOLD بەردەوامە.


## 102. پشکنینی پاشگرەکانی ناوسازی و هاوەڵناو/ئاوەڵکار — 2026-12-15

بەپێی Belelli (2021)، §4.1، p.217، `-ānī` ناو لە ناو دروست دەکات (`lif → lifānī` ‘twin’)؛ `-(y)atī` ژمارەیەکی کەم ناو لە ناو دروست دەکات (`āzīyatī` ‘mourning’). `-āna` هەم ناو و هەم adjective-adverbs دروست دەکات (`čaq → čaqāna` ‘finger snapping’) و یەکەمی lexeme ـی ئاوەڵکاریی `šabānaruz`یش بەو پاشگرە دروست کراوە. `-akī` هاوەڵناو یان ئاوەڵکار لە ناو، هاوەڵناو یان ئاوەڵکار دروست دەکات (`šöw → šöwakī` ‘at night’).

وانە V4.11 و فەرهەنگ V1.5 پێشتر ئەم فۆرم و نموونانەیان تۆمار کردبوو؛ دەستکاری نەکران. تۆماری سەرچاوە بە 2.8 فراوان کرا و QA §41 زیاد کرا. پاشگرەکان بە پێی پۆلی وشەیی و سنووری بەڵگەکە جیا کراونەتەوە؛ هیچ یاسای بەرهەمهێنانی گشتی یان فۆرمی نوێی لەکی دروست نەکرا. HOLD بەردەوامە.

## 103. پشکنینی بەراوردیی دووبارەکردنەوە و چاکسازیی بنەی `dūr` — 2026-12-15

بەراوردی Belelli (2021)، §4.2، pp.218–220، وانە V4.11، فەرهەنگ V1.5 و تۆماری سەرچاوە ئەم پۆلانەی پشتڕاست کردەوە: دووبارەکردنەوەی ڕاستەوخۆ (`töntön`, `zīzī`)، دەنگ‌لێکچوو (`taktak`, `čiřčiř`, `wāpwāp`, `qwitqwit`, `myowmyow`)، بە linker ـی `-a-` (`kizakiz`)، بە کلیتیکی `=ö` (`qwitöqāt`)، بە توخمی ناوەڕاستی نادڵنیای `-e-` (`düredür`)، بە کۆی شکاندراوی عەرەبی (`řasmřosüm`)، بە گۆڕینی بزوێن و دەنگی سەرەتایی بۆ واتای گشتی/کۆیی، دووبارەکردنەوەی دەنگی بەرهەمدار (`xiftilīxiftān`, `nāzīlīnāzān`)، و پێکهاتە دابەشکارییەکان (`māɫa māɫ`, `viɫāta viɫāt`, `šara šar`, `sarbāna sarbān`, `yaka yak`).

پشکنینی وێنەی لاپەڕەی چاپکراوی 219 کە لە بەشی 72 تۆمار کراوە، بنەی `düredür` بە `dūr` پشتڕاست دەکاتەوە، نەک `dür`. بۆیە وانە، فەرهەنگ و تۆماری سەرچاوە چاک کرانەوە بۆ `dūr → düredür`. نادڵنیاییی `-e-` هەر پارێزراوە؛ segmentation ـی زیاتر دانەنرا. `kišmiš (?)` وەک نموونەی نادڵنیا ماوەتەوە. `xana va xana` تەنیا نموونەی corpus ـی هارسینە کە `va`ی تەواو لە نێوان دوو بەشەکەیە؛ پەیوەندیی ئەگەریی بە کۆتایی `-a` و کلیتیکی `=a` نادڵنیا ماوەتەوە.

QA §42 زیاد کرا. جیاوازیی `-a-`، `=ö`، `=a` و `va` پارێزراوە. هیچ فۆرمی نوێی لەکی یان یاسای بەرهەمهێنانی بێ‌بەڵگە زیاد نەکرا. HOLD بەردەوامە.

## 104. پشکنینی تەواوی پێکهاتە هاوبەشەکان (§4.3.1) — 2026-12-15

بەراوردی دەقی Belelli (2021)، §4.3.1، pp.220–222، ئەم ژێرگرووپانە پشتڕاست دەکاتەوە: ناو + ناو (`damřü`, `žinšü`, `darpeykar`, `šöso`, `daspā`)؛ هاوەڵناو + هاوەڵناو (`taktanyā`, `kamkwitī`)؛ پێکهاتە بە کلیتیکی هاوبەندیی `=ö` (`fitöfāmīl`, `qāčöqwil`)؛ گۆڕاوی ئارەزوومەندانە `damřü ~ damöřü`؛ و توخمی ڕەچەڵەکی پێشئامرازی لە `(gwiɫ) baraftāw` ‘sunflower’.

سەرچاوە هەردوو توخمەکەی copulative compound بە سەری واتایی دەناسێنێت؛ زۆرجار هاوواتا یان تەواوکەری یەکترن و واتای یەکگرتوویی/کۆیی دەدەن. `=ö` conjunction/clitic ـە، نەک linker ـی مۆرفۆلۆژی. لە `damřü ~ damöřü`دا هەبوون و نەبوونی conjunction واتا ناگۆڕێت. لە `(gwiɫ) baraftāw`دا `gwiɫ` بە کەوانەی سەرچاوە پارێزراوە؛ `bar` توخمی prepositional-origin ـە.

وانە V4.11 نموونەکان و جیاوازییەکان لەخۆ گرتبوو و دەستکاری نەکرا. فەرهەنگ V1.5 بە نموونەکانی `taktanyā`, `kamkwitī`, `fitöfāmīl`, `qāčöqwil`, `damöřü`, `(gwiɫ) baraftāw` تەواو کرا؛ gloss ـی نادڵنیای `daspā`یش بە شێوەی سەرچاوە ڕێکخرایەوە. تۆماری سەرچاوە بە 7.6 فراوان کرا و QA §43 زیاد کرا. هیچ فۆرمی بێ‌بەڵگە یان یاسای بەرهەمهێنانی گشتی دروست نەکرا. HOLD بەردەوامە.

## 105. پشکنینی بەراوردیی لێکدراوی دیاریکەر (§4.3.2) — 2026-12-15

بەراوردی Belelli (2021)، §4.3.2، pp.222–225، وانە V4.11 و فەرهەنگ V1.5 ئەم پۆلانەی پشتڕاست کردەوە: وەسەر پێش سەرەکی لە پەیوەندیی خێزانی (`šübirā`, `birāžin`, `bowažin`, `hāɫužin`, `mamužin`)؛ سەرەکی پێش وەسەر لە ناو+ناو (`kwiř pādišā`, `kaf köwš`, `kaf das`, `mič das`, `kwinā pit`, `ban kilik`, `pišt čam`, `žīr baqaɫ`, `sarčupī`, `sarā`)؛ ناوی خاوەندار (`sā māɫ`, `sāhib ʕazā`)؛ وشەی کۆتایی-توخمی (`tafrīgā(h)`, `mirdašurxāna`)؛ و پێکهاتەی بەشداربووی کردار/agent (`šīrxwar`, `fātakar`, `xanabanān`, `(māɫ)hāɫunīšāndara`, `dasgīrānī`, `nāmzadī`).

جیاوازیی `hāɫu` «خاڵ/برای دایک» و `mamu` «مام/برای باوک» پارێزراوە. `sā` لە `sā māɫ` سەرەکییە؛ `sāhib` لە `sāhib ʕazā` لەلایەن سەرچاوەوە وەک سەرەکیی کەمتر یەکگرتوو باس کراوە. لە `sarā`دا بنەی دووەم `āw/āv` ـە، بەڵام فۆرمی تەواوی چاپکراو `sarā` ـە. `gā(h)` و `xāna` لە هەندێک فۆرمدا دەتوانن وەک پاشگری ناوسازیش شیکاری بکرێن، هەرچەندە وشەی تەواو لە §4.3.2دا لە compound analysis ـدا هاتووە.

نادڵنیاییی `zuwān gwij(i)ra` پارێزراوە؛ پاشگری کۆتایی `-a` تەنیا بە «apparently» پێشنیار کراوە. لە `māŋašöw` و `pīražin`دا `-a-` بە جیا دابەش نەکراوە، چونکە سەرچاوە segmentation ـی چاپکراوی ئەوەی نادات. پاشگرەکانی §4.1 لە شیکردنەوەی وشەی تەواوی §4.3.2 جیا پارێزراون؛ `-a`ی کۆتاییی `qwitqwitkara` و `(māɫ)hāɫunīšāndara`یش لە `-a-` و `=a` جیاوازە.

وانە و فەرهەنگ نموونەکان و gloss ـە پەیوەندیدارەکانیان پێشتر لەخۆ گرتبوو؛ هیچ دەستکاریی فێرخواز-ئامادە پێویست نەبوو. تۆماری سەرچاوە بە 7.7 فراوان کرا و QA §44 زیاد کرا. هیچ فۆرمی نوێی لەکی یان یاسای بەرهەمهێنانی بێ‌بەڵگە زیاد نەکرا. HOLD بەردەوامە.

## 106. پشکنینی لێکدراوی دیاریکەری وەسفی و سنووری بەستەر/پاشگر (§4.3.2، p.225) — 2026-12-15

پشکنینی بەشی descriptive determinative compounds لە Belelli (2021)، p.225، تەواو کرا. سەرچاوە head noun لەگەڵ ناوی apposition یان هاوەڵناوی وەسفی دەناسێنێت؛ qualifier دەتوانێت پێش یان دوای head بێت و دوو توخمەکە بە -a- ببەسترێنەوە یان بێ بەستەر بن. نموونەکان: dasabirā, māŋašöw, kaɫašer, dā kaɫiŋ, bowa kaɫiŋ, zuwān gwij(i)ra, kalāsyāw, bīvažin, pīramard, pīražin, kamdas, xwiš(h)āɫ, badbaxt, řīčarmī, lampiř.

وانە V4.11 و فەرهەنگ V1.5 پێشتر ئەم نموونانە و gloss ـە سەرچاوەییەکانیان لەخۆ گرتبوون؛ دەستکارییان پێویست نەبوو. نادڵنیاییی پاشگری کۆتایی -a لە zuwān gwij(i)ra پارێزرا. -a- وەک compound linker ـی ناوەڕاست، -ā- وەک بەستەری دەنگیی دەگمەن، =a وەک compound marker ـی open/free compound، و -a وەک پاشگری کۆتایی لە شوێنی بەڵگەدار جیا پارێزران. -īی دواتر لە dasgīrānīیش derivation ـە، نەک linker.

ئەنجام: بەشی descriptive لەگەڵ dependent audit ـی §7.7 تەواو کرا؛ هیچ segmentation ـی بێ‌بەڵگە، فۆرمی نوێی لەکی یان یاسای بەرهەمهێنانی گشتی زیاد نەکرا. QA §45 زیاد کرا. HOLD بەردەوامە.
## 107. پشکنینی یەکگرتووی بانکەی هەڵسەنگاندن و نەخشەی دەقی فێرخواز — 2026-12-15

لە بەراوردی وانە V4.11، فەرهەنگ V1.5، بانکەی مامۆستا، وەشانی خوێندکار و نەخشەی گواستنەوەی دەقی لەکی دوو ناهاوتایی دۆزرایەوە و چاک کرانەوە:

1. لە وەڵامی چاوەڕوانکراوی پرسیاری 11 و تێبینیی وێنەی p.219دا بنەی `düredür` بە `dūr` ڕاست کرایەوە؛ نادڵنیاییی `-e-` پارێزرا.
2. لە نەخشەی گواستنەوەدا `māŋ-a-šöw` لابرا و فۆرمی چاپکراوی `māŋašöw` جێگیر کرا؛ segmentation ـی `-a-` نابێت بەبێ نیشاندانی سەرچاوە زیاد بکرێت.

وەشانی خوێندکار پرسیاری 11ی هەمان بانکەی هەیە و وەڵامنامەی تێدا نییە؛ بۆیە دەستکاریی نەکرا. وانە و فەرهەنگیش پێشتر لەگەڵ شیکردنەوەی ڕاستدا هاوتا بوون. QA §46 زیاد کرا. هێشتا بانکەکە پێویستی بە پشکنینی تەواوی سەرچاوە-بۆ-پرسیار، هەڵسەنگاندنی ئاستی قورسایی و تاقیکردنەوەی مامۆستا/خوێندکار هەیە. دەقی فێرخواز-ئامادەی لەکی هێشتا ئامادە نییە؛ HOLD بەردەوامە.


## 108. چاکسازیی پرسیاری 5 و جیاکردنەوەی دوو کارکردی =a — 2026-12-15

پشکنینی §§3.1.5.2 و 3.1.6.2ی Belelli (2021) نیشانی دا نووسینی =a لە دوو کارکردی جیاوازدا هاتووە: compound marker ـی open/free compound لە §3.1.5.2، و demonstrative particle لە §3.1.6.2. هەردووکیان نابێت بە یەک مۆرفیم یان بە کلیتیکێکی گشتی یەکسان بکرێن. ئەمە لە Q5ی بانکەی مامۆستا و وەشانی خوێندکاردا ڕوون نەبوو؛ هەڵبژاردەی B ڕاست کرایەوە بۆ دیاریکردنی کارکردی §3.1.5.2. فەرهەنگیش ڕاست کرایەوە و بنەی düredür لە تێبینیی کۆندا بە dūr یەکخرا. QA §47 زیاد کرا. HOLD بەردەوامە.


## 109. پشکنینی پرسیارەکانی 1 و 8–12 و ڕێکخستنی دووبارەبوونەوە — 2026-12-15

لە پشکنینی بانکەی هەڵسەنگاندن بەرامبەر وانە V4.11 و تۆماری سەرچاوەدا، Q1 ڕوونتر کراوە: پرسیارەکە ئێستا بە تایبەتی لەسەر ناونیشانی بەشە فەرمییەکانی §4.3 ـە (Copulative و Determinative)، چونکە پێشەکیی کتێب پۆلێنێکی گشتی‌تر بەکاردەهێنێت. Q8 هێشتا نموونەکانی -(a)vān و Fattah دەپشکنێت؛ Q12 کە هەمان بابەتی Q8ی دووبارە دەکردەوە گۆڕدرا بۆ سنووری segmentation ـی -a- لە māŋašöw و pīražin. وەشانی خوێندکار لەگەڵ پرسیارە نوێکان هاوتا کرا؛ وەڵام و rubric ـی مامۆستاش نوێ کرانەوە. QA §48 زیاد کرا. پشکنینی distractor، قورسایی و pilot هێشتا ماون؛ HOLD بەردەوامە.


## 110. پشکنینی Q9–Q11 و ڕێنمایی خاڵدان — 2026-12-15

Q9 بەرامبەر §4.1، p.218 پشتڕاست کرایەوە: `sā` واتای ‘shadow’ ـە و `hām-` پەیوەندیی هاوبەشیی ئەو تایبەتمەندییە دەگەیەنێت؛ `hāmsā` بە واتای ‘neighbour’ و بە شیکردنەوەی وشەیی ‘one who shares the (same) shadow’ هاتووە. Q10 سنووری توێژینەوەکە بە هارسینیی هەرسین دەبەستێتەوە و داوای بەڵگەی بەراوردی بۆ گشتاندن دەکات. Q11 دوو نادڵنیاییی سەرچاوەیی بە دروستی دەپارێزێت: `daspā (?)` لە p.221 و linker ـی ناوەڕاستی `-e-` لە `düredür` لە p.219؛ بنە `dūr` ـە و شیکردنەوەی `-e-` یەکلاکەرەوە نییە. هیچ گۆڕانکارییەک لە پرسیار و وەڵامەکاندا پێویست نەبوو. QA §49 زیاد کرا؛ distractor، قورسایی و pilot هێشتا ماون. HOLD بەردەوامە.


## 111. پشکنینی distractor ـەکانی Q1–Q8 — 2026-12-15

لە بانکەی مامۆستادا بەشی 7 زیاد کرا: هۆکاری هەڵەبوونی هەر هەڵبژاردەی هەڵە و ئەو تێگەیشتنە هەڵەیەی دەستنیشانی دەکات. پشکنینەکە تێکەڵکردنی ئاستی پۆلێنکردن لە Q1–Q2، جۆرەکانی compound لە Q3–Q4، جیاوازیی `-a-` و `=a` لە Q5، مشتەق/پێکهاتەی خێزانی لە بەرامبەر onomatopoeia لە Q6، جیاوازیی reduplication و copulative لە Q7، و سەرچاوەی نموونەکانی `-(a)vān` لە Q8 دەگرێتەوە. وەشانی خوێندکار و دەقی پرسیارەکان نەگۆڕان.

خاڵی پێویست بە pilot: هەندێک distractor لە Q1/Q2 زۆر ئاسانن؛ لە Q6یش هەموو هەڵبژاردە هەڵەکان لە پرۆسەیەکی جیاوازن و لەوانەیە پرسیارەکە ئاسان بکەن. پێش گۆڕین، هەڵبژاردنی هەڵە و کاتی وەڵامدانەوە لە تاقیکردنەوەی نموونەیی بپێورێت. QA §50 زیاد کرا. HOLD بەردەوامە.


## 112. هاوتاکردنی ئامانجی فێربون و ئاستی بیرکردنەوەی پرسیارەکان — 2026-12-15

لە بانکەی مامۆستادا بەشی 8 زیاد کرا و Q1–Q12 بە ئامانجی فێربون، ئاستی بیرکردنەوە، جۆری بەڵگە/وەڵام و تێبینیی دیزاین هاوتا کران. پۆششی پرسیارەکان لە پۆلێنکردنی بنەڕەتییەوە دەگاتە شیکردنەوەی پرۆسە، سەرچاوەناسی، شیکردنەوەی وشە، سنووری گشتاندن و پاراستنی نادڵنیایی. دووبارەبوونی ئامانجی Q1/Q2 و ئاسانبوونی ئەگەری Q6 وەک گریمانەی پێویست بە pilot تۆمار کران، نەک وەک ئەنجامی پێوانەکراو. دەقی پرسیار و وەشانی خوێندکار نەگۆڕان. QA §51 زیاد کرا؛ HOLD بەردەوامە.


## 113. پشکنینی هاوتاییی ئامانجەکانی هەڵسەنگاندن لەگەڵ وانە و وەشانی خوێندکار — 2026-12-15

وانەی V4.11، بانکەی مامۆستا و وەشانی خوێندکار بەراورد کران. ناوەڕۆکی وانە بەڵگەی پێویست بۆ هەموو ١٢ پرسیارەکە دەگرێتەوە: پۆلێنی compounding، نموونەکانی dependent و copulative، جیاوازیی `-a-` و `=a`، نموونەکانی reduplication، سەرچاوەی `gāvān` و `bāqavān`، `hāmsā`، سنووری هارسین، نادڵنیاییی `daspā` و `düredür`، و پاراستنی segmentation ـی پشتڕاست‌نەکراوی `māŋašöw` و `pīražin`. پشکنینی ئۆتۆماتیکیی دەقی پرسیارەکان پشتڕاستی کردەوە کە ١٢ لە ١٢ پرسیاری بانکەی مامۆستا لەگەڵ وەشانی خوێندکار یەکسانن. تاقیکردنەوەی ٥ پرسیاری ناو وانە جیاوازە و وەک ڕاهێنانی زیادە دەمێنێتەوە. هیچ گۆڕانکاریی ناوەڕۆک پێویست نەبوو. Q1/Q2 هێشتا ئامانجی هاوشێوەیان هەیە و پێویستیان بە پێوانەی pilot هەیە؛ Q8 پێویستە لە وانەوتنەوەدا بە ڕوونی باس بکرێت. QA §52 زیاد کرا. ئەمە پشکنینی بەڵگەنامەییە، نەک pilot یان پەسەندکردنی کۆتایی. HOLD بەردەوامە.


## 114. کەلێنی پۆششی هەڵسەنگاندنی Derivation — 2026-12-15

پشکنینی قووڵتری پۆششی ئامانجەکان نیشانی دا کە هاوتاییی Q1–Q12 لەگەڵ وانە بە مانای پۆششی هاوسەنگ نییە. Q1–Q7 زۆربەی Compounding/Reduplication دەپێون؛ Q8 سەرچاوەی `-(a)vān` و Q9 پێشگری `hām-` دەکۆڵێتەوە؛ Q10–Q12 سنووری سەرچاوە، نادڵنیایی و segmentation دەپێون. بەڵام پرسیارێکی ڕاستەوخۆ بۆ ناسینەوەی بنە و پێشگر/پاشگر، یان پێوانەکردنی Derivation بە شێوەی گشتی نییە. بانکەی مامۆستا §8.1 و QA §53 ئەم کەلێنەیان تۆمار کرد. پێشنیار کرا پرسیارێکی شیکاریی پشتبەستوو بە نموونەکانی فێرکراو زیاد بکرێت یان دوای pilot پرسیارێکی هاوشێوە/کەم‌پۆش بگۆڕدرێت. هیچ پرسیارێک ئێستا زیاد یان گۆڕدراو نییە؛ HOLD بەردەوامە.


## 115. داڕشتنی پێشنیاری پرسیاری Derivation — 2026-12-15

لە بانکەی مامۆستادا §8.2 زیاد کرا: پرسیارێکی پێشنیارکراوی ٦ خاڵی لەسەر دوو نموونەی فێرکراوی وانە `zař → zargar` و `xwaš → nāxwaš`. خوێندکار دەبێت بنەڕەت، مۆرفیمی زیادکراو و پێشگر/پاشگر بوون و کارکردی واتایی دیاری بکات. Rubric ـەکە بۆ هەر نموونە ٣ خاڵە. ئەم داڕشتنە بە نموونەکانی وانە و سەرچاوە سنووردارە؛ هیچ وشەی نوێ یان بانگەشەی بەرهەمداریی بێ‌بەڵگە زیاد نەکراوە. پرسیارەکە تەنیا پێشنیاری مامۆستایە، نەک بەشێک لە بانکەی ١٢ پرسیاریی ئێستا یان وەشانی خوێندکار. QA §54 زیاد کرا؛ پێویستی بە پەسەندی مامۆستا و pilot هەیە. HOLD.


## 116. پشکنینی بەڵگە و هاوتاییی پێشنیاری Derivation — 2026-12-15

پێشنیاری پرسیاری §8.2ی بانکەی مامۆستا بەرامبەر §§2.1 و 2.4ی وانەی V4.11 و فەرهەنگی V1.5 دووبارە پشکنرا. هەردوو نموونەکە بە ڕوونی لە وانەدا فێر کراون: `zař → zargar` لە خشتەی پاشگری `-gar` بە gloss ـی «زێڕنگەر» هاتووە؛ `xwaš → nāxwaš` لە خشتەی پێشگری `nā-` بە gloss ـی «نەخۆش» هاتووە. وانە Derivation بە زیادکردنی مۆرفیم لە سەرەتا یان کۆتاییی بنەڕەت پێناسە دەکات و جیاوازیی پێشگر و پاشگر ڕوون دەکاتەوە. فەرهەنگیش هەمان فۆرم و کارکردەکان پشتڕاست دەکاتەوە. هیچ ناکۆکییەکی ناوەڕۆکی نەدۆزرایەوە و هیچ دەست‌کارییەک لە وانە، فەرهەنگ، بانک یان وەشانی خوێندکار پێویست نەبوو.

ئەمە تەنیا پشکنینی بەڵگەنامە و هاوتاییی ناوخۆییە؛ ئاستی قورسایی، ڕوونی بۆ فێرخواز، کاتی وەڵامدانەوە، یەکسانیی خاڵدان و پەسەندی مامۆستا ناپێوێت. پێشنیارەکە هێشتا تەنیا بۆ مامۆستایە و پەسەند نەکراوە؛ پێویستی بە پێداچوونەوەی سەربەخۆ و pilot هەیە. HOLD بەردەوامە.


## 117. پشتڕاستکردنەوەی نەبوونی پێشنیاری Derivation لە وەشانی خوێندکار — 2026-12-15

وەشانی تەواوی خوێندکاری بانکەی هەڵسەنگاندن پشکنرا. هیچ‌کام لە دوو نموونەی پێشنیارکراو (`zař → zargar` و `xwaš → nāxwaš`) و هیچ بەشی وەڵام/ڕێنمایی خاڵدانی مامۆستا لە وەشانی خوێندکاردا نییە. بەمە پشتڕاست کرایەوە کە پێشنیارەکە بۆ فێرخوازان نەچووەتە ناو و وەشانی ١٢ پرسیاریی خوێندکار هێشتا دەست‌نەخوراوە. ئەمە پشکنینی بوون/نەبوونی ناوەڕۆکە، نەک دووبارە پشکنینی تەواوی هەموو ١٢ پرسیار. پەسەندی مامۆستا و pilot هێشتا ماون؛ HOLD.


## 118. هاوتاکردنی داواکاریی Q12 و rubric — 2026-12-15

لە پشکنینی Q12دا پرسیار، وەڵامی چاوەڕوانکراو، rubric، وەشانی خوێندکار و Source Audit §7.8 بەراورد کران. پرسیارەکە هەردوو نموونەی `māŋašöw` و `pīražin` دەخوازێت، بەڵام rubric ـی پێشوو بۆ خاڵی یەکەم تەنیا ناوبردنی یەک نموونەی بەس دەزانی. ئەمە کەمێک ناتەبایی لە نێوان داواکاریی دوو نموونە و خاڵداندا دروست دەکرد. rubric ـی بانکەی مامۆستا ڕێکخرایەوە: (١) ناساندنی هەردوو فۆرمی چاپکراو؛ (٢) ڕوونکردنەوەی ئەوەی سەرچاوە پێکهاتەکان دەدات بەڵام `-a- لە هیچ‌کامدا بە ڕوونی segmentation ناکات؛ (٣) جیاکردنەوەی یاسای گشتیی linker لە بەڵگەی تایبەتیی segmentation. ئەم ڕێکخستنە لەگەڵ Source Audit §7.8 هاوتایە و هیچ بانگەشەیەکی زمانەوانیی نوێ زیاد ناکات. دەقی پرسیاری خوێندکار نەگۆڕدرا، بۆیە پرسیارەکانی مامۆستا و خوێندکار هەر هاوتان. وەڵامی مامۆستا بۆ خوێندکار زیاد نەکرا. پێویستی بە پەسەندی مامۆستا و pilot هێشتا ماوە؛ HOLD.


## 119. نوێکردنەوەی checklist ـی QA بۆ بانکەی هەڵسەنگاندن — 2026-12-15

لە کۆتاییی بانکەی مامۆستادا checklist ـێکی کۆن هێشتابووەوە کە ئاماژەی بە V4.9 دەکرد، لە کاتێکدا هاوتاکردنی Q1–Q12 لەگەڵ دەقی تەواوی V4.11 تەواو بوو و هاوتاییی دەقی وەشانی خوێندکار و rubric ـیش بە جیا پشکنرابوو. ئەو خاڵە کۆنە بە دوو خاڵی جیاواز نوێ کرایەوە: پشکنینی V4.11 و هاوتاییی وەشانی خوێندکار وەک تەواوبوو تۆمار کرا؛ پشکنینی سەربەخۆی مامۆستا لەگەڵ PDF ـی سەرچاوە و پەسەندکردنی کۆتایی هێشتراوەتەوە وەک کارێکی ماوە. پێوانەکردنی قورسایی و pilot هێشتا تەواو نەبوون. هیچ پرسیارێک و وەشانی خوێندکار نەگۆڕدرا. ئەمە تەنیا ڕاستکردنەوەی دۆخی تۆمارە؛ HOLD بەردەوامە.


## 120. تێبینیی نوێکردنەوەی دۆخی پشکنینی سەرچاوە تا پرسیار — 2026-12-15

لە تۆمارە کۆنەکانی QA، بە تایبەتی §46 و §52، هێشتا باس لەوە دەکرا کە پشکنینی تەواوی سەرچاوە تا پرسیار ماوە. ئەو دۆخە دواتر بە پشکنینەکانی §§48–53 و ڕێکخستنی rubric ـی Q12 لە §57 نوێ کراوەتەوە. دۆخی ئێستا: (١) هەموو ١٢ پرسیار لەگەڵ وانەی V4.11 و بەڵگەکانی source audit پشکنراون؛ (٢) دەقی هەموو ١٢ پرسیاری مامۆستا و خوێندکار هاوتا پشتڕاست کراوەتەوە؛ (٣) پشکنینی سەرچاوە و rubric ـی Q9–Q11 تۆمار کراوە؛ (٤) ناتەباییی داواکاری و rubric ـی Q12 چاک کراوەتەوە و read-back پشتڕاستی کردووەتەوە؛ (٥) پێشنیاری Derivation تەنیا بۆ مامۆستایە، لەگەڵ وانە و فەرهەنگ پشتڕاست کراوە، بەڵام پەسەند نەکراوە و لە وەشانی خوێندکاردا نییە. کارە ماوەکان: پشکنینی سەربەخۆی مامۆستا لەگەڵ PDF ـی سەرچاوە، پێداچوونەوەی پەروەردەیی و قورسایی، و pilot ـی مامۆستا/خوێندکار؛ هیچ ئەنجامی pilot نییە. تۆمارە کۆنەکان وەک مێژووی کار پارێزراون و نەسڕاونەتەوە. بڕیاری ئێستا هەر NOT READY / HOLD ـە بۆ بەکارهێنانی فەرمی یان بڵاوکردنەوە.


## 121. تەواوکردنی crosswalk ـی ژێربەشەکانی وانە V4.11 — 2026-12-15

سەرتاپای سەردێڕەکانی وانەی Harsini Word Formation V4.11 (§§2–8) لەگەڵ نەخشەی گواستنەوەی فێرخواز بەراورد کرا. خشتەی کۆنی نەخشەکە سێ پرۆسەی سەرەکیی دەگرتەوە، بەڵام هەموو ژێربەشەکان بە ناوی خۆیان لە crosswalk ـدا دیار نەکرابوون. §7.26ی نەخشە زیاد کرا و بۆ پاشگرەکان، پێشگرەکان، حەوت جۆری reduplication، copulative و هەردوو جۆری determinative compounds، جیاوازیی -a- و =a، پوختە، کویز و سەرچاوەکان داواکاریی گواستنەوە و سنووری بەڵگە دیاری کرا. ئەمە چاکسازیی تەواوی نەخشە و تۆمارە، نەک وەرگێڕانی دەقی فێرخواز: هیچ زاراوەی لەکی، ڕستەی فێرخواز، نموونەی نوێ، دەقی وانە، فەرهەنگ یان پرسیاری هەڵسەنگاندن دروست یان گۆڕدراوە. خوێندنەوەی دووبارەی هەرسێ فایلەکە پێویستە. دەقی فێرخواز بە لەکی، پشتڕاستکردنەوەی شێوەزار/تۆن و پێداچوونەوەی سەربەخۆ هێشتا ماون؛ HOLD بەردەوامە.


## 122. پشتڕاستکردنەوەی وردی سەردێڕەکانی وانە — 2026-12-15

فایلی تەواوی وانەی V4.11 دووبارە خوێندرایەوە و سەردێڕەکانی Markdown ڕاستەوخۆ دەرهێنران. crosswalk ـی §7.26ی نەخشەی گواستنەوە هەموو پێکهاتەی فێرکارییەکە دەگرێتەوە: پێشەکی و ئامانجەکان؛ §2 و ژێربەشەکانی 2.1–2.4؛ §3 و ژێربەشەکانی 3.1–3.7؛ §4 لەگەڵ Copulative لە 4.1 و Determinative لە 4.2، بە Dependent لە 4.2.1 و Descriptive لە 4.2.2؛ هەروەها §§5–8 بۆ جیاوازیی -a- و =a، پوختە، کویزی پێنج‌پرسیاری و سەرچاوەکان. ژمارەی ڕاستی بەشی لێکدراوەکان لە خودی وانەدا §4.2.1 و §4.2.2 ـە؛ ژمارەی کۆنی کتێبی سەرچاوە §4.3.1 و §4.3.2 بۆ هەمان جۆرەکانە و نابێت لەگەڵ ژمارەی وانە تێکەڵ بکرێت. هیچ سەردێڕێکی ون لە crosswalk ـدا نەدۆزرایەوە. ئەمە تەنیا پشکنینی داپۆشینی سەردێڕەکانە، نەک پشتڕاستکردنەوەی زمانەوانی یان پەسەندکردنی دەقی فێرخواز. هیچ ناوەڕۆکی وانە یان فێرخواز نەگۆڕدرا. HOLD بەردەوامە.


## 123. خشتەی یەکگرتووی نیشانە هاوشێوەکان — 2026-12-15

خشتەی §7.27ی نەخشەی گواستنەوە زیاد کرا بۆ جیاکردنەوەی `-a-`ی linker، `-ā-`ی linking vowel ـی دەگمەن، `=a`ی open/free compound، `=a`ی demonstrative particle، شیکردنەوەی ئاراستەیی/دابەشکاریی `=a` لە reduplication، `=ö`ی conjoining clitic، و `-a`ی پاشگری کۆتایی. بۆ هەر یەک بەڵگە و سنووری segmentation دیاری کرا؛ بە تایبەتی نادڵنیاییی `zuwān gwij(i)ra` و پاراستنی فۆرمی چاپکراوی `māŋašöw`، `pīražin` و `yaka yak`. ئەمە ڕوونکردنەوەی مامۆستایییە و هیچ دەقی وانە، فەرهەنگ، دەقی فێرخواز بە لەکی یان پرسیاری هەڵسەنگاندن نەگۆڕدرا. خوێندنەوەی دووبارە پێویستە؛ HOLD بەردەوامە.


## 124. پشکنینی هاوتاییی پاشگرەکانی ناوی ئەنجامدەر و کردار — 2026-12-15

وانە V4.11 §2.1، فەرهەنگ V1.5 و Source Audit §§2.6 و 7.6 بەراورد کران. هەموویان جیاوازیی نێوان `-ar/-ān` ـی ناسێنراوی سەرچاوە بۆ ناوی ئەنجامدەر/کردار و فۆرمە جیاوازەکانی `-kar`، `-dar`، `-xwar`، `-gīrān` و `-banān` دەپارێزن. نموونە چاپکراوەکان `šīrxwar`، `fātakar`، `xanabanān`، `(māɫ)hāɫunīšāndara` و `dasgīrānī`ن. جیاوازیی نێوان inventory ـی پاشگر لە ئاستی derivation و شیکردنەوەی compound ـی وشەی تەواو لە §4.3.2دا دروستە؛ `-a` و `-ī`ی کۆتایی نابێت لەگەڵ `-a-`ی ناوەڕاست تێکەڵ بکرێن. هیچ ناهاوتایییەک کە پێویستی بە دەستکاری هەبێت نەدۆزرایەوە. سنوورەکان: فۆرمە پێنجەکە بە میکانیکی لە `-ar/-ān` دابەش مەکرێن؛ لە نموونەی تاکەوە بەرهەمداریی بێ‌سنوور مەسەلمێنە؛ ڕەچەڵەکی `-ān` بە گومانەوە بپارێزە. هیچ وانە، فەرهەنگ، دەقی فێرخواز یان پرسیاری هەڵسەنگاندن نەگۆڕدرا. HOLD بەردەوامە.


## 125. پشکنینی هاوتاییی پێشگرەکان لە نێوان بەڵگەنامەکان — 2026-12-15

پێشگرەکانی وانە V4.11 §2.4 بەرامبەر فەرهەنگ V1.5، Source Audit §2.5 و نەخشەی گواستنەوە پشکنران. هەموو شەش فۆرمەکە بە نموونە و سنووری سەرچاوە لە بەڵگەنامەکاندا هاوتان: `hām-`، شێوەی وەرگیراوی `ham-`، `nā-`، `lā-`، `bī-` و `bā-`. ناهاوتاییی سەرچاوە کە `ham-` بە “suffix” ناو دەبات لە چوارچێوەی باسکردنی پێشگرەکاندا، لە فەرهەنگ و تۆماری سەرچاوەدا پارێزراوە و بەبێ ئاماژە ڕاست نەکراوەتەوە. دوو شیکردنەوەی سەرچاوە بۆ `bī-` و `bā-` وەک پێشگرسازی یان copulative compound هەروەها پارێزراوە. لە فەرهەنگدا `bīvažin` بە دروستی `bīva + žin` شیکراوەتەوە، نەک `bī- + važin`. هیچ ناتەبایییەکی پێویست بە دەستکاری نەدۆزرایەوە؛ هیچ فۆرمی نوێ یان بانگەشەی بەرهەمداری زیاد نەکرا. QA §64 تۆمار کرا. HOLD بەردەوامە.


## 126. ستانداردی سەرچاوەنووسی و واژۆی کۆتایی وانە بە دیزاینی Avasin — 2026-12-15

بەشی سەرچاوەکانی ڕەشنووسی وانەی Harsini Word Formation گوازرایەوە بۆ کۆتایی وانە و بە شێوازی ئەکادێمیکی Avasin ڕێکخرایەوە: زانیاریی تەواوی سەرچاوە، DOIی پشتڕاستکراو، ژمارەی بەش/ژێربەش و لاپەڕە، و تێبینیی سنووری بەڵگە. لە دواهەمین دێڕدا ئەم دەقە زیاد کرا: **گردەکۆ و کۆکردنەوە: سابیر ژاکاو**. هەروەها لە نەخشەی گواستنەوەدا §7.28 زیاد کرا بۆ ئەوەی ئەم ستانداردە لە هەموو وانە نوێ و دەستکاریکراوەکانی ڕێڕەوەکەدا بەکاربهێنرێت. QA §65 تۆمار کرا. ئەم گۆڕانکارییە تەنیا شێوازی سەرچاوەنووسی و پێشکەشکردنە؛ هیچ زانیاریی زانستیی نوێ یان پەسەندی مامۆستا زیاد ناکات. HOLD بەردەوامە.

## 127. یەکخستنی تێبینییە کۆنە ناهاوتاکان بۆ پاشگرەکانی -kar/-dar/-xwar/-gīrān/-banān — 2026-12-15

تێبینییە کۆنەکانی نەخشەی گواستنەوە بەرامبەر وێنەی چاپکراوی Belelli (2021)، Chapter 4 §4.1، pp. 216–217 پشکنران. سەرچاوە ئەم پێنج فۆرمە بە ڕوونی لە inventory ـی suffix ـەکاندا دەهێنێت؛ بۆیە ڕەتکردنەوەی suffix بودن لە تێبینییە کۆنەکاندا هەڵە بوو و §7.29ی نەخشە ڕاستی کردەوە. شیکردنەوەی §4.3.2 بۆ هەندێک وشەی تەواو وەک dependent compound لە ئاستی وشەی تەواوە و suffix بودن لە inventory ـی Derivation ڕەت ناکاتەوە. QA §66 تۆمار کرا. هیچ فۆرمی نوێ، یاسای بەرهەمداری یان دەقی فێرخواز زیاد نەکرا. HOLD بەردەوامە.
## 128. پشکنینی provenance و بەرهەمداریی -gar/-čī و -(a)vān — 2026-12-15

بەپێی Belelli (2021: 216)، `-gar` و `-čī` پاشگرەکانی ڕەچەڵەکی تورکین و نموونە چاپکراوەکان `zař → zargar` و `qāčāq → qāčāxčī` ـن. دەقی پێشەوە سنووری بەرهەمداریی پاشگرەکانی ئەم بەشە دیاری دەکات: زۆریان کەم‌بەرهەمن یان وەرگێڕانی مۆرفۆلۆژیی هەندێکجارەیین کە لەگەڵ بنەی وشەدا هاتوون. هەروەها `-(a)vān` لە هەمان پەڕەدا بە Fattah (2000: 814) دەبەسترێتەوە و «almost unproductive» وەسف دەکرێت؛ دوو نموونەکەی لە Fattah وەرگیراون، نەک بەڵگەی ڕاستەوخۆی کۆرپەسی هارسین. وانە و نەخشەی گواستنەوە بۆ پاراستنی ئەم سنوورانە نوێ کرانەوە؛ QA §67 تۆمار کرا. کتێبنامەی تەواوی Fattah لەم پشکنینەدا پشتڕاست نەکراوەتەوە، بۆیە زانیاریی ساختە زیاد نەکرا. HOLD بەردەوامە.
## 129. پشکنینی سنووری بەڵگە بۆ -(i)ssān، -dā(n)، -man و -sān — 2026-12-15

وانە V4.11 و فەرهەنگ V1.5 بەرامبەر Belelli (2021)، Chapter 4 §4.1، p.216 پشکنران. چوار پاشگرەکە بە جیاوازیی واتایی پارێزراون: `-(i)ssān` شوێن، `-dā(n)` قاپ، `-man` خاوەندارێتی/تایبەتمەندی، `-sān` هاوشێوەیی. پێنج فۆرمی چاپکراوی `-(i)ssān` هەڵگیراون؛ سێیان ناوی شوێن و دووانیان ناوی وەرزن. `-dā(n)` و `-man` و `-sān` هەر یەک تەنیا یەک نموونەی ڕاستەوخۆیان لەم بەشەدا هەیە؛ بۆیە بەرهەمداریی گشتی لێوەیان ناسەلمێنرێت. `döwɫaman → döwɫamanī` نموونەی `-ī` ـە، نەک نموونەی دووەمی `-man`. نەخشەی گواستنەوە §7.31 و QA §68 زیاد کران. هیچ فۆرمی نوێ یان یاسای بەرهەمداری زیاد نەکرا. HOLD بەردەوامە.
## 130. چاککردنەوەی دەقی `-ānī` لە بەرامبەر `-(y)atī` — 2026-12-15

بەراوردی وانە V4.11 و فەرهەنگ V1.5 لەگەڵ Belelli (2021)، Chapter 4 §4.1، p.217 هەڵەیەکی دەربڕینی دەرخست: سەرچاوە دەڵێت `-ānī` ناو لە ناو دروست دەکات (`lif → lifānī`)، بەڵام نایڵێت لە ژمارەیەکی کەم وشەدا بەکاردێت. ئەو سنوورە بە ڕوونی بۆ `-(y)atī` هاتووە. بۆیە دەقی وانە چاک کرا و فەرهەنگ V1.5 هاوتا کرا؛ ژمارەی نموونە لە بەرهەمداری جیا کراوەتەوە. کارکردی `-āna` و `-akī` و نموونەکانیان بەبێ گۆڕان پارێزراون. Source Audit §2.8 پێشتر ڕاست بوو و دەست‌کاری نەکرا. نەخشەی فێرخواز §7.32 و QA §69 زیاد کران. هیچ فۆرمی نوێ یان یاسای بەرهەمداری زیاد نەکرا. HOLD بەردەوامە.
## 131. پشکنینی پاشگرە نابه‌رهەمدارەکانی -ā، -īya و -an — 2026-12-15

بەراوردی وانە، فەرهەنگ و نەخشەی فێرخواز لەگەڵ Belelli (2021)، Chapter 4 §4.1، p.217 ئەنجام درا. سەرچاوە ئەم سێ فۆرمە بە پاشگری وەرگیراوی هەندێکجارە و نابه‌رهەمدار لە هارسین دەناسێنێت، بەڵام پۆلی وشەیی و ڕەچەڵەکیان جیاوازە: `-ā` هاوەڵناوسازە (`dānā`)، `-īya`ی عەرەبی ناوسازە (`höseynīya`)، `-an`ی عەرەبی ئاوەڵکارسازە (`asɫan`). ڕەچەڵەکی عەرەبی بۆ `-ā` زیاد نەکرا، چونکە سەرچاوە ئەو زانیارییە نادات. وانە و فەرهەنگ و نەخشەی فێرخواز نوێ کرانەوە؛ QA §70 زیاد کرا. هیچ فۆرمی نوێ یان یاسای بەرهەمداری زیاد نەکرا. HOLD بەردەوامە.
## 132. پشکنینی ئەرکی بەرهەمداریی `-ī` و واتای `mašey` — 2026-12-15

بەراوردی Belelli (2021)، §4.1، pp.213–214 و footnote 236، p.316، لەگەڵ وانە و فەرهەنگ ئەنجام درا. ئەرکی ناوسازیی `-ī` لە ئەرکی هاوەڵناوی پەیوەندی جیا کرایەوە؛ تەنیا ئەرکی هاوەڵناوی پەیوەندی لەلایەن نووسەرەوە بە زۆر بەرهەمدار دانراوە و دەکرێت بە نزیکەیی بە هەر ناوێکەوە ببەسترێت. ئەم بەرهەمدارییە بۆ هەموو کارکردەکانی `-ī` گشتگیر نەکرا.

`tawānā → tawānāy` وەک فۆرمی چاپکراو پارێزرا؛ هیچ segmentation ـی زیادە یان فۆرمی `tawānāī` دروست نەکرا. `maša(d) → mašey` بە footnote 236 ڕوون کرایەوە: دەتوانێت ناونیشانی ڕێز بێت بۆ زیارەتکاری مەشھەد یان کەسی بەساڵاچوو و ڕێزلێگیراو، نەک تەنیا ڕەچەڵەکی شوێنی. وانە، فەرهەنگ، نەخشەی فێرخواز، Source Audit و QA نوێ کرانەوە. HOLD بەردەوامە.
## 133. وردکردنەوەی سنووری حوکمی بەرهەمداریی `-gar` و `-čī` — 2026-12-15

پشکنینی Belelli (2021)، Chapter 4 §4.1، p.216، نیشانی دا کە `-gar` و `-čī` بە پاشگرەکانی ڕەچەڵەکی تورکی ناسێنراون و ناوی پیشە/ئەنجامدەر دروست دەکەن؛ نموونەکان `zař → zargar` و `qāčāq → qāčāxčī` ـن. بەڵام حوکمی پێشەوەی «زۆرێک لە پاشگرەکانی ئەم inventory ـە» کەم‌بەرهەمی یان وەرگێڕانی هەندێکجارەیی بوونیان بە شێوەی گشتی دەخاتەڕوو؛ بۆ هەر یەک لە `-gar` و `-čī` بە جیاوە حوکمی تاکەکەسی نادات.

فەرهەنگ V1.5 چاک کرا بۆ ئەوەی بە هەڵە هەردووکیان بە وەرگیراوی هەندێکجارەیی دیاری نەکات؛ Source Audit §2.11، نەخشەی فێرخواز §7.35 و QA §72 زیاد کران. وانەی V4.11ی پێشووتر ئاگاداریی گشتییەکەی بە شێوەی گونجاو پاراستبوو، بۆیە دەقی وانە نەگۆڕدرا. هیچ یاسای بەرهەمداری یان فۆرمی نوێ زیاد نەکرا. HOLD بەردەوامە.
## 134. پشکنینی شێوەی چاپکراو و segmentation ـی `-(i)ssān` و `-dā(n)` — 2026-12-15

لە پەڕەی 216دا Belelli پاشگری `-(i)ssān` بە پاشگری شوێن‌دروستکەر دەناسێنێت و ناوی وەرزەکان بە شێوەی `zim(is)sān` و `tāw(is)sān` دەنووسێت. فەرهەنگی کتێب هەردوو فۆرمەکە وەک headword هەڵدەگرێت؛ p.128یش `zim(is)sānal` ‘in wintertime’ تۆمار دەکات. بەڵام segmentation ـی ناوەوەی ناوی وەرزەکان بە جیا نیشان نەدراوە؛ بۆیە شێوەی چاپکراو پارێزراوە و هیچ شیکردنەوەی زیادە یان normalization نەکراوە.

`-dā(n)` و `āyl → āyldā(n)` بە هەمان شێوەی سەرچاوە پارێزراون؛ پێناسەی گشتیی قاپ‌دروستکردن لە یەک نموونەی ڕاستەوخۆ جیا کراوەتەوە. وانە و فەرهەنگ پێشتر لەگەڵ سەرچاوە هاوتا بوون و پێویستیان بە دەستکاری نەبوو. Source Audit §2.12، نەخشەی فێرخواز §7.36 و QA §73 زیاد کران. HOLD بەردەوامە.
## 135. جیاکردنەوەی بچووککەرەوە، نازناو و وشەی کۆنکرێتی وشەییبوو — 2026-12-15

بەپێی Belelli (2021: 215)، پاشگرەکانی /l/, /ɫ/, /k/, /č/, /j/ دەتوانن بچووکایەتی، نازناو و دەربڕینی خۆشەویستی دروست بکەن. نموونەکان `büčik → büčkaɫa`, `mama(d) → mamüla`, `sar → sarik/sarka`, `pā → pāčik/pāčka`, `pā → pāča` ‘valley’ و `qālī → qālīča` ـن. `pāča` بە واتای دۆڵ پارێزراوە و لە «پێی بچووک» جیا کراوەتەوە.

هەروەها وشەی کۆنکرێتی `činjik`, `malüčik`, `tütik`, `mārmülik`, `xirtīnik`, `tatik`, `qomqomak`, `žīržīrnak`, `mamak` بە gloss ـی سەرچاوە زیاد کران. چونکە سەرچاوە دەڵێت لە زۆر حاڵەتدا بنە بە تەنیا بەکارناهێنرێت و واتای بچووککەرەوە لاوازە، segmentation ـی تاکەکەسی بۆیان دانەنرا. وانە، فەرهەنگ، Source Audit §2.13، نەخشەی فێرخواز §7.37 و QA §74 هاوتا کران. هیچ فۆرمی نوێ یان یاسای بەرهەمداری دروست نەکرا. HOLD بەردەوامە.
## 136. پشکنینی پاشگرەکانی کەلوپەل و زیوەر `-wāna/-wānik` — 2026-12-15

بەپێی Belelli (2021)، Chapter 4 §4.1، p.217، `-wāna` و `-wānik` بە بنەی کرداری ‘to bind, tie’ پەیوەستن و ژمارەیەکی سنووردار ناوی کەلوپەل و زیوەر دروست دەکەن. نموونەکان `kilik → kilkawāna` ‘ring’ و `mil → milwānik` ‘necklace’ ـن.

وانە V4.11 و Source Audit §2.7 پێشتر کارکرد، نموونە و سنووری بەڵگەیان بە دروستی پاراستبوو؛ دەقی وانە نەگۆڕدرا. فەرهەنگ V1.5 وردتر کرا بۆ ڕوونکردنەوەی کەلوپەل/زیوەر و سنووری بەڵگە، و نەخشەی فێرخواز §7.38 زیاد کرا. هیچ بەرهەمداریی گشتی، segmentation ـی زیادە یان فۆرمی نوێ لە دوو نموونەوە دروست نەکرا. QA §75 تۆمار کرا. HOLD بەردەوامە.

## 137. پاشگرەکانی لاپەڕەی 217: `-ānī`، `-(y)atī`، `-āna` و `-akī` — 2026-12-15

بەپێی Belelli (2021: 217)، `-ānī` ناو لە ناو دروست دەکات و نموونەی `lif → lifānī` ‘twin’ هەیە؛ سەرچاوە لەو شوێنەدا حوکمی بەرهەمداری نادات. `-(y)atī` ژمارەیەکی کەم ناو دروست دەکات و نموونەی `āzīyatī` ‘mourning’ هەیە. `-āna` ناو و adjective-adverbs دروست دەکات؛ `čaqāna` نموونەی ناوسازە و توخمی یەکەمی `šabānaruz`یش بەو پاشگرە پەیوەست کراوە. `-akī` هاوەڵناو و ئاوەڵکار دروست دەکات؛ `šöwakī` ‘at night’ نموونەیە.

وانە V4.11 بۆ ڕوونکردنەوەی adjective-adverbs و پاراستنی فۆرمی تەواوی `šabānaruz` چاک کرا؛ فەرهەنگ V1.5یش جیاوازیی ئەرکی `-āna` و `-akī` ڕوونتر کرد. Source Audit §2.14، نەخشەی فێرخواز §7.39 و QA §76 زیاد کران. هیچ segmentation ـی نوێ، نموونەی نوێ یان حوکمی بەرهەمداریی زیادە زیاد نەکرا. HOLD بەردەوامە.


## 138. پشکنینی هاوتاییی پاشگرەکانی ناوی ئەنجامدەر و کردار — 2026-12-15

وانە V4.11، فەرهەنگ V1.5 و Source Audit §2.6 بەراورد کران لەگەڵ Belelli (2021)، Chapter 4 §4.1، p.217 و §4.3.2، pp.223–225. هەرسێ بەڵگەنامە `-ar/-ān` بە ناوی ئەنجامدەر/کردار، و `-kar/-dar/-xwar` بە agent nouns و `-gīrān/-banān` بە action nouns دەناسێنن. گومانەکەی ڕەچەڵەکی فارسیی `-ān` وەک ئەگەری پارێزراوە.

نموونەکانی وشەی تەواو `šīrxwar`, `fātakar`, `xanabanān`, `(māɫ)hāɫunīšāndara`, `dasgīrānī` لە ئاستی compound ـدا شیکراونەتەوە؛ ئەمە پاشگر بوونی فۆرمەکان لە لیستی §4.1 هەڵناوە. `-a` و `-ī`ی دواتر لە پاشگرە سەرەکییەکان جیا کراونەتەوە. `ziɫatirik`یش بە نموونەیەکی جیاواز پارێزراوە کە `tirik-` بنەی کردارییە، نەک پاشگر.

هاوتاییی سێ بەڵگەنامە پشتڕاست کرایەوە و هیچ دەستکاریی ناوەڕۆکی پێویست نەبوو. QA §77 زیاد کرا. سنووری بەڵگە و HOLD پارێزراون.


## 139. پشکنینی پاشگرەکانی شوێن و قاپ — 2026-12-15

بەپێی Belelli (2021)، Chapter 4 §4.1، p.216، `-(i)ssān` پاشگری ناوسازیی شوێنە و پەیوەندی بە بنەی کرداری ‘to place, set’ هەیە. نموونەکان `bīmārissān`, `lakissān`, `lořissān` و ناوی وەرزەکانی `zim(is)sān`, `tāw(is)sān` ـن. `-dā(n)` ناوی قاپ دروست دەکات؛ تەنیا نموونەی ڕاستەوخۆ `āyl → āyldā(n)` ‘womb’ ـە.

وانە V4.11، فەرهەنگ V1.5 و Source Audit §2.7 لە کارکرد، فۆرم و سنووری بەڵگەدا هاوتان. جیاوازیی شوێن و قاپ پارێزراوە و لە یەک نموونەوە بەرهەمداریی گشتی بۆ `-dā(n)` دروست نەکراوە. نەخشەی فێرخواز §7.40 زیاد کرا بۆ ڕێنماییی پاراستنی فۆرمە کەوانەییەکانی ناوی وەرزەکان و جیاکردنەوەی کارکردەکان. QA §78 زیاد کرا. HOLD بەردەوامە.


## 140. پشکنینی rubric ـی پرسیاری Derivation ـی مامۆستا — 2026-12-15

پرسیاری پێشنیاری §8.2 لە Assessment Bank لە ڕووی داواکاری و خاڵدانەوە پشکنرا. `zař → zargar` و `xwaš → nāxwaš` هەر یەک سێ خاڵیان هەیە: ناسینەوەی بنەڕەت، ناسینەوەی پێشگر/پاشگر، و ڕوونکردنەوەی کارکردی واتایی. بەم شێوەیە شەش خاڵەکە بە ڕاستەوخۆ لەگەڵ داواکاریی سێ‌بەشیی پرسیارەکە هاوتان.

نموونەکان لە وانە V4.11 و فەرهەنگ V1.5دا هەن؛ هیچ فۆرم یان بانگەشەی بەرهەمداریی نوێ زیاد نەکراوە. پشکنینی بەڵگەنامەیی هیچ پێویستییەکی دەستکاری نەدۆزییەوە. پرسیارەکە هێشتا پێشنیاری مامۆستایە و لە بانکەی ١٢ پرسیاریی خوێندکاردا نییە. کاتی وەڵامدانەوە و هاوتاییی نمرەدان تەنیا دوای pilot دیاری دەکرێن. QA §79 زیاد کرا؛ HOLD بەردەوامە.

## 141. زیادکردنی Q13–Q18 بۆ پۆششی ناوسازی — 2026-12-15

شەش پرسیاری زیادە بۆ Derivation بە بنەمای Belelli (2021), Chapter 4 §4.1, pp.216–217 زیاد کران: -man, -sān, -(i)ssān, -dā(n), -wāna/-wānik و پۆلێنی پاشگرەکانی ناوی ئەنجامدەر/کردار. Student Copy بەبێ وەڵامنامە و Teacher Bank لەگەڵ کلیلی وەڵام و سنووری بەڵگە نوێ کرانەوە. کۆی خاڵەکان لە ٢٠ بۆ ٢٦ گۆڕا (Q1–Q8: 8؛ Q9–Q12: 12؛ Q13–Q18: 6). هیچ نموونەی نوێ یان بەرهەمداریی بێ‌بەڵگە زیاد نەکرا. پەسەندکردنی مامۆستا و pilot هێشتا ماون؛ تاقیکردنەوە فەرمی نییە. QA §80 زیاد کرا؛ HOLD بەردەوامە.


## 142. Scope confirmation — both Laki courses — 2026-12-15

The user explicitly confirmed that the target is completion of **both** Laki courses: Course 1 (ڕێنووسی سەرەتاییی لەکی) and Course 2 (ڕێزمان و مۆرفۆلۆژیی لەکی). A two-workstream completion plan was created at `laki/research-drafts/Laki_Two_Course_Completion_Plan_2026-12-15.md`. It records the current evidence, missing original lesson texts, Course 2 numbering conflict, learner-language and assessment gates, and the release hold. The user requires the Avasin Academic Reference Style at the end of every lesson and the exact credit line `گردەکۆ و کۆکردنەوە: سابیر ژاکاو`. No learner lesson was marked complete by this planning update; `main`, production data and the live lesson index remain unchanged.


## 143. Course 1 introductory module — recovered plan expanded — 2026-12-15

The early Course 1 plan “زمان، شێوەزار و شێوازی توێژینەوە” in `Avasin_Laki_Research_Log_v0.3.md` §6 was expanded into the teacher-facing dossier `Course1_Intro_Language_Dialect_ResearchMethod_LessonPlan_v1_0_2026-12-15.md`. The dossier preserves its recovered parts (general terminology, Harsini/Harsin, separate Kuhdasht evidence, corpus/transcription/audio methodology), defines learning outcomes and a source-provenance activity, and records the quiz blueprint and completion gates. It is explicitly unnumbered because the original 25-topic sequence is not recovered; it is not learner-facing Laki prose and not publication-ready. General-linguistics terminology source and exact page locators for Belelli Part I and Geravand et al. remain open. No corpus/audio token was verified. Curriculum status updated to track this recovered module. User-required Avasin reference style and exact credit line are included. HOLD remains; no live lesson registration or production change.


## 144. Course 2 — Harsini noun morphology teaching package — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_NounMorphology_TeachingPackage_v1_0_2026-12-15.md` from the audited Belelli (2021), Ch.3 §3.1, pp.71–88. The teacher-facing package decomposes the source into four proposed unnumbered units: (A) grammatical gender and bare nouns, (B) definiteness/indefiniteness, (C) plural morphology, and (D) ezafe/nominal relations. It adds learning outcomes, lesson flow, assessment blueprints and pre-publication gates. Source forms and uncertainty are preserved; notably -e/-ī distribution, limited -el evidence, and the distinction between definite -a and clitic =a. Scope is Harsini of Harsin only. No learner-facing Laki prose or new Laki forms were fabricated; no canonical lesson number assigned. Curriculum status updated. User-required academic reference format and credit line included. HOLD remains; no lesson-index registration or production change.


## 145. Course 1 — Qāmūs alphabetic section index — 2026-12-15

Created `laki/research-drafts/Course1_Qamus1978_AlphabeticSection_Index_v1_0_2026-12-15.md` by consolidating the 15 visual section-boundary checkpoints. The index records 29 observed section headings from ب through ی with PDF/printed folio ranges, and explicitly limits the result to the dictionary's own section structure. It does **not** establish a universal Laki alphabet, an Avasin spelling standard, or verified Laki lexical items. Lori, Kermanshahi and Persian columns remain separate; no dialect is inferred from section position. Two unresolved controls are highlighted: the folio discrepancy around the ش block (PDF pp.125–126) and the conflicting layout descriptions across early checkpoints. The curriculum manifest now links this index and preserves its remaining gates. No row-level lexical transcription, learner-facing prose, live lesson registration, production change or release approval was made. User-required source/credit format is included. HOLD remains.


## 146. Course 2 — Harsini noun morphology package expanded to §3.1.6 — 2026-12-15

Rechecked the source table of contents and the full text of Belelli (2021), Chapter 3, §3.1.6, pp.86–88. The earlier teacher package covered §3.1.1–3.1.5 but had omitted two source sections. Updated `Course2_Harsini_NounMorphology_TeachingPackage_v1_0_2026-12-15.md` to add (E1) relative particle =ī, including optionality, its =y allomorph before /a, ā/, and homophony with indefinite -ī and 3SG bound pronoun =ī; and (E2) demonstrative particle =a, including attachment to the final element of the noun phrase, clitic ordering, coalescence and homophony/ambiguity. Added a new assessment outline and explicit unresolved analyses. Curriculum manifest now records coverage of §3.1.1–3.1.6 (pp.71–88). This remains a Harsini-of-Harsin teacher package only; no learner-facing Laki text, canonical lesson number, quiz-ready status, or course completion is claimed. No live lesson registration or production change. HOLD remains.


## 147. Course 2 — Harsini noun morphology assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_NounMorphology_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §3.1.1–§3.1.6, pp.71–88. It covers grammatical gender, bare nouns, definiteness, indefiniteness, plural morphology, ezafe, open compounding, relative particle =ī and demonstrative particle =a. Item types include identification, contextual interpretation, morpheme contrast and evidence-limit reasoning. A teacher key/marking guidance is included, with explicit controls against conflating -a, =a and =ī homophones or generalizing Harsini evidence to all Laki. This is a blueprint only: it is not a learner quiz, does not assign a canonical lesson number, and must not be used until Laki learner-facing prose and independent review are complete. Curriculum manifest updated. No live lesson registration or production change; HOLD remains.


## 148. Course 2 — Harsini personal pronouns and clitics assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_PersonalPronouns_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher assessment blueprint maps to Belelli (2021), Ch.3 §3.3, pp.93–102. It covers independent and bound pronouns, person/number, final /n/ variation, clitic allomorphy, grammatical functions, dialect limits, reflexive wiž and the distinction between corpus-attested yak and secondarily reported yaktir(ik)ī. It includes teacher answer guidance and explicit variety/evidence safeguards. It is not a student quiz or canonical lesson, and must not enter the live lesson index. Curriculum manifest updated. No production or main-branch change; PR #144 remains draft/HOLD.


## 149. Course 2 — Harsini numerals, classifiers and measure words assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Numerals_Classifiers_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §§3.7–3.8, pp.121–125. It covers cardinal and ordinal numerals, compound numerals with =ö, approximation, distributive forms, counted-noun syntax, classifiers and measure words. Evidence controls distinguish corpus-located forms from elicitation/DoBeS additions and Fattah's secondary inventory. Only `gila` is directly attested as a classifier in Belelli's Harsini corpus; other cited classifiers remain explicitly unattested in that sample. Uncertainty around `duān` and OCR/page-image verification of ordinal forms is retained. The blueprint is not a student quiz or canonical lesson. Manifest updated; no live lesson registration or production change; PR #144 remains draft/HOLD.


## 150. Course 2 — Harsini adpositions assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Adpositions_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §§3.11–3.11.3, pp.131–142. It assesses primary prepositions, secondary prepositions, circumpositions, polysemy, temporal/spatial combinations, directional emphasis, clitic placement, and source uncertainty. It preserves Harsini-only scope, treats =ava as a tentative possible Southern Kurdish variant, and does not present the proposed relation between circumpositional postpositions and verbal particles as established. The book's examples and locators were used; audio files were not independently rechecked. This is not a student quiz or canonical lesson. Manifest updated; no live lesson registration or production change; PR #144 remains draft/HOLD.


## 151. Course 2 — Harsini adjectives and comparison assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Adjectives_Comparison_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §§3.2–3.2.1, pp.89–93. It assesses adjective agreement (absence of gender/number inflection), attributive and predicative use, adjective/noun/adverb category shifts, comparative -tir/-tirik, equality comparisons, superlative -tirīn, intensification and reduplication. It explicitly distinguishes =i, =a and linking -a-, retains uncertainty around čü, and limits -tirik and superlative claims to the evidence available for Harsin. No new Laki examples are invented. This is not a student quiz or canonical lesson. Manifest updated; no live lesson registration or production change; PR #144 remains draft/HOLD.


## 152. Course 2 — Harsini demonstratives assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Demonstratives_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §3.4, pp.103–106. It covers proximal/distal demonstratives, demonstrative adjectives and pronouns, singular/plural forms, the final demonstrative clitic =a and its placement after the full noun phrase, the plural suffix -al in yānala/awānala, and overlap between demonstrative and personal pronouns. It explicitly disambiguates homophonous =a morphemes through syntax/context and preserves Harsin-only scope. The cross-reference to adverbs of manner is kept for the separate §3.9.1 unit. This is not a student quiz or canonical lesson. Manifest updated; no live lesson registration or production change; PR #144 remains draft/HOLD.


## 153. Course 2 — Harsini adverbs and discourse particles assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Adverbs_DiscourseParticles_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §§3.9–3.10.1, pp.126–130. It assesses the open/overlapping adverb class, adjective-adverbs versus adverb-nouns, manner/time/place/quantity, contextual functions of har and dī, heterogeneous discourse particles, and additive clitic =īš with conditioned allomorphy. It preserves the tentative yöwš/öwš analysis, separates Persian (h)am from =īš, and labels source/variety limits. This is not a student quiz or canonical lesson. Manifest updated; no live lesson registration or production change; PR #144 remains draft/HOLD.


## 154. Course 2 — Harsini interrogatives and indefinites assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Interrogatives_Indefinites_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §§3.5–3.6.1, pp.107–119. It distinguishes interrogative pronouns/adjectives/adverbs; preserves ča/če/čī contrasts and person/non-person distinctions; covers compound interrogatives with prepositions, indefinite pronouns/adjectives, har/hüč patterns, -e/-ī(k), and the “another” suffix -tir/-tirik. It explicitly marks limited evidence for kām and mar and does not assign reciprocal meaning to yaktir(ik)ī without evidence. This is not a student quiz or canonical lesson. Manifest updated; no live lesson registration or production change; PR #144 remains draft/HOLD.


## 155. Course 2 — Harsini non-finite verbal forms assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_NonFiniteVerbalForms_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §3.13.9, pp.176–177, with the two-stem context in §3.13, p.144. It assesses the Infinitive and Past Participle, their Past-stem base, the conditional vowel in `-(i)n`, nominal/adjectival functions, the Past Participle suffix account attributed to Fattah, and the low-frequency/exceptional-use caveats. The example attributed to Fattah and the secondary-source status of its evidence are explicitly retained; no new Harsini forms or paradigms are invented. The blueprint is not a student quiz or canonical lesson. Curriculum manifest updated and read back as valid JSON. No live lesson registration or production change; PR #144 remains draft/HOLD.


## 156. Course 2 — Harsini Present-stem finite constructions assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_PresentStem_Constructions_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Ch.3 §§3.13.6.1–3.13.6.3, pp.162–168, with personal-ending and morphophonological context. It assesses Present Indicative, Present Subjunctive, Imperative and Prohibitive formation and functions; preceding-host clitic =a; irregular ‘have’ and ‘go’; negative-prefix contrasts; 2SG/2PL Imperative restrictions; formal ambiguity; and uncertain /t/, /a/ segments before clitics. Harsini-only scope and source-transcription controls are explicit. No invented forms or learner-ready claims were added. The blueprint is not a student quiz or canonical lesson. Curriculum manifest updated and read back as valid JSON. No live lesson registration or production change; PR #144 remains draft/HOLD.


## 157. Course 2 — Harsini Past-stem finite constructions assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_PastStem_Constructions_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §3.13.7.1–3.13.7.3, pp.169–173, with the Past-stem architecture and personal endings. It distinguishes Preterite (Past stem + personal endings), Imperfect (ma- + Past stem + endings), and the provisionally reported Past Subjunctive (bi- + Past stem + -ā- + endings). It records Preterite negation, Present Perfect preference for unspecified past events, the uncertain /ā/ analysis in ma-wāry-ā-ø, and the Past Subjunctive paradigm's secondary attribution to Fattah (2000:389). The one-example limitation and provisional evidence status are explicit. Harsini-only scope; no invented paradigms or examples. Manifest updated and read back as valid JSON. This is not a student quiz or canonical lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 158. Course 2 — Harsini Perfect and Pluperfect assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Perfect_Pluperfect_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §§3.13.8.1–3.13.8.2, pp.173–176, and the clitic copula paradigms in §3.13.11.1, pp.179–182. It distinguishes Perfect formation (Past stem + personal endings + 3SG Present clitic copula) from Pluperfect formation (Past stem + conjugated Past clitic copula). It preserves the unanalysed status of 3SG Perfect /ī/, the conditioned realization of final /s/, the Perfect's present relevance and general preference for unspecified past events, and the Pluperfect's anteriority to a past reference point. It also distinguishes contextual Pluperfect forms with subjunctive-like translations from the Past Subjunctive morphologically. Fattah's `kat=ün` example is labelled as a secondary citation. Harsini-only scope; no invented forms or paradigms. Manifest updated and read back as valid JSON. This is a teacher blueprint, not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 159. Course 2 — Harsini copula, bīn and locative-existential assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Copula_Existentials_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §§3.13.10–3.13.11.3, pp.178–188. It distinguishes the Present clitic copula, independent negative Present copula, Past clitic copula used in Pluperfect, full verb `bīn` ‘be/become’, and Present locative-existential `hā-` forms. It preserves allomorphy and uncertain forms, including `=ya?` and reconstructed `*wu-`; it records that the `bīn` paradigm is partly reconstructed from sparse Harsini evidence and Fattah (2000), and requires native-speaker checking. It also distinguishes postverbal location in the special `hā-` construction from the more flexible locative position with `bīn`. Harsini-only scope; no invented forms or paradigms. Manifest updated and read back as valid JSON. This is a teacher blueprint, not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 160. Course 2 — Harsini progressive periphrasis and phrasal aspect assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Progressive_Periphrasis_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §3.13.12, pp.189–190. It assesses the Harsini Imperfect's progressive, durative, repetitive and habitual past functions; Present progressive (finite Present Indicative auxiliary + finite Present Indicative main verb); Past progressive (Preterite auxiliary + finite Imperfect main verb); the source-reported restriction against negating the progressive periphrasis; iterative/continuative `har`; imminent ‘want’ + Subjunctive; and tentative inchoative serialization with ‘bring’/perhaps ‘take’. It preserves uncertainty around `-ā-` in example (346), labels Fattah (2000:505) examples as secondary citations, and does not invent negative forms or productive serialization rules. Harsini-only scope. Manifest registered and read back as valid JSON. This is a teacher blueprint, not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 161. Course 2 — Harsini modality assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Modality_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §3.13.13, pp.190–193. It distinguishes lexical `šāad` ‘maybe/perhaps’; impersonal possibility/capability with conjugated 3SG `bīn`; personal ability with `tünis(t)-`; Present volition stems `xā-` and `eyt-/e-`; the Past stem `xās(t)-` attested in the discussed material; fixed `me` for necessity/obligation and its separate imminent-event use; and fixed `bīlā` versus conjugated `īl-` for letting/permission/hortative functions. It preserves Subjunctive dependent predicates where attested, distinguishes source-limited claims from universal claims, and rejects unsupported `bāad`/`bās` additions. Harsini-only scope; no invented paradigms. Manifest registered and read back as valid JSON. This is a teacher blueprint, not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 162. Course 2 — Harsini complex verbs, light verbs and verbal particles assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_ComplexVerbs_LightVerbs_VerbalParticles_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §§3.13.2–3.13.2.2, pp.152–157. It distinguishes nominal-component + light-verb complex predicates from simple verbs with verbal particles; assesses the semantic role of the nominal component, light-verb inflection and valency contribution, conditioned `=a`, the qualified omission of `bi-`, and the placement and context-sensitive semantics of verbal particles. It preserves variety boundaries, labels Fattah examples as secondary citations, and leaves possible overlap with circumpositional clitics unresolved. Manifest registration and blueprint read-back verified. Teacher-only; not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 163. Course 2 — Harsini stem alternations, causatives and passives assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_StemAlternations_Causatives_Passives_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §§3.13.1.1–3.13.1.4, pp.145–152. It assesses the four source-described predictable Present/Past stem patterns, unpredictable stem pairs, prefix-conditioned lenition/coalescence/deletion, the distinction between attested and reconstructed stems, -in-/-ān- transitivizing derivation and its non-uniformly causative semantics, and the sparse Laki-Kermanshahi -ir-/-yā- passive pattern. Fattah's proposed -iryā- Past passive remains explicitly hypothetical. Manifest registration and blueprint read-back verified. Teacher-only; not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 164. Course 2 — Harsini modal and negative prefixes assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Modal_NegativePrefixes_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §§3.13.3–3.13.4, pp.157–159, with morphophonological context in §2.5.1. It assesses `ma-` with Present versus Past stems (Present Indicative versus Imperfect), affirmative preceding-host `=a` and its vowel-conditioned absence/optionality, `bi-/b-` for Subjunctive/Imperative, `ni-ma-` negation of Present Indicative/Imperfect, and `na-/n-` for other negative tenses/moods. It preserves the incompatibility of `na-` and `bi-`, the exceptional negative Present analysis of `dāštin`, prefix-triggered stem changes, and the distinction between Prohibitive non-attestation and categorical absence. Manifest registration and blueprint read-back verified. Teacher-only; not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 165. Course 2 — Harsini personal endings assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_PersonalEndings_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §3.13.5, pp.159–162, with paradigmatic confirmation in §§3.13.6–3.13.7. It assesses the Present, Imperative/Prohibitive and Past ending sets; person/number forms; vowel-conditioned allomorphy; clitic-conditioned final /t/; 2SG zero and 2PL -in/-an Imperative endings; Past 3SG zero; Present Perfect use of Past endings; and Harsini neutral alignment. It preserves the distinction between conditioned allomorphs and free variants, keeps Harsini separate from neighbouring Laki varieties, and labels Fattah examples as secondary citations. The blueprint is teacher-only, not a student quiz or canonical learner lesson. Manifest registration and blueprint read-back verified. No live lesson registration or production change; PR #144 remains draft/HOLD.


## 166. Course 2 — Harsini syntax: coordination and subordination assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Syntax_Coordination_Subordination_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Chapter 3 §3.14, pp.195–212, and covers coordination, discourse particles and parataxis; complementizer `ki` and reported variants; complement clauses and mood tendencies; direct speech; restrictive, non-restrictive, cleft/intermediate and indefinite relatives; temporal, purpose, consequence, causal and concessive adverbials; and conditional clause patterns. It preserves semantic rather than mechanical mood selection, the limited infinitival purpose examples, ambiguity in conditional example (460), and the distinction between non-attestation and impossibility. Fattah examples remain secondary citations; corpus locators/timecodes are not independently audio-verified. Manifest registration and blueprint read-back verified. Teacher-only; not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 167. Course 2 — Harsini word formation assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_WordFormation_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), Chapter 4 §§4.1–4.3, pp.213–225. It assesses derivation, reduplication and compounding; nominal and adjectival suffix functions; diminutive/affectionate and lexicalized forms; low-productivity and borrowed affixes; prefixes and competing analyses; copulative and determinative compounds; and the critical distinctions among medial linker `-a-`, open-compound marker `=a`, demonstrative `=a`, conjoining clitic `=ö`, and final suffix `-a`. It preserves source uncertainty, secondary Fattah citations for `-(a)vān), and the Harsini-only boundary. Manifest registration and blueprint read-back verified. Teacher-only; not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 168. Course 2 — Harsini argument structure, alignment and information structure assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_ArgumentStructure_Alignment_InformationStructure_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §§2.2–2.3, 3.3.2 and 3.4, and Rasekh-Mahand (2024), pp.236–243. It assesses verbal subject indexing, independent pronouns, left/right dislocation, direct and oblique roles, construction-specific Experiencer clitics, past-transitive alignment, dialect-specific A-past clitic behavior, and limits of word-order claims. It keeps Harsini, Češin and Kakavandi distinct and does not infer a categorical SOV rule. Manifest registration and blueprint read-back verified.

### Alignment correction to prior personal-endings blueprint

The earlier wording in PE11 that characterized Harsini as having “neutral alignment throughout its verbal system” was too broad and conflicts with the argument-structure source audit. Belelli reports ergative properties in Harsini past transitive constructions. The personal-endings blueprint PE11 has therefore been rewritten to distinguish the agreement-ending paradigms from construction- and tense-specific alignment properties. The Manifest safeguard has also been corrected. Do not infer a productive nominal ergative-absolutive case paradigm; do not confuse the report that pronominal clitics are not A-past markers in Harsini/Češin with the separate past-transitive alignment properties. The revised blueprint and Manifest were read back. This correction supersedes the earlier PE11 wording.

Teacher-only; not a student quiz or canonical learner lesson. No live lesson registration or production change. PR #144 remains draft/HOLD.


## 169. Course 2 — Harsini physical, mental and emotional state constructions assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Physical_Mental_Emotional_States_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §3.13.14, pp.193–195, with cross-reference to §3.3.2, p.100. It assesses the Experiencer versus grammatical Subject distinction, co-referential NP/clitic structures, `bad` and `xwaš` + ‘come’, reciprocal `yak`, hunger/thirst copular expressions, the `hawās` attention construction, and `hālī` understanding with ‘become’. It explicitly separates the second, negative ability clause of example (410) from the state construction. It preserves printed clitic segmentation, Harsini-only scope, and the source's qualification that these are more or less fixed expressions rather than an unrestricted productive pattern. Manifest registration and blueprint read-back verified. Teacher-only; not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 170. Course 2 — Harsini conjunctions assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Conjunctions_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §3.12, pp.143–144, with clause-level coordination cross-reference §3.14.1, pp.195–197. It assesses coordinating clitic `=ö`, repeated conjunction in enumerations, juxtaposition with optional final `=ö`, additive `=īš`, correlative `(h)am…(h)am`, context-sensitive `či…či`, negative `na…na`, single and paired `yā), clause-level adversative `valī), and the distinction between conjunctions and discourse particles. It preserves Harsini-only scope, clitic boundaries, and source-section distinctions. Manifest registration and blueprint read-back verified. Teacher-only; not a student quiz or canonical learner lesson; no live lesson registration or production change. PR #144 remains draft/HOLD.


## 171. Course 2 — Harsini verbal stems and stem predictability assessment blueprint — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_VerbalStems_Assessment_Blueprint_v1_0_2026-12-15.md`. The 12-item teacher blueprint maps to Belelli (2021), §§3.13–3.13.1.1, pp.144–147. It assesses the binary Present/Past stem architecture, which construction families use each stem, Present Perfect versus Pluperfect stem-plus-copula structure, non-finite forms, dictionary citation practice, limits on predicting one stem from another, and the source-described removal of final /ī/ or /y/ from a subset of Past stems. It preserves the distinction between unstarred examples (namī-, xiřī-, řasī-) and provisional asterisked forms, and prohibits turning analogy into corpus attestation. Manifest registration and blueprint read-back verified. Teacher-only; not a student quiz or canonical learner lesson. The scope is intentionally bounded to avoid duplicating the separate stem-alternations/causatives/passives blueprint. No live lesson registration or production change. PR #144 remains draft/HOLD.


## 172. Course 2 — Harsini conversion vs. lexical category flexibility source audit — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_Conversion_CategoryFlexibility_SourceAudit_2026-12-15.md` to investigate the historical syllabus topic “conversion”. The source pass inspected Belelli (2021), §§3.2 and 3.9, and Chapter 4. The book's Chapter 4 contents list derivation (§4.1), reduplication (§4.2) and compounding (§4.3), with no separate conversion section; a full-text search for “conversion” returned no match. The source does, however, explicitly document adjective/noun category flexibility in §3.2 (examples 78–81), adjective-adverbs (examples including 83 and §3.9), and adverb-nouns with nominal properties. The audit therefore distinguishes syntactic/functional category flexibility from lexical zero derivation and does not claim a productive conversion process or a complete conversion inventory. It recommends retaining “conversion” only as a historical syllabus label until the original lesson artifact or further primary evidence is recovered. Manifest registration and audit read-back verified. Research-only; no learner quiz, canonical lesson number, live lesson registration or production change. PR #144 remains draft/HOLD.


## 173. Course 2 — historical word-formation artifact recovery and Conversion disposition — 2026-12-15

Extended the Conversion/category-flexibility source audit with a targeted search of the current repository. Recovered V4.11 and V4.9 Harsini word-formation lesson drafts, the student assessment copy, the learner adaptation map, and the cross-artifact QA review. The recovered lesson family consistently presents three processes: Derivation, Reduplication and Compounding. The student assessment also explicitly covers those three; no separate Conversion section or objective was found in the recovered artifacts. This is project-history evidence, not independent linguistic evidence, and it cannot exclude a separate artifact outside the current repository tree. The audit and Manifest now record this boundary and disposition: do not add Conversion as a fourth unit to the recovered word-formation lesson; retain it only as an unresolved legacy syllabus label pending a separately located/supplied artifact. Read-back verification of audit and Manifest is the next required check. No learner lesson or production change.

## 174. Course 2 word-formation lesson structure and assessment parity — 2026-12-15

Completed a focused cross-artifact pass over V4.11, Glossary V1.5, the teacher assessment bank, student copy, learner adaptation map, and cross-artifact QA.

- Corrected the V4.11 section 8 label for the `-ī` forms in verbal compounds from bold inline text to a level-two heading; examples and explanatory prose were not changed.
- Compared teacher/student assessment content: Q1–Q8 stems and options match exactly; Q9–Q12 stems match and teacher guidance remains teacher-only; student Q13–Q18 prompts/options are paired with teacher keys B, A, B, A, A, A.
- Confirmed the student assessment totals 18 questions and 26 points: Q1–Q8 = 8; Q9–Q12 = 12; Q13–Q18 = 6. The V4.11 lesson's embedded five-question quiz is a separate draft artifact, not the 18-question student copy.
- Found and corrected stale `wordFormationDraftQA` Manifest wording that still claimed 12 questions / 20 points. Manifest now records 18 / 26 and the verified parity result.
- Cross-artifact QA section 81 records the method, findings and limits. These checks do not replace teacher review or learner pilot.

**Release boundary:** V4.11 remains a Sorani teacher/research draft; the adaptation map is not a completed Laki lesson. No learner publication, formal test administration, production data change, main-branch change, merge or deployment. HOLD remains.

## 175. Course 1 — published Laki interview text evidence audit — 2026-12-15

Recovered the user's Library text copy `Pasted text(9).txt` and matched it to the public Fampolitic article “لەکی پەل گەورا ئەژ زوان کوردی” (18 July 2026), an interview with Dr. Behrouz Eftekharnia: https://www.fampolitic.com/home/detail/2140. The page reports the interviewee's birthplace as Delfan, Lorestan, and upbringing in Harsin, Kermanshah. The substantial Laki text is accepted as a published written-text sample for cautious textual analysis, not as audio or a controlled phonetic corpus. No IPA, raw hearing, timecodes or pronunciation claims are inferred. Geographic and linguistic assertions in the interview remain attributed claims pending independent dialect-specific verification. The audit is registered in `laki/curriculum-status.json`; source text, gloss, analysis, variety attribution and Avasin spelling must remain separate. No learner lesson, live index, production data or main-branch change. PR #144 remains draft/HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 176. Course 1 — Laki interview question-indexed text concordance pilot — 2026-12-15

Created `laki/research-drafts/Course1_Laki_Interview_QuestionIndexed_TextConcordance_v1_0_2026-12-15.md` from the published Fampolitic interview “لەکی پەل گەورا ئەژ زوان کوردی” (18 July 2026), with the user-provided Library text copy treated as one witness despite its duplicated extraction. The concordance indexes BIO, Q1–Q9 and CLOSE; records 28 exact source strings as searchable candidates with topic tags; and separates written-text evidence from pronunciation, IPA, lexical sense, morphological analysis and dialect attribution. It explicitly marks interviewee statements about geography, ergativity and phoneme inventories as attributed claims requiring independent verification. No audio, learner lesson, quiz, canonical course ID or live lesson-index entry was created. Manifest registration was added. Source transcription, gloss, analysis and Avasin normalization remain separate layers.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 177. Course 1 — Interview concordance paragraph-level locator pass — 2026-12-15

Refined the pilot concordance by adding public rendered-page line locators for all 31 candidate source forms. The locator map now ties forms to the relevant interview answer blocks (Q2 at public-page lines 34–37; Q3 at 38–40; Q4 at 41–44; Q5 at 45–48; Q6 at 49–51; Q7 at 52–54; Q8 at 55–57; Q9 at 58–60; closing at 61–62). Corrected the scope description to Q1–Q9. These are paragraph/line locators, not page numbers, and do not supply validated glosses, audio evidence or morphology. The source remains one published written interview, not independent dialect attestations. Manifest updated. No learner lesson or live lesson-index entry created.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 178. Course 2 — Laki grammar book bibliographic and structure verification — 2026-12-15

Identified the book mentioned in the Fampolitic interview as **دستور زبان کردیِ لکی**. Kurdish Book House's announcement identifies three authors (Dr. Behrouz Eftekharnia, Arash Afzali and Mozhgan Kavousi), reports 198 pages and five formal chapters, and summarizes Chapter 1 as phonetic transcription/syllable structure plus a proposed writing system; later chapters are described as comparative Laki/Sorani–Persian work. An Elmnet machine-generated catalog record independently lists the same authors, Mahtab-e Gharb and year 1402, but publisher/year have not been checked against the title/copyright page. The interviewee describes four broad subject parts (phonology, verb, noun/noun phrase, particles), creating an unresolved four-part/five-chapter discrepancy. It may reflect broad subject groupings versus formal chapter count, but this remains a hypothesis until the actual table of contents is inspected. ISBN, edition, title page, table of contents and primary book pages remain unavailable. This is a teacher-only bibliographic audit, not a content validation or learner lesson. Registered in `laki/curriculum-status.json`. No entry added to `lessons/index.json`; no main-branch, production-data, merge or deployment change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 179. Course 2 — Laki grammar book cover-image inspection — 2026-12-15

Inspected the cover image linked from the Kurdish Book House publication notice. The visible cover/spread shows the title **دستور زبان کردی لکی** and English title **Laki Kurdish Grammar**. This provides visual confirmation of the title wording only. The image is not the table of contents or copyright page and does not provide a readable ISBN, edition statement or formal chapter titles. The five-chapter notice versus four broad parts in the interview remains unresolved. The source audit and manifest now record this limited evidence and its restrictions. No lesson or live index entry created; no main/production/merge/deployment change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 180. Course 2 — separate Murat Baran Laki grammar reference identified — 2026-12-15

A separate Kurdipedia library record was found for **Kurdish Grammar LEKÎ Reference Book**, authored by Murat Baran, published by SERKEFTIN in Germany in 2023. The record describes a romanized learning resource and exposes a topic outline spanning pronouns, noun declension, tense/mood, passive voice, adverbs, adpositions, adjectives, conjunctions, verb structure, numerals and verb stems. Kurdipedia explicitly marks the PDF unavailable. This is a different book from **دستور زبان کردی لکی** by Behrouz Eftekharnia, Arash Afzali and Mozhgan Kavousi (Mahtab-e Gharb, 1402): the records must not be conflated. The Murat Baran contents outline is retained only as a separate comparative topic checklist, not as evidence for the other book or for any Harsin/Delfan-specific form. Manifest and the existing bibliographic audit were updated. No learner lesson/live index, main branch, production data, merge or deployment change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 181. Course 2 — independent review record for Murat Baran's LEKÎ grammar — 2026-12-15

The contents of *Wiener Jahrbuch für Kurdische Studien* 11 (2023/24) lists a review by Thomas Schmidinger titled “Murat Baran: Kurdish Grammar: LEKÎ. Laki Reference Book” under Reviews, printed page 275. This confirms a review entry, but the review body has not yet been extracted; no judgment about the book's accuracy or scholarly quality is inferred. The same yearbook record gives ISBN 978-3-7069-1211-2 and DOI 10.23783/9783706912112 for the yearbook itself, not for Baran's book. Rebuy separately lists the LEKÎ title as a paperback but currently unavailable; no ISBN was visible. Audit and manifest updated. No learner lessons/index, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 182. Course 2 — review-body claims withdrawn pending source verification — 2026-12-15

A correction is required to the earlier archive entry. The accessible public PDF of *Wiener Jahrbuch für Kurdische Studien* 11 (2023/24) was inspected; its extracted text has 4,322 lines and ends at printed page 199. The contents lists Thomas Schmidinger's review of Murat Baran's *Kurdish Grammar: LEKÎ. Laki Reference Book* at printed page 275, but the review body is not present in the accessible extraction. Therefore the earlier claims that the review was fully read, that it states “Eigenverlag, 2023, 122 pages, €11.21,” and that it makes the listed evaluative/classification observations are withdrawn as unverified. The previously recorded source lines 8630–8651 are invalid. Verified facts are limited to the contents entry and the yearbook's own bibliographic metadata. Audit and manifest corrected. No learner lessons/index, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 183. Course 2 — official SERKEFTIN sales page and ISBN lead — 2026-12-15

The official SERKEFTIN product page for *Kurdish Grammar LEKÎ Reference Book* was located. It identifies Murat Baran as author, product ID 8844, displayed price £9.90, and an Amazon UK BUY link (ASIN B0C6W971BR). The page's Publisher field reads **Amazon publishing**, while SERKEFTIN is the product catalogue/sales route; the Schmidinger review says Eigenverlag and Kurdipedia lists SERKEFTIN as publisher. These labels may reflect self-publishing, platform/imprint and sales catalogue roles, but definitive reconciliation awaits title/copyright pages. A secondary bibliography gives ISBN 979-8396561472; this remains a lead, not primary-source verified. The product page points to separate SERKEFTIN audio files for the Laki alphabet; this does not establish a complete book PDF/audio edition. Audit and manifest updated. No learner lessons/index, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 184. Course 2 — primary-source correction and review-body retrieval gate — 2026-12-15

Re-opened the public PHAIDRA yearbook PDF. The extracted text contains 4,322 lines and ends at printed page 199, while the contents page lists the Murat Baran review at printed page 275. The review body is therefore not verified in the accessible extraction. Withdraw the former §182 claims about the review being read, its supposed bibliographic line (Eigenverlag, 2023, 122 pages, €11.21), its evaluative/classification statements, and the invalid line range 8630–8651. The audit and curriculum manifest now state that only the contents entry is verified. Yearbook ISBN/DOI must not be misattributed to Baran's book. Next gate: obtain the complete lawful yearbook at printed p.275 and Baran's own title/copyright pages. No learner lessons/index, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 185. Course 2 — official Baran book contents outline and Laki alphabet-audio post — 2026-12-15

Opened the official SERKEFTIN product page for *Kurdish Grammar LEKÎ Reference Book*. Its visible outline covers Laki features/alphabet; six pronoun types; diminutive suffixes and noun declension; present, past and future; subjunctive, passive; adverbs; prepositions/circumpositions; adjective uses and formation; conjunctions/subordinate clauses; simple, compound and separable verbs; numbers/dates; and verb stems. The page says the material is romanized and markets it as a beginner/first-steps resource with tables, conjugation formulas and examples. These are seller-provided descriptions and an online outline, not the physical book's verified chapter list or inspected grammar evidence.

Also opened the linked SERKEFTIN post “Kurdish Grammar LEKÎ Reference Book (Alphabet),” dated 7 June 2023 and categorized under Audio files with Laki tags. The rendered post exposes no playable/downloadable audio asset or transcript. Only the existence/date/category of the post is verified; its pronunciation content and relation to the book remain unverified. Audit and manifest updated. No learner lesson/live index, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 186. Course 2 — Murat Baran online outline mapped against Avasin's proposed 24 themes — 2026-12-15

Created teacher-only crosswalk `laki/research-drafts/Course2_Baran_OfficialOutline_vs_Avasin_24Theme_Crosswalk_2026-12-15.md`. It maps each of Avasin's 24 proposed, unnumbered themes against the visible topic outline on SERKEFTIN's official product page for Murat Baran's *Kurdish Grammar LEKÎ Reference Book*. It distinguishes clear catalogue-level overlap, partial overlap and topics not explicit in the visible seller outline. Not-explicit is not treated as absent from the book. The matrix records key limits: the seller outline is not a verified printed TOC; no book pages, forms, paradigms or dialect provenance have been inspected; Baran's romanized forms must not be silently converted to Avasin spelling; Harsini evidence must remain variety-labelled; Course 2 numbering remains unresolved. The new file is registered in the curriculum manifest. No learner lessons/index, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 187. SERKEFTIN audio category and Amazon access check — 2026-12-15

The official SERKEFTIN Audio files category was opened and lists the “Kurdish Grammar LEKÎ Reference Book (Alphabet)” post. The individual post was opened: dated 7 June 2023, categorized as Audio files, tagged `audiofiles` and `laki`. Its accessible rendered page contains no visible playable/downloadable audio asset, transcript or filename. This corroborates the existence of a catalogue post, but no actual audio was retrieved or listened to; pronunciation, letter inventory, completeness and book correspondence remain unverified.

The Amazon UK URL exposed by SERKEFTIN (ASIN B0C6W971BR) was attempted directly but was inaccessible through the current research interface. This is an access limitation, not evidence of unavailability; no Amazon metadata, ISBN, pagination, edition or preview was verified.

Audit §4.7 and the manifest's `audioVerification` and `amazonVerification` fields record these findings. No learner lessons/index, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 188. Course 2 — Murat Baran cross-variety catalogue-outline architecture audit — 2026-12-15

Compared the visible catalogue outlines for Murat Baran's Laki, Şêxbizinî and Kurmanji reference books. The three records share a strong high-level topic architecture: alphabet/language features, six pronoun categories, diminutives and noun declension, tense/mood, passive, adverbs, adpositions, adjectives, conjunctions/subordination, verb structure, numerals/dates and verb stems. The comparison also records visible catalogue differences: the Kurmanji outline explicitly lists ergativity and causative form; the Laki outline includes the exact heading string "Hebîên / Nîbîên / Ha / Daştin"; and verb-structure subdivisions differ. These are catalogue-level observations only, not verified claims about the books' internal content.

Created teacher-only file laki/research-drafts/Course2_Baran_CrossVariety_CatalogueOutline_Architecture_Audit_2026-12-15.md. Updated bibliographic audit §4.8 and registered manifest key course2BaranCrossVarietyCatalogueOutlineAudit. Explicitly prohibited transfer of Kurmanji/Şêxbizinî forms or analyses into Laki and prohibited using the unexplained Laki heading string as a learner example. No internal pages from any of the three books were inspected; no lesson or grammar form is validated.

No learner lessons/index, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 189. Murat Baran Laki book — Kurdipedia record completeness and metadata audit — 2026-12-15

Inspected the full rendered Kurdipedia record, including the attached-file and metadata sections. The record identifies the title, Murat Baran, Germany, SERKEFTIN and 2023; says the book covers Lekî as Southern Kurdish and is romanized; reproduces the six pronoun headings, diminutive suffixes and noun declension; and acknowledges five supporters without specifying their roles. Crucially, Kurdipedia states the PDF is unavailable, its PDF metadata is "No", the attached-files list contains a photo file only, and the item is not finalized according to Kurdipedia's standards. The metadata field "Kurdish - Lur" is recorded as a catalogue classification only, not as proof of a specific Laki subvariety or locality.

Added audit §4.9 and manifest field `kurdipediaRecordAudit`. The source is useful for bibliographic identification and topic discovery only. No actual book pages, ISBN, pagination, internal TOC, paradigms, examples or dialect provenance were verified. No learner lesson was created or added.

Source: https://www.kurdipedia.org/Default.aspx?lng=8&q=20230904181514518832

No changes to main, production data, lesson index, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 190. Belelli (2021) — Harsini noun morphology and personal pronouns page-level source audit — 2026-12-15

A primary-source page-level audit was completed using Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703. The University of Naples record identifies the work as Harsini documentation; the PDF front matter gives Bamberg Studies in Kurdish Linguistics 2, University of Bamberg Press, 2021, print and online ISBNs, DOI and CC BY 4.0 licence (with stated exclusions).

Noun morphology §§3.1.1–3.1.5, printed pp.71–86, was checked: no morphological grammatical-gender distinction; contextual interpretation of unmarked nouns; definite -a/-ka; indefinite -e/-ī with unresolved distribution and -īk in suffixing contexts; plural -al/-l and limited -el variation; ezafe =i rare/variable with juxtaposition dominant; and a distinct compound marker =a. The audit explicitly distinguishes definite -a, compound marker =a and indicative clitic =a.

Personal pronouns §§3.3.1–3.3.2, printed pp.93–100, were checked: independent forms mi(n)/ma, īma, tö(n), homa, öw, awāna; bound forms =im/=m, =mān, =it/=t, =tān, =ī/=e/=y, =yān. Their syntactic functions, enclitic hosts and allomorphic caveats are recorded in the source audit.

Created teacher-only file `laki/research-drafts/Course2_Belelli_Harsini_NounMorphology_PersonalPronouns_SourceEvidence_Audit_2026-12-15.md`; registered manifest key `course2BelelliHarsiniNounPronounAudit`. This is Harsini-specific evidence only, not a universal Laki grammar. No generic Laki learner lesson or course-index entry was created. No changes to main, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 191. Belelli (2021) — Harsini reflexives, demonstratives and interrogatives — 2026-12-15

Completed a page-level primary-source audit of Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703. The audit covers §3.3.3 (printed pp.100–103), §3.4 (pp.103–107) and §3.5 (pp.107–111).

Reflexives: Harsini `wiž` ‘self, own’ combines with bound personal pronouns; third-person singular clitic is optional. Reciprocal `yak` is attested, while Fattah's `yaktir(ik)ī` is not attested in Belelli's available Harsini corpus.

Demonstratives: proximal adjectives `ī/e`, distal `a`; proximal pronouns `ya/yāna`, distal `ava/awāna`, with plural `-la` variants. The audit records number invariance of adjectives, the phrase-final demonstrative particle `=a`, and the documented overlap between demonstratives and third-person pronouns.

Interrogatives: the audit records `kī`, `ča/če/čī`, `čü`, `čijürī`, `čan(ī)`, `ku/kura`, `key`, `ařā`; `kām` and `mar` are single-occurrence evidence. It separates primary Harsini corpus data from forms cited via Fattah.

Created teacher-only file `laki/research-drafts/Course2_Belelli_Harsini_Reflexive_Demonstrative_Interrogative_SourceAudit_2026-12-15.md`; registered manifest key `course2BelelliHarsiniReflexiveDemonstrativeInterrogativeAudit`. No learner lesson or course-index entry created. No changes to main, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 192. Belelli (2021) — Harsini indefinites, quantifiers and `tir` — 2026-12-15

Completed a page-level primary-source audit of §3.6 (printed pp.111–118) and §3.6.1 (pp.118–119) in Sara Belelli's *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit records Harsini indefinite pronouns/adjectives and their functions: `kas(ī)`, `ahad(ī)`, `yak(ī)/yek(ī)`, `fiɫān(ī)`, `yāru`, `(ye) čī`, `(ye) hin(ī)`, `har` and its compounds, `hardik/har dö`, `hüč/hīč` and negative compounds, `(h)ame`, `tamām`, `kwil/kwil čī`, `čan(ī)`, `zīyād`, `kam(ī)`. It records the animate/inanimate contrast, suffix interaction, polarity/context, category flexibility and the distinction between direct corpus evidence and secondary-source reports or tentative interpretations.

A key correction: although `yak` can have a reciprocal sense, Belelli says the only textual occurrence of `yaktirī` functions as ‘another one’, not ‘one another’. The form `tir` ‘other/another/else’ is treated separately in §3.6.1; `tirik` is reported via Fattah and DoBeS, not presented as the same level of direct evidence as the Harsini examples.

Created teacher-only file `laki/research-drafts/Course2_Belelli_Harsini_Indefinites_Quantifiers_SourceAudit_2026-12-15.md`; registered manifest key `course2BelelliHarsiniIndefinitesAudit`. No learner lesson, quiz, answer key or lessons/index entry created. No changes to main, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 193. Belelli (2021) — Harsini numerals, classifiers and measure words — 2026-12-15

Completed a page-level audit of §§3.7–3.8 (printed pp.121–125) in Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit separates the cardinal inventory's evidence sources: some numerals are cited in the seven narrative texts, while the list is explicitly supplemented by direct elicitation and DoBeS materials. Cardinal numerals precede a singular counted noun without ezafe; compound numerals, approximation, distributive repetition, the qualified form `duān`, and the word `nism` ‘half’ are recorded. Ordinals use `-im/-om`; the `-īn` series is reported by Fattah but explicitly unattested in Belelli's available Harsini material.

For classifiers, the only form attested in Belelli's Harsini corpus is `gila` ‘piece, unit’. Other forms (`sar, sīx, liŋ, lam, das`) are quoted from Fattah but unattested in her sample; `tak, tā, nafar, tan` are described as recent Persian-influenced forms and likewise unattested. Measure words (`man, kīlu, mitr, qāšoq)) share the numeral–singular noun position. The general mutual-exclusion pattern between classifiers and measure words has a noted counter-example.

Created teacher-only file `laki/research-drafts/Course2_Belelli_Harsini_Numerals_Classifiers_MeasureWords_SourceAudit_2026-12-15.md`; registered manifest key `course2BelelliHarsiniNumeralsClassifiersAudit`. No learner lesson, quiz, answer key or lessons/index entry created. No changes to main, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 194. Belelli (2021) — Harsini adverbs source audit — 2026-12-15

Completed a page-level primary-source audit of §3.9 (printed pp.126–128) in Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit records the four semantic groups (manner, time, place, quantity/degree) and the author's distinction between adjective-adverbs and adverb-nouns. It also documents the formal overlap between adverbs and prepositions, and warns that classification must use sentence-level syntax rather than English glosses alone.

Evidence examples are separated by type: seven narrative texts, the elicited conversation `laki_conv_1`, and forms reported through Fattah. Special controls include the three functions of `har` (indefinite adjective, intensifying discourse particle and repetitive adverbial particle); the adverb-only corpus functions of `qirī` and `fira`; time/place forms with nominal behavior; reduplication; and the limited examples of `-hā`, `-al`, and `va/=a` constructions. No productivity is inferred from isolated examples.

Created teacher-only file `laki/research-drafts/Course2_Belelli_Harsini_Adverbs_SourceAudit_2026-12-15.md`; registered manifest key `course2BelelliHarsiniAdverbsAudit`. This remains Harsini-specific research, not a universal Laki lesson. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to main, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 195. Belelli (2021) — Harsini discourse particles and additive clitic — 2026-12-15

Completed a page-level primary-source audit of §§3.10–3.10.1 (printed pp.129–130) in Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit records the discourse-particle class as heterogeneous and pragmatically context-dependent, with examples including `anü`, `dī`, `har`, `xu`, `řāsī`, affirmative/negative particles, interjections and expressions invoking God. It avoids assigning a single fixed gloss to forms with multiple discourse functions.

The additive clitic `=īš` (less often `=īž`) is recorded as a discourse/focus marker that can attach to nouns, adjectives, adverbs, pronouns and verbs. Host-conditioned allomorphy (`=yš/=yž`, `=š/=ž`, and occasional reduced `=ī`) is documented with examples. Persian `(h)am` may substitute or co-occur, but is not treated as an allomorph. The proposed segmentation of `yöwš/öwš` involving pronoun `öw` and the additive clitic is explicitly marked tentative. The multiple functions of `har` are cross-referenced to the adverb and indefinites audits.

Created teacher-only file `laki/research-drafts/Course2_Belelli_Harsini_DiscourseParticles_AdditiveClitic_SourceAudit_2026-12-15.md`; registered manifest key `course2BelelliHarsiniDiscourseParticlesAudit`. This remains Harsini-specific research, not a universal Laki lesson. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to main, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 196. Belelli (2021) — Harsini adpositions source audit — 2026-12-15

Completed a page-level primary-source audit of §§3.11–3.11.3 (printed pp.131–142) in Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit separates primary prepositions, secondary prepositions and circumpositions. Primary items include the polysemous `va`, `až` and `ařā`, alongside rare or limited forms `čü`, `bī`, `az`, `bi`, `bā` and `dar`. It records the directional clitic `=a` (glossed `=DRCT`) and distinguishes it from similar-looking material, including the possible `=ar/=r` directional variant and a separate verbal particle.

Secondary prepositions are analyzed as grammaticalized nouns, adjectives, adverbs and locative expressions. Temporal constructions such as `var až`, `qabl a` and `baʕd a` are distinguished from spatial constructions. Circumpositions combine a preposition with a final clitic glossed `=POST`; the possible `=ava` variant is qualified as a tentative Southern Kurdish influence in two examples.

Created teacher-only file `laki/research-drafts/Course2_Belelli_Harsini_Adpositions_SourceAudit_2026-12-15.md`; registered manifest key `course2BelelliHarsiniAdpositionsAudit`. The audit is Harsini-specific and preserves source romanization; rare, contact-related and tentative forms are qualified. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to main, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 197. Belelli (2021) — Harsini conjunctions source audit — 2026-12-15

Completed a source audit of §3.12 (printed p.143; PDF pp.163–164) and the clause-level cross-reference §3.14.1 (printed pp.195–196; PDF pp.215–216) in Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit records clitic conjunction `=ö` ‘and’, repeated coordination in lists, and the alternative of juxtaposition with optional conjunction before the final term. It documents paired patterns `(h)am...ham` (‘both...and’), `či...či` (context-dependent ‘whether...or’ / ‘both...and’), `na...na` (‘neither...nor’) and `yā...yā` (‘either...or’). It separates narrative-text examples from elicited `laki_conv_1` examples.

The §3.14.1 cross-reference adds clause-level `valī` (‘but, however’) and notes that discourse particles/adverbs such as `=īš`, `anü`, `faqat`, `āxir`, `řāsī` and `yaʕnī` may connect clauses after pauses. These are not all conjunctions in the same grammatical sense. Clause coordination and discourse linking are therefore distinguished from the narrower word/phrase inventory of §3.12.

Created teacher-only audit `laki/research-drafts/Course2_Belelli_Harsini_Conjunctions_SourceAudit_2026-12-15.md` and registered manifest key `course2BelelliHarsiniConjunctionsAudit`. Harsini-specific, source romanization preserved, no learner lesson, quiz, answer key or `lessons/index.json` entry created. No main-branch or production changes, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 198. Belelli (2021) — Harsini verbal stems, causatives and passives source audit — 2026-12-15

Completed a primary-source page-level audit of §3.13 overview and §§3.13.1–3.13.1.4 (printed pp.144–152) in Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit records the Present/Past stem opposition and the constructions built on each stem. It distinguishes predictable stem correspondences from unpredictable pairs involving vowel alternation, contraction and suppletion. Prefix-conditioned lenition, glide formation, /h/ deletion and vowel coalescence are noted as processes that can obscure stem shapes. Asterisked stems are treated as reconstructed or unattested rather than as corpus evidence; primary Harsini attestations are separated from forms reported by Fattah or Lazard.

The causative section is qualified: the `-in-` Present / `-ān-` Past formation is often better understood as transitivizing, since not all derived verbs have a factitive meaning and lexical restrictions apply. Passive forms are sparsely attested; the `-ir-` Present / `-yā-` Past pattern is reported cautiously, and Fattah's alternative proposal remains unvalidated by Belelli's primary data.

Created teacher-only audit `laki/research-drafts/Course2_Belelli_Harsini_VerbalStems_Causatives_Passives_SourceAudit_2026-12-15.md` and registered manifest key `course2BelelliHarsiniVerbalStemsCausativesPassivesAudit`. Harsini-specific, source romanization and asterisk qualifications preserved. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to main, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 199. Belelli (2021) — Harsini complex verbs source audit — 2026-12-15

Completed a primary-source page-level audit of §3.13.2–§3.13.2.2 (printed pp.152–157) in Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit separates two structures: (1) nominal component + light verb, where the component may be a noun, adjective, adverb or prepositional phrase and carries most lexical meaning; and (2) simple verb + postverbal verbal particle, where the particle contributes spatial/manner nuance. It records common light verbs and their Harsini patterns, including `kird-/ka-`, `bī-/bu-`, `āwird-/ār-`, `hāt-/ā(y)-`, `kat-`, `dā-/de-`, `girt-/gir-`, `xword-/xwa-`, `dāšt-/dir-`, `čī-/č-`, `nyā-/n-`, `dī-/bīn-`, `kišyā-/kīš-` and `āyšt-/āž-`.

Postverbal particles recorded include `=ör`, `=(e)r`, `=(i)rā/=(a)rā`, `=ā` and the single-attested `=ow`. The audit keeps outward-motion `=(e)r` distinct from `=(a)r` ‘hit/strike’ and from Fattah's reported preverb `dir`, which Belelli says is not supported by additional primary data. Fattah-derived examples are explicitly separated from primary narrative-text attestations. Modal `bi-` may be omitted with complex verbs.

Created teacher-only audit `laki/research-drafts/Course2_Belelli_Harsini_ComplexVerbs_SourceAudit_2026-12-15.md` and registered manifest key `course2BelelliHarsiniComplexVerbsAudit`. Harsini-specific, source romanization and evidence provenance preserved. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No main-branch or production changes, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 200. Complete inventory of research drafts present on the feature branch — 2026-12-15

This addendum is a preservation index of **all 45 research-draft Markdown files dated 2026-12-15** found in the repository tree on the active feature branch at commit `e578075e2e14d1c6fd5efb7a21e6d42c80bbfde0`. It is deliberately an inventory, not a claim that every file is a final lesson or that every file has the same evidence status. Existing detailed archive sections 185–199 remain authoritative for the topics they discuss; this index also captures drafts and teaching/assessment artifacts that were not individually named in those sections.

### Course 1 research and evidence files
- `laki/research-drafts/Course1_Intro_Language_Dialect_ResearchMethod_LessonPlan_v1_0_2026-12-15.md`
- `laki/research-drafts/Course1_Laki_Interview_QuestionIndexed_TextConcordance_v1_0_2026-12-15.md`
- `laki/research-drafts/Course1_Laki_PublishedInterview_TextEvidence_Audit_2026-12-15.md`
- `laki/research-drafts/Course1_Qamus1978_AlphabeticSection_Index_v1_0_2026-12-15.md`

### Course 2 research, source audits, teaching packages and assessment blueprints
- `laki/research-drafts/Course2_Baran_CrossVariety_CatalogueOutline_Architecture_Audit_2026-12-15.md`
- `laki/research-drafts/Course2_Baran_OfficialOutline_vs_Avasin_24Theme_Crosswalk_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_Adpositions_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_Adverbs_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_ComplexVerbs_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_Conjunctions_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_DiscourseParticles_AdditiveClitic_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_Indefinites_Quantifiers_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_NounMorphology_PersonalPronouns_SourceEvidence_Audit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_Numerals_Classifiers_MeasureWords_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_Reflexive_Demonstrative_Interrogative_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Belelli_Harsini_VerbalStems_Causatives_Passives_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Adjectives_Comparison_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Adpositions_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Adverbs_DiscourseParticles_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_ArgumentStructure_Alignment_InformationStructure_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_ComplexVerbs_LightVerbs_VerbalParticles_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Conjunctions_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Conversion_CategoryFlexibility_SourceAudit_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Copula_Existentials_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Demonstratives_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Interrogatives_Indefinites_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Modal_NegativePrefixes_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Modality_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_NonFiniteVerbalForms_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_NounMorphology_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_NounMorphology_TeachingPackage_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Numerals_Classifiers_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_PastStem_Constructions_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Perfect_Pluperfect_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_PersonalEndings_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_PersonalPronouns_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Physical_Mental_Emotional_States_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_PresentStem_Constructions_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Progressive_Periphrasis_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_StemAlternations_Causatives_Passives_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_Syntax_Coordination_Subordination_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_VerbalStems_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_WordFormation_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Laki_GrammarBook_Bibliographic_and_Structure_Verification_2026-12-15.md`

### Cross-course completion planning
- `laki/research-drafts/Laki_Two_Course_Completion_Plan_2026-12-15.md`

### Preservation and interpretation notes
- Every path above was present in the feature-branch repository tree at the recorded branch head. The detailed file content remains in its own file; this index does not duplicate or replace those contents.
- Some source audits are registered in `laki/curriculum-status.json`; some teaching packages and assessment blueprints are standalone supporting artifacts and are not represented by a one-to-one manifest key. Absence of a dedicated manifest key is not evidence that the file is lost.
- Harsini-specific evidence and teacher-facing assessment blueprints remain teacher/research materials, not approved universal Laki content or learner-ready lessons.
- No draft is promoted to the canonical learner sequence by this inventory. No incomplete learner content is added to `lessons/index.json`.
- Existing project restrictions remain: work stays on `feat/avasin-laki-pathway-activation-2026-12-12`; PR #144 remains Draft/unmerged; no change to `main`, production data, deployment or publication is authorized by this archive operation.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 201. Belelli (2021) — Harsini modal and negative prefixes source audit — 2026-12-15

Completed a page-level primary-source audit of §3.13.3 (printed pp.157–159), §3.13.4 (printed p.159), and the morphophonological cross-reference §2.5.1 (printed pp.63–67) in Sara Belelli, *The Laki Variety of Harsin: Grammar, Texts, Lexicon* (2021), DOI 10.20378/irb-51703.

The audit records `ma-/m-` for Present Indicative and Imperfect formation, including its attachment to Present vs. Past stems, the normally associated preceding clitic `=a` (=IND), its vowel-conditioned absence/optionality, the lack of primary stress attraction, and incompatibility with `dāštin` ‘to have’. It distinguishes `bi-/b-` for Subjunctive and Imperative, its optional omission with complex verbs, and its incompatibility with `dāštin`.

Negation is separated by tense/mood: `ni-` combines with `ma-` for negative Present Indicative and Imperfect, excluding affirmative `=a`; `na-/n-` negates the other tenses and moods and excludes `bi-`. Prefix-triggered changes before stems beginning /b/, /d/, /h/, /w/ and /y/ are cross-referenced to §2.5.1 rather than simplified into a single unqualified rule. The source's statement that negative `ma-` Prohibitive is unattested in the available Harsini material is retained with the author's explicit caveat that its absence cannot be decisively excluded.

Created teacher-only audit `laki/research-drafts/Course2_Belelli_Harsini_Modal_NegativePrefixes_SourceAudit_2026-12-15.md` and registered manifest key `course2BelelliHarsiniModalNegativePrefixesAudit`. Harsini-specific evidence, source romanization, morpheme boundaries and uncertainty are preserved. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 202. Preservation and manifest registration — Harsini personal endings source audit — 2026-12-15

Reviewed the existing teacher-facing source audit `laki/research-drafts/Course2_Harsini_PersonalEndings_SourceAudit_2026-12-13.md` against Belelli (2021), §3.13.5, printed pp.159–162, and its paradigmatic cross-references in §§3.13.6–3.13.7. The existing audit already records the Present, Imperative/Prohibitive and Past ending sets; stem-conditioned bracketed allomorphs; clitic-conditioned final /t/; Harsini's source-described neutral alignment; the use of Past endings in Present Perfect; and the distinction between Belelli corpus examples and Fattah secondary citations.

No duplicate lesson or duplicate source audit was created. The existing audit was preserved and updated only to include the required Avasin credit line. It is now registered in `laki/curriculum-status.json` as `course2HarsiniPersonalEndingsSourceAudit`. The material remains teacher-only, Harsini-specific and not learner-ready. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 203. Preservation, registration and scope check — Harsini Present-stem finite constructions — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_PresentStem_Constructions_SourceAudit_2026-12-13.md` together with its teacher assessment blueprint `laki/research-drafts/Course2_Harsini_PresentStem_Constructions_Assessment_Blueprint_v1_0_2026-12-15.md`. The source audit covers Belelli (2021), §§3.13.6.1–3.13.6.3, printed pp.162–168: Present Indicative, Present Subjunctive, Imperative and Prohibitive.

Preserved distinctions include: Present Indicative `ma-/m-` and preceding-host `=a`; Present Subjunctive `bi-/b-`; Prohibitive `na-) replacing `bi-`; the two-person Imperative; irregular `dāštin` ‘have’ and ‘go’; possible 2PL Imperative/Prohibitive versus 3PL Subjunctive ambiguity; and the author's cautious treatment of inserted /t/ and /a/ before following clitics. Harsini-specific scope, secondary Fattah example provenance, and the absence of independent corpus-audio verification remain explicit.

The existing source audit received the required Avasin credit line and is now registered in `laki/curriculum-status.json` as `course2HarsiniPresentStemConstructionsSourceAudit`. The related 12-item assessment blueprint remains teacher-only, not a student quiz. No learner lesson, answer key for learners, or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, DOI 10.20378/irb-51703; official repository record https://unora.unior.it/handle/11574/204065.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 204. Preservation, registration and evidence-limit review — Harsini Past-stem finite constructions — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_PastStem_Constructions_SourceAudit_2026-12-13.md` and its teacher assessment blueprint `laki/research-drafts/Course2_Harsini_PastStem_Constructions_Assessment_Blueprint_v1_0_2026-12-15.md`. The source audit covers Belelli (2021), §3.13.7.1–3.13.7.3, printed pp.169–173: Preterite, Imperfect and Past Subjunctive.

The review preserves the distinction between Preterite (Past stem + personal endings; negative `na-`), Imperfect (`ma-` + Past stem + personal endings), and the reported Past Subjunctive (`bi-` + Past stem + `-ā-` + endings). It retains Belelli's note that Present Perfect is generally preferred for unspecified past events, the Harsini/Laki-Kermanshahi qualification of the Imperfect, and the competing analyses of `-ā-` in `ma-wāry-ā-ø` rather than treating it as a proven productive infix.

The Past Subjunctive paradigm is explicitly attributed to Fattah (2000:389) as cited by Belelli; the book reports only one example in the available Harsini material and calls the information provisional. This is not a broadly corpus-established paradigm. The existing source audit received the required Avasin credit and is registered as `course2HarsiniPastStemConstructionsSourceAudit` in `laki/curriculum-status.json`. Its related 12-item assessment remains teacher-only. No learner lesson, learner quiz, or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), DOI 10.20378/irb-51703; official book record https://unora.unior.it/handle/11574/204065; separately catalogued corpus https://fd-repo.uni-bamberg.de/records/53x0k-zxv69.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 205. Preservation, registration and evidence-limit review — Harsini Perfect and Pluperfect — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_Perfect_Pluperfect_SourceAudit_2026-12-13.md` together with its 12-item teacher assessment blueprint `laki/research-drafts/Course2_Harsini_Perfect_Pluperfect_Assessment_Blueprint_v1_0_2026-12-15.md`. The source audit covers Belelli (2021), §§3.13.8.1–3.13.8.2, printed pp.173–176, with the Past clitic copula paradigm cross-reference in §3.13.11.1, pp.179–182.

The review preserves the Perfect formula (Past stem + personal endings + 3SG Present clitic copula) and Pluperfect formula (Past stem + conjugated Past clitic copula). It keeps the Perfect's present-relevance and general preference for unspecified past-time reference distinct from the Pluperfect's anteriority to a past reference point. Belelli leaves the 3SG Perfect /ī/ morphologically unanalyzed; its possible relationship to the Past Participle-forming morpheme remains tentative. The final /s/ of the 3SG Present copula is conditioned by further suffixation. Contextual Pluperfect forms that translate like Past Subjunctives are not automatically reclassified as such.

The example `kat=ün` ‘they had fallen’ remains attributed to Fattah (2000:379) as cited by Belelli, not represented as a newly audio-verified token. The underlying audit did not independently inspect the separately catalogued corpus transcription PDF or WAV files. The source audit received the required Avasin credit and is registered in `laki/curriculum-status.json` as `course2HarsiniPerfectPluperfectSourceAudit`. The assessment blueprint remains teacher-only. No learner lesson, learner quiz, or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, DOI 10.20378/irb-51703; official book record https://unora.unior.it/handle/11574/204065; separately catalogued corpus https://fd-repo.uni-bamberg.de/records/53x0k-zxv69.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 206. Preservation, registration and evidence-limit review — Harsini copula and locative-existential constructions — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_Copula_Existentials_SourceAudit_2026-12-13.md` together with its 12-item teacher assessment blueprint `laki/research-drafts/Course2_Harsini_Copula_Existentials_Assessment_Blueprint_v1_0_2026-12-15.md`. The audit covers Belelli (2021), §§3.13.10–3.13.11.3, printed pp.178–188: the verbal-system summary, Present and Past clitic copulas, full verb `bīn` ‘be/become’, and locative-existential forms based on `hā-`.

The review preserves the distinction between the Present clitic copula and full `bīn`; the independent (non-enclitic) negative Present copula; and the Past clitic copula used for Pluperfect rather than as the main predicate in past copular clauses in the available data. It retains the source's qualification that past copular clauses use full Preterite forms of `bīn` in the described material. The `bīn` paradigm is partly reconstructed from sparse Harsini evidence and Fattah (2000:522ff.), so unattested forms and the reconstructed Present `*wu-` must not be presented as equally corpus-attested.

The special Present locative-existential `hā-` construction is kept distinct: the described location phrase follows the existential verb; negative Present uses the independent negative Present copula; other tenses/moods use `bīn` with a locative expression, whose position can vary. The separate corpus transcription PDF and WAV files were not independently inspected. The source audit received the required Avasin credit and is registered as `course2HarsiniCopulaExistentialsSourceAudit` in `laki/curriculum-status.json`. Its assessment remains teacher-only. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, DOI 10.20378/irb-51703; official book record https://unora.unior.it/handle/11574/204065; separately catalogued corpus https://fd-repo.uni-bamberg.de/records/53x0k-zxv69.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 207. Preservation, registration and evidence-limit review — Harsini personal pronouns, clitics and reflexives — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_PersonalPronouns_Clitics_SourceAudit_2026-12-13.md`, covering Belelli (2021), Chapter 3, §3.3, printed pp.93–102. The audit distinguishes independent personal pronouns from bound/enclitic forms; records person/number paradigms, phonologically conditioned allomorphy, syntactic functions, possessive and object uses, and the reflexive `wiž` construction.

The review preserves the evidence boundary between Harsin, Kakavandi and Češin. It does not generalize Harsini forms to all Laki. The reported reciprocal form `yaktir(ik)ī` remains attributed to Fattah (2000) and is not represented as attested in Belelli's Harsini corpus; the corpus use of `yak` ‘each other’ remains a separate observation. The audit also retains uncertainty about the distribution of 3SG enclitic allomorphs and the exceptional reflexive examples.

The existing source audit received the required Avasin credit and is registered in `laki/curriculum-status.json` as `course2HarsiniPersonalPronounsCliticsSourceAudit`. No learner lesson, learner quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, DOI 10.20378/irb-51703; Chapter 3, §3.3, pp.93–102; official repository record https://unora.unior.it/handle/11574/204065.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 208. Preservation, registration and evidence-limit review — Harsini non-finite verbal forms — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_NonFiniteVerbalForms_SourceAudit_2026-12-13.md` and its 12-item teacher assessment blueprint `laki/research-drafts/Course2_Harsini_NonFiniteVerbalForms_Assessment_Blueprint_v1_0_2026-12-15.md`. The source audit covers Belelli (2021), §3.13.9, printed pp.176–177, with the two-stem framework in §3.13, p.144.

The review preserves the distinction between the Infinitive and Past Participle, both based on the Past stem. The Infinitive is formed with `-(i)n`, whose vowel is realized after consonant-final Past stems rather than being mechanically pronounced after every stem. It behaves as a verbal noun, can take nominal suffixes and possessive bound pronouns, occupy nominal argument positions, and occur with complements. Its reported use as the main verb of purpose adverbial clauses remains qualified as an observation that it “seems” to occur.

The Past Participle is normally adjectival but may function as a noun and can take complements. Its suffix distribution (`-ī/-e` after consonant-final stems, `-ā` after /y/-final stems, and zero after vowel-final stems) is explicitly attributed to Fattah (2000:385ff.) as cited by Belelli, not presented as a fully independently established Harsini paradigm. The source's warning that Past Participles are infrequent is retained. The Present-Gerund-like use in example (355) remains an exceptional, rare occurrence, not a general rule. Example (354) remains attributed to Fattah (2000:513), not newly audio-verified.

The source audit received the required Avasin credit and is registered in `laki/curriculum-status.json` as `course2HarsiniNonFiniteVerbalFormsSourceAudit`. The related 12-item blueprint remains teacher-only. The separate Bamberg corpus transcription PDF and WAV files were not independently inspected/listened to in this audit. No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, DOI 10.20378/irb-51703; §3.13.9, pp.176–177; official book record https://unora.unior.it/handle/11574/204065.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 209. Preservation, registration and evidence-limit review — Harsini progressive periphrasis and phrasal aspect — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_Progressive_Periphrasis_SourceAudit_2026-12-13.md` and its 12-item teacher assessment blueprint `laki/research-drafts/Course2_Harsini_Progressive_Periphrasis_Assessment_Blueprint_v1_0_2026-12-15.md`. The source audit covers Belelli (2021), §3.13.12, printed pp.189–190.

The review distinguishes the Harsini Imperfect's progressive, durative, repetitive and habitual past meanings from the separate progressive periphrasis. In the present periphrasis, both `dāštin` ‘have’ and the main verb are finite Present Indicative forms; in the past periphrasis, the auxiliary is Preterite and the main verb Imperfect. Belelli reports that the periphrasis does not permit negation; no negative forms are invented.

The uncertain analysis of final `-ā-` in `ma-wāry-ā-ø` remains marked `IMPF?`, with the author's alternative analyses preserved. Iterative/continuative `har` constructions remain separate from the auxiliary progressive. Imminent-action ‘want’ + Subjunctive remains distinct from ordinary volitional ‘want’. The possible inchoative serialization with ‘bring’ or ‘take’ remains tentative. Examples (385) and (386) remain attributed to Fattah (2000:505) as cited by Belelli; they are not represented as primary corpus tokens. The separately catalogued Bamberg transcription PDF and WAV files were not independently inspected/listened to in this audit.

The source audit received the required Avasin credit and is registered in `laki/curriculum-status.json` as `course2HarsiniProgressivePeriphrasisSourceAudit`. The related 12-item assessment blueprint remains teacher-only. No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, DOI 10.20378/irb-51703; §3.13.12, pp.189–190; official repository record https://unora.unior.it/handle/11574/204065.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 210. Preservation, registration and evidence-limit review — Harsini modality — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_Modality_SourceAudit_2026-12-13.md` and its 12-item, 24-point teacher assessment blueprint `laki/research-drafts/Course2_Harsini_Modality_Assessment_Blueprint_v1_0_2026-12-15.md`. The source audit covers Belelli (2021), §3.13.13, printed pp.190–193.

The review preserves distinct constructions: lexical possibility `šāad` ‘maybe/perhaps’; impersonal possibility/capability with conjugated 3SG `bīn`; personal ability with `tünis(t)-` (Present stem `tün-`); volition with two reported Present stems `xā-` and `eyt-/e-`, and Past `xās(t)-`; necessity/obligation with fixed `me`; and permission/letting or hortative uses with fixed `bīlā` or conjugated `īl-`. Dependent Subjunctive predicates are retained where attested, without extending them into unsupported general rules.

Evidence qualifications remain explicit: `xā-` is reported only once in the available corpus described, while `eyt-/e-` appears in the other cited cases; `xās(t)-` is the only Past stem attested in the discussed material, not proof that no other form exists. The impersonal 3SG `bīn` construction is not converted into an invented personal ‘can’ paradigm. `šāad` remains a lexical item, not a finite paradigm. Fixed `me` is distinguished from its imminent-event function in §3.13.12; fixed `bīlā` is distinguished from conjugated `īl-`. Forms `bāad` and `bās` are not added without independent Harsini evidence.

The separate corpus transcription PDF and WAV recordings were not independently inspected/listened to in this audit. The source audit received the required Avasin credit and is registered in `laki/curriculum-status.json` as `course2HarsiniModalitySourceAudit`. The related 12-item assessment blueprint remains teacher-only. No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, DOI 10.20378/irb-51703; §3.13.13, pp.190–193; official book record https://unora.unior.it/handle/11574/204065.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 211. Preservation, registration and evidence-limit review — Harsini argument structure, alignment and information structure — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_ArgumentStructure_Alignment_InformationStructure_SourceAudit_2026-12-13.md` and its 12-item teacher assessment blueprint `laki/research-drafts/Course2_Harsini_ArgumentStructure_Alignment_InformationStructure_Assessment_Blueprint_v1_0_2026-12-15.md`. The audit draws on Belelli (2021), §§2.2–2.3, 3.3.2, 3.4, 3.13.2.2 and 3.13.14, and a comparative chapter by Rasekh-Mahand (2024), pp.236–243.

The review preserves the distinction between verbal agreement suffixes, independent pronouns and pronominal clitics. Harsini subject agreement is reported on the verb; overt independent subject pronouns can be redundant and often add emphasis or contrast. Left and right dislocation examples show that a rigid surface constituent template cannot be inferred from these examples alone. Direct objects are distinguished from Instrument, Comitative, Source, Goal and Recipient roles. Experiencer clitics remain construction-specific, not a general rule for all arguments.

Alignment claims remain carefully delimited: Belelli reports ergative properties in Harsini past transitive constructions, but this is not conflated with the roles of pronominal clitics or with Kakavandi alignment. The comparative source reports that pronominal clitics are not A-past markers in Harsini or Češin, unlike the described Kakavandi pattern; this does not erase other past-transitive alignment properties. No productive nominal ergative-absolutive case paradigm is inferred. A categorical SOV rule is not established by the small set of examples; broad OV/head-initial typology is not presented as a Harsini corpus count.

The separate seven-text Harsini transcription PDF and WAV archive were not independently inspected, and corpus timecodes were not checked against audio in this audit. Harsini, Češin and Kakavandi evidence remain separate. The source audit received the required Avasin credit and is registered in `laki/curriculum-status.json` as `course2HarsiniArgumentStructureAlignmentInformationStructureSourceAudit`. The related 12-item blueprint remains teacher-only. No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, DOI 10.20378/irb-51703; Rasekh-Mahand (2024), DOI 10.1515/9783111168852-007.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 212. Preservation, registration and evidence-limit review — Harsini coordination, subordination and conditional clauses — 2026-12-15

Reviewed the existing source audit `laki/research-drafts/Course2_Harsini_Syntax_Coordination_Subordination_SourceAudit_2026-12-13.md` and its 12-item, 24-point teacher assessment blueprint `laki/research-drafts/Course2_Harsini_Syntax_Coordination_Subordination_Assessment_Blueprint_v1_0_2026-12-15.md`. The audit is based on Belelli (2021), Chapter 3 §3.14, printed pp.195–212, with examples (411)–(463).

The review preserves coordination versus subordination versus parataxis; narrow coordinating conjunctions versus discourse particles; and the reported complementizer variants `ki/ka/gi/ga` without normalizing quoted forms. Mood selection is expressed as semantic tendencies (eventuality/contingency/uncertainty, reality, irreality), not mechanical tense concord. Relative clauses remain divided into restrictive, non-restrictive, cleft/intermediate and indefinite types. Finite Subjunctive purpose clauses remain distinct from the few apparent/limited Infinitive examples. Temporal, consequence, causal and concessive constructions are not flattened into one generic adverbial pattern.

The source reports no adverbial comparison clauses in the available Harsini material; this is non-attestation, not proof of impossibility. Conditional example (460) remains ambiguous between real past and counterfactual readings, and the author’s uncertainty about Imperfect in the protasis is retained. Examples attributed to Fattah (2000) remain secondary citations, not primary corpus examples. The cited corpus locators/timecodes have not been independently checked against the separate transcription PDF or WAV archive.

The source audit received the required Avasin credit and is registered in `laki/curriculum-status.json` as `course2HarsiniSyntaxCoordinationSubordinationSourceAudit`. The 12-item assessment blueprint remains teacher-only. No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, Chapter 3 §3.14, pp.195–212. DOI: 10.20378/irb-51703; official record https://unora.unior.it/handle/11574/204065.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 213. Cross-audit — adpositions, adverbs and conjunctions — 2026-12-15

Added the integrated boundary review `laki/research-drafts/Course2_Harsini_Adpositions_Adverbs_Conjunctions_CrossAudit_v1_0_2026-12-15.md`. It aligns the three page-level Belelli audits for §3.9 (adverbs, pp.126–128), §3.11 (adpositions, pp.131–142), and §3.12 (conjunctions, pp.143–144), with clause-level coordination cross-reference to §3.14.1 (pp.195–197). The three detailed audits and their 12-item teacher-facing assessment blueprints were already present and registered; their scope remains Harsini of Harsin, not all Laki.

The cross-audit preserves four important boundaries: (1) adverbs and prepositions overlap formally, so construction and syntactic function guide classification; (2) adverb-nouns and grammaticalized secondary prepositions retain different structural analyses; (3) `va/=a` used before an abstract noun in a manner expression is not a productive suffix rule; and (4) `=ö` coordination must be distinguished from discourse particles such as `=īš`, `anü`, `faqat`, `āxir`, `řāsī` and `yaʕnī`. Word/phrase coordination in §3.12 is kept separate from clause-level coordination/subordination in §3.14.

Three earlier research summaries dated 2026-12-13 were retained, received the required Avasin credit and registered as legacy teacher/research audits; the newer 2026-12-15 page-level audits remain the primary working references. Narrative corpus, elicited conversation and Fattah secondary-source examples remain distinct. Corpus audio/timecodes have not been independently rechecked in this cross-audit. No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, §§3.9–3.12, pp.126–144; §3.14.1, pp.195–197. DOI: 10.20378/irb-51703.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 214. Corpus retrieval recheck — Harsini seven-text corpus and word-order sampling readiness — 2026-12-15

Revisited `laki/research-drafts/Course2_Harsini_Corpus_WordOrder_Access_Audit_2026-12-13.md` and refreshed its evidence record. The official legacy FD-Repo page remains public, labels the dataset Open, and lists the transcription PDF, WAV archive ZIP and overview PDF with published MD5 values. It describes seven Harsini texts recorded in Harsin in 2014. The exact transcription PDF download endpoint was followed again and remains inaccessible to the retrieval service. The University of Bamberg's current language/corpus hub lists replacement DOI `10.48564/unibafd-5ny05-56352`, but the DOI target could not be opened in this session; the hub table currently labels the Zenodo counterpart TBA.

This confirms metadata and a public file listing, not possession of the files. No bytes were downloaded, no local MD5 was computed, no transcription or WAV was inspected, and no token, timecode, locator or word-order count was independently checked. The pre-existing sampling protocol remains a plan only; no categorical SOV or other constituent-order generalization is added. The audit received the required Avasin credit and the `corpusAccessAudit` entry in `laki/curriculum-status.json` was updated with the fresh result, exact endpoint and explicit non-verification flags.

**Source record:** University of Bamberg FD-Repo, *The Laki variety of Harsin*, https://fd-repo.uni-bamberg.de/records/53x0k-zxv69; current corpus hub https://extern.fis.uni-bamberg.de/en/entities/researchdata/a32bba66-44ea-4a4b-aaff-92e00d7b32c8/; replacement DOI 10.48564/unibafd-5ny05-56352.

No email was sent. No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 215. Revised corpus-access request draft — University of Bamberg — 2026-12-15

Revised the existing draft `laki/research-drafts/Bamberg_Harsini_Corpus_Access_Request_Draft_2026-12-13.md` using the latest corpus endpoint checks recorded in §214. The request now addresses the central Research Data Management service at `fdm@uni-bamberg.de` and copies the FD-Repo technical support address `fdm.its@uni-bamberg.de`. It includes the current corpus hub, legacy record, exact inaccessible PDF endpoint, three file names, published MD5 values, and explicit statement that no bytes or local checksums have been obtained. It asks for the canonical replacement record, working PDF/WAV links, access conditions and citation guidance.

The draft is registered in `laki/curriculum-status.json` as `harsiniCorpusAccessRequestDraft`, with status `revised-email-draft; not-sent`. The user must review it and replace `[Your name]` before sending. No email was sent and no external contact was initiated. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 216. Noun-phrase internal structure cross-audit — 2026-12-15

Created `laki/research-drafts/Course2_Harsini_NounPhrase_InternalStructure_CrossAudit_v1_0_2026-12-15.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniNounPhraseInternalStructureCrossAudit`. The cross-audit consolidates Belelli (2021) Chapter 3, §§3.1–3.8 and §3.14.2.2 (printed pp.71–125 and 199–202), cross-checking existing noun morphology, adjectives, demonstratives, interrogatives, indefinites, numerals/classifiers and relative-clause audits.

Main result: the book does not present a single rigid, exhaustive NP template. The evidence supports a cautious functional map of left-edge determiners, nominal head, post-head modifiers, number/definiteness morphology, phrase-edge clitics and relative-clause extension. Modifier linking is not one uniform ezafe rule: simple juxtaposition, ezafe `=i`, open-compound marker `=a`, and the separately described linking vowel construction must remain distinct. Demonstrative `=a`, compound `=a`, definite `-a`, copular/indicative/directional homonyms, relative `=ī`, indefinite `-ī` and bound-pronoun `=ī` must not be collapsed. The source's optionality, speaker variation, counterexamples and ambiguous example (68) remain explicit.

The cross-audit is teacher/research-only, Harsini-specific, and not a learner lesson or canonical course unit. No learner quiz, answer key or `lessons/index.json` entry was created. Separate corpus PDF/WAV files have not been independently retrieved or audio-verified; book locators do not imply that check. No edits to `main`, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 217. Cross-audit — noun phrase, predicate and clause boundaries — 2026-12-15

Added `laki/research-drafts/Course2_Harsini_NounPhrase_VerbPhrase_ClauseBoundary_CrossAudit_v1_0_2026-12-15.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniNounPhraseVerbPhraseClauseBoundaryCrossAudit`. The review aligns the existing Harsini noun-phrase audit and noun-morphology teaching package with the verbal-stem, complex-verb, causative/passive, argument-structure and coordination/subordination audits.

The central curriculum decision is to keep three interacting domains distinct: (1) nominal-group structure and nominal morphology; (2) predicate/verb morphology, complex predicates and valency; and (3) clause structure, argument realization, information structure and sentence combining. A nominal component inside a complex verb is not automatically a free NP argument; phrase-edge clitics must be interpreted with their host and clause context; and relative-head marking is distinct from the relative clause itself. The source does not establish a rigid universal NP/VP template, and the current evidence does not establish a categorical Harsini SOV rule.

A six-block planning map is proposed (noun morphology; NP construction; verb morphology; complex predicates/valency; clause structure; sentence combining). This is not a canonical numbered sequence. Harsini evidence remains separate from other Laki varieties; primary corpus, elicitation and secondary citations remain distinct. The separate seven-text corpus PDF/WAV files have not been independently retrieved/listened to. No learner-facing lesson, quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source record:** Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, Chapter 3, §§3.1–3.14. DOI: 10.20378/irb-51703; https://unora.unior.it/handle/11574/204065.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 218. Word-formation / NP / predicate boundary cross-audit — 2026-12-15

Added `laki/research-drafts/Course2_Harsini_WordFormation_NP_Predicate_Boundary_CrossAudit_v1_0_2026-12-15.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniWordFormationNPBoundaryCrossAudit`. The review aligns Belelli Chapter 4 word formation with Chapter 3 nominal morphology, category flexibility, complex verbs and clause structure.

The curriculum decision is to retain the three Chapter 4 processes only: derivation, reduplication and compounding. The available primary-source pass does not establish a separate conversion/zero-derivation process. Category flexibility (adjectives used nominally/adverbially, nouns used adjectivally, and adverb-nouns) is documented elsewhere and should be taught as contextual grammatical function, not automatically as lexical conversion.

The audit separates lexical derivation from nominal inflection and verbal prefixes; lexical reduplication from distributive repeated-word constructions with =a or va; and nominal compounds from free NPs and complex verbs. It also preserves the source's competing/uncertain analyses (including hām-/ham-, bī-/bā-, and düredür) rather than imposing a single analysis. A seven-step planning sequence is proposed as a non-canonical teaching map only.

Evidence remains Harsini-of-Harsin specific. Corpus, elicited and secondary-source examples remain separate. Printed-page images and corpus PDF/WAV have not been independently rechecked; the historical conversion lesson remains unrecovered. No learner-facing Laki text, quiz, answer key, canonical lesson number or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source:** Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, Chapter 3 §§3.1–3.2, 3.9, 3.13; Chapter 4 §§4.1–4.3. DOI: 10.20378/irb-51703.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 219. Derivation productivity, morpheme segmentation and evidence-class audit — 2026-12-15

Added `laki/research-drafts/Course2_Harsini_Derivation_Productivity_MorphemeSegmentation_Audit_v1_0_2026-12-15.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniDerivationProductivitySegmentationAudit`. This deepens the existing Chapter 4 §4.1 audit (Belelli 2021: 213–218) by separating source-stated productivity from single examples, lexicalized forms, borrowed affixes, secondary citations and unresolved analyses.

Key controls: relational-adjective `-ī` is explicitly highly productive, but this claim is not generalized to all `-ī` functions; `-(a)vān` is reported as almost unproductive and its examples are secondary citations to Fattah; `-gar/-čī` have Turkish-origin identification and examples but no individual productivity rating; `-(y)atī` is explicitly limited to a small number of nouns; `-ā`, `-īya` and `-an` are occasional borrowed forms reported as unproductive. The distinct forms `-ī`, `-ī(n)`, `-in` are not merged. Diminutive-looking lexicalized words are not mechanically segmented. The source's uncertainty between prefixation and copulative-compound analysis for `bī-/bā-` forms is retained.

The audit also distinguishes derivational morphology from nominal/verbal inflection, lexical prefixes from verbal mood/negative prefixes, internal linker `-a-` from clitic `=a` and word-final `-a`, and suffixes from full compound lexemes. Printed forms such as `tawānāy`, `zim(is)sān` and `tāw(is)sān` are preserved without invented segmentation.

Evidence remains Harsini-of-Harsin specific. Fattah citations are not reclassified as primary corpus attestations. This pass used the existing page-specific source notes; it did not independently verify page images or retrieve/listen to the corpus PDF/WAV. No learner-facing Laki prose, student quiz, answer key, canonical lesson number or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source:** Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, Chapter 4 §4.1, pp.213–218; related footnote p.316.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 220. Direct PDF verification of Harsini derivation — 2026-12-15

Reopened the published Belelli (2021) PDF through the University of Naples repository and checked Chapter 4 §4.1, printed pp.213–218, alongside the transcription note (pp.ix–x). Expanded the audit at `laki/research-drafts/Course2_Harsini_Derivation_Productivity_MorphemeSegmentation_Audit_v1_0_2026-12-15.md` and updated its manifest record `course2HarsiniDerivationProductivitySegmentationAudit`.

Verified clarifications: `-a` also attaches to verbal stems to form action nouns and to complex lexemes with verbal-origin elements; `-gar/-čī` are explicitly Turkic-origin and can derive trade/profession or agent nouns from nouns or verbal stems; `-(a)vān` is “almost unproductive” with examples cited secondarily to Fattah; `-(i)ssān`, `-dā(n)`, `-man`, `-sān`, `-wāna/-wānik`, `-ar/-ān`, `-(y)atī`, `-āna` and `-akī` have their source functions retained without invented productivity. The source's phrase calling `ham-` a Persian-like variant “of this suffix” after discussing prefix `hām-` is recorded as source wording inconsistency, not silently repaired.

The published book explicitly says its transcription orthography is provisional and minor inconsistencies may remain. Therefore forms are preserved as printed; they are not silently regularized to Avasin spelling. This verifies the book text, not the separate corpus PDF/WAV, and does not generalize Harsini evidence to all Laki. No learner lesson, quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source:** Belelli (2021), Chapter 4 §4.1, pp.213–218; transcription note pp.ix–x. PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 221. Harsini reduplication and compounding boundary audit — 2026-12-15

Added `laki/research-drafts/Course2_Harsini_Reduplication_Compounding_Boundary_Audit_v1_0_2026-12-15.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniReduplicationCompoundingBoundaryAudit`.

The audit separates direct lexical repetition, sound-symbolic forms, repetition with linking material, vowel/initial-sound alternation, and distributive repeated-word constructions. It preserves the unresolved medial `-e-` in `düredür`. It distinguishes copulative compounds (two semantic heads) from determinative compounds (qualifier/head relation), including both attested orders and noun/adjective combinations. It also distinguishes internal linker `-a-`, clitic `=a`, and coordination clitic `=ö`, and keeps nominal compounds separate from complex verbs in §3.13.2.

Examples and glosses are kept as recorded in the source audit, including uncertainty markers. The artifact is Harsini-of-Harsin specific and teacher/research only. It is based on the existing page-specific source audit and previously recorded text verification; the PDF endpoint could not be reopened through web retrieval in this pass, so no new visual page-image, corpus WAV or transcription verification is claimed. No learner-facing prose, quiz, answer key, canonical lesson number or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**Source:** Belelli (2021), Chapter 4 §§4.2–4.3, pp.218–225; cross-references Chapter 3 §§3.1.5–3.1.6 and §3.13.2.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 222. Harsini word-formation three-process consistency QA — 2026-12-15

Added `laki/research-drafts/Course2_Harsini_WordFormation_ThreeProcess_Consistency_QA_v1_0_2026-12-15.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniWordFormationThreeProcessConsistencyQA`.

Cross-artifact QA compared the Chapter 4 source audit, derivation productivity/segmentation audit, word-formation boundary cross-audit, reduplication/compounding boundary audit and the 12-item teacher assessment blueprint. Two editorial ambiguities were corrected:
1. The source-audit opening and assessment WF07 now distinguish lexical reduplication from the separate distributive repeated-word construction with `=a`.
2. WF11 now distinguishes internal `-a-`, open-compound clitic `=a`, coordination clitic `=ö` and word-final derivational `-a`; it preserves the tentative analysis of final `-a` in `zuwān gwij(i)ra` and names more firmly recorded suffix examples `qwitqwitkara` and `(māɫ)hāɫunīšāndara`.

Copulative vs determinative compounds, dependent vs descriptive subtypes, flexible member order, compounds vs complex verbs, and the absence of a separately established productive conversion process remain consistent across the reviewed artifacts. The assessment blueprint remains teacher-facing and not learner-ready.

Evidence limitations remain: no new page-image, corpus transcription or WAV verification was performed in this pass; all grammatical generalizations remain Harsini-of-Harsin specific. No learner lesson, quiz, answer key, canonical lesson ID or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 223. Direct-source refinement — reduplication linker and productivity — 2026-12-15

A fresh retrieval of Belelli's published source text led to a correction across the Course 2 word-formation artifacts. The earlier description of the linker in `düredür` as potentially “a special change in this example” was not source-faithful enough. Belelli §4.2 offers two alternatives: Persian-like ezāfe `=e`, or an occasional variant of the reduplication linker `-a-`, perhaps conditioned by phonology. In §3.1.5.1, the author separately describes Persian-like `=e` as fixed with its host and non-productive in the cited occurrences. The source's two discussions are now both preserved rather than forced into a single analysis.

Direct-source retrieval also confirms that echoic reduplication is explicitly “very productive,” creating neologisms and wordplay in the Harsini texts; this productivity statement is not generalized to all reduplication. Compounding is described as the most productive mechanism of lexical innovation in Harsini. The `=a` repeated-word distributive construction is listed with `māɫa māɫ`, `viɫāta viɫāt`, `šara šar`, `sarbāna sarbān`, and `yaka yak`; §3.9.1 separately describes `yaka yak` as a reduplicated adverbial expression with distributive reading.

Updated artifacts:
- `laki/research-drafts/Course2_Harsini_WordFormation_SourceAudit_2026-12-13.md`
- `laki/research-drafts/Course2_Harsini_Reduplication_Compounding_Boundary_Audit_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_WordFormation_Assessment_Blueprint_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_WordFormation_NP_Predicate_Boundary_CrossAudit_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_WordFormation_ThreeProcess_Consistency_QA_v1_0_2026-12-15.md`
- `laki/curriculum-status.json`

**Source:** Belelli (2021), *The Laki Variety of Harsin*, Chapter 3 §§3.1.5.1 and 3.9.1, pp.85 and 127; Chapter 4 §§4.2–4.3, pp.218–220. The PDF's transcription system remains explicitly provisional (Notes on transcription, pp.ix–x). No new corpus WAV listening or independent corpus transcription-token verification was performed. No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 224. Direct-source compounding taxonomy and boundary audit — 2026-12-15

The published text of Belelli (2021) §4.3, pp.220–225 was reopened in an accessible full-text rendering and checked line by line. The formal taxonomy is now recorded accurately: the introduction says compounds may ideally be divided into “copulative” and “descriptive”; formal subsections are §4.3.1 Copulative and §4.3.2 Determinative; determinative compounds are divided into dependent and descriptive types. These are nested classification levels, not competing flat taxonomies.

The boundary audit now records:
- Copulative compounds: both elements are semantic heads, often synonyms/complements, with unity/totality readings. Adjective + adjective is attested. The source reports no verbal-origin members in this subclass in the available material. The conjunction clitic =ö may join members and can sometimes alternate with juxtaposition. Prepositional-origin bar occurs in a small number of compounds (e.g. baraftāw) and is not the general linker.
- Dependent determinatives: genitival/case relation between a semantic head (noun, adjective or verbal stem) and qualifier (noun, adjective or adverb); qualifier can precede or follow; vocalic linkers -a-/-ā- are rare. These compounds can take derivational affixes.
- Dependent subtypes include kinship/anatomical terms; gā(h) and xāna compounds are treated as compounds in this section even though often described as derivation; verbal-origin members such as -xwar, -kar, -banān and tirik-; and kinship compounds with Past stem zā- ‘give birth’. Some first elements carry -r, an old oblique marker on relationship terms. āmu is borrowed; mamu is the usual Harsini term for paternal uncle. mīmzā is based on mīmī. Preserve these source details and do not infer a productive zā- suffix.
- Descriptive determinatives: head noun plus appositional noun or qualifying adjective; may or may not contain internal -a-; order varies. Final -a in zuwān gwij(i)ra is only “apparently” a suffix.
- Distinguish internal lexical -a-, open-NP compound marker =a (§3.1.5.2), demonstrative =a (§3.1.6.2), distributive repeated-word =a (§4.2), coordination =ö, and prepositional-origin bar. Do not treat them as one morpheme.

Updated artifacts:
- laki/research-drafts/Course2_Harsini_Reduplication_Compounding_Boundary_Audit_v1_0_2026-12-15.md
- laki/research-drafts/Course2_Harsini_WordFormation_Assessment_Blueprint_v1_0_2026-12-15.md
- laki/research-drafts/Course2_Harsini_WordFormation_ThreeProcess_Consistency_QA_v1_0_2026-12-15.md
- laki/curriculum-status.json

**Source:** Belelli (2021), §4.3.1 pp.220–222; §4.3.2 pp.222–225; §3.1.5.2 p.85; §3.1.6.2 p.87. An accessible full-text rendering of the published work was inspected; no new page-image check, corpus transcription retrieval, or WAV listening was done. No learner lesson, student quiz, answer key or lessons/index.json entry created. No changes to main, production data, merge or deployment. Publication remains HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 225. Compounding example inventory concordance — 2026-12-15

Compared the current Chapter 4 compounding boundary audit against the legacy page-specific correction note `Harsini_Compounding_Source_Verification_2026-12-09.md` and consolidated glossary `Harsini_Word_Formation_Glossary_Consolidated_v1_5_2026-12-09.md`. This was a cross-artifact completeness and editorial consistency check, not a fresh independent page-image or corpus-audio review.

The boundary audit now includes additional copulative examples: `taktanyā` ‘all alone’, `kamkwitī` ‘in part, partially’, `fitöfāmīl` ‘(whole) family, relatives’, and `qāčöqwil` ‘(whole) leg’. It adds dependent determinative examples: `hāɫužin`, `mamužin`, `kaf das`, `mič das`, `kwinā pit`, `ban kilik`, `sarčupī`, `sarā`, `sā māɫ`, and `sāhib ʕazā`, retaining source glosses and head/qualifier functions. It also adds exact-form controls for descriptive compounds: `kaɫašer` is the printed compound form with emphatic `ɫ` although the first member is `kala`; `māŋašöw` and `pīražin` are not to be mechanically segmented with a linker not marked by the source; `dasabirā` must not acquire an unsupported ‘sister’ gloss; `zuwān` means body-part ‘tongue’ in `zuwān gwij(i)ra`, whose final `-a` remains tentative.

The glossary v1.5 is retained as a pre-draft checklist only, not as an independent source or normative learner standard. The published Belelli work and page-specific source-verification record remain the evidence base. All evidence remains restricted to Harsini of Harsin.

Updated artifacts:
- `laki/research-drafts/Course2_Harsini_Reduplication_Compounding_Boundary_Audit_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_WordFormation_ThreeProcess_Consistency_QA_v1_0_2026-12-15.md`
- `laki/curriculum-status.json`

No learner lesson, student quiz, answer key or `lessons/index.json` entry created. No changes to `main`, production data, merge or deployment. No new corpus WAV or page-image verification in this pass; publication remains HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 226. Derivation inventory concordance against legacy glossary — 2026-12-15

Compared the derivation productivity/segmentation audit with the legacy consolidated glossary v1.5 and the earlier page-specific Chapter 4 source audit. This was a row-by-row example-coverage and editorial consistency pass, not a new independent printed-page image review.

The derivation audit now explicitly preserves additional examples and distinctions for future source-led adaptation:

- Concrete-noun `-a`: added `zardīna xā` ‘egg yolk’ alongside `sifīda xā`, `čil(l)a`, `čuwīna`, `nameyna`, and `xana`. Further `-a` after verbal-origin complex lexemes remains a separate later derivational layer.
- Turkic-origin `-gar/-čī`:  added `zargar` ‘goldsmith’ and `qāčāxčī` ‘smuggler’. The source describes profession/agent formation from nouns or verbal stems but does not assign individual productivity ratings.
- `-man`:  explicitly records the one direct example `döwla(t) → döwlaman` ‘richness → rich’. This is not to be conflated with `döwɫaman → döwɫamanī`, where derivational `-ī` attaches to an already complex base.
- Similarity/accessory and low-frequency formations: `ʕarusān`, `kilkawāna`, `milwānik`, `lifānī`, `āzīyatī`, `čaqāna`,  source analysis of `šabānaruz`,  and `šöwakī`.
- Prefix inventory examples: `hāmsā`, `hāmzāmā`, `hāmböwī`, `nāxwaš`, `nāřāhat`, limited `lāaqaɫ`, and `bīkār`, `bīčāra`, `bāxavar`,  `bāhuš`; alternative prefix/compound analyses remain open where the source leaves them open.
- Exact-form controls: preserve printed `tawānāy`; keep `-ī(n)` examples distinct from `-in`; preserve `pāča` ‘valley’ as a lexical gloss rather than a diminutive meaning; and retain `gāvān`,  `bāqavān` as secondary Fattah examples under almost-unproductive `-(a)vān`.

The glossary remains a pre-draft checklist, not an independent evidence authority or learner standard. No new morphemes or productivity rules are inferred. All examples remain Harsini-of-Harsin. No learner lesson, student quiz, answer key or `lessons/index.json` entry was created. Publication remains HOLD pending printed-page image and qualified Harsini review.

Updated artifacts:
- `laki/research-drafts/Course2_Harsini_Derivation_Productivity_MorphemeSegmentation_Audit_v1_0_2026-12-15.md`
- `laki/research-drafts/Course2_Harsini_WordFormation_ThreeProcess_Consistency_QA_v1_0_2026-12-15.md`
- `laki/curriculum-status.json`

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 227. Word-formation assessment alignment QA — 2026-12-15

Compared the legacy 18-question student copy and teacher answer bank with the newer 12-item/24-point teacher assessment blueprint and the current source-consistency QA. The teacher bank contained stale shorthand for Q11: it described the medial `-e-` in `düredür` as “Persian Ezafe or a variant of `-a-)”. This was refined to preserve the published source's alternatives precisely: Persian-like Ezafe `=e`, or an occasional variant of the reduplication linker `-a-`, possibly phonologically conditioned; §3.1.5.1 separately describes the cited `=e` occurrences as fixed/non-productive. No single analysis is imposed.

The teacher bank also labelled the 20-point Q1–Q12 subtotal as the total, despite the separate Q13–Q18 extension. It now explicitly records Q1–Q12 = 20 points, Q13–Q18 = 6 points, and the combined 18-question student-copy version = 26 points. The newer WF01–WF12 blueprint remains a distinct 12-item/24-point teacher design; the two assessment architectures must not be conflated.

Updated artifacts:
- `laki/research-drafts/Harsini_Word_Formation_Assessment_Bank_v1_0_2026-12-09.md` — Q11 refinement, clear subtotal/full-total labels, required project credit.
- `laki/research-drafts/Course2_Harsini_WordFormation_Assessment_Alignment_QA_v1_0_2026-12-15.md` — new cross-artifact QA.

The student copy was not changed. The 18-item form remains draft/internal-use only; the 12-item blueprint is not a validated test. No learner pilot, psychometric analysis, page-image review, corpus transcription check or WAV listening was performed. No learner lesson, published quiz, answer-key release or `lessons/index.json` entry created. Evidence remains Harsini of Harsin only. Publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 228. Harsini word-formation lesson and assessment alignment QA — 2026-12-15

Compared lesson draft V4.11 with the 18-item/26-point student assessment and its teacher answer bank. All 18 assessment targets have corresponding lesson coverage: compounding hierarchy and subtypes; representative dependent/copulative forms; internal linker and clitic distinctions; echoic reduplication; secondary-source status of `-(a)vān`; `hāmsā); Harsini-only scope; uncertainty in `daspā` and `düredür`; and the six supplementary derivation items.

A contradictory editorial note was found in the lesson's final printed-page verification note: it implied that `-a-` was separately marked for `māŋašöw` and `pīražin). The source and the main body of the lesson do not separately segment `-a-` in either form. The note was corrected to state that these printed forms and their base components are preserved without inferred internal-linker segmentation. The general existence of `-a-` in some descriptive compounds is not proof of segmentation in every example.

Updated:
- `laki/research-drafts/Harsini_Word_Formation_Lesson_Draft_v4_11_2026-12-09.md` — corrected the contradictory note.
- `laki/research-drafts/Harsini_Word_Formation_Assessment_Student_Copy_v1_0_2026-12-09.md` — added the required Avasin project credit.
- `laki/research-drafts/Course2_Harsini_WordFormation_Lesson_Assessment_Alignment_QA_v1_0_2026-12-15.md` — new 18-item coverage matrix and release-gate review.

All three changed files were read back. The lesson's source examples and uncertainty labels were otherwise retained. No canonical lesson ID or course sequence assigned; no `lessons/index.json` or production data changed. No new page-image review, corpus transcription verification, WAV listening, qualified speaker review or learner pilot performed. The assessment remains internal draft; the 12-item/24-point blueprint is a separate instrument. Harsini of Harsin only. Publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 229. Harsini derivation inventory, lesson and glossary cross-audit — 2026-12-15

Compared the detailed derivation source audit with lesson V4.11, consolidated glossary V1.5 and the 12-item/24-point teacher blueprint. The inventories are substantially aligned. The audit preserves the distinctions between attested forms and productivity, direct Harsini examples and secondary Fattah citations, derivational suffixes and full compounds, printed forms and inferred segmentation, and lexical prefixes vs verbal inflectional prefixes.

One terminology caveat was made more explicit in the lesson: Belelli describes `ham-` as a Persian-like form of `hām-` but uses the word “suffix” in that sentence while the discussion is within the prefix section. The lesson now retains this inconsistency explicitly rather than silently correcting the author's wording. No other lesson content was changed.

Updated:
- `laki/research-drafts/Harsini_Word_Formation_Lesson_Draft_v4_11_2026-12-09.md` — clarified source terminology caveat for `ham-`.
- `laki/research-drafts/Course2_Harsini_Derivation_Inventory_Lesson_Glossary_CrossAudit_v1_0_2026-12-15.md` — new 18-row inventory crosswalk and cross-level boundary review.

The cross-audit records the source's limited evidence for `-dā(n)`, `-man`, `-sān`, `-wāna/-wānik), and `-ānī); the explicit “small number” statement for `-(y)atī); both noun and adjective-adverb functions of `-āna); the full category range of `-akī); tentative Persian origin of `-ān); and the secondary-source status of `gāvān` and `bāqavān). It also preserves the distinction between `-kar/-dar/-xwar/-gīrān/-banān` as source-listed suffixes and whole compounds containing them.

All changed artifacts were read back. No new source-page image, corpus transcript, WAV, independent speaker review or learner pilot was performed. No `lessons/index.json`, production data, canonical lesson ID or release state changed. Harsini of Harsin only. Publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 230. Harsini derivation extension assessment alignment QA — 2026-12-15

Completed a six-item crosswalk of the derivation extension Q13–Q18 against Belelli (2021) Chapter 4 §4.1, the V4.11 lesson, teacher answer bank and student copy. All six items have lesson-level coverage and the teacher key aligns with the student options: B, A, B, A, A, A. The extension adds 6 points to the 20-point Q1–Q12 subtotal, producing the stated 26-point 18-question form.

The crosswalk confirms that Q13 tests `-man` with `döwla(t) → döwlaman`; Q14 tests similarity `-sān`; Q15 tests place/region and seasonal `-(i)ssān`; Q16 preserves the one-example limit for `-dā(n)); Q17 checks the two limited `-wāna/-wānik` examples; Q18 checks the source's agent/action suffix grouping. It also records that the six items do not cover the full derivation inventory or all prefixes and do not test productive formation of unfamiliar words.

New artifact:
- `laki/research-drafts/Course2_Harsini_Derivation_Extension_Assessment_Alignment_QA_v1_0_2026-12-15.md`

Formatting repair:
- `laki/research-drafts/Course2_Harsini_Derivation_Inventory_Lesson_Glossary_CrossAudit_v1_0_2026-12-15.md` — repaired two malformed inline-code delimiters in the `-man` row and source-form boundary note.

All new/changed files were read back. No learner pilot, psychometric review, new PDF page-image check, corpus transcript check, audio review or independent speaker review was performed. No canonical lesson ID, `lessons/index.json`, production data or deployment state changed. Harsini of Harsin only. Publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 231. Derivation QA wording and archive reconciliation — 2026-12-15

Follow-up read-back caught two editorial issues in the new derivation inventory cross-audit: malformed inline-code delimiters around `döwla(t) → döwlaman` and its source-form boundary note, plus an inaccurate description of V4.11 as learner-facing. Both were corrected. The artifact now correctly identifies V4.11 as a Sorani teacher/research lesson draft, not learner-facing Laki prose. The underlying source analysis and assessment findings are unchanged.

The derivation inventory cross-audit and six-item assessment alignment QA remain registered in `laki/curriculum-status.json`; both have been read back. The archive sections §229–§230 record the substantive work. This correction addendum records the final wording/formatting verification.

No change to `lessons/index.json`, production data, canonical lesson IDs, or release state. PR #144 remains open, Draft, and unmerged at the latest check.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 232. Full Harsini word-formation cross-artifact consistency QA — 2026-12-15

Completed a full document-level pass across V4.11, glossary V1.5, the teacher assessment bank, student copy, and the latest Chapter 4 source-boundary/derivation audits. The three word-formation processes, compounding hierarchy, source-form inventory, uncertainty markers, and all 18 assessment targets are aligned at the draft-document level. Q1–Q12 total 20 points; Q13–Q18 add 6; the 18-item form totals 26 points. The extension key remains B, A, B, A, A, A. This is separate from the 12-item/24-point teacher blueprint.

Two editorial corrections were made:
- In V4.11, subgroup 8 on outer derivational -ī in dasgīrānī and nāmzadī was mistakenly formatted as a level-two heading inside §4.2.1. It is now a paragraph-level subgroup label, preserving the eight-subgroup structure and the following §4.2.2 heading. No linguistic content changed.
- The required Avasin project credit was appended to glossary V1.5; the lesson and both assessment artifacts already contained it.

Historical reconciliation: Archive §73 had earlier stated that pīražin's analysis includes internal -a-. That statement is superseded by the later p.225 source correction recorded in §228 and by the current lesson/glossary/cross-audit: retain printed pīražin, but do not separately segment -a- because the source does not do so for this example. The historical note is not erased; this addendum records its superseded status.

New artifact:
- laki/research-drafts/Course2_Harsini_WordFormation_Full_CrossArtifact_Consistency_QA_v1_0_2026-12-15.md

Changed artifacts:
- laki/research-drafts/Harsini_Word_Formation_Lesson_Draft_v4_11_2026-12-09.md — heading hierarchy corrected; read-back SHA 2096fed51d402917fef47c9b0c174893c3a4048d.
- laki/research-drafts/Harsini_Word_Formation_Glossary_Consolidated_v1_5_2026-12-09.md — required credit added; read-back SHA ba06eac1e9fce99aaa95ffd74f54e13c05465025.
- laki/curriculum-status.json — QA registered; valid JSON and read-back SHA f198898cb33c15ea577bdd848e6cdad4000600cc.
- New QA artifact read-back SHA cfa9c0d20f20b2b8d1a76f5b79a51214e126b3d8.

The student copy and teacher bank were read and checked for item coverage, extension options/key and scoring; neither required a content change. The existing page-image verification record for printed pp.213–225 is relied on; no new page-image review, corpus transcript retrieval, WAV listening, expert/speaker review, learner pilot or psychometric analysis was performed. V4.11 remains Sorani teacher/research prose, not learner-facing Laki. All evidence remains Harsini-of-Harsin only. No canonical lesson ID, lessons/index.json entry, production data, deployment or main change. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 233. Word-formation source citation span and provenance QA — 2026-12-15

A citation-span mismatch was found between the V4.11 lesson's detailed source list and the full cross-artifact QA. The lesson identifies the open-compound marker section §3.1.5.2 on p.85 and the demonstrative-particle section §3.1.6.2 on pp.87–88. The QA had compressed the combined Chapter 3 cross-reference to pp.85–87. Corrected the QA and curriculum manifest to pp.85–88. This is a page-range correction only; the two homonymous `=a` forms remain functionally distinct.

Provenance clarification: the teacher bank cites Fattah (2000) examples as reported by Belelli (2021:216). This is secondary attribution, not evidence that Fattah was independently consulted in this QA. The V4.11 lesson's primary bibliography correctly lists the directly consulted Belelli volume; the Fattah examples remain explicitly labelled secondary.

Updated:
- `laki/research-drafts/Course2_Harsini_WordFormation_Full_CrossArtifact_Consistency_QA_v1_0_2026-12-15.md` — citation span corrected and provenance note added; read-back SHA e4d252d2ae2865c20a396ddb3d55bb5998689a8d.
- `laki/curriculum-status.json` — source span and editorial follow-up registered; final read-back SHA 5bdbfd38fe25551165ca7771d651d1eaf6fea1cf.

No lesson examples, quiz questions, answer keys, scores, canonical lesson IDs or learner content changed. No new PDF page-image, corpus transcript, WAV, expert/speaker review or learner pilot was performed. `lessons/index.json`, production data and `main` remain untouched. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 234. Derivation morpheme-entry concordance QA — 2026-12-15

Compared the V4.11 lesson, consolidated glossary V1.5, derivation inventory cross-audit, productivity/morpheme-segmentation audit and Q13–Q18 assessment alignment. One concrete coverage mismatch was found: the lesson and source audit distinguish three functions of derivational -ī, while the glossary's short entry recorded nominal formation only.

Corrected glossary V1.5's -ī row to index:
- abstract/concrete nouns from nouns and adjectives;
- activity nouns after occupational nouns;
- relational/ethnic adjectives.

The strong productivity statement is explicitly restricted to relational-adjective use; it is not generalized to every function of -ī. The updated row indexes the lesson examples dözī, ʕarusī, xwašī, dirīžī, xubī, kwilfatī, döwɫamanī, harsīnī and mašey. Parenthetical source forms xu(b) and maša(d) remain preserved; tawānāy is separately flagged as a printed form not to normalize or resegment as assumed -āy.

No new morpheme, allomorph, productivity claim or lexical item was introduced. Other high-risk distinctions remain intact: -ī vs -ī(n)/-īn vs -in; word-final -a vs internal -a- vs clitic =a; derivational suffixes vs complete compound lexemes; lexical prefixes vs verbal inflectional prefixes; primary Belelli examples vs secondary Fattah citations.

New artifact:
- laki/research-drafts/Course2_Harsini_Derivation_Morpheme_Entry_Concordance_QA_v1_0_2026-12-15.md — read-back SHA b1237c08b3ea1293d394d55021c728e5d705d9a5.

Updated:
- laki/research-drafts/Harsini_Word_Formation_Glossary_Consolidated_v1_5_2026-12-09.md — -ī row expanded; exact parenthetical xu(b) restored and verified; final read-back SHA 56da3bbf7ea26844e9508b933cfcc244eaa9afb8.
- laki/curriculum-status.json — QA registered; valid JSON; final read-back SHA de6bb82695aaf3f030b263c00bbb8d753f6423ad.

No new printed-page image, corpus transcript, WAV, qualified Harsini review or learner pilot was performed. The glossary remains a pre-draft index, not an independent evidence authority. V4.11 remains Sorani teacher/research prose. Evidence is Harsini-of-Harsin only. No canonical lesson ID, lessons/index.json entry, production data, deployment or main change. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 235. Material-adjective suffix concordance QA — 2026-12-15

Compared V4.11, glossary V1.5, the derivation productivity/morpheme-segmentation audit and the inventory cross-audit. Found that the lesson/source audit preserved five material/colour adjective examples, but the glossary indexed only two. Expanded the glossary row to include all five printed forms: `zař → zařī`, `taɫā → taɫāʔī`, `nama(d) → nameyn`, `ču → čuwī(n)`, `saŋ → sangīn`.

Clarified that `-ī(n) / -īn` is an index shorthand for the source forms, not a proven unified allomorphy rule. The V4.11 lesson row was also revised so the examples do not imply free/general /n/ alternation. The separate `-in` forms `bānin`, `čirkin` remain distinct. The later concrete-noun `-a` in `čuwīna`, `nameyna` is treated as a separate operation.

No new morpheme, allomorph, productivity claim, lexical item or paradigm was introduced. No new printed-page image, corpus transcript, WAV, expert/speaker review or learner pilot was performed. Harsini-of-Harsin only; V4.11 remains Sorani teacher/research prose; publication HOLD.

New artifact:
- `laki/research-drafts/Course2_Harsini_MaterialAdjectiveSuffix_ī_n_in_Concordance_QA_v1_0_2026-12-15.md` — read-back SHA `5256836d021c7aff9949bc1ab370cf411fd47f77`.

Updated:
- `laki/research-drafts/Harsini_Word_Formation_Glossary_Consolidated_v1_5_2026-12-09.md` — read-back SHA `a671aab4ed0d2a7d839b70cc6830d64b6da04613`.
- `laki/research-drafts/Harsini_Word_Formation_Lesson_Draft_v4_11_2026-12-09.md` — read-back SHA `99396a4c03bddd909a6e766d420831ae7fdeeab4`.
- `laki/curriculum-status.json` — valid JSON; read-back SHA `6961a2b7b421030ba6f3b7097db8957d7bdf7113`.

No canonical lesson ID, `lessons/index.json` entry, production-data change, deployment or `main` change. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 236. Diminutive/affectionate suffixes and lexicalization concordance QA — 2026-12-15

Document-level comparison of V4.11, glossary V1.5, the derivation productivity/morpheme-segmentation audit and the derivation inventory cross-audit returned PASS. The lesson and glossary agree on the source-listed inventory: -aɫa, -üla, -ik/-ka, -ak, -ča, -čik/-čka, -jik; and the same six directly illustrated forms: büčik → büčkaɫa, mama(d) → mamüla, sar → sarik/sarka, pā → pāčik/pāčka, pā → pāča, qālī → qālīča.

Both artifacts preserve nine source-listed concrete/lexicalized forms without unsupported segmentation: činjik, malüčik, tütik, mārmülik, xirtīnik, tatik, qomqomak, žīržīrnak, mamak. The source warns that many apparent bases are not independently used and diminutive force may be weak or bleached. The special form pāča remains glossed ‘valley’, not ‘small foot’; pāčik/pāčka remain the small-animal-foot forms.

No content edit was necessary. No individual productivity rating was invented, and no blanket claim that all endings are productive was added. This QA is limited to Harsini of Harsin and does not establish a universal Laki diminutive system.

New artifact:
- laki/research-drafts/Course2_Harsini_Diminutive_Affectionate_Suffixes_Lexicalization_Concordance_QA_v1_0_2026-12-15.md — read-back SHA c8cacee16da702e07b37822e7d9626aa9fcc0266.

Updated:
- laki/curriculum-status.json — valid JSON; QA registered; read-back SHA 52dca12ef03606b6b51ab887d909b2fdf9081def.

No new PDF page-image inspection, corpus transcript, WAV, expert/speaker review, learner pilot or psychometric validation was performed. V4.11 remains Sorani teacher/research prose. No canonical lesson ID, lessons/index.json entry, production-data change, deployment or main change. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 237. Low-frequency suffix productivity/evidence concordance QA — 2026-12-15

A wording risk was identified in the V4.11 lesson's `-gar/-čī` row and subsection layout. The row could be read as assigning the source's broad comment about many low-productivity/occasional morphological transfers specifically to the two Turkish-origin suffixes. The source and prior cross-audit do not assign an individual productivity rating to either `-gar` or `-čī`.

Corrected the lesson:
- `-gar/-čī` remain Turkish-origin occupational/agent suffixes; source function and examples are retained, but no individual productivity rating is assigned.
- The broad source comment about many suffixes in the section remains a general statement and is not mechanically attached to these two.
- The subsection heading was narrowed to “borrowed suffixes and productivity limits.”
- `-(a)vān` remains “almost unproductive,” with `gāvān` and `bāqavān` identified as secondary Fattah (2000:814) citations.
- `-ā` remains an occasional borrowed suffix, unproductive in Harsini, with `dānā`; no Arabic etymology is asserted for it.
- `-īya` and `-an` remain Arabic-origin occasional borrowings, unproductive in Harsini, with different word classes: noun `höseynīya` and adverb `asɫan`.

No new suffix, etymology, productivity rating, example or paradigm was introduced. The glossary and existing cross-audits required no change.

New artifact:
- `laki/research-drafts/Course2_Harsini_LowFrequencySuffixes_ProductivityEvidence_Concordance_QA_v1_0_2026-12-15.md` — read-back SHA `b0aad4c008c149d3b939c7878bf66b6d11f2f765`.

Updated:
- `laki/research-drafts/Harsini_Word_Formation_Lesson_Draft_v4_11_2026-12-09.md` — read-back SHA `8475ca4116972ea15bb03b0f7994ec10ac36d5cd`.
- `laki/curriculum-status.json` — valid JSON; QA registered; read-back SHA `d7515c0eba22f0f6a7324145ef05781387d55dc3`.

No new PDF page-image inspection, corpus transcript, WAV, expert/speaker review, learner pilot or psychometric validation was performed. Harsini-of-Harsin only; V4.11 remains Sorani teacher/research prose. No canonical lesson ID, `lessons/index.json` entry, production-data change, deployment or `main` change. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 238. Place/container/possession/similarity/accessory suffix concordance QA — 2026-12-15

Document-level comparison of V4.11, glossary V1.5, the derivation productivity/morpheme-segmentation audit and the derivation inventory cross-audit returned PASS. No content edit was needed.

The concordance preserves:
- `-(i)ssān`: related to the verbal base ‘place, set’; place/region nouns and season names. Preserve `bīmārissān`, `lakissān`, `lořissān`, `zim(is)sān`, `tāw(is)sān` exactly; do not infer extra internal segmentation.
- `-dā(n)`: source-described container/receptacle noun formation, but only one direct example `āyl → āyldā(n)`; do not infer a productive paradigm.
- `-man`: one direct adjective example `döwla(t) → döwlaman`; keep separate from `döwɫaman → döwɫamanī`, where `-ī` attaches to the complex base.
- `-sān`: similarity formation, one direct example `ʕarus → ʕarusān` (‘bride-like’); no broad productivity claim.
- `-wāna/-wānik`: limited accessory/jewellery nouns related to ‘bind, tie’: `kilik → kilkawāna`, `mil → milwānik`; no free productivity inference.

New artifact:
- `laki/research-drafts/Course2_Harsini_PlaceContainerPossessionSimilarityAccessory_Suffixes_Concordance_QA_v1_0_2026-12-15.md` — read-back SHA `a87ff6cf4aa64b285fd1d7d0ee1cf6d0cf3babaa`.

Updated:
- `laki/curriculum-status.json` — valid JSON; QA registered; read-back SHA `464673430fae7081ee2b2dffc87dee8868ae0c51`.

No new PDF page-image inspection, corpus transcription, WAV, expert/speaker review, learner pilot or psychometric validation was performed. Harsini-of-Harsin only; V4.11 remains Sorani teacher/research prose. No canonical lesson ID, `lessons/index.json` entry, production-data change, deployment or `main` change. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 239. Agent/action suffix and compound-boundary concordance QA — 2026-12-15

Document-level comparison of V4.11, glossary V1.5, the derivation productivity/morpheme-segmentation audit and the derivation inventory cross-audit returned PASS. The source-listed forms `-ar`, `-ān`, `-kar`, `-dar`, `-xwar`, `-gīrān` and `-banān` remain derivational suffixes in Belelli (2021) §4.1, pp.216–217. Their occurrence inside complete compounds in §4.3.2, pp.223–224 is a distinct analytical level, not a contradiction.

The QA preserves semantic differences: `-kar`, `-dar` and `-xwar` are agent forms (‘doer’, ‘giver’, ‘eater’); `-gīrān` and `-banān` are action nouns (‘taking’; ‘application/blockage’). It separately records `fātakar`, `šīrxwar`, `xanabanān`, `qwitqwitkara`, `(māɫ)hāɫunīšāndara` and `dasgīrānī`, preserving the later concrete-noun `-a` or outer derivational `-ī` where applicable. No unsupported paradigm, productivity rating, etymology or segmentation was added. No lesson or glossary edit was needed.

New artifact:
- `laki/research-drafts/Course2_Harsini_AgentActionSuffix_CompoundBoundary_Concordance_QA_v1_0_2026-12-15.md` — created and read-back checked.

Updated:
- `laki/curriculum-status.json` — QA registered; JSON parsed successfully.

Evidence remains Harsini of Harsin only. Existing notes record earlier printed-page image verification; no new page-image inspection, corpus transcription, WAV listening, expert/speaker review, learner pilot or psychometric validation was performed. V4.11 remains Sorani teacher/research prose, not learner-facing Laki text. No canonical lesson ID, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 240. Derivation-chain and morphological-boundary final QA — 2026-12-15

Final document-level comparison of V4.11, glossary V1.5, the derivation productivity/morpheme-segmentation audit, the derivation inventory cross-audit, §239 agent/action suffix QA and the existing reduplication/compounding audits returned PASS. The reviewed materials consistently distinguish affixal derivation, compounding, reduplication, inflection, lexicalized forms and category/function transpositions.

The source introduction notes category transpositions (adjectives used as nouns, nouns as adjectives, nouns/adjectives adverbialized), but the reviewed Chapter 4 organizes word formation through derivation, reduplication and compounding. No separately systematized productive zero-derivation/conversion paradigm is established. Decision: retain supported category flexibility as an observation; do not add a fourth conversion unit, invent zero morphemes or assign lesson IDs.

Layered examples remain distinct: `čuwīn → čuwīna` and `nameyn → nameyna` (material adjective plus concrete-noun `-a`); `xan- → xana` (action noun); `qwitqwitkara` and `(māɫ)hāɫunīšāndara` (compound plus later `-a`); `dasgīrānī` (action-noun `-gīrān` plus outer `-ī`); `döwla(t) → döwlaman` vs `döwɫaman → döwɫamanī`; and `šīrxwar`, where a source-listed derivational suffix occurs inside a complete dependent compound. Lexical prefixes remain distinct from verbal inflectional prefixes.

New artifact:
- `laki/research-drafts/Course2_Harsini_DerivationChain_MorphologicalBoundary_Final_QA_v1_0_2026-12-15.md` — created; read-back verification pending.

Updated:
- `laki/curriculum-status.json` — QA registered; JSON parsed successfully.

No lesson or glossary edit was required. Evidence remains Harsini of Harsin only. No new source-page image inspection, corpus transcription retrieval, WAV listening, independent speaker/expert review, learner pilot or psychometric validation was performed in this pass. V4.11 remains Sorani teacher/research prose, not learner-facing Laki text. No canonical lesson ID, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 241. Word-formation repository and manifest integrity QA — 2026-12-15

Recursive active-branch tree check returned 554 entries (`truncated=false`). Parsed `laki/curriculum-status.json` and matched all 12 relevant Course 2 word-formation/derivation/reduplication/compounding manifest artifact references to repository paths: 12/12 present, zero missing or blank references. Six core paths were also confirmed present: V4.11 lesson draft, glossary V1.5, teacher assessment bank, student assessment copy, 12-item assessment blueprint and `lessons/index.json`.

New artifact: `laki/research-drafts/Course2_Harsini_WordFormation_RepositoryManifest_Integrity_QA_v1_0_2026-12-15.md` — created. Manifest entry registered in `laki/curriculum-status.json`.

Scope limitation: this is path/manifest integrity, not a fresh line-by-line linguistic re-review or a certification of every example, gloss, source locator, answer key or scoring item. V4.11 remains Sorani teacher/research prose, not learner-facing Laki text. Harsini of Harsin only. No learner lesson registration, `lessons/index.json` change, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 242. Word-formation assessment coverage and score alignment QA — 2026-12-15

Compared the teacher bank/key, 18-item student copy and separate 12-item/24-point WF01–WF12 teacher blueprint. Q1–Q12 student prompts align with the corresponding bank prompts and short-answer rubrics. Q13–Q18 prompts align with the teacher key sequence B, A, B, A, A, A. Score arithmetic is consistent: Q1–Q8 = 8; Q9–Q12 = 12; Q13–Q18 = 6; Q1–Q18 = 26 points.

Critical distinction: the separate WF01–WF12 blueprint is a 12-item, 24-point teacher planning instrument, not the same assessment form and not additive to the 26-point student copy.

Coverage gap identified: the 18-item copy does not fully cover blueprint outcomes WF02 (`-ī` functions), WF03 (`-ī/-ī(n)/-in` contrast), WF04 (diminutive/affectionate and lexicalization), WF05 (full borrowed/low-productivity suffix coverage), WF06 (prefix meanings and competing analyses), WF07–WF08 (breadth of reduplication and `düredür` uncertainty), and WF11 (all `-a-`, `=a`, `=ö`, final `-a` distinctions). Q1/Q2 overlap and Q6's distractors may make it relatively easy; these concerns are noted in the existing bank and require pilot evidence. The 18-item form should remain explicitly scoped to its actual sampled outcomes unless revised.

New artifact: `laki/research-drafts/Course2_Harsini_WordFormation_Assessment_Coverage_Score_Alignment_QA_v1_0_2026-12-15.md` — created. Registered in `laki/curriculum-status.json`.

No new printed-page image inspection, corpus transcription/WAV review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis was performed. Harsini of Harsin only; V4.11 remains Sorani teacher/research prose. No learner publication, canonical lesson ID, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 243. Harsini glossary and assessment lexical concordance QA — 2026-12-15

Compared glossary V1.5, lesson V4.11, teacher assessment bank and student copy for Q13–Q18. All six tested derivational outcomes align in form, example and intended classification: `-man` (`döwla(t) → döwlaman`), `-sān` (`ʕarus → ʕarusān`), `-(i)ssān` (five place/season forms), `-dā(n)` (`āyl → āyldā(n)`), `-wāna/-wānik` (ring/necklace examples), and agent `-kar/-dar/-xwar` versus action-noun `-gīrān/-banān`.

Found and repaired one formatting defect in the glossary's five-column morphology table: the `-wāna/-wānik` row had only four cells, shifting examples and notes. The repaired row now explicitly separates type, function, examples and scope note. No linguistic content or source forms were changed.

New QA: `laki/research-drafts/Course2_Harsini_Glossary_Assessment_LexicalConcordance_QA_v1_0_2026-12-15.md`; registered in `laki/curriculum-status.json`. Glossary V1.5 was updated in the active feature branch.

Scope remains focused: this is not a full lexical audit of every glossary entry and does not close the WF01–WF12 assessment coverage gap. No new printed-page image, corpus transcription/WAV, independent Harsini speaker/teacher review, learner pilot or psychometric analysis was performed. Harsini of Harsin only; V4.11 remains Sorani teacher/research prose. No learner publication, canonical lesson ID, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 244. Glossary and lesson table-structure concordance QA — 2026-12-15

Compared the derivational inventory in glossary V1.5 with lesson V4.11, matched 17 corresponding suffix inventory entries, and checked all Markdown table rows in both files for consistent cell counts.

Repairs made: (1) glossary V1.5 §2.1 additional-example table is four columns; the `māŋašöw` and `kwiř pādišā` rows had an extra fifth cell, so their evidence notes were joined to the fourth type/note cell; (2) lesson V4.11 suffix table is three columns; the diminutive/affectionate suffix row and `-āna` row each had an extra fourth cell, so their cautionary notes were joined to the examples cell. Earlier glossary `-wāna/-wānik` row repair remains in place. No linguistic content was changed.

All five glossary tables now have consistent row widths (5, 5, 5, 5 and 4 columns respectively); both lesson tables have consistent row widths (3 columns each). The 17-entry derivational crosswalk showed core example and category alignment.

Intentional distinctions retained: the lesson includes `tawānā → tawānāy` under `-ī`, while the glossary keeps `tawānāy` in a cautionary note rather than treating it as transparent productive segmentation; the glossary indexes additional `-a` outputs treated in separate later lesson subsections. `-ī`, `-ī(n)/-īn`, `-in`, `-a`, `-a-`, `=a`, `=ö` and the distinct `-man` / `-ī` examples remain differentiated.

New QA artifact: `laki/research-drafts/Course2_Harsini_Glossary_Lesson_TableStructure_Concordance_QA_v1_0_2026-12-15.md`; registered in `laki/curriculum-status.json`.

Scope limitation: not a fresh line-by-line audit of all 66 lexical rows, all compounding/reduplication analyses or printed source pages. No new corpus transcription/WAV review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only; V4.11 remains Sorani teacher/research prose. WF01–WF12 assessment coverage gap remains open. No learner publication, canonical lesson ID, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 245. Glossary 66-lexeme source-boundary cross-audit — 2026-12-15

Reviewed all 66 data rows in §2 of glossary V1.5 against the existing Chapter 4 source audit, derivation productivity/segmentation audit and reduplication/compounding boundary audit. Coverage accounting: 15 derivational suffix examples, 9 prefix-derived forms, 10 lexical reduplication/sound-symbolic forms, 5 distributive repeated-word constructions, 5 copulative compounds and 22 determinative compounds. The separate 27-row §2.1 additional-example table is outside this count.

Found and corrected a cross-audit wording inconsistency: boundary audit §4.1 had listed `māŋašöw` and `pīražin` as confirmed internal `-a-` examples, while its §3.3/§3.4 and the glossary correctly state that Belelli does not separately segment `-a-` in either. §4.1 now describes the linker generally and explicitly excludes those two forms as confirmed segmentations. No glossary lexical row or printed form was changed.

High-risk distinctions rechecked include `tawānāy`, `mašey`, `-ī(n)/-īn` vs `-in`, `bīvažin`, `düredür`, uncertain `kišmiš (?)`, `qwitöqāt`/`=ö`, distributive repeated-word forms, `daspā (?)`, `kaɫašer`, `dasabirā`, `zuwān gwij(i)ra`, kinship compounds with Past-stem `zā-`, and layered forms `qwitqwitkara`, `(māɫ)hāɫunīšāndara`, `dasgīrānī`, `nāmzadī`.

New QA artifact: `laki/research-drafts/Course2_Harsini_Glossary_66Lexeme_SourceBoundary_CrossAudit_QA_v1_0_2026-12-15.md`; registered in `laki/curriculum-status.json`.

Limitations: the separate 27-row §2.1 table is not included; no new printed-page image inspection (PDF retrieval endpoint inaccessible), corpus transcript/WAV review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis was performed. Harsini of Harsin only. Glossary remains a pre-draft index/checklist; V4.11 remains Sorani teacher/research prose. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 246. Glossary additional 27 examples source-boundary QA — 2026-12-15

Reviewed all 27 rows in glossary V1.5 §2.1 against the existing Chapter 4 source audit, reduplication/compounding boundary audit and page-specific source-verification notes already recorded in the glossary. Accounting: 8 kinship/`zā`-adjacent forms; 8 verbal-origin compounds and layered forms; 11 descriptive/determinative and owner-headed compounds.

Key boundaries retained: kinship `zā-` is the Past stem ‘give birth’, not a productive suffix; `mīmzā` retains `mīmī` as its base; `āmu` is borrowed; `-r` is not automatically segmented as a productive morpheme; `nöwzā(d)` remains internally unsegmented. `fātakar` and `xanabanān` retain source glosses and whole-compound status; `qwitqwitkara`, `(māɫ)hāɫunīšāndara`, `dasgīrānī` and `nāmzadī` retain layered analyses. `māŋašöw` has no separately segmented `-a-`; `řīčarmī` remains a proposed segmentation; `sarā` preserves the printed form and source's `sar + āw/āv` note.

One conservative clarification was made in glossary V1.5: `nöwzā(d)` is no longer treated as evidence for the `zā-` morpheme or a productive kinship pattern because its internal segmentation is unspecified. No printed form, gloss or source citation was changed.

New QA artifact: `laki/research-drafts/Course2_Harsini_Glossary_Additional27Examples_SourceBoundary_QA_v1_0_2026-12-15.md`; registered in `laki/curriculum-status.json`.

Limitations: document-level cross-audit against existing source notes, not a fresh page-image or corpus verification. No new PDF image inspection, corpus transcription/WAV review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. Glossary remains a pre-draft index/checklist; V4.11 remains Sorani teacher/research prose. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 247. Glossary morphology and structure 39-entry concordance QA — 2026-12-15

Reviewed all 39 entries in glossary V1.5 §1: 35 morphology-table entries and 4 copulative-compound entries. Both tables have consistent five-column widths. Compared the entries with existing derivation productivity/segmentation, morpheme-entry concordance, derivation-chain, word-formation consistency, reduplication/compounding audits, V4.11 and page-specific source-verification notes.

Findings: the three functions of `-ī` and its restricted productivity claim remain correct; `-ī(n)/-īn` stays separate from `-in`; `-a`, `-a-` and `=a` remain distinct. The prefix `ham-` source terminology inconsistency is retained; `bī-/bā-` keep both source-allowed analyses. Agent/action suffixes remain distinguishable from whole compound lexemes; `gā(h)` and `xāna` retain their source's mixed analyses; `zā-` remains a Past stem, and `tirik-` a Present stem. `=ö` remains a coordination clitic in copulative compounds.

No further content edit to §1 was required. New QA artifact: `laki/research-drafts/Course2_Harsini_Glossary_MorphemeStructure_39Entry_Concordance_QA_v1_0_2026-12-15.md`; registered in `laki/curriculum-status.json`.

Limitations: document-level cross-audit against existing source audits and recorded page-verification notes, not new source-page or corpus verification. No new PDF image inspection, corpus transcription/WAV review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. Glossary remains a pre-draft index/checklist; V4.11 remains Sorani teacher/research prose. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 248. Glossary table-structure and row-count correction QA — 2026-12-15

Structural recheck of glossary V1.5 §§1, 2 and 2.1 found two missing Markdown header/separator pairs: the six-row §1 copulative-compound index and the 68-row §2 core lexical table beginning `dözī`. Both received five-column headers and separators. No lexical forms, glosses, proposed segmentations, source citations or productivity claims were changed.

Corrected inventories: §1 morphology table 35 rows + copulative-compound table 6 rows = 41 index entries (the previous §247 QA mistakenly reported 39 because it treated the first two compound rows as header/separator). §2 contains a separate 15-row diminutive table and a 68-row core lexical table. §2.1 contains a separate 27-row additional-example table.

The previous §245 66-row count omitted `bānin` and `čirkin` from the `-in` derivational suffix category. Correct category counts for the 68-row core table: 17 derivational suffix examples, 9 prefix-derived forms, 10 lexical reduplication/sound-symbolic forms, 5 distributive repeated-word constructions, 5 copulative compounds, and 22 determinative compounds. Total 68. `daspā` is included among the five copulative/coordinate compounds; `sarčupī` is included among the 22 determinative compounds.

Updated the earlier §245 core-table QA wording and §247 index-concordance QA counts. New QA artifact: `laki/research-drafts/Course2_Harsini_Glossary_TableStructure_And_RowCount_Correction_QA_v1_0_2026-12-15.md`; manifest updated.

Limitations: structural and accounting audit only, not a fresh linguistic source-page review. No new PDF image inspection, corpus transcription/WAV review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. Glossary remains a pre-draft index/checklist; V4.11 remains Sorani teacher/research prose. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 249. Glossary archive-ledger count reconciliation QA — 2026-12-15

Compared current glossary V1.5, §245 core-table QA, §247 §1 concordance QA, §248 structural correction record and the curriculum manifest. Current counts are: §1 = 35 morphology entries + 6 copulative-compound entries = 41; §2 = 15 diminutive rows plus a separate 68-row core lexical table; §2.1 = 27 additional-example rows. The 68-row core categories are 17 derivational suffix examples, 9 prefix-derived forms, 10 lexical reduplication/sound-symbolic forms, 5 distributive repeated-word constructions, 5 copulative compounds and 22 determinative compounds.

The current §245 QA body/title and manifest correctly report 68, while the historical filename retains “66Lexeme”. The current §247 QA body/title and manifest correctly report 41, while the historical filename/key retain “39Entry”. The archive's original §§245 and 247 narrative entries preserve the first-pass counts 66 and 39. §248's statement that prior wording had been updated applied to the QA artifacts and manifest, not to those historical archive paragraphs. This §249 addendum makes that distinction explicit; the historical entries are retained as audit history rather than silently rewritten.

New QA artifact: `laki/research-drafts/Course2_Harsini_Glossary_ArchiveLedger_Count_Reconciliation_QA_v1_0_2026-12-15.md`; registered in `laki/curriculum-status.json`.

No lexical forms, glosses, segmentations, source citations, productivity claims or lesson content changed. No new printed-page image inspection, corpus transcription/WAV review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only; glossary remains a pre-draft index/checklist; V4.11 remains Sorani teacher/research prose; WF01–WF12 assessment coverage gap remains open. No learner publication, canonical lesson ID, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 250. Glossary and V4.11 lesson lexical-presence crosswalk — 2026-12-15

Ran an exact-form string-presence check across the glossary V1.5 §2 separate 15-row diminutive/epithet table and 68-row core lexical table against V4.11. Four diminutive forms are not explicitly printed as exact strings in the lesson body: `sarik`, `sarka`, `pāčik`, and `pāčka`. The lesson discusses the suffix group and includes the bases `sar` and `pā), but not those four derived surface forms. This is recorded as a documentation gap, not a confirmed linguistic omission; string presence alone does not establish semantic or pedagogical equivalence.

The source distinctions remain: `pāča` means ‘valley’, not ‘little foot’; `sarik/sarka` retain the source's gloss/classifier note; no forms were added, normalized or resegmented. A source-page check should precede any editorial addition.

New QA artifact: `laki/research-drafts/Course2_Harsini_Glossary_Lesson_LexicalPresence_Crosswalk_QA_v1_0_2026-12-15.md`; registered in `laki/curriculum-status.json`.

No new printed-page image inspection, corpus transcription/WAV review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. Glossary remains a pre-draft index/checklist; V4.11 remains Sorani teacher/research prose. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 251. Correction to §250: source-verified lexical presence in V4.11 — 2026-12-15

A recheck of the full V4.11 diminutive-inventory row and Belelli (2021), Chapter 4 §4.1, printed p.215, found that §250's negative result was an extraction/matching error. All four forms are explicitly present in the V4.11 row: `sar → sarik/sarka` and `pā → pāčik/pāčka). Belelli (2021:215) glosses `sarik/sarka` as ‘small (animal) head’ and notes their classifier use for small vegetables; `pāčik/pāčka` mean ‘small (animal) foot’; `pāča` is separately glossed ‘valley’. Thus there is no lexical-presence gap for these four forms. The §250 claim of absence is withdrawn.

The corrected QA artifact is `laki/research-drafts/Course2_Harsini_Glossary_Lesson_LexicalPresence_Crosswalk_QA_v1_0_2026-12-15.md`, updated in place, and the manifest status/findings are corrected. No glossary or lesson content change was necessary. The source PDF is openly available at https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.

The initial §250 archive entry is retained as audit history; this §251 addendum is the controlling correction. The previous finding was a text-extraction/matching mistake, not a linguistic discrepancy.

Limitations: document/source-text check only; no new corpus WAV/transcription review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. V4.11 remains Sorani teacher/research prose, not learner-facing Laki lesson text; glossary remains a pre-draft index/checklist. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 252. Diminutive, hypocoristic and lexicalized-form source/lesson concordance — 2026-12-15

Audited Belelli (2021), Chapter 4 §4.1, printed pp.215–216, against the V4.11 lesson and glossary V1.5. The p.215 inventory lists `-aɫa`, `-üla`, `-ik/-ka`, `-ak`, `-ča`, `-čik/-čka`, `-jik`; source examples are `büčik → büčkaɫa`, `mama(d) → mamüla`, `sar → sarik/sarka`, `pā → pāčik/pāčka`, `pā → pāča` (‘valley’), and `qālī → qālīča`. The source also lists nine concrete lexicalized forms (`činjik`, `malüčik`, `tütik`, `mārmülik`, `xirtīnik`, `tatik`, `qomqomak`, `žīržīrnak`, `mamak`) and cautions that many bases may not occur independently and the resulting forms may have little diminutive connotation.

V4.11 and glossary V1.5 preserve the seven suffix groups, all six explicit source examples and all nine lexicalized forms. No missing form or bounded source/lesson mismatch was identified. The p.216 warning that many *other* derivational suffixes are scarcely productive or occasional borrowings is kept distinct from the p.215 diminutive/hypocoristic inventory; do not generalize it to every suffix in that inventory. No lesson or glossary changes were warranted.

New QA artifact: `laki/research-drafts/Course2_Harsini_Diminutive_Hypocoristic_Lexicalization_SourceLesson_Concordance_QA_v1_0_2026-12-15.md`; registered in `laki/curriculum-status.json`.

Limitations: accessible full-text rendering used; no fresh PDF page-image inspection, corpus WAV/transcription review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 253. Additional derivational suffixes on Belelli p.217 — 2026-12-16

Audited the continuation of Chapter 4 §4.1 on printed p.217 against V4.11 and glossary V1.5. The four additional suffix entries are `-ānī` (noun from noun; `lifānī` ‘twin’), `-(y)atī` (a small number of nouns; `āzīyatī` ‘mourning’), `-āna` (nouns and adjective-adverbs; `čaqāna` ‘finger snapping’, and the first element of `šabānaruz`), and `-akī` (adjectives or adverbs; `šöwakī` ‘at night’). Both documents preserve the examples, output categories and the source's qualifications. The following occasional-borrowing paragraph separately lists `-ā` (adjective), `-īya` (Arabic-origin noun) and `-an` (Arabic-origin adverb), described as unproductive in Harsini. This qualification is not generalized to all preceding suffixes.

The bounded source-text/document concordance passed; no V4.11 or glossary content change was necessary. The earlier low-frequency-suffix QA contained malformed inline-code delimiters around several suffix labels; these were corrected as a presentation-only repair. New QA artifact: `laki/research-drafts/Course2_Harsini_Section4_1_AdditionalSuffixes_p217_SourceLesson_Glossary_Concordance_QA_v1_0_2026-12-16.md`, registered in `laki/curriculum-status.json`.

Limitations: accessible full-text rendering used, no fresh printed PDF page-image inspection; no corpus WAV/transcription review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 254. Derivational prefixes on Belelli pp.217–218 — 2026-12-16

Compared the source's prefixation discussion with V4.11, glossary V1.5 and the existing derivation audits. The source-listed forms `hām-`, `ham-`, `nā-`, `lā-`, `bī-` and `bā-` and their examples are represented. The source's terminology inconsistency calling `ham-` a “suffix” in the prefix discussion is retained rather than silently corrected. The source's alternative analyses of `bī-`/`bā-` lexemes as prefixation or copulative compounds are also preserved. Lexical derivational prefixes remain distinct from verbal inflectional prefixes; `bīvažin` remains analyzed as `bīva + žin`, not `bī- + važin`.

One lesson gloss was narrowed for source fidelity: `bīčāra` had been rendered «بێچارە/دڵتەنگ», while Belelli's gloss is ‘hopeless, miserable’. V4.11 now uses «بێچارە» and retains the source gloss parenthetically. Glossary V1.5 required no change. New QA artifact: `laki/research-drafts/Course2_Harsini_Section4_1_DerivationalPrefixes_p217_218_SourceLessonGlossary_QA_v1_0_2026-12-16.md`; registered in `laki/curriculum-status.json`.

Limitations: accessible full-text rendering used; no fresh printed PDF page-image inspection, corpus WAV/transcription review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. WF01–WF12 assessment coverage gap remains open. No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 255. Reduplication on Belelli pp.218–220 — 2026-12-16

Audited §4.2 against V4.11, glossary V1.5 and the existing boundary audit. Confirmed the source distinctions among direct repetition (`töntön`, `zīzī)); echoic forms (`taktak`, `čiřčiř`, `wāpwāp`, `qwitqwit`, `myowmyow)); internal linker `-a-` (`kizakiz)); conjoining clitic `=ö` (`qwitöqāt)); uncertain medial `-e-` in `düredür); broken-plural second member (`řasmřosüm)); vowel/initial-consonant alternation with generic-plural readings (`taɫāmaɫā`, `zařömař`, `ʕaxdömaxd`, `qāčāqömāčāq`, `jaŋimaŋ)); echoic neologisms (`xiftilīxiftān`, `nāzīlīnāzān)); and distributive repeated-word constructions with `=a). The single Harsini corpus example `xana va xana` [1:99] is kept distinct from Fattah's `žīr va žīr` (2000:749), cited secondarily by Belelli.

A source-boundary problem was corrected: V4.11 had placed `xitīmitī` ‘tickle’ under the vowel/initial-consonant alternation discussion. The source gives no base-to-output relation or segmentation for it there; the book's lexicon independently lists it as a noun meaning ‘tickle’ (printed p.452). The lesson now explicitly treats it as an adjacent lexical form of unresolved relevance, not as evidence for /ā/ or /m/ alternation. `kišmiš (?)` remains uncertain and unsegmented.

Glossary V1.5 gained a supplementary §2.2 table indexing the additional source examples, including broken plural, alternation, echoic neologisms, and the `va)-between-repeated-terms examples. The historical 68-row core table count remains unchanged. Two inline-code formatting errors in the new supplement were repaired and read back.

New QA artifact: `laki/research-drafts/Course2_Harsini_Reduplication_p218_220_SourceLessonGlossary_Concordance_QA_v1_0_2026-12-16.md`; registered in `laki/curriculum-status.json`.

Limitations: accessible full-text rendering used; no fresh printed PDF page-image inspection, new corpus WAV/transcription review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. [1:99] is retained as cited by Belelli. Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. WF01–WF12 assessment coverage gap remains open. No canonical learner lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 256. Copulative compounds on Belelli pp.220–222 — 2026-12-16

Audited §4.3.1 against V4.11, glossary V1.5, the compounding source-verification note and the existing reduplication/compounding boundary audit. Source diagnostic: two coordinated elements (usually nouns or adjectives) are both semantic heads; they are often synonymous or complementary and the resulting binomial commonly expresses unity or totality. This is the defining contrast with dependent determinatives, where one element is the head and the other its qualifier.

Concordance retained:
- Noun+noun: `damřü` ‘face’; `žinšü` ‘wife and husband, married couple’; `darpeykar` ‘whole door/whole house’; `šöso` ‘(early) morning, the next day/morning, tomorrow’. Both forms are now also registered in glossary V1.5; their absence from the earlier glossary inventory was found during the final cross-section audit and corrected.
- Uncertain `daspā` gloss: ‘arms and legs, hands and feet’ (?) — uncertainty retained.
- Adjective+adjective: `taktanyā` ‘all alone’; `kamkwitī` ‘in part, partially’.
- Clitic conjunction `=ö`:  `fitöfāmīl`, `qāčöqwil`; optional form alternation `damřü ~ damöřü` in some cases, without significant meaning difference.
- Special prepositional-origin element `bar` in `(gwiɫ) baraftāw` ‘sunflower’.

Two bounded clarifications made:
1. V4.11's earlier definition only described two elements of the same class. It now states both-semantic-head status, common synonymy/complementarity, unity/totality readings, and contrast with determinative head–qualifier structure.
2. Glossary V1.5's mixed label for `(gwiɫ) baraftāw` is clarified. The source places the example at the end of §4.3.1, but `bar` is prepositional in origin, not the `=ö` conjunction and not a general compound linker.

The source's taxonomy nuance remains: introductory §4.3 ideally divides compounds into “copulative” and “descriptive”; formal subsections are §4.3.1 “Copulative compounds” and §4.3.2 “Determinative compounds”, the latter internally divided into dependent and descriptive types. The source's statement that no verbal-origin members occur among copulative examples is restricted to the available copulative material; verbal-origin elements do occur in dependent determinatives. Compounding overall is described as the most productive lexical-innovation mechanism in Harsini, not every subtype or example.

New QA artifact: `laki/research-drafts/Course2_Harsini_CopulativeCompounds_p220_222_SourceLessonGlossary_Concordance_QA_v1_0_2026-12-16.md`; registered in `laki/curriculum-status.json`.

Limitations: accessible full-text rendering used; no fresh printed PDF page-image inspection, new corpus WAV/transcription review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. WF01–WF12 assessment coverage gap remains open. No canonical learner lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 257. Determinative compounds on Belelli pp.222–225 — 2026-12-16

Audited §4.3.2 against V4.11, glossary V1.5, the compounding source-verification note and the existing boundary audit. Formal §4.3.2 divides determinative compounds into dependent and descriptive types. Dependent compounds express a case relation, usually genitive, between a qualified semantic head (noun, adjective or verbal stem) and a qualifier (noun, adjective or adverb); qualifier/head order varies, and vocalic linkers `-a-` or `-ā-` are very rare. Descriptive compounds have a head noun accompanied by an appositional noun or qualifying adjective; `-a-` may link the elements or be absent, and order varies.

Concordance covered all source groups:
- Dependent, qualifier before head: `šübirā`, `birāžin`, `bowažin`, `hāɫužin`, `mamužin`.
- Dependent, head before qualifier: `kwiř pādišā`, `kaf köwš`, `kaf das`, `mič das`, `kwinā pit`, `ban kilik`, `pišt čam`, `žīr baqaɫ`, `sarčupī`, `sarā`.
- Owner-head subgroup: `sā māɫ`, less integrated `sāhib ʕazā`.
- Place/house elements: `tafrīgā(h)`, `mirdašurxāna`; preserve the source's note that `gā(h)` and `xāna` may elsewhere be analysed as derivational suffixes.
- Verbal-origin second members: `šīrxwar`, `fātakar`, `xanabanān`, `ziɫatirik`. The lesson's `šīrxwar` Sorani gloss was refined to include both ‘newborn’ and ‘nursling’.
- Kinship forms with Past stem `zā-`: `hāɫuzā`, `āmuzā`, `mīmzā`, `pīšazā`, `birārzā`, `ditarzā`, `kwiřarzā`,  plus source-mentioned `nöwzā(d)`. Preserve the old oblique `-r` on some first members; do not treat `zā-` as a productive suffix or segment `nöwzā(d)` without evidence.
- Later derivation on compound lexemes: `qwitqwitkara`, `(māɫ)hāɫunīšāndara`,  `dasgīrānī`,  `nāmzadī`.
- Descriptive compounds: `dasabirā`, `māŋašöw`, `kaɫašer`,  `dā kaɫiŋ`, `bowa kaɫiŋ`, `zuwān gwij(i)ra`,  `kalāsyāw`, `bīvažin`, `pīramard`, `pīražin`, `kamdas`, `xwiš(h)āɫ`, `badbaxt`, `řīčarmī`,  `lampiř`.

Boundaries retained: no universal head/qualifier order; `-a-` is not separately segmented in `māŋašöw` or `pīražin`; final `-a` in `zuwān gwij(i)ra` remains only “apparently” suffixed; old `-r` is not a productive suffix; `zā-` is the Past stem ‘give birth’; compound members such as `-xwar`, `-kar`, `-banān` and `-gīrān` must be understood at the relevant morphological level, not used to erase compound structure. Outer `-a` and `-ī` are subsequent derivational operations.

V4.11's dependent-compound opening definition now explicitly states the case relation (usually genitive), the possible head categories and qualifier categories. Glossary V1.5 already indexed the source forms and cautions; its two `šīrxwar` gloss entries were aligned to the source as ‘منداڵی تازە لەدایکبوو/شیرخۆر’ (newborn, nursling). New QA artifact: `laki/research-drafts/Course2_Harsini_DeterminativeCompounds_p222_225_SourceLessonGlossary_Concordance_QA_v1_0_2026-12-16.md`; registered in `laki/curriculum-status.json`.

Limitations: published PDF full-text rendering and existing source-verification materials used; no new corpus WAV/transcription review, independent Harsini speaker/teacher review, learner pilot or psychometric analysis. Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. WF01–WF12 assessment coverage gap remains open. No canonical learner lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged.

**Final cross-document consistency correction:** a read-back comparison found that glossary V1.5 still had the older Sorani gloss in both the lexical entry and the concordance entry for `šīrxwar`, even though the lesson had already been corrected. Both glossary entries now read ‘منداڵی تازە لەدایکبوو/شیرخۆر’ and retain the source's English ‘newborn, nursling’. The determinative-compounds QA artifact and manifest record were updated to reflect this actual glossary edit. This closes the lesson–glossary gloss mismatch; it does not alter the morphological analysis or publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 258. Compounding cross-artifact consistency audit — 2026-12-16

Compared the V4.11 lesson, glossary V1.5, the compounding source-verification note, and the copulative/determinative-compounds QA artifacts. The page-221 source note in both V4.11 and glossary V1.5 used stale `=ō`; both were normalized to `=ö`, matching the attested examples and the consistent transcription elsewhere. No segmentation or grammatical analysis was changed.

Confirmed that `=ö`, internal `-a-`, suffix `-a`, and the separately analysed `=a` markers remain distinct; `bar` in `(gwiɫ) baraftāw` remains prepositional in origin. Dependent versus descriptive determinatives, uncertain forms, kinship `zā-`, old oblique `-r`, and outer derivation remain properly bounded.

The `sarā` discrepancy is resolved from the official PDF. The lexical entry on printed p.437 (PDF viewer page 458) lists `sarā` as ‘spring’ and also a Harsin neighbourhood name, with the example `maču ařā sarā` ‘She goes to the spring’. §4.3.2, printed p.223, separately analyzes `sar + āw/āv → sarā` ‘spring(head)’. Lesson and glossary now distinguish the standalone lexical gloss from the compositional gloss. The earlier assumed p.452 was not the lexical entry page.

New QA artifact: `laki/research-drafts/Course2_Harsini_Compounding_CrossArtifact_Consistency_Audit_v1_0_2026-12-16.md`; registered in `laki/curriculum-status.json`.

Limits: document-to-document editorial audit only; no fresh page-image or corpus WAV/transcription review, independent Harsini speaker/teacher review, learner pilot or psychometric validation. Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. WF01–WF12 assessment coverage gap remains open. No canonical learner lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 260. Resolution of the `sarā` lexical/compositional gloss — 2026-12-16

Located the exact entry in the official University of Bamberg PDF of Belelli (2021). The glossary entry `sarā` on printed p.437 (PDF viewer page 458, one-based) gives the noun ‘spring’ and also notes it as the name of a neighbourhood in Harsin; its example `maču ařā sarā` is translated ‘She goes to the spring’. Separately, §4.3.2 on printed p.223 analyzes `sar + āw/āv → sarā` and gives the compound gloss ‘spring(head)’. The two renderings are compatible at different analytical levels: standalone lexical meaning versus compositional compound gloss.

Updated V4.11 lesson and glossary V1.5 to state the distinction rather than retain the overly broad ‘water source’ gloss. Updated the cross-artifact QA and manifest. The earlier p.452 assumption was incorrect and is superseded by the located p.437 entry.

Limits: source text and official PDF entry checked; no independent Harsini speaker/teacher review, learner pilot or psychometric validation. Evidence remains Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. No canonical learner lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 261. Teacher/student assessment parity — Q13–Q18 — 2026-12-16

A document-level comparison found that the student copy contained all 18 prompts, while the teacher assessment bank contained Q1–Q12 prompts and the Q13–Q18 answer key but omitted the Q13–Q18 stems/options. This left the teacher bank incomplete as a standalone assessment document.

Compared Q1–Q12 question headings and A–D options: 12/12 exact match between teacher bank and student copy. Added Q13–Q18 stems, all A–D options, keyed answers and rationales to the teacher bank, preserving the existing compact answer-key table and renumbering it as section 10. The six added prompts/options now match the student copy. Key sequence: B, A, B, A, A, A. Score arithmetic verified: Q1–Q8 = 8; Q9–Q12 = 12; Q13–Q18 = 6; total = 26 points across 18 items.

Morphological evidence safeguards retained: Q13 and Q14 do not infer productivity from a single example; Q15 preserves -(i)ssān and the printed seasonal forms; Q16 retains the one-example limit for -dā(n); Q17 treats -wāna/-wānik forms as bounded examples; Q18 distinguishes suffix inventory functions from the analysis of whole compounds containing those elements.

Created `laki/research-drafts/Course2_Harsini_Assessment_Q13_Q18_TeacherStudent_Parity_QA_v1_0_2026-12-16.md` and recorded the result in `laki/curriculum-status.json`. This was a document parity audit, not a fresh page-image or corpus audit. No independent Laki expert review, learner pilot, item-difficulty/reliability analysis or psychometric validation. Harsin-only evidence. V4.11 remains Sorani teacher/research prose; glossary remains a pre-draft index/checklist. No canonical learner lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 262. Source-level terminology check for assessment Q13–Q18 — 2026-12-16

Rechecked all six supplementary Derivation items against Belelli (2021), Chapter 4 §4.1, printed pp.213–217, using the full-text rendering of the published book. The six target claims are supported by the source: -man possession/quality (p.216); -sān similarity (p.216); -(i)ssān place names and seasonal examples (p.216); -dā(n) container nouns and āyl → āyldā(n) (p.216); -wāna/-wānik with kilik → kilkawāna ‘ring’ and mil → milwānik ‘necklace’ (p.217); and the listed agent/action-noun forms (p.217).

One precision improvement was made to Q18 in both the teacher bank and student copy. The prior wording called all five items (-kar, -dar, -xwar, -gīrān, -banān) “suffixes”. The source's hierarchy is more specific: it first says -ar and -ān form agent and action nouns from present stems; it then lists -kar ‘doer’, -dar ‘giver’, -xwar ‘eater’, -gīrān ‘taking’, and -banān ‘application, blockage’ as resulting forms that commonly enter further suffixation and/or composition. Q18 now asks how the source classifies the listed forms, and the keyed distinction is agent-noun forms versus action-noun forms. This avoids overclaiming their status as five equivalent productive derivational suffixes.

The teacher/student parity QA, manifest and this archive were updated. Evidence: Belelli (2021), §4.1, printed pp.213–217; full text and official institutional record checked. The source explicitly cautions that only a limited number of Harsini derivational suffixes are productive. This check is Harsini of Harsin only; it is not evidence for every Laki variety. No independent Laki expert review, learner pilot or psychometric validation. No learner release, `lessons/index.json` change, production-data change, deployment, merge or `main` change. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 263. Source alignment audit of assessment Q1–Q12 — 2026-12-16

Completed a bounded item-by-item comparison of the teacher-bank Q1–Q12 prompts, answer keys and rationales against Belelli (2021), Chapter 4 §§4.1–4.3, pp.213–225, and Chapter 3 §3.1.5.2, p.85. All twelve items align with the cited source material; no answer-key correction was required.

Specific safeguards confirmed:
- Q1 distinguishes the formal §4.3 subsection headings (Copulative and Determinative) from the introductory ideal division (copulative/descriptive).
- Q2 preserves Dependent and Descriptive as subtypes of Determinative.
- Q3 correctly classifies `birāžin` as a dependent qualifier + qualified kinship compound.
- Q4 uses `qāčöqwil` and `taktanyā` as copulative examples of different internal patterns.
- Q5 distinguishes internal linker `-a-` from open/free compound marker `=a`.
- Q6 and Q7 preserve the source's analyses of `wāpwāp`, `qwitqwit`, `qwitöqāt`, and `qāčöqwil`.
- Q8 keeps `gāvān` and `bāqavān` attributed to Fattah (2000:814), not the direct Harsini corpus.
- Q9 presents the `hāmsā` analysis as Belelli's analysis, not an independently proven etymology.
- Q10 keeps Harsin-specific findings separate from claims about all Laki varieties.
- Q11 preserves the source's uncertainty for `daspā (?)` and `düredür`.
- Q12 does not infer a medial `-a-` segmentation for `māŋašöw` and `pīražin` where the source does not explicitly segment those forms.

The QA artifact was created at `laki/research-drafts/Course2_Harsini_Assessment_Q1_Q12_SourceAlignment_QA_v1_0_2026-12-16.md` and recorded in the curriculum manifest. The prior 12/12 teacher/student prompt-option parity check remains valid. This is full-text source alignment, not a new page-image or audio/corpus audit. No independent Laki expert review, learner pilot, distractor analysis, reliability or psychometric validation. Harsin-only evidence. V4.11 remains Sorani teacher/research prose; the assessment remains a draft. No learner release, `lessons/index.json` change, production-data change, deployment, merge or `main` change. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 264. Distractor quality and pilot-readiness audit — 2026-12-16

Completed a qualitative design audit of all 14 multiple-choice items (Q1–Q8 and Q13–Q18) and separately reviewed short-answer Q9–Q12. No student-response dataset was available; this is not an empirical difficulty/discrimination study.

**Answer-position imbalance found:** Q1–Q8: A=4, B=4, C=0, D=0. Q13–Q18: A=4, B=2, C=0, D=0. Across all 14 MC items: A=8, B=6, C=0, D=0. None of the correct answers is C or D. This is a concrete test-wise cue; answer options should be reordered before final assessment, then teacher/student parity and key independently rechecked.

**Item design risks:** Q16's correct A option is notably longer and uniquely includes the caveat that one example does not prove productivity; Q18's correct A is more detailed and nuanced than B–D. Q15 options are not fully parallel in specificity. Q14, Q17 and Q18 contain some remote distractors. Q1/Q2 partially overlap in taxonomy recall; Q6 alternatives come from visibly different processes. Q3/Q4/Q5/Q7/Q8 are comparatively stronger classification or provenance items. Q9–Q12 have no distractors; pilot should focus on prompt clarity and inter-rater scoring consistency.

Added teacher-only section 11 to `Harsini_Word_Formation_Assessment_Bank_v1_0_2026-12-09.md` and created `laki/research-drafts/Course2_Harsini_Assessment_Distractor_Quality_PilotReadiness_QA_v1_0_2026-12-16.md`. The QA and manifest record the recommendations: balance answer positions without altering keyed content, parallelize option length/form/specificity, improve only source-grounded distractors, preserve teacher/student parity, and run a pilot measuring option frequencies, response time, skipped items, short-answer rubric agreement and cautious difficulty/discrimination indicators.

No question, option, answer key or student-copy text was changed. No learner release, `lessons/index.json` change, production-data change, deployment, merge or `main` change. No independent Laki expert review, learner pilot or psychometric validation. Harsini of Harsin only. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 265. Assessment answer-position rebalancing and parity verification — 2026-12-16

Reordered the A–D options in both teacher and student copies for all 14 multiple-choice items (Q1–Q8 and Q13–Q18). The option wording and keyed linguistic content were preserved; only option positions/labels changed. The new correct-answer key is Q1 C, Q2 D, Q3 A, Q4 B, Q5 C, Q6 D, Q7 A, Q8 B, Q13 C, Q14 D, Q15 A, Q16 B, Q17 C, Q18 D.

**New answer-position distribution:** A=3, B=3, C=4, D=4 (14 items). All four positions are represented, with no position dominant. Teacher bank answer labels and the compact Q13–Q18 key were updated; the teacher distractor-analysis table was remapped to the new labels and section 11.5 records the old-to-new mapping.

**Read-back verification:** all 14 questions have exact A–D option-text parity between teacher and student copies. Each teacher answer label resolves to an existing option. The Q13–Q18 compact key matches the answer label in each teacher question. lessons/index.json remains unchanged (SHA 31fbda7326cc32b66b021430cb92ea00e75ae9ec). Student copy has no answer key exposed.

QA artifact Course2_Harsini_Assessment_Distractor_Quality_PilotReadiness_QA_v1_0_2026-12-16.md and curriculum manifest were updated. The answer-position repair does not resolve all design risks: Q16 and Q18 keyed options remain longer/more detailed; Q15 specificity and some remote distractors remain concerns. No psychometric or learner pilot has been conducted.

No question stem, option wording, keyed linguistic content, lesson ID, learner release, production data, deployment, merge or main change. PR #144 remains Draft/open/unmerged. Harsin-only evidence; no generalization to all Laki. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 266. Q15–Q16–Q18 distractor parallelism repair — 2026-12-16

Revised the option wording for Q15, Q16 and Q18 in both teacher and student assessment copies. The edits preserve the source-backed keyed classifications while making the answer choices more parallel in structure, length and specificity.

- **Q15 (-(i)ssān):** All choices now follow a function-plus-example pattern. The correct option identifies place/region naming and the source's place/season examples. Distractors use other suffix functions and examples from the same derivation discussion: -man (quality/possession), -sān (similarity), and -dā(n) (container).
- **Q16 (-dā(n)):** Choices now use parallel function/example statements. Correct option B identifies container nouns and āyl → āyldā(n). The caution that one cited example does not establish general productivity remains in the rationale, not uniquely inside the correct option.
- **Q18 (agent/action noun forms):** All choices now classify the two groups in parallel. Correct option is C: -kar/-dar/-xwar are associated with agent nouns and -gīrān/-banān with action nouns. The distractors test reversal or substitution of other derivational functions; the item does not claim that all five forms are equivalent productive suffixes.

Updated teacher answer key, Q13–Q18 compact key (Q18=D), teacher distractor-analysis rows, and pilot-readiness QA. Answer-position distribution remains A=3, B=3, C=4, D=4. After the final Q18 option swap, exact teacher/student parity was read-back verified; correct position distribution remains A=3, B=3, C=4, D=4.

No lesson or learner catalog entry changed. lessons/index.json, production data and main remain untouched. No deployment, merge or learner release. Independent Laki expert review, pilot and psychometric analysis remain outstanding; evidence remains Harsini of Harsin only. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 267. Q1–Q2–Q6–Q14–Q17 source-grounded distractor refinement — 2026-12-16

Revised the specified question stems/options identically in teacher and student assessment copies, using only taxonomy labels, examples and glosses already documented in the Harsini lesson/source.

- **Q1:** Replaced remote Noun/Adjective distractors with nearby taxonomy/process alternatives. The keyed pair remains Copulative + Determinative (C); the distractors test confusion between main headings, Determinative subtypes and the broader word-formation processes.
- **Q2:** Replaced remote Prefixal/Suffixal and Simple/Echoic labels with nearby mixed-level taxonomy pairs and differentiated them from Q1's distractor pairs. The keyed subtypes remain Dependent + Descriptive (D).
- **Q6:** Narrowed the stem to the documented sound meaning (dog barking). All four options are source-listed onomatopoeic forms: taktak, čiřčiř, qwitqwit, wāpwāp. The correct option remains D. This avoids treating qwitqwit and wāpwāp as though only one were onomatopoeic.
- **Q14:** Rebuilt all choices as suffix-function + source-example pairs: -man/döwlaman, -(i)ssān/lakissān, -dā(n)/āyldā(n), and -sān/ʕarusān. Correct option remains D.
- **Q17:** Replaced the remote semantic mismatch with a fourth plausible mapping error made from the two source-listed forms and their attested glosses. The distractors now separately test suffix swapping, gloss swapping, and both together. Correct option remains C.

Updated teacher distractor-analysis rows and the pilot-readiness QA. No answer key position was changed; the target distribution remains A=3, B=3, C=4, D=4. Final read-back verified exact teacher/student parity for all 14 MC items, synchronized teacher inline/compact keys, and answer-position distribution A=3, B=3, C=4, D=4; Q18's correct option is D.

No learner lesson text, canonical lesson IDs, lessons/index.json, production data or main changed. No deployment, merge or learner release. Expert review, learner pilot and psychometric validation remain outstanding; evidence remains Harsini of Harsin only. Publication HOLD remains.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 268. Q9–Q12 short-answer rubric operationalization — 2026-12-16

Reviewed the teacher answer key, student prompts and existing three-point analytic rubric for the four short-answer items. The student copy remains free of teacher answers and scoring notes.

- **Q9 (`hāmsā`):** split scoring into the gloss of `sā`, the contribution of `hām-`, and the link to the source's “shared shade” explanation. “Neighbour” alone does not establish the internal analysis.
- **Q10 (scope):** score Harsini/Harsin scope, the limit against generalizing to all Laki varieties, and the need for independent comparative evidence.
- **Q11 (uncertainty):** each of the two examples earns its point only when the learner identifies the uncertainty specific to that form; the third point requires explaining why source uncertainty must be preserved. A bare list of two forms cannot earn full credit.
- **Q12 (segmentation):** score recognition of both printed forms, distinction between listed components and unsupported `-a-` segmentation, and distinction between a general linker rule and evidence for each particular form.

Added marker instructions: three integer 1-point criteria per question; accept equivalent scientific wording; do not deduct for style when the analysis is correct; resolve marker disagreement by citing the answer evidence and criterion rather than averaging scores mechanically.

Teacher bank updated; student copy unchanged. QA and curriculum manifest updated. This is a rubric-design repair only: no learner data, double-marking or inter-rater statistic exists yet. Independent double-marking, criterion-level agreement analysis and a learner pilot remain required. No canonical lesson ID, `lessons/index.json`, production data, `main`, deployment or merge changed. PR #144 remains Draft/open; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 269. Q9–Q12 marker calibration anchors — 2026-12-16

Added hypothetical anchor responses to the teacher assessment bank for each short-answer item: full-credit (3/3), partial-credit (2/3) and weak (0–1/3) examples. The examples operationalize the distinctions required by the rubric: source analysis versus gloss (Q9), local variety scope versus comparative generalization (Q10), two separate uncertainties and their preservation (Q11), and general linker rules versus attested item-specific segmentation (Q12).

The anchors are explicitly labeled as constructed marker-training examples, not learner responses or pilot evidence. The teacher copy was updated; the student copy remains unchanged. QA and curriculum manifest record the calibration materials and preserve the outstanding requirement for independent double-marking of real pilot responses. No inter-rater reliability statistic is claimed. No canonical lesson ID, `lessons/index.json`, production data, `main`, deployment or merge changed. PR #144 remains Draft/open; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 270. Q11 marker-anchor scoring consistency repair — 2026-12-16

Audited the Q9–Q12 constructed calibration anchors against the teacher bank's three independent 1-point criteria. The prior Q11 partial-credit anchor gave a 1–2/3 range without mapping the response to specific criteria. Rewrote it as an explicit 2/3 response: it identifies the uncertainty in `daspā (?)` and the two possible analyses of `-e-` in `düredür`, but omits why source uncertainty must be preserved. The weak bare-list response remains 0/3. Updated the teacher bank, QA and curriculum manifest; student copy remains unchanged. This improves scoring reproducibility but is not empirical inter-rater evidence. No lesson catalog, `lessons/index.json`, production data, `main`, deployment or merge changed. PR #144 remains Draft/open; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 271. Q9–Q12 prompt-to-calibration alignment audit — 2026-12-16

Compared learner prompts, teacher expected answers, the three analytic 1-point criteria and constructed calibration anchors. Q9's 2/3 anchor meets the `sā` gloss and `hām-` contribution criteria but omits the full shared-shade link. Q10's 2/3 anchor identifies Harsini of Harsin and limits generalization, omitting independent comparative evidence. The weak Q10 anchor “dialects differ” previously allowed 0–1/3 without operational criteria; it is now exactly 0/3 because it names neither the studied variety/locality, the evidence boundary nor comparative evidence. Q11 remains the explicit 2/3 anchor repaired in §270. Q12's 2/3 anchor recognizes both printed forms and the lack of explicit `-a-` segmentation but omits the distinction between the general linker rule and item-specific evidence. No learner prompt or student copy changed. Updated teacher bank, QA, manifest and archive. This is qualitative design alignment, not observed inter-rater reliability. No `lessons/index.json`, production data, `main`, deployment or merge changed; PR #144 remains Draft/open and publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 272. Q9–Q12 independent double-marking record form — 2026-12-16

Created a blank independent double-marking record form for the four short-answer items Q9–Q12 in the Harsini word-formation assessment. The form maps the existing three binary 1-point criteria for each item and provides separate blind records for Marker A and Marker B, criterion-level evidence excerpts, item totals, a comparison table, and documented consensus, third-rater or unresolved outcomes.

The protocol preserves both original ratings and requires evidence-based adjudication; it explicitly rejects mechanical averaging. It uses anonymized response codes, excludes direct learner identifiers, and distinguishes an administratively unavailable/not-administered response (NA) from a blank answer to an administered item (0). A pilot-level summary section is reserved for real double-marked responses and requires denominators, missingness and limitations before any agreement statistic is reported.

**Artifact:** `laki/research-drafts/Course2_Harsini_Q9_Q12_DoubleMarking_Record_Form_v1_0_2026-12-16.md`  
**Manifest:** `laki/curriculum-status.json`, key `course2HarsiniAssessmentDoubleMarkingProtocol`.  
**QA:** `laki/research-drafts/Course2_Harsini_Assessment_Distractor_Quality_PilotReadiness_QA_v1_0_2026-12-16.md`.

This is instrument design only. No learner response has been scored; no independent double-marking or inter-rater agreement statistic exists. Constructed calibration anchors are not learner data. Independent Laki expert review and a real pilot remain outstanding. Evidence remains Harsini of Harsin only. Student copy, learner lesson catalogue and `lessons/index.json` remain unchanged; no production data, `main`, deployment, merge or release action was taken. PR #144 remains Draft/open; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 273. Course 1 introductory module — source alignment for variety, locality and corpus method — 2026-12-16

Completed a bounded source-alignment audit for the recovered unnumbered introductory module **زمان، شێوەزار و شێوازی توێژینەوە**.

**New QA artifact:** `laki/research-drafts/Course1_Intro_LanguageVariety_Corpus_Methodology_SourceAlignment_QA_v1_0_2026-12-16.md`.

**Dossier updated:** `laki/research-drafts/Course1_Intro_Language_Dialect_ResearchMethod_LessonPlan_v1_0_2026-12-15.md`.

Key source work:
- Added Grieve et al. (2025), *The sociolinguistic foundations of language modeling*, *Frontiers in Artificial Intelligence* 7:1472411, DOI `10.3389/frai.2024.1472411`, §2, after inspecting the full open-access text. It supports a neutral concept of variety, the distinction between dialect-related and register-related dimensions, time as a further dimension, the definition of a corpus as a sample, and the warning that representativeness depends on sample quality, size and internal-variety identification.
- Added Penny (2000), “Dialect, language, variety: definitions and relationships,” Chapter 2, pp.9–36, as supplementary literature. Only the publisher's chapter summary was inspected; the full chapter remains uninspected and is not paraphrased in detail.
- Reconfirmed Belelli (2021) as a Harsini/Harsin monograph from the institutional record; exact Part I subsection/pages remain pending.
- Inspected the Magiran abstract for Geravand et al. (2021): the study is separately scoped to Kuhdasht and reports analytic-descriptive field recordings, a native-speaker author's intuition and written sources, with IPA transcription. The full article remains inaccessible in this audit.
- Reconfirmed the official Bamberg corpus metadata: seven Harsini texts recorded in Harsin from 10 January to 27 February 2014. The listed PDF/audio files have not been downloaded, checksum-verified or listened to.
- Preserved the Fampolitic interview as a published written-text source only, not an audio corpus or a definitive single-locality dialect sample.

The teacher dossier now distinguishes variety, dialect-related variation, register, time, corpus sample, representativeness and source type. A source-provenance exercise blueprint compares the Harsini monograph, Kuhdasht article, Harsini dataset and published interview, with positive claims and explicit evidence limits.

**Result:** partial pass for the teacher-facing source framework only. This is not a learner-facing Laki lesson, does not resolve the historical 25-topic sequence, and does not authorize a lesson number or publication. Remaining gates: exact Belelli Part I pages, full Geravand article, corpus file verification, learner-facing Laki prose and independent language review, student quiz/key, Avasin orthography QA and lesson-page testing.

Manifest updated: `laki/curriculum-status.json`, keys `course1RecoveredIntroductoryModule` and `course1IntroLanguageVarietyCorpusMethodologySourceAlignmentQA`.

No `lessons/index.json`, student-facing lesson catalogue, production data, `main`, website deployment or merge was changed. PR #144 remains Draft/open and is not being merged as part of this work.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 274. Course 2 proposed 24-theme research coverage refresh — 2026-12-16

Created `laki/research-drafts/Course2_24Theme_ResearchCoverage_StatusRefresh_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2TwentyFourThemeResearchCoverageStatusRefresh`.

The refresh rechecked the proposed 24-theme map against the current research-audit and assessment-blueprint registry. It preserves the 24 themes as an unnumbered proposal and does not resolve the historical 35–40 conflict.

Key corrections to the 2026-12-13 map:
- **Theme 19 — complex predicates and verbal particles:** a focused primary-source audit now exists for Belelli §3.13.2, printed pp.152–157. It distinguishes nominal component + light verb constructions from simple verbs with preverbs/postverbal particles and separates primary Harsini examples from secondary citations. The old “needs focused source audit” statement is superseded; the material remains teacher-only.
- **Theme 20 — word formation/conversion:** the category-flexibility audit finds examples of functional category flexibility but does not establish a productive zero-derivation process. No separate Conversion lesson was recovered in the repository. Keep the historical syllabus label unresolved rather than adding an unsupported fourth word-formation process.
- **Theme 21 — reduplication and compounding:** source/lesson/glossary concordance and a cross-artifact consistency pass exist, including correction of stale `=ō` to `=ö` and separation of `=ö`, internal `-a-`, suffix `-a` and distinct `=a` functions. This bounded document-level work is not a new complete page-image or corpus-audio audit.
- **Theme 22 — sentence structure and word order:** the argument-structure/alignment/information-structure audit supplements the syntax audit. It documents agreement, dislocation, object/oblique roles and construction-specific Experiencer clitics, but does not provide a complete corpus-based word-order analysis. No categorical SOV rule is asserted.

The updated map also records source-audit coverage across the other proposed themes and keeps teacher assessment blueprints separate from learner-ready lessons.

**Release boundary:** all 24 themes remain proposed and unnumbered. Harsini remains the dominant primary-source track and must not be generalized to all Laki. The seven-text corpus transcription PDF and WAV files have not been independently checked in this workstream. No independent Laki expert review, learner pilot or empirical assessment statistics exist. No learner-facing Laki prose was approved; no `lessons/index.json`, production data, `main`, deployment, merge or release changed. PR #144 remains Draft/open and publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 275. Course 2 complex-verbs assessment/source alignment QA — 2026-12-16

Created `laki/research-drafts/Course2_Harsini_ComplexVerbs_Assessment_SourceAlignment_QA_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniComplexVerbsAssessmentSourceAlignmentQA`.

Compared the 12-item/24-point teacher assessment blueprint with both the expanded 2026-12-15 primary-source audit and the earlier 2026-12-13 companion source note. All twelve items align with Belelli (2021), §§3.13.2–3.13.2.2, printed pp.152–157.

Repairs:
- The blueprint's source-audit pointer now names the expanded 2026-12-15 page-level audit and retains the 2026-12-13 note for the explicit conditioned nominal-component `=a` distribution and postverbal placement after personal endings.
- CV10 now distinguishes the semantic tendency of `=(i)rā/=(a)rā` from its evidence: example (307) is cited from Fattah (2000:448), not the primary Harsini narrative corpus.
- The single `=ow` example (310) remains identified as one Harsini corpus occurrence, not evidence of a productive or usual particle.
- Global safeguards explicitly preserve the secondary status of Fattah examples, the single-token status of `=ow`, and the distinction between outward-motion `=(e)r` and `=(a)r` ‘hit/strike’.

**Result:** bounded source/assessment alignment pass. The 12 items remain a teacher blueprint, not a student quiz. No learner response data, pilot, psychometric statistics, independent speaker review or corpus PDF/WAV inspection exists. The blueprint does not authorize a lesson number or learner release.

No `lessons/index.json`, production data, `main`, deployment or merge changed. PR #144 remains Draft/open and publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 276. Course 2 Harsini WF07 source-example and answerability refinement — 2026-12-16

Created `laki/research-drafts/Course2_Harsini_WF07_SourceExample_Answerability_QA_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniWF07SourceExampleAnswerabilityQA`.

Compared WF07 in the separate 12-item/24-point Course 2 word-formation teacher blueprint with V4.11 §3.5 and the existing Belelli (2021) §4.2 source/lesson/glossary concordance.

**Finding:** the previous expected answer named initial-consonant replacement by /m/ and the qualified generalizing meaning, but it gave no direct source-listed form for that pattern. This made one tested pattern less directly answerable and harder to mark consistently.

**Correction:** WF07 now includes the source-listed alternation forms `taɫāmaɫā`, `zařömař`, `ʕaxdömaxd`, `qāčāqömāčāq` and `jaŋimaŋ`. The answer preserves the source's qualified description of vowel change (often to /ā/) and/or initial-consonant change (often to /m/), sometimes with linking material. It does not impose unverified base/output segmentations or claim a categorical productive rule for every form. The marking rule now requires at least three source-supported patterns/effects with matching examples and a source-supported semantic interpretation. The distributive repeated-word construction with `=a` remains distinct from lexical reduplication; `-a-` remains distinct from conjoining `=ö`.

**Result:** bounded source-example and assessment-answerability correction. This is not a new linguistic analysis, a new transcription, or empirical validation of the test.

**Repository-integrity follow-up:** refreshed `Course2_Harsini_WordFormation_RepositoryManifest_Integrity_QA_v1_0_2026-12-15.md` and its curriculum-register entry after adding the WF07 QA artifact. Recursive branch tree contains 579 entries (`truncated=false`); all 22 filtered Course 2 Harsini word-formation/derivation/reduplication/compounding/assessment QA artifact references resolve, with zero missing or blank paths. The six core lesson/glossary/assessment/index paths are present. `lessons/index.json` remains unchanged at SHA `31fbda7326cc32b66b021430cb92ea00e75ae9ec`.

**Limits:** the accessible published full-text rendering and existing source/lesson concordance were used; no fresh printed PDF page-image inspection, corpus transcription/WAV review, independent Harsini speaker/linguist review, learner pilot, difficulty/discrimination analysis, inter-rater reliability estimate or psychometric validation was performed. All claims remain Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; the blueprint remains teacher-facing and separate from the 18-question/26-point student copy. The previously documented coverage gap between these assessment forms remains open.

No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 277. Course 2 WF08 — printed-base source-image correction for `düredür` — 2026-12-16

Created `laki/research-drafts/Course2_Harsini_WF08_Duredur_PrintedBase_SourceImage_QA_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniWF08DuredurPrintedBaseSourceImageQA`.

### Direct source-image finding

A fresh visual check of Belelli (2021), printed p.219, resolves the base transcription: the source reads `dür` ‘far’ → `düredür` ‘afar, far away’. The earlier `dūr` notation was wrong. A separate visual check of printed p.85 independently confirms `dür` in `va düredür` ‘from afar’. On p.85 the author says the linking morpheme seems to have been borrowed as a fixed unit with its host; the Persian-like ezāfe `=e` is therefore not productive in Harsini.

The p.219 uncertainty is not removed: the author leaves two analyses for medial `-e-` — Persian-like ezāfe `=e`, or an occasional variant of the reduplication linker `-a-`, perhaps conditioned by the specific phonological context. The p.85 cross-reference is retained as a distinct statement; it does not license selecting one of the p.219 alternatives as certain, nor teaching a productive `-e-` linker.

### Corrections applied

The previous base reading `dūr` was replaced with the printed `dür` in:
- V4.11 lesson draft;
- consolidated glossary V1.5;
- teacher assessment bank (Q11 expected answer and source note);
- WF08 of the separate 12-item/24-point teacher assessment blueprint;
- Course 2 word-formation source audit;
- reduplication source/lesson/glossary QA;
- reduplication/compounding boundary audit;
- word-formation assessment-alignment QA.

The student copy did not contain the erroneous base notation and was not changed. The older V4.9 lesson snapshot already used `dür`; no change was required there.

### Historical correction trace

The archive already contains a superseding correction at §79 (2026-12-14) stating that the printed p.219 form is `dür`, and a later §103 entry that incorrectly reverted the claim to `dūr`. This §277 entry explicitly supersedes that later erroneous reversion. Historical entries are retained so the correction trail is not silently rewritten.

### Verification and limits

- Read-back verifies the active lesson, glossary, teacher bank, WF08 blueprint, source audit and linked QA records now use `dür`.
- Both printed page images (pp.219 and 85) were visually inspected.
- The medial `-e-` remains uncertain; no unsupported segmentation or productive rule has been introduced.
- No corpus WAV was newly downloaded or independently listened to; the locator [1:124] remains as reported by Belelli.
- No independent Harsini speaker/linguist review, learner pilot or psychometric validation was performed.
- All claims remain Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; the assessment blueprint remains teacher-facing and separate from the 18-question/26-point student copy.
- No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 278. Course 2 WF03–WF04 assessment answerability review — 2026-12-16

Created `laki/research-drafts/Course2_Harsini_WF03_WF04_Assessment_Answerability_QA_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniWF03WF04AssessmentAnswerabilityQA`.

### WF03 — printed p.214 and answer-key refinement

Visually inspected Belelli (2021), printed p.214. The page confirms the separate relational `-ī` examples (`harsīn → harsīnī`; `maša(d) → mašey`), the material/colour series described as `-ī(n)` and also related by the source to `-īn`, and the separate `-in` examples.

The source explicitly notes material/colour forms both with and without final `n`. Its five printed examples are `zař → zařī`, `taɫā → taɫāʔī`, `nama(d) → nameyn`, `ču → čuwī(n)`, and `saŋ → sangīn`. The `-in` group remains `bān → bānin` and `čirk → čirkin`.

The prior WF03 expected answer was accurate in broad classification but relied primarily on the parenthetical form `čuwī(n)` and did not explicitly articulate the source's final-`n` contrast. It now includes the unambiguous printed pair `taɫā → taɫāʔī` (non-nasal) and `saŋ → sangīn` (nasal), retains `ču → čuwī(n)`, and preserves the contextual note for `maša(d) → mašey`. The prompt, score and marking structure remain unchanged. No free-allomorphy or general productive paradigm is inferred.

### WF04 — existing concordance retained

The existing diminutive/affectionate inventory and lexicalization concordance already supports WF04. The seven suffix groups, nickname example `mama(d) → mamüla`, diminutive example `qālī → qālīča), lexicalized `činjik` ‘core/kernel’, and the distinct gloss `pāča` ‘valley’ remain in the expected answer. The neighboring `pāčik/pāčka` forms are retained as ‘small animal foot’. No WF04 or lesson/glossary correction was needed.

### Verification and limits

- Printed p.214 was visually inspected in the primary source PDF.
- Printed pp.215–216 were not newly image-verified in this pass; WF04 relies on its existing document-level source/lesson/glossary concordance.
- No corpus transcription PDF or WAV was newly inspected/listened to.
- No independent Harsini speaker/linguist review, learner pilot, item-difficulty/discrimination analysis, inter-rater reliability estimate or psychometric validation was performed.
- All claims remain Harsini of Harsin only. V4.11 remains Sorani teacher/research prose; the 12-item/24-point blueprint remains teacher-facing and separate from the 18-question/26-point student copy.
- No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 279. Course 2 WF05–WF06 assessment answerability review — 2026-12-16

Created `laki/research-drafts/Course2_Harsini_WF05_WF06_Assessment_Answerability_QA_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniWF05WF06AssessmentAnswerabilityQA`.

### WF05 — low-productivity and borrowed suffixes

Fresh visual inspection of Belelli (2021), printed pp.215–216, confirms that `-gar` and `-čī` are presented as Turkic-origin suffixes forming trade/profession or agent nouns from nouns or verbal stems. The examples on p.216 are `zař → zargar` ‘goldsmith’ and `qāčāq → qāčāxčī` ‘smuggler’.

The same page explicitly attributes the almost-unproductive `-(a)vān` suffix and its analysis to Fattah (2000:814), cited by Belelli. The forms `gāvān` ‘cattle breeder’ and `bāqavān` ‘gardener’ remain secondary citations, not independently verified Harsini corpus forms.

**Result:** WF05 expected answer and 2-point marking rule already preserve the source's origin, function, productivity and secondary-source limits. No change was required.

### WF06 — prefix inventory and competing analyses

Fresh visual inspection of printed pp.217–218 confirms:
- `hām-` expresses shared possession of the quality named by the base; `hāmsā` is ‘neighbour’, literally ‘one who shares the same shadow’.
- The source records Persian-like `ham-` in borrowed `hamsāda` and `hamsāya`, also ‘neighbour’. This is retained as a lexical/source-specific observation, not generalized into unrestricted productive alternation.
- `nā-` expresses a negative/opposite sense; `lā-` is an occasional, highly lexicalized Arabic-origin prefix in borrowings.
- `bī-` ‘without’ and `bā-` ‘with’ are described as prepositional elements attaching to nominal bases in complex lexemes shaped like prepositional phrases; the source also explicitly allows these to be analyzed as copulative compounds.

The previous WF06 expected answer omitted the `ham-` borrowed-word variant and compressed the `bī-/bā-` analysis into “prefix formation vs copulative compound”, losing the author's more precise prepositional-phrase description.

**Correction:** WF06 now records `hamsāda`/`hamsāya` as source examples of Persian-like `ham-`, without inferring free allomorphy, and describes `bī-/bā-` as prepositional elements attached to nominal bases while retaining the source's alternative copulative-compound analysis. The prompt, score and 2-point marking structure remain unchanged. The source's `lā-` forms remain documented in the lesson inventory and were not added as a new demand to this item.

### Verification and limits

- Printed pp.215, 216, 217 and 218 were visually inspected in the PDF.
- V4.11 lesson and glossary were not changed; their current inventory already preserves `hām-`, `ham-`, `nā-`, `lā-`, `bī-` and `bā-` and the source terminology note.
- The 18-question/26-point student copy and `lessons/index.json` were not changed.
- No corpus transcription PDF or WAV was newly inspected/listened to.
- No independent Harsini speaker/linguist review, learner pilot, item-difficulty/discrimination analysis, inter-rater reliability estimate or psychometric validation was performed.
- All claims remain Harsini of Harsin only. The teacher blueprint is not a learner-ready Laki lesson or approved student quiz.
- No canonical lesson ID, learner release, production-data change, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 280. Course 2 WF09–WF12 assessment answerability and marking QA — 2026-12-16

Created `laki/research-drafts/Course2_Harsini_WF09_WF12_Assessment_Answerability_QA_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniWF09WF12AssessmentAnswerabilityQA`.

### Direct printed-page image review

Visually inspected Belelli (2021), Chapter 4 printed pp.220–225, plus Chapter 3 printed pp.85 and 87 for the nominal marker distinctions.

### WF09 — copulative compounds

Printed p.221 defines copulative compounds as two coordinated elements, usually nouns or adjectives, both functioning as semantic heads. Their members are often synonymous or complementary, and the binomial commonly conveys unity or totality. Examples include `žinšü`, `darpeykar`, `šöso` and the qualified/uncertain gloss `daspā` (...?). The expected answer was accurate, but its marking line did not explicitly require the two examples requested by the prompt.

**Correction:** the WF09 marking rule now requires two accurate source examples and the unity/totality or complementary reading. The uncertain gloss for `daspā` must remain qualified if selected.

### WF10 — determinative compounds

Printed p.222 defines dependent determinatives as a case relation, usually genitive, between a qualified semantic head and its qualifier; the qualifier may precede or follow, and vocalic linkers are hardly ever used. Printed pp.222–223 show both qualifier-before-head (`šübirā`) and head-before-qualifier (`kwiř pādišā`). Printed p.225 defines descriptive compounds as a head noun with an appositional noun or qualifying adjective; they may contain `-a-` or no linker, and the order also varies (`māŋašöw`, `dā kaɫiŋ`, `pīramard`).

**Correction:** the WF10 rubric now requires one source example from each determinative subtype, correct head–qualifier direction, and recognition that constituent order/linker use is not universal.

### WF11 — `-a-`, the different `=a` functions, `=ö` and final `-a`

Printed p.85 (§3.1.5.2) calls the `=a` construction an **open compound** or **free compound**. Its canonical order is a head noun followed by a determiner, usually an adjective and more rarely a noun, linked by `=a`; the definite marker follows the formed phrase. Printed p.87 (§3.1.6.2) separately describes the demonstrative particle `=a), attached to a noun or noun phrase determined by a demonstrative adjective.

Printed p.220 shows distributive repeated-word constructions joined by clitic `=a`, usually interpretable as directional: `māɫa māɫ` ‘from house to house’, `viɫāta viɫāt`, and `yaka yak`. This is not the open/free compound marker. Printed p.221 confirms `=ö` as a clitic conjunction between copulative members, optional in some cases. Printed p.224 explicitly adds word-final derivational `-a` to agent-noun compounds (`qwitqwitkara`, `(māɫ)hāɫunīšāndara)). Printed p.225 retains the tentative “apparently” analysis for final `-a` in `zuwān gwij(i)ra`.

**Correction:** WF11 now uses the source terminology “open/free compound”, explains its head + determiner order, distinguishes the open-compound marker, demonstrative particle and distributive repeated-word `=a` by host/function, and keeps internal `-a-`, conjunction `=ö` and final derivational `-a` apart. The rubric is operationalized around these distinct categories and preserves the tentative final-`a` analysis.

### WF12 — source criticism

WF12 remains answerable without change. Its expected answer asks for any two source-critical cautions and lists source-supported choices including Harsini-only scope, lexical attestation versus productivity, low-productivity/borrowed suffixes, secondary citations, uncertain segmentation/terminology and competing analyses of `bī-/bā-`. The item is a source-criticism checkpoint, not evidence of empirical assessment validation.

### Cross-artifact and release controls

- WF09–WF11 expected answers/marking were refined in the 12-item/24-point teacher blueprint; WF12 remained unchanged.
- V4.11 lesson draft and glossary V1.5 were not changed.
- The 18-question/26-point student copy and `lessons/index.json` were not changed.
- No corpus transcription PDF/WAV reinspection or listening, independent Harsini speaker/linguist review, learner pilot or psychometric validation was performed.
- All claims remain limited to Harsini of Harsin; do not generalize to all Laki varieties.
- No canonical lesson ID, learner release, production-data change, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 281. Course 2 WF01–WF12 cross-item rubric consistency QA — 2026-12-16

Created `laki/research-drafts/Course2_Harsini_WF01_WF12_CrossItem_Rubric_Consistency_QA_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniWF01WF12CrossItemRubricConsistencyQA`.

### Cross-item result

Reviewed all twelve items in the separate 12-item/24-point teacher blueprint for prompt, expected-answer and marking alignment, arithmetic, sequence coverage, repeated concepts and variety scope. The 24-point total is correct; the planning bands cover 0–24 without gaps or overlaps and remain unvalidated planning bands.

Three rubric gaps were clarified without changing prompts, item order, answers, point allocation or source transcription:

- **WF02:** require one source example for each of the two distinct functions of `-ī`.
- **WF05:** explicitly assess the `-gar/-čī` occupational/agent function and Turkish origin, and separately assess `-(a)vān`'s almost-unproductive status and secondary citation.
- **WF06:** require source-supported meanings/examples for all four named prefixes (`hām-`, `nā-`, `bī-`, `bā-`), while preserving the dual analysis of `bī-/bā-` and not inferring free alternation between `hām-` and borrowed-word `ham-`.

WF08's base `dür` and unresolved medial `-e-` are consistent with the V4.11 source-audit note. WF09–WF11 incorporate their prior item-level QA. Repeated examples/concepts across items are intentional and do not create a factual contradiction; teachers should avoid double-counting one response across separately administered items.

### Verification and limits

- Blueprint: only WF02, WF05 and WF06 marking lines changed; no prompt, expected answer, score or item order changed.
- The 18-question/26-point student copy, V4.11, glossary V1.5 and `lessons/index.json` remain unchanged.
- No corpus transcription PDF/WAV reinspection or listening, independent Harsini speaker/linguist review, learner pilot, inter-rater reliability study or psychometric validation was performed.
- All claims remain Harsini of Harsin only. The teacher blueprint is not a learner-ready Laki lesson or approved student assessment.
- No canonical lesson ID, learner release, production-data change, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 282. Course 2 Q13–Q18 key reconciliation and student-copy answer-leak repair — 2026-12-16

Re-audited the live teacher assessment bank and student copy against the Q13–Q18 parity record.

### Finding

The compact key list in the previous Q13–Q18 parity QA was stale and did not match the live teacher-bank answer table. The verified teacher keys are **Q13 C, Q14 D, Q15 A, Q16 B, Q17 C, Q18 D**. The teacher-bank rationale and distractor audit corroborate these positions. The previous parity QA's listed sequence (B, A, B, A, A, A) is superseded.

The student copy also inadvertently exposed the answer and rationale for Q15, Q16 and Q18. Those three answer/rationale blocks were removed from the student copy; all question stems and A–D options were preserved. The teacher answer key and rationales remain in the teacher bank.

### Verification and controls

- The updated parity QA now records the live key sequence and this correction.
- The student copy was edited only to remove the three exposed answer/rationale blocks; no stem, option, scoring or question order was changed.
- The teacher bank was not changed.
- The 12-item/24-point WF blueprint and its separate rubric QA remain independent from this 18-item/26-point assessment.
- No learner pilot, psychometric validation, independent Laki expert review or formal testing approval is claimed.
- Evidence remains Harsini of Harsin only.
- No canonical lesson ID, live `lessons/index.json` entry, production-data change, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 283. Course 2 full 18-item assessment copy parity and scoring QA — 2026-12-16

Created `laki/research-drafts/Course2_Harsini_Assessment_FullCopy_Parity_QA_v1_0_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2HarsiniAssessmentFullCopyParityQA`.

### Results

- Compared all fourteen multiple-choice items (Q1–Q8 and Q13–Q18): all four A–D options in each item match between student copy and teacher bank.
- Compared Q9–Q12: all four short-answer prompts match exactly.
- Teacher-only answer labels, rationales, item-specific three-point rubrics and marker guidance remain in the teacher bank, not the student copy.
- Full-text search of the student copy returned zero occurrences of `وەڵامی ڕاست`, `هۆکار:` and `وەڵامی چاوەڕوانکراو`. The Q15, Q16 and Q18 answer disclosure repair remains effective.
- Score arithmetic is consistent: Q1–Q8 = 8; Q9–Q12 = 12; Q13–Q18 = 6; total = 26.

No assessment copy text needed changing in this audit. This is a document-level parity and arithmetic PASS only. It does not establish item validity, learner comprehension, expert approval, reliability, psychometric validity or formal assessment readiness. Evidence remains Harsini of Harsin only.

No learner lesson, canonical lesson ID, `lessons/index.json`, production data, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 284. Course 2 Laki verbal particles cross-variety source audit — 2026-12-16

Created `laki/research-drafts/Course2_Laki_VerbalParticles_CrossVariety_SourceAudit_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2LakiVerbalParticlesCrossVarietySourceAudit`.

### Source and findings

Directly inspected Sara Bellelli's open-access 2022 chapter “Laki Verbal Particles,” pp.43–65, in *Studi di linguistica e filologia iranica / Studies in Iranian Linguistics and Philology*. The chapter documents four particles: `ör`, `ēr`, `(i)rā` and `ā`. Its main evidence is a small Kākāvandi Laki oral corpus, supplemented by Aleshtar materials, L-Ker. Harsin and Sarmāje-Hosseinkhāni examples, and lexicographic sources.

The audit separates each variety's examples, records the context-sensitive semantic ranges, distinguishes verbal `=PSTV` clitics from bound nominal `=PSTP` postpositions, and preserves the author's warning that the evidence is fragmentary and sometimes contradictory. It explicitly prevents Kākāvandi, Aleshtar and L-Ker. evidence from being collapsed into a single Harsini or universal-Laki paradigm.

A second relevant source was identified: Belelli 2024, “Laki Nominal Morphology in Historical and Comparative Perspective,” *Studia Iranica* 53(1):7–37, DOI 10.2143/SI.53.1.3295459. Only the abstract and publisher access page were inspected; the full article is behind subscriber/purchase access. No substantive claims from that article were added to the audit.

### Controls

This is a teacher-facing source audit, not a learner lesson. No new learner examples, paradigms, quizzes, lesson IDs or `lessons/index.json` entries were created. The chapter supplements the separate Harsini-specific complex-verbs and adpositions audits; it does not replace them. The 2022 source is not used to modify the Harsini word-formation lesson.

No production data, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 285. Course 2 — Belelli 2024 Laki nominal morphology: comparative-source access and evidence gate — 2026-12-16

Created `laki/research-drafts/Course2_Laki_NominalMorphology_2024_ComparativeSource_AccessAndEvidenceGate_QA_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2LakiNominalMorphology2024ComparativeSourceAccessQA`.

### Verified facts

The Peeters publisher record confirms Sara Belelli, “Laki Nominal Morphology in Historical and Comparative Perspective,” *Studia Iranica* 53(1), 2024, pp.7–37, DOI 10.2143/SI.53.1.3295459. Its abstract identifies a historical-comparative study of Laki nominal morphosyntax and explicitly frames possible shared retention, areal convergence and contact-induced change, with Southern Kurdish, Gorani-Hawrami and Northern Lori as neighbouring comparison areas.

### Access and attribution warning

The complete article was not retrieved. The Academia landing page exposes the abstract and a download control, but its accessible preview says unavailable; the PDF icon link resolves only to a generic icon asset. The page also aggregates unrelated abstracts, including a separate Češin Laki study and work on Silemani Kurdish, Boldaji Turkic and Iranian case marking. These are not part of Belelli's article and must not be attributed to it.

No suffix paradigms, examples, dialect distributions or historical claims were extracted from the 2024 paper. The existing Belelli 2021 Chapter 3 §3.1 baseline remains specifically Harsini of Harsin. Abstract-level relevance does not justify generalizing its forms to all Laki.

### Decision

PASS for bibliographic identity and abstract scope; HOLD for full comparative evidence. A detailed page-level comparison matrix is specified for use after full text access. No learner prose, quiz, canonical lesson ID or `lessons/index.json` entry was created. No production data, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 286. Course 2 — Laki nominal morphology across Harsin, Češin and Kuhdasht; Kakavandi evidence boundary — 2026-12-16

Created `laki/research-drafts/Course2_Laki_NominalMorphology_Harsin_Cesin_Kuhdasht_ComparativeEvidenceAudit_2026-12-16.md` and registered it in `laki/curriculum-status.json` as `course2LakiNominalMorphologyHarsinCesinKuhdashtComparativeEvidenceAudit`.

### New source evidence inspected

1. **Češin:** Mohammad Rasekh-Mahand (2024), “The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features,” *Gorani in its Historical and Linguistic Context*, pp.231–248, DOI 10.1515/9783111168852-007. The open chapter directly documents definiteness, indefiniteness, plural marking, noun linking, demonstrative =a and clitics. It reports that Češin indefinite markers are identical to those in Harsin, but its definite plural -ela/-la and its sampled absence of Ezafe differ from the Harsin description.
2. **Kuhdasht:** Sahar Taghipour (2021), “Definiteness in Laki: Its interaction with demonstratives and number,” *Canadian Journal of Linguistics* 66(4), pp.548–575, DOI 10.1017/cnj.2021.32. Footnote 1 explicitly identifies the dataset as Kuhdasht. Number placement differs between modified indefinite, anaphoric definite and deictic demonstrative DPs in the author's analysis.
3. **Kakavandi:** Mirdehghan & Moradkhani (2010), “Personal Pronouns in the Kakavandi Laki Dialect of Harsin,” *Iranian Studies* 43(4), pp.513–531, DOI 10.1080/00210862.2010.495569. Publisher abstract and citation inspected; full text not available. The evidence supports a narrow clitic/pronoun comparison, not a complete nominal inflection paradigm.

### Core result

The audit compares Harsini of Harsin, Češin and Kuhdasht feature-by-feature and explicitly labels the Kakavandi nominal evidence gap. It preserves the distinction between Kakavandi Laki and Harsini of Harsin rather than conflating them. It also distinguishes nominal -a/=a functions by source analysis and warns against transferring Taghipour's Kuhdasht DP analysis to other localities without evidence.

### Release decision

Comparative research audit complete; learner-release HOLD. No universal Laki noun paradigm is claimed. No learner-facing lesson, quiz, canonical lesson ID or `lessons/index.json` entry was created. No production data, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 287. Course 2 — Full-text comparative audit of Laki pronominal clitics: Kakavandi, Harsin and Češin — 2026-12-16

Created laki/research-drafts/Course2_Laki_PronominalClitics_Kakavandi_Harsin_Cesin_ComparativeAudit_2026-12-16.md and registered it in laki/curriculum-status.json as course2LakiPronominalCliticsKakavandiHarsinCesinAudit.

### New primary-source access

The full 2020 doctoral dissertation by Masoud Mohammadirad, *Pronominal clitics in Western Iranian languages: Description, mapping, and typological implications*, was retrieved and inspected, including Appendix 3 §8.3.1.6 on Laki Kakevandi, printed pp.377–383. This closes the previous evidence gap: Kakavandi is no longer represented only by the Cambridge article abstract. The comparison also rechecked Belelli (2021: 96–100) for Harsini of Harsin and Rasekh-Mahand (2024: 241–243) for Češin.

### Main findings

- The three clitic paradigms differ in their 3SG and 3PL forms. Kakavandi has 3SG =ē and 3PL =(ā)n/(a)n, often reduced to a monoconsonantal form; Harsini has 3SG =ī/=e [=y] with phonologically conditioned variants and 3PL =yān; Češin has 3SG =ē/=ey and 3PL =yān.
- All three sources document possessor and adpositional-complement functions, but the object and alignment functions differ.
- Kakavandi uses clitics for A-past agent indexing; the dissertation says this is the only listed function in which they are obligatory. Example (972) has māhī-a=m ‘I ate the fish’.
- Harsini clitics do not function as A-past markers in Belelli's account.
- Češin clitics mark objects but are not obligatory object-agreement markers; the variety uses verbal person endings in a predominantly accusative pattern. A dummy preposition ben is a host for object clitics in several examples and is described as a local development, not a general Laki rule.

### Decision

PASS for direct source evidence and the three-way comparative audit; HOLD for learner release. No universal Laki clitic paradigm is asserted. No learner lesson, quiz, answer key, canonical lesson ID or lessons/index.json entry was created. No production data, deployment, merge or main change was made. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 288. Course 2 — Kakavandi clitic placement and NP-level endocliticization audit — 2026-12-16

Created laki/research-drafts/Course2_Laki_KakavandiCliticPlacement_EndocliticAndAffixBoundaryAudit_2026-12-16.md and registered it as course2LakiKakavandiCliticPlacementEndocliticAudit.

### Verified findings

- Mohammadirad (2020) classifies Kakavandi clitic placement as VP-based, while noting that 3SG =ē has reached the endpoint of rightward drift and is grammaticalized on the verb.
- The dissertation's p.129 example (201), kor=m-ē ‘I saw a boy’, places the A-past clitic between the noun and following indefinite marker. The author leaves the morphophonological status of that marker as clitic vs affix unresolved.
- The contrast kor-a=m ‘I saw the boy’ places the clitic after the definite suffix. The source describes the former as NP-level endocliticization.
- The clitic's A-past function and its phonological placement within the NP are distinct analytical dimensions.

### Evidence boundary

The dissertation has separate Kakavandi subsections for restrictions on multiple cliticization (p.382) and clitic-affix sequences (p.383). The available extracted text was not sufficient to verify their full examples and rules. No universal cluster order, one-clitic-per-domain rule, or verbal clitic-affix template has been invented. This is an open extraction task, not evidence of absence.

### Decision

PASS for VP-domain classification and the noun/indefinite vs noun/definite placement contrast. HOLD for multiple-clitic restrictions and clitic-affix templates pending full-text extraction. No learner lesson, quiz, canonical lesson ID, production data or lessons/index.json entry changed. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 289. Course 2 — Full-text completion of Kakavandi multiple-clitic and clitic–affix audit — 2026-12-16

Created laki/research-drafts/Course2_Laki_Kakavandi_MultipleCliticization_CliticAffixSequences_FullTextAudit_2026-12-16.md and registered it as course2LakiKakavandiMultipleCliticizationCliticAffixAudit.

### Full-source findings

The exact dissertation sections §8.3.1.6.4–.5 (printed pp.382–384), examples (996)–(1006), and Table 52 were extracted directly from Mohammadirad (2020).

- Present tense: two or more clitics may occur in one VP, but do not form a clitic sequence/cluster; example (996) has recipient =it and object =ē on separate hosts.
- Past transitive: A-past is obligatorily indexed by a clitic; non-subject arguments O/R/POS are indexed by verbal affix PMs. Examples (997)–(1002) show the split across distinct hosts.
- Table 52 Vaff PMs: 1SG -m / 1PL -īm/-īmin; 2SG -īn / 2PL -īn/-inān; 3SG -ē/-Ø / 3PL -in. Source alternatives and zero retained.
- Present tense clitic-affix sequences: object clitic and 3SG adpositional-complement clitic follow the Vaff PM, examples (1003)–(1004).
- Past tense: same linear Vaff=clitic order, but Vaff marks O (or in the stated 3SG A-past context R) while the clitic marks A-past, examples (1005)–(1006).

### Earlier evidence boundary resolved

The open extraction item recorded in §288 is now resolved by this full-text audit. This does not imply that the entire Kakevandi clitic system is universally categorical; it remains a bounded fieldwork dataset. No rule is transferred to Harsini or other Laki varieties.

### Decision

PASS for direct source extraction of both requested subsections. HOLD for learner release pending independent variety-specific review and pedagogical adaptation. No lesson, quiz, canonical lesson ID, production data or lessons/index.json entry changed. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 290. Course 2 — Cross-variety clitic placement and alignment synthesis — 2026-12-16

Created laki/research-drafts/Course2_Laki_CliticPlacement_Alignment_CrossVarietyComparison_Kakavandi_Harsin_Cesin_2026-12-16.md and registered it as course2LakiCliticPlacementAlignmentCrossVarietyComparison.

### Comparative result

A source-grounded synthesis was completed across Mohammadirad (2020) for Kakavandi/Kakevandi, Belelli (2021) for Harsini of Harsin, and Rasekh-Mahand (2024) for Češin.

- Possession and adpositional-complement clitics are attested in all three descriptions, but host distributions and allomorphy differ.
- Kakavandi A-past clitic indexing is a diagnostic difference: the source describes it as obligatory for A-past NPs, with non-subject O/R/POS indexed by verbal person affixes. This is not the Harsini or Češin clitic analysis.
- Kakavandi has VP-based placement, NP-level endocliticization, a special 3SG =ē and tense-sensitive Vaff=clitic sequences.
- Harsini has its own phonological allomorphy (=im/=m, =it/=t, 3SG =ī/=e/=y) and does not use clitics for A-past indexing in Belelli's account.
- Češin has non-obligatory object clitics, experiencer uses and the distinctive dummy-preposition host ben in the reported examples; these are not general Laki rules.

### Decision

PASS for a bounded three-variety comparative research synthesis. HOLD for learner release pending independent Laki linguistic review and pedagogical adaptation. No blended Laki paradigm is proposed; no lesson, quiz, canonical lesson ID, production data or lessons/index.json entry changed. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 291. Course 2 — Pronominal clitics instructional blueprint — 2026-12-16

Created laki/research-drafts/Course2_Laki_PronominalClitics_InstructionalBlueprint_VarietySeparated_v1_0_2026-12-16.md and registered `course2LakiPronominalCliticsInstructionalBlueprint`.

### Pedagogical design

A short unit structure was drafted with:
- shared terminology (clitic, host, possessor, O, R, A-past, verbal person affix);
- three independent case studies: Kakavandi/Kakevandi, Harsini of Harsin, and Češin;
- a contrastive matrix focused on function, host placement and tense-sensitive alignment;
- a proposed 16-mark assessment blueprint with source-attribution requirements;
- release gates for independent linguistic review, speaker review, complete learner-facing Laki prose, teacher/student parity and canonical lesson-sequence approval.

### Decision

Pedagogical structure PASS; learner release HOLD. No canonical lesson ID assigned. No Laki learner lesson or quiz published. No production data or `lessons/index.json` changed. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 292. Course 2 — Pronominal clitics assessment scoring and answerability QA — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_AssessmentBlueprint_ScoringRubric_QA_v1_0_2026-12-16.md` and registered `course2LakiPronominalCliticsAssessmentScoringRubricQA`.

### QA result

The 16-mark plan was made operational:
- Part A terminology: four items × 1 mark = 4.
- Part B source interpretation: three examples × 2 marks = 6. Each example scores 1 for variety/form/host and 1 for function/tense/qualification.
- Part C contrastive reasoning: three prompts × 2 marks = 6, with explicit 0/1/2 scoring anchors.
- Total: 16 marks; arithmetic reconciles.

### Answerability and release controls

- One exact page-verified example per variety is still required; none was invented or inserted by this QA.
- Preserve transcription, segmentation, gloss, translation, example number and printed page.
- A correct form assigned to the wrong variety cannot receive full credit.
- Teacher key and student copy must remain separate; parity and answer-leakage QA is required after both exist.
- No pilot or psychometric validity is claimed.

### Decision

PASS for scoring arithmetic and rubric allocation. HOLD for actual learner items and release pending page-level example verification, independent variety-specific linguistic review, full learner-facing Laki prose and course-sequence approval. No canonical lesson ID, student assessment, `lessons/index.json`, production data, merge or deployment changed. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 293. Course 2 — Pronominal clitics: three-variety assessment example selection — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_ThreeVariety_AssessmentExampleSelection_QA_v1_0_2026-12-16.md` and registered `course2LakiPronominalCliticsThreeVarietyAssessmentExampleSelectionQA`.

### Selected source examples

- **Kakavandi/Kakevandi:** Mohammadirad (2020), Appendix 3 §8.3.1.6, printed p.378, example (972), `māhī-a=m`; 1SG A-past clitic attached to the definite object NP. The source locator and analysis are recorded in the existing full-text comparative audit; an independent page-level recheck remains a release gate.
- **Harsini of Harsin:** Belelli (2021), §3.3.2, printed pp.97–98, example (107), `bin=ī`; 3SG adpositional-complement clitic hosted by the preposition `bin`. The source also qualifies the 3SG allomorphy as unresolved.
- **Češin:** Rasekh-Mahand (2024), printed pp.242–243, example (30), `ben=et`; 2SG object clitic hosted by dummy preposition `ben`. The author describes this as an independent development apparently not observed in Harsin or other regional Laki dialects.

### QA decision

PASS for a bounded set of source-attested examples and contrastive coverage. The three examples represent different functions and hosts; they must not be used to imply one shared paradigm. The proposed 2-mark-per-example scoring anchor is specified.

HOLD for learner release pending independent verification of the Kakavandi printed-page example, independent variety-specific linguistic review, speaker review where feasible, full learner-facing Laki prose and final course-sequence approval. No student assessment, answer key, canonical lesson ID, `lessons/index.json`, production data, merge or deployment changed. PR #144 remains Draft/open/unmerged.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 294. Course 2 — Pronominal clitics: student/teacher source-interpretation parity QA — 2026-12-16

Created the separate student draft, teacher key and parity record:
- `laki/research-drafts/Course2_Laki_PronominalClitics_Assessment_StudentDraft_SourceInterpretation_v1_0_2026-12-16.md`
- `laki/research-drafts/Course2_Laki_PronominalClitics_Assessment_TeacherKey_SourceInterpretation_v1_0_2026-12-16.md`
- `laki/research-drafts/Course2_Laki_PronominalClitics_StudentTeacher_SourceInterpretation_Parity_QA_v1_0_2026-12-16.md`

### Results

- Q1 Kakavandi, Q2 Harsini and Q3 Češin student prompts correspond to the respective teacher-key explanations.
- All three source example numbers and printed locators are present.
- Student draft contains no teacher-only answer blocks or scoring commentary.
- Three items × 2 marks = 6 marks.
- The Kakavandi example was independently rechecked against the accessible thesis text: Mohammadirad (2020), printed p.378, example (972), `min māhī-a=m hwārd`; the clitic is glossed 1SG:A and attaches to the definite object NP. Do not confuse host with grammatical function.
- Harsini example (107) is printed pp.97–98 in Belelli (2021); `=ī` attaches to `bin` and is glossed BP.3SG. The source retains uncertainty over `=ī/=e` alternation.
- Češin example (30) is printed p.243 in Rasekh-Mahand (2024); `ben=et` is the dummy-preposition host plus 2SG object clitic.

### Decision

PASS for internal student/teacher draft parity and answer-leakage checks. HOLD for learner release pending independent Laki linguistic review, speaker review where feasible, and review of learner-facing wording. This is only the 6-mark source-interpretation subsection, not the complete 16-mark assessment. No canonical lesson, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 295. Course 2 — Full 16-mark pronominal-clitics assessment draft — 2026-12-16

Created a complete student assessment draft and a separate teacher key:
- `laki/research-drafts/Course2_Laki_PronominalClitics_Assessment_StudentDraft_Full16Marks_v1_0_2026-12-16.md`
- `laki/research-drafts/Course2_Laki_PronominalClitics_Assessment_TeacherKey_Full16Marks_v1_0_2026-12-16.md`
- `laki/research-drafts/Course2_Laki_PronominalClitics_Full16Mark_Assessment_StudentTeacher_Parity_QA_v1_0_2026-12-16.md`

### Assessment structure

- Part A — terminology: 4 marks.
- Part B — three source examples (Kakavandi/Kakevandi, Harsini of Harsin, Češin): 6 marks.
- Part C — contrastive reasoning using supplied evidence cards: 6 marks.
- Total: 16 marks.

### QA results

- 4+6+6 arithmetic and total 16 verified.
- Each source example aligns with its teacher-key host/function answer.
- Evidence cards and contrastive scoring anchors are present.
- Student draft contains no teacher-only answer/rejection/moderation blocks.
- PASS for internal structural parity and answerability review.
- HOLD for independent linguistic review, speaker review where feasible, and learner release; no pilot or psychometric validity claimed.

No canonical lesson ID, course catalogue, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 296. Course 2 — Pronominal clitics: terminology and gloss-key source audit — 2026-12-16

Rechecked the terminology in Part A of the full 16-mark assessment against Mohammadirad (2020), Chapter 1, printed p.29 and footnote 21. Corrected the teacher key's overgeneralized A definition and imprecise R definition; the student prompt now names Mohammadirad's glossing convention.

Source-specific labels:
- A = subject of past transitive constructions.
- O = direct object.
- R = complement of an adposition / non-flagged indirect object.
- The same labels are also used when the relevant functions are expressed by verbal-affix person markers (footnote 21).

The general clitic definition is attributed to Crystal (2008:80), as quoted in Mohammadirad (2020). The exact source locators are recorded in the teacher key and the audit note.

QA PASS for the terminology correction and source locator. Learner release remains HOLD pending independent variety-specific linguistic review, speaker review where feasible, and learner validation. No lesson catalogue, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 297. Course 2 — Pronominal clitics: tense, host and function alignment QA — 2026-12-16

Reconciled the student assessment, teacher key, instructional blueprint and earlier example-selection rubric.

### Corrections
- Expanded student evidence card C3 to state the documented Kakavandi/Kakevandi present vs past-transitive Vaff=clitic role contrast explicitly.
- Aligned teacher C3 scoring anchors with that evidence.
- Harmonized A/O/R definitions in the instructional blueprint with Mohammadirad (2020:29 and n.21).
- Clarified Part B scoring: 1 mark for host and 1 for function/person; variety is given in the heading, while variety qualification is addressed in Part C.
- Updated the older example-selection rubric to match the actual 16-mark assessment.

### QA result
PASS for internal consistency, answerability and arithmetic (4+6+6=16). HOLD for independent source-page verification, variety-specific specialist review, speaker review where feasible, and learner piloting. This does not constitute learner-release approval.

No canonical lesson ID, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 298. Three-variety clitic assessment — source transcription, gloss and translation audit — 2026-12-16

Checked the three Part B examples against primary source text:
- Kakavandi/Kakevandi: Mohammadirad (2020), p.378, example (972); `=m` attaches to the definite object NP but indexes 1SG:A-past.
- Harsini of Harsin: Belelli (2021), pp.97–98, example (107); `=ī` attaches to `bin` and is a 3SG bound adpositional complement; the =ī/=e alternation remains unresolved.
- Češin: Rasekh-Mahand (2024), pp.242–243, example (30); `=et` attaches to dummy `ben` but functions as a 2SG direct-object clitic.

Corrected the student draft's Češin gloss capitalization from `PREP=2SG see.PST-1SG` to the source's exact lowercase `prep=2sg see.pst-1sg`. Source transcription, gloss, translation and printed locator checks PASS. Independent specialist review, speaker review where feasible, full learner-facing Laki prose and piloting remain HOLD.

No canonical lesson ID, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 299. Harsini A-past source disagreement — assessment correction — 2026-12-16

Identified a substantive disagreement in the source record:
- Mohammadirad (2020), Figure 17 p.162, maps Laki Harsini among varieties with obligatory clitic A-past indexing.
- The same thesis, Figure 24 p.184, classifies LakH among varieties using verbal inflection for A-past.
- Rasekh-Mahand (2024), pp.241–242, explicitly says Harsini clitics do not perform A-past marking, citing Belelli (2021). Belelli §3.3.2 pp.96–100 lists bound-pronoun functions but does not list A-past.

Corrected the student C1 evidence card and question so learners identify the source disagreement rather than being required to give an unsupported single yes/no answer. Updated the teacher rubric, instructional blueprint, comparison matrix, example-selection QA, and source locators. Created:
`laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_APast_SourceDisagreement_QA_v1_0_2026-12-16.md`

QA PASS for transparent representation of the discrepancy. HOLD for specialist resolution of the underlying Harsini evidence, speaker review where feasible, and learner piloting. No canonical lesson ID, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 300. Harsini A-past — dedicated appendix verification and assessment correction — 2026-12-16

Continued the §299 investigation into Mohammadirad (2020)'s full dissertation and located the dedicated Harsini entry:
- Appendix 3 §8.3.1.7.2, printed p.384, explicitly states that A-past clitic indexing is absent in Laki Harsini.
- §8.3.1.7.5, printed p.387, examples (1022)–(1023), shows A indexed by verbal-affix morphology and O by clitics in both present and past examples.
- Figure 24 p.184 and Chapter 5 §5.5.1 p.234 n.87 support the same classification.
- Rasekh-Mahand (2024), pp.241–242, independently says Harsini clitics do not index A-past.
- Figure 17 p.162 appears inconsistent with this detailed analysis. Its cause is not established; it is retained as a map-level discrepancy, not treated as stronger than the dedicated dialect description.

Revised the 16-mark student assessment C1, teacher rubric, instructional blueprint, comparison matrix and example-selection QA. The earlier §299 QA now records the supported dialect conclusion and residual map inconsistency.

Decision: PASS for source-grounded Harsini classification; HOLD for explanation of Figure 17 discrepancy, independent specialist review, speaker review where feasible, and learner release. No canonical lesson ID, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 301. Vaff=clitic cross-variety role assignment — student/teacher QA — 2026-12-16

Audited the same verbal-affix-followed-by-clitic order across Kakavandi/Kakevandi and Harsini:
- Kakavandi present examples (1003)–(1004): Vaff indexes A; clitic indexes O or 3SG:R.
- Kakavandi past examples (1005)–(1006): Vaff indexes O or R; clitic indexes A-past.
- Harsini examples (1022)–(1023), in present and past: Vaff indexes A; clitic indexes O. This agrees with the detailed Harsini statement that A-past clitic indexing is absent.

Updated student C3 to require comparison across both varieties; updated teacher C3 rubric and source locators; corrected the cross-variety synthesis and full-text sequence audit. Created:
`laki/research-drafts/Course2_Laki_PronominalClitics_VaffClitic_CrossVariety_RoleAssignment_QA_v1_0_2026-12-16.md`

Decision: PASS for source alignment and student/teacher assessment alignment. Learner-release HOLD remains pending independent variety-specific linguistic review, speaker review where feasible, full learner-facing Laki prose and piloting. No canonical lesson ID, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 302. Harsini clitic evidence provenance and corpus-status QA — 2026-12-16

Audited the data-provenance boundary for the Harsini clitic-affix examples used in the three-variety assessment. Mohammadirad (2020), Chapter 1, Table 2 and its corpus description, states that natural data were not compiled for Laki Harsini; the thesis relies mainly on published sources and/or elicited data for Harsini. This broad statement does not identify the individual provenance of examples (1022)–(1023), so their exact published/elicited pathway remains unverified.

Added a provenance caution to the student C3 evidence card and a matching moderation instruction to the teacher key. The grammatical role assignments in the examples were not changed. Created:
`laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_EvidenceProvenance_QA_v1_0_2026-12-16.md`

Decision: PASS for adding the dissertation-level corpus limitation; HOLD for the individual provenance of examples (1022)–(1023), independent variety-specific review, full learner-facing Laki prose and learner piloting. No canonical lesson ID, `lessons/index.json`, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 303. Harsini clitic examples (1022)–(1023): source-tag follow-up — 2026-12-16

Reopened the thesis source through the author's hosted full-text copy. Confirmed the Harsini subsection says its material was collected during August 2017 fieldwork and supplemented by Belelli (2016). More specifically, both clitic-affix examples (1022) and (1023) in §8.3.1.7.5, p.387, carry the source tag `EL[LakH]`.

Chapter 1 §1.5, pp.30–32, distinguishes natural data, elicitation tasks and published sources, and states that no natural corpus data were compiled for Harsini. The available abbreviation list does not explicitly expand `EL`; therefore the tag is consistent with an elicitation-source label, but the exact task behind each example remains unverified. Corrected the student evidence card, teacher moderation control and §302 provenance QA to preserve this distinction.

Decision: PASS for confirming the example-level `EL[LakH]` source tag and excluding natural-corpus attribution; HOLD for the exact expansion/task provenance and learner release. No source form, gloss, translation or example locator changed. No live lesson index, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 304. Harsini CG picture-story source-tag clarification — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_PictureStory_SourceTag_QA_v1_0_2026-12-16.md`.

Mohammadirad (2020), Chapter 1 §1.5.2.1, Table 3, p.38, explicitly defines **CG** as the **Chore girl** picture-story task and places the picture stories within elicitation methodology. Thus a Harsini example tagged `CG[LakH]` is a picture-story elicitation item, not a published-grammar citation. This must remain distinct from the separate Belelli (2016) supplementary-source channel and from `EL[LakH]` tags whose abbreviation is not explicitly expanded in the available list.

Cross-checked a similar Harsini sentence in Belelli (2021), examples (210) p.118 and (259) p.138, text locator `[1:68]`. This establishes an independently corpus-attested sentence in Belelli’s book but does not prove token identity with any Mohammadirad CG-tagged example. Full example-by-example crosswalk remains partial.

No student/teacher assessment wording or source transcription was changed because the assessed Harsini examples (1022)–(1023) carry `EL[LakH]`, not `CG[LakH]`. No live lesson index, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 305. Harsini clitic examples: CG and published-source crosswalk — 2026-12-16

Updated `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_PictureStory_SourceTag_QA_v1_0_2026-12-16.md` with an item-by-item audit of the full Appendix 3 §8.3.1.7 section.

The audit establishes that only (1007) and (1017) carry the tag `CG[LakH]`; both are Chore girl picture-story elicitation items. No exact matching token was located for either in the searchable text of Belelli’s 2021 book/corpus, but this limited search does not prove that no related 2016 source item exists.

Examples (1012), (1016) and (1020) are **not CG-tagged**. Mohammadirad explicitly attributes them to Belelli (2016:225, 225, 186), respectively. Corresponding material is located in Belelli (2021): Text 1 [1:63], printed p.354; Text 1 [1:68], also examples (210) p.118 and (259) p.138; and Text 4 [4:124], printed p.294. Source-specific spelling/segmentation differences are preserved and not normalized.

This corrects the earlier broad “crosswalk partial” note: the three explicitly published-source items are cross-referenced; only the two CG-tagged elicitation examples lack a located 2021 corpus counterpart. No assessment transcription or learner-facing content was changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 306. Harsini EL source-tag and elicitation provenance audit — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_EL_Elicitation_SourceTag_QA_v1_0_2026-12-16.md`.

The full Harsini Appendix 3 §8.3.1.7 inventory contains nine `EL[LakH]` examples: (1008), (1009), (1011), (1013), (1014), (1018), (1021), (1022), and (1023). Chapter 1 §1.5.2, pp.37–45, defines three elicitation streams—picture-story narration, filling-the-gap situations, and conjugation tables—and explains their self-production/translation methods. Together with the Harsini appendix introduction describing August 2017 fieldwork, this strongly supports an elicitation-related interpretation of the EL tag.

However, EL is not explicitly expanded in the thesis abbreviation list (pp. XI–XIII), and the appendix does not map each of the nine examples to a particular elicitation task. Therefore the exact code expansion and item-level task assignment remain HOLD. Do not equate EL with CG, assign the examples to a specific task, or treat them as natural corpus tokens or Belelli quotations. The numbers appearing after some tags in extracted text are not interpreted as task IDs without direct typographic/database evidence.

No student/teacher assessment wording or example transcription was changed. No live lesson index, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 307. Harsini EL numeric locators mapped to filling-the-gap items — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_EL_FillingGap_ItemNumber_Crosswalk_QA_v1_0_2026-12-16.md` and updated the EL source-tag QA. The nine `EL[LakH]` examples carry numeric locators 64, 37, 78, 73, 68, 36, 75, 67 and 44. All nine map to the corresponding numbered speech situations in Appendix 2 §8.2.1, pp.332–341. Chapter 1 §1.5.2.2, pp.41–44, describes the 80-item filling-the-gap task and explicitly refers to database situation numbers. Thus exact task provenance is now PASS: all nine examples are outputs associated with filling-the-gap elicitation; the numerals are item IDs, not footnotes. EL itself remains formally unexpanded in the abbreviation list. Example (1013)/item 73 has a small source translation/context discrepancy (“Bring it” vs. “bring him”), retained without normalization. Learner release remains HOLD pending independent linguistic review, complete Laki teaching prose and piloting. No assessment text, live lesson index, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 308. Harsini CG locators mapped to Chore Girl storyboard items — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_ChoreGirl_StoryboardLocator_Crosswalk_QA_v1_0_2026-12-16.md` and updated the CG source-tag QA. The two CG[LakH] examples map directly to the official TFS Chore Girl storyboard: (1007) `dūs-al=ī hāt-in`, “Her friends came over,” locator 6 → storyboard item 6 (“At 2pm her friends come over again and ask if she can come out to play”); (1017) `ya Marī-a ow=š dā-a-s=ē`, “This is Mary, and that is her mother,” locator 1 → storyboard item 1 (“This is Mary and her mother”). The numbers are storyboard item locators, not footnotes. Matches are at event/referent level, not verbatim translation pairs. Both CG examples are now crosswalked to their elicitation prompts. Learner release remains HOLD pending independent linguistic review, complete Laki teaching prose and piloting. No assessment text, live lesson index, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 309. Harsini Chore Girl target-design versus clitic-evidence audit — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_TargetDesign_vs_CliticEvidence_QA_v1_0_2026-12-16.md`. The official Chore Girl storyboard targets deontic possibility (permission), circumstantial possibility (ability), deontic necessity (obligation), and modality/negation interactions. However, the two Harsini CG-tagged tokens already mapped in §308 are not themselves modal evidence: (1007), “Her friends came over” (item 6), is used for 3SG possessor indexing on `dūs-al`; (1017), “This is Mary, and that is her mother” (item 1), is used for clitic placement and possessor indexing. Crucially, (1017)'s gloss distinguishes `ow=š` = `3SG=ADD` from final `=ē` = `3SG:POS`; do not misidentify `=š` as possessive. These selected tokens do not establish the presence or absence of modal forms in the complete retelling. Updated the CG source-tag QA and evidence-provenance QA. Learner release remains HOLD; no assessment, live lesson content, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 309.1. Chore Girl item 6 context qualification — 2026-12-16

Refined the §309 interpretation after checking the official storyboard's complete item text and target notes. Item 6 is listed as a possible permission and ability context: friends come over and ask whether Mary can come out to play. Harsini example (1007), “Her friends came over,” matches only the arrival event and does not encode the embedded modal request. The correct conclusion is therefore not that item 6 is non-modal as a whole, but that the selected clause (1007) is non-modal within a potentially modal-elicitation context. The Appendix 3 excerpt cannot tell us whether the speaker produced a modal response elsewhere in the full retelling. Updated the dedicated QA and both provenance notes; no assessment or live lesson text changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 310. Independent Harsini modality inventory and Chore Girl evidence boundary — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_Modality_IndependentGrammarInventory_QA_v1_0_2026-12-16.md`. Belelli (2021), §3.13.13, printed pp.191–193, examples (390)–(403), documents Harsini forms for obligation/necessity (`bāad/bās`, fixed `me`), possibility (`šāad`, impersonal `bīn`), capability (`tünis(t)-` and `bīn`), volition (`xā-`, `eyt-/e-`, `xās(t)-`) and letting/permission (`bīlā` / `hīšt-`). Negative examples (394), “Dolls can’t eat,” and (396), “cannot kill this dragon,” show negative modal constructions. This confirms variety-level modal resources relevant to the TFS Chore Girl semantic domains, but these examples are independent Belelli grammar/text data, not Chore Girl responses. They do not establish which forms the Chore Girl consultant used. The two CG-tagged clitic tokens (1007) and (1017) remain non-modal examples selected for clitic analysis. Learner release and full Chore Girl response attribution remain HOLD; no assessment or live lesson content changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 311. Harsini Chore Girl full-response record retrieval boundary — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_ResponseRecord_Availability_QA_v1_0_2026-12-16.md`. The thesis describes the picture-story elicitation method, lists Chore Girl, and identifies Harsini clitic fieldwork in August 2017; the inspected Harsini Appendix 3 section publishes only two `CG[LakH]` examples, (1007) and (1017), not a full retelling transcript. Mohammadirad explicitly states that natural data were not compiled for Harsini. Belelli's public Harsin corpus record describes a distinct dataset of seven texts recorded in Jan–Feb 2014. The complete Chore Girl response is therefore not located in the publicly inspected materials; its existence in private research files or another archive remains unknown. The next evidence needed is an authorized 2017 recording, transcript, notebook or item-level response sheet. Do not infer that no modal response occurred. Learner release remains HOLD; no assessment or live lesson changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**



## 312. Full Chore Girl storyboard semantic-target crosswalk — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_FullStoryboard_SemanticTarget_Crosswalk_QA_v1_0_2026-12-16.md`. Checked the complete official TFS Working Group (2011) Chore Girl Version 1.0 page, including its 19 numbered story-text items, instructions, goals and notes. Recorded the source-defined target sets: permission (2,3,4,6,7,9,10,13,18); ability (3,4,6,7,9,10,19); obligation (4,7,10); modality/negation (2,4,7,10,19). Kept additional embedded-speech (2,18), embedded yes-no-question (3,18) and contrasting “but” (15) targets separate. Updated the Chore Girl target/token QA, response-record availability QA, independent Harsini modality inventory QA and evidence provenance QA. This is an elicitation-design crosswalk, not a response transcript. Example (1007) remains non-modal evidence for friends' arrival in potentially modal-targeted item 6. Full Harsini response attribution and learner release remain HOLD. No learner assessment, source transcription, live lesson index, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 313. Harsini Chore Girl elicitation-protocol reconciliation — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_ElicitationProtocol_Reconciliation_QA_v1_0_2026-12-16.md`. Distinguished the official TFS whole-story English-explanation instructions from Mohammadirad (2020) §1.5.2.1's actual picture-story procedure: Persian-subtitled version first, then the same subtitle-less picture sequence, a 2–3 minute pause, and a self-produced retelling in the speaker's language. Table 3 lists Chore Girl as CG/TFS Working Group (2011b). The thesis places Harsini in its first 2017 fieldwork and reports two CG[LakH] examples, but does not establish the exact session date or publish the complete retelling. It also says no natural data were compiled for Harsini; the CG examples are elicitation data. Do not equate the TFS ideal protocol with the adapted thesis procedure or infer a complete response from the two selected clitic examples. Response-level modality and learner release remain HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 314. Harsini Chore Girl token and speaker-attribution audit — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_TokenSpeakerAttribution_Audit_QA_v1_0_2026-12-16.md`. Rechecked Appendix 3 §8.3.1.7.2–.3: the inspected Harsini section has two explicit `CG[LakH]` tokens, (1007) on printed p.384 with item locator 6 and (1017) on p.385 with locator 1. Preserved source forms, glosses and translations. In (1017), `ow=š` is `3SG=ADD`, while final `=ē` is `3SG:POS`; they are not interchangeable. Neither token is a modal response. The thesis's general statement that at least three native speakers (rarely two) were interviewed per language does not identify the speaker/session for either token or prove that both came from the same retelling. Harsini fieldwork is dated generally to August 2017, not to an exact CG session. Full retelling and response-level modality remain HOLD. No learner assessment, source text, live lesson, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 315. Harsini Chore Girl public data discoverability audit — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_PublicDataDiscoverability_Audit_QA_v1_0_2026-12-16.md`. Checked Mohammadirad's current public Data page and archived collections. It lists research datasets for subject agreement, person/number syncretism, lenition, proclitics, predicative possession, dative marking and instrument/companion; its archived audio collections are Hewramî recordings. The Proclitics resource is based on thesis appendix paradigms/examples, not a full Harsini Chore Girl response transcript. No separate public 2017 Harsini CG recording, item-level transcript or speaker/session metadata was listed. This is only a public discoverability result; private, offline or unpublished records may exist. The full response remains HOLD and no modal response is inferred. No learner assessment, source examples, live index, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 316. Harsini Chore Girl speaker/task sampling attribution constraint — 2026-12-16

Created `laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_SpeakerTaskSampling_Attribution_Constraint_QA_v1_0_2026-12-16.md`. Rechecked Mohammadirad (2020) §1.5.2, p.37: at least three native speakers per language; the first informant completed all three task types, while the next two completed either one task or a random combination. This does not identify which Harsini speaker narrated which picture stories. The two CG[LakH] tokens (1007) and (1017) carry no speaker/session ID or story-completion matrix. The public Proclitics page exposes thesis-derived paradigms and numbered examples, not per-informant/task metadata or raw Harsini CG media. Therefore neither token can be assigned to a specific informant or complete retelling. Added a minimal evidence-request specification; no request was sent. Full response and learner release remain HOLD. No live lesson, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 317. Harsini CG vs. independent Belelli corpus identity boundary — 2026-12-16

Created laki/research-drafts/Course2_Laki_PronominalClitics_Harsini_CG_SeparateCorpus_IdentityBoundary_QA_v1_0_2026-12-16.md. Verified the University of Bamberg open corpus: seven Harsini connected-speech texts, WAV plus PDF, recorded 10 Jan–27 Feb 2014. Belelli's Text 1 identifies its own main consultant M.G., secondary speaker S.S. and a third brief speaker; those initials and session details are specific to this 2014 corpus. The book separately describes two DoBeS conversations, one from Sarmāj-e Hosseinkhāni and one Pāyravand. No crosswalk links any of these speakers or recordings to Mohammadirad's CG[LakH] examples (1007)/(1017). The corpus is useful for independent Harsini grammar checks but is not a substitute Chore Girl response or evidence of its 2017 modality answers. Full CG response and learner release remain HOLD. No source example, live lesson, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 318. Belelli 2014 Harsini corpus clitic evidence micro-audit — 2026-12-16

Created laki/research-drafts/Course2_Laki_Harsini_Belelli2014_CorpusToken_CliticEvidence_MicroAudit_QA_v1_0_2026-12-16.md. Audited source-located tokens in Belelli (2021): corpus examples (294)/(295) [7:12]/[7:10] for =ö conjunction; examples (20)–(23) [1:120], [6:168], [2:24], [2:76] for unstable short /i/ in pronominal clitics/person markers/verbal forms. Example (296) with =īš is explicitly [laki_conv_1], a separate DoBeS conversation, not one of the seven 2014 texts. Kept =ö, =īš, BP clitics, direct marker and copula as distinct categories; preserved original transcription/gloss. No audio segment was downloaded/listened to, so phonetic validation remains HOLD. These Harsini tokens do not answer Chore Girl modality questions. No learner content, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 319. Belelli Harsini corpus conjunction and locator audit — 2026-12-16

Created `laki/research-drafts/Course2_Laki_Harsini_Belelli2014_CorpusConjunctions_SourceLocator_Audit_QA_v1_0_2026-12-16.md`. Audited Belelli (2021) §3.12, printed pp.143–144, examples (294)–(300). The numeric locators (294), (295), (297), (300) identify Texts 7, 7, 1 and 5 in the seven-text corpus; examples (296), (298), (299) explicitly belong to the separate DoBeS conversation `laki_conv_1`. Kept clitic conjunction `=ö`, additive `=īš`, paired forms `(h)am …(=ö) (h)am`, `či …(=ö) či`, `na …(=ö) na`, and disjunctive `yā …(=ö) yā` distinct. Audio alignment, cross-variety generalization and learner release remain HOLD. No learner content, main branch, production data, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 320. Belelli Harsini 3SG bound-pronoun allomorphy audit — 2026-12-16

Created `laki/research-drafts/Course2_Laki_Harsini_3SG_BoundPronoun_Allomorphy_Audit_QA_v1_0_2026-12-16.md`. Audited Belelli (2021) §3.3.2, printed pp.97–98: after consonants the 3SG bound pronoun has attested `=ī` and `=e` variants; after /ā/ it is normally `=y`; after /a/ `=e` supersedes the final vowel; after other vowels `=e` is not reported to change. Preserved examples (107)–(110) and locators [6:72], [2:102], [1:79], [2:45]. Explicitly separated BP from clitic copula `=as`, directional/indicative `=a`, and additive `=īš`. The proposed gender explanation for post-consonantal variants remains unresolved. Audio alignment, cross-variety generalization and learner release remain HOLD. No learner content, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 321. Belelli Harsini clitic copula vs bound pronoun audit — 2026-12-16

Created `laki/research-drafts/Course2_Laki_Harsini_CliticCopula_vs_BoundPronoun_Audit_QA_v1_0_2026-12-16.md`. Audited Belelli §3.13.11.1, pp.179–180: present clitic copula paradigm by person; 3SG `=sa` is attested after /a/, while `=ya` after /ā/ remains explicitly tentative and lacks conclusive examples. Example (356) [5:13] and (357) [2:106] preserve `=sa` and `=as` as 3SG copulas. In (357), final `=e` is the bound personal pronoun, not another copula. Also separated present copula main-predicate use, perfect auxiliary, past clitic copula in the pluperfect, and non-enclitic negative copula. Acoustic verification, cross-variety generalization and learner release remain HOLD. No learner content, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 322. Harsini past clitic copula vs lexical bīn — 2026-12-16

Created `laki/research-drafts/Course2_Laki_Harsini_PastCopula_vs_LexicalBin_Audit_QA_v1_0_2026-12-16.md`. Belelli §3.13.11.1 lists past clitic copula `=üm, =üt, =ü(t), =ümin, =ütin, =ün`, used to form Pluperfect; available Harsini data do not attest it as the main predicate of past copula clauses. Example (333), [laki_conv_1, 20:51–21:01], has `dāšt=ü` ‘have.PST=COP.PST.3SG’. Past affirmative/negative copula clauses instead use full Preterite forms of lexical `bīn` ‘be, become’. §3.13.11.2 gives PST `bī-` and PRS `bu-`, with stem-initial /b/ lenition after modal/negative morphemes; examples (361)–(366) illustrate indicative and subjunctive uses. Full conjugation is partly reconstructed; many forms remain unattested and native-speaker verification is HOLD. Acoustic verification, cross-variety generalization and learner release remain HOLD. No learner content, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 323. Harsini bīn negative and modal prefix interaction — 2026-12-16

Created `laki/research-drafts/Course2_Laki_Harsini_Bin_Negative_Modal_Prefix_Interaction_QA_v1_0_2026-12-16.md`. Belelli §3.13.4 distinguishes `ni-` (with `ma-`, Present Indicative/Imperfect) from `na-` (other tenses/moods; excludes `bi-`; n- before vowels/semivowels). In Harsini `bīn`, Present Indicative negative forms include `nimowim/nimow(t)`; Present Subjunctive negative forms include `nowim/now(t)`. Present Indicative normally means ‘becoming’ (also future); Present Subjunctive expresses ‘being’ and ‘becoming’. Examples (361)–(366) preserved. The `wī-/ *wu-` intermediate account is analytical/reconstructed; author warns many paradigm cells unattested and /wī/ contraction uncertain. Native-speaker/audio checks, cross-variety generalization and learner release HOLD. No learner content, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 324. Harsini bīn audio-corpus access and alignment feasibility — 2026-12-16

Created `laki/research-drafts/Course2_Laki_Harsini_Bin_AudioCorpus_Access_Alignment_Feasibility_QA_v1_0_2026-12-16.md`. University of Bamberg's open Belelli corpus record lists seven Harsini texts (10 Jan–27 Feb 2014), a 1.4 MB PDF of all texts, a 514.0 MB WAV ZIP and a 132.2 kB corpus overview. Belelli reports 58:53 total audio and 44 kHz WAV recording. Landing-page metadata does not provide a per-token audio timestamp mapping; locators [1:108] etc. are text locators, not timecodes. No audio or PDF was downloaded/listened to in this audit. Acoustic verification remains HOLD; workflow specified for transcript-to-audio mapping and speaker/linguist review. No learner content, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 325. Harsini bīn transcript-to-audio start-time crosswalk — 2026-12-16

Created `laki/research-drafts/Course2_Laki_Harsini_Bin_Transcript_Audio_StartTime_Crosswalk_QA_v1_0_2026-12-16.md`. Corrected/qualified §324: while the corpus landing page does not list token timecodes, Belelli's Chapter 5 transcription prints each annotation unit's start time. Crosswalk: (361) [1:108] 07:11 M.G.; (362) [1:115] 07:50 M.G.; (363) [1:109] 07:26 M.G.; (364) [7:16] 01:10; (365) [6:170] 12:38; (366) [3:49] 02:51. These are source-provided start offsets only, not complete intervals. No WAV was downloaded or listened to; acoustic verification remains HOLD. Exact WAV mapping, timestamp origin and native-speaker review remain HOLD. No learner content, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 326. Harsini bīn six-example audio pointer revalidation — 2026-12-16

Created `laki/research-drafts/Course2_Laki_Harsini_Bin_SixExample_AudioPointer_Revalidation_QA_v1_0_2026-12-16.md`. Independently revalidated all six §325 start pointers against Chapter 5: Text 1 [1:108] 07:11 M.G.; [1:109] 07:26 M.G.; [1:115] 07:50 M.G.; Text 7 [7:16] 01:10; Text 6 [6:170] 12:38; Text 3 [3:49] 02:51. Corpus ZIP preview lists WAV files by matching text number (`laki-harsin_text-1.wav` through `-7.wav`). §5.1 says annotation units map uniquely to audio sections and parenthesized time is beginning time. Attempted direct ZIP retrieval failed; no WAV played or acoustically inspected. Acoustic verification remains HOLD. No learner content, production data, main branch, merge or deployment changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 327. Harsini homographic verb-stem distinction: bīn ‘be/become’ vs *bīn- ‘see’ — 2026-12-16

Created laki/research-drafts/Course2_Laki_Harsini_Homographic_Bin_Become_vs_See_Stem_Distinction_QA_v1_0_2026-12-16.md. Belelli §3.13.1.2 p.149 distinguishes ‘be/become’ PST bī-, PRS bu- (prefix-conditioned *wu-) from ‘see’ PST dī-, reconstructed PRS *bīn- (prefix-conditioned *wīn-). The latter is explicitly reconstructed and must retain asterisks; its attested example is möünī [1:88]. The ‘be/become’ paradigm and examples (361)–(366) remain separate in §3.13.11.2. No audio or cross-variety claim is added. Learner release remains HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**

## 328. Harsini ‘see’ stem and surface-form cross-reference audit — 2026-12-16

Created laki/research-drafts/Course2_Laki_Harsini_SeeStem_SurfaceForm_CrossReference_QA_v1_0_2026-12-16.md. Cross-checked Belelli §3.13.1.2 p.149, §2.3 p.59, §3.13.2.1 p.154, and §3.13.11.2 pp.181–183. ‘See’ has PST dī- and reconstructed PRS *bīn- (> *wīn-); the source gives *ma-bīn-im > *ma-wīn-im > möünim ‘I see’ but explicitly calls the phonetic/graphic interpretation provisional. The complex verb xāw ‘dream’ is listed under PST dī-/PRS bīn- ‘see’. This remains separate from ‘be/become’ bī-/bu- and examples (361)–(366). Native-speaker/audio review and learner release remain HOLD.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**
