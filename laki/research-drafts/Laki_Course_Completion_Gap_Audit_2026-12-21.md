# Avasin Laki — Course Completion Gap Audit

**Snapshot:** 2026-12-21  
**Repository:** `avasinim/zanztkurd`  
**Working branch:** `work/laki-course-completion-2026-12-21`  
**Scope:** Both Laki courses only. This audit does not change the live lesson catalog or publish learner content.

## 1. Verified live-site state

- `laki.html`, `laki-course-1.html`, and `laki-course-2.html` exist on `main`.
- These pages provide the Laki pathway and course previews; they are not the complete learner-facing lesson sequences.
- The live `lessons/index.json` currently catalogs the Kurmanji phonetics/phonology material. It contains no Laki course lesson entries.
- The Laki pathway validator intentionally keeps research drafts out of the live lesson catalog until they are approved.

## 2. Course-by-course status

| Course | Scope | Evidence currently available | What is still required |
|---|---|---|---|
| 1 — `ڕێنووسی سەرەتایی و لەکی` | Basic Laki writing/orthography and supported phonology | Research log v0.3; Harsini phonology addendum; PR 151 records nine teacher-facing pilot drafts, with image/audio review incomplete. | Recover and audit the complete lesson sequence; course 1 lessons 10–34 are not certified, and lessons 26–34 are specifically recorded as unrecovered in the current archive. Convert verified content into learner-facing Laki material; complete examples, sources, exercises, quizzes, and editorial checks. |
| 2 — `ڕێزمان و مۆرفۆلۆجی لەکی` | Nominal morphology, pronouns/clitics, verbal morphology, syntax, and word formation | Research outline and topic coverage notes; Harsini word-formation draft v4.11 is not approved for learner publication; source audits and appendices. | Recover the authoritative lesson sequence and original texts; reconcile numbering conflicts; verify every paradigm/example against the cited source and dialect; create learner-facing lessons, exercises, quizzes, and answer keys. |

## 3. Source and evidence constraints

1. Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, is a primary descriptive source for **Harsini**, not a universal template for every Laki variety.
2. Belelli's Harsini corpus contains seven recorded texts. Audio and speaker-level review remain necessary before treating corpus examples as fully checked teaching material.
3. The source's research transcription must be distinguished from Avasin's proposed teaching orthography. Source forms must not be silently normalized.
4. Preserve the source form, morphological segmentation, word-by-word gloss, translation, dialect label, page/example reference, and linguistic analysis as separate fields.
5. Harsini-specific facts must remain labelled Harsini unless comparative evidence supports a broader statement.
6. The v1.6 appendix corrects the earlier A-past interpretation: do not assign A-past indexing to Harsini based on Kakavandi data.

## 4. Numbering and archive risks

- The 2026-12-06 continuation checkpoint records a conflict in the numbering/content assigned to lessons 35–40 across earlier project records.
- The archive explicitly states that appendices 77–381 are not present as complete verbatim texts in the currently preserved package.
- Lessons 73–77 require line-by-line source verification before reuse.
- Historical chat summaries and topic lists are continuity evidence, not substitutes for the original lesson texts.

## 5. Publication gate

A lesson may enter the live catalog only after all applicable checks pass:

- [ ] Correct course and lesson number confirmed.
- [ ] Learner-facing Laki text exists (not only Sorani research notes).
- [ ] Each linguistic claim and example has a traceable source/page or corpus record.
- [ ] Dialect/variety scope is explicitly labelled.
- [ ] Source transcription, segmentation, gloss, translation, and analysis are checked.
- [ ] Avasin orthography and half-space rules are applied to editorial prose without altering quoted source forms.
- [ ] Exercises, quiz, and answer key align with the lesson.
- [ ] Audio/image assets are reviewed where used.
- [ ] Navigation, progression, accessibility, and browser tests pass.
- [ ] Editorial approval is recorded.

## 6. Immediate next work

1. Recover original course lesson texts and missing appendices from the Library and prior project records; do not reconstruct absent material from memory.
2. Build a lesson-level evidence register for both courses: source, page/record, dialect, draft location, audit status, and missing components.
3. Resolve the lesson 35–40 numbering conflict before assigning subsequent lesson numbers.
4. Complete one fully sourced pilot lesson in each course, then validate the lesson template and assessment pattern before scaling.
5. Add only approved lessons to `lessons/index.json` on a reviewed feature branch. Do not alter `main` or deploy without explicit release approval.

## 7. Status statement

As of this snapshot, the Avasin website has Laki pathway and preview pages, but **neither Laki course is complete as a published learner-facing course**. This file is an evidence-based gap audit, not a declaration of completion.
