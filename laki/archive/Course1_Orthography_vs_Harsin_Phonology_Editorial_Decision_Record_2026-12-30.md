# Course 1 Editorial Decision Record: Orthography Scope vs Harsin Phonology
Date: 2026-12-30
Branch: audit/laki-course1-topic20-24-review-2026-12-30

## Evidence reviewed
The nine numbered files in `laki/course-content-manifest.json` were fetched from this branch. Their titles and section headings were inspected. Three representative source sections were also read in full around their bibliography/example content:
- Lesson 1: `Course1_Lesson01_Sound_Letter_Phoneme_Learner_Draft_2026-12-21.md`
- Lesson 2: `Course1_Lesson02_Harsin_Vowel_System_Learner_Draft_2026-12-21.md`
- Lesson 3: `Course1_Lesson03_Harsin_Consonant_System_Learner_Draft_2026-12-21.md`

## Findings grounded in the drafts
1. Lesson 1 explicitly distinguishes sound, phoneme, letter and grapheme, and explicitly says no Laki-specific alphabet or grapheme inventory is approved in that lesson. Its general phonology concepts are supported by general phonology/reading sources; the draft explicitly warns those sources do not establish Laki-specific spelling.
2. Lesson 2 documents a Harsin vowel inventory with Belelli (2021, §2.2.2, p.58), while explicitly distinguishing Harsin from Kuhdasht and from a broader Laki report whose dialect/method basis is not resolved in the cited abstract.
3. Lesson 3 documents Harsin consonant contrasts with Belelli (2021, §2.1.2, pp.48–49), but retains secondary/uncertain phoneme status for some segments. The draft itself warns that phonetic variation alone does not establish a new phoneme.
4. Lessons 4–9 cover syllable structure, short /i/ deletion, conditioned sound change/vowel coalescence, /n/ insertion/retention, stress, and /t/ and /a/ in imperative/clitic contexts. These are phonological description topics, not a complete orthography sequence.
5. The manifest lists nine Course 1 drafts and marks all as `public_sorani_draft`; runtime IDs remain null. The runtime candidate retains `course1_syllabus_incomplete_disclosure_required`.

## Editorial decision required (not silently made)
The current nine lessons should be presented as a Harsin phonology module or submodule unless and until a complete Laki orthography syllabus is sourced and authored. They should not be described as a complete introductory spelling course.

Two safe pathways:
- Path A: retain the existing nine lessons as a clearly labelled Harsin phonology module and add a separately planned, evidence-based basic orthography sequence.
- Path B: rename/reframe the existing course to accurately describe its Harsin phonology scope, and create a separate orthography course later.

This record does not choose Path A or B on the user's behalf.

## Required evidence before authoring orthography rules
For each proposed rule or grapheme, require:
- an identified orthography standard or an explicit statement that the standard is still proposed;
- source title, edition, page/section, and exact source form;
- a clear distinction between phoneme, phonetic realization, grapheme, and transcription convention;
- dialect scope and any competing variants;
- examples with source-form transcription, morphological segmentation, word-by-word meaning, and linguistic analysis where relevant;
- explicit confidence/provenance and unresolved issues.

Do not infer an Avasin letter inventory from the Harsin phoneme inventory, and do not invent spelling rules from the Kurdish script generally.

## Non-actions
No lesson content, manifest, runtime candidate, main branch, Supabase schema/data, learner records, Pages deployment, or production activation was changed. This is an editorial evidence record only.
