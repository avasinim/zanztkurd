# Laki Courses — Consolidated Readiness and Activation Gate Review

**Date:** 2026-12-30  
**Branch:** `audit/laki-course1-topic20-24-review-2026-12-30`  
**Scope:** Read-only review of the current course manifest, runtime candidate, and Course 1 syllabus inventory. This archive is a readiness/status record; it does not publish or activate either course.

## 1. Canonical inventory
The fetched `laki/course-content-manifest.json` has blob SHA `9e9945f49e5e050a13c2592e594904e29fab90ac` and declares:
- Course 1 `laki-course-1`: 9 numbered learner drafts.
- Course 2 `laki-course-2`: 40 numbered learner drafts.
- All 49 numbered entries are `public_sorani_draft`.
- Every `runtimeCourseId` and `runtimeLessonKey` is null.
- Manifest status is `content_inventory_only_not_runtime_activation`.

## 2. Course 1 readiness
The existing nine numbered lessons primarily cover Harsin phonology:
1. sound/letter/phoneme/grapheme;
2. Harsin vowels;
3. Harsin consonants;
4. Harsin syllable structure;
5. short /i/ deletion;
6. conditioned sound changes and vowel coalescence;
7. /n/ insertion and retention;
8. word stress;
9. /t/ and /a/ in imperative/clitic contexts.

The Course 1 syllabus coverage review (blob SHA `aae123c69cff0a653b13794b0cfd6b2d3ce732d6`) finds that these nine lessons do not constitute a complete basic Laki orthography course. A learner-facing orthography sequence still needs explicit planning and sourced lessons for grapheme inventory/letter values, spelling conventions, word boundaries and spacing, half-space/compound writing, punctuation/editorial conventions where appropriate, transcription/loanwords, and guided reading/writing.

Supplementary materials must not be counted as approved numbered lessons without a deliberate syllabus decision. The runtime candidate's Course 1 gate remains `course1_syllabus_incomplete_disclosure_required`.

**Disposition:** Do not label Course 1 as a complete introductory orthography course. Either complete the orthography syllabus or explicitly rename/reframe the existing nine lessons as a Harsin phonology module before publication.

## 3. Course 2 readiness
The manifest contains 40 numbered Sorani learner drafts. Lessons 33–40 have individual textual/evidence editorial review records on this branch, including the newly read-back-verified Lesson 40 archive. This does not imply all 40 lessons have equivalent source-image verification, audio review, or dialect-speaker approval.

The Course 2 gate remains `sorani_draft_and_source_provenance_review`. Each lesson must retain its actual evidence level; do not imply printed-page image inspection, audio listening, or Harsin-speaker approval where those actions have not occurred. The Sorani learner text can proceed without waiting for unavailable audio, but the missing evidence must remain disclosed.

**Disposition:** Course 2 has a complete numbered draft inventory (40/40), not a completed runtime course. Consolidate per-lesson review records, identify any lessons whose evidence status is weaker or incomplete, and complete a final consistency/provenance pass before runtime mapping.

## 4. Runtime integration candidate
The fetched `laki/runtime-integration-candidate.json` has blob SHA `dac00e833b139d1ee2e4fcffcd7f724b384523c9` and status `proposal_only_not_active`.

Its proposed contract maps Markdown source to `public.lesson_content`, keyed by `lesson_key`, with `course_id` as course FK and `content_html` as rendered content. Candidate keys are:
- `laki-course-1-lesson-{NN}.html` for 9 Course 1 drafts.
- `laki-course-2-lesson-{NN}.html` for 40 Course 2 drafts.

These IDs/keys are not active. The candidate itself requires a reviewed Supabase migration and runtime registry change to be merged and deployed. Public assessment JSON/answer keys are retired; browser-side assessment and client-side scoring remain prohibited. Any future scored assessment requires private server-only answer keys, authenticated enrollment checks, and server-authoritative scoring.

## 5. Safety and deployment constraints
- No Supabase writes, course registrations, learner record changes, or assessment writes were performed in this review.
- No migration was applied, repaired, replayed, or pushed.
- No main-branch changes or Pages deployment were performed.
- Do not activate Course 1 without the syllabus disclosure/coverage decision.
- Do not activate Course 2 until source provenance and draft status have been reviewed and the runtime integration has been independently checked.
- Do not use learner-facing draft HTML as an authorization or scoring boundary.

## 6. Ordered remaining work
1. **Course 1 decision:** finalize the course title/scope and approve a sourced orthography syllabus map; distinguish the nine Harsin phonology lessons from orthography instruction.
2. **Course 2 evidence consolidation:** compare all 40 lesson records against a single evidence matrix; flag page-image/audio/speaker-review gaps without blocking the Sorani text track.
3. **Cross-course editorial QA:** check titles, lesson numbering, source citations/locators, dialect labels, source-form/segmentation/gloss/translation structure, half-space and Avasin spelling conventions, and duplicate/missing headings.
4. **Runtime engineering review:** reconcile production/test Supabase migration histories and current schema before authoring any migration; inspect registry/rendering routes and access controls.
5. **Protected runtime implementation:** only after review, create a minimal reversible migration and registry change, preserve all learner data, and keep assessments disabled unless server-side security is complete.
6. **Preview and acceptance:** generate deterministic HTML with provenance, test on a non-production preview, verify navigation/accessibility/mobile/print rendering, and obtain explicit editorial approval.
7. **Deployment:** only after acceptance, merge through the normal reviewed path and verify Pages/runtime deployment.

## 7. Final status
- Course 1: 9 numbered drafts; syllabus incomplete for a course titled basic Laki orthography; not runtime-active.
- Course 2: 40 numbered Sorani drafts; evidence/provenance and runtime gates remain; not runtime-active.
- Both courses: manifest and runtime candidate are inventory/proposal artifacts, not activation records.

**Conclusion:** The immediate deliverable is a truthful, reviewable content package. Activation is a separate engineering and editorial milestone and must not be claimed until the runtime registry, database rows, deployed application, and learner-facing access have all been verified.
