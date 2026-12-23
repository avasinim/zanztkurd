# Avasin Laki — Research Draft Inventory and Publication Triage

**Date:** 2026-12-21  
**Repository:** `avasinim/zanztkurd`  
**Branch:** `work/laki-course-completion-2026-12-21`  
**Purpose:** classify the research material already preserved in PRs 144 and 151 so that existing work is not repeated or mistaken for published lessons.

## 1. Verified repository evidence

- PR 151 changes 98 files under `laki/research-drafts/`.
- PR 151 contains nine Course 1 Harsini lesson teacher-preparation files (Lessons 1–9), plus a separate phoneme/grapheme/orthography topic-preparation file.
- PR 151 also contains Course 2 teacher-preparation drafts, four-field example audits, source-audit syntheses, and word-formation drafts.
- PR 144 contains the Laki research log, phonology addendum, Harsini corpus access and provenance audits, Course 1 pilot material, Course 2 research coverage/crosswalk material, appendices 382–387 QA, and recovery/archive records.
- These files are research and teacher-facing materials. Their presence does not establish that a complete learner lesson, assessment, or release-ready course exists.

## 2. Course 1 triage

| Material group | Current evidence | Next action |
|---|---|---|
| Harsini phonology pilots | Nine lesson topics are represented: phoneme/contrast, vowel inventory, consonant system, syllable structure, short /i/ deletion, vowel coalescence, /n/ epenthesis/retention, stress, and /t/ in imperatives. | Reconcile each pilot against its teacher-preparation counterpart, primary-source pages, corpus audio, and speaker review. |
| Orthography and grapheme mapping | A separate teacher-preparation topic file exists. | Do not turn phonological descriptions directly into spelling rules. Establish an evidence-backed Avasin grapheme mapping and label its scope. |
| Historical course sequence | PR 144 contains a 25-topic sequence recovery audit and Qamus checkpoint records. | Recover the original course sequence and identify which topics belong to the basic spelling course versus comparative phonology. |
| Lessons beyond the nine pilots | PR 151's evidence status and recovery records do not certify the full sequence; lessons 26–34 remain recorded as unrecovered in the current archive. | Do not assign replacement content or numbering until source recovery and the 35–40 conflict are resolved. |

## 3. Course 2 triage

The preserved material is broad but is not yet a single approved syllabus. It includes topic-level teacher-preparation drafts and focused four-field audits across:
- nouns, noun phrases, ezafe, plural and indefinite morphology;
- demonstratives, personal pronouns, bound pronouns, reflexive/reciprocal forms and interrogatives;
- verbal stems, tense/aspect, personal endings, particles, causatives, passives and complex verbs;
- adjectives, adverbs, numerals, quantifiers, classifiers and measure words;
- adpositions, conjunctions and discourse particles;
- word formation and compound structures.

**Next action:** build a source-to-syllabus crosswalk from the authoritative Course 2 outline. Group the existing research files under the confirmed lesson sequence, identify overlaps and gaps, and keep every example tied to its source locator and Harsini variety label. Do not infer a final lesson count from the number of research files.

## 4. Cross-course publication blockers

1. The original course sequence and numbering must be recovered; the 35–40 conflict must be resolved before final numbering.
2. Harsini evidence must remain explicitly Harsini. It cannot silently stand for every Laki variety.
3. Research transcription must remain distinct from proposed Avasin teaching spelling.
4. Example records must preserve source form, morphological segmentation, word-by-word gloss, translation, dialect, source page/example, and linguistic analysis as separate fields.
5. Audio-based claims require matched transcript/audio and speaker-level review where applicable.
6. Learner-facing Laki prose, exercises, quizzes, answer keys, editorial approval, and browser/navigation tests are still required for each lesson.

## 5. Recommended production order

1. Recover and freeze the authoritative syllabus and numbering for both courses.
2. Produce a lesson-level evidence register, linking each existing research file to its intended lesson and source.
3. Select one Course 1 pilot and one Course 2 pilot with the strongest source coverage.
4. Convert those pilots into actual learner-facing lessons with a consistent Avasin template, exercises, quiz, and answer key.
5. Have the Laki prose and dialect claims reviewed; then run content, navigation, accessibility, and browser checks.
6. Add only approved lessons to the live catalog through a reviewed pull request. Do not change `main` or deploy without release approval.

## 6. Current release decision

**Neither course is ready to be represented as a complete published learner-facing course.** The repository contains substantial research work worth preserving, especially the nine Course 1 Harsini pilot topics and the Course 2 topic/example audits. The next task is controlled conversion and validation, not bulk publication.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 7. Follow-up audit — 2026-12-22

### Course 2: nominal plural allomorphs (candidate next lesson)

The PR151 research audit `Course2_Harsini_Noun_Plural_Suffix_Allomorphs_59_63_Four_Field_Audit_v0_1.md` was re-opened and its five source examples (59)–(63) reviewed. It records the Harsini plural forms `-al`, `-l`, marginal `-el`, and the plural-plus-definite sequence `-il-á`. It also preserves an apparent source-gloss number mismatch in example (59), rather than silently normalizing it.

**Decision:** retain this as a candidate for Course 2 Lesson 41, but do not convert it to a learner lesson yet. The research audit itself explicitly requires checking the printed page images and aligning the corpus references [1:48], [1:103], [1:134], [2:3], and [4:165] with transcripts/audio, followed by speaker review. An attempt to access the source PDF directly during this follow-up did not succeed. Therefore the printed examples have not been independently re-verified in this pass.

### Lesson 40 editorial repair

The existing Course 2 Lesson 40 learner draft was fetched from the working branch. Its inline-code delimiters in the table and exercise answer line were malformed. These were corrected in two commits and the final file was fetched back to confirm the saved content and balanced delimiters. This is a formatting repair only; it does not constitute source/audio validation or editorial approval.

### Release status unchanged

No lesson catalog, `lessons/index.json`, production data, `main`, or deployed site was changed. The candidate plural lesson remains research-only pending the evidence checks above.


## 8. Learner-draft structural spot check — 2026-12-22

A read-only structural check was run against the learner-draft directory on the working branch. The directory listing contains 49 Markdown files: 9 Course 1 drafts and 40 Course 2 drafts.

The first 20 files in directory order were fetched and checked for basic teaching structure:
- Course 1 Lessons 1–9: exercise, short quiz, answer material, and the requested closing signature were present. Inline-code delimiters were balanced in all nine.
- Course 2 Lessons 1–11: exercise, short quiz, answer material, and the requested closing signature were present. Inline-code delimiters were balanced in all eleven.
- The automated source-heading keyword check initially flagged Course 1 Lesson 1 and Course 2 Lesson 1, but direct inspection confirmed that both contain source sections under headings whose wording differs from the search pattern. These are false positives, not missing references.

**Scope limitation:** this was a structural spot check, not a linguistic proofread, source-page verification, dialect review, or complete audit of all 49 drafts. The remaining 29 files have not been covered by this pass. No lesson catalog or live site was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 9. Full learner-draft structural pass — 2026-12-22

The complete learner-drafts directory was enumerated on the working branch and all 49 Markdown drafts were fetched in batches: 9 Course 1 drafts and 40 Course 2 drafts.

The structural checks covered the presence of exercise material, a short quiz, answer material, the requested closing signature, and even counts of inline-code delimiters on each line. Results:
- All 49 drafts contain exercise material, a short quiz, answer material, and the closing signature.
- Inline-code delimiter problems were found in Course 2 Lessons 33, 36, 37, and 38 during this pass. The delimiters were repaired and each affected file was fetched again; the final four files have no odd-backtick lines.
- Course 2 Lesson 40 had already received a separate formatting repair recorded above.
- The full pass is structural only. It does not establish that every example, gloss, translation, source locator, dialect claim, or pedagogical explanation is linguistically correct. Those still require source-level and editorial review.

**Publication status remains unchanged:** the 49 files are learner-facing drafts on the working branch, not approved course releases. No lessons/index.json, main, production data, merge, or live deployment was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 10. Course preview accuracy update — 2026-12-22

The two course preview pages were stale relative to the newly inventoried learner drafts. Updated both pages on the working branch:
- Course 1 preview now distinguishes the 9 learner-facing drafts from the earlier 9 teacher-preparation drafts, and states that source validation, official-sequence mapping, language review, and learner piloting remain outstanding.
- Course 2 preview now records the 40 learner-facing drafts separately from the teacher-facing word-formation materials and the proposed 24-theme outline. It explicitly says the 40 drafts are not yet mapped to the final syllabus and that the historical 35–40 numbering conflict remains unresolved.
- Both pages continue to state that learner lessons are not yet published. No lesson was added to the live catalog, and no public release was made.

Files updated and fetched back successfully:
- laki-course-1.html
- laki-course-2.html

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 11. Reference-marker coverage scan — 2026-12-22

A second read-only scan fetched all 49 learner drafts and checked for four reference markers: a Belelli citation, a DOI-form identifier, a page/section locator, and a source heading. All 49 files contained all four markers.

This result confirms reference-marker presence only. It does not independently validate that each cited page supports every example or explanation, nor does it replace comparison with printed page images, corpus transcripts/audio, or dialect-speaker review.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 12. Course 2 provisional learner-draft crosswalk — 2026-12-22

Created and fetched back a 40-row topic crosswalk:
`laki/learner-drafts/Course2_40_Learner_Drafts_Topic_Crosswalk_v0_1.md`

The crosswalk groups the 40 learner-facing drafts into nominal morphology, pronouns/determiners, adpositions/clitics, clause linking, modifiers/quantification, verbal inflection, verb constructions, predication, and voice/argument structure. It identifies overlap clusters and editorial decisions, including:
- nominal topics 2, 12, 31, 39, 40;
- adpositions/clitics 3, 32–35;
- conjunctions 4 and 36;
- verbal constructions 13, 14, 28, 32, 37, 38;
- modifiers 8, 9, 30.

**Important limitation:** this is a provisional grouping of the existing draft titles, not an authenticated 40-to-24 syllabus crosswalk. The archived 24-theme outline and authoritative lesson sequence still need recovery. The crosswalk does not resolve the historical 35–40 numbering conflict or authorize renumbering/publication. The candidate plural-allomorph topic remains on hold pending source-page and corpus/audio review.

No catalog, `lessons/index.json`, main branch, or live deployment was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 13. Proposed 24-theme coverage mapped to 40 learner drafts — 2026-12-22

Recovered and reviewed the PR144 research records:
- `Course2_Curriculum_Sequence_Reconciliation_2026-12-13.md`
- `Course2_24Theme_ResearchCoverage_StatusRefresh_v1_0_2026-12-16.md`
- `Course2_Baran_OfficialOutline_vs_Avasin_24Theme_Crosswalk_2026-12-15.md`

These records clarify that the 24 themes are a proposed, unnumbered teaching architecture, not an authenticated official sequence. The Baran comparison relies on a seller's online outline and explicitly does not verify the book's printed contents or internal pages. The 2026-11-28 and 2026-12-06 records preserve different lesson 35–40 sequences; neither was silently overwritten.

Created and fetched back:
`laki/learner-drafts/Course2_24Theme_to_40Draft_Coverage_Map_v0_1.md`

The map relates each of the proposed 24 themes to the closest current learner-draft file numbers, identifies strength/limits of coverage, and records missing or weakly represented areas. It identifies no dedicated learner draft for a balanced cross-variety unit, corpus-based word-order unit, or full subordinate-clause sequence; reduplication/compounding also needs a distinct learner treatment. These are topic-level judgments, not claims that the wider research archive contains no related material.

**Critical distinction:** the 40 draft-file numbers are not official historical lesson numbers. This crosswalk does not settle the 35–40 conflict, approve a 24-lesson course, or certify full coverage. All 40 remain drafts pending source-level, dialect, language and editorial review. No live catalog, main branch, or deployment was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 14. Course 1 historical sequence recovery — archive audit findings preserved in PR144

Re-opened the full recovery-audit record `Course1_Historical_25_Topic_Sequence_Recovery_Audit_2026-12-13.md`. It distinguishes three different evidence layers:

1. **Early course plans:** Archive v1.0 records the broad title `ڕێنووسی و فۆنۆلۆژیی لەکی`; Appendix v0.1 records a preliminary plan `ڕێنووسی سەرەتاییی لەکی`. These are dated title variants, not proof of a final title.
2. **One early Lesson 1 plan:** Research Log v0.3 preserves “Language, dialect and research method,” with separate treatment of Harsini/Harsin and Kuhdasht, research data, corpus and transcription. It is a plan, not a full learner-facing lesson and not proof it remained Lesson 1 in later revisions.
3. **Appendix/topic blocks:** Research Archive v1.1/v1.2 indexes appendices 77–84 as Course 1 phonology topics; it records Course 2 topics in later ranges. The archive states the appendix entries are topic summaries and that complete appendix texts were not collated.

The recovery audit also records that the two preserved ZIP packages did not contain separate Course 1 Lessons 1–25 files or a full numbered 1–25 title list. This is a bounded result for those packages, not proof that no other prior chat or Library artifact exists.

**Decision:** the historical Course 1 25-topic sequence remains unrecovered. The nine current Harsini pilots 01–09 are a newer research track and must not be presented as recovered historical Lessons 1–9. The early Lesson 1 plan and appendix 77–84 topic block are preserved as separate evidence.

No course numbering, live catalog or production content was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 15. Course 2 learner-draft formatting QA — Lessons 38–40 (2026-12-22)

Fetched the current branch versions of Course 2 Lessons 38, 39 and 40 directly from GitHub.

- **Lesson 38:** file exists; 5,965 characters. Its learner-facing structure includes exercises, a short quiz, answer material, source references and the requested closing signature. Inline-code delimiters are balanced. Its topic is complex verbs/light verbs and lexical alternation; deeper linguistic/source validation remains separate from this structural check.
- **Lesson 39:** file exists; 7,728 characters before repair. A formatting defect was found: multiple inline-code spans had an opening backtick but closed with a right parenthesis, affecting the title, objectives, source forms, glosses, discussion and quiz. Repaired the malformed delimiters and fetched the file back. The exact updated content was verified; all lines now have balanced inline-code delimiters. Commit: `4ac77bca44e19bf1dd6d4919848d3b08c57b6382`.
- **Lesson 40:** file exists; 6,793 characters. Its structure includes exercises, quiz, answer material, references and closing signature; inline-code delimiters are balanced. Earlier format repairs remain present.

This is a formatting/structure check only. It does not validate every source transcription, grammatical explanation, Sorani wording, or dialect generalization. All three remain drafts; no catalog or live publication changes were made.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 16. Course 2 Lesson 38 — source-audit correction and corpus example added (2026-12-22)

Compared learner Lesson 38 against the PR151 teacher-preparation audits:
- `Course2_Harsini_Complex_Verbs_Lexical_Voice_Alternation_Evidence_v0_1.md`
- `Course2_Harsini_Complex_Verbs_Nominal_Component_Light_Verb_Evidence_Matrix_v0_1.md`
- `Course2_Harsini_Complex_Verbs_Example_331_Four_Field_Audit_v0_1.md`
- `Course2_Harsini_Complex_Verbs_CVC_Clitic_A_Morphosyntax_v0_1.md`

Important correction carried forward: an earlier proposal that `=a` is a CVC-attached marker conditioned by the CVC's final vowel was explicitly retracted in the research audit. The correct reading treats `va/=a` in lexical pairings alongside the separate preposition/clitic discussion in §3.11; do not teach a CVC-attached `=a` rule. The learner Lesson 38 does not assert that retracted rule.

Found a source-attested complete corpus sentence, example (331) [2:70], in Belelli §3.13.6.2, p.166:
`mi arā=t ča diris ka-m?`
The source audit supports the four-field treatment: `diris` is the nominal component, `ka-` is the light verb ‘do/make’, and `=t` attaches to `arā` ‘for’, not to the complex predicate. The source notes that the modal prefix may be omitted in the relevant Present Subjunctive construction with complex verbs; this is optional, not an unrestricted rule.

Updated learner Lesson 38 to add this one corpus-backed example with exact source form, segmentation, gloss, source translation, analysis and evidence limits. Removed the former statement that the cited material contained no complete sentence example; that statement applied only to the lexical pairing list, not to the separate corpus example. Updated the reference locator to include §3.13.6.2, example (331), p.166.

Commit: `20c306805f2520bcdbcbfb5574b449d0646b0e8a`. The updated file was fetched back and verified; inline-code delimiters are balanced. This is a source-alignment improvement, not a full printed-page/audio validation or approval for publication. Lesson 38 remains a draft, Harsini-specific. No catalog, main branch or deployment changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 17. Course 2 Lesson 39 — cross-check against the four-field source audit (2026-12-22)

Compared the learner-facing Lesson 39 with the PR151 teacher-preparation audit for Belelli (2021), §3.1.3.1, pp.74–75, examples (30)–(38). Checked all nine source-form strings and their analyses:
- (30)–(31): stressed nominal definite suffix `-á`.
- (32): two distinct enclitic tokens `=a`, glossed IND and DRCT.
- (33): coalescence of the definite suffix with noun-final /a/; no extra segmentable suffix is invented.
- (34)–(35): `-ka` after /ā/, with the independent DRCT clitic in (34).
- (36): source-specific deletion of the final vowel in `čirāwā` before `-ka`; learner text correctly cautions against generalizing from one token.
- (37): definite suffix before possessive `=yān`, with separate `bi=a` glossed COP.PRS.3SG.
- (38): definite `-a` followed by 2SG bound pronoun `=t`, distinct from verbal DRCT `=a`.

All nine exact source-form strings from the research audit are present in the learner lesson. No mismatch was found in the checked forms, gloss labels or four-field organization. The lesson preserves the Harsini-only scope and cautions against deciding the function of written `a` from spelling alone. This is a cross-document consistency check against the research audit, not independent verification against printed page images or corpus audio; those checks and speaker review remain outstanding.

No lesson content change was needed. No catalog, main branch, production data or deployment changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 18. Course 2 Lesson 40 — cross-check against the four-field source audit (2026-12-22)

Compared learner Lesson 40 against the PR151 teacher-preparation audit for Belelli (2021), §3.1.3.2, pp.77–79, examples (43)–(50). Checked all eight exact source-form strings and the corresponding segmentation/gloss distinctions:
- (43): `put-ī` INDF1; verbal `=a` separately DRCT.
- (44): `dit-ī` and `kwiř-ī`; conjunction `=ö` belongs to the verb.
- (45): `mādar-e` INDF2; retain source gloss labels without asserting a fixed semantic contrast.
- (46): `dit-īk=a`, with `=a` DRCT.
- (47): `nařadö-īk=a`, with `=a` COP.PRS.3SG.
- (48): `dit-ī=a` is an attested alternative to `-īk` before a following clitic; preserve it.
- (49): suffix follows the modifier `gwijīn`, demonstrating phrase-final placement.
- (50): suffix follows adjective `bīkār`, while `jawān=i` is linked by ezafe.

All eight exact source-form strings from the research audit are present in the learner lesson. The lesson preserves the Harsini-specific scope, unresolved -e/-ī distribution, non-obligatory nature of -īk, phrase-final placement, and token-specific clitic glosses. No mismatch was found in the checked source forms or the key distinctions. The lesson could be strengthened by explicitly mentioning the source's qualification that indefiniteness, and occasionally singularity, is marked; the current learner text focuses on indefiniteness. This is a minor coverage note, not a source-form error.

This is a cross-document consistency check against the teacher-preparation audit, not independent verification against printed page images or corpus audio; those checks and speaker review remain outstanding. No learner content change was made in this pass. No catalog, main branch, production data or deployment changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 19. Course 2 Lessons 31–40 — cross-lesson structural QA and inline-code repairs (2026-12-22)

Fetched all ten learner drafts (Lessons 31–40) from the working branch and checked for the learner-facing exercise, short quiz, answer key, source section, requested closing signature, and Harsini/dialect-scope statement. All ten contain those structural elements. All ten have balanced inline-code delimiters after repairs.

The audit found malformed inline-code closers in Lessons 32, 34, 35 and 37: several code spans opened with a backtick but closed with `)` instead of a backtick. Repaired the malformed spans and fetched each updated file back from GitHub to verify the exact saved content. Lesson 34 repair commit: `f0f9a59005a05c1b0d020f0f0b377bbabb7651c5`; Lesson 32 repair commit: `28675a32a812d53d88f48415b85618600cb82a59`; Lesson 35 repair commits: `ce4f780e1ca2aa173265057cb8826c1dbd7c318a` and `49f50f74f6526d42c1b83197204b8af44cbdb1ab`; Lesson 37 repair commit: `17bc72dc368472e013a9a20e7454cb2223549ab7`.

Lesson 31, 33, 36, 38, 39 and 40 had balanced inline-code delimiters in the final fetch. All ten have exercises, quiz, answers, source references and closing signature. This is structural QA, not validation of every grammatical claim, source transcription, translation, Sorani wording or corpus audio. The 40 drafts are Harsini-oriented; do not treat them as a completed general Laki syllabus or approved historical numbering. The known 35–40 historical numbering conflict and missing full Course 1 25-topic sequence remain unresolved. No lesson catalog, `lessons/index.json`, main branch, production data or deployment was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو



## 20. Course 1 — historical sequence and current learner-track separation (2026-12-22)

Revisited the PR144 historical recovery audit and its primary-record findings before assessing Course 1 readiness.

### Evidence that can be retained

- The historical closeout snapshot says that 25 preparatory Course 1 lessons had existed, but preserves only a broad thematic summary, not the exact 25 titles or their order.
- Research Archive v1.0 preserves the broad course-title formulation `ڕێنووسی و فۆنۆلۆژیی لەکی`; Research Appendix v0.1 preserves a preliminary plan titled `ڕێنووسی سەرەتاییی لەکی`. These are dated formulations and must not be silently collapsed into one historically definitive title.
- Research Log v0.3 preserves an early Lesson 1 plan, “Language, dialect and research method,” with planned coverage of linguistic concepts, Harsini/Harsin, the separate Kuhdasht evidence base, and corpus/transcription methods. It is a lesson plan, not a recovered verbatim learner lesson.
- Appendix records 77–84 are a phonology topic block, not Course 1 lesson numbers 1–8.
- The current nine Harsini-focused pilots are a newer source-audited research track. They cannot be assigned historical lesson numbers 1–9 without direct evidence.

### Bounded archive finding

The two preserved ZIP packages inspected in the recovery audit do not contain separate Course 1 Lessons 1–25 or a complete numbered title list. This negative result is limited to those packages and their included files; it is not proof that no other Library item or earlier conversation contains further material.

### Course 1 readiness decision

1. Keep the nine current Harsini pilots separate from the unrecovered historical 25-topic sequence.
2. Do not invent lesson titles, numbering, or mappings to fill the historical gaps.
3. Treat the early “Language, dialect and research method” plan as a candidate introductory lesson framework only; it needs a learner-facing draft and source/variety review before approval.
4. Keep the broad Avasin orthography/writing-system strand distinct from the Harsini phonology pilots; the current pilot set does not by itself complete the writing/spelling course.
5. Before activation, reconcile the intended current Course 1 syllabus with the user-approved scope, then audit each learner lesson for source forms, dialect labels, exercises, quiz, answer key, references and Avasin orthography.

### Publication status

Course 1 remains a research/draft track, not an approved 25-lesson sequence. No lesson numbering, `lessons/index.json`, course catalog, `main`, production data or deployment was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 21. Course 1 current learner-draft structural review — nine Harsini pilots (2026-12-22)

Fetched all nine current Course 1 learner-facing draft files directly from the working branch and inspected their headings and required learning components.

### Structural result

- All nine files contain a lesson heading, learning objectives, at least one practice/exercise section, a short quiz, source/reference material, and the requested closing signature.
- Lessons 01–08 explicitly include answer guidance/answer material in their practice or quiz sections.
- Lesson 09 includes a dedicated “وەڵامەکان” (Answers) heading; the initial automated keyword check used the narrower string “وەڵامی” and did not recognize this heading. Manual heading inspection confirms the answer section exists.
- All nine are labelled or framed as Harsin/Harsini-specific research/learning material, rather than silently claiming that the phenomena apply to every Laki variety.
- Lesson 01 is the broadest conceptual introduction (sound, letter, phoneme), but explicitly withholds Laki example tokens pending source/corpus verification.

### Curriculum coverage finding

The nine drafts form a coherent **Harsini phonology pilot sequence**: sound/letter/phoneme; vowel system; consonant system; syllable structure; short /i/ deletion; vowel coalescence; /n/ insertion/retention; stress; and /t/ in imperatives.

They do **not** yet constitute a complete basic Laki spelling/writing course. In particular, this set does not provide a complete learner sequence for the Avasin writing system, alphabet/letter forms, grapheme-to-sound conventions, orthographic rules, word boundaries/spacing, half-space use, punctuation, or a systematically approved spelling standard. The current files are therefore not sufficient to activate the requested Course 1 under the title “ڕێنووسی سەرەتایی و لەکی” without an approved syllabus bridge and additional source-grounded learner lessons.

### Required next actions

1. Preserve these nine as Harsini phonology pilots; do not renumber them as recovered historical Lessons 1–9.
2. Build a separate, explicit learner-facing spelling/writing syllabus for Course 1, distinguishing Avasin orthographic conventions from descriptive facts about Harsini phonology.
3. Audit each proposed spelling rule against the user's Avasin conventions and the relevant source evidence; do not invent Laki examples to fill teaching tables.
4. Complete primary-page, audio/corpus and speaker checks where the lesson makes claims about Harsini speech.
5. Only after the user-approved syllabus and lesson sequence are reconciled should the course catalog and activation pathway be prepared.

### Publication status

This is a structural and curriculum-coverage review, not a complete linguistic validation. The nine pilots remain drafts. No changes were made to lessons/index.json, catalog pages, main, production data or deployment.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 22. Course 1 basic writing/orthography — proposed syllabus framework (2026-12-22)

Created and fetched back a new proposal:
`laki/research-drafts/Course1_Basic_Laki_Writing_Proposed_Syllabus_and_Evidence_Gates_v0_1_2026-12-22.md`

The proposal separates three layers that must not be conflated:
1. Avasin orthographic conventions and writing instruction.
2. Descriptive evidence from a specifically identified Laki variety (including Harsini and Kuhdasht separately).
3. Learner practice built only from source-verified examples.

The proposed coverage includes language/variety orientation; alphabet and letter forms; sound/letter/phoneme/grapheme; vowels and consonants; grapheme–phoneme correspondences; syllable and word boundaries; sound alternations; affixes versus clitics; spacing and half-space; punctuation; and integrated reading/writing review.

The nine current Harsini drafts are cross-referenced as a phonology pilot set, not assigned final course numbers. The framework explicitly identifies the missing writing-system and orthography units and preserves the user's Avasin conventions as editorial rules, not as claims about every Laki variety.

Important evidence limitation: the 1978 Qāmūs alphabetic-section index records dictionary section headings and their page spans only. It is not treated as a standardized Laki alphabet, a complete grapheme inventory, or an Avasin orthographic standard.

This is a proposal, not an approved syllabus. Historical numbering remains unresolved; no lesson catalog, `lessons/index.json`, `main`, production data or live deployment was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 23. Course 1 — recovered early Lesson 1 plan and historical sequence boundary (2026-12-22)

A further review of the PR144 historical recovery audit and its source records surfaced a bounded historical item: `Avasin_Laki_Research_Log_v0.3` contains a “Plan of Lesson One” titled “Language, dialect and research method.” Its four planned parts are general linguistic definitions; introduction to Harsini/Harsin using Belelli (2021); separation of Harsin and Kuhdasht evidence using distinct local studies; and data recording, corpus, transcription and sound files.

The plan is evidence of an early Lesson 1 design, not a complete learner-facing lesson and not proof that the title/number remained unchanged in every later revision. Research Archive v1.3 identifies appendices 77–84 as a phonology research block but does not recover the full historical 25-lesson numbered sequence. Therefore, the historical 25-topic sequence remains unrecovered.

The new Course 1 syllabus proposal was updated to include this evidence and to retain “Language, variety and research method” as a historically grounded candidate opening unit, pending editorial and source review:
`laki/research-drafts/Course1_Basic_Laki_Writing_Proposed_Syllabus_and_Evidence_Gates_v0_1_2026-12-22.md`

The 1978 Qāmūs page-heading sequence remains a dictionary section map only; it is not accepted as a standardized Laki alphabet or Avasin spelling system.

No historical lesson numbers were assigned, no catalog entries were added, and no changes were made to `main`, production data, or the live website.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 24. Course 1 introductory module — teacher dossier ported to active work branch (2026-12-22)

Created and fetched back:
`laki/research-drafts/Course1_Intro_Language_Variety_Research_Method_Teacher_Dossier_v1_0_2026-12-22.md`

The dossier preserves the recovered early “Language, dialect and research method” plan as an **unnumbered** module and separates its four intended parts: basic terminology; Harsini/Harsin source scope; separate Harsin and Kuhdasht evidence; and research data/corpus/transcription/audio documentation.

Source status is explicit:
- Grieve et al. (2025), §2: full-text inspected; supports a general framework for varieties, dialect/register/time dimensions, corpus sampling and representativeness, but does not classify Laki.
- Penny (2000), ch. 2: publisher summary only; detailed claims remain restricted.
- Belelli (2021): institutional record/abstract support Harsini/Harsin scope; exact page locator for this module remains pending.
- Geravand et al. (2021): abstract only; full-text page-level teaching claims remain pending.
- Bamberg Harsini corpus record: metadata only; files/checksums/listening not verified in this task.
- Fampolitic interview: written text only, not an audio or controlled dialect corpus.

The dossier includes learning outcomes, a source-provenance card, teacher assessment blueprint, bibliography, and pre-publication gates. It is not learner-facing Laki prose, and no quiz/answer key is authorized until reviewed Laki terminology and the learner text exist.

No catalog or `lessons/index.json` entries were added; no `main`, production, or live-site changes.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 25. Course 1 introductory dossier — exact Belelli Part I locators verified (2026-12-22)

Updated and fetched back:
`laki/research-drafts/Course1_Intro_Language_Variety_Research_Method_Teacher_Dossier_v1_0_2026-12-22.md`

The open-access PDF of Belelli (2021) was inspected directly. Exact printed locators for the introductory module are now recorded:
- §§1.0–1.2, pp.1–8: overview, Harsin geography and social composition.
- §1.3, pp.8–30; especially §1.3.2, pp.21–25: linguistic milieu and Laki.
- §1.4, pp.30–33: classification of Harsini.
- §1.5, pp.33–36: fieldwork procedure.
- §1.6, pp.36–37: research limitations and shortcomings.

The dossier now records the methodological detail that the wider fieldwork included multiple locations and some Kakavandi material, while the monograph's selected Harsini corpus for the study consists of seven Harsini texts from Harsin/Parive (58:53 total). It also preserves the author's explicit limitations: uneven consultant sampling, narrative-heavy texts, limited genre diversity, and lack of adequate acoustic analysis. These details prevent the course from treating the corpus as a complete or statistically representative record of all Laki/Harsini speech.

The dossier distinguishes Harsini from Kakavandi data gathered in the same broader fieldwork and presents the author's classification of Harsini as the author's analysis, not as an uncontested universal taxonomy.

This closes the previous pending task to identify the precise Part I page range for the Harsini/research-method introduction. It does not close learner-facing Laki translation, independent dialect-speaker review, or the remaining publication gates. No catalog, `lessons/index.json`, `main`, production data or live site was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 26. Course 2 nominal plural — direct source-text verification of examples (59)–(63) (2026-12-22)

The five-form supplement `Course2_Harsini_Noun_Plural_Suffix_Allomorphs_59_63_Four_Field_Audit_v0_1.md` was compared against the searchable full text of Belelli (2021), §3.1.4, printed pp.80–81. The official publisher/institutional PDF search record exposes the full passage and exact examples (59)–(63); the parallel repository text was also compared. This is a **direct searchable-text check**, not a visual glyph-by-glyph page-image audit or audio validation.

### Confirmed source statements and forms

- The regular plural is the stressed suffix `-al`; `-l` is the stated allomorph after stems ending in /ā/ and /a/. Examples (59) and (60) are `āyl-al` and `čirāwā-l`.
- The source calls `-el` a **marginal variant** in Texts 2 and 4. It says the available material appears to show it only with bound pronouns, but explicitly says the data are too limited to identify rules for this variation. Examples (61) and (62) are `dit-el=e` and `žin-el=yān=a`. Do not convert this observation into a categorical allomorphy rule.
- In example (63), the source form is `āyl-il-á`; the explanation is that definite `-a` attracts word stress and the vowel /a/ of the plural suffix is reduced to /i/. Do not list `-il` as an unrelated plural suffix.
- The source notes that mass/uncountable nouns normally do not occur in the plural, and contrasts generalized Harsini plural marking with Northern and Central Kurdish patterns. Any comparative teaching claim must remain attributed to the source and must not be expanded into a claim about all Laki varieties.
- The source separately notes the plural suffix plus `-a` in the Harsini demonstrative pronouns `yānala` and `awānala`, cross-referring to §3.4.2. This is a useful cross-reference, not a reason to merge the plural suffix with the demonstrative marker.

### Disposition

The five source forms and core morphological explanations in the supplement agree with the searchable printed text. Keep the supplement marked as teacher/research material: the page-image check, corpus/audio alignment for [1:103], [1:48], [2:3], [4:165], [1:134], and independent Harsini speaker review remain outstanding. No lesson number, learner catalog entry, or course activation is inferred from this source check.

Source locator: Belelli (2021), §3.1.4, pp.80–81, examples (59)–(63). Official full-text PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf. Official corpus record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 27. Course 2 / word formation — direct source check of compound marker `=a` against morphological linker `-a-` (2026-12-22)

Belelli (2021), §3.1.5.2, printed p.85, was inspected in the full searchable PDF text (lines corresponding to printed pp.85–87). This resolves an important teaching distinction relevant to the word-formation draft and its cross-reference to p.85.

### Four separate forms/functions must not be collapsed

1. **Compound marker `=a` (CMPD), §3.1.5.2, p.85.** It links a head noun to a following determiner/modifier in an open/free-compound construction. The canonical example is `dit=a büčk-aɫ-a`, glossed `girl=CMPD little-DIM-DEF`, ‘the younger daughter’. The definite suffix `-a` follows the formed phrase; it is not the same morpheme as the compound marker `=a`.
2. **Morphological linker `-a-`, pp.85–86 and Chapter 4.** This forms tightly integrated complex lexemes such as `māŋašöw` ‘moonlight night’ and `pīražin` ‘old woman’. The source contrasts it with the open-compound construction: the compound's head/modifier order is generally reversed, and the resulting lexeme can take indefinite suffixes, unlike noun phrases formed with CMPD `=a`.
3. **Definite suffix `-a/-ka`, §3.1.3.1, pp.74–77.** This is a suffix on the noun/phrase and must be kept distinct from both `=a` and the internal linker `-a-`.
4. **Demonstrative particle `=a`, §3.1.6.2, pp.87–88.** This is another homophonous particle, attaching to a noun phrase determined by a demonstrative adjective. It is formally indistinguishable in some contexts from other `=a` particles; identify it by syntax and the source gloss, not by spelling alone.

The source explicitly says the semantic and grammatical conditions preferring CMPD `=a` over ezāfe are not fully clear; definiteness may be relevant, and semantic integration may also matter. Do not teach a categorical substitution rule.

### Editorial implications for the learner draft

- Keep the source form intact and show segmentation in a separate field.
- Label each `=a` according to its source function: CMPD, DEM, IND, DRCT, COP or another attested analysis; never assign function from the letters alone.
- In example (66), preserve both the CMPD marker and final DEF suffix in the segmentation and gloss.
- Keep `māŋašöw` and `pīražin` as examples of the lexical/morphological linker analysis, not as open compounds with CMPD `=a`.
- State that the open-compound analysis and the linker analysis are source-specific Harsini descriptions. Do not generalize them to all Laki varieties without independent evidence.

**Audit boundary:** this is a direct searchable-text verification, not yet a visual glyph-by-glyph scan of the printed page image, audio validation, or independent Harsini speaker/editor approval.

**Source:** Belelli (2021), §3.1.5.2, p.85; §3.1.6.2, pp.87–88; §4.3.2, pp.222–225. Official PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 28. Word-formation audit records reconciled — exact scope of page-image checks (2026-12-22)

The PR151 companion records were compared with one another to resolve an apparent mismatch between the 2026-12-20 editorial QA checklist and the later source-audit register.

### Confirmed work already recorded
- `Harsini_Determinative_Compounds_Source_Audit_Register.md` states that all 47 forms and source glosses in §4.3.2, pp.222–225, were checked against searchable text **and printed page images**. It records a source-internal labelling inconsistency on p.225: two subsections under Noun + Noun both carry the label “Qualifier + Qualified”, although the examples in the second subsection show the opposite order; a similar mismatch appears in the Noun + Adjective subsection labels. The register deliberately preserves the source headings and records the conflict rather than silently correcting Belelli.
- `Harsini_Word_Formation_Source_Crosscheck_2026-12-19.md` §§8–12 records the text-level audits for derivation (pp.213–218), reduplication (pp.218–220), copulative compounds (pp.220–222), and the four-field register for 47 determinative compounds (pp.222–225).
- `Course2_Word_Formation_Learner_Draft_Editorial_QA_2026-12-20.md` §4 is an earlier checklist of work then pending. Its general “every row still needs page-image checking” statement is superseded **only for the 47 determinative-compound entries** by the later, specific register. It is not evidence that the whole chapter or all lesson examples have page-image verification.

### Remaining evidence gates (do not overstate completion)
1. Derivation inventory and examples: text-level audit recorded; complete page-image comparison of every suffix/prefix row is not evidenced by the current records.
2. Reduplication: text-level audit recorded; complete page-image comparison of every example is not evidenced.
3. Copulative compounds: text-level audit recorded; complete page-image comparison is not evidenced.
4. Determinative compounds: 47 source forms/glosses checked against searchable text and printed page images; audio validation and final Sorani gloss review remain pending.
5. All sections: corpus/audio listening and independent Harsini speaker/editor review remain pending; quiz/answer-key linguistic alignment and final Sorani copy-edit also remain open.
6. Source transcription is provisional; retain the exact printed form and record analytical segmentation separately. Preserve the p.225 classification-label inconsistency as a source note.

### Next bounded task
Proceed with a page-image audit of the derivation section (§4.1, pp.213–218), recording each affix/example row against the printed page and marking uncertain glyphs or glosses explicitly. Do not promote the word-formation draft to the public lesson catalog based on the existing text-level audits alone.

No course numbering, `lessons/index.json`, `main`, deployment or live publication was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 29. Derivation section (§4.1, pp.213–218) — source-text audit and learner-draft corrections (2026-12-22)

The source text of Belelli (2021), §4.1, was checked against the V4.11 word-formation draft and its learner-facing derivative. This is a **text-level source comparison** using the searchable publication text. The PDF page-image renderer was not accessible in this pass, so this section does not claim a glyph-by-glyph page-image audit.

### 29.1. Affix inventory and source distinctions confirmed

- **p.213 — scope/productivity:** Belelli says that several suffixes form nouns, adjectives and less frequently adverbs, but only a limited number are productive. The learner text correctly includes a caution against treating every attested form as a productive rule.
- **pp.213–214 — -ī:** the source first describes noun formation from nouns/adjectives (abstract and concrete meanings), then function/activity nouns after occupational terms, and then relational adjectives. The source explicitly calls the relational-adjective use extremely productive. The draft's examples dözī, ʕarusī, xwašī, dirīžī, xubī, tawānāy, kwilfatī, döwɫamanī, harsīnī, and mašey are present in the source passage.
- **p.214 — -ī(n) material/colour adjectives:** the source treats this as a distinct subsection and says the final nasal occurs variably. Examples include zařī, taɫāʔī, nameyn, čuwī(n), and sangīn. Keep this separate from the broader -ī noun/relational-adjective functions.
- **pp.214–215 — -in and -a:** -in forms adjectives from nouns, adjectives or adverbs (bānin, čirkin). -a forms concrete nouns from nouns, adjectives and numerals; it also attaches to verbal stems to form action nouns (xana) and may follow complex lexemes containing verbal-origin elements.
- **p.215 — diminutive/hypocoristic group:** the source lists -aɫa, -üla, -ik/-ka, -ak, -ča, -čik/-čka, -jik; it warns that many resulting forms are lexicalized and have little or no transparent diminutive meaning. The draft preserves this qualification.
- **pp.216–217 — lower-productivity suffixes:** the source marks -gar and -čī as occasional borrowings/scarcely productive; attributes -(a)vān to Fattah (2000:814), not to the core Harsini corpus; and lists -(i)ssān, -dā(n), -man, -sān, -wāna/-wānik, -ar/-ān, followed by -kar/-dar/-xwar/-gīrān/-banān, -ānī, -(y)atī, -āna, and -akī. Do not imply equal productivity across this inventory.
- **p.218 — prefixes:** hām-, its Persian-like variant ham-, nā-, the highly lexicalized Arabic-origin lā-, and the prepositional elements bī- and bā- are discussed. The source explicitly leaves room for analyzing bī-/bā- formations as copulative compounds as well as prefix-like formations.

### 29.2. Specific editorial corrections / cautions for the learner draft

1. **Simplify the heading for the material/colour suffix.** The table currently labels it -ī(n) / -īn. The source's subsection label is -ī(n); -ī has already been discussed separately, including relational adjectives. Use -ī(n) as the heading and explain that the final nasal is variable, rather than listing -īn as though it were a second independent suffix.
2. **Keep the source's distinction between the two -ī functions.** Do not teach the highly productive relational-adjective function as merely a material/colour suffix. These are adjacent but separately described functions in the source.
3. **Preserve the external-source label on -(a)vān.** The examples gāvān and bāqavān are attributed by Belelli to Fattah (2000:814); they must not be presented as independently attested examples from the seven-text Harsini corpus.
4. **Keep bī-/bā- analytically open.** The source says these formations may also be analyzed as copulative compounds. The learner text should not present their status as a settled prefixation rule.
5. **Source cross-reference anomaly:** the searchable text on p.218 points to copulative compounds as §4.2.1, but the book's contents and actual heading identify copulative compounds as §4.3.1. Treat this as an apparent internal cross-reference error in the source; use §4.3.1 in teaching references.
6. **Do not convert attestation into productivity.** In particular, lexicalized diminutive-like forms and borrowed suffixes should remain examples of attested formations, not templates for unrestricted new-word creation.

### 29.3. Verification boundary and next action

The searchable text comparison supports the inventory and the distinctions above. The following are still not verified by this pass: every printed glyph on pp.213–218; every source-example gloss against page images; acoustic realization of the examples; and final Sorani editorial accuracy. The next review should compare the printed page images line by line, then check selected forms against the Harsini corpus audio where an audio token exists.

No learner draft was silently rewritten in this audit. No course number, lessons/index.json, main, deployment, or live publication was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 30. Reduplication (§4.2, pp.218–220) — source-text audit and analytical boundaries (2026-12-22)

Belelli (2021), §4.2, was checked against the searchable full text. This records a source-text audit, not a complete printed-page image audit or audio review.

### 30.1. Patterns explicitly described by the source

1. **Simple juxtaposition:** repeated bases can occur consecutively without an overt linker. The source examples include tön → töntön ‘very quickly’ and zü/zī → zīzī ‘very early’.
2. **Onomatopoeia:** a subgroup repeats sound/noise expressions, including taktak, čiřčiř, wāpwāp, qwitqwit, and myowmyow.
3. **Vocalic or conjunction linker:** the repeated terms may be linked by -a- or =ö, as in kiz → kizakiz and qwit → qwitöqāt.
4. **The -e- case:** dür → düredür is the one cited instance. Belelli explicitly leaves open whether -e- is related to Persian ezāfe =e or is an occasional phonologically conditioned variant of -a-. Do not teach a productive -e- linker rule from this single uncertain example.
5. **Broken-plural second member:** řasm → řasmřosüm ‘customs and traditions’ is described as having an Arabic broken plural in the second element. Keep this as a lexicalized pattern, not a general productive Laki template.
6. **Vowel or initial-consonant alternation:** the second element may show vowel change (often to /ā/) or initial-consonant change (often to /m/), with or without a linker. The source examples include taɫāmaɫā, zařömař, ʕaxdömaxd, qāčāqömāčāq, and jaŋimaŋ. The /m/ pattern often conveys a generic plural-like sense (‘X and similar things’), but this is a tendency, not a universal gloss.
7. **Echoic reduplication:** the author calls this very productive and gives xiftilīxiftān and nāzīlīnāzān from the Harsini texts as playful/neologistic examples. Do not conflate this productivity statement with the productivity of every other reduplication subtype.
8. **Distributive repeated expressions with =a:** pairs such as māɫa māɫ, viɫāta viɫāt, šara šar, sarbāna sarbān, and yaka yak express ‘from X to X’ / ‘one by one’ type distribution. Here the source interprets =a as usually directional.
9. **Full preposition va:** Fattah (2000:749) reports preservation of va between repeated terms; Belelli confirms one Harsini corpus example xana va xana [1:99]. The source cautions that the va may be motivated by the final -a of the repeated form, which could otherwise obscure a clitic =a.

### 30.2. Editorial rules for the learner material

- Present these as several formally distinct patterns, not one unrestricted “repeat a word” rule.
- Separate semantic tendencies: intensification/repetition, sound imitation, generic ‘X and the like’, and distributive ‘from X to X’ constructions.
- Preserve the source's uncertainty for düredür; do not identify -e- categorically with Persian ezāfe or assert a new Laki suffix.
- Do not treat řasmřosüm as evidence that Arabic broken plurals are a productive Laki reduplication process.
- Distinguish the clitic =a in distributive constructions from the vocalic linker -a- in forms such as kizakiz; their similar appearance does not establish identical morphological status.
- Keep xana va xana tagged as the single cited corpus instance and retain its source line [1:99]; do not generalize from one token.
- Preserve the author's separate statement about echoic productivity; avoid transferring it to all reduplication types.
- Maintain the transcription exactly as printed in the source and place any segmentation or interpretive gloss in a separate analytical layer.

### 30.3. Evidence boundary and next action

The searchable text supports the pattern inventory and the analytical cautions above. It does not establish that all diacritics and glyphs have been checked against printed page images, that every example has been acoustically verified, or that the learner-facing Sorani terminology is final. The next bounded check is to compare the examples on pp.218–220 with the printed page images and, where the cited text/audio identifier permits, the corresponding corpus recording.

No learner text was rewritten by this audit. No course numbering, lessons/index.json, main, deployment, or live publication was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 31. Copulative compounds (§4.3.1, pp.220–222) — source-text audit and teaching boundaries (2026-12-22)

Belelli (2021), §4.3.1, was checked against the searchable full text. This is a source-text audit; it is not a completed printed-page image check, audio verification, or independent speaker review.

### 31.1. Definition and attested structures

The source defines copulative compounds as two coordinated elements, usually nouns or adjectives, where both elements are semantic heads. The elements are often synonymous or complementary, and the resulting binomial commonly expresses unity or totality.

1. **Noun + Noun:** examples include dam + řü → damřü ‘face’; žin + šü → žinšü ‘wife and husband, married couple’; dar + peykar → darpeykar ‘whole door, whole house’; šöw + so → šöso ‘(early) morning, the next day/morning, tomorrow’. The form das + pā → daspā ‘arms and legs, hands and feet’ is explicitly marked doubtful by the author with (?); preserve that uncertainty.
2. **Adjective + Adjective:** tak + tanyā → taktanyā ‘all alone’; kam + kwitī → kamkwitī ‘in part, partially’.
3. **No attested verbal-origin members:** Belelli explicitly reports no cases in the available material involving participles, infinitives, or verbal stems. This is a bounded corpus statement, not proof that such forms are impossible throughout Laki.
4. **Optional vocalic/conjunction linker:** some terms are joined by a vocalic element, usually the clitic conjunction =ö: fit + fāmīl → fitöfāmīl ‘(whole) family, relatives’; qāč + qwil → qāčöqwil ‘(whole) leg’. The source says that at least in some cases the conjunction is optional and gives damřü ~ damöřü ‘face’ as freely alternating variants without significant meaning difference.
5. **Prepositional-origin element:** the source gives (gwiɫ +) bar + aftāw → (gwiɫ) baraftāw ‘sunflower’, with bar ‘in front of, towards’. Retain the parenthesized gwiɫ as optional/source presentation; do not recast this as a general productive compound template without further evidence.

### 31.2. Editorial and analytical safeguards

- Teach the semantic-head criterion: both coordinated elements contribute to the compound's meaning; do not confuse this with dependent determinative compounds, where one member qualifies the other.
- Present unity/totality as the common semantic tendency described by the author, not a compulsory meaning for every possible combination.
- Keep Noun + Noun and Adjective + Adjective examples distinct; do not add verbal-origin examples.
- Retain the question mark attached to daspā and explicitly label the analysis/meaning as doubtful in the source.
- Explain =ö as a conjunction/linking element in the cited examples, not as a universal mandatory compound suffix. Preserve the source's optionality and the damřü ~ damöřü alternation.
- Do not conflate =ö with the morphological linker -a- or the open-compound marker =a discussed elsewhere.
- The source's claim about absence of verbal-origin members is limited to the material available to the author; avoid turning it into an absolute grammatical prohibition.
- Preserve the source transcription and its diacritics. Any Avasin-script rendering must be a separate editorial layer, not an unmarked replacement of the source form.

### 31.3. Cross-reference and evidence boundary

The searchable text at p.218 refers to copulative compounds as §4.2.1 in its discussion of bī-/bā- forms. The contents and actual heading establish the relevant section as §4.3.1; this is a source-internal cross-reference error and should be corrected editorially only with a transparent note, not silently attributed to the source.

The searchable text supports the definition, listed examples, optionality, and stated limits above. It does not establish a glyph-by-glyph comparison with printed pp.220–222, acoustic verification of these lexical items, or final Sorani pedagogical terminology. Next bounded step: compare these exact forms against printed page images and consult the Harsini corpus/audio where an identifiable recording supports the item.

No learner draft was rewritten. No lesson numbering, catalog, main branch, deployment, or live publication was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 32. Determinative-compound audit reconciliation (§4.3.2, pp.222–225) — register, learner draft and release boundary (2026-12-22)

This pass reconciles three separate artifacts on the PR151 research branch: the V4.11 teacher/research draft, the v0.1 learner-facing draft, and `Harsini_Determinative_Compounds_Source_Audit_Register.md`. It is a cross-document consistency review, not a new independent page-image or audio audit. The register explicitly records visual comparison of all 47 printed examples on pp.222–225; this specific evidence supersedes older generic QA wording that still described those 47 page-image checks as pending. It does not supersede pending audio, speaker, Sorani-gloss, or final editorial review.

### 32.1. Evidence reconciliation

1. The register contains 47 numbered examples, with source-form, page, four-field analysis and a clear distinction between printed forms and analytical segmentation.
2. The register records page-image comparison for all 47 examples on pp.222–225. It also documents two source-internal classification-label/order inconsistencies on p.225; the source headings are preserved rather than silently corrected.
3. The learner draft reproduces the same 47-item scope in the dependent and descriptive subsections. Its own note correctly says that source forms/glosses and page-image checks are distinct from corpus listening and final Sorani approval.
4. The V4.11 teacher/research draft remains a separate upstream document. The crosswalk does not certify every derivational or reduplication example in that larger draft merely because the determinative-compound register is complete.
5. The register's four-field table is explicitly an analytical appendix. Segmentation and head/qualifier order must not be represented as the author's formal segmentation where the book does not provide it.

### 32.2. Source classification conflict and safe teaching treatment

The source's p.225 headings contain an internal mismatch: under `Noun + Noun`, both subsections (a) and (b) are labelled `Qualifier + Qualified`, although examples in (b), such as `kaɫašer`, are analyzed as head/qualified + qualifier. Under `Noun + Adjective`, subsection (b) is labelled `Qualified + Qualifier`, while examples such as `kalāsyāw` and `pīramard` exhibit the opposite order. Therefore:

- retain the source's printed headings in source quotations and the audit register;
- explain the actual example-level relation separately as an editorial analysis;
- do not infer a universal word-order rule from the inconsistent labels;
- do not relabel the source's subsection headings without an explicit correction note.

### 32.3. Additional controls for the learner draft

- Keep the seven `zā-` family compounds (items 26–32) distinct from the morphological linker `-a-`; `zā-` is the past stem of ‘give birth’, and these forms are not `-a-` linker examples.
- Preserve `nöwzā(d)` as an unsegmented source-listed form; do not create an unsupported internal segmentation.
- Preserve the printed alternations and source forms `mīmzā`, `kalāsyāw`, `xwiš(h)āɫ`, and `řīčarmī`; any normalized base form belongs only in a separate analytical field.
- Keep the four-dimensional comparison protocol: source form; morphological segmentation; word-by-word gloss; linguistic analysis. Mark inferential segmentation as analysis, not as source-certified morphology.
- Retain the source's Harsini-specific scope. Do not turn these examples into universal Laki rules.

### 32.4. Remaining gates and disposition

**Completed for this bounded subsection:** searchable-text comparison of 47 source forms/glosses; printed-page image comparison of pp.222–225 as documented in the register; cross-document consistency review of the teacher draft, learner draft and register.

**Still open:** corpus/audio listening review; independent Harsini speaker review; complete Sorani pedagogical-gloss approval; quiz/answer-key alignment against the final learner text; final editorial approval. This section does not certify the derivation pages pp.213–218, reduplication pages pp.218–220, or copulative-compound pages pp.220–222 as image-checked.

No learner draft was edited in this pass. No course numbering, `lessons/index.json`, `main`, deployment, or live publication was changed. Both Laki courses remain unactivated pending their broader course-wide evidence and approval gates.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 33. Copulative-compound section source-text audit (§4.3.1, pp.220–222) — exact inventory and teaching limits (2026-12-22)

This pass checks the searchable text of Belelli (2021), §4.3.1, against the copulative-compound subsection in the PR151 learner draft. The source text is available in the indexed Academia copy and the PDF's searchable extraction; this is a text-level comparison, not a new page-image audit. The direct official Bamberg PDF endpoint was inaccessible to the page-image tool during this pass, so no visual-page verification is claimed.

### 33.1. Source structure and attested examples

The source defines copulative compounds as two coordinated elements, usually nouns or adjectives, both semantic heads; the components are often synonymous or complementary and the resulting binomial generally expresses unity or totality. The searchable text lists:

- Noun + Noun: `dam` + `řü` → `damřü` ‘face’; `žin` + `šü` → `žinšü` ‘wife and husband, married couple’; `dar` + `peykar` → `darpeykar` ‘whole door, whole house’; `šöw` + `so` → `šöso` ‘(early) morning, the next day/morning, tomorrow’; `das` + `pā` → `daspā` ‘arms and legs, hands and feet’ (?) .
- Adjective + Adjective: `tak` + `tanyā` → `taktanyā` ‘all alone’; `kam` + `kwitī` → `kamkwitī` ‘in part, partially’.
- Optional linking conjunction: `fit` + `fāmīl` → `fitöfāmīl` ‘(whole) family, relatives’; `qāč` + `qwil` → `qāčöqwil` ‘(whole) leg’; `damřü` ~ `damöřü` ‘face’, with and without the conjunction and no significant meaning difference reported.
- Prepositional-origin element: `(gwiɫ` ‘flower’ +) `bar` ‘in front of, towards’ + `aftāw` ‘sun’ → `(gwiɫ) baraftāw` ‘sunflower’. The source notes that `gwiɫ` is parenthesized and that Harsini's ordinary word for ‘sun’ is `xwar`; `āftāw/aftāw` is also found in other Southern Kurdish varieties in the area (footnote 138).

The source explicitly says that in the available material it has no attested copulative compounds involving verbal-origin members (participles, infinitives or verbal stems). This is a bounded statement about the author's available material, not a universal prohibition.

### 33.2. Learner-draft consistency and cautions

The learner draft's listed core examples broadly align with the searchable source inventory. The following editorial controls remain important:

1. Preserve `daspā` with the source's uncertainty marker; do not teach a settled gloss or semantic analysis.
2. Do not describe `=ö` as a general-purpose linker for all copulative compounds. The source calls it a clitic conjunction and says it occurs only sometimes; it is optional in at least some examples.
3. Distinguish `=ö` in these compounds from the morphological linker `-a-` and from directional/demonstrative `=a`. Do not conflate a clitic conjunction with an internal compound linker.
4. Preserve `(gwiɫ)` parentheses and the note that `aftāw` is not the ordinary Harsini lexeme for ‘sun’; do not present this as a straightforward productive native pattern.
5. Keep the source's “no attested verbal-origin members in the available material” statement with its explicit corpus/material limitation.
6. Ensure the source's definition is represented accurately: both elements are semantic heads, not a head-plus-qualifier structure. The learner draft should avoid implying that all examples simply express additive ‘A and B’; some denote totality or a lexicalized unit.

### 33.3. Release boundary

**Completed:** searchable-text inventory of §4.3.1 and comparison with the learner-draft examples and analyses.

**Still open:** page-image comparison of pp.220–222; corpus/audio checks where a matching lexical item is present; independent Harsini speaker review; Sorani terminology and gloss approval; final learner-copy edit and assessment alignment. This pass does not certify the earlier §4.2 reduplication examples or §4.1 derivation inventory.

No learner draft was edited. No numbering, catalog, `main`, deployment or live publication was changed. Both Laki courses remain unactivated.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 34. Derivation inventory audit (§4.1, pp.213–218) — suffixes, prefixes and evidence limits (2026-12-22)

This pass checks the searchable text of Belelli (2021), §4.1, pp.213–218, against the derivational inventory already summarized in §29. It expands the bounded text audit and records distinctions that must remain explicit in any Harsini learner treatment. The Academia-hosted searchable copy provides the text at lines corresponding to printed pp.213–218. This is not a glyph-by-glyph page-image audit; the official PDF page-image route remained unavailable in the current inspection. Source: Belelli (2021), §4.1, pp.213–218.

### 34.1. Productive and relatively frequent suffixes

1. **`-ī`**: derives abstract or concrete nouns from nouns/adjectives; after trade names it can indicate a function or activity; it also derives relational adjectives (kind/origin). The relational-adjective use is described by the author as highly productive. Examples include `döz → dözī`, `ʕarus → ʕarusī`, `xwaš → xwašī`, `dirīž → dirīžī`, `xu(b) → xubī`, `tawānā → tawānāy`, `kwilfat → kwilfatī`, `döwɫaman → döwɫamanī`, `harsīn → harsīnī`, and `maša(d) → mašey`. Do not collapse these different semantic functions into a single gloss such as “makes an adjective.”
2. **`-ī(n)`**: derives material/colour adjectives; the final nasal is variable in the cited forms. Examples include `zař → zařī`, `taɫā → taɫāʔī`, `nama(d) → nameyn`, `ču → čuwī(n)`, `saŋ → sangīn`. Preserve the attested alternation; do not impose one invariant surface ending or confuse this category with all uses of `-ī`.
3. **`-in`**: derives adjectives from nouns, adjectives or adverbs: `bān → bānin`, `čirk → čirkin`.
4. **`-a`**: derives concrete nouns from nouns, adjectives and numerals; it may follow `-īn` adjectives and may attach to verbal stems to form action nouns. Examples: `sifīd → sifīda xā`, `č(ih)el → čil(l)a`, `čuwīn → čuwīna`, `nameyn → nameyna`, `zard → zardīna xā`, `xan- → xana`. It can also follow complex lexemes containing verbal-origin elements to form concrete descriptive names/epithets. Avoid presenting every `-a` as one semantically uniform suffix without explaining these functions.

### 34.2. Diminutive, hypocoristic and lexicalized forms

The source lists `-aɫa`, `-üla`, `-ik/-ka`, `-ak`, `-ča`, `-čik/-čka`, `-jik` as suffixes occurring with nouns and, less often, adjectives. Examples include `büčik → büčkaɫa`, `mama(d) → mamüla`, `sar → sarik/sarka`, `pā → pāčik/pāčka/pāča`, and `qālī → qālīča`. The source explicitly warns that many resulting lexemes cannot occur independently without the suffix and have little or no diminutive meaning (e.g. `činjik`, `malüčik`, `tütik`, `mārmülik`, `xirtīnik`, `tatik`, `qomqomak`, `žīržīrnak`, `mamak`). Therefore do not teach these as uniformly productive “small-X” rules; distinguish transparent formations from lexicalized vocabulary.

### 34.3. Less productive suffixes and borrowing

- `-gar`, `-čī` (Turkic origin): trade/profession or agent nouns; examples `zař → zargar`, `qāčāq → qāčāxčī`.
- `-(a)vān`: nearly unproductive; examples `gāvān`, `bāqavān` are explicitly cited via Fattah (2000:814), not presented as core Harsini-corpus attestations.
- `-(i)ssān`: place/region nouns; examples `bīmārissān`, `lakissān`, `lořissān`; seasonal forms `zim(is)sān`, `tāw(is)sān`.
- `-dā(n)`: container nouns, e.g. `āyl → āyldā(n)`.
- `-man`: possession/quality, e.g. `döwla(t) → döwlaman`.
- `-sān`: similarity, e.g. `ʕarus → ʕarusān`.
- `-wāna/-wānik`: limited accessory/jewellery nouns related to a verbal base ‘bind/tie’, e.g. `kilik → kilkawāna`, `mil → milwānik`.
- `-ar/-ān`: agent/action nouns from present stems; the source notes `-ān` is probably from Persian. The resulting forms often enter further complex lexemes: `-kar` ‘doer’, `-dar` ‘giver’, `-xwar` ‘eater’, `-gīrān` ‘taking’, `-banān` ‘application/blockage’. Do not list these as independent general-purpose suffixes without retaining their relation to the `-ar/-ān` discussion and their verbal-base function.
- `-ānī`: noun-forming, e.g. `lif → lifānī`.
- `-(y)atī`: a small number of nouns, e.g. `āzīyatī`.
- `-āna`: nouns and adjective-adverbs, e.g. `čaq → čaqāna`; also part of `šabānaruz`.
- `-akī`: adjectives/adverbs from nouns, adjectives or adverbs, e.g. `šöw → šöwakī`.
- The source separately identifies occasional, unproductive borrowings: `-ā` (e.g. `dānā`), Arabic-origin `-īya` (e.g. `höseynīya`) and Arabic-origin `-an` (e.g. `asɫan`). These must not be described as productive native Harsini rules.

### 34.4. Prefixation and prepositional elements

Prefixation is described as less widespread than suffixation; derived words generally remain in the same lexical class as their base.

- `hām-`: shared possession of a quality, usually with a nominal base; examples `sā → hāmsā`, `zāmā → hāmzāmā`, `böwī → hāmböwī`. The source notes a Persian-like variant `ham-` in `hamsāda/hamsāya`.
- `nā-`: negative/opposite meaning, e.g. `xwaš → nāxwaš`, `řāhat → nāřāhat`.
- `lā-`: Arabic-origin and occasional/highly lexicalized, e.g. `aqaɫ → lāaqaɫ`; not a productive counterpart to `nā-`.
- `bī-` ‘without’ and `bā-` ‘with’ attach to nominal bases in forms such as `bīkār`, `bīčāra`, `bāxavar`, `bāhuš`. The author explicitly leaves open an alternative analysis as copulative compounds. Teach the descriptive forms, but do not claim the prefix analysis is the only possible one.

### 34.5. Editorial and release controls

1. Retain Harsini attribution throughout. These pages describe Harsini and do not independently establish a universal Laki-wide derivational system.
2. Separate source-attested Harsini examples from forms explicitly attributed to Fattah or described as occasional borrowings.
3. Mark productivity per suffix; the source's opening statement explicitly says only a limited number of the listed suffixes are productive.
4. Preserve all source transcription variants and parentheses (e.g. `maša(d)`, `č(ih)el`, `döwla(t)`, `zim(is)sān`, `tāw(is)sān`) instead of silently normalizing them.
5. The author’s cross-reference on p.218 to copulative compounds as §4.2.1 conflicts with the actual heading/contents, §4.3.1; retain a transparent editorial note rather than attributing the incorrect reference to the correct section.
6. The present check verifies searchable text and the inventory above. It does not independently establish printed glyphs, corpus/audio pronunciation, consultant judgments, or the final Sorani pedagogical terminology.

**Completed in this bounded pass:** searchable-text audit of the suffix and prefix inventory on pp.213–218, with source-vs-secondary attribution and productivity limits recorded.

**Still open:** printed-page image comparison of pp.213–218; audio/corpus validation for identifiable forms; independent Harsini speaker review; Sorani gloss and terminology approval; learner-draft line-by-line correction and quiz/answer-key alignment; final editorial approval.

No learner draft was edited. No lesson numbering, `lessons/index.json`, `main`, deployment or live publication was changed. Both Laki courses remain unactivated.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 35. Cross-course readiness reconciliation — current learner-draft inventory vs. publication gates (2026-12-22)

This section reconciles the current branch's learner-draft directory, Course 1 proposed syllabus, Course 2 coverage maps, and the 2026-12-21 course-completion gap audit. It is a repository-state audit, not a claim that the linguistic content has passed final review.

### 35.1. Verified draft inventory

- **Course 1:** nine learner-facing Harsini phonology pilot drafts (Lessons 01–09) are present. Their topics cover sound/letter/phoneme, Harsini vowels and consonants, syllable structure, short /i/ deletion, vowel coalescence, /n/ insertion/retention, stress, and /t/ in the imperative.
- **Course 1 writing/orthography:** the proposed 12-theme syllabus identifies essential learner-facing topics not supplied by those nine pilots: a verified alphabet/letter inventory; Avasin grapheme–sound conventions; orthographic rules; spacing and half-space; punctuation; and integrated reading/writing assessment. The syllabus remains explicitly proposed, not approved. The historical 25-topic sequence has not been recovered.
- **Course 2:** 40 learner-facing Harsini grammar/morphology drafts are present, including the later additions 31–40. The 24-theme-to-40-draft map and 40-topic crosswalk are provisional coverage documents, not an authenticated official lesson sequence. The historical numbering conflict around 35–40 remains unresolved.
- The presence of exercises, quizzes and answer material in the drafts is structural evidence only; it does not certify linguistic accuracy, dialect scope, Sorani pedagogical wording, or assessment validity.

### 35.2. Publication-readiness decision

| Gate | Course 1 | Course 2 |
|---|---|---|
| Learner drafts exist | 9 Harsini phonology pilots | 40 Harsini grammar/morphology drafts |
| Scope matches course title | Not yet: basic writing/orthography sequence incomplete | Broadly related, but sequence and scope need approval |
| Historical numbering authenticated | No | No; 35–40 conflict unresolved |
| Source and dialect checks | Partial; bounded audits recorded, audio/speaker review open | Partial; multiple bounded audits, remaining source/audio/speaker and copy review |
| Exercises and answer keys | Structural presence in pilots; pedagogical validation open | Structural presence in drafts; pedagogical validation open |
| Final editorial approval | Open | Open |
| Catalog activation | Not approved | Not approved |

### 35.3. Required next work, in order

1. **Course 1:** complete a learner-facing Avasin writing/orthography sequence, keeping Avasin editorial conventions distinct from Harsini phonological description; obtain approval for the syllabus before assigning final lesson numbers.
2. **Course 2:** settle the authoritative syllabus and 35–40 numbering issue from original records, not from the current draft filenames; then map each learner draft to the approved sequence.
3. **Both courses:** create a per-lesson evidence register containing source/page or corpus record, variety, example audit status, image/audio status, Sorani review status, assessment status and editorial sign-off.
4. Complete page-image and audio/speaker checks where relevant, then conduct a single course-wide linguistic and pedagogical review.
5. Only after explicit approval, update the live catalog on a reviewed branch and run navigation, accessibility, build and browser tests.

### 35.4. Clear status

The repository currently contains substantial draft material, but **neither Laki course is ready for catalog activation or live publication**. Course 1 has nine Harsini phonology pilots, not a complete basic Laki writing course. Course 2 has 40 Harsini learner drafts, but its official sequence, historical numbering and final quality gates are not closed. The pathway/preview pages on `main` remain distinct from completed learner-facing courses.

No files in `main`, `lessons/index.json`, production data or the live site were changed in this audit. No merge, deployment or activation was performed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 36. Course 1 learner-draft citation-scope audit (Lessons 01–09) (2026-12-22)

This pass fetched and inspected the nine current Course 1 learner drafts on the working branch and checked their cited Belelli section/page locators against the book's table of contents and searchable source text. It audits citation fit and scope, not the full accuracy of every pedagogical statement.

### 36.1. Lesson-by-lesson locator check

| Draft | Citation used | Locator fit | Required editorial action |
|---|---|---|---|
| 01 — Sound, letter, phoneme | Belelli §2.2, p.58 | **Narrow/insufficient for the lesson's general definitions.** The book's §2.2 is the vowel chapter; p.58 is within its minimal-pairs subsection. It may support a specific point about vowel phonemes/minimal pairs, but does not by itself source general definitions of sound, letter, phoneme or grapheme. | Add an appropriate introductory phonetics/phonology and writing-systems source for general terminology. Retain Belelli p.58 only for the specific Harsini vowel/minimal-pair point it actually supports. |
| 02 — Harsin vowel system | Belelli §2.2, pp.54–58 | **Broadly aligned.** The TOC identifies §2.2 as Vowels, with phonetic realization and minimal pairs in this page range. | Keep Harsini scope explicit; do not treat vowel phonemes as a letter inventory. Check every IPA symbol and example against printed pages/audio before approval. |
| 03 — Harsin consonant system | Belelli §2.1–§2.1.4, pp.39–53 | **Aligned.** The TOC identifies §2.1 as Consonants and its subsections across the cited range. | Preserve the draft's uncertainty flags for /ŋ/, /ɫ/ and /ř/; image/audio review remains open. |
| 04 — Syllable structure | Belelli §2.4, pp.60–62 | **Aligned.** The TOC identifies §2.4 as Syllable structure and consonant clusters. | Do not add unattested Harsini cluster examples; complete printed-page and corpus checks. |
| 05 — Short /i/ deletion | Belelli §2.5.3, p.68 | **Aligned.** The TOC identifies §2.5.3 as Deletion. | Keep the rule and examples provisional until the page and audio are checked. |
| 06 — Vowel coarticulation/coalescence | Belelli §2.5.1, pp.63–66 | **Aligned.** The TOC identifies §2.5.1 as Vowel coarticulation and coalescence. | Keep the Harsini-only scope and verify each source form and segmentation. |
| 07 — /n/ insertion/retention | Belelli §2.5.2, pp.67–68; §3.3.1, p.94 | **Potentially aligned, but split the claims.** §2.5.2 is Epenthesis, not a general heading for all /n/ retention; §3.3.1 must be checked against the exact retained-/n/ claim. | Attribute each example/rule to its exact source subsection; distinguish epenthetic insertion from morphological or lexical retention. |
| 08 — Stress | Belelli §2.6, pp.69–70 | **Aligned.** The TOC identifies §2.6 as Stress patterns. | Preserve the distinction between stress, vowel duration and other phonetic correlates; verify marks against source pages/audio. |
| 09 — /t/ in the imperative | Belelli §2.5.2, pp.67–68 | **Relevant but incomplete locator.** §2.5.2 is Epenthesis; the source's imperative/clitic discussion also occurs in §3.13.6.2, p.169, including the discussion around examples (340)–(341). | Cite both the phonological epenthesis discussion and the imperative/clitic discussion. Preserve the source's caution about whether the segment is euphonic; do not teach a categorical /t/ rule without the relevant grammatical context. |

### 36.2. Confirmed source-structure evidence

The searchable book table of contents gives the following relevant headings: §2.1 Consonants (p.39); §2.2 Vowels (p.54); §2.2.1 phonetic realization (p.54); §2.2.2 minimal pairs (p.58); §2.4 Syllable structure and consonant clusters (p.60); §2.5 Some morphophonological processes (p.63); §2.5.1 Vowel coarticulation and coalescence (p.63); §2.5.2 Epenthesis (p.67); §2.5.3 Deletion (p.68); and §2.6 Stress patterns (p.69). The source's later imperative discussion includes the /t/ segment between an imperative stem and a following clitic, and cross-refers to the epenthetic-/t/ discussion in §2.5.2.

### 36.3. Priority corrections

1. **Lesson 01 citation is not sufficient for its broad terminology.** Add a foundational phonetics/phonology and orthography source; do not imply Belelli §2.2 p.58 defines all four concepts.
2. **Lesson 09 needs a second, grammar-specific citation:** Belelli §3.13.6.2, p.169, alongside §2.5.2, pp.67–68. The source discusses /t/ in imperative forms when followed by clitics, not as a free-standing imperative suffix.
3. **Lesson 07 must distinguish insertion from retention** and map each claim to the correct cited subsection.
4. For Lessons 02–08, locator alignment is a bibliographic fit only; it is not independent validation of the learner explanations, transcriptions, examples, or Sorani wording.

### 36.4. Evidence and release status

This audit used the nine draft files, the book's searchable table of contents, and searchable text for the imperative/clitic passage. It did not complete a visual glyph-by-glyph comparison of every printed page, audio listening, or Harsini speaker review. The book and corpus describe Harsini; they do not establish all-Laki rules.

No learner draft was modified in this pass. The findings are recorded as editorial actions for the next revision. No numbering, `lessons/index.json`, `main`, merge, deployment or live activation was changed.

**External source locators checked:** Belelli (2021), *The Laki Variety of Harsin*, DOI 10.20378/irb-51703, TOC and searchable text; imperative/clitic discussion §3.13.6.2, p.169; Harsini corpus DOI 10.48564/unibafd-53x0k-zxv69.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 37. Course 1 Lessons 01, 07 and 09 source-attribution revisions (2026-12-22)

Following §36, three learner drafts were revised on the working branch to make their source claims narrower and more transparent.

### 37.1. Lesson 01 — Sound, letter and phoneme

- Removed the implication that Belelli §2.2, p.58 is the general source for definitions of sound, letter, phoneme and allophone.
- Retained Belelli §2.2.2, p.58 only as a Harsini vowel/minimal-pair reference, with an explicit statement of that limited use.
- Added a visible source gap: a foundational phonetics/phonology and writing-systems reference still needs to be selected and checked before the general definitions can be approved.
- No substitute source was invented or silently added.

### 37.2. Lesson 07 — /n/ insertion and retention

- Rewrote the source notes to distinguish the function of Belelli §2.5.2 (Epenthesis) from the separate claim of /n/ retention.
- §3.3.1, p.94 is now described as requiring exact claim-to-text verification; its section locator alone is not treated as proof of /n/ retention.
- Added an explicit editorial gate: if the cited passage does not provide a clear retained-/n/ example, the claim must remain unconfirmed or be removed.
- No Harsini examples or rules were fabricated.

### 37.3. Lesson 09 — /t/ in imperative forms

- Added Belelli §3.13.6.2, p.169, especially the discussion around examples (340)–(341), as the more direct grammatical locator for /t/ in imperative forms followed by a clitic.
- Kept §2.5.2, pp.67–68 as the epenthesis background, not as a complete source for the imperative construction.
- Tightened the scope note: do not teach /t/ as a general imperative suffix or as a general Laki rule; retain the source's construction-specific qualification.

### 37.4. Verification and limits

All three files were fetched before editing, updated using their current file SHAs, then fetched again. The revised blocks were present in the returned files.

- Lesson 01 commit: `612b55591cf1f50659528f415909316b3cf17b7b`
- Lesson 07 commit: `d9ba1de55da51eccbd75faac042d80509cd31083`
- Lesson 09 commit: `9676a0eb730c400784266db082bb7a5b558a0202`

This was a source-attribution and wording revision, not final linguistic validation. Printed-page image comparison, audio listening, Harsini speaker review, foundational-source selection for Lesson 01, and full Sorani pedagogical copy-edit remain open. No course numbering, catalog index, `main`, merge, deployment or live activation was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 38. Course 2 draft lessons 01–24 citation traceability and provenance triage (2026-12-22)

This is a first-pass citation/provenance inventory of the 24 current Course 2 draft files. It records the locators and explicit source-origin cautions visible in each draft. It is **not** a page-image audit, example-by-example validation, or approval of the provisional numbering.

### 38.1. Draft-to-source traceability snapshot

| Draft no. | Topic | Locator stated in draft | Provenance / review flag |
|---:|---|---|---|
| 01 | Word formation introduction | Belelli Ch. 4, §§4.1–4.3, pp.213–226 | Broad chapter locator; align with separate derivation, reduplication and compounding audits. Some source categories remain disputed. |
| 02 | Nouns, noun phrase, ezafe | Belelli Ch. 3, §§3.1–3.1.5, pp.71–85; Taghipour 2021 | Keep Harsini and the comparative Laki definiteness study distinct; the latter is not direct Harsin-corpus evidence. |
| 03 | Adpositions | Belelli §§3.11–3.11.3, pp.131–142 | Fattah is secondary/comparative where cited through Belelli; do not present external forms as Harsini facts. |
| 04 | Conjunctions | Belelli §3.12, pp.143–144 | Topic-specific locator; verify each paired form and preserve the limited Harsini evidence. |
| 05 | Independent and bound personal pronouns | Belelli §§3.3.1–3.3.2, pp.93–100 | Draft withholds a complete paradigm pending printed-page checks; maintain that hold. |
| 06 | Demonstratives | Belelli §3.4, pp.103–106; §3.1.6.2, pp.87–88 | Fattah form transferred via Belelli is not an independently checked Harsini corpus token. |
| 07 | Interrogatives | Belelli §3.5, pp.107–111; Fattah pp.682, 686–687, 690 via Belelli | Separate Harsini forms from Fattah-derived examples; check rare forms and printed-page symbols. |
| 08 | Adverbs | Belelli §§3.9–3.9.4, pp.126–128; Fattah p.654 via Belelli | The form zim(is)sānal is explicitly Fattah-derived, not a Belelli Harsini corpus example. |
| 09 | Adjectives and comparison | Belelli §§3.2–3.2.1, pp.89–92 | Check comparative constructions and segmentation against printed pages and audio. |
| 10 | Cardinal and ordinal numerals | Belelli §§3.7.1–3.7.2, pp.121–124; Fattah p.304 via Belelli | The -īn ordinal series is reported from Fattah and explicitly absent from Belelli's available Harsini data; do not present it as the Harsini paradigm. |
| 11 | Classifiers and measure words | Belelli §3.7.1, pp.122–123; §3.8, pp.124–125; Fattah forms via Belelli pp.321–324 | External classifier forms need source-level confirmation; do not merge them with the Harsin inventory. |
| 12 | Indefinite pronouns/adjectives | Belelli §3.6, pp.111–118; §3.6.1, pp.118–120; Fattah via Belelli | Check the cited passage for exact form and segmentation of tirik; keep mediated evidence labelled. |
| 13 | Causative/transitivizing verbs | Belelli §3.13.1.3, pp.150–151 | Locator is focused; verify productivity claims and examples separately. |
| 14 | Complex/light verbs and particles | Belelli §§3.13.2.1–3.13.2.2, pp.152–157; Fattah via Belelli | Distinguish corpus examples from Fattah-derived examples; do not treat the latter as independent Harsini attestations. |
| 15 | Present clitic copula | Belelli §§3.13.8.1, pp.173–175; §3.13.11.1, pp.179–180; Fattah via Belelli | Check each copula form and syntactic environment against source tables and audio. |
| 16 | Discourse particles/additive clitic | Belelli §§3.10–3.10.1, pp.129–130 | Preserve the discourse-function analysis as Harsini-specific and verify example segmentation. |
| 17 | Personal endings | Belelli §3.13.5, pp.159–162, Tables 12–14, examples (319)–(328); Fattah-derived example (326) | Fattah item is mediated evidence; distinguish it from the monograph's own examples and table data. |
| 18 | Infinitive and past participle | Belelli §3.13.1, p.145; §§3.13.9.1–3.13.9.2, pp.176–177; §3.14.2.3; Fattah-derived forms | Broad mixed locator; audit each construction separately. Forms attributed to Fattah (2000:513; 385ff.) remain secondary, not corpus tokens. |
| 19 | Preterite and imperfect | Belelli §§3.13.7.1–3.13.7.2, pp.169–172, Table 14, examples (342)–(347); Fattah pp.376, 378 via Belelli | Keep the -ā- variant attributed to Fattah separate from Harsini paradigms; check tables and stem alternations. |
| 20 | Perfect and pluperfect | Belelli §§3.13.8.1–3.13.8.2, pp.173–176, Tables 12–14, §3.13.11.1; Fattah p.379 via Belelli | Pluperfect illustration attributed to Fattah is mediated evidence; verify that the learner explanation does not overgeneralize. |
| 21 | Existential forms | Belelli §3.13.11.3, pp.187–188; comparison §§3.13.11.1–3.13.11.2 and §3.1.3.2 | Keep existential forms distinct from copular and possessive constructions; exact paradigmatic claims need source check. |
| 22 | Possessive verb dāštin / dir- | Belelli §§3.1.3.2, 3.3.2, 3.13.6.1–3.13.8, 3.13.12, pp.79–80, 96, 163–167, 189–190; Fattah p.505 via Belelli | Multi-section locator must be split claim-by-claim; continuous-aspect illustration is explicitly Fattah-derived. |
| 23 | Present indicative, subjunctive and imperative | Belelli §3.13.6, pp.162–168, Tables 12–13, examples (329)–(341) | Check paradigm boundaries, person endings, imperative/clitic context and source caveats; do not infer a general rule from one construction. |
| 24 | Verbal system and stem alternations | Belelli §§3.13–3.13.1.2, pp.144–150 | Broad overview locator; verify each stated alternation against its own table/example and audio. |

### 38.2. Cross-draft provenance controls

1. A form cited from Fattah through Belelli is **mediated secondary evidence** unless Fattah itself has been independently consulted. It must not be described as a token from Belelli's Harsini corpus.
2. A DOI or chapter/page range establishes traceability, not that every claim in a learner paragraph is supported by that passage.
3. Harsini evidence must remain explicitly labelled Harsini. Comparative or external Southern Kurdish material must be separately identified and must not be generalized to all Laki.
4. Exact source form, segmentation, word-by-word gloss, translation, linguistic analysis and variety provenance remain separate fields for each teaching example.
5. The source audit registers already completed for word formation are narrower than a full learner-lesson audit; their page-image coverage must not be generalized to unrelated grammar lessons.

### 38.3. Priority checks identified

- **High priority:** Lessons 01, 10, 11, 12, 14, 17–20 and 22 contain broad/mixed or mediated-source claims that need claim-by-claim separation and explicit provenance labels.
- **Paradigm-sensitive:** Lessons 05, 15, 17, 19, 20, 21 and 23 need table/page-image review before their paradigms are treated as final.
- **External-example controls:** Lessons 06–08, 10–12, 14, 17–20 and 22 must preserve Fattah-derived examples as secondary/comparative evidence.
- **Curriculum status:** These are current draft-file numbers only. The official 24-theme sequence and historical numbering conflict around 35–40 remain unresolved. This audit does not authorize renumbering or activation.

### 38.4. Verification limits and release status

The 24 files were fetched from the working branch and their visible topic headings and cited locator/provenance notes were inspected. This pass did not compare every learner example with printed page images, independently consult every Fattah page, listen to matched corpus audio, or complete speaker/editor review. No claim of those checks is made.

No learner draft, official numbering, lessons/index.json, main, merge, deployment or live activation was changed in this pass. The 40-draft crosswalk and 24-theme coverage map remain provisional planning records, not an approved syllabus.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو

## 39. Course 2 draft lessons 25–40 citation, example-provenance and editorial-risk triage (2026-12-22)

This pass inspected the 16 learner-draft files numbered 25–40, including the separately named Lesson 40 file. It records source locators and visible editorial risks. It does not certify the examples against all printed pages or audio, and it does not settle the historical numbering conflict.

### 39.1. Draft-to-source traceability snapshot

| Draft no. | Topic | Locator stated in draft | Provenance / review flag |
|---:|---|---|---|
| 25 | Passive constructions | Belelli §3.13.1.4, pp.151–152; Fattah cited via Belelli | Distinguish simple-verb passive constructions from passive-like readings of complex predicates; keep Fattah-derived examples secondary. |
| 26 | Reflexive and reciprocal forms | Belelli §3.3.3, pp.100–103; Fattah pp.292, 617 via Belelli | Fattah question/example is mediated comparative evidence; do not label it as an independently verified Harsini corpus sentence. |
| 27 | Relative and demonstrative particles | Belelli §§3.1.6.1–3.1.6.2, pp.86–88; §3.4, pp.103–106; §3.14.2.2, pp.199–201 | Three separate grammatical areas are combined; check each function against its own section and do not imply one unified particle class without explicit analysis. |
| 28 | Verb bīn ‘be/become’ | Belelli §3.13.11.2, pp.181–187; comparison with §§3.13.11.1 and 3.13.8; Fattah comparative | Preserve the distinction between lexical verb bīn and copular/existential constructions; Fattah is comparative, not direct Harsini corpus evidence. |
| 29 | Modal and negative prefixes | Belelli §§3.13.3–3.13.4, pp.157–159; §2.5.1, pp.63–66; example (341), §3.13.6.3, p.168 | Several functions and a phonological process are combined; audit each prefix/function separately. The imperative example is construction-specific and should not be generalized. |
| 30 | Adjectives used adverbially | Belelli §3.9.2, p.127 | Draft limits the claim to temporal adverbial use of certain adjectives; preserve that narrow scope and do not claim productive conversion unless demonstrated. |
| 31 | Negative indefinites | Belelli §3.6, p.116, examples (196)–(200) | The draft says ahad(ī) is attested in the corpus only with hüč/hīč; do not teach independent use as an attested Harsini form. Searchable-text and source-register checks are documented, but audio/speaker validation remains open. |
| 32 | Adpositional clitics and verbal particles | Belelli §§3.11.1–3.11.2, pp.131–141, example (238); §3.13.2.2, pp.155–157, examples (301)–(303), (308) | Keep adpositional clitic and verbal particle analyses distinct despite similar shapes. The locator/example-number pairing for (238) needs a direct page check; do not assume the broad page span validates it. |
| 33 | Prepositions, bound pronouns and morphophonology | Belelli §3.11.1, pp.135–136, examples (248)–(252) | Source gloss includes unresolved EU?; draft correctly preserves it as uncertain rather than inventing an expansion. However, this unresolved gloss token appears in learner examples and quiz material, so the lesson is not learner-ready until resolved or explicitly removed from assessment. |
| 34 | Circumpositions and postposed clitics | Belelli §3.11.3, pp.141–142, examples (287)–(293); §3.13.2.2, p.155 | Draft preserves seven source examples and notes that some lack an overt first preposition and are unclear in the source. Keep those uncertainty notes; do not fill missing elements. |
| 35 | Secondary prepositions arin/varin | Belelli §3.11.2, pp.140–141, examples (282)–(284) | Draft correctly cautions that relation/translation varies by context; maintain source-specific case/role distinctions and avoid forcing a single equivalent. |
| 36 | Disjunctive and negative paired conjunctions | Belelli §3.12, p.144, examples (299)–(300) | Draft explicitly notes that no full sentence example is supplied for na … (=ö) na on the cited page. Do not invent a sentence for the learner. |
| 37 | Postverbal particles | Belelli §3.13.2.2, pp.155–157, examples (301)–(303), (308), plus =ow; Fattah examples labelled secondary | Draft labels the Fattah examples, including the imperative example, as external rather than core Harsini corpus evidence. Preserve this boundary and verify example numbering/page correspondence. |
| 38 | Complex verbs, light verbs and lexical alternation | Belelli §§3.13.1.3–3.13.1.4, pp.150–152; §3.13.2.1, pp.153–155; example (331), §3.13.6.2, p.166 | Draft distinguishes passive-like readings in complex predicates from simple-verb passive morphology. Preserve the retracted/unsupported =a hypothesis as excluded; do not reintroduce it as a rule. |
| 39 | Definite suffix vs clitic =a | Belelli §3.1.3.1, pp.74–75, examples (30)–(38) | Preserve distinction among stress-bearing definite suffix -a/-ka, clitic =a, and other homographic a forms. Existing cross-check against PR151 audit is cross-document consistency, not independent audio or full page-image validation. |
| 40 | Indefinite suffixes -e, -ī, -īk | Belelli §3.1.3.2, pp.77–79, examples (43)–(50) | Draft explicitly avoids assigning a stable semantic contrast to -e and -ī where source evidence suggests near-free variation; preserve the limited Harsini scope. Prior PR151 cross-check is not independent audio/speaker validation. |

### 39.2. Critical editorial findings

1. **Lesson 33 contains unresolved source gloss code EU?.** The draft preserves the source uncertainty, which is methodologically preferable to guessing. But the token is still present in learner-facing segmentation and assessment prompts. Before release, either resolve it from the source gloss key and page image or remove/replace the affected assessed item with a verified example. Do not silently expand EU?.
2. **Lesson 32 needs a direct locator check for example (238).** The cited section/page span and the example's placement must be checked against the printed page. The distinction between adpositional =ar and verbal =(a)r remains important and must not be collapsed.
3. **Lessons 27 and 29 have multi-part scopes.** Their separate constructions/functions should be source-mapped independently rather than treated as a single uniform paradigm.
4. **Lessons 34 and 36 correctly preserve source gaps.** Missing prepositions and absent full sentence examples must remain unresolved; do not supply reconstructed learner sentences as if attested.
5. **Lessons 25, 26, 28 and 37 include mediated or comparative evidence.** Clearly label Fattah material as secondary/comparative and keep it outside the Harsini corpus inventory.
6. **Lessons 39–40 have a useful prior cross-document check.** That is a consistency check between drafts and PR151 registers, not a replacement for page-image, audio, dialect-speaker and Sorani copy-edit review.

### 39.3. Historical numbering and scope safeguard

The file set contains draft files numbered 25–40, but these file numbers do not establish the authoritative historical course sequence. Prior recovery records still document a numbering conflict around lessons 35–40. The 40-file set is a working collection, not proof that the original course had 40 lessons or that each topic belongs at its current position. Do not renumber, merge, delete or publish based solely on this draft-file numbering.

### 39.4. Verification limits and release status

The 16 files were fetched from the working branch and their headings, cited source locators, source-origin notes and visible uncertainty markers were inspected. This pass did not independently inspect every printed page image, listen to every matched audio file, independently consult all cited Fattah pages, or complete Harsini speaker and Sorani editorial review. No such completion is claimed.

No learner draft, course numbering, lessons/index.json, main, merge, deployment or live activation was changed in this pass. Course 2 remains a set of research-backed learner drafts awaiting source, curriculum and editorial gates.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 40. Lesson 33 gloss-code resolution: EU? (2026-12-22)

A targeted lookup of Belelli's own abbreviation table resolves the uncertainty recorded in §39 for Course 2 Lesson 33.

### 40.1. Source key and interpretation

Belelli's Table 3, “List of abbreviations and symbols,” defines:
- EU = **euphonic**.
- ? = **doubtful**.

Therefore the source string EU? is not an unknown/unidentified gloss label. It is the abbreviation EU with a question mark qualifying the analysis: “euphonic?” / a doubtful euphonic analysis. The learner explanation must retain both pieces rather than translate the whole string as “unknown marker.”

The source's §3.11.1 discussion on printed pp.135–136 explicitly uses EU? in examples (248)–(250), where the nasal /n/ appears between the preposition (or cliticized preposition) and the bound pronoun. The source key supports decoding the label, while the question mark still signals that the author's analysis is tentative.

### 40.2. Lesson file revision

Updated:
laki/learner-drafts/Course2_Lesson33_Harsini_Prepositions_Bound_Pronouns_Morphophonology_Learner_Draft_2026-12-22.md

The revision:
1. explains EU as euphonic and ? as doubtful;
2. no longer treats EU? as a wholly unknown gloss code;
3. updates the teaching explanation and the short quiz so learners distinguish the abbreviation from its uncertainty marker;
4. adds Table 3 to the lesson bibliography.

Commit: 75be0dc52ecc8597806bd1101db95e4c7a17ce07. The updated lesson was fetched back from the working branch and the revised glossary explanation and quiz item were verified.

### 40.3. Limits

This resolves the **abbreviation**, not every linguistic question about the status of the inserted/retained nasal. The question mark must remain. The three example forms and their page-image details, corpus audio alignment, and Harsin speaker review remain subject to the broader release gates. No wider claim about all Laki varieties is licensed by this source.

No course numbering, lessons/index.json, main, merge, deployment or live activation was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 41. Course 2 Lesson 32 — direct source-location verification for example (238) (2026-12-22)

A targeted inspection of the searchable full-text copy of Belelli (2021), §3.11.1, located example (238) in the paragraph immediately following the discussion of the directional clitic variant =ar.

### 41.1. Exact source placement and contrast

- Printed page: **134**.
- Section: **§3.11.1, Primary prepositions**.
- Example: **(238)**, corpus reference [5:50].
- The preceding paragraph describes directional clitic =a and its possible variant =ar (=r after vowels), illustrating the prepositional use with baʕd=ar māŋ-hā ‘after (several) months’ [1:73].
- The next sentence explicitly distinguishes an identical-looking form used with the verb dā-/de- ‘give’ to specify ‘hit, beat, strike’; example (238) then shows verbal =ar and =r glossed PART.

This directly supports Lesson 32's central contrast: a prepositional/directional clitic and a verbal particle can be formally similar without sharing the same grammatical function. The exact page/example mismatch risk flagged in §39 is resolved at the searchable-text level.

### 41.2. Lesson revision and verification

Updated:
laki/learner-drafts/Course2_Lesson32_Harsini_Adpositional_Clitics_and_Verbal_Particles_Learner_Draft_2026-12-22.md

The lesson now:
1. gives the precise locator §3.11.1, printed p.134, example (238);
2. adds a source-placement note explaining the immediate contrast with the preceding prepositional =ar;
3. narrows the bibliography entry for example (238) rather than leaving it inside a broad page range.

Commit: 7e2aa3e5e108b7fd72af24edb254e887bd3d7ae8. The updated file was fetched back; the exact page locator and note were verified.

### 41.3. Evidence limits

The consulted full-text copy is a searchable text rendering of the monograph, not an independent inspection of the printed page image. Thus page-image typography, transcription glyphs, and layout still require visual verification. Audio [5:50] and speaker review remain open. The direct text check does not establish a rule for all Laki varieties.

No catalog, official numbering, lessons/index.json, main, merge, deployment or live activation was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## §42 — پشکنینی ڕاستەوخۆی نموونەکانی پارچەکردار لە وانەی ٣٢
- لە دەقی PDFی بەردەستدا، §3.13.2.2 «Verbs with verbal particles» لە لاپەڕەی چاپکراوی ١٥٥ دەست پێدەکات. نموونەکانی (301) `=ör`، (302) `=ör`، (303) `=(e)r` و (308) `=ā` بە ڕیز لە لاپەڕەکانی ١٥٥–١٥٦ هاتوون؛ نموونەی (310) `dar qār kird-ø=ow` لە لاپەڕەی ١٥٧ە. ئەم ژمارەیە و شوێنە لە سەرچاوەی وانەی ٣٢دا زیاد کرا.
- سەرچاوە بە ڕوونی دەڵێت `=ow` تەنیا یەک جار لە هارسین لەگەڵ `kird-/ka-` تۆمار کراوە؛ لە شێوەزارەکانی «لەکی-کرماشان»دا بە گشتی نییە و `=ā` لە شوێنی ئەو بەکاردێت، بەڵام لە شێوەزارەکانی تری کوردیی باشووردا باوە. دەقی وانەکە بۆ ئەوە وردتر کرا.
- پشکنینەکە پشتبەستووە بە دەقی PDFی خوێنراو/گەڕان‌پێکراو و شوێنی لاپەڕەی چاپکراو؛ هێشتا پشکنینی وێنەی چاپی، گوێگرتن لە فایلە دەنگییەکان و پەسەندکردنی قسەکەری هارسین ئەنجام نەدراوە. هیچ گۆڕانکارییەک لە کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەکراوە.


## §43 — پشکنینی نموونەکانی وانەی ٣٣ و وردکردنەوەی گڵۆسی EU?
- نموونەکانی (248)–(252) لە §3.11.1، لاپەڕەکانی چاپکراوی ١٣٥–١٣٦، لە دەقی PDFدا بە فۆرم و گڵۆسی وانەکە هاوتا بوون. سەرچاوە لە (248) دەڵێت /n/ لە نێوان `va` و جێناوی بەستراودا دەردەکەوێت؛ لە (249)–(250) هەمان ڕەفتار لە شێوەی بەستراوی `=a`دا دەردەکەوێت. (251) `ařā=y` و (252) `ař=e=a` هەروەها لە شوێنی دروستدا پشتڕاست کران.
- دەقی سەرچاوە لە Table 3دا `EU` بە `euphonic` و `?` بە `doubtful` پێناسە دەکات. لەبەر ئەوە، لە وانەدا گڵۆسی `EU?` پارێزراوە و وەرگێڕانی نادروستی «نیشانەی نادیار/دەنگی پەیوەندیدەر» لە ڕوونکردنەوە و واتای وشەبەوشەدا چاک کرا. ئەمە مانای ئەوە نییە کە هەموو زیادبوونی /n/ بە دڵنیایی euphonic ـە؛ پرسیارەکە لە سەرچاوەدا هێشتا نیشانەی گومان هەڵدەگرێت.
- لە پەڕەی ١٣٦دا سەرچاوە فۆرمی `ařyān` بە شێوەی بەڵگەدار دەخاتەڕوو و دەڵێت `*ařāyān` تۆمار نەکراوە؛ ئەمە لە وانەدا وەک تێبینیی مۆرفۆفۆنۆلۆژیی سەرچاوەیی هێڵدراوەتەوە، نەک وەک ڕستەی دروستکراو.
- پشکنینەکە لەسەر دەقی PDFی خوێنراو/گەڕان‌پێکراوە؛ پشکنینی وێنەی چاپی، هاوتەریبکردنی دەنگ و دەق، و پەسەندکردنی قسەکەری هارسین هێشتا ماون. هیچ گۆڕانکارییەک لە کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەکراوە.


## §44 — پشکنینی شوێن و فۆرمی سەرچاوەی وانەی ٣٤
- گەڕانی دەقی PDFی Belelli (2021) §3.11.3 پشتڕاستی کردەوە کە پێناسە و هەموو نموونەکانی (287)–(293) لە لاپەڕەی چاپکراوی ١٤٢ن؛ بۆیە ئاماژەی گشتیی «لاپەڕەکانی ١٤١–١٤٢» لە وانەدا ورد کرایەوە بۆ لاپەڕەی ١٤٢.
- سەرچاوە دەڵێت پێکهاتەکان لە `va/=a` وەک بەشی پێشەوە و `=(a)rā`، `=(i)rā`، `=arā` و `=ā` وەک نیشانە دواوەکان پێک دێن؛ هەروەها لە [1:61] و [1:112] گۆڕاوی ئەگەری `=ava` باس دەکات کە لەوانەیە پاشگری کوردیی باشوور بێت لە شوێنی `=ā`ی هارسینی. ئەم سنووردارییە لە دەقی وانە زیاد کرا.
- نموونەکانی (287)–(293) و گڵۆسەکانیان لە دەقی PDFدا لەگەڵ دەقی وانەکە بەراورد کران؛ نموونەکانی (292) و (293) بە ڕوونی بەکارهێنانی نیشانەی دواوە بە تەنیا پیشان دەدەن و سەرچاوە فەرمانیان نادیار دەزانێت. سەرچاوە پەیوەندییەکی ئەگەری لە نێوان نیشانە دواوەکان و پارچەکردارەکانی §3.13.2.2 دەخاتەڕوو، بەڵام سروشتی پەیوەندییەکە ڕوون نییە.
- پشکنینەکە لەسەر دەقی PDFی گەڕان‌پێکراوە؛ هێشتا وێنەی چاپی، خوێندنەوەی دەنگی [5:52] و نموونەکانی تر، و پەسەندکردنی قسەکەری هارسین پێویستن. هیچ کەتەلۆگ، `main` یان ماڵپەڕێکی زیندوو نەگۆڕدرا.


## §45 — پشکنینی سەرچاوەی وانەی ٣٥: `arin/varin`
- §3.11.2 «Secondary prepositions» لە دەقی PDFی Belelli (2021)دا، نموونەکانی (282)–(284) لە لاپەڕەی چاپکراوی ١٤١ن. فۆرم و گڵۆسی سەرچاوە بەراورد کران: (282) `arin=e` بە `to=BP.3SG`؛ (283) `arin=ī` بە `from=BP.3SG`؛ (284) `varin=ī=a` بە `with=BP.3SG=IND`.
- سەرچاوە لە هەمان شوێندا دەڵێت `varin/arin` لە داتای بەردەستدا تەنیا لەگەڵ جێناوی بەستراو دەردەکەون و دەتوانن پەیوەندیی Source/Origin، Goal/Recipient یان Means/Instrument دەرببڕن. وانەکە ئەم سنوورەی بەڵگەیەی بە شێوەی ڕوونتر هێشتەوە و ئاماژەی لاپەڕەی سەرچاوەی بۆ لاپەڕەی ١٤١ ورد کرا.
- لە نموونەی (284)دا `=a`ی کۆتایی بە `IND` گڵۆس کراوە؛ لەگەڵ `varin=ī` تێکەڵ نەکراوە. هاوشێوەییی /n/ لە `varin` و `va-n` بەڵگەی یەکسانیی مۆرفۆلۆژی نییە.
- ئەم پشکنینە لەسەر دەقی PDFی خوێنراو/گەڕان‌پێکراوە؛ وێنەی چاپی، هاوتەریبکردنی دەنگ و دەق، و پەسەندکردنی قسەکەری هارسین هێشتا ماون. هیچ گۆڕانکارییەک لە کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەکراوە.


## §46 — پشکنینی سەرچاوەی وانەی ٣٦: هاوەڵبەندیی هەڵبژاردن و نەخێرکردن
- §3.12، لاپەڕەی چاپکراوی ١٤٤، نموونەکانی (299)–(300) پشتڕاست کران: (299) `yā`ی تاک بۆ هەڵبژاردنی نێوان Sahne و Harsin؛ (300) `yā ... yā` بە `řün=a` و `har_če`. لە نموونەی (300)دا `=ö` نییە، هەرچەندە پێناسەی سەرچاوە بە هەڵبژاردەیی دەیناسێنێت.
- `na ...(=ö) na` لە §3.12دا وەک «neither ... nor» تۆمار کراوە، بەڵام نموونەی ڕستەیی لەو شوێنەدا نییە. بەدواداچوون لە §3.14.1، لاپەڕەی چاپکراوی ١٩٦، نموونەی (412)ی دۆزییەوە: `na jin=am na āyimīzā-yk=am`، گڵۆسی سەرچاوە `neither sprite=COP.PRS.1SG nor human.being-INDF1=COP.PRS.1SG`.
- وانە نوێکرایەوە بۆ زیادکردنی نموونەی (412) بە ئاماژەی جیاواز بۆ §3.14.1؛ بەڵگەی ئەم نموونەیە نابێت بە هەڵە بە §3.12 ببەسترێتەوە. `=a`ی نموونەکانی (299) و (300) بە `IND` پارێزراوە و لە `yā` جیا کراوەتەوە.
- ئەم پشکنینە لەسەر دەقی PDFی گەڕان‌پێکراوە؛ پشکنینی وێنەی چاپی و هاوتەریبکردنی دەنگ و دەق و پەسەندکردنی قسەکەری هارسین هێشتا ماون. هیچ گۆڕانکارییەک لە کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەکراوە.


## §47 — پشکنینی سەرچاوەی وانەی ٣٧: پارچەکردارییەکانی دوای کردار
- §3.13.2.2ی Belelli (2021)، لاپەڕەکانی چاپکراوی ١٥٥–١٥٧، بۆ `=ör` نموونەکانی (301)–(302)، بۆ `=(e)r` نموونەی (303)، بۆ `=ā` نموونەی (308)، و بۆ `=ow` نموونەی (310) دەهێنێتەوە. فۆرم و گڵۆسەکانی وانە لەگەڵ دەقی گەڕان‌پێکراوی سەرچاوە بەراورد کران.
- چاکسازیی گرنگ: Belelli لە پێناسەی `=(e)r`دا `=(a)r` وەک گۆڕاوێکی ئەگەری ئاماژە پێدەکات؛ وانەکە ئەم سنوورەی زیاد کرد، بەڵام `=(a)r`ی وەک شێوەی بەڵگەدار لە نموونەی (303)دا ناناسێنێت.
- سەرچاوە نموونەکانی `dir-` (304)–(306) لە Fattah (2000) وەک پێشگری کردار دەخاتەڕوو، بەڵام دەڵێت لە داتای سەرەکیی هارسین پشتگیریی زیاتر بۆی نییە. وانەکە جیاوازیی ئەم بەڵگە لاوەکییەی ڕوونتر کردەوە.
- سەرچاوە لە کۆتاییی §3.13.2.2دا زانیاریی پارچەکردارییەکان بە provisional دەزانێت. دۆخی وانە بە ڕوونی وەک ڕەشنووس هێڵرایەوە؛ پشکنینی وێنەی چاپی، دەنگ و قسەکەری هارسین هێشتا پێویستە. هیچ گۆڕانکارییەک لە کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەکراوە.


## §48 — پشکنینی سەرچاوەی وانەی ٣٨: کردارە ئاڵۆزەکان و کردارە سووکەکان
- سەرچاوەی ڕاستەوخۆی لیستی کردارە سووکەکان §3.13.2.1، لاپەڕەی چاپکراوی ١٥٣ی Belelli (2021) ـە؛ §3.13.1.3–3.13.1.4 بەشەکانی causative و passive ـن و نابێت وەک شوێنی ئەم لیستە بنووسرێن. ئاماژەی وانە چاک کرا.
- لیستی سەرچاوە بۆ `kird-/ka-`، `bī-/bu-`، و CVC ـەکانی `tamām`، `gwim` و `řad` پشتڕاست کرا. سەرچاوە `bī- (> wī-) / bu- (> wu-)` دەنووسێت و باس لەوە دەکات کە زۆرجار وەک هاوتای ناگواستنەوەیی یان پاسێڤ‌ئاسای کردارە گواستنەوەییەکان کار دەکەن؛ ئەمە هەمیشەیی نییە.
- نموونەی (331) `mi arā=t ča diris ka-m?` لە §3.13.6.2، لاپەڕەی چاپکراوی ١٦٦یە، نەک بەڵگەی خشتەی لیستی §3.13.2.1. وانەکە ئەم دوو بەڵگەیەی جیا کردەوە و ئاماژەی لاپەڕەی وردی زیاد کرد.
- لە وانەدا CVC وەک ناوی بەشی ناوەڕۆکیی کردارە ئاڵۆزەکە ڕوون کراوەتەوە؛ خشتەکە بە پەیوەندیی وشەیی سنووردار کرا و لە گشتاندنی یاسای بەرهەمدار دوور کەوتەوە. دەقی PDF گەڕان‌پێکراوە؛ پشکنینی وێنەی لاپەڕە، دەنگ و قسەکەری هارسین هێشتا پێویستە. هیچ کەتەلۆگ یان بڵاوکردنەوەی زیندوو نەکرا.


## §49 — پشکنینی سەرچاوەی وانەی ٣٩: نیشانەی ناسراویی و فۆرمە هاوشێوەنووسەکانی `=a`
- §3.1.3.1ی Belelli (2021)، لاپەڕەکانی چاپکراوی ٧٤–٧٦، نموونەکانی (30)–(38) بە دەقی گەڕان‌پێکراو بەراورد کران. بنەمای جیاکردنەوەی suffix ـی ناسراویی `-a/-ka` لە کلیتیکەکان بە ستڕێس و گڵۆسی مۆرفۆلۆژیی سەرچاوە پشتڕاست کرا.
- سێ هەڵەی نووسینی فۆرمی سەرچاوە لە ڕەشنووسدا چاک کران: (31) `šü-á` نەک `šū-á`؛ (32) `šǘ=a` نەک `šū́=a`؛ (35) `tiɫā-ka` نەک `tilā-ka`. فۆرمەکان بە شێوەی سەرچاوە پارێزران.
- چاکسازیی زاراوەیی: `=a` لەم وانەیەدا یەک کلیتیک بە یەک کارکرد نییە؛ فۆرمە هاوشێوەنووسەکان بە گڵۆسی `IND`، `DRCT` و `COP.PRS.3SG` دەردەکەون. وانەکە ئەم جیاوازییەی ڕوون کردەوە بۆ ئەوەی فێرخواز هەموویان بە یەک مۆرفیم تێنەگات.
- نموونەی (37) سڕینەوەی ڤاوڵی `-ka` پێش `=yān` پیشان دەدات؛ سەرچاوە هەروەها دەڵێت نیشانەی ناسراویی لەگەڵ جێناوی بەستراوی خاوەندارێتی هەڵبژاردەییە و ئەگەر هەبێت لەوانەیە جەخت زیاد بکات. وانەکە سنووری ئەم ڕێسایەی پاراست.
- دەقی سەرچاوە گەڕان‌پێکراوە و پەڕەکانی چاپکراوی ٧٤–٧٦ی پشتڕاست دەکات؛ پشکنینی وێنەی پەڕە و هاوتەریبکردنی دەنگی کۆرپەس هێشتا ماوە. هیچ گۆڕانکارییەک لە کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەکراوە.


## §50 — پشکنینی سەرچاوەی وانەی ٤٠: پاشگرە نەناسراوییەکان و ئارتیکڵی `ye`
- §3.1.3.2ی Belelli (2021)، لاپەڕەکانی چاپکراوی ٧٧–٧٩، بەراورد کرا. نموونەکانی (43)–(50) لە ڕەشنووسدا هەبوون؛ پشکنینەکە ئەوەی پشتڕاست کردەوە کە `-e` و `-ī` لە دەقی هەرسینی بەردەستدا وەک شێوەی نزیک لە جێگۆڕکێی ئازاد دەردەکەون، `-ī` کەمێک زۆرترە، بەڵام یاسای دابەشبوونی ورد نییە.
- سەرچاوە `-īk` بە شێوەیەکی باو لە پێش توخمێکی لکێنراوی دوایی دەناسێنێت؛ بەڵام `-ī`یش لە هەمان ژینگەدا تۆمار کراوە (48). هەروەها لە هەرسین کۆتاییی /k/ لە پاشگری نەناسراوی بەبێ لکاندنی توخمێکی دوایی ناپارێزرێت؛ ئەم وردەکارییە لە ڕەشنووسدا پێویستی بە ڕوونکردنەوەی زیاتر هەبوو.
- نموونەی (51) `xišt=i tiɫā-īk=a` لە لاپەڕەی ٧٩ زیاد کرا؛ ئەمە بەڵگەی بەکارهێنانی `-īk` لەگەڵ کۆپولای کلیتیکییە.
- ئارتیکڵی نزیکەیی `ye` لە ژمارەی `yak`ەوە هاتووە و پێش گروپی ناو دێت. نموونەکانی (52) و (53) زیاد کران بۆ پیشاندانی بەکارهێنانی `ye` لەگەڵ پاشگری نەناسراویی؛ جیاوازیی ئارتیکڵی پێش‌ناو و پاشگری لکێنراو پارێزرا.
- سەرچاوە هەروەها بەکارهێنانی پاشگرە نەناسراوییەکان لەگەڵ `hüč`، `čan`، `har` و `če` تۆمار دەکات؛ ئەم بەکارهێنانانە هەمیشە واتای تاکایەتی نادەن. تێبینییەکی سنووردار بۆ ڕێگریکردن لە گشتاندنی نادروست زیاد کرا.
- پشتڕاستکردنەوە لەسەر دەقی PDFی گەڕان‌پێکراوە (بە تایبەتی §3.1.3.2، نموونەکانی 43–58)؛ پشکنینی وێنەی لاپەڕە چاپکراوەکان، دەنگ/کۆرپەس و قسەکەری هارسین هێشتا ماون. هیچ کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §51 — زیادکردنی ڕەشنووسی زیادە بۆ دووبارەبوونەوە و لێکدانی وشەکان
- پشکنینی خشتەی پۆششی 24 بابەت و crosswalk ـی 40 ڕەشنووس، بۆشاییی وانەیەکی سەربەخۆی دووبارەبوونەوە و لێکدانی وشەکانی دیاری کرد. بەشی 4ی Belelli (2021) §4.2، لاپەڕەکانی چاپکراوی 218–220 و §4.3، لاپەڕەکانی 220–225 بەڵگەی ڕاستەوخۆی ئەم بابەتەن.
- ڕەشنووسی زیادەی بێ‌ژمارە دروست کرا: `laki/learner-drafts/Course2_Supplementary_Candidate_Reduplication_and_Compounding_Harsini_Learner_Draft_2026-12-22.md`. ناوەڕۆکەکە جۆرەکانی دووبارەبوونەوە (ڕاستەوخۆ، هاودەنگ، پەیوەستکەری دەنگی، گۆڕینی دەنگ، واتای گشتی و دابەشکەر)، لێکدانی هاوبەش و دیاریکەر، و جیاوازیی `=a)، `-a-` و `-a) جیا دەکاتەوە.
- نموونەکان لە دەقی سەرچاوەی خوێنراو وەرگیراون: `töntön)، `zīzī)، `taktak)، `kizakiz)، `qwitöqāt)، `düredür)، `qāčāqömāčāq)، `jaŋimaŋ)، `damřü)، `žinšü)، `šübirā)، `birāžin)، `kwiř pādišā)، `mič das` و `dit=a büčk-aɫ-a`. نادڵنیاییی سەرچاوە لە `düredür` و هەندێک پێکهاتەدا پارێزراوە.
- خشتەی پۆششی 24 بابەت نوێکرایەوە بۆ ئەوەی ئەم فایلە وەک candidate ـی زیادە پیشان بدات؛ بەڵام ژمارەی وانەکانی کۆرس نەگۆڕدرا و ڕەشنووسەکە بە «وانەی 41» ناونرا.
- پشکنینی وێنەی لاپەڕە چاپکراوەکان، هاوتەریبکردنی دەنگ و دەق، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی ڕێنووسی ئاڤاسین هێشتا پێویستن. ئەم candidate ـە بەڵگەی هەرسینە، نەک وانەی بەراوردی هەموو لەکی. هیچ کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §52 — زیادکردنی ڕەشنووسی ڕستەسازی و جۆرەکانی ڕستەی لکێنراو
- بە پشتبەستن بە §3.14ی Belelli (2021)، لاپەڕەکانی چاپکراوی 195–212، ڕەشنووسی پێشنیاری بێ‌ژمارە دروست کرا: `laki/learner-drafts/Course2_Supplementary_Candidate_Harsini_Clause_Types_and_Subordination_Learner_Draft_2026-12-22.md`.
- ناوەڕۆکەکە هاوپەیوەندیی هاوتا، لکاندنی ڕستەکان، ڕستەی تەواوکەر، ڕێژەیی، هاوەڵکاری و مەرجی دەگرێتەوە؛ نموونەکانی (416)، (417)، (420)، (424)، (428)، (432) و (454) بە فۆرمی سەرچاوە، دابەشکردن، گڵۆس و وەرگێڕان هێنراونەتەوە. نموونە لاوەکییەکانی Fattah بە سەرچاوەی ڕاستەقینەیان نیشان دراون.
- جیاوازیی نیشانەی ڕێژەیی `=ī` لە پاشگری نەناسراویی `-ī` و جێناوی بەستراوی `=ī` ڕوون کراوەتەوە. هەروەها سنووری Indicative/Subjunctive بە پێی واتا و ڕادەی ئەگەری ڕووداوەکە نیشان دراوە، نەک وەک یاسای بێ‌هەڵبژاردە.
- خشتەی پۆششی 24 بابەت نوێکرایەوە: بۆشاییی جۆرەکانی ڕستە تا ڕادەیەک candidate ـی هەیە، بەڵام وانەی ڕیزبەندیی وشەکان و information structure هێشتا جیاوازن و پڕ نەکراونەتەوە.
- دەقی PDFی گەڕان‌پێکراو و ToCی سەرچاوە بنەمای ئاماژەدانە؛ پشکنینی وێنەی لاپەڕە چاپکراوەکان، دەنگ/کۆرپەس، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی زمانەوانی هێشتا پێویستن. هیچ ژمارەی وانەی کۆتایی دانەنرا و هیچ کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.



## §53 — پشکنینی ناوەڕۆکی ڕەشنووسی ڕستەسازی و فراوانکردنی بەڵگەی ڕاستەوخۆ
- §3.14ی Belelli (2021) بە دەقی PDFی گەڕان‌پێکراو لە شوێنی لاپەڕە چاپکراوەکانی 195–212 بەراورد کرا؛ ToC شوێنی بەشەکان بە ڕوونی دەستنیشان دەکات: coordination p.195، subordination p.197، complement clauses p.197، relative clauses p.199، adverbial clauses p.202 و conditional clauses p.208.
- پشکنینەکە بۆشایییەکی گرنگی ڕەشنووسی پێشوو دیاری کرد: هاوپەیوەندیی هاوتا تەنیا بە `yā` ناسێنرابوو. بەڵگەی سەرچاوە `=ö`، `na ...(=ö) na`، `či ...(=ö) či`، `yā`، `valī` و دانانی ڕستەکان بەبێ نیشانەی ئاشکراش دەگرێتەوە؛ بۆیە نموونەی (411) و ڕوونکردنەوەی ئەم پەیوەندییانە زیاد کران.
- بەشی تەواوکەر وردتر کرا بۆ جیاکردنەوەی ڕێکەوتی ئاماژەیی و مەرجی، حاڵەتی counterfactual، و بەکارهێنانی complementizer بۆ دەقی ڕاستەوخۆ. بەشی ڕێژەیی فراوان کرا بۆ جۆری ناوەندیی cleft و ڕستە ڕێژەیییە نادیارەکان.
- بەشی هاوەڵکاری لە تەنیا نموونەی کاتی (432) فراوان کرا: جۆرەکانی ئامانج، ئەنجام، هۆکار و دانپێدانان بە ئاماژەی نموونەکانی (445)، (449)، (451) و (453) نیشان دران. سەرچاوە بە ڕوونی دەڵێت لە داتای هەرسینی بەردەستدا نموونەی هاوەڵکاریی بەراوردی نییە؛ ئەم سنوورە پارێزرا.
- فایلی ڕەشنووس نوێ کرایەوە و دوای نوێکردنەوە لە GitHub دووبارە خوێندرایەوە؛ لە پشکنینی دووبارەدا 9 هێڵی دارای backtick ـی ناتەواو چاک کران؛ پاش چاکسازی 130 backtick هەیە و هەموو هێڵەکان هاوسەنگن. ئەمە پشکنینی ساختارییە، نەک پەسەندکردنی زمانی یان گۆڕینی دۆخی بڵاوکردنەوە.
- پشکنینی وێنەی چاپکراو، هاوتەریبکردنی دەنگ/دەق، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی ڕێنووسی ئاڤاسین هێشتا ماون. هیچ ژمارەی وانەی کۆتایی دانەنرا و هیچ کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.



## §54 — پشکنینی بەڵگەی ڕیزبەندیی توخمەکانی ڕستە
- لە کتێبی Belelli (2021)دا بەشی §3.14 «Notes on Syntax» و پێکهاتەی Coordination، Subordination و جۆرەکانی ڕستەی لکێنراو پشکنرا؛ ناونیشانی بەشەکان و شوێنی لاپەڕەکان لە ToCدا پشتڕاست کران (چاپکراو: pp.195–212).
- گەڕان بە دەستەواژەکانی «word order»، «basic order»، «Subject and Object» و «SOV» لە دەقی بەردەستدا هیچ بەشی سەربەخۆ یان یاسایەکی ڕاستەوخۆی ڕیزبەندیی توخمەکانی ڕستەی نەدۆزییەوە. ئەمە بەڵگەی نەبوونی هەموو باسێکی ڕیزبەندی لە تەواوی کتێبەکە نییە؛ تەنیا دەستنیشانکردنی سنووری ئەو بەشەیە کە بۆ ڕەشنووسی syntax پشکنرا.
- §3.14 لە جیاتی یاسایەکی گشتیی ڕیزبەندی، لەسەر ئەرکی پەیوەندیی نێوان ڕستەکان، complementizer ـی `ki` و گۆڕاوەکانی `ka/gi/ga`، و جیاوازیی نێوان Subjunctive بۆ eventuality/uncertainty و Indicative بۆ reality دەوەستێت. نموونەی (416) پەیوەندیی ڕستەکان بە juxtaposition پیشان دەدات؛ نموونەیەکی تاک بە تەنیا ناتوانێت یاسای گشتیی SOV یان ڕیزبەندیی هەموو توخمەکان بسەلمێنێت.
- بڕیاری پشکنین: هیچ وانەیەک بە ناونیشانی «SOVی هەرسینی» یان یاسایەکی هاوشێوە دروست نەکرێت بەبێ داتای corpus و سەرچاوەی ڕاستەوخۆ. بابەتی constituent order و information structure لە coverage map ـدا بە بۆشاییی بەڵگەیی دیاری کرا؛ پێویستی بە لێکۆڵینەوەی corpus-based و سەرچاوەی زیادە هەیە.
- Coverage map نوێ کرایەوە؛ ئەم تۆمارە هیچ ژمارەی وانە، سیلابس، کەتەلۆگ یان دۆخی بڵاوکردنەوە ناگۆڕێت. هەموو کارەکان لە برانچی کاردا ماون و `main`/ماڵپەڕی زیندوو دەستکاری نەکراون.



## §55 — سەرچاوەی سەربەخۆ بۆ ڕیزبەندیی وشە و شوێنی کردار
- سەرچاوەی سەربەخۆی Rasekh-Mahand (2024)، بەشی «The Laki of the Ahl-e Haqq community in Češin: Some morphosyntactic features»، پ.236ی چاپکراو، پشکنرا. نووسەر لەکی بە OV بەڵام بە ئاراستەی head-initial دەناسێنێت؛ ئەم تێبینییە لە چوارچێوەی لەکیی Češin و بەراوردی لەگەڵ هەرسینە، نەک یاسایەکی ڕەهای هەموو زاراوەکان.
- سەرچاوەی Kazemi (2020)، “The Verb ‘ha’ in Laki Language from the Perspective of the Head-complement Parameter; A Typological Approach”، *Theory and Practice in Language Studies* 10(9)، pp.1060–1065، DOI: 10.17507/tpls.1009.07، پشکنرا. لە pp.1062–1063دا 30 کردار لەگەڵ PP پۆلێن دەکات: 18 head-initial، 12 دوو ڕەفتاری head-initial/head-final، و 0 head-final تەنیا لەو خشتەیەدا. کردارەکەی `ha` بە پێی tense، polarity، mood و جەخت ڕەفتاری تایبەتی هەیە (pp.1063–1064).
- سنووری گرنگ: Kazemi لەسەر verb+PP و `ha` سەرنج دەدات؛ ئەم داتایە بە تەنیا ڕیزبەندیی تەواوی S/O/V یان هەموو پێکهاتەکانی ڕستە ناسەلمێنێت. ناسنامەی زاراوە و مەیدانی کۆکردنەوەی نموونەکان پێویستی بە پشتڕاستکردنەوەی زیاتر هەیە.
- تێبینیی بەراوردی لە فایلێکی توێژینەوەییی جیاوازدا دروست کرا: `laki/research-drafts/Harsini_and_Laki_Word_Order_Comparative_Source_Audit_2026-12-22.md`. Coverage map نوێ کرایەوە بۆ ئەوەی سەرچاوە سەربەخۆکان دیاری بکات، بەڵام دۆخی بابەتەکە هێشتا Partial ـە.
- بڕیاری فێرکاری: هیچ یاسایەکی ڕەهای SOV بۆ هەرسین یان هەموو لەکی دانەنرێت. پێویستە corpusی هەرسین بەپێی کردار، جۆری ڕستە، tense/mood، polarity، PP و جەخت کۆد بکرێت؛ نموونەکان بە زاراوە و سەرچاوەوە دیاری بکرێن.
- ئەم پشکنینە بۆشاییی «سەرچاوەی سەربەخۆ نییە» کەم دەکاتەوە، بەڵام وانەی فێرخواز، سیلابسی پەسەندکراو، یان دۆخی بڵاوکردنەوە دروست ناکات. هیچ کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §56 — پشتڕاستکردنەوەی کۆرپەسی فەرمیی دەق و دەنگی هەرسین
- تۆماری فەرمیی University of Bamberg بە DOI: 10.48564/unibafd-53x0k-zxv69 پشکنرا. داتاسێتەکە دەقی PDF و دەنگی WAV لەخۆدەگرێت؛ حەوت دەقی هەڵبژێردراو لە هەرسین تۆمار کراون، لە 10ی کانوونی دووەمی 2014 تا 27ی شوباتی 2014.
- ناوی فایلی دەقی گشتی `laki-harsin_all-texts.pdf` و قەبارەی 1.4 MB، هەروەها فایلی دەنگەکان بە قەبارەی 514 MB، لە تۆماری داتاسێتەکەدا پشتڕاست کرانەوە.
- پەڕەی تۆمار و metadata بەردەست بوون، بەڵام داگرتن/کردنەوەی PDF ـی دەقەکان لە ژینگەی ئێستادا سەرکەوتوو نەبوو. بۆیە هیچ ڕستەیەکی کۆرپەس بە ڕاستەوخۆ کۆد نەکرا و هیچ ئەنجامی نوێی S/O/V لە داتای دەقەکان وەرنەگیرا.
- فایلێکی پشکنینی بەراوردی نوێکرایەوە: `laki/research-drafts/Harsini_and_Laki_Word_Order_Comparative_Source_Audit_2026-12-22.md`، بە بەشی 5 بۆ سنووری دەستگەیشتن و ڕێکاری پشکنینی داهاتوو.
- هەنگاوی داهاتوو: دەستگەیشتن بە PDF ـی `laki-harsin_all-texts.pdf` و دەنگە هاوتاکان؛ کۆدکردنی هەر نموونەیەک بە ژمارەی دەق، لاپەڕە/ڕستە، دابەشکردنی مۆرفۆلۆژی و جۆری ڕستە. تا ئەو کاتە هیچ وانەیەکی SOV یان یاسای گشتیی ڕیزبەندیی هەرسین پەسەند ناکرێت.
- هیچ کەتەلۆگ، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا؛ کارەکان لە برانچی کاردا ماون.


## §57 — بەڵگەی چاپکراو لەسەر ستانداردنەبوونی ڕێنووسی لەکی و ڕێڕەوی کۆرسی یەکەم
- توێژینەوەی Ahmadi, Azin, Belelli & Anastasopoulos (2023)، “Approaches to Corpus Creation for Low-Resource Language Technology: the Case of Southern Kurdish and Laki”، SIGUL 2023، پشکنرا.
- بەشی 2.4، پ.3ی چاپکراو، بە ڕوونی دەڵێت لەکی سیستەمی نووسین/ڕێنووسی ستانداردی نییە؛ نووسینی فارسی-عەرەبی یان شێوازی کوردکراوی لاتینی هەڵبژاردەییە و نەبووەتە هەڵبژاردەیەکی باو و جێگیر.
- بەشی 4.3، پ.4ی چاپکراو، دەڵێت کۆرپەسی هەرسین بە ترانسکریپشنی زانستیی ئێرانی نووسراوە؛ یەکێک لە حەوت دەقەکان interlinearized ـە بە گڵۆسی مۆرفیم‌بە‌مۆرفیم. داتاکە حەوت چیرۆکی نەریتی لە چوار قسەکەرەوەیە، بۆیە بەڵگەی دەنگی و سنووری جۆری دەق دەبێت لەبەرچاو بگیرێت.
- بەشی 5.2، پ.5، کێشەی پێکەوەنووسینی پێکهاتە فرەوشەییەکان و لکاندنی پەیوەندەکان/پێشگرەکان بە وشەکانی دەوروبەر لە داتای کوردیی باشوور پیشان دەدات. ئەمە ئاگادارییە بۆ دیزاینی وانەی بۆشایی و نیم‌مەودا، نەک یاسایەکی ڕاستەوخۆی هەرسین.
- فایلێکی نوێ دروست کرا: `laki/research-drafts/Laki_Orthography_and_Writing_Standard_Evidence_Audit_2026-12-22.md`. هەمان بەڵگە بۆ سیلابسی پێشنیارکراوی کۆرسی یەکەم زیاد کرا.
- بڕیاری کاری: ستانداردی نووسینی ئاڤاسین تەنیا وەک ڕێنمایی/پێشنیاری پڕۆژە پێشکەش بکرێت، نەک وەک ستانداردێکی فەرمی یان کۆمەڵایەتیی سەلمێنراوی هەموو لەکی. پێویستە بەشداریکردنی قسەکەرانی چەند ناوچە و هەڵسەنگاندنی ئاسانخوێنی و قبوڵکردن بۆ پەسەندکردن.
- نۆ ڕەشنووسی فۆنۆلۆژیی هەرسین بە تەنیا کۆرسی «ڕێنووسی سەرەتایی و لەکی» پڕ ناکەنەوە؛ بابەتەکانی پیت/گرافیم، هاوتایی دەنگ و نووسین، بۆشایی/نیم‌مەودا، پاشگر/کلیتیک، خاڵبەندی و نووسینی دەق هێشتا پێویستن.
- هیچ کەتەلۆگ، ژمارەی وانەی مێژوویی، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §58 — ڕەشنووسی فێرخواز بۆ مۆدیولی «زمان، جۆری زمان و ڕێبازی توێژینەوە»
- فایلێکی فێرخواز دروست کرا: `laki/learner-drafts/Course1_Intro_Language_Variety_and_Research_Method_Learner_Draft_2026-12-22.md`.
- ناوەڕۆک: ئامانجەکانی فێربون؛ جیاکردنەوەی زمان و جۆری زمان؛ ناساندنی هەرسینی هەرسین؛ جیاکردنەوەی هەرسین و کوهدەشت؛ فۆرمی سەرچاوە/ترانسکریپشن/دەنگ/پێشنیاری ڕێنووسی ئاڤاسین؛ کارتی سەرچاوە؛ 5 پرسیاری تاقیکردنەوە؛ کلیلەوەڵام؛ سەرچاوەکان.
- مۆدیولەکە بێ‌ژمارەیە و بە ڕەشنووسی فێرخواز بۆ پێداچوونەوە نیشان کراوە؛ نەک ژمارەی مێژووییی وانەی یەکەم و نەک وانەی چالاککراو.
- هیچ نموونەی وشەییی لەکیی خەیاڵی زیاد نەکراوە. مۆدیولەکە فێرخواز ڕێنمایی دەکات نموونەکان لە سەرچاوەی ڕاستەوخۆ و بە لاپەڕە/ژمارەی نموونەوە وەربگرێت.
- پشتگیریی سەرچاوە: Belelli (2021) §§1.0–1.6، pp.1–37؛ Ahmadi et al. (2023) SIGUL؛ Grieve et al. (2025) چوارچێوەی جۆری زمان و سنووری کۆرپەس. هەموو ئەنجامە تایبەتەکانی هەرسین بە هەرسین سنووردار کراون.
- پشکنینی پێکهاتە: سەردێڕ، ئامانج، 8 بەش، کویز، کلیلەوەڵام، سەرچاوە و کۆتاییی ئاڤاسین هەیە؛ 6,843 پیت/نیشانە؛ هیچ inline-code delimiter ـێک نییە بۆ ئەوەی هاوسەنگی پێویست بێت.
- پێویستییە ماوەکان: پێداچوونەوەی زمانەوانی و ڕێنووسی سەربەخۆ، پەسەندکردنی زاراوەی فێرکاری، پشکنینی سەرچاوەکان و ڕاهێنان لەگەڵ فێرخواز؛ پاشان تەنیا بە پەسەندی خاوەن پڕۆژە ژمارەدانان و چالاککردن.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §59 — ڕەشنووسی فێرخواز: پیت، گرافیم، دەنگ و فۆنیم
- فایل: `laki/learner-drafts/Course1_Letter_Grapheme_Sound_and_Phoneme_Learner_Draft_2026-12-22.md`.
- ناوەڕۆک: پێناسە و جیاوازیی دەنگ، فۆنیم، پیت و گرافیم؛ چوار ئاستی پشکنین؛ ڕاهێنانی پۆلێنکردن و هەڵەدۆزی؛ 5 پرسیاری کویز و کلیلەوەڵام؛ سەرچاوەکان.
- بڕیاری پاراستنی بەڵگە: هیچ inventory ـی پیت یان فۆنیمی لەکی و هیچ هاوتایییەکی پیتی لە خۆوە دانەنراوە. وانەکە تەنیا چەمکەکان فێر دەکات و داوای بەڵگەی تایبەتی زمان دەکات.
- سەرچاوەی بنەڕەتی: Ahmadi et al. (2023)، کە لەکی بە خاوەنی ستانداردی نووسینی یەکگرتوو نازانێت و ترانسکریپشنی کۆرپەسی هەرسین لە ڕێنووسی فێرخوازانە جیا دەکاتەوە؛ Belelli (2021) بۆ مەودای هەرسینی هەرسین.
- پشکنینی پێکهاتە و فایلی فێرخواز لە قۆناغی داهاتوودا دەبێت بکرێت؛ هەڵسەنگاندنی زاراوە، ئاسانخوێنی و پەسەندی مامۆستا/قسەکەران ماوە.
- پەیوەندی بە سیلابس: بابەتی C و بەشێک لە F؛ پاشکۆی §11ی سیلابسی پێشنیارکراو نوێ کرایەوە.
- هیچ ژمارەی مێژوویی بۆ وانەکە دانەنرا؛ `lessons/index.json`، `main` و ماڵپەڕی زیندوو نەگۆڕدراون.


## §60 — پشتڕاستکردنەوەی وردەکاریی سیستەمی بزوێنی هەرسین و نوێکردنەوەی وانەی 2
- وانەی 2 نوێکرایەوە: `laki/learner-drafts/Course1_Lesson02_Harsin_Vowel_System_Learner_Draft_2026-12-21.md`.
- بە پشتبەستن بە Belelli (2021) §2.2، pp.54–58، نۆ فۆنیمی inventory ـی سەرەکی بە نیشانەکانی سەرچاوە تۆمار کران: `/ī, ü, u, i, e, ö, o, a, ā/`.
- دوو دەنگی نزیک لە /e/ و /o/ کە لە وشە قەرزگیراوە فارسییە کەمتر یەکخراوەکاندا وەک فۆنیمی سنوری باس کراون، لە inventory ـی سەرەکی جیا کرانەوە.
- وردەکاریی سەرچاوە لەسەر گرنگیی کوالیتی/ڕەنگی بزوێن بەرامبەر درێژی و نیشاندانی تاقیکاریی درێژی لە ترانسکریپشن تۆمار کرا.
- هەمان بەڵگە لە `Laki_Orthography_and_Writing_Standard_Evidence_Audit_2026-12-22.md` §5 زیاد کرا.
- سنووری بەڵگە: ئەم inventory ـە بۆ هەرسینە؛ خشتەی 5 پێویستی بە پشکنینی وێنەی چاپکراو هەیە پێش گواستنەوەی ڕێکخستنی شوێنی نیشانەکان. هیچ پیت یان یاسای ڕێنووسی ئاڤاسین لەم کارەوە دەرنەهێنرا.
- پشکنینی دووبارەی هەردوو فایل و پشتڕاستکردنەوەی ناوەڕۆک پێویستە لە دوای نوێکردنەوەدا ئەنجام بدرێت؛ هیچ گۆڕانکارییەک لە `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەکراوە.


## §61 — پشکنینی خشتەی کۆنسۆنانتەکانی هەرسین و وردەکاریی وانەی 3
- وانەی 3 نوێکرایەوە: `laki/learner-drafts/Course1_Lesson03_Harsin_Consonant_System_Learner_Draft_2026-12-21.md`.
- پشتڕاستکردنەوە لە Belelli (2021) §2.1، pp.39–40 و خشتەی 4: لیستی 24 کۆنسۆنانت، سێ نیشانەی نادڵنیا /ŋ, ɫ, ř/، سێ فۆنیمی سنووری /ʔ, ġ, ʕ/ و دوو نیمەبزوێنی /w, y/.
- وردەکاریی /ʔ/، /ġ/ و /ʕ/ زیاد کرا؛ جیاوازیی نیشانەی ترانسکریپشنی /ġ/ و بەهای فۆنێتیکی [ɣ] ڕوون کرایەوە. تێبینی کرا کە <ʕ> هەمیشە بە مانای دەرکردنی دەنگی [ʕ] نییە.
- خشتەی پوختەی پۆلەکان زیاد کرا و ئەستێرە/کەوانەکان وەک نیشانەی دۆخی فۆنیمیی نادڵنیا/سنووری ڕوون کرانەوە.
- سەرچاوە لە §1.6 و §2.1 کەمیی شیکردنەوەی ئەکوستیکی و پێویستیی پشکنینی داهاتوو لەگەڵ قسەکەرانی شارەزا باس دەکات؛ ئەم سنوورە لە وانەدا پارێزراوە.
- هیچ گشتاندنێک بۆ هەموو شێوەزارەکانی لەکی نەکرا؛ هیچ پیتی ڕێنووسی ئاڤاسین لە نیشانەکانی IPA/ترانسکریپشنەوە دەرنەهێنرا.


## §62 — پشتڕاستکردنەوەی پێکهاتەی هەجای هەرسین و نوێکردنەوەی وانەی 4
- وانەی 4 نوێکرایەوە: `laki/learner-drafts/Course1_Lesson04_Harsin_Syllable_Structure_Learner_Draft_2026-12-21.md`.
- سەرچاوە: Belelli (2021)، §2.4، pp.60–63، Table 6 و §§2.4.1–2.4.2.
- شێوە بنەڕەتییەکان V، VC، VCC، CV، CVC، CVCC زیاد کران؛ CV و CVC وەک جۆرە زۆرترینەکان دیاریکران.
- شێوە سنوورییەکان CVCCC، CCV، CCVC، CCVCC بە نموونەکانی سەرچاوە جیا کرانەوە.
- ڕێساکانی دەستپێکی هەجا و کۆتایی هەجا، دەرکەوتنی کۆمەڵەکۆنسۆنانت لە دەرکردنی خێرا بە سڕینەوەی بزوێنی لاواز، سنووری سێ کۆنسۆنانت لە onset، و کۆمەڵەی دەگمەن لە coda تۆمار کران.
- نموونەکانی دابەشکردنی هەجا لە وشەی ناوەوە زیاد کران: `čir.kin`, `kwir.dī`, `češ.ma`, `haš.tā(d)`; خاڵەکان وەک نیشانەی سنووری هەجا ڕوون کرانەوە، نەک سنووری مۆرفیم یان بۆشایی.
- نائارامیی /h/ و کەمیی ڕوودانی لە کۆمەڵەکاندا تۆمار کرا.
- چوار پرسیاری تاقیکردنەوەی زیادە بۆ شێوەی هەجا، کۆمەڵەکۆنسۆنانتی سەرەتایی، خاڵی دابەشکردن و /h/ زیاد کران.
- هەموو ئەم بەڵگانە تایبەتن بە هارسین؛ هیچ یاسای ڕێنووسی ئاڤاسین یان گشتاندنێک بۆ هەموو لەکی لێوە دەرنەهێنرا.


## §63 — پشتڕاستکردنەوەی سڕینەوەی /i/ی کورت و نوێکردنەوەی وانەی 5
- وانەی 5 نوێکرایەوە: `laki/learner-drafts/Course1_Lesson05_Harsin_Short_I_Deletion_Learner_Draft_2026-12-21.md`.
- سەرچاوەی ڕاستەوخۆ: Belelli (2021)، §2.5.3، p.68، نموونەکانی (20)–(23)، لە وەشانی searchable ـی کتێبدا پشکنران.
- یاسای سەرەکی: بزوێنی ناوەندیی کورت /i/ زۆر نائارامە و زۆرجار لە دۆخی بێ‌جەختدا لە نێوان کۆنسۆنانتەکان دەسڕدرێتەوە.
- چوار نموونەی سەرچاوە زیاد کران: (20) کلیتیکی ڕاناوی 1SG؛ (21) کلیتیکی ڕاناوی 2SG؛ (22) نیشانەی کەسی 1PL لە فۆرمی کردار؛ (23) ستێمی کردار و نیشانەی کەسی 3PL.
- بۆ هەر نموونە فۆرمی سەرچاوە، دابەشکردنی مۆرفۆلۆژی، گڵۆس، دەنگدراو و وەرگێڕان تۆمار کران؛ کەوانەی `(i)` وەک نیشانەی بزوێنی لە فۆرمی مۆرفۆلۆژی و دەرنەکەوتنی لە دەنگدراو ڕوون کرایەوە.
- جیاوازیی /i/ی کورت و /ī/ی درێژ، و سڕینەوە بەرامبەر لاوازی/کورتبوونەوە جیا کرانەوە.
- چوار پرسیاری تاقیکردنەوەی زیادە بۆ مەرجی سڕینەوە، کەوانەی (i)، نموونەی کردار و جیاوازیی /i/ و /ī/ زیاد کران.
- بەڵگەی نووسراو پشکنرا؛ بەڵام گوێگرتن لە فایلە دەنگییەکانی کۆرپەس بۆ چوار نموونە هێشتا ماوەتەوە. هیچ گشتاندنێک بۆ هەموو لەکی نەکرا.
- locator ـەکانی کۆرپەس بۆ نموونەکان لە وانەدا زیاد کران: (20) `[1:120]`، (21) `[6:168]`، (22) `[2:24]`، (23) `[2:76]`. ئەمانە شوێنی دۆزینەوەی دەقن، نەک بەڵگەی گوێگرتن/پشتڕاستکردنەوەی WAV؛ ئەو پشکنینە هێشتا کراوەیە.

## §64 — پشتڕاستکردنەوەی کاریگەریی هاوتەریبی و یەکگرتنی بزوێنەکانی هەرسین
- وانەی 6 نوێکرایەوە: `laki/learner-drafts/Course1_Lesson06_Harsin_Vowel_Coalescence_Learner_Draft_2026-12-21.md`.
- سەرچاوە: Belelli (2021)، §2.5.1، pp.63–66، نموونەکانی (1)–(13).
- حەوت جۆری گۆڕان بە فۆرمولەی سەرچاوە زیاد کران: V (جگە لە /ī/) + /ī/ → /Vy/؛ /ī/ + /ī/ → /ī/؛ /a/ + /e/ → /e/؛ /a/ + /a/ → /a/؛ /a/ + /y/ → /ey/؛ /a,i/ + /w(i)/ → /öw/ و /a/ + /wī/ → /öü/.
- نموونەکانی (1)–(13) بە فۆرمی سەرچاوە، گڵۆسی مۆرفۆلۆژی، وەرگێڕان کاتێک لە بەشی سەرچاوەدا هەبوو، و locator ـی دەقی کۆرپەس زیاد کران.
- فۆرمە بازسازی‌کراوەکان بە ئەستێرە و دەنگدراوەکان بە IPA جیا کرانەوە؛ سنووری سەرچاوە لەسەر نەبوونی سیستەمێکی ترانسکریپشنی تەواو جێگیر پارێزرا.
- ئەم کارە تەنیا لەسەر هەرسینی هەرسینە؛ هیچ یاسایەکی گشتی بۆ هەموو لەکی یان ستانداردی ڕێنووسی ئاڤاسین لێوە دەرنەهێنرا.
- پشکنینی نووسراو لە searchable PDF کرا؛ گوێگرتن لە WAV ـی کۆرپەس و پشکنینی وێنەی لاپەڕەکان هێشتا پێویستە. هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §65 — پشکنینی سەرچاوەیی بۆ /n/ لە هەرسین
- وانەی 7 نوێکرایەوە: `laki/learner-drafts/Course1_Lesson07_Harsin_N_Insertion_Retention_Learner_Draft_2026-12-21.md`.
- سەرچاوەی سەرەکی: Belelli (2021)، §2.5.2، p.67، example (17)، و §3.3.2، pp.97–98.
- نموونەی پشتڕاستکراو: `tö-n=īž=a ma-xw-e`، گڵۆسی سەرچاوە `2SG-EU?=ADD=IND IND-eat.PRS-3SG`، locator ـی دەقی کۆرپەس `[4:151]`.
- نووسەر بە ڕوونی دەڵێت /n/ دەتوانێت زیاد بکرێت بۆ شکاندنی زنجیرەی بزوێنەکان، یان لە حاڵەتی ڕاناوە کەسییەکاندا لەوانەیە پارێزراو بێت. ئەم دوو ئەگەرە لە بەڵگەی ئێستادا جیا نەکراونەتەوە.
- وانەکە سنووری بانگەشەکەی ڕوون کردەوە؛ تەنیا بوونی /n/ لە نموونەکە پشتڕاستە، نەک یاسایەکی تەواوی زیادبوون یان مانەوە.
- فۆرمەکانی ڕاناوی بەستراو `=m` و `=t` لە §3.3.2 و سڕینەوەی /i/ لە §2.5.3 بە دیاردەی /n/ تێکەڵ نەکران.
- پشکنینی دەقی searchable PDF کرا؛ گوێگرتن لە تۆماری [4:151] و بەراوردکردنی نموونەی زیاتر هێشتا ماوەتەوە. وانەکە ڕەشنووسە و بۆ چالاککردن ئامادە نییە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §66 — پشکنینی سەرچاوەیی بۆ جەختی وشەیی هەرسین
- وانەی 8 نوێکرایەوە: `laki/learner-drafts/Course1_Lesson08_Harsin_Stress_Learner_Draft_2026-12-21.md`.
- سەرچاوە: Belelli (2021)، §2.6، pp.69–70؛ شوێنی دەقی PDF لە پشکنینەکەدا lines 3647–3718.
- یاسای وشە ناوییەکان: وشە سادە و ناوی تایبەتیی چەندبڕگەیی بە گشتی جەختیان لە بڕگەی کۆتاییە؛ هەندێک هاوەڵکار و وشەی کارکردی جەختی سەرەتاییان هەیە؛ فوکەس و بانگکردنیش جەختی سەرەتایی دەردەخەن.
- وشەی لێکدراو دەتوانێت جەختی لاوەکی لە بڕگەی کۆتاییی توخمی یەکەمدا هەبێت؛ نموونە `qwirā̀n.xwán`.
- پاشگرە جەخت‌هێنەرەکان: `-a/-ka`, `-al`, `-tir/-tirīn`, `tir` و `-im/-om`; نموونەکان لە وانەدا بە فۆرمی سەرچاوە هێڵراونەتەوە. کاتێک چەند مۆرفیمی جەخت‌هێنەر کۆدەبنەوە، دوا مۆرفیمی گونجاو جەخت وەردەگرێت.
- مۆرفیمە بێ‌جەختەکانیش دیاری کران: `-e/-ī(k)`, `=a`, پێشگرە کلیتیککراوەکان، ڕاناوە بەستراوەکان، کۆپولا، `=īš/=īž`, `=ö`, `=i` و توخمی لێکدانی `=a`.
- یاساکانی جەختی کردار بە جیاوازیی مەصدەر، ئێستا/ڕابردووی بەردەوام، نەرێنی، مەیلی خواستن، فەرمان، ڕابردووی سادە، تەواوکراو و ڕابردووی تەواوکراوەوە زیاد کران.
- سێ جووتەی جەختی جیاکەرەوەی واتا زیاد کران: `kirdín/kírdin`, `badbaxtī́/badbáxtī`, `kārī́/kā́rī`.
- نموونەکان، نیشانەکانی جەخت و locator ـەکانی [5:21] و [6:147] لە وانەدا هێڵراونەتەوە. پشکنینی دەقی PDF کرا؛ پشکنینی وێنەی لاپەڕە و گوێگرتن لە دەنگی کۆرپەس هێشتا پێویستە.
- وانەکە هێشتا ڕەشنووسە؛ هیچ یاسایەک بۆ هەموو لەکی گشتێنراو نییە. کەتەلۆگ، `lessons/index.json`، `main` و ماڵپەڕی زیندوو نەگۆڕدراون.

## §67 — پشکنینی سەرچاوەیی بۆ /t/ لە فەرمانی هەرسین
- وانەی 9 نوێکرایەوە: `laki/learner-drafts/Course1_Lesson09_Harsin_T_in_Imperative_Learner_Draft_2026-12-21.md`.
- سەرچاوەی سەرەکی: Belelli (2021)، §3.13.6.3، pp.168–169، نموونەکانی (338)–(341)؛ بە تایبەتی (340)–(341). بەشی هاوبەش: §2.5.2، pp.67–68، نموونەکانی (14)–(16).
- فەرمانی هەرسین بۆ 2SG و 2PL ڕوون کرایەوە؛ پێشگری `bi-` لە فەرمانی ئەرێنی و `na-` لە prohibitive بەکاردێت.
- نموونەی (340): `bi-ka-t=e!`، `SBJV-do.PRS.IMP.2SG-EU?=3SG`، «بیکە!». نموونەی (341): `na-kwiš-a=m!`، `NEG-kill.PRS.IMP.2SG-EU?=BP1SG`، «مەیکوژە!».
- سەرچاوە دەڵێت کلیتیک لە دوای ستێمی بزوێندار بە /t/ و لە دوای ستێمی کۆنسۆنانت‌کۆتایی بە /a/ جیا دەکرێتەوە. گڵۆسی `EU?` بە پرسیارەوە هێڵدرایەوە؛ ئەم توخمانە وەک پاشگری دڵنیای فەرمان ناسێنران.
- نموونەی (14) `bi-ka-t=ā!` لە §2.5.2 وەرگیراوە لە Fattah (2000:460)، وەک بەڵگەیەکی پەیوەندیدار جیا کراوەتەوە، نەک داتای ڕاستەوخۆی کۆرپەسی هەرسین.
- نموونەکانی (15)–(16) `bi-xw-et=e`, `bi-kwiš-et=e`, `na-firut=üt=e` و locator ـەکانی `[2:15]` و `[laki_conv_1, 31:24–31:25]` وەک بەراوردیی ژینگەی کلیتیکی زیاد کران، نەک فۆرمی فەرمان.
- سەرچاوە ئەگەری هاوشێوەسازی لەگەڵ دەرکەوتنی /t/ لە کۆتاییی کردار و کۆپولا باس دەکات؛ ڕۆڵی /t/ بە یەک شێوەی قەتعی دیاری نەکرا.
- پشکنینی searchable PDF کرا؛ پشکنینی وێنەی لاپەڕەکانی 67 و 169 و گوێگرتن لە WAV هێشتا ماوە. وانەکە ڕەشنووسە؛ کەتەلۆگ، `lessons/index.json`، `main` و ماڵپەڕی زیندوو نەگۆڕدراون.

## §68 — پاشپشکنینی وردی وانەی ٩: ناڕوونیی EU? و فەرمانی 2PL
- دوای بەراوردی ڕاستەوخۆی دەقی §3.13.6.3 لە PDF ـی Belelli (2021)، وانەی 9 زیاتر ورد کرایەوە.
- سەرچاوە فەرمانی تەنیا بۆ 2SG و 2PL دەناسێنێت؛ فۆرمەکانی 2PL لە هەندێک کرداردا دەتوانن لە ڕووی شێوەوە لە 3PL Present Subjunctive جیا نەکرێنەوە، و هەندێک جار تەنیا کۆنتێکست بڕیار دەدات.
- سەرچاوە بە ئاشکرا دەڵێت نادیارە توخمی `-t` و `-a` لە نموونەکانی (340) و (341) تەنیا euphonic بن یان شیکردنەوەی دیکەیان هەبێت؛ پەیوەندی بە /t/ی epenthetic (§2.5.2)، /a/ی پێش بەرکاری ڕاناویی (§3.3.2، footnote 109) باس کراوە. لە وانەدا `EU?` وەک گڵۆسی پرسیارلێکراو پارێزرا.
- نموونەی (341) locator ـی `[2:16]` ـی هەیە؛ لە نموونەی (340) سەرچاوە Fattah (2000:286) دەدات، نەک locator ـی کۆرپەس.
- هەندێک شێوەزاری کوردیی باشوور (Qorve، Bijār) پاشگری `-a` بۆ 2PL بەکاردەهێنن؛ ئەمە بە هەرسین تێکەڵ نەکرا.
- ئەم پاشپشکنینە لە دەقی searchable PDF و lines 704–709 لە Academia copy کرا؛ پشکنینی وێنەی لاپەڕە و گوێگرتن لە دەنگ هێشتا ماوە.
- فایل نوێکرایەوە و دووبارە fetch کرا: `laki/learner-drafts/Course1_Lesson09_Harsin_T_in_Imperative_Learner_Draft_2026-12-21.md`. کۆمیتی پاشپشکنین `3dfeea0c1a428ef86b7e1fca6b36155a0cb4b638`.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §69 — پشکنینی پێکهاتەی ١٠ ڕەشنووسی کۆرسی یەکەم و یەکخستنی کۆتاییی وانەکان
- ١٠ فایل پشکنران: دوو مۆدیولی بنەڕەتیی بێ‌ژمارە و وانەکانی ٢ تا ٩ی زنجیرەی هەرسینی هەرسین.
- پشکنینی سەرەتایی هەموو فایلەکان بەشی ئامانج/ناوەڕۆک، ڕاهێنان، تاقیکردنەوە، وەڵام و سەرچاوەی دۆزییەوە؛ بەڵام ئەمە تەنیا پشکنینی پێکهاتە بوو، نەک پشکنینی تەواوی دروستیی زمانەوانی.
- کێشەی دۆزراوە: وانەکانی ٢–٧ هەرچەند لە ناوەڕۆکدا ئاماژەیان بە کۆتاییی ئاڤاسین هەبوو، لە کۆتاییی فایلدا بە شێوەیەکی یەکسان نەیاننووسیوە. کۆتاییی فەرمی و تێبینیی پێش پەسەندکردن بۆ هەر شەش وانەکە زیاد کرا و دووبارە fetch کرا.
- فایلە نوێکراوەکان:
  - `Course1_Lesson02_Harsin_Vowel_System_Learner_Draft_2026-12-21.md` — `342b307d`
  - `Course1_Lesson03_Harsin_Consonant_System_Learner_Draft_2026-12-21.md` — `7129a208`
  - `Course1_Lesson04_Harsin_Syllable_Structure_Learner_Draft_2026-12-21.md` — `835a6e50`
  - `Course1_Lesson05_Harsin_Short_I_Deletion_Learner_Draft_2026-12-21.md` — `0f20eb4e`
  - `Course1_Lesson06_Harsin_Vowel_Coalescence_Learner_Draft_2026-12-21.md` — `f67f858a`
  - `Course1_Lesson07_Harsin_N_Insertion_Retention_Learner_Draft_2026-12-21.md` — `ee4cbcb6`
- هەموو شەش فایلەکە دوای نوێکردنەوە fetch کران و دڵنیایی لەوە کرا کە دواهێڵیان `گردەکۆ و کۆکردنەوە: سابیر ژاکاو` ـە.
- پشکنینی داهاتوو: وێنەی لاپەڕەکانی چاپکراو و دەنگی کۆرپەس بۆ نموونە و خشتەکان؛ پشکنینی زمانەوانی و پەروەردەیی بە مرۆڤ؛ پاشان پێداچوونەوەی کۆرسی نووسین/ڕێنووسی کە هێشتا بەڵگە و سیاسەتی نووسینی پەسەندکراوی پێویستە.
- ئەم کارە هیچ وانەیەکی نوێ بڵاو نەکردەوە و هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندووی نەگۆڕی.

## §70 — مۆدیولی فێرخواز: سیستەمی نووسین و ڕێنووسی پڕۆژەی ئاڤاسین
- فایل: `laki/learner-drafts/Course1_Writing_Systems_and_Avasin_Project_Orthography_Learner_Draft_2026-12-22.md`
- مۆدیولی بێ‌ژمارەی فێرخواز دروست کرا؛ دەربارەی جیاوازیی سیستەمی نووسین، ڕێنووس، ترانسکریپشنی زانستی و ڕێنماییی ئاڤاسینە.
- بەڵگەی سەرەکی Ahmadi et al. (2023)، §2.4، p.54، دەڵێت لەکی سیستەمی نووسین/ڕێنووسی ستانداردی نییە؛ §4.3، pp.55–56، کۆرپەسی هەرسین وەک داتای دەنگیی حەوت چیرۆک لە چوار قسەکەر و ترانسکریپشنی توێژەر دەناسێنێت.
- مۆدیولەکە ئەلفبێ یان inventory ـی پیت دروست ناکات؛ ڕێنماییی ئاڤاسین وەک ڕێنماییی ناوخۆییی پڕۆژە نیشان دەدات، نەک ستانداردی فەرمیی هەموو لەکی.
- ڕاهێنان، 5 پرسیاری کویز، کلیلەوەڵام، سەرچاوە و کۆتاییی ئاڤاسینی تێدایە.
- کۆمیت: `c7a3cda8aa8810152711fb5e5da15573dc25aef9`; SHAی دوای fetch: `549e71aac4aa5a22a1135ad4b3e0e3a6eb854f05`.
- دۆخ: ڕەشنووسی فێرخواز بۆ پێداچوونەوە؛ زاراوە، ئاسانخوێنی و ڕێنماییی نووسین پێویستی بە هەڵسەنگاندنی مامۆستا و قسەکەران هەیە.
- هیچ وانەیەک لە کەتەلۆگی زیندوو زیاد نەکرا؛ `lessons/index.json`، `main` و ماڵپەڕی زیندوو نەگۆڕدراون.

## §71 — مۆدیولی سنووری وشە، بۆشایی و نیم‌مەودا
- فایل: `laki/learner-drafts/Course1_Word_Boundaries_Spacing_and_Half_Space_Avasin_Draft_2026-12-22.md`
- ڕەشنووسی فێرخواز بۆ جیاکردنەوەی سنووری مۆرفیم، سنووری کلیتیک و سنووری وشەی نووسراو دروست کرا.
- نیم‌مەودای U+200C و نموونەی `دەست‌کاری` وەک ڕێنماییی ناوخۆییی ئاڤاسین ناسێنرا؛ نەک یاسای گشتیی لەکی.
- Ahmadi et al. (2023) §5.2 کێشەی بۆشایی/پەیوەستکردنی وشەکان لە کۆرپەسی کوردیی باشوور باس دەکات؛ مۆدیولەکە بە ئاشکرا ڕێگری لە گواستنەوەی ئەو داتایە بۆ هەرسین/لەکی بەبێ بەڵگە دەکات.
- مۆدیولەکە خشتەی تۆمارکردنی فۆرمی سەرچاوە، شوێنی سەرچاوە، دابەشکردنی مۆرفۆلۆژی، فۆرمی پێشنیارکراو و دۆخی بڕیار؛ 3 ڕاهێنان؛ 5 پرسیاری کویز؛ کلیلەوەڵام؛ سەرچاوە و کۆتاییی ئاڤاسینی هەیە.
- کۆمیت: `e638e98fb2c9866b865be6498753f38e42e309df`; SHAی دوای fetch: `c0f7f31513c1ddd53495acd892649606042f726d`.
- سیلابسیی پێشنیارکراو نوێ کرایەوە و پاش fetch پشتڕاست کرایەوە؛ کۆمیت `1c8d26e187123dbdcbc8217cecb5949aa305d961`.
- پێویستییە ماوەکان: تاقیکردنەوەی Unicode لە ئامێر/وێب/چاپ، پێداچوونەوەی مامۆستا و قسەکەران، و پەسەندکردنی سیاسەتی کلیتیک و پاشگر.
- مۆدیولەکە بێ‌ژمارە و ڕەشنووسە؛ کەتەلۆگ، `lessons/index.json`، `main` و ماڵپەڕی زیندوو نەگۆڕدراون.

## §72 — مۆدیولی نیشانەکانی سنووری مۆرفۆلۆژی و کلیتیک
- فایل: laki/learner-drafts/Course1_Morphological_Boundaries_Hyphen_Clitic_Equals_Harsini_Learner_Draft_2026-12-22.md
- ڕەشنووسی فێرخواز بۆ خوێندنەوەی نیشانەی هایفەن و یەکسانی لە دابەشکردنی مۆرفۆلۆژیی سەرچاوەی هەرسین دروست کرا.
- جیاوازیی -áی نیشانەی ناسراویی و =aی کلیتیک، -īی نەناسراویی و =aی DRCT، هەروەها va-n=ī و نادڵنیاییی EU? بە پشتبەستن بە Belelli (2021) §3.1.3.1 pp.74–76، §3.1.3.2 pp.77–79 و §3.11.1 pp.135–136 باس کرا.
- مۆدیولەکە ڕوون دەکاتەوە کە نیشانەکانی شیکردنەوەی سەرچاوە بە تەنیا بڕیاری بۆشایی، نیم‌مەودا یان ڕێنووسی فێرخواز نین.
- ڕاهێنان، 5 پرسیاری کویز، وەڵام، سەرچاوە و کۆتاییی ئاڤاسینی هەیە.
- کۆمیت: b557c4c0fdefd9b35d971b653db9dace2c2d925d؛ SHAی دوای fetch: edf39674f2f182c94d55fb2c719d8bc562e734c4.
- سیلابسیی پێشنیارکراو بە بەشی 14 نوێ کرایەوە؛ کۆمیت b533984fa6bc20ca7e0acd8f33933c1c54691807؛ SHAی دوای fetch: 736131cda8efee9a5ad36e0d6d631fb07466af16.
- دۆخ: ڕەشنووسی بێ‌ژمارە؛ پێویستی بە پێداچوونەوەی مامۆستا/قسەکەران و پشکنینی سەربەخۆی گڵۆس و وەرگێڕان هەیە.
- کەتەلۆگ، lessons/index.json، main و ماڵپەڕی زیندوو نەگۆڕدراون.


## §73 — پشکنینی پێکهاتەی ١٤ ڕەشنووسی کۆرسی یەکەم (2026-12-22)
- هەموو ١٤ فایلەکەی `laki/learner-drafts/Course1_*.md` لە برانچی کاردا fetch و پشکنین کران؛ بۆ هەر فایلێک سەردێڕەکان، بوونی بەشی ڕاهێنان و تاقیکردنەوە، سەردێڕی وەڵام، سەرچاوە و کۆتاییی ئاڤاسین تۆمار کرا.
- ئەنجامی پشکنینی پێکهاتە: ١٤/١٤ فایل کۆتاییی `گردەکۆ و کۆکردنەوە: سابیر ژاکاو`یان هەیە؛ هەروەها لە هەموویاندا سەردێڕی ڕاهێنان و تاقیکردنەوە هەیە.
- تەنیا ٣/١٤ فایل بە سەردێڕێکی ئاشکرا وەک «کلیلەوەڵام/وەڵامەکان» ناسراون: مۆدیولی ناساندنی شێوەزار و شێوازی توێژینەوە، وانەی 9ی دەنگ/پیت/فۆنیم، و وانەی فەرمانی هەرسین. لە ١١ فایلەکەی دیکەدا سەردێڕی وەڵام بەو شێوەیە نەدۆزرایەوە؛ پێویستە ناوەڕۆکیان بۆ دڵنیابوون لە بوونی وەڵامی ناوەکی یان کەمی وەڵامەکان بە وردی بپشکنرێت، نەک بە پێی ئەم تاقیکردنەوەیە بە یەکجار حوکم بدرێت.
- هەندێک فایل ژمارەی بەشەکان دووبارە دەکەنەوە یان دوای زیادکردنی بەشەکانی پشکنین ژمارەی بەشەکان بە شێوەیەکی نایەکسان بەردەوام دەبن؛ پێویستی بە یەکخستنی ژمارە و پشکنینی لینک/ئاماژە ناوخۆییەکان هەیە.
- ئەم پشکنینە تەنیا structural QA ـە؛ دروستیی زمانەوانی، تەواوی کلیلەوەڵام، سەرچاوەکان، هاوتاییی وەرگێڕان، وێنەی لاپەڕە و دەنگی کۆرپەس ناپشکنێت.
- هەنگاوی داهاتوو: پشکنینی ناوەڕۆکی تاقیکردنەوە و وەڵامەکان بە فایل‌فایل؛ زیادکردنی کلیلەوەڵامی پەسەندکراو بۆ ئەو وانانەی پێویستیان هەیە؛ پاشان یەکخستنی ژمارە و دووبارە پشکنینی سەردێڕ و ئاماژەکان.
- SHAی inventory پێش نوێکردنەوە: `c3976ec0248e8bac4e334a6f58518c9ae8fdac0a`. هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §74 — یەکخستنی کۆتاییی وانەکانی ٣–٧ی کۆرسی یەکەم
- وانەکانی ٣، ٤، ٥، ٦ و ٧ دووبارە fetch کران؛ کۆتاییی ئاڤاسین لە فایلەکاندا یەکسان کرا و پاش نوێکردنەوە دووبارە خوێندرایەوە.
- کۆمیتەکانی چاکسازی: وانەی ٣ `0b992dab7c1beaf66e252138e1e8df2bcd42127a`؛ وانەی ٤ `58ee3d938e1402d539734a72543bb2213fdb7b88`؛ وانەی ٥ `5539e4ac713e1a52735ff773bafa12700d8701fb`؛ وانەی ٦ `c7b03ced587ecc6a4d915bf14b7543af7bcb0228`؛ وانەی ٧ `0042c353051166b051ca9027edeb18d1d8ceb969`.
- پشکنینی ناوەڕۆک نیشانی دا کە وانەکانی ٣–٧ ڕاهێنان و تاقیکردنەوە و وەڵامی ناوەکییان هەیە؛ بەڵام سەردێڕی جیاوازی «کلیلەوەڵام» لە هەموویاندا نییە. ئەمە بە تەنیا بەڵگەی کەمیی وەڵام نییە.
- وانەی ٩ سەردێڕی «وەڵامەکان»ی هەیە، بەڵام ژمارەکردنی بەشەکان لە ٤ بۆ ٧ دەچێت و بەشەکانی ٥ و ٦ لە لیستی سەردێڕەکاندا نەدۆزرایەوە؛ پێویستی بە پشکنینی دەقی ناوەڕۆک و ڕێکخستنی ژمارەکردن هەیە، نەک گۆڕینی خۆکارانە.
- وانەی ٨ کۆتاییی ئاڤاسینی هەبوو؛ بەڵام کلیلەوەڵامی تاقیکردنەوەکە دەبێت بە وردی لەگەڵ پرسیارەکان بپشکنرێت.
- ئەم کارە تەنیا یەکخستنی کۆتایی و پشکنینی پێکهاتەییە؛ هیچ پشتڕاستکردنەوەی نوێی دەنگی، وێنەی لاپەڕە، یان دروستیی زانستی زیاد ناکات.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §75 — پشکنینی وردی وانەکانی ٨ و ٩ و چاکسازیی ژمارەکردن
- وانەی ٨: هەموو ٧ پرسیاری تاقیکردنەوە و وەڵامی ڕاست لە ناو دەقەکەدا هەبوون و پێکەوە هاوتا بوون؛ هیچ دەستکاریی ناوەڕۆکی پێویست نەبوو.
- وانەی ٩: هەموو ٣ پرسیاری تاقیکردنەوە و وەڵامەکانیان هەبوون. ژمارەکردنی بەشەکان دوای بەشی ٤ بە هەڵە لە ٧ دەستی پێکردبوو؛ سەردێڕەکان بە شێوەی بەردەوام ٥–١٣ ڕێکخران.
- سەرچاوەی وانەی ٩ پشتڕاست کرایەوە: Imperative and Prohibitive لە §3.13.6.3 ـدایە، لە لاپەڕەکانی 167–169؛ بۆیە ئاماژەی هەڵەی §3.13.6.2 لە لیستی سەرچاوەکان گۆڕدرا بۆ §3.13.6.3, pp. 167–169. بەڵگە: PDF ـی کتێبی Belelli لە Kurdipedia/UNORA، بەشی 3.13.6.3 و نموونەکانی (340)–(341).
- کۆمیتی چاکسازیی وانەی ٩: `d136c74c1628f7d595d5328a98f813ddec98d298`; SHA ـی پشتڕاستکراو: `814de6a27740918c459d10a628dba42972ab473a`.
- وانەی ٨ بێ‌گۆڕان بەجێهێڵرا؛ دۆخی پێداچوونەوەی وێنەی لاپەڕە و گوێگرتن لە WAV هێشتا کراوەیە.
- ئەم چاکسازییە ژمارەکردن و ئاماژەی سەرچاوە ڕاست دەکاتەوە؛ بەڵام پشکنینی دەنگی، پشکنینی چاپی و پەسەندکردنی فێرکاری جێی خۆیان ناداتەوە. هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §76 — پشکنینی پێکهاتەیی ٤٠ ڕەشنووسی کۆرسی دووەم
- هەموو ٤٠ فایلە ژمارەکراوەکانی `Course2_Lesson01` تا `Course2_Lesson40` لە بوڕچی `laki/learner-drafts/` لەسەر برانچی کاری پشکنین کران.
- لە هەر ٤٠ وانەدا سەردێڕی ڕاهێنان، سەردێڕی تاقیکردنەوە و تەنیا یەک کۆتاییی ئاڤاسین دۆزرایەوە؛ هیچ فایلێک لە پشکنینی پێکهاتەییدا کۆتاییی دووبارەی نەبوو.
- هەموو وانەکان ماددەی وەڵام/ڕێنمایی وەڵامیان هەبوو: لە زۆربەیاندا بەشی «وەڵامەکان» جیاوازە؛ لە وانەی ١دا وەڵامەکان لە ناو ڕاهێنان و تاقیکردنەوە دانراون؛ وانەی ١١یش بەشی هاوبەشی «وەڵامی ڕاهێنان و تاقیکردنەوە»ی هەیە.
- وانەی ٢ نموونەیەکی ڕوونی وەڵامی چوار ڕاهێنان و چوار پرسیاری تاقیکردنەوەی هەیە؛ وانەی ١١یش وەڵامی چوار ڕاهێنان و چوار پرسیاری تاقیکردنەوەی بە ئاشکرا هەیە. ئەمە پشکنینی ناوەڕۆکی ئەم دوو وانەیەیە، نەک هەموو وانەکان.
- ئەم پشکنینە تەنیا پێکهاتە، بوونی وەڵام و کۆتایییەکان دەگرێتەوە؛ دروستیی هەموو وەرگێڕان، دابەشکردنی مۆرفۆلۆژی، locator، نموونەی کۆرپەس، جیاوازیی شێوەزار و هاوتایی لەگەڵ سەرچاوە بە شێوەی تاک‌تاک پشکنین نەکراوە.
- ٤٠ ڕەشنووسەکە وەسفی هارسین/داتای سەرچاوەی دیاریکراون؛ ئەم ژمارەیە بە مانای تەواوبوونی پلانی فێرکاریی پەسەندکراو، یەکلاکردنەوەی کێشەی ژمارەکردنی کۆرسی دووەم، یان ئامادەبوونی بڵاوکردنەوە نییە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.



## §77 — پشکنینی ناوەڕۆکی کلیلەوەڵامی وانەکانی ٢–٦ی کۆرسی دووەم
- وانەکانی ٢ تا ٦ بە دەقی تەواوی پرسیار و وەڵامەکانەوە پشکنین کران؛ ئەم بەشە تەنیا هاوتاییی کلیلەوەڵام و پرسیارەکان دەسەلمێنێت، نەک دروستیی هەموو نموونە و شیکردنەوە زمانەوانییەکان.
- وانەی ٢: چوار وەڵامی تاقیکردنەوە لەگەڵ چوار پرسیارەکە هاوتان؛ بەڵام بەشی ڕاهێنان پێنج پرسیارییە و کلیلەوەڵامی جیاوازی بۆیان نییە. پێویستی بە زیادکردنی وەڵامی ڕاهێنان یان ڕێنماییی مامۆستا هەیە.
- وانەی ٣: چوار وەڵامی تاقیکردنەوە لەگەڵ چوار پرسیارەکە هاوتان؛ بەشی ڕاهێنان پێنج پرسیارییە و کلیلەوەڵامی جیاوازی بۆیان نییە.
- وانەی ٤: چوار وەڵامی تاقیکردنەوە لەگەڵ چوار پرسیارەکە هاوتان؛ بەشی ڕاهێنان پێنج پرسیارییە و کلیلەوەڵامی جیاوازی بۆیان نییە. پرسیاری na … na بە شێوەیەکی دروست وەک شێوەیەکی لیستکراو بەبێ نموونەی تەواوی سەرچاوە سنووردار کراوە.
- وانەی ٥: چوار وەڵامی ڕاست/هەڵە لەگەڵ چوار پرسیاری تاقیکردنەوە هاوتان؛ بەشی ڕاهێنان پێنج پرسیارییە و کلیلەوەڵامی جیاوازی بۆیان نییە. پشکنینی نموونەی (٩٩) بەهۆی نەبوونی دەقی تەواو لە ڕەشنووسەکەدا بە دروستی وەک خاڵی پێویستی بە پشتڕاستکردنەوە نیشان دراوە.
- وانەی ٦: بەشی پێشووی «وەڵامەکان» پێنج وەڵامی هەبوو کە لە ڕاستیدا بۆ پێنج ڕاهێنانەکە بوون، نەک بۆ چوار پرسیاری تاقیکردنەوە. ئەمە چاک کرا: سەردێڕی وەڵامی ڕاهێنان جیا کرایەوە و کلیلەوەڵامی تاقیکردنەوەی ٤ پرسیار زیاد کرا (ڕاست، هەڵە، ڕاست، هەڵە). کۆمیتی چاکسازی: `1b8a262a8ee883ee6819b7b6740070c5ce959b33`; SHAی دوای fetch: `ad141e366dae79082d9e34e714205e2f35a05b95`.
- لە وانەکانی ٢–٥دا ئەوەی کلیلەوەڵامی تاقیکردنەوە دروستە بەڵگەی تەواوبوونی وەڵامی ڕاهێنان نییە؛ بۆیە ئەو چوار وانەیە پێویستیان بە ڕێنماییی وەڵامی ڕاهێنان هەیە. هەروەها هەموو نموونەکان، گڵۆس، وەرگێڕان، locator و پەیوەندی بە لاپەڕە چاپکراوەکان و دەنگی کۆرپەس هێشتا پێویستیان بە پشکنینی سەربەخۆ هەیە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا؛ وانەکان هێشتا ڕەشنووسن و چالاک نەکراون.



## §78 — پشکنینی ناوەڕۆکی کلیلەوەڵامی وانەکانی ٧–١١ی کۆرسی دووەم
- وانەکانی ٧ تا ١١ بەراوردی پرسیار و وەڵامەکانیان بۆ ڕاهێنان و تاقیکردنەوەیان بۆ کرا؛ لەم پشکنینەدا جیاوازییەکانی ڕاست/هەڵە و هەڵبژاردەکان لەگەڵ ناوەڕۆکی وانەکاندا پشکنران.
- وانەی ٧ (پرسیارکەرەکان): ٦ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە لەگەڵ پرسیارەکان هاوتان. جیاوازیی ča/če/čī، kī، čü/čijürī و سنووری بەڵگەی kām لە دەقی وانەکەدا ڕوون کراوەتەوە؛ mar بە هەڵە وەک پرسیاری بێلایەن دانراوە و وەڵامی «هەڵە» دروستە.
- وانەی ٨ (هاوەڵکارەکان): ٦ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان. وەڵامەکانی iska، qašaŋ، سێ ئەرکی har، har je و qirī لەگەڵ بەشی وانەکە دەگونجێن؛ جیاوازیی ئەرکی وشە لە کۆنتێکستدا پارێزراوە.
- وانەی ٩ (هاوەڵناو و بەراورد): ٦ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان. ڕیزبەندیی ئاساییی هاوەڵناوی ناونیشان‌کەر دوای ناوە؛ -tir نیشانەی بەراوردی زیاتر و -tirīn پلەی بەرزترینە؛ بەراوردی یەکسانی بە jür دەردەبرێت. وەڵامەکان لەگەڵ دەقی وانەکە هاوتان.
- وانەی ١٠ (ژمارە): ٦ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان. فۆرمەکانی ژمارە بە جۆری بەڵگەیانەوە جیا کراون؛ ناوی ژمێردراو لە نموونەکانی سەرچاوەدا بە تاک دێت؛ کورتبوونەوە/لابردنی =ö و ئاگاداریی duān لە وەڵامەکاندا بە دروستی ڕەچاو کراون.
- وانەی ١١ (پۆلێنکەر و پێوانە): ٤ وەڵامی ڕاهێنان و ٤ وەڵامی تاقیکردنەوە لە پشکنینی پێشوودا بە وردی خوێندرابوونەوە؛ هەموویان لەگەڵ پرسیار و ناوەڕۆکی وانەکە هاوتان. جیاوازیی gila ـی بەڵگەدار لە فۆرمە گێڕدراوەکانی Fattah، لەوانە lam، پارێزراوە.
- لە وانەکانی ٧–١١دا کلیلەوەڵامەکان پشکنینیان تێپەڕاند؛ بەڵام ئەمە بەڵگەی پشتڕاستبوونی هەموو گڵۆس، وەرگێڕان، locator، دەنگ و وێنەی لاپەڕە چاپکراوەکان نییە. تێبینییەکانی پەسەندکردن و پێویستیی پشکنینی چاپی/دەنگی لە خودی وانەکاندا هەر ماون.
- هیچ دەستکارییەک لە ناوەڕۆکی ئەم پێنج وانەیەدا پێویست نەبوو؛ تەنیا ئەنجامی QA تۆمار کرا. هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.



## §79 — پشکنینی کلیلەوەڵامی وانەکانی ١٢–١٦ی کۆرسی دووەم
- پرسیار و وەڵامی ڕاهێنان و تاقیکردنەوەی پێنج وانەکە بەراورد کران؛ هەموو کلیلەوەڵامە ژمارەکراوەکان لەگەڵ ناوەڕۆکی وانە و دەقی پرسیارەکان هاوتان.
- وانەی ١٢ (جێناو و هاوەڵناوی نەناسراو): ٥ وەڵامی ڕاهێنان و ٥ وەڵامی هەڵبژاردەیی پشکنران؛ جیاوازی kas(ī)/hin(ī)، har čī/har kī و tir بە دروستی گەڕێندرایەوە؛ کەلێنی {xxx} بە ئەنقەست نەکراوەتەوە.
- وانەی ١٣ (کرداری هۆکار/تێپەڕکەر): ٤ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان؛ -in- لە بنەڕەتی ئێستا، -ān- لە بنەڕەتی ڕابردوو، و فۆرمی ئەستێرەدار وەک بازسازی‌کراو/نەبەڵگەدار بە دروستی جیا کرانەوە؛ واتای هۆکارکردن لە تەنیا تێپەڕکردن جیا کراوەتەوە.
- وانەی ١٤ (کرداری ئاڵۆز، کرداری سووک و توخمە پاشکردارییەکان): ٥ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان؛ cvc، جیاوازیی بەشی ناویی و کرداری، =ör، و سنووری نموونەی Fattah بە دروستی پشکنران؛ =ow بەبێ بەڵگە وەک فۆرمێکی گشتی پێشکەش نەکراوە.
- وانەی ١٥ (کۆپولای بەستراوی ئێستا): ٥ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان؛ واتای «بوون»، شێوەی =sa دوای /a/، جیاوازی =as/=e، و نادڵنیایی =ya بە دروستی ڕەچاو کراون.
- وانەی ١٦ (توخمەکانی پەیوەندیی گوتار و =īš): ٥ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان؛ فرەجۆریی پۆلەکان، ئەرکەکانی =īš، گۆڕانی شێوە بەهۆی دەنگی پێشەوە، جیاوازی (h)am و =īš و پەیوەندیی واتا بە کۆنتێکست بە دروستی ڕەچاو کراون.
- ئەم پشکنینە تەنیا هاوتاییی کلیلەوەڵام و پرسیارەکان دەسەلمێنێت؛ دروستیی هەموو فۆرم و گڵۆس و وەرگێڕان و locator و پەیوەندی بە لاپەڕە چاپکراوەکان و دەنگی کۆرپەس هێشتا پێویستی بە پشکنینی سەربەخۆیە. تێبینیی پەسەندکردنەکانی وانەکان هەر ماون.
- هیچ دەستکارییەک لە دەقی ئەم پێنج وانەیەدا نەکرا؛ تەنیا ئەنجامی QA تۆمار کرا. هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.



## §80 — پشکنینی کلیلەوەڵامی وانەکانی ١٧–٢١ی کۆرسی دووەم
- کلیلەوەڵامی ڕاهێنان و تاقیکردنەوەی وانەکانی ١٧–٢١ لەگەڵ پرسیارەکان و ڕوونکردنەوەی وانەکان بەراورد کران.
- وانەی ١٧ (کۆتاییە کەسییەکان): ٥ وەڵامی ڕاهێنان و ٥ هەڵبژاردە هاوتان؛ کۆتایی سفر بۆ سێیەمی تاکی ڕابردوو، -in بۆ دووەمی کۆی فەرمان، و -min لە čī-min بۆ یەکەمی کۆ بە دروستی ناسێنراون.
- وانەی ١٨ (بکەری ناوی و بەشداربووی ڕابردوو): ٥ وەڵامی ڕاهێنان و ٥ هەڵبژاردە هاوتان؛ هەردوو فۆرمەکە بە بنەڕەتی ڕابردوو پەیوەستن؛ -(i)n بۆ بکەری ناوی و -ā لەو دۆخەدا کە بنەڕەت بە /y/ کۆتایی دێت، لەگەڵ سنووری بەڵگەی بەشداربووی ڕابردوو، بە دروستی هاتوون.
- وانەی ١٩ (ڕابردووی سادە و بەردەوام): ٥ وەڵامی ڕاهێنان و ٥ هەڵبژاردە هاوتان؛ بنەڕەتی ڕابردوو، پێشگری ma-ی بەردەوام، نەفیی na-zānis-im، و ئاگاداریی شێوەی -ā بە دروستی ڕەچاو کراون.
- وانەی ٢٠ (ڕابردووی تەواو و پێشتر): ٥ وەڵامی ڕاهێنان و ٥ هەڵبژاردە هاوتان؛ پێکهاتەی بنەڕەتی ڕابردوو + کۆتایی کەسی + کۆپولای بەستراوی ئێستای سێیەمی تاک، ئەرکی =، نیشانەی NA بۆ /ī/ی نادڵنیا، و سنووری گشتاندن بە دروستی پارێزراون.
- وانەی ٢١ (فۆرمە بوونییەکان): ٥ وەڵامی ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ جیاوازی hā-/ha-، شوێنی دەربڕینی شوێن، سنووری تۆمارە تاکەکەسییەکەی hasim و بەراوردی bīn بە دروستی وەڵام دراون.
- هیچ کێشەیەکی دیاریکراوی کلیلەوەڵام لەم پێنج وانەیەدا نەدۆزرایەوە؛ بۆیە دەقی وانەکان نەگۆڕدرا. ئەم پشکنینە بە مانای پەسەندکردنی هەموو نموونە، گڵۆس، وەرگێڕان، locator، لاپەڕە چاپکراوە و دەنگی کۆرپەس نییە؛ تێبینییەکانی پێش بڵاوکردنەوەی هەر وانەیەک هەر ماون.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.



## §81 — پشکنینی کلیلەوەڵامی وانەکانی ٢٢–٢٦ی کۆرسی دووەم
- کلیلەوەڵامی ڕاهێنان و تاقیکردنەوەی وانەکانی ٢٢–٢٦ لەگەڵ پرسیار و ناوەڕۆکی وانەکان بەراورد کران.
- وانەی ٢٢ (کرداری خاوەندارێتی dāštin/dir-): ٥ وەڵامی ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ جیاوازی dir-ی ئێستا و dāšt-ی ڕابردوو، فۆرمی نەفیی nerim و ئەرکی یاریدەدەری dir- بە دروستی هاتوون.
- وانەی ٢٣ (ئێستای ئاماژەیی، مەرجی و فەرمان): ٥ وەڵامی ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ پێشگرەکانی ma-/bi-/na-، ناڕێکخراویی dir- و سنووری بەڵگەی فەرمانی نەفی بە دروستی پارێزراون.
- وانەی ٢٤ (سیستەمی کردار و گۆڕانی بنەڕەت): ٥ وەڵامی ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ لە kwišt- → kwiš- دەنگی /t/ و لە mird- → mir- دەنگی /d/ لادەچێت؛ ئەستێرە بە مانای فۆرمی بازسازی‌کراو بەکارهاتووە.
- وانەی ٢٥ (پێکهاتەی نەکراو): ٥ وەڵامی ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ -ir-ی بنەڕەتی ئێستا، -yā-ی بنەڕەتی ڕابردوو، و سنووری بەڵگەی کردارە سادە و ئاڵۆزەکان بە دروستی جیا کراونەتەوە.
- وانەی ٢٦ (خۆگەڕ و یەکتری): ٥ وەڵامی ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ wiž، =im، ئەرکی تەواوکەری ئامرازی و سنووری فۆرمی yaktir(ik)ī بە دروستی وەڵام دراون.
- هیچ کێشەیەکی دیاریکراوی کلیلەوەڵام لەم پێنج وانەیەدا نەدۆزرایەوە؛ دەقی وانەکان نەگۆڕدرا. ئەم پشکنینە تەنیا هاوتاییی وەڵام و پرسیار دەسەلمێنێت، نەک پشتڕاستبوونی هەموو نموونە، گڵۆس، وەرگێڕان، locator، لاپەڕە چاپکراوەکان یان دەنگی کۆرپەس. تێبینییەکانی پێش بڵاوکردنەوەی وانەکان هەر ماون.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.



## §82 — پشکنینی کلیلەوەڵامی وانەکانی ٢٧–٣١ی کۆرسی دووەم
- دەقی پرسیار و وەڵامی ڕاهێنان و تاقیکردنەوەی هەر پێنج وانەکە بەراورد کرا؛ ئەم تۆمارە تەنیا هاوتاییی کلیلەوەڵام و پرسیارەکان دەسەلمێنێت، نەک پەسەندکردنی تەواوی ناوەڕۆکی زمانەوانی.
- وانەی ٢٧ (پارتیکڵە پەیوەندی و ئاماژەییەکان): ٥ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان. جیاوازیی =īی پەیوەندی و =aی ئاماژەیی، و جیاکردنەوەی =ī لە -ī و =īی جێناوی پەیوەست لە کلیلەوەڵامدا پارێزراوە. نموونەی (426) بە ئەنقەست وەک خاڵی پێویستی بە پشکنینی چاپی جێهێڵراوە؛ نابێت بە یاسایەکی گشتی بگوازرێتەوە.
- وانەی ٢٨ (کرداری bīn): ٥ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان. بنەی ڕابردوو bī- و بنەی ئێستا bu-، جیاوازیی کۆپولا و کرداری سەربەخۆ، و سنووری فۆرمە نەسەلمێنراوەکانی imperfect و past subjunctive لە وەڵامەکاندا ڕەچاو کراون.
- وانەی ٢٩ (پێشگرە مۆدالی و نەرێنییەکان): ٥ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان. ma- + بنەی ئێستا بۆ ئاماژەی ئێستا، ma- + بنەی ڕابردوو بۆ نەریتی بەردەوام، ni-ma- بۆ نەرێنیی ئەم دوو پێکهاتەیە، و جیاوازیی =IND لە =DRCT بە دروستی هاتوون. نموونەی na-kwiš-a=m تەنیا وەک یەک بەڵگەی فەرمانی نەرێنی مامەڵەی لەگەڵدا کراوە.
- وانەی ٣٠ (هاوەڵناوەکان بە ئەرکی هاوەڵکاریی کات): ٤ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان. zü «زوو» و dīr «درەنگ» وەک دوو فۆرمی تۆمارکراو هاتوون؛ وەڵامەکان بە دروستی لە دروستکردنی ڕستەی نموونەیی یان یاسای گشتی خۆپارێزییان کردووە، چونکە کۆنتێکستی ڕستەیی لە بەڵگەی ئێستادا نییە.
- وانەی ٣١ (ناوەندە نەرێنییە نادیارەکان): ٥ وەڵامی ڕاهێنان و ٥ وەڵامی تاقیکردنەوە هاوتان. جیاوازیی *hüč*، *hīčka*، *hüč_kas* و *hīč_ahad-ī*، هەروەها جیاوازیی ناوەندی نەرێنی لە نەرێنیی کردار/بوون، بە دروستی ڕەچاو کراوە؛ دابەشکردنی ناوخۆیی *hīčka* بە دڵنیایی نەکراوە.
- لەم پێنج وانەیەدا کێشەیەکی ڕاستەوخۆی کلیلەوەڵام لەگەڵ پرسیارەکان نەدۆزرایەوە؛ دەقی وانەکان بۆیە نەگۆڕدرا. پشکنینی وێنەی لاپەڕە چاپکراوەکان، دەنگ و دەقی کۆرپەس و پەسەندکردنی قسەکەری هارسین هێشتا ماوە؛ بەتایبەتی نموونەی (426)، خشتە و فۆرمەکانی bīn، و بەڵگەی کەم بۆ بەکارهێنانی zü/dīr و فەرمانی نەرێنی.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا؛ هیچ وانەیەک لە ئەم پشکنینەدا چالاک نەکرا.


## §83 — پشکنینی کلیلەوەڵامی وانەکانی ٣٢–٣٦ی کۆرسی دووەم
- پرسیار و وەڵامی ڕاهێنان و تاقیکردنەوەی پێنج وانەکە بەراورد کران؛ لەم تۆمارەدا هاوتاییی کلیلەوەڵامەکان پشکنراوە، نەک دروستیی هەموو فۆرم و شیکردنەوەی سەرچاوە.
- وانەی ٣٢ (هاوەڵپێوەند و پارچەکردارەکانی کردار): ٥ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ جیاوازیی =arی هاوەڵپێوەندی لە =(a)rی پارچەکرداری کردار، و ئەرکی =ā، =ör و =ow بە دروستی لە وەڵامەکاندا جیا کراونەتەوە. دوو پرسیاری تاقیکردنەوە لە ڕووی نیشانەی Markdown چاک کران.
- وانەی ٣٣ (هاوەڵپێوەند، جێناوی بەستراو و مۆرفۆفۆنۆلۆجی): ٥ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ EU? وەک نیشانەی نادڵنیاری، جیاوازیی DRCT و IND، و فۆرمی ařyān لە کلیلەوەڵامدا پارێزراون.
- وانەی ٣٤ (هاوەڵپێوەندیی دوولا و نیشانە دواوەکان): ٥ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ جیاوازیی POST و PART، فەرمانی نادیاریی =rā لە نموونەی (٢٩٢)، و جیاوازیی IND و DRCT لە نموونەی (٢٩١) بە دروستی وەڵام دراون. دەقی کلیلەوەڵامی ڕاهێنان لە ڕووی نیشانەکردنی backtick و خاڵبەندی چاک کرا.
- وانەی ٣٥ (هاوەڵپێوەندە لاوەکییەکانی arin/varin): ٥ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ پەیوەندیی ئاراستە/وەرگر، سەرچاوە/بنەڕەت و ئامراز، هەروەها جیاوازیی =aی IND لە DRCT بە دروستی هاتوون.
- وانەی ٣٦ (هاوەڵبەندیی هەڵبژاردن و نەخێرکردن): ٥ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان؛ جیاوازیی yāی تاک و yā … yāی دووبارەکراو، و سنووری بەڵگەی na … (=ö) na پارێزراوە. هەڵەی شێوازیی فایل چاک کرا: \n ـە نووسراوەکان کە لە ناو دەقەکەدا دەرکەوتبوون گۆڕدران بۆ دابەشکردنی ڕاستەقینەی دێڕ؛ fetchی دوای چاکسازی ئەوەی پشتڕاست کردەوە.
- لەم پێنج وانەیەدا کێشەیەکی ڕاستەوخۆی کلیلەوەڵام لەگەڵ پرسیارەکان نەدۆزرایەوە. ئەمە بەڵگەی پەسەندکردنی فۆرمەکان، گڵۆس، وەرگێڕان، locator، لاپەڕە چاپکراوەکان یان دەنگی کۆرپەس نییە؛ پشکنینی چاپی/دەنگی و پەسەندکردنی قسەکەری هارسین هێشتا پێویستە.
- هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا؛ وانەکان هێشتا ڕەشنووسن و چالاک نەکراون.


## §84 — پشکنینی کلیلەوەڵامی وانەکانی ٣٧–٤٠ی کۆرسی دووەم
- پرسیارەکانی ڕاهێنان و تاقیکردنەوە لەگەڵ کلیلەوەڵامەکانیان بەراورد کران؛ ئەم پشکنینە هاوتاییی وەڵامەکان دەسەلمێنێت، نەک پەسەندکردنی تەواوی زمانەوانیی وانەکان.
- وانەی ٣٧ (پارچەکردارەکانی دوای کردار): ٥ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان. جیاوازیی =ör، =er، =as و =ā پارێزراوە؛ نموونەی =ow و نموونەکانی Fattah بە بەڵگەی لاوەکی و سنووردار مامەڵەیان لەگەڵدا کراوە.
- وانەی ٣٨ (کردارە ئاڵۆزەکان و کردارە سووکەکان): ٥ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان. kird-/ka- و bī-/bu-، هاوبەشیی gwim و مانای نیشانەی «—» بە دروستی لە وەڵامەکاندا ڕەچاو کراون؛ نموونەی (٣٣١) وەک بەڵگەیەکی جیاواز لە لیستی وشەیی جیا کراوەتەوە. هەڵەی نیشانەکردنی backtick لە کلیلەوەڵامی ڕاهێنان چاک کرا.
- وانەی ٣٩ (پاشگری ناسراویی و کلیتیکی =a): ٥ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان. جیاوازیی -a/-ka لە =a، گڵۆسی IND/DRCT/COP.PRS.3SG بەپێی نموونە، و بەڵگەی ستڕێس بە دروستی پارێزراون.
- وانەی ٤٠ (پاشگرەکانی نەناسراویی -e/-ī/-īk): ٧ ڕاهێنان و ٥ پرسیاری تاقیکردنەوە هاوتان. جیاوازیی پاشگرەکان لە ye، بەکارهێنانی =a بە گڵۆسی DRCT یان COP.PRS.3SG بەپێی نموونە، و شوێنی نیشانەی نەناسراویی لە کۆتاییی گروپی ناو بە دروستی لە کلیلەوەڵامدا هاتوون.
- لەم چوار وانەیەدا کێشەیەکی ناوەڕۆکیی کلیلەوەڵام لەگەڵ پرسیارەکان نەدۆزرایەوە. ئەمە بەڵگەی پشکنینی تەواوی فۆرم و گڵۆس و وەرگێڕانی سەرچاوە نییە؛ پشکنینی وێنەی لاپەڕە چاپکراوەکان، گوێگرتن لە دەنگی کۆرپەس و پەسەندکردنی قسەکەری هارسین هێشتا پێویستە.
- هەموو ٤٠ وانەی ژمارەدار کلیلەوەڵامیان پشکنراوە بەڵام ئەمە تەنیا پشکنینی کلیلەوەڵامە؛ وانەکان هێشتا ڕەشنووسن و پێویستیان بە پشکنینی زانستی/سەرچاوەیی و پەسەندکردنی پەروەردەیی هەیە. هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §85 — پشکنینی سەرچاوەییی وانەی ٣٧: پارچەکردارەکانی دوای کردار
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.2.2، لاپەڕە چاپکراوەکانی ١٥٥–١٥٧؛ دەقی PDFی گەڕان‌پذیر لە Kurdipedia وەک هاوپەڕەی دەستگەیشتن بە سەرچاوە بەراورد کرا. پشکنینەکە لەسەر دەقی هەڵگرتراوی PDF بوو؛ وێنەی چاپی لاپەڕەکان و دەنگی کۆرپەس لەم قۆناغەدا نەبینرا/نەبیسترا.
- نموونەکانی (٣٠١)–(٣٠٣)، (٣٠٧)–(٣١٠) لەگەڵ دەقی سەرچاوە بەراورد کران. ژمارەی نموونەی dar qār kird-ø=ow بە (٣١٠) دیاری کرا؛ locatorی دەنگی [4:134] پارێزرا.
- چەند ناهاوتایییەکی نووسینی سەرچاوە لە وانەکەدا چاک کران: =ōr (نەک =ör)، ī=ā، ma-par(=e)-ōr، rüň-a، min=īs، و فۆرمی لاوەکیی Fattah بە شێوەی چاپکراوی Belelli māl-a gira-im=ɛ=rā. ئەم فۆرمانە لە وانەدا بە شێوەی سەرچاوە پارێزراون.
- نموونەی (٣٠٩) لە Fattah وەرگیراوە؛ Belelli فۆرمی bi-ka-t-ā! بە هێڵکێش نووسیوە و PARTی بۆ داناوە. وانەکە چاک کرا تا هێڵکێشی سەرچاوە نەگۆڕێت بۆ =.
- فۆرمی =ow لە نموونەی (٣١٠) تەنیا یەکجار لە کۆرپەسی هارسین هاتووە؛ بۆیە وانەکە هێشتا بەڵگەکە بە تاک و سنووردار دەناسێنێت و یاسای بەرهەمداری گشتی لێوە وەرناگرێت. فۆرمی =(e)r و =(a)rیش بە هەمان سنوورداریی سەرچاوە باس کراون.
- چاکسازیی وانە لە چەند کۆمیتێکدا کرا و هەر جارە فایلەکە fetch کراوەتەوە؛ کۆمیتی کۆتاییی پاکسازی: 9197f472e7c5c8178845e63fab4631a854df394d، SHAی کۆتایی: ae8d3f45f79b8dcdccbcf61ae94db45a5bb18e8d.
- دۆخی QA: بەراوردی دەقی سەرچاوە تەواو بوو بۆ ئەم نموونانە، بەڵام پشکنینی وێنەی لاپەڕە چاپکراوەکان، هاوتەریبکردنی دەنگ/دەق و پەسەندکردنی قسەکەری هارسین هێشتا ماوە. ئەم وانەیە هێشتا ڕەشنووسە، نەک وانەی بڵاوکراوە.
- هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §86 — پشکنینی سەرچاوەییی وانەی ٣٨: کردارە ئاڵۆزەکان و کردارە سووکەکان
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.2.1، لاپەڕەکانی چاپکراوی ١٥٣–١٥٤؛ بۆ نموونەی (٣٣١) §3.13.6.2، لاپەڕەی چاپکراوی ١٦٦. دەقی PDFی ڕەسەنی Bamberg لە Unora بەراورد کرا؛ ئەمە پشکنینی دەقی PDFە، نەک پشکنینی وێنەی لاپەڕە یان گوێگرتن لە دەنگ.
- بنەمای پێناسەکە پشتڕاست کرا: بەشی ناوەڕۆکیی کردارە ئاڵۆزەکە زۆربەی واتای وشەیی هەڵدەگرێت و کرداری سووک ڕۆڵی کرداربوون و وەرگرتنی نیشانە ڕێزمانییەکان دەبینێت. سەرچاوە دەڵێت ئەم میکانیزمە لە هارسین بەرهەمدارە.
- لیستی دوو کردارەکەی وانەکە پشتڕاست کرا: PST kird-/PRS ka- و PST bī- (> wī-)/PRS bu- (> wu-). هەروەها سەرچاوە زانیاریی زیاتر لەسەر کردارە سووکەکانی āwird-/ār-، hāt-/ā(y)-، kat-، dā-/de-، girt-/gir-، xword-/xwa-، dāšt-/dir-، čī-/č-، nyā-/n-، dī-/bīn-، kišyā-/kīš- و āyšt-/āž- دەدات؛ تێبینییەکی کورت بۆ ئەم لیستە زیاد کرا تا وانەکە تەنیا دوو کرداری سووک وەک هەموو سیستەمەکە پیشان نەدات.
- خشتەی `tamām`، `gwim` و `řad` لەگەڵ لیستی چاپکراوی سەرچاوە بەراورد کرا. جیاوازیی واتایی `gwim` لەگەڵ kird-/ka- «لەدەستدان» و bī-/bu- «ونبوون»، و هەروەها `tamām` «تەواوکردن/کۆتاییهاتن» و `řad` «تێپەڕین» پارێزرا.
- لە نموونەی (٣٣١)دا فۆرمی پێشگر بە شێوەی ڕەسەنی سەرچاوە `ařā=t` چاک کرا؛ `=t` بە کلیتیکی پێشگرەکەوە بەستراوەتەوە، نەک بە کردارە ئاڵۆزەکە. فۆرمی `diris ka-m` و گڵۆسی `right do.PRS-1SG` پارێزرا. پێشگری `bi-` لە کردارە ئاڵۆزەکاندا هەڵبژاردەییە و زۆرجار ناهێڵرێت؛ ئەمە لە سەرچاوە پشتڕاست کرا.
- چاکسازیی فۆرمی `ařā=t` و تێبینیی لیستی کردارە سووکەکان لە وانەدا کرا؛ هەروەها نیشانەی Markdownی ناڕێک پاک کرایەوە. کۆمیتەکان: `9f512a2c90c283f54edf41d1b1b90a591d9d1573` و `941ede5d12f073386e2b4e04b19e9aa221a4a4e8`. SHAی کۆتاییی وانە: `8ce6675af5cccf1b4e7184951498aa83c2b9450a`.
- دۆخی QA: بەراوردی دەقی سەرچاوە بۆ ئەم خاڵانە ئەنجام درا و فایل fetch-back کرا. پشکنینی وێنەی خشتە/لاپەڕە چاپکراوەکان، دەنگ و پەسەندکردنی قسەکەری هارسین هێشتا ماوە؛ وانەکە ڕەشنووسە و ئامادەی بڵاوکردنەوە نییە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §87 — پشکنینی سەرچاوەییی وانەی ٣٩: نیشانەی ناسراویی `-a/-ka` و فۆرمە هاوشێوەنووسەکانی `=a`
- سەرچاوەی سەرەکی: Belelli (2021), §3.1.3.1، لاپەڕە چاپکراوەکانی ٧٤–٧٧، نموونەکانی (٣٠)–(٤٢). دەقی PDFی Unora/Bamberg بەراورد کرا؛ پشکنینی وێنەی چاپکراو و دەنگی کۆرپەس لەم قۆناغەدا ئەنجام نەدرا.
- بنەمای ناسراویی پشتڕاست کرا: `-a` پاشگری ستڕێس‌دارە؛ دوای ناوی کۆتایی‌هاتوو بە /ā/ شێوەی `-ka` بەکاردێت. سەرچاوە هەروەها دەڵێت نیشانەی ناسراویی لە ناوە کۆتایی‌هاتووەکان بە /a/ دەتوانێت لەگەڵ ڤاوڵی کۆتایی تێکەڵ ببێت؛ نموونەی (٣٣) `kalá` بە نیشانەی جیاکراوەوە نانووسێت.
- نموونەکانی (٣٠)–(٣٨) بە فۆرم و گڵۆسی سەرچاوە بەراورد کران. نموونەی (٣٧) لە ڕەشنووسدا `bi=a` بوو؛ بۆ `bī=a` چاک کرا. نموونەی (٣٨) و جیاوازیی `dit-a=t` و `b-e-y=a` پارێزرا.
- جیاوازیی ستڕێس بۆ ناسینەوە گرنگە: `-a`ی ناسراویی دەتوانێت ستڕێس وەربگرێت، بەڵام کلیتیکی `=a`ی پێش ma- ستڕێس‌دار نابێت. ئەم تێبینییە بە نموونەکانی (٣١) و (٣٢) پشتڕاست کرا.
- سنووری وانە فراوانتر ڕوون کرا: `=a` لە نموونەکانی ئەم وانەیەدا بە `IND`، `DRCT` و `COP.PRS.3SG` گڵۆس کراوە، بەڵام پارچەی نیشاندەریی `=a` (§3.1.6.2، لاپەڕە ٨٧) و نیشانەی پێکهاتەیی `=a` (§3.1.5.2، لاپەڕە ٨٥) فۆرمە هاوشێوەنووسە جیاوازن و نابێت بەو سێ گڵۆسە سنووردار بکرێن.
- دوو سنووری گرنگی سەرچاوە زیاد کران: نیشانەی ناسراویی بە گشتی هەڵبژاردەییە و ناوی بێ نیشانەش لە بارودۆخی دیسکۆرسدا دەتوانێت ناسراو بێت (لاپەڕە ٧٦)؛ هەروەها `-a/-ka` لە هەندێک بانگکردندا کارکردی VOC هەیە (لاپەڕە ٧٧). ئەم کارکردانە وەک سنوور تۆمار کران، نەک بە بابەتی سەرەکی وانە زیاد کران.
- کۆمیتەکانی چاکسازی: `4d201a9becb4acc02e1ac73753cd12a354ed44b9`، `2321de9f3226c44b1149bde158d84d71a1024a47` و چاکسازیی هێڵی فۆرمی سەرچاوە `4b4427336b59543fc473a014b516f781a51f4038`. SHAی کۆتاییی وانە: `76e328632f612df4a2cade83b333d3cd8a3f8d9e`؛ فایل دووبارە fetch کرا و فۆرمی `bī=a` لە هەردوو هێڵی فۆرمی سەرچاوە و دابەشکردنی مۆرفۆلۆژیدا پشتڕاست کرا.
- دۆخی QA: پشکنینی دەقی سەرچاوە و چاکسازیی ناوەڕۆک ئەنجام درا. پشکنینی وێنەی چاپکراو، هاوتەریبکردنی دەنگ/دەق و پەسەندکردنی قسەکەری هارسین هێشتا ماوە؛ وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §88 — پشکنینی سەرچاوەییی وانەی ٤٠: پاشگرەکانی نەناسراویی `-e/-ī/-īk`
- سەرچاوەی سەرەکی: Belelli (2021), §3.1.3.2، لاپەڕە چاپکراوەکانی ٧٧–٧٩، نموونەکانی (٤٣)–(٥٨). دەقی PDFی Unora و دەقی هاوتای Kurdipedia/Academia بەراورد کران. پشکنینی وێنەی چاپکراو و دەنگی کۆرپەس ئەنجام نەدرا.
- بنەمای سەرچاوە پشتڕاست کرا: `-e` و `-ī` نیشانەی نەناسراوییی بێ‌ستڕێسن؛ لە دەقەکانی هەرسین بە شێوەی نزیک لە جێگۆڕکێی ئازاد دەرکەون و `-ī` کەمێک زۆرترە، بەڵام دابەشبوونی وردیان دیاری نەکراوە. دوای ناوی کۆتایی‌هاتوو بە /a/، نیشانەکە لەگەڵ ڤاوڵی کۆتایی تێکەڵ دەبێت و /e/ دەردەکەوێت.
- `-īk` زۆرجار کاتێک دێت کە پاشگری نەناسراویی توخمێکی لکێنراوی دوایی هەبێت؛ بەڵام نموونەی (٤٨) `dit-ī=a` نیشان دەدات کە `-ī`یش لە هەمان ژینگەدا ڕوودەدات. لە هەرسین /k/ لە نەبوونی توخمێکی لکێنراوی دوایی ناپارێزرێت؛ ئەم تێبینییە لە وانەدا وەک تایبەتمەندیی هەرسین سنووردار کرا.
- نموونەکانی (٤٣)–(٥٣) بەراورد کران: `put-ī`, `dit-ī`, `mādar-e`, `dit-īk=a`, `nařadö-īk=a`, `dit-ī=a`, `pišī gwijīn-e`, `jawān=i bīkār-ī`, `xišt=i tiɫā-īk=a`, `ye žin-īk=ö ye pyā-ī`, `ye keywānu-e`. جیاوازیی کلیتیکی `=a` (DRCT/COP.PRS.3SG) و `=ö` (CONJ) لەگەڵ پاشگرەکە پارێزرا.
- نموونەکانی (٥٤)–(٥٧) کە لە ڕەشنووسی سەرەتایی تەنیا بە ناوی کوانتایفایەرەکان ئاماژەیان پێکرابوو، بە شیکردنەوەی چوارخانەیی زیاد کران: `hüč xwidā-ī`, `čan midat-ī`, `har āw-ī`, `če hösn-ī dir-ītin homa?`. ئەمە پشتڕاست دەکاتەوە کە پاشگری نەناسراویی لەگەڵ کوانتایفایەر هەمیشە تاکایەتی ناگەیەنێت.
- نموونەی (٥٨) `maxār-al-ī-tir` بە تێبینیی سنووردار زیاد کرا: خودی سەرچاوە `INDF1?` بە پرسیار نیشان دەدات و شیکردنەوەیەکی دڵنیا نییە؛ بۆیە لە وانەدا وەک یاسای پێکەوەهاتنی پاشگر و کۆ پیشان نەدرا.
- چاکسازییەکانی وانە: ژمارەی دووبارەی سەردێڕی بەشی ٤ ڕێکخرا؛ بەشەکان بۆ ١–٩ بەردەوام ژمارەدان؛ نیشانە و پەرانتێزی شکێنراوی `hüč)`، `čan)`، `har)` و `če)` چاک کران؛ پرسیارەکانی ڕاهێنان لەسەر هێڵە جیاوازەکان دانران؛ نموونەکانی (٥٤)–(٥٧) و ئاگاداریی (٥٨) زیاد کران.
- کۆمیتی چاکسازی: `273c1cc31880d8428606e973bb4efb957e2f896c`. SHAی کۆتاییی وانە: `473ecf8efd2457ff51d4bed126c1dfed4780628d`؛ دووبارە fetch کرا و سەردێڕەکان، نموونەکانی (٥٤)–(٥٧) و ڕێکخستنی ڕاهێنان پشتڕاست کران.
- دۆخی QA: پشکنینی دەقی سەرچاوە و چاکسازیی ڕەشنووس ئەنجام درا. پشکنینی وێنەی چاپکراو، هاوتەریبکردنی دەنگ/دەق و پەسەندکردنی قسەکەری هارسین هێشتا ماوە؛ وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §89 — پشکنینی سەرچاوەییی وانەی ٣٦: هاوەڵبەندیی هەڵبژاردن و نەخێرکردن
- سەرچاوەی سەرەکی: Belelli (2021), §3.12، لاپەڕەی چاپکراوی ١٤٤، نموونەکانی (٢٩٩)–(٣٠٠)، و §3.14.1، لاپەڕەی چاپکراوی ١٩٦، نموونەکانی (٤١١)–(٤١٤). دەقی PDFی Kurdipedia/Academia بەراورد کرا؛ وێنەی چاپکراوی لاپەڕە و دەنگی کۆرپەس لەم قۆناغەدا پشکنین نەکرا.
- چاکسازیی گرنگی فۆرمی سەرچاوە: نموونەی (٢٩٩) لە ڕەشنووسدا `baʕdan=a` بوو؛ بەپێی دەقی سەرچاوە بۆ `baɫdan=a` چاک کرا. لە هەمان نموونەدا `ařā` بۆ فۆرمی سەرچاوەی `arā` چاک کرا.
- نموونەی (٣٠٠) لە ڕەشنووسدا `řün=a` بوو؛ بەپێی دەقی سەرچاوە بۆ `rün=a` چاک کرا. فۆرمی `yā rün=a m-e yā har_če` پارێزرا.
- نیشانەی هاوەڵبەندی لە شێوەی سەرچاوەیی `=ō` نووسرا، نەک `=ö`. هەموو بەکارهێنانەکانی `=ö` لە وانەکەدا بۆ `=ō` گۆڕدران؛ هیچ گۆڕانکارییەک لە شێوەی `=a`ی `IND` نەکرا.
- پێناسەی `na ...(=ō) na` لە §3.12 و نموونەی (٤١٢) لە §3.14.1 بە جیا ڕوون کرانەوە. نموونەی (٤١٢) `na jin=am na āyimīzā-yk=am` و گڵۆسی `neither sprite=COP.PRS.1SG nor human.being-INDF1=COP.PRS.1SG` بە دەقی سەرچاوە پشتڕاست کرا. ئەم نموونەیە بەڵگەی بەکارهێنانی لە ئاستی ڕستەیە، بەڵام لە بەشی هاوەڵبەندیی وشە و گروپی ناو (§3.12)دا نموونەی سەربەخۆی ئەم پێکهاتەیە نییە.
- تێبینیی سنووری وانە پارێزرا: نموونەی (٣٠٠) `=ō`ی تێدا نییە، هەرچەندە پێناسەی سەرچاوە `=ō` وەک هەڵبژاردە لە نێوان دوو `yā`دا ڕێگە پێدەدات. نابێت لە فۆرمی نموونەدا زیاد بکرێت.
- کۆمیتەکانی چاکسازی: `8e7d28e546c7facdf488b2194bef83b859d77c5c` و `69f0fd1c4ce202e76d0a0938c781af8dab453ed0`. SHAی کۆتاییی وانە: `05848ad8202fdb86f4ebc8e2aefaae3fcc14b4ba`؛ فایل دووبارە fetch کرا و نەبوونی `=ö` و فۆرمە چاککراوەکانی (٢٩٩) و (٣٠٠) پشتڕاست کران.
- دۆخی QA: بەراوردی دەقی سەرچاوە ئەنجام درا؛ پشکنینی وێنەی چاپکراو، هاوتەریبکردنی دەنگ/دەق و پەسەندکردنی قسەکەری هارسین هێشتا ماوە. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §90 — پشکنینی سەرچاوەییی وانەی ٣٥: هاوەڵپێوەندە لاوەکییەکانی `arin/varin`
- سەرچاوەی سەرەکی: Belelli (2021), §3.11.2، لاپەڕە چاپکراوەکانی ١٤٠–١٤١؛ نموونەکانی (٢٨٢)–(٢٨٤) لە لاپەڕەی ١٤١. دەقی PDF و وێنەی لاپەڕەی چاپکراو پشکنین کران.
- پێناسەی سەرچاوە پشتڕاست کرا: `varin, arin` واتاکانی «from, to, with, for, after»یان هەیە؛ فۆرمە کۆتایی‌هاتووە بە /n/ ـەکان تەنیا لەگەڵ جێناوی بەستراو دەردەکەون. سێ نموونە سەرچاوە/بنەڕەت، ئاراستە/وەرگر و ئامراز/ئامرازی کار پیشان دەدەن؛ ئەمانە سێ ژینگەی بەڵگەدارن، نەک هەموو واتاکانی فۆرمەکە.
- نموونەی (٢٨٢) `č(a) (h)āt-ø arin=e?`، گڵۆسی `what come.PST-3SG to=BP.3SG` و وەرگێڕانی ‘What’s the matter?’ [1:101] لە وێنەی چاپکراوی لاپەڕە ١٤٠ پشتڕاست کرایەوە.
- نموونەی (٢٨٣) `arin=ī bi-xwa-ø`، گڵۆسی `from=BP.3SG SBJV-drink.PRS-IMP.2SG` و وەرگێڕانی ‘drink from it’ [4:62] لە لاپەڕە ١٤٠–١٤١ پشتڕاست کرایەوە.
- نموونەی (٢٨٤) لە وێنەی چاپکراوی لاپەڕە ١٤١دا بە ڕوونی `varin=ī=a` نووسراوە؛ گڵۆسی `with=BP.3SG=IND` و وەرگێڕانی ‘he (re)builds the ruins with it’ [5:43]. ئەمە فۆرمی ڕەشنووس پشتڕاست دەکاتەوە و `=a`ی کۆتایی `IND`ە، نەک بەشێک لە هاوەڵپێوەند.
- جیاوازیی `arin=e` و `arin=ī` پارێزرا؛ هەردووکیان لە سەرچاوەدا `BP.3SG` گڵۆس کراون، بەڵام بەڵگەی ئەم سێ نموونەیە نابێت بۆ یاسایەکی گشتیی گۆڕانی شێوەی جێناو بگشتێندرێت. هەروەها هاوبەشیی دەنگی /n/ لە `varin` و `va-n=ī` بەڵگەی یەکسانیی مۆرفۆلۆژی نییە.
- چاکسازیی وانە: واتاکانی گشتیی سەرچاوە زیاد کران، بەڵام سێ پەیوەندیی نموونەکان لە واتاکانی پێناسەیی جیا کرانەوە؛ شوێنی سەرچاوە لە ١٤١ بۆ ١٤٠–١٤١ وردتر کرا؛ وێنەی چاپکراوی هەردوو لاپەڕە پشکنرا، بە تایبەتی فۆرمی `varin=ī=a`.
- کۆمیتی چاکسازی: `563e4ff34a18e657635da775fbfe277871c84473`. SHAی کۆتاییی وانە: `b16f101ba99d8b8ce532e483b16355cfdede3b73`؛ فایل دووبارە fetch کرا.
- دۆخی QA: دەقی PDF و وێنەی چاپکراوی لاپەڕەکان پشتڕاست کران. هاوتەریبکردنی دەنگ/دەق و پەسەندکردنی قسەکەری هارسین هێشتا ماوە؛ وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §91 — پشکنینی سەرچاوەییی وانەی ٣٤: پێکهاتەی هاوەڵپێوەندیی دوولا و نیشانەی دواوە
- سەرچاوەی سەرەکی: Belelli (2021), §3.11.3، لاپەڕەی چاپکراوی ١٤٢؛ نموونەکانی (٢٨٧)–(٢٩٣). دەقی PDF لە Unora و دەقی هاوتای Academia پشکنین کران؛ وێنەی چاپکراوی لاپەڕە بەهۆی سنووری دەستگەیشتن بە PDF وێنەیی پشکنین نەکرا.
- پێناسەی سەرچاوە پشتڕاست کرا: هاوەڵپێوەندیی دوولا لە هاوەڵپێوەندێکی سادە یان ئاڵۆز و نیشانەیەکی بەستراوی دواوە پێک دێت؛ نیشانەکە بە `=POST` گڵۆس کراوە و بە کۆتاییی ناوی دەستکاریکراوەوە دەبەسترێت. زۆربەی واتا لە هاوەڵپێوەندەوە دێت؛ نیشانەی دواوە جووڵە جەخت دەکاتەوە یان واتایەکی مەجازی زیاد دەکات.
- پێکهاتە بەڵگەدارەکان زیاد کران: `va/=a ... =(a)rā`، `va/=a ... =(i)rā`، `va/=a mil ... =arā` و `va/=a ... =ā`. گۆڕاوی ئەگەری `=ava` لە [1:61] و [1:112] بە شێوەی سنووردار ڕوون کراوەتەوە: لەوانەیە پاشگری کوردیی باشوور بێت، نەک شێوەی هارسینی `=ā`.
- هەموو فۆرم و گڵۆسەکانی نموونەکانی (٢٨٧)–(٢٩٣) لە دەقی PDFدا بەراورد کران. فۆرمی (٢٩٠) `šöso=rā` وەک نووسینی Unora/Academia پارێزرا؛ وەشانێکی دیکەی OCR/کوردیپیدیا `šošo-rā` پیشان دەدات، بۆیە تا پشکنینی وێنەی چاپکراو نابێت ئەو جیاوازییە بە یەک شێوەی دڵنیا چارەسەر بکرێت.
- نموونەکانی (٢٩٢) و (٢٩٣) بە ڕوونی وەک بەکارهێنانی نیشانەی دواوە بەبێ بەشی پێشەوەی ئاشکرا و فەرمانی نادیار هێڵدرانەوە؛ لە (٢٩٣) واتای دەستەواژەیی بە یاسایەکی بەرهەمداری شوێنی گشتێنراو نییە.
- بەراورد لەگەڵ §3.13.2.2، لاپەڕەی چاپکراوی ١٥٥ پشتڕاست کرد: `=PART` پارچەکرداری کردارە و `=POST` نیشانەی دواوەی ناوی هاوەڵپێوەندیی دوولا؛ سەرچاوە تەنیا پەیوەندییەکی ئەگەری و نادیار لەنێوانیاندا پێشنیار دەکات، نەک یەکسانیی مۆرفۆلۆژی.
- چاکسازیی وانە: بەشی شێوەی گشتی و پێکهاتە بەڵگەدارەکان زیاد کران و جیاوازیی `=ava`ی کوردیی باشوور لە `=ā`ی هارسینی دیاریکرا؛ فایل دووبارە fetch و پشکنین کرا.
- کۆمیتی چاکسازی: `4e1cd594a8282fa31bd9cbc31a16fdea2945ffa9`. SHAی کۆتاییی وانە: `ea6f83080741e6edd625da23bd7984fbe343f49d`.
- دۆخی QA: دەقی PDFی لاپەڕەکانی ١٤٢ و ١٥٥ پشکنرا؛ وێنەی چاپکراوی لاپەڕە ١٤٢ و هاوتەریبکردنی دەنگ/دەق هێشتا ماون؛ پەسەندکردنی قسەکەری هارسینیش پێویستە. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §92 — پشکنینی سەرچاوەییی وانەی ٣٣: هاوەڵپێوەندە سەرەکییەکان و جێناوی بەستراو
- سەرچاوەی سەرەکی: Belelli (2021), §3.11.1، لاپەڕە چاپکراوەکانی ١٣٥–١٣٦، نموونەکانی (٢٤٨)–(٢٥٢)، لەگەڵ Table 3ی کورتکراوەکان. دەقی PDFی Unora و دەقی Academia بەراورد کران؛ بەڵگەی دەقی PDF لە دەرئەنجامی پشکنینی 7584–7654 و پەڕەکانی پێشووەوە هەیە.
- نموونەی (٢٤٨) پشتڕاست کرا: `mi va-n=ī movāzibat bi-ka-m`، گڵۆسی `1SG to-EU?=BP.3SG care SBJV-do.PRS-1SG`، وەرگێڕانی ‘I would take care of it’ [2:58]. `EU` لە Table 3 بە euphonic پێناسە کراوە و `?` نیشانەی گومانە؛ نیشانەی پرسیار بەشێک نییە لە مۆرفیمی جیاواز.
- نموونەی (٢٤٩) پشتڕاست کرا: `damřü=t=a-n=ī bi-šur-ø`، گڵۆسی `face=BP.2SG=DRCT-EU?=BP.3SG SBJV-clean.PRS-IMP.2SG`، وەرگێڕانی ‘clean your face with it’ [4:62]. سەرچاوە دەڵێت `=a` شێوەی بەستراوی `va`ە؛ لەم نموونەیەدا پەیوەندیی ئامرازی هەیە.
- نموونەی (٢٥٠) پشتڕاست کرا: `bowažin=ī bad=ī=a-n=ī=a m-āy`، گڵۆسی `stepmother=BP.3SG bad=BP.3SG=DRCT-EU?=BP.3SG=IND IND-come.PRS.3SG`، وەرگێڕانی ‘Her stepmother dislikes her’ [3:6]. دوو `=a` لە شیکردنەوەدا جیا کرانەوە: یەکەم `DRCT`، کۆتایی `IND`.
- نموونەی (٢٥١) پشتڕاست کرا: `kwilfatī ařā=y bi-k-e`، گڵۆسی `housekeeping for=BP.3SG SBJV-do.PRS-3SG`، وەرگێڕانی ‘to do the housework for her’ [3:20]. نموونەی (٢٥٢) `gwinī xwirī ař=e=a ma-sīn-ī`، گڵۆسی `sack wool for=BP.3SG=IND IND-buy.PRS-3SG`، وەرگێڕانی ‘He buys her a sack of wool’ [6:11]. سەرچاوە دەڵێت `aře` و `ařāy` هەردووکیان بۆ 3SG لەوانەیە قبوڵکراو بن؛ فۆرمی ڕووکەشی هەر نموونەیەک بە جیاوازیی خۆی پارێزرا.
- لە 3PLدا، کۆتاییی `ařā` لادەبرێت و فۆرمی `ařyān` بەردەوام تۆمار کراوە، نەک *`ařāyān`; شوێنەکانی [1:52]، [2:91] و [7:17] لە سەرچاوەدا ئاماژە پێدراون. چونکە ڕستەی تەواو نەخراوەتەڕوو، لە وانەدا ڕستەی نوێ دروست نەکرا.
- تێبینیی ڕەخنەیی: گڵۆسی 3SG bound pronoun لە (٢٤٨)–(٢٥٢)دا `=ī`، `=y` و `=e`ی تێدایە؛ ئەم وانەیە بەڵگەکان وەک فۆرمی سەرچاوە دەپارێزێت و یاسایەکی گشتیی allomorphy لەسەر ئەم پێنج نموونەیە دروست ناکات. هەروەها `=a`ی `DRCT` لەگەڵ `=a`ی `IND` یەک ناگرێتەوە.
- چاکسازیی وانە: پەرانتێزە زیادەکانی دوای code spans لابران؛ ئامانجەکان وەسفی وردتریان وەرگرت؛ `ařā=y` و `ař=e` بە پێی نموونەکانی 251 و 252 جیاکرانەوە؛ فایل دووبارە fetch و پشتڕاست کرا.
- کۆمیتی چاکسازی: `676a009137cc13a18d611f9e52bc0ee14b69385b`. SHAی کۆتاییی وانە: `c9164c3364dfe33d95eb7f2b6829a6d3bf1c5161`.
- دۆخی QA: دەقی PDFی لاپەڕەکانی ١٣٥–١٣٦ و Table 3 پشکنرا؛ هەوڵی وێنەگرتنی لاپەڕەکان لە PDF بە شێوەی ئامرازی پشکنین سەرکەوتوو نەبوو، بۆیە پشکنینی وێنەی چاپکراو هێشتا ماوە. هاوتەریبکردنی دەنگ/دەق و پەسەندکردنی قسەکەری هارسینیش پێویستە. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §93 — پشکنینی سەرچاوەییی وانەی ٣٢: نیشانەکانی کرداریی دواوە
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.2.2، لاپەڕە چاپکراوەکانی ١٥٥–١٥٧، نموونەکانی (٣٠١)–(٣١٠)، و §3.11.1، لاپەڕەی چاپکراوی ١٣٤، نموونەی (٢٣٨). دەقی PDFی Unora و وەشانی Kurdipedia بەراورد کران؛ وێنەی چاپکراو و دەنگی کۆرپەس لەم قۆناغەدا پشکنین نەکران.
- پێناسەی سەرچاوە پشتڕاست کرا: پارچەکردارەکانی کردار مۆرفیمی واتاییان لە ڕووی واتای وشەییەوە تاریکە، بە کردارێکی سادەوە دەبەسترێن و واتایەکی تایبەتی بۆ شێوازی جووڵە/کردار زیاد دەکەن. سەرچاوە بەکارهێنانیان وەک تایبەتمەندییەکی گروپی لەکی-کەرماشان باس دەکات، نەک یاسایەکی گشتی بۆ هەموو لەکی.
- =ör لە نموونەکانی (٣٠١)–(٣٠٢)دا پارێزرا؛ واتای سەرەکیی سەرچاوە جووڵەی بەرەو سەرەوەیە، بەڵام وەرگێڕانی (٣٠٢) «دانانی کرەکە لە لایەک»ە. نابێت واتای یەک نموونە بە یاسایەکی تەواو گشتێنرێت.
- =(e)r بە تێبینیی ئەوەی لەوانەیە گۆڕاوی =(a)r هەبێت ڕوون کرا؛ نموونەی (٣٠٣) واتای جووڵە بەرەو دەرەوە هەیە. نموونەی =(i)rā/=(a)rāی (٣٠٧) لە Fattah (2000:448) وەرگیراوە، نەک بەڵگەی سەرەکیی کۆرپەسی هارسین؛ لە وانەدا وەک فۆرمێکی بەرهەمهێنەر پێشکەش نەکرا.
- =ā لە نموونەی (٣٠٨)دا «گەڕانەوە» دەردەبڕێت؛ پێناسەی گشتیی سەرچاوە فراوانترە و جووڵەی بەرەو دواوە، دووبارەبوونەوە یان گۆڕانی دۆخ دەگرێتەوە. نموونەی (٣٠٩) لە Fattah (2000:460) ـە و بەڵگەی کۆرپەسی سەرەکی نییە.
- =ow لە نموونەی (٣١٠)دا تەنیا یەک جار لە هارسین تۆمار کراوە و لەگەڵ kird-/ka- واتای «کردنەوە» دروست دەکات؛ بەڵگەیەکی سنووردارە و نابێت بە یاسایەکی بەرهەمهێنەر گشتێنرێت.
- نموونەی (٢٣٨) لە §3.11.1 پشتڕاست کرا: b-e=ar و m-et=e=r بە PART گڵۆس کراون و لە نیشانەی هاوەڵپێوەندیی =ar/=r جیاوازن. فۆرمی kīš=a بە extension=IND و b-e=ar بە SBJV-hit.PRS.3SG=PART ڕێکخرا.
- چاکسازیی وانە: typoی پەرانتێزی baʕd) چاک کرا؛ گڵۆسەکانی نموونەی (٢٣٨) لەگەڵ Table 3ی سەرچاوە هاوتا کران؛ گۆڕاوی ئەگەری =(a)r و واتاکانی فراوانتری =ā زیاد کران؛ سنووری بەڵگەی =(i)rā/=(a)rā ڕوون کرا.
- کۆمیتی چاکسازی: ba4137490b39090b37af74b881a6a5c1a65299c8. SHAی کۆتاییی وانە: 02ae5385d1d5135a83b6c9995feb60ee882b1d8a؛ فایل دووبارە fetch کرا و یەک exercise، یەک quiz، یەک answer section و یەک Avasin footer پشتڕاست کران.
- دۆخی QA: دەقی PDF و گڵۆسەکان پشکنران؛ وێنەی چاپکراو، هاوتەریبکردنی دەنگ/دەق و پەسەندکردنی قسەکەری هارسین هێشتا ماون. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §94 — پشکنینی سەرچاوەییی وانەی ٣١: ناوەندە نادیارەکان و دەربڕینە نەرێنییەکان
- سەرچاوەی سەرەکی: Belelli (2021), §3.6، لاپەڕەی چاپکراوی ١١٦، نموونەکانی (١٩٦)–(٢٠٠). دەقی PDFی گەڕان‌پذیر لە وەشانی Academia/unora بەراورد کرا؛ ئەم پشکنینە وێنەی چاپکراو یان دەنگی کۆرپەس ناگرێتەوە.
- سەرچاوە *hüč* بە جێناو و هاوەڵناو پۆلێن دەکات و واتاکانی ‘nothing, anything, none, any, no’ بۆی تۆمار دەکات. کاتێک وەک هاوەڵناوی نادیار بەکاردێت، بە شێوەی ئاسایی پاشگری نادیاری لەسەر ناوی داواکراو دەبێت.
- نموونەی (١٩٦) `hüč n-uš-ø` بە ‘nothing NEG-say.PRS-IMP.2SG’ گڵۆس کراوە؛ ‘Shut up’ وەرگێڕانی ئیدیۆمیی ڕستەکەیە. وانە ڕوونی کردەوە کە *hüč* لێرە واتای «هیچ شتێک» دەدات و بە تەنیا واتای «بێدەنگ بە»ی نییە.
- نموونەی (١٩٧) `a si gila dit hüč xwidā-y n-er-in` بە `NEG-have.PRS-3PL` کۆتایی دێت؛ کۆی کردار و پاشگری `-y` لەسەر `xwidā` پارێزراون. وەرگێڕانی ئیدیۆمیی «ئەو سێ کچە زۆر بەدبەختن» لە واتای وشەبەوشەی ‘those three girls don’t have any God’ جیا کراوەتەوە.
- نموونەی (١٩٨) `hīčka` بە «هیچ کەس» هاتووە؛ سەرچاوە فۆرمەکە وەک یەکەیەک تۆمار دەکات، بۆیە دابەشکردنی ناوخۆیی `hīč-ka` پشتڕاست ناکرێتەوە. `ni-` نەرێنیی کردارە و `=ī` بەستراوی کەسی سێیەمی تاکە.
- نموونەی (١٩٩) `hüč_kas` و نموونەی (٢٠٠) `hīč_ahad-ī` هەردووکیان «هیچ کەس» دەگەیەنن؛ `nīya` بوونی نەرێنییە. لە نموونەی (١٩٩)دا `=a` بە `DRCT` گڵۆس کراوە و لە `ni-`ی نەرێنیی کردار جیا کراوەتەوە.
- ناونیشانی وانە لە «ناوەندە نەرێنییە نادیارەکان» بۆ «ناوەندە نادیارەکان و دەربڕینە نەرێنییەکان» وردتر کرا، چونکە §3.6ی سەرچاوە بە فراوانی لە indefinites دەدوێت و *hüč* هەم جێناوە و هەم هاوەڵناو.
- کۆمیتی چاکسازی: 6c1ad7a1e14b04af11a41b2ad3d73a746b19d133. SHAی وانە: 7dd05c3d9fbbbd8a3958ecc05f29a4028e189661؛ فایل دووبارە fetch کرا و یەک ڕاهێنان، یەک تاقیکردنەوە، یەک بەشی وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کران.
- دۆخی QA: دەقی سەرچاوەی PDF پشکنرا؛ پشکنینی وێنەی چاپکراو، هاوتەریبکردنی دەنگ/دەق و پەسەندکردنی قسەکەری هارسین هێشتا ماون. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §95 — پشکنینی سەرچاوەییی وانەی ٣٠: هاوەڵناوەکان بە ئەرکی هاوەڵکاریی کات
- سەرچاوەی سەرەکی: Belelli (2021), §3.9.1–3.9.2، لاپەڕە چاپکراوەکانی ١٢٦–١٢٧. دەقی PDFی Unora لە هێڵەکانی ٧٠٨٠–٧١٤٣ پشکنرا؛ پەڕەی چاپکراو بە وێنە و دەقی کۆرپەس بە تەواوی پشکنین نەکرا.
- پێناسەی گشتیی §3.9 دەڵێت پۆلی هاوەڵکاری بە فراوانی دیاری کراوە و هاوەڵناو و ناوی بەکارهاتوو وەک هاوەڵکاری لەخۆدەگرێت. هاوەڵناو دەتوانێت وەک هاوەڵکاری بەکاربهێنرێت کاتێک ئەو تایبەتمەندییەی دەریدەبڕێت بۆ پرۆسە/کردارێکیش گونجاو بێت.
- §3.9.2 بە ڕوونی دەڵێت هەندێک هاوەڵناو دەتوانن ئەرکی هاوەڵکاریی کات ببینن: `zü` ‘early’ [1:63] و `dīr` ‘late’ [2:106]. ئەمانە فۆرمە تۆمارکراوەکانن؛ هیچ پاشگر یان دابەشکردنی مۆرفۆلۆژیی ناوخۆیان لەم بەڵگەیەدا نییە.
- گرنگترین وردەکاریی زیادکراو: `zü` لە §3.9.1دا هەروەها وەک هاوەڵکاریی چۆنیەتی بە واتای ‘quickly’ [2:36] تۆمار کراوە. بۆیە نابێت بە تەنیا بە واتای «زوو» بناسرێت؛ ئەرکی وشەکە بە کۆنتێکست پەیوەستە.
- §3.9.1 هەروەها `qašaŋ`, `xās`, `řās`, `amānatī`, `nāxwidāgā(h)` وەک نموونەی هاوەڵکاریی چۆنیەتی دەهێنێتەوە؛ وانەکە بۆ مانەوە لە سنووری بابەتی تایبەتی خۆی، ئەم لیستەیەی نەکردە بابەتێکی نوێ.
- وانەکە نوێکرایەوە: سەرچاوە و شوێنی نموونەکان زیاد کران؛ دوو ئەرکی `zü` جیا کرانەوە؛ ناتوانینی پێشکەشکردنی ڕستەی تەواو/مۆرفۆلۆژیی پشتڕاست‌نەکراو ڕوون کرا.
- کۆمیتی وانە: 3991ab9979c67bf2c37646ddf8f4a4803938c048. SHAی کۆتایی: b320d749bd1f23c95ade361410e39292ab1fdc8b. دووبارە fetch کرا؛ یەک ڕاهێنان، یەک تاقیکردنەوە، یەک بەشی وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کران.
- دۆخی QA: دەقی PDFی گەڕان‌پذیر پشکنرا؛ وێنەی چاپکراو، دەقی تەواوی کۆرپەس بۆ [1:63], [2:106], [2:36]، گوێگرتنی دەنگ و پەسەندکردنی قسەکەری هارسین هێشتا ماون. وانەکە ڕەشنووسی سنووردارە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §96 — پشکنینی سەرچاوەییی وانەی ٢٩: پێشگرە مۆدالییەکان و نیشانەکانی نەرێنی
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.3، لاپەڕەکانی ١٥٧–١٥٩؛ §3.13.4، لاپەڕەی ١٥٩؛ §3.13.6.1، لاپەڕەکانی ١٦٣–١٦٤؛ §3.13.6.3، لاپەڕەکانی ١٦٨–١٦٩؛ §3.13.7.2، لاپەڕەکانی ١٧٠–١٧١؛ §2.5.1، لاپەڕەکانی ٦٣–٦٦. دەقی گەڕان‌پذیری PDFی Unora و Academia بەراورد کران؛ وێنەی چاپکراو و دەنگی کۆرپەس لەم قۆناغەدا پشکنین نەکران.
- جیاوازیی بنەڕەتی ڕوون کرا: `ma-` نیشانەی ئاماژەی ئێستا لەگەڵ بنەی ئێستا و نەریتی بەردەوام لەگەڵ بنەی ڕابردووە؛ `bi-` نیشانەی Subjunctive و Imperative ـە، نەک «مەیلی ئێستا» بە شێوەیەکی گشتی.
- `ni-` تەنیا لەگەڵ `ma-` بۆ نەرێنیی Present Indicative و Imperfect دێت؛ لەو پێکهاتەیەدا `=a`ی ئەرێنی لادەدرێت. `na-` (پێش دەنگدار و نیوەدەنگەکان `n-`) نەرێنیی کات و مەیلەکانی دیکەیە و لە Prohibitiveدا جێی `bi-` دەگرێتەوە. سەرچاوە بە ڕوونی دەڵێت بەڵگەی `ma-` بۆ Prohibitive لە ماددەی هارسین نییە، بەڵام نەبوونی تەواوی ناتوانرێت بسەلمێندرێت.
- سنووری `dāštin` ورد کرا: ئاماژەی ئێستای ئەم کردارە ناڕێکە و modal prefixی ئاسایی ma- و `=a`ی پەیوەست بە ئاماژەی ئێستا وەرناگرێت؛ ئەم تێبینییە نابێت بۆ هەموو کاتەکانی کردارەکە گشتێندرێت، چونکە خشتەی Imperfect فۆرمەکانی `meyāšt-` هەیە.
- نموونەی (٣١٤) `=a`ی `DRCT` ـە، نەک `=IND`. نموونەی (٣١٧) `ni-ma-ka-m` و (٣١٨) `ni-ma-kird-im` لە §3.13.4 پشتڕاست کران. نموونەی (٣٤١) `na-kwiš-a=m` لە §3.13.6.3 بە `EU?` گڵۆس کرا؛ وانەکە چیتر `-a` وەک پاشگری فەرمان یان نیشانەی دووەمی تاک ناسێنێت.
- پەیوەندیی فۆنۆلۆجی و مۆرفۆفۆنۆلۆجیی پێشگرەکان لە §2.5.1دا پشتڕاستە؛ گۆڕانی دەنگی بنەکان پێویستی بە وانەی فۆنۆلۆجی و بەڵگەی زیاتر هەیە، نابێت وەک یاسایەکی سادەی ڕێنووسی پێشکەش بکرێت.
- کۆمیتی چاکسازی: 7b6690924d5b865d6a01deecfb17ca1c39bf295f. SHAی وانە: 56eba4288c01d1b714e379606a2f1694c372f632؛ فایل دووبارە fetch کرا، یەک ڕاهێنان، یەک تاقیکردنەوە، یەک بەشی وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کران.
- دۆخی QA: دەقی PDFی گەڕان‌پذیر پشکنرا؛ وێنەی چاپکراو، هاوتەریبکردنی نموونەکان لە کۆرپەس و گوێگرتنی دەنگ، و پەسەندکردنی قسەکەری هارسین هێشتا ماون. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §97 — پشکنینی سەرچاوەییی وانەی ٢٨: کرداری bīn «بوون، بوونە»
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.11.1–§3.13.11.2، لاپەڕەکانی ١٧٩–١٨٧؛ بۆ پێکهاتەی Perfect/Pluperfect هەروەها §3.13.8.1–§3.13.8.2، لاپەڕەکانی ١٧٣–١٧٦. دەقی گەڕان‌پذیری Academia/Unora پشکنرا؛ وێنەی چاپکراو و فایلە دەنگییەکان نەبینراون/گوێیان لێ نەگیراوە.
- جیاوازیی کۆپولای پەیوەست و کرداری سەربەخۆی `bīn` پشتڕاست کرا: کۆپولای پەیوەستی ئێستا ئەرکی «بوون»ی ئێستا دەگرێتە ئەستۆ؛ ئاماژەی ئێستای `bīn` لە هارسین تەنیا بۆ «بوونە» بەکاردێت و دەتوانێت واتای داهاتووش هەبێت. فۆرمەکانی Present Subjunctive هەردوو واتای «بوون/بوونە» دەگەیەنن.
- فۆرمەکانی Present Indicative و Present Subjunctive و Imperative/Prohibitive لەگەڵ سەرچاوە بەراورد کران. تێبینیی لاوازبوونی /b/ دوای پێشگرە مۆدالی و نەرێنییەکان زیاد کرا: PST /wī-/ و PRS /wu-/؛ ئەمە بە فۆنۆلۆجی/مۆرفۆفۆنۆلۆجی پەیوەستە، نەک تەنیا پێشگرێکی زیادکراو.
- خشتەی Perfect و Pluperfectی کردارەکە زیاد کرا و لە ڕابردووی سادە جیا کرایەوە. نموونەکانی (369)–(372) بۆ ڕوونکردنەوەی ئەم پێکهاتانە لە سەرچاوەدا هەن؛ وانەکە ئاماژەی بە پێویستی پشکنینی قسەکەر کرد.
- تێبینیی سەرچاوەیی گرنگ: Imperfect و Past Subjunctive لە کۆرپەسی هارسین بە نموونەی ڕاستەوخۆ نەهاتوون؛ خشتەکانیان بە یارمەتی سەرچاوەی دیکە و بازسازی پێشکەش کراون و پێویستیان بە پەسەندکردنی قسەکەر هەیە. فۆرمەکانی /wī/ → /ü/ هێشتا مەرجدارن.
- بەشی پارتیکڵی `=ā` زیاد کرا: لە هەندێک بەکارهێنانی `bīn`دا بە هەڵبژاردە جەخت لەسەر گەشەی ڕووداو یان گۆڕانی دۆخ دەکات؛ نابێت وەک پاشگری گەردان یان نیشانەی کات بخوێندرێتەوە.
- کۆمیتی چاکسازی: 099a1cdb0c3d2b7ed556f6bdd93ab38a62e1b70e. SHAی وانە: a060aace1331899cd0471741245e0ad75098d099؛ دووبارە fetch کرا، خشتەی Present Subjunctive و Perfect/Pluperfect، بەشی =ā، یەک ڕاهێنان، یەک تاقیکردنەوە، یەک وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کران.
- دۆخی QA: دەقی PDFی گەڕان‌پذیر پشکنرا؛ پشکنینی وێنەی چاپکراوی لاپەڕەکانی ١٨١–١٨٧، بەراوردی هەموو نموونەکان لەگەڵ دەقی کۆرپەس، گوێگرتنی دەنگ و پەسەندکردنی قسەکەری هارسین ماون. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §98 — پشکنینی سەرچاوەییی وانەی ٢٧: پارتیکڵی پەیوەندیی =ī و پارتیکڵی ئاماژەی =a
- سەرچاوەی سەرەکی: Belelli (2021), §3.1.6.1–§3.1.6.2، لاپەڕەکانی ٨٦–٨٨؛ §3.4.1، لاپەڕەکانی ١٠٣–١٠٥؛ §3.14.2.2، لاپەڕەکانی ١٩٩–٢٠١. دەقی گەڕان‌پذیری Unora و Academia بەراورد کران؛ وێنەی چاپکراو و فایلە دەنگییەکان لەم قۆناغەدا پشکنین نەکران.
- `=ī` بە شێوەی هەڵبژاردەیی سەری ڕستەی پەیوەندیی سنووردار نیشان دەدات؛ ڕستەکە بە `gi` دەست پێدەکات. شێوەی `=y` پێش /a, ā/ و نەهاتنی دوای /ī/ پشتڕاست کرا. زۆرجار نیشانەکە لادەدرێت، بە تایبەتی کاتێک سەرەکە بە هاوەڵناوی ئاماژە دیاری کراوە.
- `=ī` لە ڕووی شێوەوە لە پاشگری نەناسراوی `-ī` و جێناوی پەیوەستی سێیەمی تاک `=ī` جیا ناکرێتەوە؛ نموونەی (68) `zař-ī` بە `INDF1/REL?` گڵۆس کراوە و شیکردنەوەی REL دڵنیایی نییە. وانەکە ئەم نادڵنیارییەی پاراست.
- `=a`ی ئاماژە بە کۆتایی ناو/گروپی ناوی دیاریکراو بە هاوەڵناوی ئاماژەوە دەچسپێت؛ ئەگەر جێناوی پەیوەست یان additive clitic هەبێت، دوای ئەوان دێت. شێوەکە لەگەڵ COP.PRS.3SG، IND و DRCT هاوشێوەیە و پێویستی بە شیکردنەوەی کۆنتێکست هەیە.
- سنووری گرنگ زیاد کرا: هەندێک دژبەڵگەی =a هەیە؛ نموونەی بێ‌پارتیکڵەکان بە هاوەڵناوی نزیک و ناوی کۆتایی‌هاتوو بە دەنگدار پەیوەستن، بەڵام هۆکاریان دیار نییە. لە بەکارهێنانی هاوەڵناوە ئاماژەکان بەرامبەر یەکتر، =a دەتوانێت لاببرێت. نموونەی (72) کە =a لە دوای کۆپولای پەیوەستی سێیەمی کۆ دەرکەوتووە، بەهۆی دوودڵیی قسەکەرەوە نادڵنیارە.
- نموونەی (426) دووبارە ڕوون کرایەوە: `=a` لە `ma-řas-ī=a` بە `DRCT` گڵۆس کراوە، نەک `DEM`; `a` هاوەڵناوی ئاماژەی دوورە؛ `žin=ī` نیشانەی پەیوەندییە و پارتیکڵی `=a`ی ئاماژە لەو سەرەدا نەهاتووە. `=a`ی `DEM` لە `dit-al=a`دا هاتووە. ئەم نموونەیە بە یاسای گشتی نەگۆڕدرا.
- کۆمیتی وانە: a7e37b563a653ee89f2a94e86d65985535546156. SHAی وانە: 9a818837073903ae8f27f735eb36e45320690b59؛ دووبارە fetch کرا، یەک ڕاهێنان، یەک تاقیکردنەوە، یەک بەشی وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کران.
- دۆخی QA: دەقی گەڕان‌پذیری کتێب بۆ لاپەڕەکانی ٨٦–٨٨، ١٠٤–١٠٦ و ١٩٩–٢٠١ پشکنرا؛ وێنەی چاپکراو، دەقی تەواوی کۆرپەس و گوێگرتنی دەنگ هێشتا ماون. پەسەندکردنی قسەکەری هارسین پێویستە. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §99 — پشکنینی سەرچاوەییی وانەی ٢٦: خۆگەڕی wiž و یەکتریی yak
- سەرچاوەی سەرەکی: Belelli (2021), §3.3.3، لاپەڕە چاپکراوەکانی ١٠٠–١٠٣، Table 9؛ دەقی گەڕان‌پذیری Academia و Unora بەراورد کرا. کۆرپەس‌داتابەیس لە تۆماری Bamberg هەفت دەق و فایلە WAV و PDFی دەقەکان لەخۆدەگرێت؛ گوێگرتنی دەنگ لەم قۆناغەدا ئەنجام نەدرا.
- خشتەی ٩ی wiž پشتڕاست کرا: `wiž=im / wiž=mān`, `wiž=it / wiž=tān`, `wiž(=ī) / wiž=yān`; کۆتاییی جێناوی پەیوەست تەنیا لە سێیەمی تاکدا دەتوانێت لاببرێت. یاسای هاوتاییی ئاماژەکردن بە بکەری ڕێزمانی، لەگەڵ دژبەڵگەی جەختکردنەوە و بابەتی گفتوگۆ، پارێزرا.
- نموونەکانی (121)–(124) لەگەڵ گڵۆسی سەرچاوە ڕێکخران: لە (121) `wiž=ī=a` کۆتاییەکانی RFLX=BP.3SG=IND ـە و `=r` لە کرداردا PART ـە؛ لە (122) `taʕrīf=a` IND ـە؛ لە (123) `ābādī=a` CMPD ـە، نەک نیشانەی گشتیی پەیوەندی؛ لە (124) `wiž=yān=a` کۆتاییی IND و `m-ā-n=a` کۆتاییی DRCT هەیە. جیاوازیی `=a`ی IND، DRCT و CMPD لە گڵۆسدا ڕوون کرا.
- تێبینیی پاشنووس 114 زیاد کرا: لە دوو نموونەی تۆمارکراودا (1:76 و 7:55) نیشانەی پەیوەندیی ناو و خاوەندار `=a`ی پێکهاتەیە، نەک ezāfeی `=i`; بێلێلی دەڵێت پەسەندبوونی `=i` لەم پێکهاتەیەدا پێویستی بە داتای زیاتر هەیە.
- نموونەی (128) بە فۆرمی تەواوی سەرچاوە و گڵۆسی ورد نوێکرایەوە: `vit-in=a=m šīrin=ö far(h)ād dö nafar bī-n=a, xwaš=(y)ān=a yak hāt-ī=a gi masan va yak na-řasī-n=a`; واتای `yak` لە دوو شوێندا یەکترییە. وەرگێڕانی ئینگلیزیی سەرچاوە و شوێنی دەنگ `laki_conv_1, 14:57–15:01` تۆمار کرا.
- نموونەی (129) بە گڵۆسی دروست نوێکرایەوە: `m-anjin-et=e=a mil yak=arā`، `=a` لێرە DRCT ـە و `=arā` پارتیکڵی پاشەوە (POST) ـە. وەرگێڕانی ئیدیۆمی «جار لە دوای جار» لە وەرگێڕانی وشەبەوشەی «لەسەر یەکتر» جیا کرا.
- سنووری یەکتری: فەتاح (2000:292) جێناوی نەگۆڕی `yaktir(ik)ī` بە واتای ‘one another’ ڕاپۆرت دەکات، بەڵام بێلێلی دەڵێت لە کۆرپەسی هارسینیدا نەدۆزراوەتەوە؛ یەک دەرکەوتنی `yaktirī` لە [7:54] واتای «یەکێکی تر»ی هەیە. بەرامبەر، `yak` لە نموونەی (128) و (129) بەکارهێنانی یەکتریی هەیە.
- سنووری شێوەزار زیاد کرا: بێلێلی wiž بە تایبەتمەندییەکی لەکی-کرماشان دەناسێنێت و لە هەندێک شێوەزاری لەکیی لۆرستانیش دەیبینێت؛ نابێت بۆ هەموو لەکی گشتێندرێت. فۆرمی `vij`ی ڕاپۆرتکراوی فەتاح لە کۆرپەسی بەردەستدا نییە.
- کۆمیتی چاکسازی: 187c591ab6d691d467b6019b768cfe0f80204d7d. SHAی وانە: 3e426bbe23efc535b1ad7bcd44fc129332f73f81؛ دووبارە fetch کرا، یەک ڕاهێنان، یەک تاقیکردنەوە، یەک بەشی وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کران.
- دۆخی QA: دەقی گەڕان‌پذیری کتێب و فۆرمە چاپکراوەکان لە PDFی دەق‌هەڵگرتن بەراورد کران؛ وێنەی لاپەڕەی چاپکراو، گوێگرتنی فایلە دەنگییەکان، و پەسەندکردنی قسەکەری هارسین هێشتا ماون. بە تایبەتی گفتوگۆی `laki_conv_1` لە 14:57–15:01 دەبێت گوێی لێبگیرێت.
- وانەکە ڕەشنووسە و بڵاونەکراوەتەوە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §100 — پشکنینی سەرچاوەییی وانەی ٢٥: نەکراوی کردارە سادە و ئاڵۆزەکان
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.1.4، لاپەڕە چاپکراوەکانی ١٥١–١٥٢ (لە PDFدا ١٧٢–١٧٣)؛ دەقی Unora و Academia بەراورد کرا. `-ir-` بۆ بنەڕەتی ئێستای نەکراو و `-yā-` بۆ بنەڕەتی ڕابردووی نەکراو پشتڕاست کران؛ سەرچاوە دەڵێت passive بە کەمیدا لە کۆرپەسی هارسین تۆمار کراوە.
- سنووری شێوەزار ڕوون کرا: `-ir-` تایبەتە بە گروپی لەکی-کرماشان، هەندێک شێوەزاری کوردیی باشووریش؛ زۆربەی شێوەزارەکانی دیکە `-ya-` بەکاردەهێنن.
- خشتەی `biř-` نوێکرایەوە: چالاک PST `biřī-`, PRS `*biř-`; نەکراو PST `biřyā-`, PRS `*biřir-`; نموونە تۆمارکراوەکان `möwřī` [1:102] IND PRS 3SG ‘to cut’ و `böwřire` [1:90] SBJV PRS 3SG ‘to be cut’. هەموو شێوە ئەستێرەدارەکان بازسازی‌کراون.
- گریمانەی فەتاح بۆ بنەڕەتی ڕابردووی `-iryā-` لە ژمارەیەکی کەم کرداردا وەک نادڵنیار پارێزرا. نموونەی `nyā-/n-` و `*niryā-/nir-`، `mane` [1:93] و `manire` [4:30] بە فۆرم و گڵۆسی سەرچاوە نوێکرانەوە؛ بەڵگەی هارسین گریمانەکە بە یاسایەکی گشتی پشتڕاست ناکاتەوە.
- نەکراوی کردارە ئاڵۆزەکان بە ڕوونی لە کردارە سادەکان جیا کرا: سەرچاوە بۆ causatives گۆڕانی وشەیی بە هەڵبژاردنی light verb باس دەکات (§3.13.2.1)، نەک زیادکردنی مۆرفیمی `-ir-` بە هەموو کردارە ئاڵۆزەکان.
- تێبینیی لاپەڕەی چاپکراو لە سەرچاوەدا ١٥١–١٥٢ ـە، بەڵام ژمارەی PDF ١٧٢–١٧٣ ـە؛ ئەم جیاوازییە لە بەشی سەرچاوەی وانەدا زیاد کرا.
- کۆمیتی وانە: 0e3140729a593ff441d6c701d18c434df0c2c41f. SHAی وانە: f673e21393a6bf7b2f7e98f97c2051ce15a77ca8؛ دووبارە fetch کرا، یەک ڕاهێنان، یەک تاقیکردنەوە، یەک بەشی وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کران.
- دۆخی QA: دەقی گەڕان‌پذیری کتێب بۆ §3.13.1.4 بەراورد کرا؛ وێنەی لاپەڕە چاپکراوەکان، پشکنینی ڕاستەوخۆی نموونەکانی کۆرپەس [1:90]، [1:93]، [1:102]، [4:30]، گوێگرتنی دەنگ و پەسەندکردنی قسەکەری هارسین هێشتا ماون.
- وانەکە ڕەشنووسە و بڵاونەکراوەتەوە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §101 — پشکنینی سەرچاوەییی وانەی ٢٤: بنەڕەتەکانی ئێستا و ڕابردوو لە هارسین
- سەرچاوەی سەرەکی: Belelli (2021), §§3.13–3.13.1.2، لاپەڕە چاپکراوەکانی ١٤٤–١٥٠ (PDF ١٦٥–١٧١). دەقی Unora/PDF بۆ لاپەڕەکانی ١٤٥–١٥٠ بە وردی پشکنرا؛ بەڵگەی سەرچاوەیی: `turn333314view0`, `turn506877view0`, `turn506877view1`, `turn506877view2`.
- بنەڕەتی ئێستا لە بنەڕەتی ڕابردوو یان مەصدەرەوە بە گشتی پێشبینی ناکرێت؛ PST و PRS بنەمای جیاوازی سیستەمی کات/شێوە/ڕوو پێکدەهێنن. PST هەروەها بنەمای Preterite، Imperfect، Past Subjunctive، Perfect/Pluperfect و دوو فۆرمی نافینیتە.
- چوار هاوتاییی سەرچاوە زیاد و ڕوون کران: (1) لابردنی /ī/ یان /y/؛ (2) لابردنی `-yā-` و سڕینەوەی /i/ی لاواز؛ (3) لابردنی /d/ یان /t/؛ (4) لابردنی `-is(t)-` یان `-s(t)-`. نموونەی `*šikyā-`, `*čikyā-`, `*řimyā-`, `*řišyā-`, `*(h)usyā-`, `möwrī`, `möwse` و تێبینییەکانی سەرچاوە زیاد کران.
- بنەڕەتە ناپێشبینی‌کراوەکان بە خشتەی تەواوتر زیاد کران: `bī-/bu-`, `dī-/*bīn-`, `dā-/de-`, `dāšt/dir-`, `*(h)īšt-/īl-`, `īž-/*dažī-`, `xās(t)-/eyt-/e-`, `xwāst-/wāz-`, `vit-/uš-`, `(h)āt-/ā(y)-`, `čī-/č-`, `man-/mān-/mīn-`, `san-/sīn-`, `āwird-/ār-/ar-`, `āyšt-/āž-`, `kird-/ka-`, `xword-/xwa-`, `forut-/*firuš-`, `šinaft-/šinöw-`, `gwozašt-/gwizar-`, `kat-/kat-`, `žan-/žan-`.
- چاکسازیی ڕوون: `*wu-` بنەڕەتی PRSی سەرەکی نییە؛ فۆرمی سەرەکی `bu-` ـە و `*wu-` شێوەی بازسازی‌کراوی لە ژینگەی پێشگرە. هەروەها `xās(t)-`ی تاک‌دەرکەوتوو بە واتای «ویستن» لە `xwāst-`ی «داواکردن/خواستگاری» جیا کرا؛ پەیوەندیی PST/PRS بۆ ویستن نادڵنیارە.
- گۆڕانی دەنگی پێشگرەکان ورد کرا: /b/ و /d/ lenition و coalescence؛ /v/→/w/؛ سڕینەوەی /h/ دوای پێشگرە مۆداڵ/نەفییەکان. سنووری بەڵگەی کەم و بازسازی‌کردنی بنەڕەتە نەهاتووەکان زیاد کرا.
- کۆمیتی وانە: 2c32a10910d6c16673e9cb4ad7af6b4b7b64e3a5. SHAی وانە: ecc0061a0da631c0d0effab7fee5cbaa2dbf7999؛ fetchی دووبارە یەک ڕاهێنان، یەک تاقیکردنەوە، یەک بەشی وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کرد.
- دۆخی QA: دەقی گەڕان‌پذیر/وەشانی PDFی سەرچاوە پشکنرا؛ وێنەی لاپەڕە چاپکراوەکان، پشکنینی ڕاستەوخۆی هەموو شوێنەکانی کۆرپەس، گوێگرتنی WAV و پەسەندکردنی قسەکەری هارسین هێشتا ماون. فۆرمە ئەستێرەدارەکان بە بازسازی‌کراو دیاریکران.
- وانەکە ڕەشنووسە و بڵاونەکراوەتەوە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §102 — پشکنینی سەرچاوەییی وانەی ٢٣: ئێستای ئاماژەیی، ئێستای مەرجی و فەرمان
- سەرچاوەی سەرەکی: Belelli (2021), §§3.13.3–3.13.6.3، لاپەڕە چاپکراوەکانی ١٥٧–١٦٩؛ بە تایبەتی §§3.13.6.1–3.13.6.3، لاپەڕەکانی ١٦٢–١٦٨. دەقی PDFی Unora بە ڕاستەوخۆ پشکنرا: `turn622702view0`, `turn622702view1`, `turn622702view2`, `turn622702view3`, `turn685683view0`; هەروەها `turn374493search25`.
- ئێستای ئاماژەیی: `ma-` + PRS stem + کۆتایی کەسی؛ نەفیی کردارە ئاساییەکان `ni-` ـە کە بە `ma-` دەچسپێت. `dāštin` «هەبوون» پێشگری `ma-` وەرناگرێت و `dir-` هەیە؛ نەفییەکەی `na-` + `dir-` → `ner-`. `maču` فۆرمی ناڕێکخراوی 3SGی «چوون» ـە؛ فۆرمەکانی دیکەش لە وانەدا زیاد کران.
- واتای ئێستای ئاماژەیی تەنیا ڕووداوی ئێستا نییە: بەردەوام/عادەت، ڕاستیی گشتی، داهاتوو لە نەبوونی futureی تایبەتدا، و narrative present بۆ ڕابردوو. نموونەی 329 و 330 لە سەرچاوەدا هەن.
- ئێستای مەرجی: `bi-` + PRS stem + کۆتایی کەسی؛ خشتەی هەموو شەش کەس بۆ nīšt-/kird-/dā-/(h)āt- زیاد کرا. لە کردارە ئاڵۆزەکاندا پێشگرەکە هەڵبژاردەییە و زۆرجار لادەبرێت (نموونە 331). نەفی `na-` ـە کە جێگەی `bi-` دەگرێتەوە (332).
- ئێستای مەرجیی `dāštin` ناڕێکخراوە: PST stem + clitic past copula؛ لە فۆرمەوە لەگەڵ Pluperfect یەکسانە. خشتەی ئەرێنی/نەفیی شەش کەس زیاد کرا و نیشانەی `n(y)-` پارێزرا.
- ئەرکی Subjunctive لە ڕستەی سەربەخۆدا: ئەگەریی/گومان/ویست، فەرمانی کەسی سێیەم و هاندانی خۆیی 1PL؛ لە پرسیاردا توانایی/نیەت/پێویستی. نموونەکانی (334)–(337) بەڵگەی ئەم ئەرکانەن.
- فەرمان: تەنیا 2SG/2PL؛ خشتەی چوار کردار و فەرمانی نەفیی چوار کردار زیاد کرا. فۆرمی 2PL لە هەندێک باردا لەگەڵ 3PL Subjunctive هاوشێوەیە و کۆنتێکست جیاوازی دەردەخات. لە کردارە ئاڵۆزەکاندا `bi-` ڕەنگە لاببرێت (338).
- لکێنراوی دوای فەرمان: `/t/` دوای بنەڕەتی کۆتایی بە دەنگدار و `/a/` دوای بنەڕەتی کۆتایی بە بێدەنگ؛ سەرچاوە هێشتا نادڵنیارە ئەمانە تەنیا euphonic بن یان مۆرفیم. (340) لە Fattah 2000:286 ـە، نەک کۆرپەسی هارسین؛ (341) [2:16] نموونەی کۆرپەسییە.
- کۆمیتی وانە: 77e717bc0b4bdac98a83c2198ead00a3caf3c643. SHAی وانە: 9b9014c37dadff5e969e3190c5c88f3fa6116f41؛ fetchی دووبارە یەک ڕاهێنان، یەک تاقیکردنەوە، یەک بەشی وەڵام و یەک کۆتاییی ئاڤاسین پشتڕاست کرد.
- دۆخی QA: دەقی گەڕان‌پذیری کتێب و خشتە/نموونەکانی PDF پشکنران؛ وێنەی لاپەڕە چاپکراوەکان، گوێگرتنی ڕاستەوخۆی WAV و پەسەندکردنی قسەکەری هارسین هێشتا ماون. کۆپییەکی وێنەی لاپەڕەکان لەم قۆناغەدا پشکنین نەکرا.
- وانەکە ڕەشنووسە و بڵاونەکراوەتەوە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §103 — ڕوونکردنەوەی پەیوەندیی کۆتاییە کەسییەکان لە وانەی ٢٣
- لە وانەی ٢٣دا تێبینییەکی فێرکاری زیاد کرا: ئێستای ئاماژەیی و ئێستای مەرجی هەردووکیان خشتەی کۆتاییە کەسییەکانی ئێستا (Table 12) بەکاردهێنن؛ بەڵام پێشگر و بنەڕەتی کردارەکان جیاوازن، بۆیە نابێت یەکسانیی تەواوی فۆرمەکان لێی تێبگەین.
- بنەمای سەرچاوە: Belelli (2021), §3.13.6.1، لاپەڕەکانی ١٦٢–١٦٤ و §3.13.6.2، لاپەڕەکانی ١٦٥–١٦٧؛ دەقی گەڕان‌پذیر: `turn410614view0`, `turn410614view1`.
- گۆڕانکارییەکە تەنیا ڕوونکردنەوەیەکی فێرکارییە؛ هیچ فۆرمی سەرچاوە، گڵۆس، ژمارەی نموونە یان یاسای زمانەوانی نەگۆڕدرا.
- کۆمیتی چاکسازی: `b1a3bf94e22a6cd883b1f09c87a96e5b608e019e`. SHAی نوێی وانە: `ae05283799d381409d5aff6b05d8b2c8e09fbfb7`.
- دۆخی QA: fetchی دووبارە و پشکنینی پێکهاتەی وانە، تاقیکردنەوە، وەڵامەکان و کۆتاییی ئاڤاسین پێویستن. پشکنینی وێنەی لاپەڕە چاپکراوەکان، گوێگرتنی WAV و پەسەندکردنی قسەکەری هارسین هێشتا ماون؛ وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §104 — پشکنینی سەرچاوەییی وانەی ٢٢: dāštin / dir- و پێکهاتەی بەردەوام
- سەرچاوەی سەرەکی: Belelli (2021), §3.1.3.2، لاپەڕەکانی ٧٨–٧٩؛ §3.13.6.1، لاپەڕەکانی ١٦٢–١٦٤؛ §3.13.7.1، لاپەڕەکانی ١٦٩–١٧٠؛ §3.13.8.2؛ §3.13.12، لاپەڕەکانی ١٨٩–١٩٠. دەقی گەڕان‌پذیری کتێب و تۆماری نموونەکان پشکنرا: `turn132164view2`, `turn132164view3`, `turn630827search0`, `turn336367view0`.
- فۆرمی `dit-īk=a māɫ dir-in` لە نموونەی (46) بە فۆرمی دروست و گڵۆسی `daughter-INDF1=DRCT house have.PRS-3PL` پشتڕاست کرا؛ `=a` لێرە DRCT ـە. نموونەی (49) `pišī gwijīn-e dir-ī` و گڵۆسی `cat little-INDF2 have.PRS-3SG` پشتڕاست کرا.
- بنەڕەتی ئێستا `dir-` و ڕابردوو `dāšt-`، خشتەی ئەرێنی و نەفیی ئێستا، و فۆرمەکانی ڕابردووی سادە لەگەڵ سەرچاوە بەراورد کران. `ma-` لە ئێستای ئاماژەیی لەگەڵ کرداری dāštin بەکارناهێنرێت؛ نەفیی ئێستا `na- + dir-` و فۆرمی `ner-` دروست دەکات.
- ئێستای مەرجیی dāštin بە بنەڕەتی ڕابردوو و کۆپولای پەیوەستی ڕابردوو دروست دەبێت و لە ڕووی فۆرمەوە لەگەڵ Pluperfect هاوشێوەیە؛ ئەم هاوشێوەییە نابێت بۆ هەموو کردارەکان گشتێندرێت.
- بەکارهێنانی بەردەوام: لە ئێستادا یاریدەدەر و کرداری سەرەکی هەردووکیان Present Indicative ـن؛ لە ڕابردوودا یاریدەدەر Preterite و کرداری سەرەکی Imperfect ـە. سەرچاوە دەڵێت ئەم پێکهاتەیە نەفی وەرناگرێت. وەرگێڕانی نموونەی (383) چاک کرا بۆ «ئەو دێت»؛ نموونەکانی (383)–(384) لە کۆرپەسی هارسینن، بەڵام (385)–(386) لە Fattah (2000:505) وەرگیراون و بەڵگەی ڕاستەوخۆی کۆرپەسی هارسین نین.
- کۆمیتی چاکسازیی وانە: `3115bccdd733bb31fa459fa83697fe0e97b22450`. SHAی وانە: `f9464db8ed6fcdf903d556e24b1a1b17fd275acd`.
- دۆخی QA: پشکنینی دەقی گەڕان‌پذیر و خشتە/نموونەکان ئەنجام درا؛ وێنەی لاپەڕە چاپکراوەکان، گوێگرتنی WAV، بەراوردی دەنگی نموونەکانی کۆرپەس و پەسەندکردنی قسەکەری هارسین هێشتا ماون. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §105 — پشکنینی سەرچاوەییی وانەی ٢١: فۆرمە بوونییەکانی hā- و ha-
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.11.3، لاپەڕەکانی ١٨٧–١٨٨؛ دەقی کتێب و نموونەکان لە گەڕانی PDF و دەقی Academia پشکنران: `turn466962search0`, `turn646154search24`. تۆماری فەرمی کتێب و کۆرپەسی هارسینیش پشتڕاست کرا: `turn646154search1`, `turn646154search9`.
- خشتەی `hā-` بۆ بوونی شوێنی لە ئێستای ئاماژەییدا بە فۆرمەکانی `hām, hāy(t), hā, hāym(in), hāytin, hān` پشتڕاست کرا؛ دەربڕینی شوێن لەو پێکهاتەیەدا بە شێوەی ناچاری دوای کردار دێت. نموونەکانی (378)–(380) و شوێنەکانی کۆرپەس لە سەرچاوەکەدا دۆزرایەوە.
- خشتەی `ha-` بۆ «لەوێ بوون/بوون» بە فۆرمەکانی `ham/hasim, hey(t), has, heym(in), heytin, han` پشتڕاست کرا. سەرچاوە ئاگاداری دەدات کە `hasim` تەنیا یەک جار تۆمار کراوە و بەس نییە بۆ سەلماندنی زنجیرەیەکی بەرهەمهێنەر لەسەر `has-`. نموونەی (381) «I’ll be here!» ـە؛ نابێت لە یەک بەڵگەوە یاسایەکی تەواو دروست بکرێت.
- نەفیی هەردوو زنجیرەکە بە negative present copula دەردەبڕدرێت؛ لە کات و شێوەکانی دیکەدا، بۆ واتای بوونی شوێنی/بوونی گشتی، کردار `bīn` بەکاردێت. لەگەڵ `bīn` شوێن دەتوانێت پێش یان دوای کردار بێت، بەڵام پێشکردار زۆرجار پەسەندە.
- چاکسازیی وانە: لە نموونەی (378)دا `xwirī` واتای «پشم» دەدات، نەک «خوری»؛ گڵۆسی `wool-DEF=BP.2SG` و وەرگێڕانی «پشمەکەت لەکوێیە؟» جێگیر کرا. کۆمیت: `b1a130a9f8d52ada6041354c7157bdd15f1ab5f1`. SHAی وانە: `88ca4f2db2faeadfb8f8ddab88d2fa47c47e6f89`.
- دۆخی QA: دەقی سەرچاوەی گەڕان‌پذیر، خشتە و نموونەکان پشکنران؛ پشکنینی وێنەی لاپەڕە چاپکراوەکانی ١٨٧–١٨٨، گوێگرتنی WAV، بەراوردی دەنگ و پەسەندکردنی قسەکەری هارسین هێشتا ماون. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §106 — پشکنینی سەرچاوەییی وانەی ٢٠: ڕابردووی تەواو و ڕابردووی پێشتر
- سەرچاوەی سەرەکی: Belelli (2021), §§3.13.8.1–3.13.8.2، چاپی کتێب لاپەڕەکانی ١٧٣–١٧٦؛ دەقی PDF لە هێڵەکانی 10019–10256 پشکنرا: `turn818544view0`, `turn971056view0`; هەروەها دەقی گەڕان‌پذیر `turn373183search0`, `turn373183search24`.
- ڕابردووی تەواو: PST stem + personal endings (Table 14) + 3SG Present clitic copula. خشتەی پێنج کردار و شەش کەس بە سەرچاوە بەراورد کرا؛ لە 3SG، /ī/ لە نێوان بنەڕەتی کۆتایی بە بێدەنگ و کۆپولای ئێستا دێت، بەڵام سەرچاوە ئەم بزوێنە بە NA نیشان دەدات و سروشتی مۆرفۆلۆژییەکەی نادڵنیایە. کۆتایی /s/ ی کۆپولای 3SG تەنیا لە کاتی زیادبوونی پاشگری دیکەدا دەردەکەوێت؛ نموونەی (349) `dī-m=as=e` بە گڵۆسی `see.PST-1SG=COP.PRS.3SG=BP.3SG` پشتڕاست کرا.
- بەکارهێنانی ڕابردووی تەواو لە هارسین بە گشتی بۆ ڕووداوی ڕابردووە و زۆرجار لە ڕابردووی سادە پەسەندترە، بە تایبەتی کاتێک ئاماژەی کاتی ڕووداو دیاری نەکراوە؛ ئەمە وەسفی هارسینە.
- ڕابردووی پێشتر: PST stem + conjugated Past clitic copula. خشتەی پێنج کردار و شەش کەس پشتڕاست کرا؛ `dāštüm(in)` لە 1PL بە هەمان شێوەی نادڵنیایی/هەڵبژاردەیی سەرچاوە پارێزرا.
- نموونەی (351) `kat=ün` لە Fattah (2000:379) وەرگیراوە، نەک نموونەی کۆرپەسی هارسین. نموونەی (352) لە کۆرپەسی هارسینە، locator: `laki_conv_1, 31:19–31:21`. لە وانەدا فۆرمی تەواو، گڵۆس و وەرگێڕانی سەرچاوە زیاد کران؛ چاکسازیی وانە: `7b47afc7832aca8938a801d8011221efccfd43f8`, SHA: `3dab918374494fe4af56b088973a46566bc37143`.
- نموونەی (353) `kird=ün` لە protasis ـی مەرجیی ئەگەریدا لە ڕووی مۆرفۆلۆژییەوە Pluperfect ـە، هەرچەندە وەرگێڕانی کۆنتێکستییەکە واتایەکی نزیک بە Past Subjunctive دەدات. نابێت واتای وەرگێڕان ببێتە هۆی گۆڕینی شیکردنەوەی مۆرفۆلۆژی.
- دۆخی QA: دەقی PDF و خشتەکان و نموونەکان پشکنران؛ پشکنینی وێنەی چاپکراوی لاپەڕەکان، گوێگرتنی WAV، بەراوردی دەنگی نموونەی (352)، پشکنینی تەواوی دەقی کۆرپەس بۆ (353)، و پەسەندکردنی قسەکەری هارسین هێشتا ماون. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §107 — پشکنینی سەرچاوەییی وانەی ١٩: ڕابردووی سادە و بەردەوام
- سەرچاوەی سەرەکی: Belelli (2021), §§3.13.7.1–3.13.7.2، چاپی کتێب لاپەڕەکانی ١٦٩–١٧٢؛ دەقی PDF/Academia پشکنرا: `turn363065search24`, `turn746096search3`, `turn746096search0`, `turn649283search0`.
- ڕابردووی سادە (Preterite): PST stem + personal endings (Table 14). نەفی بە `na-` دروست دەبێت؛ نموونەی (342) `na-zānis-im` = NEG-know.PST-1SG، “I didn’t know”. لە پێش بنەڕەتەکانی دەستپێک بە /b, d, h, w, y/، پێشگری نەفی دەتوانێت گۆڕانی دەنگیی/لاوەکی دروست بکات.
- بەکارهێنانی Preterite: ڕووداوی تەواوبوو لە کاتی قسەکردن؛ بۆ ڕووداوە ڕابردووەکان بەکاردێت، بەڵام لە هارسین Present Perfect زۆرجار پەسەندترە، بە تایبەتی کاتێک کاتی ڕووداو دیاری نەکراوە. نموونەی (343) `tö qwitqwitkara kil kird-ī`، “You sent Cackle-cackle” [6:112]. هەروەها لە کۆنتێکستی دیاریکراودا دەتوانێت ڕووداوێک پیشان بدات کە لە کاتی قسەکردندا تەواو بووە یان لە داهاتووی نزیکدا چاوەڕوان دەکرێت؛ نموونەی (344) [4:24].
- ڕابردووی بەردەوام (Imperfect): `ma-` + PST stem + personal endings (Table 14). ئەم پێکهاتەیە لە گروپی Laki-Kermānshāhi بەرامبەر بە زۆرێک لە شێوەزارەکانی Southern Kurdish تایبەتمەندییە. `ma-` پێشگری ئاماژەییە و لە بنەڕەتی ڕابردوو پێکهاتەی Imperfect دروست دەکات؛ لە ڕستەی ئەرێنیدا `=a` پێویستە دوای ئەو توخمە بێت کە پێش کردارە و `ma-`ی لەسەرە.
- چاکسازیی گرنگی وانە: ڕەشنووسی پێشووتر بەڵگەی نەفیی ڕابردووی بەردەوامی نەخستبووەڕوو؛ بەڵام سەرچاوە لە §3.13.4 نموونەی (318) `ni-ma-kird-im` = NEG-IND-do.PST-1SG، “I wasn’t doing/I didn’t do” دەدات. پێشگری `ni-` لەگەڵ `ma-` دێت و لە نەفییەکەدا بەستراوی ئەرێنی `=a` لادەبرێت. وانە و خشتەی بەراورد بەپێی ئەم بەڵگەیە چاک کران. کۆمیت: `5b7aadaf480d89afd678f3a25c9ea9bfef464fa3`; SHAی وانە: `4cd99aebdb76d4af9db08ba2d26922d33fcfa39b`.
- زیادەی `-ā-`: سەرچاوە نموونەی Fattah `ma-rasy-ā-m` (345) و نموونەی کۆرپەسی `töwirg=a ma-wāry-ā-ø` (346) دەهێنێت؛ بەڵام شیکردنەوەی /ā/ نادڵنیایە و لەوانەیە infix ـی Imperfect، بەستراوی دوای کردار `=ā`، هاوار/نیشانەی دەربڕین، یان بەشێک لە بنەڕەت بێت. ئەم خاڵە وەک نادڵنیایی پارێزراوە، نەک یاسایەکی دڵنیا.
- نموونەی (347) [6:186–188] Imperfect لە کۆنتێکستی چیرۆکیدا دەخاتەڕوو؛ پێویستی بە پشکنینی دەنگ و دەقی تەواوی کۆرپەس هەیە. نموونەکانی 345 لە Fattah ـن، نەک کۆرپەسی هارسین.
- دۆخی QA: خشتەی Preterite و Imperfect و بنەماکانیان بە دەقی گەڕان‌پذیری سەرچاوە بەراورد کران؛ نەفیی Imperfect و `=a` زیاد و ڕوون کران. پشکنینی وێنەی چاپکراوی لاپەڕەکانی ١٦٩–١٧٢، گوێگرتنی WAV، بەراوردی نموونەکانی (343)–(347) و پەسەندکردنی قسەکەری هارسین ماون.
- هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §108 — پشکنینی سەرچاوەییی وانەی ١٨: بکەری ناوی و بەشداربووی ڕابردوو
- سەرچاوەی سەرەکی: Belelli (2021), §§3.13.9.1–3.13.9.2، لاپەڕە چاپکراوەکانی ١٧٦–١٧٧؛ دەقی PDFی فەرمی لە هێڵەکانی 10257–10309 پشکنرا: `turn726835view0`, `turn642166view0`; هەروەها دەقی دووبارەی سەرچاوە `turn835942search25`, `turn835942search26`.
- هەردوو فۆرمی ناتەواو/ناوی لە بنەڕەتی ڕابردوو دروست دەبن. سەرچاوەی گشتیی سیستەمی کردار لە §3.13 ڕوونی دەکاتەوە کە بنەڕەتی ڕابردوو لە بکەری ناوییەوە دەتوانرێت پێشبینی بکرێت، بەڵام بنەڕەتی ئێستا بە ئاسانی لە Infinitive یان Past stem پێشبینی ناکرێت.
- Infinitive: PST stem + `-(i)n`؛ بزوێنی پاشگر تەنیا دوای بنەڕەتی کۆتایی بە بێدەنگ دەردەکەوێت. وەک verbal noun هەموو ئەرکە ناوییەکان، پاشگرە ناوییەکان و bound pronouns ـی خاوەندارێتی وەردەگرێت؛ دەتوانێت subject، direct/indirect object و complement هەبێت. نموونەی (354) `āyl āwird-in za(h)mat=a` لە Fattah (2000:513) وەرگیراوە، نەک لە کۆرپەسی هارسین.
- سەرچاوە بە وشەی cautious `seem` دەڵێت Infinitive لە هارسین وەک کردارە سەرەکیی ڕستەی لاوەکیی مەبەست دەردەکەوێت (§3.14.2.3)؛ وانەکە ئەم سنووری دڵنیاییەی پاراستووە.
- Past Participle: بەپێی ڕاپۆرتی Fattah (2000:385ff.)، دوای بنەڕەتی کۆتایی بە بێدەنگ `-ī/-e`، دوای /y/ پاشگری `-ā`، و دوای بزوێن هیچ پاشگرێک نییە و فۆرمەکە وەک PST stem دەمێنێتەوە. سەرچاوە دەڵێت زۆرجار adjective ـە و هەندێک جار noun؛ دەتوانێت complement وەربگرێت، بەڵام frequency لە کۆرپەسی بەردەستدا کەمە.
- نموونەی (355) بە تەواوی پشکنرا: `a xanī gwiɫ=a dam=e=a m-āy`; gloss: `DIST laugh.PST.PTCP flower=DRCT mouth=BP.3SG=IND IND-come.PRS.3SG`; واتای سەرچاوە: “that one who laughs and flowers come out from her mouth” [4:179]. سەرچاوە بەشداربووی ڕابردوو بە واتای Present Gerund وەک epithet شیکردووەتەوە؛ وانەکە بە دروستی ئەمە وەک بەڵگەیەکی تاک و سنووردار دەخاتەڕوو، نەک یاسایەکی بەرهەمهێنەر.
- دۆخی QA: فۆرم و گڵۆسی نموونەکانی (354) و (355)، ڕێزمانی پاشگرەکان، و سنووری بەڵگەی کۆرپەس لە دەقی PDFی فەرمی پشکنران. هیچ گۆڕانکارییەکی ناوەڕۆکی لە وانەدا پێویست نەبوو؛ چاکسازیی زیاتر بەبێ بەڵگەی نوێ ناکرێت. پشکنینی وێنەی چاپکراوی لاپەڕەکان، گوێگرتنی دەنگی کۆرپەس بۆ [4:179] و پەسەندکردنی قسەکەری هارسین هێشتا ماون.
- SHAی وانەی پشکنراو: `7a4d4fee4885b2342856c6cdc5589162310c5ff5`. وانەکە ڕەشنووسە و بڵاونەکراوەتەوە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §109 — پشکنینی سەرچاوەییی وانەی ١٧: کۆتاییە کەسییەکانی کردار
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.5، لاپەڕە چاپکراوەکانی 159–162، خشتەکانی 12–14 و نموونەکانی (319)–(328). دەقی PDFی سەرچاوە لە هێڵەکانی 9099–9248 پشکنرا: `turn621773view0`؛ فهرستی خشتەکان و شوێنیان: `turn870608view0`.
- سەرچاوە ڕوون دەکاتەوە کە هارسین ڕێککەوتنی neutral alignment هەیە و کۆتاییە کەسییەکان Subject/Agent دیاری دەکەن؛ کۆتاییەکانی ڕابردوو بە شێوەیەکی هاوسەنگ لەگەڵ بکەری کردارە ناتێپەڕ و ئەنجامدەری کردارە تێپەڕەکان بەکاردێن. دەبێت ئەمە لە یەکسانی تەواوی خشتەکانی ئێستا و ڕابردوو جیا بکرێتەوە؛ کەسی سێیەمی تاکی ئێستا `-e(t)/-ī(t)` و کەسی سێیەمی تاکی ڕابردوو `-ø` ـە.
- Table 12 (Present): `1SG -im [-m]`, `1PL -īm(in) [-ym(in)]`, `2SG -ī(t) [-y(t)]`, `2PL -ītin [-ytin]`, `3SG -e(t)/-ī(t) [-y(t)]`, `3PL -in [-n]`. شێوەی `3SG [-y(t)]` تەنیا دوای بنەڕەتی کۆتایی بە /ā/ سنووردارە؛ دوای /a/ کۆتاییی `-e(t)/-ī(t)` شوێنی بزوێنی کۆتایی دەگرێتەوە.
- Table 13 (Imperative/Prohibitive): تەنیا 2SG `-ø` و 2PL `-in/-an [-n]`. شێوەی `-an` وەک جێگرەوەی 2PL تۆمار کراوە؛ `-n` دوای بنەڕەتە کۆتاییەکانی بە /ā/ یان /a/ بەکاردێت. سەرچاوە خانەی 1st/3rd person نییە؛ نابێت لە خۆمانەوە پڕ بکرێنەوە.
- Table 14 (Past): `1SG -im [-m]`, `1PL -īm(in) [-ym(in), -min]`, `2SG -ī(t) [-y(t), -t]`, `2PL -ītin [-ytin, -tin]`, `3SG -ø`, `3PL -in [-n]`. سەرچاوە دەڵێت شێوەی یەکەمی ناو کەوانە لە کەسی 1SG، 2SG و 2PL تەنیا دوای بنەڕەتی کۆتایی بە /ā/ بەکاردێت؛ بۆیە گشتاندنی «هەموو شێوەکان دوای هەر بزوێنێک» هەڵەیە.
- نموونەکان: (319) `miŋā=yān ki ma-zā-y` [7:18] بۆ 3SG دوای /ā/؛ (320) `ma-xw-e` [2:48] بۆ /a/ کە کۆتایی شوێنی بزوێنەکە دەگرێتەوە؛ (321)–(323) دەرکەوتنی /t/ لە کۆتایی کەسی 2SG/3SG لە پێش clitic و لە کۆتایی وشە؛ (325) `čī-min` [6:30] و (327) `heywāy-min` [7:108] بۆ coalescence؛ (326) لە Fattah (2000:486) وەرگیراوە؛ (328) `bī-t?` [6:9] و پرسیارەکەی سەرچاوە دەبێت بپارێزرێت.
- چاکسازیی وانە: ڕستەی سەرەتاییی «کۆتاییەکان بە شێوەیەکی یەکسان» بۆ وەسفی وردی neutral alignment گۆڕدرا؛ کۆتاییەکانی خشتەکانی 12 و 14 لە وشەی نادروستی «دوای هەر بزوێنێک» دوورخرانەوە و تێبینیی سنووری /ā/ زیاد کرا. جیاوازیی 3SG، فۆرمی فەرمان و شێوەی پرسیارکراوی (328) پارێزراون.
- دۆخی QA: وانەکە 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، وەڵامەکان و یەک فۆتری کۆتایی هەیە. SHAی نوێی وانە: `3ae5b3644ac9cdb9c80a7bbceceaddaab4bf3bae`. پشکنینی وێنەی چاپکراوی خشتەکان، دەنگی کۆرپەس و پەسەندکردنی قسەکەری هارسین هێشتا پێویستن. هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §110 — پشکنینی سەرچاوەییی وانەی ١٦: توخمەکانی پەیوەندیی گوتار و =īš
- سەرچاوەی سەرەکی: Belelli (2021), §§3.10–3.10.1، لاپەڕە چاپکراوەکانی 129–130؛ دەقی PDFی فەرمی لە هێڵەکانی 7190–7300 پشکنرا: `turn438524view0`, پشکنینی دەقی بەستراو `turn531220view0`; بەڵگەی هاوبەش لە conjunction §3.12: `turn191143search26`.
- §3.10 پۆلی discourse particles بە پۆلێکێکی تێکەڵ وەسف دەکات کە ناو، هاوەڵناو، ئاوەڵکار، هاوار، clitic و دەستەواژەی ئاڵۆز لەخۆ دەگرێت. واتایان بە کۆنتێکست و پەیوەندیی قسەکەر/گوێگر/دەقەوە پەیوەستە؛ زۆرێک لە فۆرمەکان بنەچەی عەرەبی یان فارسییان هەیە. لە وانەدا واتای `anü ča`, `dī`, `řāsī`, `yaʕnī` وردتر کرا.
- =īš (بە دەگمەن =īž) discourse marker/additive focus clitic ـە، دەتوانێت بە ناو، هاوەڵناو، ئاوەڵکار، جێناو و کردارەوە بلکێت؛ واتاکانی ‘and, also, even, as for, indeed’ و گۆڕینی بابەت/جەختکردن لەخۆ دەگرێت.
- Allomorphs: دوای /a/ زۆرجار `=yš/=yž`، لەگەڵ گۆڕانی /a/ بۆ /e/ لە ژینگەی پەیوەندیدار؛ دوای /ö/, /ī/, /y/ زۆرجار `=š/=ž`; دوای /w/ هەردوو جۆرەکە؛ دوای /e/ `=yš/=yž` یان `=š/=ž`; تەنیا دوای بێدەنگەکان بە دەگمەن دەنگی کۆتایی clitic دەسڕێتەوە و `=ī` دەمێنێت.
- نموونەکانی (223)–(228) لە دەقی سەرچاوەدا بەراورد کران. (223) `ye dit=īš kačaɫ=a šü=e` [3:44]؛ (224) `pedar=īž=a m-āy` [3:8]؛ (225) نموونەی تەواو دەڵێت ‘Give me a worn-out rifle, so that I may go as well’ [3:53] و `min=ī(š)` دووجار هاتووە؛ (226) فۆرمی فارسی `(h)am` ـە و لەبری یان لەگەڵ =īš دەتوانێت بێت، بەڵام هەمان clitic نییە؛ (227) `a y-öw=š=a m-āy m-uš-e` [1:90]؛ (228) `öw=š xu dī heywān-īk=a` [6:26].
- چاکسازیی وانە: نموونەکانی (227) و (228) زیاد کران کە لە ڕەشنووسی پێشوو ون بوون؛ واتای هەندێک توخمی گوتار لەگەڵ وەسفی سەرچاوەدا وردتر کرا؛ تێبینیی ئەوە زیاد کرا کە شیکردنەوەی (227) بە شێوەی تاقیکارییە و نابێت وەک یاسایەکی جێگیر بخرێتەڕوو.
- دۆخی QA: 6 نموونەی سەرچاوە (223)–(228)، 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، وەڵامەکان و یەک فۆتری کۆتایی هەن. SHAی وانە: `c576df0ffc910923deeca8db88097eb1e053e345`. پشکنینی وێنەی چاپکراوی لاپەڕە 130، گوێگرتنی دەنگی نموونەکان و پەسەندکردنی قسەکەری هارسین هێشتا ماون. هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §111 — پشکنینی سەرچاوەییی وانەی ١٥: کرداری بەستراوی ئێستا
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.11.1، لاپەڕە چاپکراوەکانی 179–180؛ دەقی PDFی سەرچاوە پشکنرا: `turn448039view0` و `turn581957view0`؛ شوێنی سەرچاوە و داتای کۆرپەس: `turn466485search1`.
- خشتەی سەرچاوە: 1SG `=im [=m]`; 2SG `=ī(t) [=y(t), =t]`; 3SG `=a(s) [=s(a)/=ya?]`; 1PL `=īmin [=ymin, =min]`; 2PL `=ītin [=ytin, =tin]`; 3PL `=in [=n]`. شێوەی ناو کەوانە بەپێی دەنگی کۆتایی وشەی پێشوو مەرجدارە؛ دوای /a/ لە 3SG شێوەی پشتڕاستکراو `=sa` ـە، نەک `=ya`؛ `=ya` لەوانەیە دوای /ā/ بێت، بەڵام بەڵگەی کۆتایی نییە.
- نموونەکانی (356) و (357) بەراورد کران؛ واتای نموونەی (356) لە ڕەشنووسدا وردتر کرا بۆ «دراوسێی ئەم شوێنە کۆنانە» و سنووری بەستراوی `=sa` لە دابەشکردندا پارێزرا.
- نموونەی (358) `žin.šü=an` لە سەرچاوەدا بە `wife.husband=COP.PRS.1SG` گڵۆس کراوە؛ بەڵام `=an` لە لیستی مۆرفیمەکانی سەرچاوەدا وەک ئەڵۆمۆرفی 3PLیش تۆمار کراوە. ئەم ناهاوتایییە بە ئاشکرا وەک پرسیاری پشکنین پارێزراوە؛ هیچ یاسایەکی نوێی 1SG/3PL لێوە دەرنەهێنرا.
- نموونەی (359) فۆرمی سەرچاوەی `na jin=am na āyimīzā-īk=am` و گڵۆسی `neither sprite=COP.PRS.1SG nor human.being-INDF1=COP.PRS.1SG` ـە؛ هەڵەی پێشوو `-yk` بۆ `-īk` چاک کرا.
- دۆخی QA: نموونەکانی (356)–(359) لەگەڵ بەڵگەی PDF بەراورد کران؛ خشتەی 6 کەس و ژمارە پارێزراوە؛ 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، وەڵام و یەک فۆتری کۆتایی هەن. SHAی وانەی نوێ: `7e01945872fe2e1f18f0bc32ae7fcf8bbe25aa15`؛ commit: `3904495d1b803dc0d0458eb0f72dabebea5289c6`.
- پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی لاپەڕە 179–180؛ گوێگرتنی دەنگی نموونەکانی [1:14]، [1:46]، [2:106] و [5:13]؛ پەسەندکردنی قسەکەری هارسینی. وانەکە هێشتا ڕەشنووسە و بڵاونەکراوەتەوە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §112 — پشکنینی سەرچاوەییی وانەی ١٤: کردارە ئاڵۆزەکان و توخمە کردارەییەکان
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.2، لاپەڕە چاپکراوەکانی 152–157؛ دەقی PDF لە هێڵەکانی 8788–8970 پشکنرا: `turn115752view0`؛ ناونیشان و شوێنی بەشەکان: `turn527745view0`.
- سەرچاوە دوو پێکهاتەی جیاواز دەستنیشان دەکات: (1) توخمە ناویی + کردارێکی سووک؛ (2) کردارێکی سادە + پێشگر یان توخمە پاشکرداریی کردار. توخمە ناوییەکە زۆربەی واتای فەرهەنگی هەڵدەگرێت؛ کردارە سووکەکە زۆربەی واتای سەرەکیی خۆی لەدەست دەدات و پێکهاتەکە کردار دەکات. ئەم پرۆسەیە لە هارسین بەرهەمدارە و زۆر جار ماددەی عەرەبی/فارسی تێدایە.
- پشکنینی خشتەی کردارە سووکەکان: ڕەشنووسی پێشوو سێ بنەڕەتی لە لیستی لاپەڕەکانی 154–155ی سەرچاوە لەدەست دابوو؛ `dā-/de-`، `girt-/gird-/gir-` و `xword-/xwa-` زیاد کران، لەگەڵ توخمە ناوییە ڕاپۆرتکراوەکانیان. ئەمە چاکسازیی ناوەڕۆکییە، نە تەنیا ڕێکخستن.
- پێشگری مۆداڵی `bi-` لە سەرچاوەدا بۆ کردارە سادەکان ئەرکی پێویستە، بەڵام لە کردارە ئاڵۆزەکاندا دەتوانێت بە ئارەزوو لاببرێت؛ ئەم سنوورە لە وانەدا پارێزراوە.
- توخمە پاشکردارییەکان `=ör`، `=(e)r`، `=(i)rā/=(a)rā`، `=ā` و `=ow` بە نموونەکان و وەرگێڕانی واتایی/ئیدیۆمی جیاواز پشکنران. نموونەی `dir` لە فەتاح (2000:434–442) بەڵگەی ناوبژیوانەیە و بێلەلی دەڵێت لە داتای سەرەکی بە نموونەی زیاتر پشتڕاست نەکراوەتەوە؛ وانەکە ئێستا ئەم سنوورە ڕوون دەکات.
- چاکسازیی وانە: زیادکردنی سێ کردارە سووکە ونبووەکان؛ زیادکردنی سنووری گروپی لەکی-کرماشان و جیاوازیی سەحنە؛ پاراستنی جیاوازیی نموونەی کۆرپەسی هارسین و نموونەی فەتاح؛ ڕوونکردنەوەی ئەوەی `=ow` تەنیا یەک جار لەگەڵ `kird-/ka-` تۆمار کراوە و نابێت بە `=ā` یەکسان بکرێت.
- SHAی وانەی پشکنراو: `36b1d15b5a20fdb678295a3b1ad3b7f020bf9db0`; commit: `6df46cdd4e37addb61e9b74fadb8990f61bbc37f`.
- پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی لاپەڕە 152–157؛ گوێگرتن لە دەنگی نموونەکانی کۆرپەس [5:46]، [5:28]، [6:48]، [6:113]، [4:134]؛ پەسەندکردنی قسەکەری هارسینی و پشکنینی دەقی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §113 — پشکنینی سەرچاوەییی وانەی ١٣: کردارە هۆکارەکان و گۆڕینی تێپەڕیی
- سەرچاوەی سەرەکی: Belelli (2021), §3.13.1.3، لاپەڕە چاپکراوەکانی 150–151؛ دەقی PDF لە هێڵەکانی 8647–8723 پشکنرا: `turn630795view0`.
- یاسای فۆرمی سەرچاوە: بنەڕەتی ئێستای کردارە دروستکراوەکە بە زیادکردنی `-in-` لە بنەڕەتی ئێستای کردارە بنەڕەتییەکەوە دروست دەبێت؛ بنەڕەتی ڕابردووی هاوتا `-ān-` هەڵدەگرێت؛ کردارە دروستکراوەکان تێپەڕن و بە شێوەی ئاسایی دەگۆڕێن.
- خاڵی واتاییی گرنگ: سەرچاوە ئاگاداری دەداتەوە کە هەموو ئەم کردارە بەناو «هۆکارانە» واتای factitive/هۆکارکردنی ڕاستەوخۆیان نییە؛ زۆریان تەنیا هاوتای تێپەڕیی کردارە نا‌تێپەڕەکانن. بێلەلی ئەرکی سەرەکیی پاشگری `-n-` بە تێپەڕکردن دەبەستێتەوە. لە وانەدا فۆرمی `-in-` لە بنەڕەتی ئێستا و `-ān-` لە بنەڕەتی ڕابردوو لە ئەرکی `-n-` جیا کراونەتەوە.
- نموونەکان: `*gīrdī-/gīrd-` و `*gīrdān-/gīrdin-`؛ `*šikyā-/š(i)k-` لەگەڵ `maškī` (نا‌تێپەڕ) و `šikān-/š(i)kin-/š(i)kan-` لەگەڵ `maškane` (تێپەڕ). فۆرمە ئەستێرەدارەکان وەک بازسازی‌کراو پارێزراون.
- تێبینیی تایبەت: فۆرمی Present بە `-an-` بۆ «شکاندن» تەنیا جارێک تۆمار کراوە و سەرچاوە هۆکاری جیاوازییەکە نادیار دەزانێت؛ نابێت بە یاسایەکی گشتی بگۆڕدرێت. کردارە بنەڕەتییە نائاساییەکان بە گشتی هاوتای ئەم پرۆسەیەیان نییە؛ لە کردارە ئاڵۆزەکاندا گۆڕینی تێپەڕیی دەتوانێت بە هەڵبژاردنی کرداری سووک بێت.
- دۆخی QA: 4 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، وەڵامەکان و فۆتری کۆتایی هەن. وانە بە چاکسازیی ڕوونکردنەوەی جیاوازیی فۆرمی `-in-/-ān-` و ئەرکی `-n-` نوێ کرایەوە. SHAی نوێی وانە: `265bbf108542a9468e70355746220c087866cc31`؛ commit: `2f7dc5af6d0f1efefe1b9c43a4993b86070c0183`.
- پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی لاپەڕە 150–151؛ گوێگرتن لە نموونەکانی [1:73]، [1:17]، [5:51] و [2:64]؛ پەسەندکردنی قسەکەری هارسینی و پشکنینی دەقی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §114 — پشکنینی سەرچاوەییی وانەی ١٢: جێناو و هاوەڵناوی نادیار
- سەرچاوەی سەرەکی: Belelli (2021), §3.6، لاپەڕە چاپکراوەکانی 111–118؛ §3.6.1، لاپەڕەکانی 118–120. دەقی PDF و نموونەکان پشکنران: turn840322view0، turn525283view2، turn525283view1، turn525283view0، turn525283view3.
- بنەمای گشتی: جێناو و هاوەڵناوی نادیار لە هارسین هەردووکیان فۆرمی سادە و ئاڵۆزیان هەیە؛ زۆرجار فۆرمەکان هاوشێوەن و هەندێکیش دەتوانن ئاوەڵکار یان جێناوی پەیوەندی بن. جیاوازیی زیندوو/نازیندوو لە kas(ī) و hin(ī) و har čī/har če بەرامبەر har kī/har ke پارێزراوە.
- چاکسازییە گرنگەکان: ahad(ī) زیاد کرا بە تێبینیی ئەوەی لە دەقەکانی هارسین تەنیا لەگەڵ hüč/hīč بە پێکهاتەی نادیاری ئاڵۆز هاتووە (hīč_ahad-ī nīya [3:14])؛ بەکارهێنانی سەربەخۆی بۆی دروست نەکرا. تێبینیی yak نوێ کرایەوە بۆ ئەوەی ئەرکی دابەشکەر و واتای هاوبەشی/یەکتر لە §3.3.3 لە yak-tir-ī «یەکێکی تر» جیا بکرێتەوە.
- hardik وەک جێناو و هاوەڵناو پارێزراوە؛ har dö تەنیا یەک بەڵگەی هاوەڵناوی هەیە و بەڵگە بۆ ئەرکی جێناوی بەس نییە. {xxx} لە نموونەی har_kām [4:177] بە کەلێنی سەرچاوە پارێزراوە و پڕ نەکراوەتەوە.
- tir: سەرچاوە دەڵێت بە شێوەی پرۆسۆدی بە ناوەوە دەبەسترێت و بە شێوەی تاقیکاری وەک stressed phrasal affix شیکراوەتەوە؛ tirik لە Fattah (2000:343) ڕاپۆرت کراوە و لە DoBeSیشدا هەیە. شیکردنەوەکە لە وانەدا وەک شیکردنەوەی تاقیکاری پارێزراوە، نە پاشگری وشەییی یەکلاکەرەوە.
- تێبینیی ناوەڕۆکی: بەشی 3.6 لیستێکی زۆرتر لە فۆرمە نادیارەکان دەگرێتەوە، لەوانە hüč/hīč، hīčka، (h)ame، tamām، kwil، čan(ī) و هتد. وانەکە نموونە سەرەکییەکان وەردەگرێت، بەڵام پێویستە پێش بڵاوکردنەوە ڕوون بکرێتەوە کە لیستەکە هەموو فۆرمەکانی بەشەکە ناگرێتەوە، یان بەشێکی تەواوکاری زیاد بکرێت.
- SHAی نوێی وانە: daf4996ef7d6a4e8de1095e7cbf72c7f0b6beb9e؛ commit: af122c9e97ff2d5da28307ede25be063951922cc.
- دۆخی QA: 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، وەڵامەکان و فۆتری کۆتایی هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی لاپەڕە 111–120؛ گوێگرتنی نموونەکانی کۆرپەس و پەسەندکردنی قسەکەری هارسینی و پشکنینی دەقی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §115 — پشکنینی سەرچاوەییی وانەی ١١: پۆلێنکەر و وشەی پێوانە
- سەرچاوەی سەرەکی: Belelli (2021), §3.7.1، لاپەڕەکانی 122–123؛ §3.8، لاپەڕەکانی 124–125. دەقی PDF و نموونەکان پشکنران: turn115752view0، turn527745view0.
- لە نموونە کۆرپەسییەکانی سەرچاوە، تەنیا gila بە مانای «پارچە/یەکە» بە شێوەی پۆلێنکەر بەڵگەدارە؛ نموونەکان dö gila huř birsāq [1:67]، si gila dit [7:1–7:2] و si čwār gila āyl [5:45]. ناوی ژمێردراو بە شێوەی تاک دێت و ئیزافە لە نێوان پۆلێنکەر و ناوەکەدا نییە؛ پۆلێنکەر دەتوانێت لە هەندێک دەربڕیندا لاببرێت.
- فۆرمەکانی sar، sīx، liŋ، lam، das و فۆرمە کاریگەرییە فارسییەکان tak، tā، nafar، tan لە Fattah (2000:321ff.) بە ناوبژیوانی Belelli دەگێڕدرێنەوە، بەڵام لە نموونەکانی کۆرپەسی هارسینی ئەم توێژینەوەیەدا نەدۆزراونەتەوە. lam سنووری گروپی لەکی-کرماشانیدا هەیە و نابێت بە هارسین گشتاندن بکرێت. نموونەی panj lam āyl āwird-ø لە Fattah (2000:324) ـە، نە DoBeS corpus.
- وشەی پێوانە: نموونەی کۆرپەسی ye man xwirī [1:28] (man نزیکەی 3kg) و ye qāšoq řün [5:33]. kīlu و mitr لە سەرچاوەدا ناودەبرێن، بەڵام لە خشتەی نموونە ڕستەی کۆرپەسی دیاریکراویان نییە. لە وانەدا ئەم جیاوازییە ڕوون کراوەتەوە.
- چاکسازییەکان: تێبینیی پێکهاتەی si čwār gila āyl زیاد کرا، چونکە وەرگێڕانی سەرچاوە «سێ یان چوار منداڵ» مەودای ژمارەیی پیشان دەدات؛ پێویستی بە پشکنینی دەنگ/کۆنتێکست هەیە. نموونەی dö gila huř birsāq وەک پێکهاتەیەکی تێکەڵ پارێزراوە و نابێت لێیەوە جێگۆڕکێی ئازادی پۆلێنکەر/پێوانە هەڵبهێنرێت.
- SHAی نوێی وانە: 05f31f43bc656b9fce42825f48655ef7c4541639؛ commit: 1ae00296206601a2994c01f73f244916e86f9fc2.
- دۆخی QA: 4 ڕاهێنان، 4 پرسیاری تاقیکردنەوە، وەڵامەکان و فۆتری کۆتایی هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی لاپەڕە 122–125؛ گوێگرتنی نموونەکانی [1:67]، [7:1–7:2]، [5:45]، [1:28]، [5:33] و پشکنینی کۆنتێکستی ژمارەیی؛ پەسەندکردنی قسەکەری هارسینی و ڕاستکردنەوەی دەقی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §116 — پشکنینی سەرچاوەییی وانەی ١٠: ژمارەی ڕەها و ڕیزبەندی
- سەرچاوەی سەرەکی: Belelli (2021), §3.7.1 لاپەڕەی چاپکراوی 121؛ §3.7.2 لاپەڕەکانی 123–124. دەقی PDF: turn547398search27، turn547398search24، turn547398search28.
- ژمارە ڕەهاکان: لیستەکە تێکەڵەی فۆرمە بەڵگەدارەکانی کۆرپەس و فۆرمەکانی ڕاپرسیی ڕاستەوخۆ/ئەرشیفی DoBeS ـە؛ لە وانەدا شوێنی کۆرپەس بە جیاوازی تۆمار کراوە. ژمارەی ئاڵۆز بە ڕیزبەندیی توخمەکان و هاوەڵبەندی =ö پێکدێت؛ لە قسەی خێرادا =ö دەتوانێت کورت یان بسڕدرێتەوە.
- ڕەها و نزیکەیی: ye لە پێش ژمارە و دوو ژمارەی بەدوای یەکدا دەتوانن نزیکەیی/مەودا دەرببڕن؛ نابێت هەموو دانانی دوو ژمارە بە واتای کۆکردنەوەی ورد بخوێندرێتەوە. نموونەی دوو ژمارە لەگەڵ gila لە وانەی 11دا وەک بەڵگەی هاوشێوەی سەرچاوە جیا کراوەتەوە.
- دابەشکاری: دووبارەکردنەوەی ژمارە و =a؛ نموونەی yaka_yak=a لە [7:61]. duān لە نموونەی (220) و (221)دا بە ئاگادارییەوە شیکراوەتەوە؛ سەرچاوە دەڵێت لانی‌کەم یەک نموونە واتای partitiveی ڕوونی نییە و دەتوانێت جێگرەوەی dö بێت. nism «نیوە»؛ پارادایمی زیادە دروست نەکرا.
- ڕیزبەندی: پاشگری سەرەکی -im، هەندێک جار -om؛ لە ژمارە ئاڵۆزدا بە توخمی کۆتایی دەبەسترێت. yakim/yakom یان avaɫ «یەکەم»؛ siwim «سێیەم». دوای /a, ā/ دەنگی گلۆتالی و دوای /ö, ī/ هاوشوێنی glide هەیە. فۆرمەکانی -īnی Fattah (2000:304) لە داتای هارسینی بەردەستدا نەدۆزراونەتەوە؛ سەرچاوە ئەرکیان لە ordinalی سەرەکی جیا دەکات: ناتوانن ئاوەڵکار بن، پێش ناو دێن و واتای تەواوکەری زنجیرە دەردەبڕن. ئەم جیاوازییە لە وانەدا زیاد کرا.
- SHAی نوێی وانە: 43593fbe9ef2753a1889f8fb350f97d8f2cddee1؛ commit: 4df137b21768165ca95bb88660851d628dd44bc9.
- دۆخی QA: 6 ڕاهێنان، 5 پرسیاری ڕاست/هەڵە، وەڵامەکان و فۆتری کۆتایی هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی لاپەڕە 121–124؛ گوێگرتنی نموونەکانی [1:98]، [1:66]، [1:107]، [4:127]، [7:65]، [1:93]، [2:53]، [1:73]، [4:93]، [4:88]، [laki_conv_1, 3:47]، [laki_conv_1, 4:35–4:36]، [2:53]، [2:56]، [5:19–5:20]، [5:45]، [7:61]، [3:28]، [3:43]، [2:40] و [4:31]؛ پشکنینی گۆڕانی دەنگی و پەسەندکردنی قسەکەری هارسینی و دەقی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §117 — پشکنینی سەرچاوەییی وانەی ٩: هاوەڵناو و پلەکانی بەراورد
- سەرچاوەی سەرەکی: Belelli (2021), §3.2، لاپەڕە چاپکراوەکانی 90–91؛ §3.2.1، لاپەڕەکانی 91–93. دەقی PDF: turn835913search0، turn835913search24، turn835913search25، turn835913search26.
- هاوەڵناوەکان بۆ ڕەگەز و ژمارە ناگۆڕدرێن؛ لە NPدا بە گشتی دوای ناو دێن و دەتوانن بە juxtaposition، =i یان پێکهاتەی =a پەیوەست بن. پێش ناو هەندێک جار بە -a-ی پەیوەندی دێن. هاوەڵناوە هاوئاهەنگەکان دەتوانن بە =ö پەیوەست بن.
- هاوەڵناوی پێشبڕگەیی لە نموونەکانی (76)–(77) پێش کۆپولا/کرداری «بوونەوە» دێت. سنووری ناو/هاوەڵناو نەرمە: bīčāra لە [1:105] بە ئەرکی ناو؛ mirwārī لە [4:114] بە ئەرکی هاوەڵناو؛ xās لە [1:58] بە ئەرکی هاوەڵکاری شێواز هاتووە. ئەم نموونانە لە وانەدا زیاد کران.
- بەراوردی زیاتر بە -tir؛ allomorph -tirik بە نموونەی DoBeS [laki_conv_1, 1:54–2:08] پشتڕاست کراوەتەوە، بەڵام نموونەی تەواوی (84) لە وانەدا بەهۆی پێویستیی پشکنینی وردتر و گوێگرتن بەکارنەهێنراوە. ستانداردی بەراورد بە va/až دەناسرێت؛ بەبێ ستاندارد، -tir دەتوانێت واتای جەخت/کەمکردنەوە هەبێت. jür بنەمای بەراوردی یەکسانییە؛ čü لە سەرچاوەدا تەنیا وەک ئەگەری باس کراوە.
- -tirīn لە -tir + -īn دابەش دەکرێت، پێش ناوی سەرەکی دێت و بێ ئیزافەیە؛ بەڵگەی ڕاستەوخۆ کەمە، be(h)tarīn ڕێک‌نەکەوتوو و جێگرەوەییە. هەندێک بنەی کۆنی بەراوردی جێگرەوەیان هەیە: xu/xās، be(h)، zīyād/fira و bīš. فۆرمەکان وەک خۆیان پارێزراون و بۆ هەموو هاوەڵناوەکان گشت نەکراون.
- پلەی بەرزترین ڕەها بە فۆرمی بنەڕەتی + fira/xeylī دەردەبڕدرێت؛ نموونە (88) [4:22]. zīzī [7:21] و düredür [1:124] دووبارەکردنەوەی هاوەڵکاریی جەخت/دابەشکارن، نە پاشگری -tirīn.
- چاکسازییەکان: نموونەی ناو/هاوەڵناو/هاوەڵکاری زیاد کرا؛ جیاوازیی inherited comparative bases زیاد کرا؛ absolute superlative لە suffixal superlative جیا کرا؛ شوێنی سەرچاوە ڕاست کرایەوە بۆ §§3.2–3.2.1، pp.90–93.
- SHAی نوێی وانە: e5a04ad7b36269811411733cc12401b79538ec35؛ commit: 1fd15917c5934af6f8a060cfa13a7fa3934227ec.
- دۆخی QA: 6 ڕاهێنان، 5 پرسیاری ڕاست/هەڵە، وەڵامەکان و فۆتری کۆتایی هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی pp.90–93؛ گوێگرتنی نموونەکانی [4:18–19]، [4:66]، [2:23]، [4:47]، [1:105]، [4:98]، [7:8]، [4:114]، [1:58]، [4:63]، [6:34]، [6:58]، [6:137]، [4:22]، [7:21]، [1:124] و دەقی تەواوی (84)؛ پەسەندکردنی قسەکەری هارسینی و دەقی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §118 — پشکنینی سەرچاوەییی وانەی ٨: هاوەڵکارەکان
- سەرچاوەی سەرەکی: Belelli (2021), §3.9–§3.9.4، لاپەڕە چاپکراوەکانی 126–128. دەقی PDF: turn837127search24، turn837127search27، turn837127search25.
- پێناسەی هاوەڵکار لە هارسین فراوان و سنووری پۆلەکە نەرمە؛ ناو و هاوەڵناو دەتوانن بە ئەرکی هاوەڵکاری بەکاربهێنرێن، هاوەڵکار دەتوانێت ئاستی ڕستە/دیسکۆرس بگرێتەوە یان هاوەڵناو و هاوەڵکارێکی دیکە بگۆڕێت. لە ڕووی فۆرمەوە لەگەڵ پێشگرەکان هاوبەشی هەیە.
- Manner §3.9.1: adjective-adverbs qašaŋ، xās، řās، amānatī، zü، nāxwidāgā(h)؛ demonstrative/indefinite ījürī/ejürī، ajürī، har nuʕ؛ Arabic adverbs hatman، ʕamdan، kwil(l)an، hödudan؛ reduplicated zīzī، töntön، yaka yak؛ va/=a + abstract noun: va/=a xwiš(h)āɫī.
- Time §3.9.2: adjective-adverbs zü/dīr؛ nominal/deictic items īmšöw، īla، anjā، iska؛ Arabic loans alʔān، hālā، avaɫ، āxir، baʕd، baʕdan، belaxara؛ pas، dī، dögila، duwāra، so/sob(h)، šöso، ye dafʕa. -hā can function adverbially in modat(h)ā [4:68]. zim(is)sānal comes from Fattah (2000:654), not Belelli Harsini corpus; lesson explicitly labels provenance.
- har has three functions in source: indefinite adjective (§3.6), emphatic discourse particle (§3.10), and a tentative emphatic/reiterative adverbial particle comparable to Persian hey. Reiterative interpretation is not certain and is qualified in lesson.
- Place §3.9.3: many noun-adverbs; īlā/alā, har je, ařyā/ařya, ařer, ařetā, dīm, era, vera, wira; va/=a + directional/place forms; overlap with prepositions and complex predicates. -al in wirala adds approximate meaning; va/=a düredür is reduplicated.
- Quantity/degree §3.9.4: eqira, aqira, har čī, qirī, ye zaře, fira, lāaqaɫ, faqat; some precede adjectives to form absolute superlatives (§3.2.1).
- چاکسازییەکان: زیادکردنی پێناسەی سەرچاوەییی فراوان و سنووری نەرم؛ ڕوونکردنەوەی -hā و جیاکردنەوەی zim(is)sānal وەک Fattah؛ وردکردنەوەی سێ ئەرکی har و سنووری ئەگەریی ئەرکی دووبارەبوونەوە؛ زیادکردنی -al/دووبارەکردنەوە لە هاوەڵکاری شوێن.
- SHAی نوێی وانە: d63daa9b9ab449275ff2900a603befda73d8d46e؛ commit: 55a5dce0168ad7961d1b13ec6270ce7538d95f1e.
- دۆخی QA: 6 ڕاهێنان، 5 پرسیاری ڕاست/هەڵە، وەڵامەکان و فۆتری کۆتایی هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی pp.126–128؛ گوێگرتنی نموونەکانی [2:96]، [1:111]، [2:62]، [6:61]، [2:36]، [6:44]، [2:40]، [2:60]، [2:29]، [7:98]، [2:68]، [3:46]، [laki_conv_1, 0:24]، [laki_conv_1, 4:37]، [7:21]، [laki_conv_1, 0:41]، [7:61]، [2:107]، [1:119]، [4:68]، [3:81]، [2:8]، [4:137]، [1:79]، [4:151]، [4:150]، [1:126]، [2:78]، [7:7]، [1:49]، [2:42]، [1:73]، [2:99]، [1:131]، [6:184]، [1:44]، [2:86]، [1:115]، [1:124]، [6:151]، [6:85]، [6:136]، [2:85]، [3:66]، [2:100]، [6:166]، [6:54]; پەسەندکردنی قسەکەری هارسینی و دەقی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §119 — پشکنینی سەرچاوەییی وانەی ٧: پرسیارکەرەکانی هارسین
- سەرچاوەی سەرەکی: Belelli (2021), §3.5، لاپەڕە چاپکراوەکانی 107–111. دەقی PDF: turn287551search24، turn287551search27، turn287551search28، و هێڵەکانی پشکنراو لە turn255673view0.
- پرسیارکەرەکان جێناو، هاوەڵناو و هاوەڵکار دەگرنەوە و لە پرسیاری ڕاستەوخۆ و ناڕاستەوخۆدا دێن. سەرچاوە تێبینی دەکات پرسیارکەر و نەناسراوەکان تا ڕادەیەک جیاوازیی زیندوویی دەپارێزن: kī «کێ؟» بەرامبەر ča/čī «چی؟». ئەم خاڵە لە پێشەکیی وانە زیاد کرا.
- ča جێناوی پرسیارکەرە؛ če هاوەڵناوە و ناوی دوای خۆی بە پاشگری نەناسراو دەهێنێت؛ čī جێناوە و لە داتای بەردەستدا تەنیا پێش =aی کۆپولای سێیەمی تاک تۆمار کراوە. če هەروەها دەتوانێت واتای سەرسوڕمان هەبێت.
- čü و čijürī «چۆن؟»؛ čan(ī) «چەند؟»؛ ku/kura «لە کوێ؟»؛ key «کەی؟»؛ ařā «بۆچی؟». لە نموونەی (158) بەشی [...] وەک نادیار پارێزراوە؛ پڕکردنەوەی خەیاڵی ڕێگەپێدراو نییە.
- kām «کام؟»: سەرچاوە دەڵێت یەک نموونەی هارسینی هەیە، بەڵام نموونەی (161) بە Fattah (2000:682) سەرچاوەدارە؛ ناهاوتاییی سەرچاوە/ڕاپۆرت لە وانەدا ئاشکرا کرا و فۆرمەکە وەک بەڵگەی ڕاستەوخۆی کۆرپەس نەژمێردرا.
- mar: تەنیا نموونەی (162) [2:61]. سەرچاوە واتایەکی پراتگماتیکی «isn't it true that...?» و پرسیاری ڕەوانی، سەرسوڕمان، ناڕەزایی یان ئەگەری شت دەدات؛ بەڵام gloss ـی وشەیی mar لە نموونەدا “but” ـە. وانەکە جیاوازیی نێوان واتای پراتگماتیکی و gloss پاراستووە، و فۆرمەکە بە وشەی پرسیاری ئاسایی نەناسێنراوە.
- پێشگر + پرسیارکەر: ařā ku/kura، vere ku/kura، va ku، va kī، ařā ča، va pey če. نموونەکانی Fattah (2000:686، 687، 690) لە بەڵگەی کۆرپەسی هارسین جیا کراونەتەوە؛ نموونەی (160) [Fattah 2000:687]، (161) [Fattah 2000:682]، (165) [Fattah 2000:686]، (168) [Fattah 2000:690].
- چاکسازییەکان: زیادکردنی جیاوازیی زیندوویی؛ ڕوونکردنەوەی ناهاوتاییی kām؛ پاراستنی mar بە دوو ئاستی شیکردنەوە؛ دیاریکردنی نموونە گوازراوەکان؛ پاراستنی [...] لە (158).
- SHAی نوێی وانە: 1498d28aeef6d0ae3ca314e594f468c31af48c4d؛ commit: beba1e52d4591fa0580ec73e4013d061112e56f2.
- دۆخی QA: 6 ڕاهێنان، 5 پرسیاری ڕاست/هەڵە، وەڵامەکان و یەک فۆتری کۆتایی هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی pp.107–111؛ گوێگرتنی نموونەکانی [1:105]، [2:103]، [6:59]، [4:86]، [1:92]، [4:62]، [6:176]، [1:129]، [4:40]، [6:138]، [6:28]، [1:71]، [4:124]، [2:22]، [2:61]، [2:86]، [7:39]، [6:175]، [4:57]، و ڕاستکردنەوەی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §120 — پشکنینی سەرچاوەییی وانەی ٦: هاوەڵناوی ئاماژە و جێناوی ئاماژە
- سەرچاوەی سەرەکی: Belelli (2021), §3.4–§3.4.2، لاپەڕە چاپکراوەکانی 103–106؛ بۆ =a هەروەها §3.1.6.2، لاپەڕەکانی 87–88. بەڵگەی دەقی: turn287849search0، turn287849search23، turn287849search25، turn287849search27، turn287849search28.
- هاوەڵناوی ئاماژە: نزیک ī/e، دوور a؛ ī/e بە شێوەی ئازاد جێگۆڕکێ دەکەن، ī کەمێک زیاترە. فۆرمەکان لە ژمارەدا ناگۆڕێن و پێش ناو/گروپی ناویی دێن.
- نموونەکانی (132)–(135) ī dit=a, a dit=a, ī dit-al=a, a dit-al=a نیشان دەدەن نیشانەی کۆ لە ناوەکەدایە، نە لە هاوەڵناوی ئاماژەدا.
- کلیتیکی ئاماژەیی =a بە شێوەی ئاسایی لە کۆتایی گروپی ناوییەکەدا دێت؛ ئەگەر کلیتیکی بەستراوی کەسی یان زیادەیی هەبێت، =a دوای ئەوان دێت: (69) ī köwš-al=t=a, (70) a damād=ī=a, (71) e jawān=i veɫgard=īš=a. لە نموونەی (72) لە کۆتایی ڕستەوە دەرکەوتووە بە شیکردنەوەی نادڵنیا.
- =a لە ڕووی فۆرمەوە هاوشێوەی کۆپولای ئێستای سێیەمی تاک، نیشانەی Indicative و directional particle ـە؛ جیاکردنەوە بە کۆنتێکست و شوێنی ڕێزمانی دەبێت. لە نموونەی ya čī=a?دا =a کۆپولا، لە ī dit=aدا نیشانەی ئاماژەییە.
- دۆخی نەهێنانی =a: نموونەکانی ī pirīzī, e lebās taɫāʔī, ī eždehā هەموویان نزیکن و کۆتاییان بە دەنگدارە؛ بەڵام سەرچاوە ناتوانێت هۆکارەکە بە دڵنیایی دیاری بکات. لە پێکهاتەی هاوبەشکراو بە =ö و لە بەرامبەرکردنی دوو ئاماژەش =a لادەبرێت.
- جێناوی ئاماژە: تاک نزیک ya، دوور ava؛ کۆ نزیک yāna/yānala، دوور awāna/awānala. -al دەتوانێت بە فۆرمی کۆ زیاد بکرێت؛ yānala/awānala فۆرمی درێژکراون.
- هاوشێوەیی: awāna لە فۆرمدا لەگەڵ جێناوی کەسیی سێیەمی کۆ یەکسانە؛ öw دەتوانێت لەگەڵ ava بگۆڕدرێتەوە؛ ya/yāna هەندێک جار شوێنی جێناوی سێیەم دەگرن؛ هاوەڵناوەکانی ī/e و a هەندێک جار بە ئەرکی جێناوی دێن. ئەمانە جێگۆڕکێی بێ‌سنوور نین.
- نموونەی (141) yānala=ö awānala birā=n بە Fattah (2000:250) سەرچاوەدارە و وەک بەڵگەی ڕاستەوخۆی کۆرپەسی هارسین نیشان نەدراوە.
- چاکسازییەکان: ڕوونکردنەوەی زنجیرەی کلیتیکەکان؛ جیاکردنەوەی =aی ئاماژەیی لە کۆپولا/Indicative/directional؛ زیادکردنی نموونەکانی (69)–(71) و تێبینیی نادڵنیایی (72)؛ ڕوونکردنەوەی حاڵەتەکانی نەهێنانی =a و سنووری هاوشێوەیی جێناوەکان.
- SHAی نوێی وانە: 071fdf40bbcd295a563195284f9300fce04b54e4؛ commit: 4ef0858e62da05a015c4d31611eab738c2172d70.
- دۆخی QA: 5 ڕاهێنان، 4 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری کۆتایی هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی pp.87–88 و 103–106؛ گوێگرتنی نموونەکانی [1:55]، [2:88]، [7:14]، [4:81]، [5:43]، [7:10]، [1:74]، [2:84]، [3:78]، [6:19]، [3:17]، [1:15]، [3:82]، [5:18]، [2:66]، [1:92]، [2:34]، [3:38]، [3:54]، [laki_conv_1, 8:16]، [6:58]، [2:48]، [2:78]؛ پشکنینی سۆرانی و پەسەندکردنی قسەکەری هارسینی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.

## §121 — پشکنینی سەرچاوەییی وانەی ٥: جێناوی سەربەخۆ و کلیتیکی جێناوی
- سەرچاوە: Belelli (2021), §3.3، §§3.3.1–3.3.2، pp.93–100؛ Table 7 پ.93، Table 8 پ.96. بەڵگەی دەقی: turn495803search0، turn495803search24، turn495803search25، turn495803search27، turn495803search28.
- Table 7: mi(n), ma / īma / tö(n) / homa / öw / awāna. سەرچاوە دەڵێت هارسین جێناوی کەسیی تایبەتی بۆ سێیەمی تاک/کۆ نییە؛ فۆرمەکانی سێیەم زۆر لەگەڵ جێناوی ئاماژە هاوبەشن. homa تایبەتمەندیی گروپی Laki-Kermānshāhi ـە؛ نابێت بۆ هەموو لەکی بگوازرێتەوە.
- Table 8 bound pronouns: 1SG =im [=m], 1PL =mān; 2SG =it [=t], 2PL =tān; 3SG =ī/=e [=y], 3PL =yān. =m و =t دوای دەنگدار دەردەکەون. کلیتیکەکان بە ناو، reflexive، کردار، پێشگر، ژمارە و quantifier دەبەسترێن.
- Independent pronouns function as subject (explicit pronoun generally emphasis/contrast because verb indexes subject), expressed referent in left/right dislocation, direct object, prepositional complement, and second element of annexation/possessive construction. In functions iii–v they alternate pragmatically with bound pronouns to express stronger contrast/topic shift, not unrestricted free variation.
- Example (99) complete form recovered: mi bi-wāz-im=a tö, vagard mi ʕarusī bi-ke-y; English ‘I shall claim you (as my wife), you shall marry me’. Example (100) hidīya mi bi-gir-ø ‘Take my present’.
- Lesson updated with full paradigms, examples (101)–(103), restored complete (99), and possessive construction note. SHA: 5d6d66d4ec0eb319ea5da94ddd7107fe52e98495; commit: 909c96c1e754c9b34720cacbd49b6e03496684a9.
- Structural QA: one exercise section, one quiz section, answer key, one Avasin footer. Remaining: inspect printed page images pp.93–100, listen to corpus audio examples [6:78], [4:117], [2:61], [2:32], [2:92], [2:104], [7:34], [4:62], [4:86], [6:32], [1:72], [1:132], [2:63], [4:151]; check gloss/translations with Harsini speaker and Sorani editor. Draft only; no catalog, lessons/index.json, main, or live site changes.

## §122 — پشکنینی سەرچاوەییی وانەی ٤: هاوبەستەرەکانی هارسین
- سەرچاوە: Belelli (2021), §3.12 pp.143–144؛ §3.14.1 pp.195–196 بۆ هاوبەستەری ئاستی ڕستە. بەڵگەی دەقی: turn643602search24، turn643602search26، turn643602search25.
- =ö «و» هاوبەستەری کلیتیکی سەرەکیی هارسینە. ئاراستەی گشتی دووبارەکردنەوەی دوای هەر ئەندامی لیستە؛ بەڵام juxtaposition بە وەستان و هێنانی هەڵبژاردەییی کلیتیک پێش ئەندامی کۆتایی ڕێگەپێدراوە. نموونە (294) [7:12] و (295) [7:10].
- =ö دەتوانێت لەگەڵ =īš «هەروەها» بەکاربهێنرێت: (296) žin=ö pyā=yš maxlut=in [laki_conv_1, 4:19–4:21]. =īš زیادەییە، نە هاوبەستەری «و».
- شێوە دووانەکان: (h)am … (=ö) (h)am «هەم … هەم»؛ či … (=ö) či «ئایا … یان» و «هەم … هەم» بە پێی کۆنتێکست؛ na … (=ö) na «نە … نە». نموونەکانی (297) [1:89] و (298) [laki_conv_1, 18:34–18:35].
- na … (=ö) na لە §3.12دا تەنیا لیست کراوە، بەڵام نموونەی (412) لە §3.14.1 دەری دەخات: na jin=am na āyimīzā-yk=am ‘I’m neither a sprite nor a human being’ [1:46]. ئەمە لە وانەدا زیاد کرا.
- yā «یان» دەتوانێت تەنیا یەک جار یان بە شێوەی yā … (=ö) yā «یان … یان» بێت؛ =öی ناوەڕاست هەڵبژاردەییە. نموونەکانی (299) [laki_conv_1, 5:15–5:18] و (300) [5:29].
- هاوبەستەری ئاستی ڕستە: (411) =ö دوو کردار/ڕستە دەبەستێتەوە [4:136]؛ (413) či … či لەگەڵ دوو کردار [laki_conv_1, 6:57–6:59]؛ (414) yā … yā لەگەڵ گروپی ژمارەیی [laki_conv_1, 11:08–11:10]. valī «بەڵام/بەڵامەوە» لە §3.14دا وەک adversative connective ناسێنراوە.
- چاکسازییەکان: گۆڕینی پێناسەی سەرەتایی بۆ ئەوەی وشە، گروپ، ڕستە و دەستەواژە بگرێتەوە؛ زیادکردنی واتای دووانەی či … či؛ زیادکردنی نموونەی ڕاستەوخۆی na … na لە §3.14؛ ڕوونکردنەوەی yā … (=ö) yā؛ زیادکردنی نموونەکانی ئاستی ڕستە و valī.
- SHAی نوێی وانە: 4c2c0e7808713704c0c08510d924a21d38e8459c؛ commit: 476ef0cf441712339b4dca80aa57ae098c25dcf9.
- QA: 5 ڕاهێنان، 4 پرسیاری تاقیکردنەوە، وەڵامەکان و یەک فۆتری Avasin هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی pp.143–144 و 195–196؛ گوێگرتنی دەنگی نموونەکان بە سەرچاوەی کۆرپەس؛ پەسەندکردنی قسەکەری هارسینی و ڕاستکردنەوەی سۆرانی. وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §123 — پشکنینی سەرچاوەییی وانەی ٣: پێشگر و پێکهاتەی دەوریی هارسین
- سەرچاوەی بنەڕەتی: Belelli (2021), §3.11 pp.131–142: §3.11.1 پێشگرە سەرەکییەکان، §3.11.2 پێشگرە لاوەکییەکان، §3.11.3 پێکهاتە دەورییەکان. بەڵگەی دەقیی پشکنراو: turn961309view0 و turn632643view0 و turn270000view0.
- چاکسازی: پێشگرە سەرەکییەکان و واتاکانیان ڕوون کرانەوە؛ `va` لە پەیوەندیی شوێن/سەرچاوە/ئاراستە و ئامراز/ماددە جیاکرایەوە؛ جیاوازیی پێشگری `va` و کلیتیکی `=a` پارێزرا و واتای `=DRCT` بەڵگەدار کرا، تەنانەت کاتێک سەرچاوە یان شوێن دەردەبڕێت.
- فۆرمە سنووردارەکان: `čü` تەنیا یەک جار و لە کۆنتێکستی نادیار؛ `bī` لە کۆنتێکستی نادیار؛ `az` تەنیا یەک جار و لەوانەیە بە کاریگەریی فارسی؛ `bi` و `bā` و `dar` وەک فۆرمی وەرگیراو/کەم‌باو نیشان دران، نە یاسای بەرهەمدار.
- زیادکرا: گروپەکانی پێشگرە لاوەکییەکان و پێکهاتەکانی `vagard/agard/ard`، `varin/arin`، `vere`، `jür` و `mes(ɫ)e`؛ فۆرمەکانی `va/=a` لەگەڵ ناوەکانی شوێنی؛ پێکهاتە دەورییەکانی `=(a)rā`، `=(i)rā` و `=ā`، بە پاراستنی نادڵنیاییی پەیوەندییان بە پێشگری کردار.
- پەیوەندیی جێناو: `va-n=ī` و `=a-n=ī` بە `EU?`ی سەرچاوە نیشان دران؛ `ař=e` و `ařā=y` بۆ 3SG و `ařyān` بۆ 3PL جیا کرانەوە؛ فۆرمی نەبەڵگەدار `*ařāyān` ڕەت کراوەتەوە.
- SHAی وانە دوای پاککردنەوەی دووبارەبوونەوەی بەشەکان: ba7be7cd5794959fef09858bd8d256d92577a449. Commitی کۆتاییی وانە: bcda2936ccbcfad1464f679ec1b0b4ce411b2fcd.
- QA: بەشی پێکهاتە دەورییەکان، بەشی کلیتیکی جێناو، 5 ڕاهێنان، 4 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin لە فایلەکەدا هەن. دۆخی وانە ڕەشنووسە؛ پێویستی بە پشکنینی وێنەی چاپکراوی pp.131–142، گوێگرتنی نموونەکانی کۆرپەس و پەسەندکردنی قسەکەری هارسینی و ڕاستکردنەوەی سۆرانی هەیە. هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §124 — پشکنینی سەرچاوەییی وانەی ٢: ناو، گروپی ناوی، ئیزافە و پێکهاتەی کراوە
- سەرچاوە: Belelli (2021), §3.1 pp.71–89؛ بەتایبەتی §3.1.3.1 pp.74–77، §3.1.3.2 pp.77–80، §3.1.4 pp.80–83، §3.1.5 pp.83–86. بەڵگەی دەقی پشکنراو: turn650944view0، turn650944view1، turn650944view2، turn650944view3، turn511829view0، turn511829view1، turn511829view2، turn451593search28، turn451593search29.
- چاکسازیی دیاریکراوی: جیاکردنەوەی نیشانەی جەختی نووسراوی `-á` لە مۆرفیمی بنەڕەتیی `-a`؛ زیادکردنی ئەلوومۆرفی `-ka` دوای /ā/، هەندێک سڕینەوەی بزوێن، ئەرکی vocative، و هەڵوەشاندنەوەی نیشانەی دیاریکراو لە هەندێک کۆنتێکستدا.
- نادیارێتی: ڕوونکردنەوەی `-e/-ī`، `-īk` لە کۆنتێکستی مۆرفیمی دواوە، گەیشتنی پاشگری نادیارێتی بە کۆتاییی وەسفکەر لە گروپی ناوی، و بەکارهێنانی `ye` لەگەڵ یەکێک لە پاشگرەکان. `-e` و `-ī` بە یاسای دابەشبوونی دڵنیا نەناسێنران.
- کۆ: `-al` و ئەلوومۆرفی `-l` دوای /ā,a/؛ `-el` وەک فۆرمێکی سنووردار؛ هەروەها فۆرمە کەم‌باوە فارسی/عەرەبییەکان جیا کرانەوە لە یاسای کۆی بەرهەمدار.
- ئیزافە: juxtaposition وەک ڕەوتی زاڵ؛ `=i` وەک کلیتیکێکی ڕاستەقینە بە بەکارهێنانی گۆڕاو و بە دەربڕینی دەنگی کەم؛ زنجیرەی ئیزافە؛ نەهاتنی ئیزافە لە گروپی بڕ و پارتیتیڤ؛ `=e` وەک فۆرمێکی وەرگیراوی ناپڕۆدکتیڤ.
- پێکهاتەی کراوە: زیادکردنی `=a`ی compound marker و نموونەی (66)؛ جیاکردنەوەی لە پاشگری دیاریکراوی `-a/-ka` و کلیتیکی `=a`ی ئەرکی دیکە.
- تێبینیی بەراورد: بۆچوونی Taghipour بۆ کوهدەشتی بە جیاوازی پارێزرا؛ ئەنجامەکانی ئەو شێوەزارە بۆ هارسین گشت نەکران.
- SHAی وانە: 9de471969a54e0af1aa05a9b60165e532dab2c65؛ commit: fd72f0e1122c0913394e23ea526e69c7c7183bf3.
- QA: 5 ڕاهێنان، 4 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin هەن. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی pp.71–89؛ گوێگرتنی نموونەکانی کۆرپەس، پەسەندکردنی قسەکەری هارسینی و ڕاستکردنەوەی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §125 — پشکنینی سەرچاوەییی وانەی ١ی کۆرسی دووەم: وشەسازی لە هارسین
- سەرچاوەی بنەڕەتی: Belelli (2021), Chapter 4, §4.1 Derivation pp.213–218؛ §4.2 Reduplication pp.218–220؛ §4.3 Compounding pp.220–226. بەڵگەی دەقیی ڕاستەوخۆ: turn440907view0، بە تایبەتی L821–L847؛ پەڕەی کتێب و زانیاریی بڵاوکەرەوە: turn841807view0 L1–L3 و L40–L44.
- وشەسازی: زیادکردنی نموونەی پشتڕاستکراو بۆ `-ī`، `-ī(n)`، `-in`، `-a`؛ پاشگرە بچووککەرەوە؛ پاشگرە کەم‌باوەکانی `-gar`، `-čī`، `-(i)ssān`، `-dā(n)`، `-man`، `-sān`، `-wāna/-wānik` و ناوسازەکانی کردار. سنووری بەرهەمداری و وشە وەرگیراوەکان بە جیا دیاریکران.
- پێشگرسازی: `hām-`، `nā-` و `lā-` بە نموونەی سەرچاوەیی؛ `bī-/bā-` بە وەک پێکهاتەی پێشگری پێشەوەی ناو یان لێکدراوی هاوتەریب، نە بە یاسایەکی سادەی بێ‌گومان.
- دووبارەکردنەوە: جیاکردنەوەی دووبارەکردنەوەی ڕاستەوخۆ، وشەی دەنگ‌لێکچوو، پەیوەستکەری `-a-`/`=ö`، دووبارەکردنەوەی گۆڕاو و واتای گشتی/کۆ، و شێوازی دابەشکەر بە `=a`.
- لێکدان: پۆلێنکردنی هاوتەریب و دیاریکەر؛ دیاریکەری پەیوەست و وەسفی؛ ڕیزبەندیی پێکهاتەکان؛ لێکدانی ناو لەگەڵ بنەڕەتی کردار/ناوی کردار. فۆرمی `birāžin` بە واتای «ژنی برا/خوشکی هاوسەر» و `šübirā` بە واتای «براژنی مێرد» جیا کرانەوە بەپێی پەیوەندیی پێکهاتەکان.
- SHAی وانەی کۆتایی: ea80d5836a3fbf152acb26e113305ed292006489؛ commitی کۆتاییی وانە: 9ab950aee48016c05db354f0958b59a81341d4e1.
- QAی پشکنینی پێکهاتە: سەرچاوە و نموونەکان زیاد کراون؛ 4 ڕاهێنان و 3 پرسیاری تاقیکردنەوەی سەرەکی لە دەقی بنەڕەتدا هەن. کلیلەوەڵامەکانی ڕاهێنان هەن. فۆتری کۆتایی دەبێت یەکجار بێت. پێویستییە ماوەکان: وێنەی چاپکراوی pp.213–226، پشکنینی دەنگی نموونەکانی کۆرپەس (ئەوانەی شوێنی دەنگیان هەیە)، پەسەندکردنی قسەکەری هارسینی و پشکنینی زمانەوانی/دەستەواژەی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §126 — پشکنینی سەرچاوەییی وانەی ٢٢: کرداری خاوەندارێتی dāštin/dir- لە هارسین
- سەرچاوە: Belelli (2021), §3.13.1.2 پ.149؛ §3.13.6.1 pp.163–164؛ §3.13.6.2 pp.166–167؛ §3.13.12 pp.189–190. بەڵگەی دەقیی ڕاستەوخۆ: turn926463view0 L8571–L8575 و L9502–L9528؛ turn808769view0 L9830–L9840 و L9886–L9918؛ turn521064view0 L10202–L10256؛ turn292144search26.
- جیاوازیی بنەڕەتەکان: PST `dāšt-` و PRS `dir-` لە خشتەی stem ـە نائاساییەکاندا پشتڕاست کرانەوە. Present Indicative بەبێ `ma-` دەردەچێت؛ خشتەی شەش کەسیی ئەرێنی و نەفی وەک سەرچاوە پارێزرا.
- نەفیی ئێستا: سەرچاوە `na-`ی نەفی لەسەر بنەڕەتی `dir-` دەخات و شێوەی `ner-` دەدات؛ ئەمە نەفیی تایبەتی ئەم کردارەیە، نە یاسای گشتیی کردارەکان.
- چاکسازیی ناونیشان: بەشی پێشووی «Present Conditional» بە «Present Subjunctive» گۆڕدرا؛ سەرچاوە (§3.13.6.2) ئەم فۆرمە بە Present Subjunctive دەناسێنێت و دەڵێت لە ڕووی فۆرمەوە لە Pluperfect جیا ناکرێتەوە. بۆیە بە «مەرجی» ناونانێکی ڕاست نییە. فۆرمە ئەرێنی و نەفییەکانی `dāštüm` و `n(y)āštüm` و هاوشێوەکانیان پارێزراون.
- بەردەوامی: نموونەکانی `dir-ī m-āy` و `dir-im ... ma-ka-m` و نموونەی Fattah لە بەردەوامیی ڕابردوو جیا کرانەوە؛ نموونەی Fattah وەک بەڵگەی ڕاستەوخۆی کۆرپەسی هارسین نیشان نەدرا.
- تێبینی: نموونەی کۆرپەسی (383)–(384) و نموونەی Fattah (385)–(386) بە جیاوازیی سەرچاوە/کۆرپەس پارێزراون. سەرچاوەی کۆرپەس: Belelli (2021), Corpus and sound files, DOI 10.48564/unibafd-53x0k-zxv69؛ تۆمارەکە هەفت دەقی هارسینی و فایلە دەنگییەکان دەگرێتەوە: turn292144search0.
- SHAی وانەی دوای چاکسازی: 29c7c03181aac70cbf8997e274dad327758f71b0؛ commit: 9a8693b26510aa99302bd881bba8e24f81fec8e7.
- QAی بنەڕەتی: 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، وەڵامەکانی ڕاهێنان و کلیلەوەڵامی تاقیکردنەوە، یەک فۆتری Avasin. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی pp.163–167 و 189–190؛ گوێگرتنی نموونەکانی کۆرپەس، بە تایبەتی [1:20]، [2:44]، [6:179]، [2:61]؛ پەسەندکردنی قسەکەری هارسینی و ڕاستکردنەوەی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §127 — پشکنینی سەرچاوەییی وانەی ٢٣: ئێستای ئاماژەیی، لەنگەری و فەرمان
- سەرچاوە: Belelli (2021), §§3.13.3–3.13.6.3، pp.157–169؛ modal prefixes pp.157–159، Present Indicative pp.162–165، Present Subjunctive pp.165–167، Imperative/Prohibitive pp.167–169. بەڵگە: turn229099view0 L8971–L9016، L9059–L9097، L9251–L9345، L9419–L9507؛ turn221068search26 و turn221068search29.
- زاراوە: Present Subjunctive بە «ئێستای لەنگەری» ناونرا؛ «ئێستای مەرجی» لە وانەدا لابرا بۆ جیاکردنەوەی لە Past Conditional.
- چاکسازیی گرنگ: یاسای کلیتیکی `=a`ی Indicative زیاد کرا؛ دوای توخمی پێش کردار دێت، لە دوای /a, ā/ لادەبرێت، دوای دەنگدارەکانی دیکە هەڵبژاردەییە و لە نەفیی `ni-ma-`دا لادەبرێت. لە کردارە ئاڵۆزەکاندا `=a` بە توخمی ناوی دەچسپێت.
- پێشگرەکان: `ma-` (و `m-` پێش دەنگدار) بۆ ئێستای ئاماژەیی؛ `bi-` (و `b-` پێش دەنگدار/نیوەدەنگدار) بۆ لەنگەری و فەرمان؛ `na-` بۆ نەفیی لەنگەری و فەرمان. `dāštin` لە ئێستای ئاماژەیی `ma-` و لەنگەری/فەرمان `bi-` وەرناگرێت؛ نەفیی ئێستای ئاماژەییی ئەم کردارە `ner-` ـە.
- خشتەکان: خشتەی لەنگەری چوار کردار و شەش کەس لەگەڵ سەرچاوە بەراورد کرا؛ خشتەی فەرمان/نەفی تەنیا 2SG و 2PL هەیە. جیاوازیی 2PL Imperative/Prohibitive لە 3PL Subjunctive بە پێی کۆنتێکست ڕوون کرا.
- سنووری بەڵگە: سەرچاوە لە Harsini هیچ نموونەیەکی `ma-`ی فەرمانی نەفی تۆمار ناکات، بەڵام نەبوونی لە بەڵگەی بەردەستدا بەڵگەی نەبوونی تەواوی نییە. `EU?` لە نموونەی فەرمان+لکێنراو بە نادڵنیایی پارێزرا.
- SHAی وانەی دوای چاکسازی: 3dbc3fb3366d5161586d52229390a8e0125f0d69؛ commitی کۆتاییی چاکسازیی زاراوە: 22f23590c7f8fa3dad343315972e9d284e183ec6.
- QA: 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، کلیلەوەڵام، یەک فۆتری Avasin. ماوەکان: پشکنینی وێنەی چاپکراوی pp.157–169؛ گوێگرتنی نموونەکانی [1:116]، [1:19]، [2:3]، [7:39]، [1:66]، [2:16]؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §128 — پشکنینی سەرچاوەییی وانەی ٢٤: سیستەمی کردار و بنەڕەتەکانی ئێستا/ڕابردوو
- سەرچاوەی بنەڕەتی: Belelli (2021), §3.13 pp.144–145؛ §3.13.1 و §3.13.1.1 pp.145–149؛ §3.13.1.2 pp.149–150. بەڵگەی دەقیی ڕاستەوخۆ: turn417923view0 L8275–L8314 (دابەشکردنی ئەرک و سنووری بازسازی)، L8316–L8393 (کۆتاییی /ī, y/)، L8394–L8441 (کۆتاییی -yā-)، L8442–L8487 (کۆتاییی /d,t/ و *bāft-)، L8488–L8544 (-is(t)/-s(t) و کردارە کەم‌بەڵگەکان)، L8546–L8646 (بنەڕەتە ناپێشبینی‌کراوەکان).
- چوارچێوەی سیستەم: PRS stem بۆ Present Indicative, Present Subjunctive, Imperative/Prohibitive؛ PST stem بۆ Preterite, Imperfect, Past Subjunctive، Perfect/Pluperfect و Infinitive/Past Participle. لە توێژینەوەکەدا PST وەک quotation form هەڵبژێردراوە، بەڵام فەرهەنگەکان زۆرجار Infinitive بەکار دەهێنن.
- چاکسازیی هاوتایییە پێشبینی‌کراوەکان: PST کۆتایی بە /ī,y/، بە -yā-، بە /d,t/، و بە -is(t)/-s(t) بە شێوەی سەرچاوە جیا کرانەوە. *bāft- → bāf- زیاد کرا، وەک فۆرمی کەم‌بەڵگە/ئەستێرەدار؛ تێبینی سەرچاوە دەڵێت لە [4:87]دا گۆڕانی پێشبینی‌کراوی سەرەتای /b/ ڕوون نییە.
- چاکسازیی نیشانەکان: PST `dözī-` لە سەرچاوەدا فۆرمی تۆمارکراوە و PRS `*döz-` بازسازی‌کراوە؛ ئەستێرەی PST لابرا. فۆرمی `möwzī` بەڵگەی ئێستای تۆمارکراوە. فۆرمی `xās(t)-` بە تەنیا جارێک بە واتای «ویستن» تۆمار کراوە؛ فۆرمی زۆربەی نموونەکانی «ویستن» `eyt-/e-` ـە و PST ـی ئەو فۆرمە نادڵنیارە. `xwāst-` لە سەرچاوەدا واتای «داواکردن/خواستگاری»یە و جیا پارێزرا.
- گۆڕانی مۆرفۆفۆنۆلۆژی: لاوازبوونی سەرەتای /b,d/، گۆڕانی /v/ بۆ /w/ و سڕینەوەی /h/ دوای پێشگرە مۆداڵ و نەفییەکان، وەک ڕووداوەکانی سەرچاوە و نەک یاسای بێ‌استثنا بۆ هەموو لەکی ڕوون کرانەوە.
- بنەڕەتە ناپێشبینی‌کراوەکان: خشتەی بێلێلی بۆ `bī-/bu-`, `dī-/*bīn-`, `dā-/de-`, `dāšt-/dir-`, `(h)īšt-/īl-`, `īž-/dažī-`, `xās(t)/eyt-/e-`, `xwāst-/wāz-`, `vit-/uš-`, `(h)āt-/ā(y)-`, `čī-/č-`, `man-/mān-/mīn-`, `san-/sīn-`, `āwird-/ār-/ar-`, `āyšt-/āž-`, `kird-/ka-`, `xword-/xwa-`, `forut-/*firuš-`, `šinaft-/šinöw-`, `gwozašt-/gwizar-`, `kat-/kat-`, `žan-/žan-` بەراورد کرا؛ ئەستێرە و نادڵنیاییەکان پارێزراون.
- ڕێکخستنی دەق: دووبارەبوونی چوارچێوەی شیکردنەوەی نموونە لابرا؛ زاراوەی Present Subjunctive بە «ئێستای لەنگەری» یەکدەست کرا.
- SHAی وانەی دوای چاکسازی: 4a3c7085950eb7af0257e2a67a40a3a165d0f1ac؛ commitی چاکسازیی سەرچاوە: 49c7b9296457fab9762104c1d78b3c98c4d68ae5؛ commitی لابردنی دووبارەبوونەوە: 3eb341df9155abfea0acee3f7414714f3efa58bb.
- QAی پێکهاتە: 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. پێویستییە ماوەکان: پشکنینی وێنەی چاپکراوی pp.145–150 (PDF pp.166–171) بۆ خشتە و شوێنی ستێرەکان؛ گوێگرتنی نموونەکانی [1:1]، [1:50]، [1:88]، [1:93]، [1:102]، [1:108]، [2:32]، [2:73]، [2:93]، [4:87]، [5:51]، [6:87]، [7:38]، [7:81]، [7:101]؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §129 — پشکنینی سەرچاوەییی وانەی ٢٥: ڕستەی نەکراو لە هارسین
- سەرچاوە: Belelli (2021), §3.13.1.4 «Passives»، لاپەڕە چاپکراوەکانی ١٥١–١٥٢ (PDF pp.172–173). بەڵگەی دەقیی ڕاستەوخۆ: turn440309search24 و turn440309search25؛ نیشانەی بەشی کتێب: turn440309search27.
- یاسای بنەڕەتی: passive present stemی کردارە سادەی گواستراو لە active present stem بە مۆرفیمی `-ir-` دروست دەبێت؛ passive past stem بە `-yā-` کۆتایی دێت؛ کردارە نەکراوەکان بە شێوەی ئاسایی کۆنجوگاسیۆن دەبن.
- سنووری شێوەزار: `-ir-` بۆ گروپی Laki-Kermānšāhi و چەند شێوەزاری Southern Kurdish تۆمار کراوە؛ زۆربەی شێوەزارەکانی دیکە `-ya-` بەکاردەهێنن. وانەکە بە هارسین سنووردار کراوە و یاساکەی بە هەموو لەکی گشت نەکراوە.
- نموونەی سەرەکی: active `biřī- / *biř-` و passive `biřyā- / *biřir-`; `möwřī` [1:102] ‘to cut’ و `böwřire` [1:90] ‘to be cut’. دوو بنەڕەتی ئێستا بە ئەستێرە نیشان دراون و بازسازی‌کراون؛ فۆرمە دەنگییە ناوەندییەکانی `*w(i)ř-` و `*w(i)řir-`یش بازسازی‌کراون.
- نموونەی لاوەکی: `nyā-/n-` و `*niryā-/nir-`; `mane` [1:93] ‘to put, place’ و `manire` [4:30] ‘to be put, appear’. `*niryā-` تەنیا گریمانەی Fattah ـە کە Belelli دەڵێت لەوانەیە لەگەڵ نموونەکە بگونجێت، بەڵام بەڵگەی زیادە پشتڕاستی ناکاتەوە؛ یاسای گشتیی `-iryā-` نییە.
- کردارە ئاڵۆزەکان: passiveیان بە شێوەی مۆرفۆلۆژی دروست نابێت؛ لە ڕێگەی هەڵبژاردنی کرداری سووک/یاریدەدەری گونجاوەوە بە شێوەی وشەیی دروست دەبێت (§3.13.2.1). وانەکە بە ئەنقەست نموونەی بێ‌سەرچاوەی نوێی زیاد نەکردووە.
- چاکسازیی دەقی: دووبارەبوونی ڕوونکردنەوەی `-ir-/-yā-` لە بەشی ٢ لابرا؛ سنووری بەڵگە و نەبوونی پارادایمی تەواو بە ڕوونی زیاد کرا.
- SHAی وانەی دوای چاکسازی: 78b0ea87fce4067bbdd0b472224807da53fe93c2؛ commitی چاکسازی: 966e01193428d4aac281b37fdf7b1f0873dccee5.
- QAی پێکهاتە: 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. ماوەکان: پشکنینی وێنەی چاپکراوی pp.151–152 (PDF pp.172–173)؛ گوێگرتن و بەراوردی نموونەکانی [1:90]، [1:93]، [1:102]، [4:30]؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §130 — پشکنینی سەرچاوەییی وانەی ٢٦: فۆرمە خۆگەڕ و یەکترییەکان
- سەرچاوە: Belelli (2021), §3.3.3، لاپەڕە چاپکراوەکانی ١٠٠–١٠٣؛ Table 9. بەڵگەی دەقیی ڕاستەوخۆ و داتای لاپەڕەکان: turn768808search0؛ زانیاریی چاپ و نووسەر: turn768808search1 و turn768808search2.
- نیشانەی خۆگەڕ `wiž` ـە؛ بۆ کەس/ژمارە بە جێناوی بەستراو دیاری دەکرێت: `wiž=im`, `wiž=it`, `wiž(=ī)`, `wiž=mān`, `wiž=tān`, `wiž=yān`. لکێنراوی 3SG دەتوانێت نەبێت.
- ئەرکەکان: بەرکاری ڕاستەوخۆی خۆگەڕ، تەواوکەری ئامراز، خاوەندار، و بەکارهێنانی جەختکردنەوەیی/بابەتی گفتوگۆ. یاسای بنەڕەتی coreference بە بکەرەوە هەیە، بەڵام counter-example ـەکانی (124)–(127) دەبێت بپارێزرێن.
- نموونەکانی کۆرپەس: (121) [2:82]، (122) [2:104]، (123) [7:55]، (124) [4:122]، (126) [6:141]؛ نموونەی (125) و (127) لە Fattah (2000:292,617) ـەن و نەک بەڵگەی ڕاستەوخۆی کۆرپەسی بێلێلی.
- لە دوو نموونەی تۆمارکراودا wiž بە `=a` بە سەرەوەی ناوەوە پەیوەستە، نەک بە ezafeی `=i`; قبوڵبوونی `=i` پێویستی بە داتای زیاتر هەیە.
- یەکتری: `yaktir(ik)ī` لەلایەن Fattah (2000:292) ڕاپۆرت کراوە، بەڵام لە کۆرپەسی هارسین نییە؛ تەنیا یەک `yaktirī` [7:54] بە واتای «یەکێکی تر» هاتووە. بە پێچەوانەوە `yak` بە واتای ‘one another’ لە نموونەی (128) [laki_conv_1, 14:57–15:01] و (129) [6:75] بەڵگەی ڕاستەوخۆی هەیە.
- چاکسازیی دەقی: دووبارەبوونی خاڵی یەکەمی کورتەی وانە لابرا؛ سەرچاوەی فۆرمی `vij` بە Fattah (2000:291) ڕوون کراوە. جیاوازیی خۆگەڕ/یەکتری و سنووری Harsini بپارێزرێن.
- SHAی وانەی دوای چاکسازی: a7cc17d9fe8a32b77ec4f91a1880ffee3f237a6c؛ commitی ڕێکخستنی دەق: 7ac9b047d88e544a565dd75d46a8d15ea31b5fae.
- QAی پێکهاتە: 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. ماوەکان: پشکنینی وێنەی چاپکراوی pp.100–103 و Table 9؛ گوێگرتن بە نموونەکانی [2:82]، [2:104]، [7:55]، [4:122]، [6:141]، [laki_conv_1, 14:57–15:01]، [6:75]؛ پشکنینی دابەشکردنی `=a` و `=i`؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §131 — پشکنینی سەرچاوەییی وانەی ٢٧: پارتیکڵی پەیوەندی و پارتیکڵی ئاماژە
- سەرچاوەی بنەڕەتی: Belelli (2021), §§3.1.6.1–3.1.6.2، لاپەڕە چاپکراوەکانی ٨٦–٨٨؛ §3.4–§3.4.1، لاپەڕەکانی ١٠٣–١٠٥؛ §3.14.2.2، لاپەڕەکانی ١٩٩–٢٠١. بەڵگەی دەقیی ڕاستەوخۆ: turn123524search24 (relative =ī، نموونەی 67–68)، turn123524search25 و turn123524search27 (=a، نموونەی 69–74 و دۆخی لابردن)، turn123524search28 (demonstrative adjectives، نموونەی 130–135)، turn123524search0 (نموونەی 423–428 و بە تایبەتی 426).
- `=ī` نیشانەی هەڵبژاردەیی سەری restrictive relative clause ـە؛ شێوەی `=y` پێش /a, ā/ و لە دوای /ī/ ناڕوودەدات. زۆرجار لادەدرێت، بە تایبەتی کاتێک سەرەکە بە demonstrative adjective دیاری کراوە. لە ڕووی شێوەوە لە indefinite `-ī` و bound 3SG `=ī` جیا ناکرێتەوە؛ نموونەی 68 `INDF1/REL?` نادڵنیاریی سەرچاوەیە.
- `=a` پارتیکڵی ئاماژەی بێ‌تۆنە؛ دوای کۆتا توخمەکەی NP دێت و ئەگەر bound pronoun یان additive clitic هەبێت، دوای ئەوانە دێت. هاوشێوەی 3SG copula، IND و DRCT ـە و پێویستی بە شیکردنەوەی کۆنتێکست هەیە. لە کۆتایی /a/دا coalescence ڕوودەدات؛ ڕەنگە لەگەڵ دەنگدارەکانی دیکەش بێت، بەڵام سەرچاوە بەڵگەی بەس نادات.
- دژبەڵگەکانی =a: proximal forms پێش nominal vowel-final (`ī pirīzī`, `e lebās taɫāʔī`, `ī eždehā`)، coordinated phrases with `=ö` (73–74)، و omission when demonstratives contrast. هۆکارەکان لە داتای بەردەستدا نادڵنیارن.
- Restrictive relative clauses بە `gi` و یەکێک لە variant ـەکانی complementizer دەست پێدەکەن و بە antecedent ـەوە پەیوەستن. نموونەی (426) [4:81] دۆخی دەگمەنە: `žin=ī` لە شوێنی `=a`ی ئاماژە هاتووە؛ `=a`ی `ma-řas-ī=a` بە DRCT گڵۆس کراوە، نە DEM. پێویستی بە audio/page-image review هەیە.
- چاکسازیی دەقی: جیاوازیی `=ī` لە `-ī` و `=ī`ی جێناوی پەیوەست؛ جیاوازیی `=a`ی DEM لە homophones؛ شوێنی `=a` دوای bound/additive clitics؛ دۆخە نادڵنیارەکانی (72)–(74) و (426) بە وردی پارێزراون.
- SHAی وانەی پشکنراو: 9a818837073903ae8f27f735eb36e45320690b59؛ لەو turn ـەدا گۆڕانکاریی ناوەڕۆکی وانە پێویست نەبوو؛ پشکنینی سەرچاوە و QA لەسەر دەقی بەردەست ئەنجام درا.
- QAی پێکهاتە: 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. ماوەکان: پشکنینی وێنەی چاپکراوی pp.86–88، 103–105، 199–201؛ گوێگرتن و بەراوردی نموونەکانی [4:126]، [1:15]، [3:82]، [5:18]، [5:36]، [2:66]، [1:74]، [2:84]، [3:78]، [6:19]، [3:17]، [1:55]، [2:88]، [7:14]، [4:81]، [laki_conv_1, 10:22–10:26]، [2:44]؛ بە تایبەتی پشکنینی audioی (426) و دابەشکردنی `=a`ی DRCT/DEM؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §132 — پشکنینی سەرچاوەییی وانەی ٢٨: کرداری bīn «بوون، بوونە»
- سەرچاوەی بنەڕەتی: Belelli (2021), §3.13.11.2، لاپەڕە چاپکراوەکانی ١٨١–١٨٧؛ بۆ جیاوازیی کۆپولای پەیوەست §3.13.11.1، لاپەڕەکانی ١٧٩–١٨١. سەرچاوەی تەواو/دەقی گەڕان: turn594335search5؛ زانیاریی کتێب و کۆرپەس: turn594335search0 و turn594335search3.
- بنەکان: PST `bī-`, PRS `bu-`; لە دوای پێشگرە مۆدالی/نەرێنییەکان /b/ لاواز دەبێت. PST `wī-` لە سەرچاوەدا ڕوون کراوەتەوە؛ PRS `*wu-` بازسازی‌کراوە و نابێت وەک فۆرمی بیستراو پیشان بدرێت.
- PRS Indicative: `mow-`/`nimow-`؛ لە Harsin بۆ «بوونە» و هەروەها داهاتوو. کۆپولای پەیوەستی ئێستا بە شێوەی ئاسایی «بوون»ی ئێستا دەردەبڕێت.
- PRS Subjunctive: `bu(i)m`, `buy(t)`, `bu(t)`, `buymin`, `buytin`, `bu(i)n`; negative `nowim`, `nowī(t)/noü(t)`, `now(t)`, `nowīmin/noümin`, `nowītin/noütin`, `nowin`. بۆ هەردوو «بوون/بوونە» بەکاردێت.
- Imperative/prohibitive `bu/now`, `buin/nowin` تەنیا پێشبینیی سەرچاوەن؛ نووسەر دەڵێت بەڵگەی بەردەست بۆ پشتڕاستکردنەوەیان بەس نییە.
- Preterite: PST `bī-`؛ فۆرمەکان واتای «بوون/بوونە» دەدەن و لە copula clauses ـی ڕابردوودا بەکاردێن. نموونەی (367) `ča bī-ø?` [2:99]. نموونەی `xāla ... nöwī?` لە بەشی 3.13.11.2 بە ژمارەی (375) هاتووە؛ ژمارەی پێشووی draft (368) چاک کرا.
- Perfect و Pluperfectی bīn لە خشتەی سەرچاوەدا هەن؛ ئەمانە لە Preterite جیاوازن. Imperfect و Past Subjunctive لە کۆرپەسی هارسین نەسەلمێنراون و خشتەکانیان بازسازی/پێشبینیی سەرچاوەن.
- `=ā` لەو tense/mood ـانەدا دەتوانێت جەخت لە گۆڕانی دۆخ بکات کە «بوون/بوونە» بە شێوەی مۆرفۆلۆژی جیا نەکراونەتەوە؛ بە نموونە Present Subjunctive و Preterite. نموونەکان (376) [4:140] و (377) [laki_conv_1, 44:01–44:04]. بەکارهێنانەکە بە گشتی بۆ هەموو PRS forms ناگوازرێتەوە.
- چاکسازیی دەقی: *wu- بە ڕوونی وەک بازسازی نیشان درا؛ imperative/prohibitive بە پێشبینیی ناپشتڕاستکراو نیشان درا؛ ژمارەی نموونەی nöwī لە (368) بۆ (375) چاک کرا؛ سنووری =ā وردتر کرا؛ سەرچاوەی وانە لەسەر §3.13.11.2 و لاپەڕەکانی 181–187 ڕێکخرایەوە.
- SHAی وانەی دوای چاکسازی: 580c2f625407fe9891d2fae2a883cdc9704b4250؛ کۆمیتی چاکسازی: fd3de1c9e3f8e3ce02aac9a41b9438477b926de8.
- QA: 5 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. ماوەکان: پشکنینی وێنەی چاپکراوی pp.181–187 و خشتەکانی PRS/PST/Perfect/Pluperfect؛ گوێگرتن و بەراوردی نموونەکانی [1:108], [1:115], [1:109], [7:16], [6:170], [3:49], [2:99], [6:47], [4:140], [laki_conv_1, 44:01–44:04]؛ بە تایبەتی فۆرمەکانی Imperative و شێوەی /wī/ و /ü/؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §133 — پشکنینی سەرچاوەییی وانەی ٢٩: پێشگرە مۆدالییەکان و نیشانەکانی نەرێنی
- سەرچاوەی بنەڕەتی: Belelli (2021), §3.13.3 «Modal prefixes» لاپەڕە چاپکراوەکانی ١٥٧–١٥٩؛ §3.13.4 «Negative prefixes» لاپەڕەی ١٥٩؛ بۆ فەرمانی نەرێنی §3.13.6.3 لاپەڕەکانی ١٦٧–١٦٩. بەڵگەی دەقیی ڕاستەوخۆ: turn606757view0 L671–L680 (پێشگرەکان، =a و ni-/na-)، L698–L706 (نەرێنیی لەنگەری و خشتەی فەرمانی نەرێنی)، L708 (نموونەی 341 و EU?).
- پێشگرە مۆدالییەکان: `ma-` (پێش دەنگدار `m-`) بۆ Present Indicative و Imperfect؛ لەگەڵ PRS stem ئێستای ئاماژەیی، لەگەڵ PST stem نەریتی بەردەوام. `bi-` (پێش دەنگدار و نیوەدەنگدار `b-`) بۆ Subjunctive و Imperative؛ لە کردارە ئاڵۆزەکاندا زۆرجار/بە شێوەی هەڵبژاردەیی لادەدرێت و لەگەڵ `dāštin` «هەبوون» ناگونجێت.
- `=a`ی IND: لە دۆخی ئەرێنیدا دوای توخمی پێش کردارە هەڵگری `ma-` دێت؛ لە دوای /a, ā/ لادەدرێت و دوای هەندێک دەنگداری دیکە هەڵبژاردەییە. لەگەڵ نەرێنیی `ni-ma-`دا نایەت. جیاوازیی نموونەی (314) `=a`ی DRCT لە `=IND` پارێزراوە.
- نەرێنی: `ni-` لەگەڵ `ma-` بۆ Present Indicative و Imperfect؛ `na-` (پێش دەنگدار و نیوەدەنگدار `n-`) بۆ کات و مەیلەکانی دیکە و جێی `bi-` دەگرێتەوە. لە نموونەکانی سەرچاوەدا `na-` دەتوانێت لەگەڵ گۆڕانی دەنگی بنەی کردار بێت؛ ئەمە تەنیا ڕێنووس نییە.
- فەرمانی نەرێنی: سەرچاوە خشتەی 2SG/2PL بۆ `nīšt-`: `nanīš`, `nanīšin/nanīšan`; `kird-`: `naka`, `nakan`; `dā-`: `ne`, `n(e)an`; `(h)āt-`: `nā`, `nān` دەدات (§3.13.6.3، p.168). زیادکردنی ئەم خشتەیە لە وانەدا چاکسازییەکی ناوەڕۆکییە؛ جیاوازیی 2PL Imperative/Prohibitive لە 3PL Subjunctive هێشتا پێویستی بە کۆنتێکست هەیە.
- نموونەی (341) `na-kwiš-a=m!` [2:16] بە `EU?` لە سەرچاوەدا نیشان دراوە؛ `-a` نابێت بە پاشگری دڵنیای فەرمان یان کەسی دووەم دابنرێت. سەرچاوە دەڵێت لە ماددەی بەردەستدا `ma-`ی نەرێنی بۆ Prohibitive نەدۆزراوەتەوە، بەڵام ئەمە بەڵگەی نەبوونی تەواوی نییە.
- چاکسازیی وانە: خشتەی تەواوی فەرمانی نەرێنی بۆ 2SG/2PL لە §3.13.6.3 زیاد کرا؛ سنووری خشتەکە لە پارادایمی گشتیی هەموو کات و مەیلەکان جیا کراوەتەوە. SHAی blobی وانەی نوێ: 8ccf8ca86d3ed789d9fec0f192ee199c6a951b04؛ کۆمیتی نوێکردنەوەی وانە: 586535a8ff5f0df13359bee9d0247ab9249030af.
- QA: ڕاهێنانەکان، تاقیکردنەوە و کلیلەوەڵامەکانی پێشوو پارێزراون؛ پشکنینی پێکهاتەی دوای نوێکردنەوە و پاشکۆی §133 لە فێچکردنەوەدا دەکرێت. ماوەکان: وێنەی لاپەڕە چاپکراوەکانی pp.157–159 و 167–169؛ گوێگرتن بە نموونەکانی (311)–(318)، (332)، (341)؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §134 — پشکنینی سەرچاوەییی وانەی ٣٠: بەکارهێنانی هاوەڵناو وەک هاوەڵکاریی کات
- سەرچاوەی بنەڕەتی: Belelli (2021), §3.9 «Adverbs» لاپەڕەی چاپکراوی ١٢٦؛ §3.9.1 «Manner» لاپەڕەی ١٢٦–١٢٧؛ §3.9.2 «Time» لاپەڕەی ١٢٧. بەڵگەی دەقیی ڕاستەوخۆ: turn875312view0 L7080–L7106 (پۆلی کراوەی هاوەڵکاری و adjective-adverbs)، L7107–L7128 (هاوەڵکاریی چۆنیەتی و `zü`)، L7130–L7155 (هاوەڵکاریی کات، `zü` و `dīr`). هەروەها turn322893search24 و turn322893search25.
- سەرچاوە دەڵێت پۆلی هاوەڵکاری لە هارسین بە فراوانی دیاری کراوە و هاوەڵناو و ناوی بە ئەرکی هاوەڵکاری دەگرێتەوە. هاوەڵناوەکان کاتێک دەتوانن وەک هاوەڵکار بەکاربهێنرێن کە ئەو تایبەتمەندییەی دەریدەبڕن بتوانرێت بە کردار/پرۆسەشەوە ببەسترێتەوە. adjective-adverbs زۆرجار واتای هاوەڵکاریی چۆنیەتی دەدەن؛ ئەم وانەیە بە ئەنقەست تەنیا ئەرکی کاتی دەگرێتەوە.
- بەڵگەی ڕاستەوخۆی ئەرکی کاتی: `zü` «زوو» [1:63] و `dīr` «درەنگ» [2:106] لە §3.9.2. `zü` لە §3.9.1 هەروەها بە واتای «بە خێرایی» [2:36] وەک هاوەڵکاریی چۆنیەتی تۆمار کراوە؛ ئەم دوو واتا/ئەرکە نابێت تێکەڵ بکرێن.
- بەڵگەی بەراوردی: `xās` «باش، بە باشی» لە §3.9.1 و نموونەی (83) `xās řaxs=a ma-k-e` ‘she dances properly’ [1:58] لە §3.2، p.91. ئەمە نموونەی چۆنیەتییە و تەنیا بۆ ڕوونکردنەوەی جیاوازیی ئەرکەکانە؛ لە وانەی ٣٠دا وەک نموونەی کاتی بەکارنەهاتووە.
- سنووری بەڵگە: بۆ [1:63]، [2:106] و [2:36] لە پەرەگرافی ڕێزمانیی سەرچاوەدا تەنیا فۆرم، واتا و corpus locator هاتووە؛ ڕستەی تەواو و glossی مۆرفۆلۆژی نەنووسراون. بۆیە هیچ ڕستە، دابەشکردن یان glossی نوێ دروست نەکراوە. سەرچاوەی چاپکراو هەڵبژاردەی ڕێنووسی/دەنگی خۆی بە provisional دەزانێت؛ فۆرمەکان دەبێت وەک تۆماری سەرچاوە بپارێزرێن.
- چاکسازیی وانە: ڕوونکردنەوەی جیاوازیی جۆری وشە و ئەرکی ڕێزمانی زیاد کرا؛ ئاماژە بە جیاوازیی adjective-adverbsی چۆنیەتی لە ئەرکی کاتی ڕێکخرا. SHAی blobی نوێی وانە: 8db6eabf618b797c890713751bd1f9b2f1c4522b؛ کۆمیتی نوێکردنەوەی وانە: 0c2c5850c20e5b8c0b05d6bad9b8c05e526207c7.
- QAی پێکهاتە: ڕەشنووسەکە 4 ڕاهێنان، 5 پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin هەیە. ماوەکان: پشکنینی وێنەی لاپەڕەی چاپکراوی ١٢٧ (هەوڵی وێنەی PDF لەم پشکنینەدا نەکرا/نەگەیشت؛ دەقی گەڕاوە بەکار هاتووە)؛ گەڕاندنەوەی دەقی تەواوی [1:63]، [2:106]، [2:36] لە کۆرپەس و گوێگرتن لە WAV؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §135 — پشکنینی پێکهاتەییی وانەکانی ٣١–٤٠ و چاکسازیی ژمارەکردنی وانەی ٣٤
- دەقی هەر دە وانەی ٣١–٤٠ دووبارە فێچ کرا و پشکنینی پێکهاتەیی کرا. هەموویان یەک بەشی ڕاهێنان، یەک بەشی تاقیکردنەوە، کلیلەوەڵام، سەرچاوە و تەنیا یەک فۆتری کۆتایییان هەبوو؛ هەر وانەیەک ٥ پرسیاری تاقیکردنەوەی نیشان‌کراوی هەبوو.
- SHAی blobی وانەکان: 31 `7dd05c3d9fbbbd8a3958ecc05f29a4028e189661`; 32 `37aff3f23fd48b804a0d18a710d375f083968862`; 33 `c9164c3364dfe33d95eb7f2b6829a6d3bf1c5161`; 34 `3d7b8feb96e67f1df8fe03be94fd41dd19a7f3be`; 35 `b16f101ba99d8b8ce532e483b16355cfdede3b73`; 36 `05848ad8202fdb86f4ebc8e2aefaae3fcc14b4ba`; 37 `ae8d3f45f79b8dcdccbcf61ae94db45a5bb18e8d`; 38 `8ce6675af5cccf1b4e7184951498aa83c2b9450a`; 39 `76e328632f612df4a2cade83b333d3cd8a3f8d9e`; 40 `473ecf8efd2457ff51d4bed126c1dfed4780628d`.
- وانەی ٣٤: ژمارەی دوو بەشی سەرەکی دووبارەبوو؛ بەشەکانی دواییدا ڕیزکرانەوە بۆ ١–٩. SHAی نوێ `3d7b8feb96e67f1df8fe03be94fd41dd19a7f3be`؛ کۆمیتی چاکسازی `73a0e721627d4afc8a349b5e4b793d8b6ad1043c`.
- سنوور: ئەمە پشکنینی پێکهاتە، ژمارەکردن، سەرچاوەبوون و ئامادەبوونی کلیلەوەڵامە؛ بەڵگەی دروستیی زمانەوانی یان پەسەندکردنی قسەکەری هارسین نییە. پشکنینی وێنەی لاپەڕە چاپکراوەکان، گوێگرتن لە WAV، پەسەندکردنی قسەکەر و پشکنینی سۆرانی ماوە.
- کەلێنەکان: خشتەی ٢٤ بابەت هێشتا پێشنیارییە؛ ناکۆکیی ژمارەکردنی مێژوویی وانەکانی ٣٥–٤٠ چارەسەر نەکراوە؛ وانەی بەراوردی شێوەزارەکانی لەکی نییە؛ پێشەکیی یەکگرتووی مۆرفیم/بنە/پاشگر/کلیتیک، سیستەمی تەواوی کۆ و ناسراویی، و یەکەی ڕێکخستنی ڕستە و زانیارییەکان هێشتا کەلێنن. کاندیدی کۆکردنەوە/دووبارەکردنەوە و جۆرەکانی ڕستەی لکێنراو هەن، بەڵام بێ ژمارە و پەسەندنەکراون.
- هیچ گۆڕانکارییەک لە `lessons/catalog.html`، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەکرا.


## §136 — پشکنینی سەرچاوەییی وانەی ٣١: ناوەندە نادیار و نەرێنییەکان
- سەرچاوە: Belelli (2021), §3.6، لاپەڕەی چاپکراوی ١١٦، نموونەکانی (196)–(200). بەڵگەی دەقیی پشکنراو: turn244373search1 و turn244373search2.
- چاکسازییە گرنگەکان: فۆرمی نموونەی (198) لە سەرچاوەدا `hüčka` ـە، نەک `hīčka`؛ هەموو شوێنەکانی ڕەشنووس چاک کران. سەرچاوە دەڵێت *hüč* وەک هاوەڵناوی نادیار بە شێوەی ئاسایی پێویستی بە پاشگری نادیاری لەسەر ناوی دیاریکراو هەیە؛ ئەم خاڵە زیاد کرا و `-y`ی `xwidā-y` بە ڕوونی لە *hüč* جیا کرایەوە.
- پشکنینی نموونەکان: (196) `hüč n-uš-ø` ‘Shut up’ [4:139]؛ (197) `a si gila dit hüč xwidā-y n-er-in` ‘those three girls are wretched’ [7:2]؛ (198) `hüčka ni-mö-ün-īt=ī` ‘Nobody sees it’ [4:129]؛ (199) `hüč_kas nīya šü bi-k-e=a bin=ī` ‘there is no one that could marry him’ [1:18]؛ (200) `hīč_ahad-ī nīya` ‘there is nobody’ [3:14].
- `=a` لە نموونەی (199) بە `DRCT` گڵۆس کراوە؛ بەپێی خشتەی کورتکراوەکان DRCT واتە directional particle. بۆیە شیکردنەوەی وەک نیشانەی ئاراستە لەو نموونەیەدا دروستە. turn592498search28 glossaryی DRCT پشتڕاست دەکاتەوە.
- سنووری بەڵگە: سەرچاوە لە (198)دا فۆرمی `hüčka` وەک یەکەیەکی جێناویی دەدات؛ دابەشکردنی ناوخۆیی `hüč-ka` لەم بەڵگەیەوە پشتڕاست ناکرێتەوە. `hīč_ahad-ī` بە پێی سەرچاوە تەنیا لەگەڵ `hüč/hīč` بەکارهاتووە؛ بەکارهێنانی سەربەخۆی `ahad(ī)` بەڵگەی هارسینی نییە.
- SHAی blobی وانەی نوێ: `8bb06ea260c3d3cd2b8e5fd6ff2d8f2e68fd787a`؛ کۆمیتی چاکسازی: `210c0bfe168a092fd73b683a14f15f7c083dbe9b`. پێکهاتەی وانە: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام، سەرچاوە و یەک فۆتری Avasin.
- ماوەکان: گوێگرتن بە WAVی نموونەکانی [4:139], [7:2], [4:129], [1:18], [3:14]؛ پشکنینی وێنەی لاپەڕەی چاپکراوی ١١٦؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە و هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §137 — پشکنینی سەرچاوەییی وانەی ٣٢: نیشانەی ئاراستە و پارچەکرداری کردار
- سەرچاوەی بنەڕەتی: Belelli (2021), §3.11.1، لاپەڕەی چاپکراوی ١٣٣–١٣٤، بە تایبەتی نموونەی `baʕd=ar māŋ-hā` و (238)؛ §3.13.2.2، لاپەڕەکانی ١٥٥–١٥٧، نموونەکانی (301)–(310). بەڵگەی دەقیی پشکنراو: turn480208search13 و turn424172search0.
- هەڵەی بنەڕەتیی ڕەشنووس چاک کرا: `=ar` لە `baʕd=ar māŋ-hā` نیشانەی هاوەڵپێوەندی نییە؛ گۆڕاوی نیشانەی ئاراستەی `=a` ـە، و `=r` لە دوای دەنگدارەکان دێت. لە نموونەی (238)دا `=ar`/`=r` لەگەڵ کردارەکانی `dā-/de-` واتای «لێدان/کوتان» زیاد دەکات و بە `PART` گڵۆس کراوە. بۆیە پێویستە لە فێرکارییەکەدا بە دوو ئەرکی جیاواز پێشکەش بکرێن، نەک نیشانەی هاوەڵپێوەندی بەرامبەر پارچەکردار.
- پشکنینی نموونەکان: (301) `ī=a sar mil žin-a ma-pař(-e)=ör` [5:46]، واتای «ئەمە بەرەو سەر ملی ژنەکە باز دەدات»؛ (302) `řün-a ma-gir-e=ör=ī` [5:28]، `=ī` بەستراوی کەسی سێیەمی تاکە؛ (303) `min=īš bowe āwird-im=as=er=e` [6:48]، `=(e)r` جووڵەی بەرەو دەرەوە؛ (308) `hāt-im=as=ā` [6:113]، «گەڕامەوە»؛ (310) `dar qār kird-ø=ow` [4:134]، «دەرگاکەی کردەوە»، بەڵگەی `=ow` تەنیا یەک نموونەیە.
- `=(i)rā/=(a)rā` لە نموونەی (307) تەنیا بە Fattah (2000:448) پشتبەستووە؛ نابێت وەک بەڵگەی ڕاستەوخۆی کۆرپەسی هارسین یان پاشگری بەرهەمهێنەر پێشکەش بکرێت.
- SHAی blobی وانەی چاککراو: `87e166b1948cf17b607b9acfe9372dbfdcb6dd97`؛ کۆمیتی چاکسازی: `2d403d75b498b596dba0ed6b4a9506af7e1970a6`.
- پێداچوونەوەی پێکهاتەیی: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام، سەرچاوە و یەک فۆتری Avasin. پێویستە پشکنینی وێنەی لاپەڕەکانی چاپکراو، گوێگرتن بە WAVی [1:73], [5:50], [5:46], [5:28], [6:48], [6:113], [4:134]، پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی بکرێت. ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §138 — پشکنینی سەرچاوەییی وانەی ٣٣: هاوەڵپێوەند و جێناوی بەستراو
- سەرچاوە: Belelli (2021), §2.5.2، لاپەڕەی چاپکراوی ٦٨، نموونەی (18)؛ §3.11.1، لاپەڕەکانی ١٣٥–١٣٦، نموونەکانی (248)–(252). بەڵگەی دەقیی سەرچاوە: turn167690view0، بە تایبەتی L3583–L3607 و L7584–L7654.
- چاکسازییەکان: لە نموونەی (248) وەرگێڕانی ئیدیۆمیی سەرچاوە «I would take care of it» ـە؛ وەرگێڕانی سۆرانی بۆ «من چاودێریی ئەو بکەم» ڕاست کرایەوە بۆ ئەوەی شێوەی لەنگەریی `bi-ka-m` بپارێزێت.
- یاسای /n/ وردتر کرا: §3.11.1 دەرکەوتنی /n/ لە `va-n=ī` و `=a-n=ī` تۆمار دەکات؛ بەڵام §2.5.2 دەڵێت /n/ دەتوانێت زیاد بکرێت، یان لە حاڵەتی جێناوی کەسییەکاندا لەوانەیە پارێزرابێت. بۆیە دەقەکە لە «زیادبوونی دڵنیا» بۆ «دەرکەوتنی /n/» وردتر کرا و جیاوازیی insertion/retention بە نادڵنیایی پارێزرا.
- پشکنینی نموونەکان: (248) `mi va-n=ī movāzibat bi-ka-m` [2:58]، `va-n=ī` وەرگێڕانی `to-EU?=BP.3SG`؛ (249) `damřü=t=a-n=ī bi-šur-ø` [4:62]، `=a` بە `DRCT` گڵۆس کراوە و لە کۆنتێکستی ئامرازیی «بەوە» دێت؛ (250) `bowažin=ī bad=ī=a-n=ī=a m-āy` [3:6]، دوو `=a`ی جیاواز هەن، یەکەم `DRCT` و کۆتایی `IND`؛ (251) `kwilfatī ařā=y bi-k-e` [3:20]؛ (252) `gwinī xwirī ař=e=a ma-sīn-ī` [6:11]، `=a`ی دوای `ař=e` نیشانەی `IND` ـە.
- `EU` لە خشتەی کورتکراوەکان واتە euphonic و `?` واتە doubtful؛ `EU?` نابێت وەک یەک کۆدی بێ‌جیاوازی وەربگیرێت. `DRCT` نیشانەی ئاراستە و `IND` نیشانەی ئاماژەییە؛ ئەم جیاوازییە لە نموونەکانی (249)–(252) پارێزراوە.
- SHAی blobی وانەی چاککراو: `5bff783b44ed5ca6ef61792358d00b01b2247c10`؛ کۆمیتی چاکسازی: `fff0d8a1a124c2510c2af4d5781de9150171a592`.
- پشکنینی پێکهاتەیی: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام، سەرچاوە و یەک فۆتری Avasin. پشکنینی وێنەی لاپەڕە چاپکراوەکان، گوێگرتن بە WAVی [2:58], [4:62], [3:6], [3:20], [6:11]، پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی هێشتا ماوە. ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §139 — پشکنینی سەرچاوەییی وانەی ٣٤: هاوەڵپێوەندیی دوولا و نیشانەی دواوە
- سەرچاوە: Belelli (2021), §3.11.3، لاپەڕەی چاپکراوی ١٤٢، نموونەکانی (287)–(293)؛ پەیوەندیی ئەگەری بە §3.13.2.2، لاپەڕەی چاپکراوی ١٥٥. بەڵگەی دەقیی سەرچاوە: turn540351search0، turn540351search25، turn540351search26.
- پشکنینی فۆرم و گڵۆس: حەوت نموونەکەی وانە لەگەڵ سەرچاوە هاوتا کران. `=POST` لە کۆتاییی ناوی دەستکاریکراوەوە دەبەسترێت؛ `=a` لە نموونەکانی (287)، (288)، (289)، (290)، (291) بە `DRCT` گڵۆس کراوە و نابێت لەگەڵ `=POST` تێکەڵ بکرێت. `=a`ی سەر `dīv` لە (291) `IND` ـە، بەڵام `=a`ی دوای `mow` `DRCT` ـە.
- نموونەی (288) لە سەرچاوەدا بە هەمان فۆرم و گڵۆسی `dā-n=as-a=m=a āw=irā` هاتووە؛ شێوەی نائاسایی `COP.PRS.3SG-NA` لە گڵۆسەکەدا وەک نادڵنیاییی سەرچاوە پارێزراوە و بە خەیاڵی دەستکاری نەکراوە. هەروەها `mi=a` لە (290) وەک `1SG=DRCT` وەک خۆی پارێزراوە، هەرچەندە لە ڕووی واتاییەوە پێویستی بە پشکنینی دەنگ/کۆنتێکست هەیە.
- نموونەکانی (292) و (293) بە دروستی وەک بەکارهێنانی نیشانەی دواوە بەبێ بەشی پێشەوەی ئاشکرا پێشکەش کراون؛ سەرچاوە دەڵێت فەرمانیان ڕوون نییە. نموونەی (293) واتای دەستەواژەیی «سەرت دەخۆم» هەیە؛ نابێت وەک یاسایەکی شوێنیی بەرهەمدار بگشتێندرێت.
- سەرچاوە پەیوەندییەکی ئەگەری لە نێوان `=(i)rā`, `=(a)rā`, `=ā` و پارچەکردارەکانی §3.13.2.2 باس دەکات، بەڵام سروشتی ئەو پەیوەندییە «opaque» ـە؛ وانەکە بە دروستی یەکسانیی `POST` و `PART` ڕەت دەکاتەوە.
- سنووری `=ava`: تەنیا دوو شوێنی [1:61] و [1:112] بە شێوەی ئەگەری لە سەرچاوەدا هاتوون و نووسەر دەڵێت لەوانەیە پاشگری کوردیی باشوور بێت، نەک شێوەی هارسینی `=ā`. ڕەشنووس بە دروستی وەک فۆرمی دڵنیا پێشکەشی ناکات.
- پێداچوونەوەی پێکهاتەیی: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە و کلیلەوەڵام هەیە. هێشتا گوێگرتن بە WAVی [5:52], [2:78], [1:116], [6:71], [2:14], [4:68], [7:67]، پشکنینی وێنەی لاپەڕەی ١٤٢، هاوتەریبکردنی دەنگ و دەق، پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی ماوە.
- وانەکە ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا. SHAی blobی وانەی پشکنراو: `3d7b8feb96e67f1df8fe03be94fd41dd19a7f3be`.


## §140 — پشکنینی سەرچاوەییی وانەی ٣٥: `arin/varin` لەگەڵ جێناوی بەستراو
- سەرچاوە: Belelli (2021), §3.11.2، لاپەڕە چاپکراوەکانی ١٤٠–١٤١، نموونەکانی (282)–(284)؛ فەرهەنگ، ماددەی `arin` و `varin` لە لاپەڕەکانی ٤٤٧–٤٤٨. بەڵگەی دەقیی پشکنراو: turn818828search9 و turn733817search10.
- هاوتاکردنی سەرچاوە: (282) `č(a) (h)āt-ø arin=e?` [1:101]، گڵۆسی `to=BP.3SG` و وەرگێڕانی «What’s the matter?»؛ (283) `arin=ī bi-xwa-ø` [4:62]، `from=BP.3SG`، «drink from it»؛ (284) `e kalkaxirāwa varin=ī=a ma-sāz-ī` [5:43]، `with=BP.3SG=IND`، «he (re)builds the ruins with it».
- فۆرمی `/n/`کۆتاییی `arin/varin` لە سەرچاوەدا تەنیا لەگەڵ جێناوی بەستراو تۆمار کراوە؛ ئەمە وەسفی داتای هەبووە. نموونەکان `=e` و `=ī` جیاوازن و نابێت یەکسان بکرێن. `=a`ی دوای `varin=ī` لە نموونەی (284) `IND` ـە، نە بەشێک لە هاوەڵپێوەند و نە `DRCT`.
- وردکردنەوەی فێرکاری: ڕەشنووسەکە ئێستا جیاوازیی نێوان سێ پەیوەندیی واتاییی بەڵگەدار و واتاکانی فەرهەنگیی فراوانتر دەکات؛ بۆ `arin` فەرهەنگ واتاکانی «after» و «for»یش تۆمار دەکات. لە بەڵگەی بەردەستدا ناتوانرێت `arin` و `varin` بە دوو allomorphی بەجێگۆڕکێی ئازاد دابنرێن.
- SHAی blobی وانەی چاککراو: `62ddcdf1fef661f5f9d36ffbad48c9d43614be98`؛ کۆمیتی چاکسازی: `dc1f054dabae4d6b6361f243c64a501e9c2017c9`.
- پێداچوونەوەی پێکهاتەیی: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. ماوەکان: گوێگرتن بە WAVی [1:101], [4:62], [5:43]؛ پشکنینی وێنەی لاپەڕەکانی ١٤٠–١٤١؛ پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی. ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §141 — پشکنینی سەرچاوەییی وانەی ٣٦: هاوەڵبەندیی هەڵبژاردن و نەخێرکردن
- سەرچاوە: Belelli (2021), §3.12، لاپەڕەی چاپکراوی ١٤٤، نموونەکانی (299)–(300)؛ §3.14.1، نموونەی (412)، لاپەڕەی چاپکراوی ١٩٦. بەڵگەی دەقیی سەرچاوە: turn989600search24، turn989600search25، turn989600search27.
- نموونەی (299) لە سەرچاوەدا `baɫdan=a ma-č-in arā sahana yā harsin` ـە، بە واتای «دواتر دەچنە سەحنە یان هەرسین»؛ `yā` تەنیا یەک جار هاتووە. نموونەی (300) `yā rün=a m-e yā har_če` ـە؛ `yā` دووبارە کراوەتەوە، بەڵام `=ō` لە فۆرمی ڕاستەقینەدا نییە. `=a` لە `baɫdan=a` و `rün=a` نیشانەی `IND` ـە، نە هاوەڵبەندی.
- `na … (=ō) na` لە §3.12دا بە واتای «neither … nor» تەنیا وەک پێکهاتە ناسێنراوە و لەو لاپەڕەیەدا نموونەی کۆرپەسی نییە. وانە نموونەی (412)ی §3.14.1 جیاواز دەخاتەڕوو: `na jin=am na āyimīzā-yk=am`، بە واتای «من نە پەری‌م و نە مرۆڤ»؛ ئەم شوێنی سەرچاوەی جیاوازە بە دروستی لە وانەدا ئاماژەی پێدراوە.
- چاکسازییەکانی دەقی فێرکاری: هەڵەی نیشانەی زیادەی Markdown/پرانتێز لە ئامانج، پێشەکی، گڵۆس و ناونیشانەکان پاک کرایەوە؛ هیچ فۆرمی سەرچاوەیی نەگۆڕدرا. `=ō` وەک هەڵبژاردەیی لە پێناسەدا پارێزراوە و لە نموونەی (300)دا زیاد نەکراوە.
- SHAی blobی وانەی پاککراو: `6c93724510e4249dc5d6fb5ebc948c3c938cd8ef`؛ کۆمیتی چاکسازی: `83fd834a21c1288a5037b5c19a2c172649046b98`.
- پێداچوونەوەی پێکهاتەیی: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە و کلیلەوەڵام هەیە. هێشتا پشکنینی وێنەی لاپەڕەکانی ١٤٤ و ١٩٦، گوێگرتن بە WAVی [5:15–5:18] و [5:29]، هاوتەریبکردنی نموونەی (412) لەگەڵ دەنگ/دەقی کۆرپەس، پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی ماوە. ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §142 — پشکنینی سەرچاوەییی وانەی ٣٧: پارچەکردارەکانی دوای کردار
- سەرچاوە: Belelli (2021), §3.13.2.2، لاپەڕەکانی چاپکراوی ١٥٥–١٥٧، نموونەکانی (301)–(310). بەڵگەی دەقیی سەرچاوە: turn604688view0، هێڵەکانی 8858–8969؛ هەروەها turn546925search24 و turn546925search25.
- چاکسازیی بنەڕەتیی نموونەی (301): فۆرمی ڕاستەقینە `ī=a sar mil žin-a ma-pař(-e)=ör` ـە؛ ڕەشنووسی پێشوو `ī=ā ... ma-par(=e)-ōr` بوو، کە هەم فۆرم و هەم شوێنی بەشی هەڵبژاردەیی `(=e)`ی هەڵە نیشان دەدا. `=ör` بە هەمان نیشانەی سەرچاوە پارێزرا.
- نموونەی (302): `řün-a ma-gir-e=ör=ī`؛ `=ör` پارچەکردار و `=ī` جێناوی بەستراوە. فۆرمی `rüň`ی ڕەشنووس بۆ `řün` چاک کرا.
- نموونەی (303): `min=īš bowe āwird-im=as=er=e`؛ `min=īs` هەڵە بوو و بۆ `min=īš` چاک کرا. `=as` کوپولا، `=er` پارچەکردار، `=e` جێناوی بەستراوە. وەرگێڕانی ئیدیۆمیی سەرچاوە «I even cursed her» ـە و واتای وشەبەوشەی لە کەوانەدا «I brought her father out»؛ هەردوو ئاستە لە وانەدا جیا کرانەوە.
- نموونەی (307) لە Fattah (2000:448) ـە: فۆرمی وەرگیراو لە Belelli `māɫ-a gird-im=e=rā` ـە، نەک `māl-a gira-im=ɛ=rā`. هەروەها نموونەی (309) لە Fattah (2000:460) بە `bi-ka-t=ā!` نووسراوە؛ نیشانەی `=`ی نێوان فۆرمی کردار و پارچەکردار دەبێت بپارێزرێت، نەک هێڵکێش.
- نموونەی (308) `hāt-im=as=ā` و وەرگێڕانی سەرچاوە «I have come back»؛ نموونەی (310) `dar qār kird-ø=ow`، واتە «he opened the entrance of the cave». `=ow` تەنیا یەک جار لە داتای هارسین تۆمار کراوە و نابێت یاسایەکی بەرهەمدار بۆ هەموو لەکی بکرێت.
- سنووری گرووپ: سەرچاوە بەکارهێنانی postverbal particles وەک تایبەتمەندییەکی گرووپی Laki-Kermānshāhi دەناسێنێت؛ هەموو فۆرمەکان نابێت بۆ هەموو شێوەزارەکانی لەکی بگشتێندرێن. `dir-`ی Fattah نموونەی لاوەکییە و نووسەر دەڵێت بە نموونەی زیاتر لە داتای سەرەکی پشتگیری نەکراوە.
- SHAی blobی وانەی چاککراو: `5e4ce02025980cf24540f9b8ac6a0ab64576fdb5`؛ کۆمیتی چاکسازی: `0780e15134645fb86ef04f8ea3a74b06b6d922e3`.
- پشکنینی پێکهاتەیی: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. پشکنینی وێنەی لاپەڕەکانی ١٥٥–١٥٧، گوێگرتن بە WAVی [5:46], [5:28], [6:48], [6:113], [4:134] و [Fattah examples]، پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی هێشتا ماوە. ڕەشنووسە؛ هیچ کەتەلۆگ، `lessons/index.json`، `main` یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §143 — پشکنینی سەرچاوەییی وانەی ٣٨: کردارە ئاڵۆزەکان و هەڵبژاردنی کرداری سووک
- سەرچاوە: Belelli (2021), §3.13.2.1، لاپەڕەی چاپکراوی ١٥٣؛ نموونەی (331) لە §3.13.6.2، لاپەڕەی چاپکراوی ١٦٦. بەڵگەی دەقیی سەرچاوە: turn109559search24، turn167808search2 و turn167808search3.
- پشتڕاستکردنەوە: CVC لە گڵۆساری سەرچاوەدا ناوی بەشی ناوەڕۆکیی کردارە ئاڵۆزەکەیە؛ ئەو بەشە دەتوانێت ناو، هاوەڵناو، هاوەڵکار یان پێکهاتەی هاوەڵپێوەندی بێت. زۆربەی واتای کردارە ئاڵۆزەکە هەڵدەگرێت، لە کاتێکدا کرداری سووک بەشێکی زۆری واتای خۆی لەدەست دەدات و پێکهاتەکە کردار دەکات.
- kird-/ka- بە شێوەی ڕابردوو/ئێستا «کردن، دروستکردن» و bī- (> wī-)/bu- (> wu-) «بوونەوە» لە سەرچاوەدا هاتوون. دووەم زۆرجار کردارە ناگواستنەوەییەکان یان هاوتاکانی ناگواستنەوەیی/پاسێڤ‌ئاسای کردارە گواستنەوەییەکان دروست دەکات؛ بەڵام ئەمە یاسایەکی بێ‌مەرج نییە.
- خشتەی وانەکە بە دروستی تەنیا هاوبەشەکانی tamām، gwim و řad وەک لیستی وشەیی پیشان دەدات، نەک خشتەی ڕستەیی. — واتای نەبوونی هاوبەش لەو لیستەدا دەگەیەنێت، نەک ناشیاوی ڕێزمانی.
- چاکسازیی فێرکاری: ناونیشانی «دوو کرداری سووکی سەرەکی» بۆ «دوو کرداری سووکی هەڵبژێردراو» گۆڕدرا تا وانەکە بە هەڵە وەک لیستی تەواوی کردارە سووکەکان نەناسێنرێت. ڕوونکراوەتەوە CVC تەنیا ناو نییە و چەند جۆرێکی پێکهاتە دەگرێتەوە؛ هەندێک لە کردارە سووکەکانی تری سەرچاوەش لە تێبینیی فراوانییەکەدا زیاد کران.
- نموونەی (331) mi ařā=t ča diris ka-m? و گڵۆسی 1SG | for=BP.2SG | what | right | do.PRS-1SG و وەرگێڕانی «What shall I make for you?» بە دروستی پارێزراون. لە کردارە ئاڵۆزەکاندا پێشگری bi-ی کردارەکە هەڵبژاردەییە و زۆرجار نایەت؛ ئەم نموونەیە ئەوە پیشان دەدات، نەک یاسایەکی گشتی بۆ هەموو کردارەکان.
- SHAی blobی وانەی چاککراو: 700cc6c09549f8053cc8c562478b41487d34eda1؛ کۆمیتی چاکسازی: 4a04e2701a7d4cc1222b962bab4a7e12ea389332.
- پشکنینی پێکهاتەیی: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. هێشتا پشکنینی وێنەی لاپەڕەی ١٥٣ و ١٦٦، پشکنینی وردی خشتەی چاپکراوی کردارە سووکەکان، پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی ماوە. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §144 — پشکنینی سەرچاوەییی وانەی ٣٩: نیشانەی ناسراویی -a/-ka و کلیتیکی =a
- سەرچاوە: Belelli (2021), §3.1.3.1، لاپەڕەکانی چاپکراوی ٧٤–٧٦، نموونەکانی (30)–(42). بەڵگەی دەقیی سەرچاوە: turn507469search24، turn507469search26، turn507469search27.
- پشتڕاستکردنەوە: نیشانەی ناسراویی `-a` ستڕێس‌دارە؛ دوای ناوە کۆتایی‌هاتووەکان بە /ā/ شێوەی `-ka` دەردەکەوێت. لە ناوە کۆتایی‌هاتووەکان بە /a/ نیشانەکە لەگەڵ ڤاوڵی کۆتایی تێکەڵ دەبێت و ناسراویی لە کۆنتێکستەوە دەزانرێت. سڕینەوەی کۆتاییی /ā/ پێش `-ka` تەنیا لە نموونەی `čirāw-ka`دا تۆمار کراوە.
- `-ka` پێش کلیتیکی خاوەندارێتی `=yān` دەتوانێت ڤاوڵەکەی بسڕێتەوە: `dā-k=yān`. لە نموونەی `dit-a=t`، نیشانەی ناسراویی و کلیتیکی خاوەندارێتی جیاوازن.
- کلیتیکی `=a` لە نموونەکاندا گڵۆسی جیاوازی `IND`، `DRCT` یان `COP.PRS.3SG` وەردەگرێت؛ تەنیا بە پیتی `a` ناتوانرێت کارکردەکە دیاری بکرێت. ستڕێس جیاوازییەکی گرنگە: نیشانەی ناسراویی دەتوانێت ستڕێس وەربگرێت، کلیتیکەکە نا.
- نیشانەی ناسراویی هەمیشە ئامادە نییە؛ ناوی بێ نیشانەش دەتوانێت بەهۆی بارودۆخی دیسکۆرس ناسراو لێک بدرێتەوە. هەروەها `-a/-ka` لە بانگکردندا دەتوانێت `VOC` بێت؛ بۆیە نابێت هەموو دانەیەک بە نیشانەی ناسراویی لێک بدرێتەوە.
- فۆرمەکانی `gā-ya` و `pādišā-ya` لە نموونەکانی (39)–(40) لەلایەن نووسەرەوە کێشەدار و بێ شیکردنەوەی کۆتایین؛ ئەگەرەکانی کۆپولا و نیشانەی لاوەکی وەک ئەگەر ماونەتەوە. وانەکە بە دروستی ئەمانە بە `-a`ی ناسراویی یان `=ya`ی کۆپولا بە دڵنیایی دانانێت.
- چاکسازیی وانە: ڕوونکراوەتەوە نیشانەی ناسراویی زۆرجار نەهێڵراوە و واتای ناسراویی بە تەنیا بەڵگەی مۆرفیمی نییە؛ هەروەها فۆرمە کێشەدارەکانی `-ya` لە سنووری بەڵگەکاندا زیاد کران. SHAی blobی وانەی چاککراو: dd9da8e2acc167e3e9c6d6b4588365d5a22703d1؛ کۆمیتی چاکسازی: 381894c8a5bbbb778126e92dee8db5000e5a4c8c.
- پشکنینی پێکهاتەیی: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. هێشتا پشکنینی وێنەی لاپەڕەکانی ٧٤–٧٦، گوێگرتن بە WAVی [2:95], [1:15], [2:48], [1:102], [2:71], [1:43], [1:105], [2:17]، پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی ماوە. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §145 — پشکنینی سەرچاوەییی وانەی ٤٠: پاشگرەکانی نەناسراویی -e/-ī/-īk
- سەرچاوە: Belelli (2021), §3.1.3.2، لاپەڕەکانی چاپکراوی ٧٧–٧٩، نموونەکانی (43)–(57). بەڵگەی دەقیی سەرچاوە: turn937410search24، turn937410search27، turn937410search0.
- `-e` و `-ī` بێ‌ستڕێسن و لە دەقەکانی هەرسین وەک دوو شێوەی نزیک لە جێگۆڕکێی ئازاد هاتوون؛ `-ī` کەمێک زۆرترە، بەڵام سەرچاوە یاسای دابەشبوونی ورد یان جیاوازیی واتاییی جێگیر دیاری ناکات. دوای ناوی کۆتایی‌هاتوو بە /a/، پاشگرەکە لەگەڵ ڤاوڵەکە تێکەڵ دەبێت و /e/ دەردەکەوێت.
- `-īk` زۆرجار کاتێک بەکاردێت کە پاشگرەکە توخمێکی لکێنراوی دوایی هەبێت؛ بەڵام `-ī` دەتوانێت لە هەمان ژینگەدا جێگەی بگرێتەوە (نموونەی 48). لە هەرسین /k/ بەبێ توخمێکی دوایی ناپارێزرێت. `-īk` یەک شێوەی پاشگرییە و نابێت بێ بەڵگە بە دوو پاشگری سەربەخۆی `-ī` و `-k` دابەش بکرێت.
- ئەگەر ناوەکە وەسفێکی هەبێت، پاشگری نەناسراویی لە کۆتاییی گروپی ناو دێت (نموونەکانی 49–50)، نەک هەمیشە ڕاستەوخۆ دوای ناوی سەرەکی. `ye` ئارتیکڵی نزیکەییە و لەگەڵ پاشگرەکە دەتوانێت پێکەوە بێت (52–53).
- پاشگرەکە لەگەڵ کوانتایفایەر و وشە نادیارەکانیش دێت؛ بۆیە هەمیشە واتای تاکایەتی نادات (54–57). شیکردنەوەی `-ī` لە `maxār-al-ī-tir` بە پرسیار ماوەتەوە (`INDF1?`) و نابێت وەک یاسایەکی سەلمێنراو بگوازرێتەوە.
- چاکسازیی وانە: ڕوونکراوەتەوە `-īk` یەک شێوەی پاشگرییە و دابەشکردنی `-ī-k` بە دوو مۆرفیمی سەربەخۆ پشتگیریی سەرچاوەی نییە؛ هەروەها جێگرەوەبوونی `-ī` لە هەمان ژینگەدا بە نموونەی (48) ڕوونتر کرا. SHAی blobی وانەی چاککراو: 958057c032b813df54ff4088bbb4aa48dd3e0667؛ کۆمیتی چاکسازی: 26c512feab8da84f774a7d70a207ffb007fb7f03.
- پشکنینی پێکهاتەیی: ٧ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. هێشتا پشکنینی وێنەی لاپەڕەکانی ٧٧–٧٩، گوێگرتن بە WAVی [2:42], [4:112], [1:121], [1:20], [7:31], [1:21], [2:44], [5:6], [6:49], [7:1], [7:6], [7:8], [1:95], [4:44], [4:86]، پەسەندکردنی قسەکەری هارسین و پشکنینی سۆرانی ماوە. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §146 — پشکنینی سەرچاوەییی وانەی ٣٣: هاوەڵپێوەند و جێناوی بەستراو
- سەرچاوە: Belelli (2021), §3.11.1، لاپەڕەکانی چاپکراوی ١٣٥–١٣٦، نموونەکانی (248)–(252)؛ §3.3.2 بۆ شێوەکانی جێناوی بەستراو. بەڵگەی دەقیی چاپکراو: turn316793search8 و turn316793search9.
- نموونەی (248) `mi va-n=ī movāzibat bi-ka-m` [2:58]، `va-n=ī` بە `to-EU?=BP.3SG` گڵۆس کراوە. لە §3.11.1دا نووسەر دەڵێت /n/ لە نێوان `va` و جێناوی بەستراودا دەردەکەوێت؛ گڵۆسی `EU?` هەمان کات نیشانەی دەنگی پەیوەندیدەر و گومان لە شیکردنەوەکەیە. وانەکە بە دروستی نایڵێت کە هەموو جار /n/ بە زیادکردنی نوێ دروست دەبێت.
- نموونەی (249) `damřü=t=a-n=ī bi-šur-ø` [4:62]، و (250) `bowažin=ī bad=ī=a-n=ī=a m-āy` [3:6] بەراورد کران. لە (250)دا دوو `=a` جیاوازن: یەکەم `DRCT` لە پێکهاتەی هاوەڵپێوەند/جێناودا، کۆتایی `IND` لەسەر کردارەکە. هەردوو فۆرم و گڵۆس لە ڕەشنووسدا بە دروستی هەن.
- نموونەکانی (251) `ařā=y` [3:20] و (252) `ař=e=a` [6:11] پارێزراون؛ جێناوی 3SG و `=a`ی `IND` لە نموونەی دووەمدا لە یەکتر جیا کراونەتەوە. فۆرمی 3PL `ařyān` بەبێ دروستکردنی ڕستەی نوێ تەنیا وەک تێبینیی سەرچاوەیی هاتووە؛ فۆرمی *`ařāyān` بەڵگەی نییە.
- هەڵسەنگاندنی دەق: هەموو پێنج نموونە، دابەشکردنی مۆرفۆلۆژی، گڵۆسەکان و جیاوازیی `DRCT`/`IND` لەگەڵ سەرچاوە هاوتان. چاکسازیی ناوەڕۆکیی پێویست لەم پشکنینەدا نەدۆزرایەوە؛ بۆیە دەقی وانە بەبێ گۆڕان هێڵدرایەوە. SHAی blobی وانە: `5bff783b44ed5ca6ef61792358d00b01b2247c10`.
- پشکنینی پێکهاتەیی دووبارە کرا: ٥ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. هێشتا پشکنینی وێنەی چاپکراوی لاپەڕەکانی ١٣٥–١٣٦، گوێگرتن بە دەنگەکانی [2:58]، [4:62]، [3:6]، [3:20] و [6:11] و پەسەندکردنی قسەکەری هارسین و پێداچوونەوەی سۆرانی ماوە. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §147 — پشکنینی سەرچاوەییی وانەی ٣٤: هاوەڵپێوەندیی دوولا و نیشانەی دواوە
- سەرچاوە: Belelli (2021), §3.11.3، لاپەڕەی چاپکراوی ١٤٢، نموونەکانی (287)–(293)؛ پەیوەندیی ئەگەری بە §3.13.2.2. بەڵگەی دەقیی سەرچاوە: turn725423search1 و دەقی چاپکراوی کتێب لە Academia/Unora؛ ئەم بەشە لە دەقی پشکنراودا هەموو حەوت نموونەکەی هەیە.
- فۆرمە سەرچاوەییەکان: `va/=a ... =(a)rā`، `va/=a ... =(i)rā`، `va/=a mil ... =arā` و `va/=a ... =ā`. گۆڕاوی ئەگەری `=ava` لە [1:61] و [1:112] بە ڕوونی وەک فۆرمێکی کوردیی باشوور/نادیار ناسێنراوە، نەک فۆرمێکی دڵنیای هارسین.
- نموونەکانی (287)–(291) بەراورد کران: `wiž=arā`، `āw=irā`، `mašad=irā`، `šöso=rā` و `xavar=ā` بە `POST` گڵۆس کراون. `=a` لە نموونەکاندا بە پێی شوێن `IND` یان `DRCT`ە و لە `POST` جیا کراوەتەوە.
- نموونەکانی (292) `ī lā=rā` و (293) `sar=arā` بە نیشانەی `POST` هاتوون، بەڵام سەرچاوە دەڵێت فەرمانیان لەو کۆنتێکستانەدا ڕوون نییە و بەشی پێشەوەی هاوەڵپێوەندییەکە ئاشکرا نییە. وانەکە بە دروستی ئەمانە بە پێکهاتەی تەواوی دوولا یان یاسایەکی بەرهەمدار دانانێت.
- سەرچاوە دەڵێت `=(i)rā`، `=(a)rā` و `=ā` لەوانەیە پەیوەندییان بە پارچەکردارەکانی کردار هەبێت، بەڵام سروشتی ئەو پەیوەندییە نادیارە. وانەکە `POST` و `PART` بە یەک شت دانانێت؛ ئەمە بە دروستی پارێزراوە.
- هەڵسەنگاندنی دەق: نموونەکان، گڵۆسەکانی `IND`/`DRCT`/`POST`، ئاگاداریی `=ava` و سنووری نادیاریی نموونەکانی (292)–(293) لەگەڵ سەرچاوە هاوتان. چاکسازیی ناوەڕۆکیی پێویست لەم پشکنینەدا نەدۆزرایەوە؛ دەقی وانە بەبێ گۆڕان هێڵدرایەوە. SHAی blobی وانە: `3d7b8feb96e67f1df8fe03be94fd41dd19a7f3be`.
- پشکنینی پێکهاتەیی: ٧ ڕاهێنان، ٥ پرسیاری تاقیکردنەوە، کلیلەوەڵام و یەک فۆتری Avasin. هێشتا پشکنینی وێنەی چاپکراوی لاپەڕەی ١٤٢، گوێگرتن بە دەنگەکانی [5:52]، [2:78]، [1:116]، [6:71]، [2:14]، [4:68] و [7:67]، پەسەندکردنی قسەکەری هارسین و پێداچوونەوەی سۆرانی ماوە. ڕەشنووسە؛ هیچ کەتەلۆگ، lessons/index.json، main یان ماڵپەڕی زیندوو نەگۆڕدرا.


## §148 — پرۆتۆکۆلی کۆدکردنی ڕیزبەندیی ڕستە
- پەڕگە: `laki/research-drafts/Harsini_Laki_Word_Order_Corpus_Coding_Protocol_v0_1_2026-12-22.md`.
- ئامانج: جیاکردنەوەی S/O/V، head–complement، شوێنی adposition و ڕیزبەندیی پراگماتیکی؛ دانانی خانە بۆ زاراوە، سەرچاوە، فۆرمی سەرچاوە، segmentation، gloss، translation، clause type، polarity، tense/mood، predicate، S/O، PP، focus، confidence و locator.
- پرۆتۆکۆل دوو قۆناغی کۆدکردنی سەربەخۆ و پشکنینی WAV/قسەکەر پێشنیار دەکات. هیچ نموونەیەکی نوێی لەکی دروست نەکراوە و هیچ ئەنجامی نوێی ڕیزبەندی لێی دەرنەهێنراوە.
- بەڵگەی بنەڕەتی: Belelli (2021) بۆ هەرسین؛ Rasekh-Mahand (2024:236) بۆ لەکیی Češin؛ Kazemi (2020:1061–1064) بۆ پێکهاتەی PP و کرداری `ha`. ئەم سەرچاوانە زاراوە و جۆری پێکهاتەی جیاواز دەگرنەوە؛ نابێت یەکسان بکرێن.
- دۆخ: پرۆتۆکۆلی توێژینەوەیی v0.1، نە وانەی فێرخواز و نە سیلابسی پەسەندکراو. SHAی پەڕگە: `60c4be4b4b440b6ee4b8fc2322457321f55dbc0c`؛ کۆمیت: `fcd6656db32fb351b250723ad491ab60d9595d8e`.
- داهاتوو: PDF و WAVی کۆرپەسی هەرسین بەدەستبهێنرێن؛ نموونەکان بە ئەم پڕۆتۆکۆلە کۆد بکرێن؛ ناسنامەی زاراوەی نموونەکانی Kazemi پشتڕاست بکرێتەوە؛ پاشان بڕیار لەسەر وانەی فێرخواز بدرێت.


## §149 — تۆماری بەڵگەی بەراوردی بۆ ڕیزبەندیی ڕستە
- پەڕگە: `laki/research-drafts/Harsini_Laki_Word_Order_Comparative_Evidence_Register_v0_1_2026-12-22.md`؛ وەشان 0.1.
- تۆمارەکە نموونەکانی Belelli (2021:95–96)، §§3.3.1، (95)–(98) بە جیاکردنەوەی subject، object، complement و left/right dislocation کۆد دەکات؛ نموونەکانی Kazemi (2020:1063–1064)، Tables 4–5 بە ژینگەی PP، ئەرێ/نەرێ، پرسیار و کات تۆمار دەکات؛ وتەی OV + tendential head-initial لە Rasekh-Mahand (2024:236) بە جیا لە کۆدکردنی نموونەکان هەڵدەسەنگێنێت.
- گرنگترین دۆزینەوە: Kazemi (2020) لە ل.2384 و ل.2400دا لەسەر positive simple present/futureی `ha` دوو ئەنجامی دژبەری دەدات (head-final/head-initial). هەروەها ناسنامەی زاراوەی نموونەکانی وتارەکە بە وردی دیاری نەکراوە؛ بۆیە بەڵگەی هەرسین نین تا پشتڕاست بکرێنەوە.
- لە Belelli (2021) نموونەکانی (96) و (97) بە ڕوونی left/right dislocationن؛ نابێت وەک ڕیزبەندیی بنەڕەتی S/V/O بخوێندرێنەوە. نموونەی (95) تەواوکەری ناونان هەیە و (98) بەرکاری ئاشکرای دوای کردار؛ هیچ کامیان بە تەنیا SOVی تەواو نیشان نادات.
- دۆخ: تۆماری بەڵگەی چاپکراو، نە کۆدکردنی تەواوی کۆرپەس و نە وانەی فێرخواز. SHAی پەڕگە: `fd15f4acef8ddd70c9929a7199026d084f9fe735`؛ کۆمیت: `e1b30e37ab248c3ee8ebe10d1b5e6601b7585c9f`.
- داهاتوو: دەستپێکردنی کۆدکردنی ڕستەی چالاکی تێپەڕیی Harsini لە بەشی دەقە گڵۆسکراوەکان و نموونەکانی کردار لە بەشی مۆرفۆسینتاکس؛ هەر نموونەیەک بە locator و دابەشکردنی سەرچاوەیی. گوێگرتن بە WAV و پشکنینی قسەکەر هێشتا پێویستن.


## §150 — زیادکردنی نموونەکانی بندە تەواوکەرەکان بۆ تۆماری ڕیزبەندی
- پەڕگە: `laki/research-drafts/Harsini_Laki_Word_Order_Comparative_Evidence_Register_v0_1_2026-12-22.md`، بەشی 3A.
- نموونە (419) [2:58]ی Harsini: `šinaft-im=a ... šīša_ʕomr dir-ītin`، لە بەشی complement clausesدا؛ locatorی دەنگ هەیە. نموونە (420) [Laki_conv_1, 8:38–8:43] لە corpusی گفتوگۆی جیاوازە و نابێت بە Harsin تێکەڵ بکرێت. نموونە (421) [1:109] نەرێ + تەواوکەری subjunctive.
- هەرسێ نموونە بۆ پشکنینی clause-linking و complement selectionن، نە بۆ دەرکردنی یاسای SOV یان head-directionalityی گشتی. سنووری بند و segmentationی دەنگی هێشتا پێویستی بە گوێگرتن هەیە.
- SHAی نوێی تۆماری بەڵگە: `901c55b4ad261261fc59a3c879054954804962f7`؛ کۆمیتی گۆڕانکاری: `fdf7981dc10cde635bdf9f903cc56d1a79a9ad84`.
- دۆخ: تۆماری سەرچاوەی چاپکراو؛ نە پەسەندکردنی قسەکەر، نە پشکنینی دەنگ، نە وانەی فێرخواز.


## §151 — پشکنینی سەرچاوەییی وانەی ٢٥: نەکراو
- پەڕگە: `laki/learner-drafts/Course2_Lesson25_Harsini_Passive_Constructions_Learner_Draft_2026-12-21.md`.
- پشکنین: Belelli (2021) §3.13.1.4، لاپەڕە چاپکراوەکانی 151–152 (PDF 172–173). `-ir-` بۆ بنەڕەتی ئێستای نەکراوی کردارە سادەکان و `-yā-` بۆ بنەڕەتی ڕابردوو؛ نموونەی `biřyā- / *biřir-` و `böwřire` [1:90]؛ `*niryā- / nir-` و `manire` [4:30] بە نادڵنیاریی نووسەر پارێزراون.
- **چاکسازیی دەقی فێرکاری:** گشتی‌کردنی پێشوو بۆ هەموو کردارە ئاڵۆزەکان سنووردار کرا؛ سەرچاوە بە تایبەتی دەڵێت نەکراوی کردارە ئاڵۆزە causative ـەکان بە هەڵبژاردنی وشەیی/کرداری سووک دروست دەبێت، نەک هەموو کردارە ئاڵۆزەکان بە یەک یاسا.
- SHAی نوێی وانە: `073027b6676dbf2728f9493c14dee54040112712`؛ کۆمیت: `83979c8f083a9aa517ce7199613c5bca87dcdb1e`.
- دۆخ: چاکسازیی دەق پشتڕاست کراوە بە fetch-back؛ پشکنینی وێنەی لاپەڕە، گوێگرتن بە WAV و پەسەندکردنی قسەکەری هەرسین هێشتا پێویستن.


## §152 — پشکنینی سەرچاوەییی وانەی ٢٤: بنەڕەتەکانی کردار
- پەڕگە: `laki/learner-drafts/Course2_Lesson24_Harsini_Verbal_System_and_Stem_Alternations_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §§3.13–3.13.1.2، لاپەڕە چاپکراوەکانی 144–149 (PDF 165–170).
- چاکسازیی فۆرم: `*tünis(t)- → tün-` بۆ `*tūnis(t)- → tūn-`؛ `*řis(t)- → řis-` بۆ `*ris(t)- → rīs-`؛ و پێکهاتەی ناوەندیی بازسازی‌کراوی `*bas(t)- (> *was(t)-) → *bas- (> *was-)` زیاد کرا.
- چاکسازیی واتا/سنوور: `xās(t)- → xā-` بۆ «ویستن» تەنیا یەک جار لە داتای سەرەکیی هەرسین تۆمار کراوە و لەوانەیە بە کاریگەریی فارسی `xwāstan` بێت؛ زۆربەی نموونەکانی «ویستن» بە PRSی `eyt-/e-`ن و PSTی ئەوە نادیارە. ئەم فۆرمە نابێت وەک یاسای بەرهەمهێنەر فێر بکرێت.
- زیادکرا: PST لە مەصدەرەوە دەتوانرێت دەستنیشان بکرێت؛ بەڵام PRS بە ئاسانی لە PST یان مەصدەرەوە پێشبینی ناکرێت. هەروەها استثنای `bāfin` و نادڵنیاریی بەڵگەی کەم پارێزراون.
- SHAی نوێی وانە: `bf472325bec3f5557a61b131864522c99c606e41`؛ کۆمیت: `370a533d6df51f48e9ee275fd04c0f89e5127dad`.
- پشتڕاستکردنەوە: فۆرم و تێبینییەکان لە دەقی searchableی لاپەڕەکانی 145–149 بەراورد کران؛ پشکنینی وێنەی لاپەڕە و گوێگرتن بە WAV هێشتا جیاوازن و ئەنجام نەدراون.
- دۆخ: چاکسازیی سەرچاوەیی؛ هێشتا ڕەشنووسی فێرکارییە، نە وانەی بڵاوکراوە.


## §153 — پشکنینی سەرچاوەییی وانەی ٢٦: فۆرمە خۆگەڕ و یەکترییەکان
- پەڕگە: `laki/learner-drafts/Course2_Lesson26_Harsini_Reflexive_and_Reciprocal_Forms_Learner_Draft_2026-12-21.md`؛ Sara Belelli (2021)، §3.3.3، لاپەڕە چاپکراوەکانی 100–103 (PDF 121–124)، خشتەی 9.
- خشتەی 9 بەراورد کرا: `wiž=im / wiž=mān`، `wiž=it / wiž=tān`، `wiž(=ī) / wiž=yān`. کۆتاییی پەیوەست تەنیا لە سێیەمی تاکدا دەتوانێت نەبێت؛ ئەمە لە وانەدا بە دروستی ڕەنگدانەوەی هەیە.
- بنەمای ڕێزمانی پشتڕاست کرا: wiž بە شێوەی ئاسایی هاوئاماژەی بکەری ڕێزمانییە، وەک بەرکاری ڕاستەوخۆ، تەواوکەری ئامراز یان خاوەندار دێت؛ بەڵام بەکارهێنانی جەختکردنەوەیی و هاوئاماژەی بابەتی گفتوگۆش هەن. لە نموونەی (121)دا `wiž=ī=a` تەواوکەری `var`ە؛ لە (123)دا `=a` نیشانەی پێکهاتە (CMPD) ـە، نە ezāfeی `=i`. پەراوێزی 114 تەنیا دوو بەڵگەی ئەم جۆرە پەیوەندییە بە `=a` تۆمار دەکات و پێویستی بە داتای زیاتر دەخاتەڕوو.
- نموونەی (124) بە دروستی دوو `=a`ی جیاواز دەگرێتەوە: یەکەم `IND` و دووەم `DRCT`. نموونەکانی (125) و (127) بە ڕوونی وەک سەرچاوەی دووەمی Fattah نیشان دراون، نەک بەڵگەی ڕاستەوخۆی کۆرپەسی بێلێلی.
- جیاوازیی یەکتری پشتڕاست کرا: `yaktir(ik)ī`ی فەتاح لە کۆرپەسی هەرسین بە واتای یەکتری نەدۆزراوەتەوە؛ تەنیا یەک `yaktirī` لە [7:54] هەیە و بە واتای «یەکێکی تر»ی نادیارە. بە پێچەوانەوە، ژمارەی `yak` لە نموونەی (128)دا بە واتای یەکتری لە دوو شوێندا هاتووە؛ `yak=arā` لە (129)دا glossی `one.another=POST` هەیە و وەرگێڕانی ئازاد «جار لە دوای جار»ە. وانەکە ئەم جیاوازییە دەپارێزێت.
- **ئەنجامی پشکنین:** هیچ هەڵەیەکی سەرچاوەییی پێویستی بە گۆڕینی دەقی وانە نەدۆزرایەوە؛ بۆیە وانە بەبێ گۆڕان هێڵدرایەوە. SHAی blobی وانە: `a7cc17d9fe8a32b77ec4f91a1880ffee3f237a6c`.
- **سنووری پشکنین:** ئەم بەراوردە لە دەقی searchableی PDF و پەڕە/بەشی سەرچاوە ئەنجام دراوە؛ پشکنینی وێنەی چاپکراو، گوێگرتن بە نموونەکانی [2:82]، [2:104]، [7:55]، [4:122]، [6:141]، [laki_conv_1, 14:57–15:01] و [6:75]، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی هێشتا ئەنجام نەدراون. بۆیە وانە هێشتا ڕەشنووسە و بۆ بڵاوکردنەوە ئامادە نییە.


## §154 — پشکنینی سەرچاوەییی وانەی ٢٧: پارتیکڵی پەیوەندی و ئاماژە
- پەڕگە: `laki/learner-drafts/Course2_Lesson27_Harsini_Relative_and_Demonstrative_Particles_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §§3.1.6.1–3.1.6.2، لاپەڕە چاپکراوەکانی 86–88؛ §3.4.1، لاپەڕەکانی 104–105؛ §3.14.2.2، لاپەڕەکانی 200–201.
- پارتیکڵی پەیوەندیی `=ī`: سەرچاوە فۆرمی `=y` پێش /a, ā/ و نەهاتنی دوای /ī/ پشتڕاست دەکات؛ بەڵگەی نموونەی (67) `qār-al=ī gi dir-in` و هەڵبژاردەیی/زۆرجار لابردنی پارتیکڵەکە لە دەقی وانەدا بە دروستی ڕەنگدانەوەیان هەیە. دۆخی (68) بە نادڵنیاری `INDF1/REL?` پارێزراوە.
- پارتیکڵی ئاماژەی `=a`: سەرچاوە دەڵێت بە شێوەی ئاسایی دوای توخمی کۆتاییی گروپی ناو دێت، تەنانەت دوای جێناوی پەیوەست و زیادە؛ نموونەکانی (69)–(71) لە وانەدا بە شێوەی دروست هاتوون. هاوشێوەیی `=a` لەگەڵ COP.PRS.3SG، IND و DRCT و پێویستی بە دیاریکردنی ئەرک لە کۆنتێکستدا لە وانەدا باس کراوە.
- جیاوازییەکانی بەڵگەیی: دۆخی (72) بەهۆی وەستان/دوودڵیی قسەکەرەوە نادڵنیارە؛ دژبەڵگەکانی (73)–(74) تەنیا لە proximate demonstratives و وشەی کۆتایی‌هاتوو بە دەنگداردا هەن؛ هۆکاری لابردنی `=a` دیار نییە. وانەکە ئەم سنوورە بە شێوەیەکی پارێزراو دەخاتەڕوو و یاسایەکی بێ‌هەڵە دروست ناکات.
- ڕستە پەیوەندییەکان: سەرچاوە `ki` و واریانتەکانی وەک دەستپێکەری ڕستەی پەیوەندی دەناسێنێت؛ لە restrictive clausesدا `=ī` هەڵبژاردەییە و هاوەڵناوی ئاماژە بە شێوەی ئاسایی لەگەڵی نایەت. نموونەی (426) دۆخێکی تاک و تایبەتە: `žin=ī` و `a` پێکەوە هەن، وەک ئەوەی `=ī` جێی `=a`ی سەرەکەی گرتبێتەوە؛ `=a`ی کردارەکە لە `ma-řas-ī=a` بە DRCT گڵۆس کراوە. وانەکە بە دروستی ئەمە بە یاسای گشتی ناگرێت.
- **ئەنجامی پشکنین:** لە بەراوردی دەقی searchableی سەرچاوەدا هەڵەیەکی سەرچاوەییی پێویستی بە گۆڕینی دەقی وانە نەدۆزرایەوە؛ وانە بەبێ گۆڕان هێڵدرایەوە. SHAی blobی وانە: `9a818837073903ae8f27f735eb36e45320690b59`.
- **سنووری پشکنین:** پشکنینی وێنەی لاپەڕە چاپکراوەکان، گوێگرتن بە WAV بۆ نموونەکانی (67)–(74)، (130)–(135) و (423)–(428)، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی هێشتا ئەنجام نەدراون. وانە ڕەشنووسە و بۆ بڵاوکردنەوە ئامادە نییە.


## §155 — پشکنینی سەرچاوەییی وانەی ٢٨: کرداری bīn «بوون/بوونە»
- پەڕگە: `laki/learner-drafts/Course2_Lesson28_Harsini_Verb_Bin_Become_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §3.13.11.2، لاپەڕە چاپکراوەکانی 181–186. فهرستی ناوەڕۆک §3.13.11.1 «Clitic copula» لە ل.179 و §3.13.11.2 «The verb ‘to be, become’» لە ل.181 جیا دەکاتەوە.
- **چاکسازیی سەرچاوە:** ئاماژەی هەڵەی §3.13.11.1 و دووبارەبوونی DOI لە وانە چاک کران؛ ئێستا تەنیا §3.13.11.2، ل.181–186 و DOIی یەکجار هاتووە. SHAی وانە: `2fbb5701e84fde071406466e4739261fe78529ee`؛ کۆمیت: `442a796337a8fe7e6604a9a137f76018720a0aa2`.
- بنەی کردارەکە `bī-` (PST) و `bu-` (PRS)ە. وانەکە کۆپولای پەیوەستی ئێستا لە کرداری سەربەخۆی bīn جیا دەکاتەوە؛ ئاماژەی ئێستای bīn زۆرجار واتای «بوونە» و هەندێک جار داهاتوو دەدات؛ مەیلی ئێستا دەتوانێت «بوون/بوونە» بگەیەنێت؛ ڕابردوو هەردوو واتاکە دەگرێتەوە.
- فهرستی ناوەڕۆکی کتێب imperfect لە §3.13.7.2، ل.170 و past subjunctive لە §3.13.7.3، ل.172 دادەنێت؛ وانەکە ئەمانە بە ئاشکرا لە بەڵگەی ڕاستەوخۆی هەرسین جیا دەکاتەوە. ئەم سنووردارکردنە پێویستە بپارێزرێت.
- فۆرمەکانی imperative/prohibitive `bu/now` و `buin/nowin` بە پێشبینیی سەرچاوە و نەسەلمێنراو نیشان دراون؛ نابێت وەک پارادایمی پشتڕاستکراو بخوێندرێنەوە. شێوە بازسازی‌کراوەکانیش نابێت بە فۆرمی بیستراو بناسرێن.
- **ئەنجامی پشکنین:** ئاماژەی سەرچاوەیی چاک کرا؛ هیچ دەستکارییەکی تر لە فۆرمەکانی گەردان و نموونەکان نەکرا، چونکە پێویستیان بە پشکنینی وێنەی لاپەڕە و دەنگ هەیە. Perfect/Pluperfect، نموونەکانی (361)–(377) و `=ā` هێشتا پێویستیان بە auditی چاپکراو و WAV هەیە.
- **سنووری پشکنین:** فهرستی ناوەڕۆک و دەقی searchable بەکارهێنرا؛ پشکنینی وێنەی لاپەڕەکانی 181–186، گوێگرتن بە نموونەکان، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی ئەنجام نەدراون. وانە ڕەشنووسە و بۆ بڵاوکردنەوە ئامادە نییە.


## §156 — پشکنینی سەرچاوەییی وانەی ٢٩: پێشگرە مۆدالی و نەرێنییەکان
- پەڕگە: `laki/learner-drafts/Course2_Lesson29_Harsini_Modal_and_Negative_Prefixes_Learner_Draft_2026-12-21.md`؛ سەرچاوەی بنەڕەت Belelli (2021)، بەشەکانی §3.13.3–3.13.4، §3.13.6.1 و §3.13.6.3، §3.13.7.2، هەروەها §2.5.1 بۆ پەیوەندییە فۆنۆلۆژییەکان.
- جیاوازیی `ma-` لەگەڵ بنەی ئێستا (ئاماژەی ئێستا) و بنەی ڕابردوو (نەریتی بەردەوام) لە وانەدا بە ڕوونی دانراوە؛ `ni-ma-` بۆ نەرێنیی ئەم دوو پێکهاتەیە و `na-` بۆ مەیل/کاتەکانی دیکە جیا کراونەتەوە.
- نموونەی (314) `dā m-āy=a nām` بە دروستی `=a`ی `DRCT` لێکدراوەتەوە، نەک `=IND`. نموونەکانی (317)–(318)یش بە پێکهاتەی `ni-ma-` نیشان دراون. فۆرمی `na-kwiš-a=m` لە نموونەی (341) بە `EU?`ی سەرچاوە پارێزراوە و بە نیشانەی فەرمانی دڵنیایی لێک نەدراوەتەوە.
- خشتەی قەدەغەی 2SG/2PL لە §3.13.6.3 وەک بەڵگەی سنووردار جیا کراوەتەوە؛ وانە بە دروستی دەڵێت نموونەی (341) بە تەنیا پارادایمی تەواوی قەدەغە ناسەلمێنێت. جیاوازیی فۆرمی کەسی/ژمارەیی لە کۆنتێکستدا هەڵدەسەنگێنرێت.
- **هۆکاری پشکنینی زیاتر:** لە نموونەی (311) `kār=a ma-k-e`، دابەشکردنی `ma-k-e` و ناونانی وردی مۆرفیمەکان پێویستی بە پشکنینی وێنەی لاپەڕەی چاپکراو هەیە؛ لە ڕەشنووسدا خۆمان فۆرمێکی بازسازی‌کراو زیاد ناکەین. هەروەها بەکارهێنانی `=a` دوای هەموو جۆرە دەنگدارەکان نابێت بە یاسایەکی گشتی بگۆڕدرێت بەبێ پشکنینی هەر نموونە.
- **ئەنجامی پشکنین:** لە auditی دەقی searchableدا هەڵەیەکی گشتیی سەرچاوەییی ڕوون نەدۆزرایەوە؛ هیچ گۆڕانکارییەک لە دەقی وانەدا نەکرا. SHAی وانە: `8ccf8ca86d3ed789d9fec0f192ee199c6a951b04`.
- **سنووری پشکنین:** پشکنینی وێنەی چاپکراو بۆ لاپەڕەکانی 157–159، 163–164، 168–171 و 63–66، گوێگرتن بە نموونەکانی (311)–(318)، (314) و (341)، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی هێشتا ئەنجام نەدراون. وانە ڕەشنووسە و بۆ بڵاوکردنەوە ئامادە نییە.


## §157 — پشکنینی سەرچاوەییی وانەی ٣٠: هاوەڵناوە بەکارهاتووەکان وەک هاوەڵکاریی کات
- پەڕگە: `laki/learner-drafts/Course2_Lesson30_Harsini_Adjectives_Used_Adverbially_Learner_Draft_2026-12-22.md`؛ Belelli (2021) §3.9.1–3.9.2، لاپەڕە چاپکراوەکانی 126–127.
- بەڵگەی سەرچاوە پشتگیری دەکات کە هەندێک هاوەڵناو دەتوانن ئەرکی هاوەڵکاریی کات ببینن: `zü` «early» [1:63] و `dīr` «late» [2:106]. لە §3.9.1دا `zü` هەروەها بە واتای «quickly» [2:36] وەک هاوەڵکاریی چۆنیەتی هاتووە؛ تۆماری فەرهەنگیش `zü` وەک adjective «early» و adverb «quickly» جیا دەکاتەوە. بۆیە کۆنتێکست و ئەرکەکە دەبێت لە یەکدی جیا بکرێنەوە.
- **چاکسازیی وانە:** خشتە و شیکردنەوەی `zü` وردتر کراونەتەوە بۆ ئەوەی واتای «زوو» لە بەکارهێنانی چۆنیەتیی «بە خێرایی» جیا بێتەوە. وانە بە ئاشکرا دەڵێت کە فۆرمی هاوشێوە بە تەنیا بەڵگەی یەکسانی ئەرکی ڕێزمانی نییە. SHAی وانە: `cbb158ac32260968b459229fa4288718a7836775`؛ کۆمیت: `d26147ee8ae0a194238b11482085142cbb62252b`.
- **سنووری بەڵگە:** سەرچاوە فۆرم و واتا و corpus locator دەدات، بەڵام لەو بەشە ڕێزمانییەدا ڕستەی تەواوی [1:63]، [2:106] و [2:36] نەنووسراوە. هیچ نموونەی ڕستەیی، دابەشکردنی مۆرفۆلۆژی یان glossی نوێ زیاد نەکراوە.
- **ئەنجام:** چاکسازییەکی بچووک و بەڵگەدار کرا؛ پشکنینی وێنەی لاپەڕەی چاپکراو، گەڕانەوەی دەقی دەوروبەری corpus، گوێگرتن بە WAV، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی ماون. وانە ڕەشنووسی سنووردارە و بڵاوکردنەوەی پەسەند نەکراوە.


## §158 — پشکنینی سەرچاوەییی وانەی ٢٣: ئاماژەیی، لەنگەری و فەرمان
- پەڕگە: `laki/learner-drafts/Course2_Lesson23_Harsini_Present_Indicative_Subjunctive_Imperative_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §§3.13.3–3.13.6.3، لاپەڕە چاپکراوەکانی 157–168؛ خشتەکانی 12–13. فهرستی ناوەڕۆک جیاوازیی §3.13.6.1 (Present Indicative، ل.162)، §3.13.6.2 (Present Subjunctive، ل.165) و §3.13.6.3 (Imperative and Prohibitive، ل.167) پشتڕاست دەکات.
- **بەراوردی پێشگر و کۆتایی:** `ma-` بۆ Present Indicative؛ `bi-` بۆ Present Subjunctive و Imperative؛ `na-` جێگەی `bi-` دەگرێتەوە لە نەفیی Subjunctive و Prohibitive. Table 12 کۆتاییەکانی ئێستای ئاماژەیی/لەنگەری و Table 13 کۆتاییەکانی فەرمان/قەدەغە جیا دەکاتەوە. خشتەی وانە بە نموونەکانی `nīšt-`, `kird-`, `dā-`, `(h)āt-` لەگەڵ سەرچاوە دەگونجێت.
- **فۆرمە ناڕێکخراوەکان:** `dāštin` بە بنەڕەتی `dir-` و نەفیی `ner-` لە ئاماژەیی؛ Present Subjunctiveی ئەم کردارە بە بنەڕەتی ڕابردوو و کۆپولای پەیوەستی ڕابردوو دروست دەبێت و لە فۆرمدا لە Pluperfect جیا ناکرێتەوە. کرداری «چوون» 3SGی `maču` هەیە. ئەم جیاوازییانە لە وانەدا بە ناڕێکخراوی و سنووردار ڕاگیراون.
- **فەرمان/قەدەغە:** Imperative تەنیا 2SG/2PLە؛ `bi-` لە قەدەغەدا دەبێتە `na-`. نموونەی (341) `na-kwiš-a=m!` لە کۆرپەسی هەرسینە؛ نموونەی (340) `bi-ka-t=e!` لە Fattah (2000:286) وەرگیراوە، نەک لە کۆرپەسی بێلێلی. وانە ئەم سەرچاوە جیاوازییە دەپارێزێت. سەرچاوە هۆکاری `/t/` و `/a/` پێش لکێنراو بە دڵنیایی دیاری ناکات؛ `EU?` بە نادڵنیاری ماوەتەوە.
- **ئەنجامی پشکنین:** بەراوردی دەقی searchable و فهرستی ناوەڕۆک هیچ هەڵەیەکی سەرچاوەییی ڕوونی نەدۆزییەوە؛ دەقی وانە نەگۆڕدرا. SHAی وانە: `3dbc3fb3366d5161586d52229390a8e0125f0d69`.
- **سنووری پشکنین:** پشکنینی وێنەی خشتەکانی 12–13 و لاپەڕە چاپکراوەکانی 157–168، گوێگرتن بە نموونەکانی (329)–(341)، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی هێشتا ئەنجام نەدراون. وانە ڕەشنووسە و بڵاوکردنەوەی پەسەند نەکراوە.


## §159 — پشکنینی سەرچاوەییی وانەی ٢٢: کرداری خاوەندارێتی dāštin / dir-
- پەڕگە: `laki/learner-drafts/Course2_Lesson22_Harsini_Possessive_Verb_Dastin_Dir_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §§3.1.3.2، 3.13.6.1–3.13.6.2، 3.13.8.2، 3.13.11.1 و 3.13.12. پەڕە چاپکراوە پەیوەندیدارەکان 78–79، 163–167، 175–176 و 189–190.
- **بنەڕەت و ئێستای ئاماژەیی:** سەرچاوە dāšt- و dir- وەک بنەڕەتی ڕابردوو و ئێستا جیا دەکاتەوە؛ Present Indicativeی `dir-` بەبێ پێشگری ئاسایی `ma-` دروست دەبێت. خشتەی وانە شەش کەس و فۆرمە هاوشێوەکانی 2SG/3SG بە دروستی دەپارێزێت. نەفیی ئێستای ئاماژەیی `ner-` + کۆتاییی کەسییە؛ سەرچاوە ڕوون دەکاتەوە `na-` پێش dir- دەبێت و بە گۆڕانی دەنگیی بنەڕەت `ner-` دەردەکەوێت.
- **نموونەکانی خاوەندارێتی:** (46) `dit-īk=a māɫ dir-in` [1:20] و (49) `pišī gwijīn-e dir-ī` [2:44] لە §3.1.3.2 و لاپەڕە 78–79ن؛ دابەشکردن و glossی سەرچاوە بۆ INDF و DRCT لە وانەدا پارێزراون. ئەم نموونانە بەڵگەی خاوەندارێتیی Harsiniن.
- **Present Subjunctiveی ناڕێکخراو:** سەرچاوە لە §3.13.6.2، لاپەڕە 166، دەڵێت بنەڕەتی ڕابردوو + کۆپولای پەیوەستی ڕابردوو؛ فۆرمەکان لە Pluperfect جیا ناکرێنەوە. نەفییەکە بە `na-` دروست دەبێت و دەنگی سەرەتاییی /d/ دەگۆڕێت/دەسڕێتەوە؛ خشتەی `n(y)āšt-` بە دروستی وەک فۆرمی سەرچاوە پارێزراوە. **چاکسازی:** ئەم ڕوونکردنەوەیە بۆ وانە زیاد کرا و ئاماژەی سەرچاوە بە لاپەڕە و بەشە وردەکان نوێ کرایەوە.
- **پێکهاتەی بەردەوام:** نموونەکانی (383) و (384) وەک بەکارهێنانی یاریدەدەری dir- لەگەڵ کرداری سەرەکی جیا کراونەتەوە لە واتای خاوەندارێتی؛ نموونەی (386) بە دروستی وەک نموونەی Fattah (2000:505) نیشان دراوە، نەک بەڵگەی ڕاستەوخۆی کۆرپەسی Harsin. بەشی سەرچاوە §3.13.12، لاپەڕە 189–190ە.
- **سنووری بەڵگە:** دەقی searchableی PDF بەراورد کرا؛ وێنەی لاپەڕە چاپکراوەکان، گوێگرتن بە WAV بۆ [1:20]، [2:44]، [6:179] و [2:61]، پشکنینی دەقی تەواوی دەوروبەری نموونەکانی 383–386، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی هێشتا ئەنجام نەدراون. وانە هێشتا ڕەشنووسە و بڵاوکردنەوەی پەسەند نەکراوە.
- SHAی نوێی وانە: `1c0903ffef69d62b5d32e6f3fc3325f1eaec7410`؛ کۆمیتی چاکسازی: `1ce8d494882bcc0faa8f07eb856d5a35cb65f249`.


## §160 — پشکنینی سەرچاوەییی وانەی ٢١: فۆرمە بوونییەکانی hā- و ha-
- پەڕگە: `laki/learner-drafts/Course2_Lesson21_Harsini_Existential_Forms_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §3.13.11.3، لاپەڕە چاپکراوەکانی 187–188؛ بۆ جیاکردنەوەی `bīn`، §3.13.11.2، لاپەڕەکانی 181–186. دەقی searchableی PDF و نموونەکانی (378)–(382) بەراورد کران.
- **hā-ی شوێنی:** سەرچاوە فۆرمەکانی `hām, hāy(t), hā, hāym(in), hāytin, hān` پشتڕاست دەکات؛ دەربڕینی شوێن بە شێوەی یاسایی ناچاری دوای کردار دێت. نموونەکانی (378)–(380) و corpus locator ـەکانی [6:28]، [2:42]، [2:75] لە وانەدا بە شێوەی دروست هاتوون.
- **ha-ی بوونی گشتی/«لەوێ بوون»:** سەرچاوە فۆرمەکانی `ham/hasim, hey(t), has, heym(in), heytin, han` دەدات؛ `hasim` تەنیا یەک جار [6:170] تۆمار کراوە و سەرچاوە بەڵگەکە بەس نازانێت بۆ سەلماندنی زنجیرەیەکی بەرهەمهێنەری `has-`. وانە ئەم سنوورە بە دروستی دەپارێزێت و نموونەکە بە «من لێرە دەبم» وەک وەرگێڕانی سەرچاوە دەناسێنێت.
- **چاکسازیی زاراوە:** سەرچاوە بە ڕوونی دەڵێت هاوتای نەفیی هەردوو زنجیرەی `hā-` و `ha-` «negative Present copula» ـە. لە دەقی وانەدا زاراوەی هەڵەی «هاوەڵکاریی ئێستای نەفی» لە هەموو 3 شوێنەکەدا بە «کۆپولای ئێستای نەفی» گۆڕدرا؛ ئەمە چاکسازیی زاراوەییە، نەک گۆڕینی فۆرمە زمانییەکان.
- **جیاوازی لە bīn و dir-:** بۆ کات و شێوەکانی دیکە، سەرچاوە `bīn` لەگەڵ دەربڕینی شوێن بەکاردەهێنێت؛ دەربڕینی شوێن دەتوانێت پێش یان دوای کردار بێت و پێشکردار زۆرجار پەسەندە. `dir-` کرداری خاوەندارێتییە و نابێت لەگەڵ `hā-/ha-` تێکەڵ بکرێت. ئەم جیاوازییە لە وانەدا هەیە.
- **سنووری بەڵگە:** دەقی searchableی بەشی 3.13.11.3 بەراورد کرا؛ وێنەی لاپەڕە چاپکراوەکانی 187–188، گوێگرتن بە WAV بۆ [6:28]، [2:42]، [2:75] و [6:170]، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی هێشتا ئەنجام نەدراون. وانە ڕەشنووسە و بڵاوکردنەوەی پەسەند نەکراوە.
- SHAی نوێی وانە: `2b8e983a43f91347a8851984e2531100124d7fd3`؛ کۆمیتی چاکسازی: `1d809720fc25e69fd10c35a1c5da9d8ca4a2de5f`.


## §161 — پشکنینی سەرچاوەییی وانەی ٢٠: ڕابردووی تەواو و ڕابردووی پێشتر
- پەڕگە: `laki/learner-drafts/Course2_Lesson20_Harsini_Perfect_and_Pluperfect_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §§3.13.8.1–3.13.8.2، لاپەڕە چاپکراوەکانی 173–176؛ خشتەی کۆتاییی کەسیی ڕابردوو (Table 14، ل.161). دەقی searchableی PDF و فۆرمەکانی خشتەکان و نموونەکانی (349)، (351)–(353) بەراورد کران.
- **ڕابردووی تەواو:** PST stem + کۆتایی کەسیی ڕابردوو + 3SG Present clitic copula؛ فۆرمەکانی خشتەی پێنج کردارەکە لە هەموو شەش کەسدا لەگەڵ سەرچاوە دەگونجێن. لە 3SG، /ī/ لەنێوان PST stemی کۆتایی بە هاوڕێدا و کۆپولای ئێستادا دەردەکەوێت؛ سەرچاوە ئەم دەنگە بە `NA` نیشان دەدات و سروشتی مۆرفۆلۆژییەکەی نادڵنیایە. /s/ی کۆپولای 3SG تەنیا لە کاتی زیادبوونی پاشگری دیکەدا دەردەکەوێت؛ نموونەی (349) `dī-m=as=e` [2:106] ئەمە پشتڕاست دەکات.
- **واتای ڕابردووی تەواو:** سەرچاوە دەڵێت لە Harsin ئەم پێکهاتەیە زۆرجار بۆ ڕووداوە ڕابردووەکان بەکاردێت و بە تایبەتی کاتێک کاتی ڕووداو دیاری نەکراوە بەسەر Preterite پەسەندە. دەقی وانە ئەم خاڵە بە «زۆرجار» و بە سنووری هارسین دەڵێت، نەک وەک یاسایەکی گشتی بۆ هەموو لەکی.
- **ڕابردووی پێشتر:** PST stem + کۆپولای پەیوەستی ڕابردوو بە کەس؛ فۆرمەکانی خشتە (ل.175) وەک سەرچاوە پارێزراون. بەکارهێنانی کاتییەکە ڕووداوێک لە پێش خاڵێکی ڕابردووی Preterite دادەنێت. نموونەی (351) لە Fattah (2000:379) وەرگیراوە و لە وانەدا بەڵگەی ڕاستەوخۆی کۆرپەسی هارسین نیشان نەدراوە؛ نموونەی (352) [laki_conv_1, 31:19–31:21] بەڵگەی کۆرپەسی هارسینە.
- **واتای خوازراو لە کۆنتێکستدا:** لە نموونەی (353) [6:166]، Pluperfect لە protasisی مەرجیدا وەرگێڕانی نزیک بە Past Subjunctive دەگرێت؛ سەرچاوە شیکردنەوەی مۆرفۆلۆژیی Pluperfect دەپارێزێت. وانە بە دروستی واتای کۆنتێکستی لە مۆرفۆلۆژی جیا دەکاتەوە.
- **ئەنجامی پشکنین:** لە پشکنینی دەقی searchableدا هەڵەیەکی ڕوونی فۆرم/خشتە نەدۆزرایەوە؛ دەقی وانە نەگۆڕدرا. SHAی وانە: `3dab918374494fe4af56b088973a46566bc37143`.
- **سنووری پشکنین:** وێنەی خشتە و لاپەڕە چاپکراوەکانی 173–176، گوێگرتن بە نموونەی (349)، (352)، (353)، بەراوردی وردی transcript لەگەڵ دەنگ، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی هێشتا ئەنجام نەدراون. وانە ڕەشنووسە و بڵاوکردنەوەی پەسەند نەکراوە.


## §162 — پشکنینی سەرچاوەییی وانەی ١٩: ڕابردووی سادە و ڕابردووی بەردەوام
- پەڕگە: `laki/learner-drafts/Course2_Lesson19_Harsini_Preterite_and_Imperfect_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §§3.13.7.1–3.13.7.2، لاپەڕە چاپکراوەکانی 169–171؛ خشتەی 14؛ نموونەکانی (342)–(347).
- **ڕابردووی سادە:** PST stem + personal endings. لە خشتەی سەرچاوەدا 1SGی `nīšt-` بە شێوەی `ništim` (بزوێنی کورت) نووسراوە؛ ڕەشنووسی وانە بە هەڵە `nīštim`ی هەبوو. چاککرا بۆ `ništim`. فۆرمەکانی تری خشتە، لەوانە `dām`, `dāy(t)`, `dāym(in)` و کۆتاییە کەوانەییەکان، لەگەڵ سەرچاوە بەراورد کران.
- نەفیی Preterite بە `na-` دروست دەبێت؛ نموونەی (342) `na-zānis-im` [4:158]. لە پێش PST stemە دەستپێکەکانی /b,d,h,w,y/دا گۆڕانی دەنگی دەتوانێت ڕووبدات. سەرچاوە دەڵێت لە Harsini بۆ ڕووداوی ڕابردوو کە کاتی وردی دیاری نەکراوە، Present Perfect زۆرجار بەسەر Preterite پەسەندە؛ هەروەها Preterite هەندێک جار بۆ ڕووداوی لە ئێستا تەواوبوو یان داهاتووی نزیک بەکاردێت.
- **Imperfect:** modal prefix `(=a) ma-` + PST stem + personal endings. خشتەی شەش کەس و پێنج کردار بەراورد کرا؛ فۆرمەکانی `manīštim`, `makirdim`, `meyām`, `mātim`, `meyāštim` و هەموو ڕیزەکانی دیکە لەگەڵ سەرچاوە دەگونجێن.
- **چاکسازیی گرنگی =a:** لە وانەدا `=a` بە هەڵە وەک نیشانەی ئاماژەیی `DEM` ناسێنرابوو و بوونی بە پێویست لە هەموو ڕستەی ئەرێنی ڕابردووی بەردەوامدا باس کرابوو. سەرچاوە لە نموونەکانی (346)–(347) `töwirg=a` / `tōwīrg=a` بە `IND` گڵۆس دەکات؛ لە نموونەی (344) `āw=a` بە `DEM` گڵۆس کراوە. وانە نوێکرایەوە بۆ جیاکردنەوەی ئەم دوو گڵۆسە و نەکردنی گشتاندنی نادروست.
- **ناوگری -ā-:** Fattah (2000:376, 378) بۆ PST stemە کۆتایی بە /ī/ یان /y/ دووچاکسازیی ma- و -ā- باس دەکات؛ نموونەی (345) `ma-rasy-ā-m` لە Fattahە. نموونەی (346) `töwirg=a ma-wāry-ā-ø` لە کۆرپەسی هارسینە، بەڵام سەرچاوە ڕوون دەکاتەوە کە /ā/ لەوانەیە نیشانەی Imperfect، پارچەکرداری `=ā`، هاوار یان بەشێک لە بنەڕەت بێت. وانە ئەم نادڵنیاییەی پاراستووە و بە یاسایەکی دڵنیا گشتی ناڵێت.
- **واتا:** Imperfect ڕووداوێک لە ماوەی خۆیدا، بەردەوام، درێژخایەن یان عادەتی لە ڕابردوودا دەردەبڕێت. ئەم پێکهاتەیە بە تایبەتی بۆ گروپی Laki-Kermānšāhi دیاریکراوە؛ نابێت بۆ هەموو شێوەزارەکانی لەکی یان Southern Kurdish گشتاندن بکرێت.
- **ئەنجامی پشکنین:** دوو چاکسازی لە وانەدا جێبەجێ کران: `ništim` و ڕوونکردنەوەی `=a`/`IND` بەرامبەر `DEM`. کۆمیت وانە: `4f499f626d4f8da97769c804d62b6d3e53a1fcde`؛ SHAی وانە دوای fetch-back: `34e2cdf446f91f939a9e5c3b167f7348b8bb2721`.
- **سنووری پشکنین:** وێنەی لاپەڕە چاپکراوەکان، گوێگرتن بە دەنگی نموونەکانی (342)–(347)، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی کۆتاییی سۆرانی هێشتا ماون. وانە ڕەشنووسە؛ بڵاوکردنەوە پەسەند نەکراوە.


## §163 — پشکنینی سەرچاوەییی وانەی ١٨: بکەری ناوی و بەشداربووی ڕابردوو
- پەڕگە: `laki/learner-drafts/Course2_Lesson18_Harsini_Infinitive_and_Past_Participle_Learner_Draft_2026-12-21.md`؛ Belelli (2021) §§3.13.9.1–3.13.9.2، لاپەڕە چاپکراوەکانی 176–177؛ نموونەکانی (354)–(355). بۆ بنەڕەتی ڕابردوو §3.13.1، p.145؛ بۆ بەکارهێنانی Infinitive لە ڕستەی مەبەست §3.14.2.3.
- **Infinitive:** بنەڕەتی ڕابردوو + `-(i)n`؛ بزوێنی پاشگر تەنیا دوای بنەڕەتە کۆتاییەکانی بە بێدەنگ دەردەکەوێت. وەک verbal noun، دەتوانێت پاشگرە ناوییەکان و جێناوی بەستراوی خاوەندارێتی وەربگرێت، و ئەرکی subject/direct object/indirect object هەبێت؛ هەروەها complements وەردەگرێت. نموونەی (354) `āyl āwird-in za(h)mat=a` لە Fattah (2000:513) وەرگیراوە، نەک لە کۆرپەسی ڕاستەوخۆی هارسین؛ وانە ئەم جیاوازییەی بە دروستی تۆمار کردووە.
- **Past Participle:** دوای PST stemی کۆتایی بە consonant، `-ī/-e`; دوای `/y/`، `-ā`; دوای vowel، suffix صفر و هاوشێوەی bare PST stem. بەکارهێنانی سەرەکی adjective، هەندێک جار noun؛ دەتوانێت complement وەربگرێت. سەرچاوە دەڵێت لە کۆرپەسی بەردەستدا frequency کەمە.
- **چاکسازیی زاراوە:** دەقی سەرەتاییی وانە نموونەی (355) بە «بەشداربووی ئێستا» ڕوون کردبووەوە؛ سەرچاوە بە وردی دەڵێت Past Participle لەو نموونەیەدا بە واتای `Present Gerund` (وەک epithet) بەکاردێت. دەق چاککرا بۆ «بکەری ناوی ئێستا» تا ئەم جیاوازییە بپارێزرێت. هەروەها `non-finite (nominal) forms` بە «فۆرمی ناتەواوی (ناوی) کردار» ڕوونتر کرا و ئاماژەی §3.14.2.3 بۆ Infinitiveی مەبەست زیاد کرا.
- **نموونەی (355):** `a xanī gwiɫ=a dam=e=a m-āy` [4:179]؛ `gwiɫ` بە `laugh.PST.PTCP` گڵۆس کراوە. لە نموونەکەدا `=a`ی دوای `gwiɫ` بە `DRCT` و `=a`ی کۆتایی بە `IND` گڵۆس کراون؛ ئەم دوو نیشانەی هاوشێوە نابێت یەکسان بکرێن. وانە فۆرمی سەرچاوەی پاراستووە.
- **ئەنجامی پشکنین:** دوو ڕوونکردنەوەی زاراوەیی و ئاماژەی سەرچاوە جێبەجێ کرا؛ فۆرم و نموونەکان بەراورد کران و هەڵەیەکی ڕوونی مۆرفۆلۆژی لە خشتەدا نەدۆزرایەوە. کۆمیت: `1ba910bcd1eb0ea069ade69a0ff6f0ed71635738`؛ SHAی وانە دوای fetch-back: `39dd44e951f9f2dc1260ab6f8f9bff3fbc13e93e`.
- **سنووری پشکنین:** وێنەی لاپەڕە چاپکراوەکان، گوێگرتن بە نموونەی [4:179] و بەراوردی transcript بە دەنگ، پەسەندکردنی قسەکەری هەرسین و پێداچوونەوەی سۆرانی ماون. وانە ڕەشنووسە و بڵاوکردنەوە پەسەند نەکراوە.


## 2026-12-22 — پاشکۆی یەکگرتووی هەموو کاری دوو کۆرسی لەکی

پاشکۆی ئارشیفیی یەکگرتوو دروست کرا و تێیدا لیستی ناوی هەموو پەڕگەکانی دوو بوخچەی کاری لە لقەی کاردا تۆمار کرا: ٦٠ پەڕگەی `learner-drafts` و ٦٤ پەڕگەی `research-drafts`، کۆی گشتی ١٢٤ پەڕگە. پاشکۆکە هەروەها بەڵگەنامە ئارشیفییەکانی PR 144 و PR 151 و پەڕگەکانی Research Log/Archive/Appendicesی پێشوو لەگەڵ سنووری دۆخیان جیا دەکاتەوە.

پەڕگەی پاشکۆ: `Laki_All_Work_Archive_Supplement_v0_1_2026-12-22.md`.

**تێبینی:** ئەم پاشکۆیە تۆماری ئارشیف و دۆخی پەڕگەکانە؛ بە مانای تەواوبوون یان بڵاوکردنەوەی هیچ‌کام لە دوو کۆرسەکە نییە.


## تۆماری زیادکراوی پشکنین — 2026-12-22 (وانەکانی ٣٩–٤٠)

- وانەی ٣٩: پشکنینی دەقی سەرچاوە بەراوردی نموونەکانی (30)–(38) پشتڕاست کرد؛ لە نموونەی (33)دا `kalā` بۆ `kalá` چاک کرا. وانە SHA: `bb267e03229bd46da082e36b1507f91339c9790d`؛ ڕاپۆرت SHA: `bbc55fa404a35c53fd7d140e2064385880a1cd9e`.
- وانەی ٤٠: پشکنینی دووبارەی ڕەشنووس و وەڵامەکان؛ چاکسازیی فۆرمی نوێ نەدۆزرایەوە. وانە SHA: `958057c032b813df54ff4088bbb4aa48dd3e0667`؛ ڕاپۆرت SHA: `c53d43c6514ab1894e6ed496945c9041e99ecc95`.
- پشکنینی وێنە، دەنگ، قسەکەری هەرسین، پێداچوونەوەی سۆرانی و پەسەندی بڵاوکردنەوە بۆ هەردوو وانە هێشتا ماون. ئەم تۆمارە بەڵگەی بڵاوکردنەوە نییە.
