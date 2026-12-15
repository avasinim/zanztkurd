# Avasin Laki — two-course completion plan

**Date:** 2026-12-15  
**User-confirmed scope:** Complete both courses: Course 1, ڕێنووسی سەرەتاییی لەکی; and Course 2, ڕێزمان و مۆرفۆلۆژیی لەکی.  
**Branch:** feat/avasin-laki-pathway-activation-2026-12-12  
**Release:** HOLD. No live lesson registration, merge or production deployment.

## Mandatory format for every completed lesson
- Full learner-facing prose in verified Laki, with the target variety explicitly labelled.
- Learning outcomes, prerequisites, source-backed explanation, worked examples, guided and independent exercises, recap, quiz and separate teacher answer key/rubric.
- Exact source transcription, gloss, translation, dialect attribution, source locator and uncertainty kept distinct.
- End references in Avasin Academic Reference Style: complete bibliography, verified DOI/URL, exact chapter/section/page, source limitations.
- Exact final credit: **گردەکۆ و کۆکردنەوە: سابیر ژاکاو**.
- Preserve all Avasin orthography rules, including U+200C half-space and the user's specified ی/و handling.

## Course 1 — ڕێنووسی سەرەتاییی لەکی

### Evidence already in the branch
- A historical inventory of 25 preparatory topic families exists; exact lesson-by-lesson mapping and verbatim learner texts are not recovered.
- Nine Harsini teacher-facing pilots cover: phoneme/selected vowel contrasts; vowel inventory; consonants; syllable structure; short /i/ deletion; vowel coalescence; /n/ insertion or retention; stress; and /t/ in an imperative environment.
- Belelli (2021), Chapter 2, provides a Harsini source track. Kuhdasht evidence is separate and cannot fill Harsini gaps.
- Fifteen Qāmūs Lak wa Lor (1978) checkpoints map alphabetic section boundaries. They do not yet establish row-level lexical transcription or dialect attribution.

### Completion tasks
1. Recover original Course 1 lesson texts and sequence; until then do not turn the 25-topic inventory into invented numbered lessons.
2. Build the orthographic core: grapheme inventory, sound-letter relations, vowel/consonant representation, word boundaries, half-space, punctuation and spelling conventions. Mark every rule as source-attested, corpus-attested, user-approved Avasin proposal, or unresolved.
3. Turn the nine phonology pilots into complete teaching dossiers with exact source locators, page-image status, corpus/audio status and Harsini labels.
4. Continue dictionary transcription only where the scan and dialect attribution support it; never promote OCR guesses to verified Laki entries.
5. Build exercises and quizzes only after the taught content is fixed; maintain a separate teacher key.
6. Audio remains unverified until individual tokens are checked against the supplied recording; retain genre/performance limitations.

### Open blockers
Original learner prose and canonical mapping are missing; the received MP3 has no verified transcript, IPA, token alignment or dialect attribution; learner-facing Laki language review remains outstanding.

## Course 2 — ڕێزمان و مۆرفۆلۆژیی لەکی

### Evidence already in the branch
A proposed 24-theme syllabus and source audits cover noun morphology; adjectives/comparison; independent and bound pronouns; demonstratives; interrogatives/indefinites; numerals/classifiers; adverbs/discourse particles; adpositions; conjunctions; verbal stems; stem alternations, causatives and passives; personal endings; tense/aspect; mood/modality; negation; copula/existentials; non-finite forms; progressive periphrasis; word formation; reduplication/compounding; and clause structure.

The Harsini word-formation package has V4.11 lesson draft, glossary, adaptation maps, assessment bank and student copy. Q1–Q18 now total 26 points. Q13–Q18 remain proposed pending independent teacher review and pilot.

### Completion tasks
1. Preserve and resolve the historical 35–40 sequence conflict; appendix topic indexes corroborate some families but do not prove canonical numbering. Do not silently renumber.
2. Convert each source audit into a complete Laki learner lesson through a controlled adaptation map. Unverified Laki terms/sentences remain marked for review, not invented.
3. Finish focused research gaps: complex predicates/verbal particles, word order, conversion, and source-sensitive verbal paradigms.
4. Check paradigms and examples against page images; distinguish direct corpus evidence from elicitation, secondary citations and forms unattested in the sample.
5. For each lesson, build student quiz, separate teacher key, answerability check and scoring rubric.
6. Keep lessons 671–695 as a supplementary nominal-derivation strand until canonical IDs are recovered.

### Open blockers
Original full texts for Course 2 lessons 1–19 and 26–34 were not recovered; 35–40 conflict remains; current audits are mostly Sorani teacher notes, not learner-facing Laki; some page images, corpus tokens and paradigms need verification.

## Shared completion gates

| Gate | Acceptance condition |
|---|---|
| G1 Sequence | Scope and placement reconciled; otherwise retain as unnumbered module |
| G2 Evidence | Exact source, transcription, gloss, translation, locator and limits |
| G3 Language | Full Laki learner text with variety label and independent language review |
| G4 Teaching | Outcomes, prerequisites, explanation, examples, practice and recap |
| G5 Assessment | Student quiz, teacher key, rubric and content alignment |
| G6 Avasin style | Orthography, references and exact credit line |
| G7 Technical | Learner page, accessibility, progression metadata and tested navigation |
| G8 Release | Explicit user approval before merge/deployment |

## Work order
1. Maintain separate Course 1 and Course 2 inventories and evidence registers.
2. Course 1: complete alphabet/orthography evidence dossier and structure; then convert phonology pilots without conflating varieties.
3. Course 2: prioritize nominal morphology and word formation; then pronouns, numerals, verbal morphology and syntax.
4. Add quizzes only after lesson content stabilizes; test teacher keys and scoring.
5. Integrate only lessons that pass every gate.

## Change controls
- Do not modify `main`, merge PR #144, or change production data without explicit final approval.
- Do not add incomplete pages to `lessons/index.json`.
- Never invent missing texts, lexical items, dialect assignments, citations, page numbers or audio verification.
- Research audits and Sorani scaffolds are not completed learner lessons.
- Archive every few work units and verify each changed file by reading it back.

## Baseline status
- Course 1: 25 topic-family inventory; nine Harsini teacher-facing pilots; original learner texts/sequence missing.
- Course 2: 24-theme proposal and extensive source audits; canonical numbering unresolved; learner-facing Laki texts incomplete.
- Harsini Word Formation: V4.11 and Q1–Q18 assessment package; teacher review/pilot and Laki learner-text approval remain open.
