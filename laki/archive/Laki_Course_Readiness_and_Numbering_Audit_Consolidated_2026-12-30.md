# Laki Course Readiness and Numbering Audit — Consolidated Snapshot
Date: 2026-12-30
Branch: audit/laki-course1-topic20-24-review-2026-12-30

## Verified inventory
The branch manifest `laki/course-content-manifest.json` was fetched and parsed.
- Course 1 (`laki-course-1`): 9 numbered Sorani learner drafts.
- Course 2 (`laki-course-2`): 40 numbered Sorani learner drafts.
- All 49 entries are marked `public_sorani_draft`.
- Every `runtimeCourseId` and `runtimeLessonKey` is null.
- Manifest status: `content_inventory_only_not_runtime_activation`.

## Course 2 structural review
All lessons 1–40 have been included in the sequential heading/structure review workflow across batches 1–5, 6–10, 11–15, 16–20, 21–25, 26–30, 31–35, and 36–40. Numbering-only changes were made where a clear sequential repair was supported by the document. Each batch has its own dated archive record. This is a structural pass, not a certification that the linguistic content, examples, or source evidence of all 40 lessons are academically approved.

## Important content/evidence issues still requiring review
- Some Harsin examples rely on indirect citations or incomplete audio/print locators; do not upgrade these to direct corpus evidence without checking the original source.
- Lesson 7: repeated locator and incomplete example issues remain; WAV and print pages require verification.
- Lesson 8: printed and digital source variants must remain distinct; WAV locators require listening verification.
- Lesson 10: locator and segmentation questions remain.
- Lessons 39–40: ambiguous `=a` functions and suffix allomorph distribution require careful source-bound treatment; do not overgeneralize.
- The 40-draft thematic crosswalk and course-level content harmonization still require a final editorial pass, including gaps in word order/subordinate clauses, dialect comparison, and integrated revision exercises.
- The sequence/numbering audits did not reorder sections where source lists or cross-links precede final-task headings; those cases need editorial decisions, not silent automated changes.

## Course 1 readiness
The manifest lists 9 numbered drafts. These are predominantly Harsin phonology-focused materials and do not constitute a complete basic Laki orthography syllabus. The runtime candidate explicitly retains the gate `course1_syllabus_incomplete_disclosure_required`. Supplementary methodology topics must not be counted as numbered syllabus lessons.

## Runtime and assessment safety
The fetched `laki/runtime-integration-candidate.json` has status `proposal_only_not_active`. It states:
- Candidate IDs/lesson keys are not active until a reviewed Supabase migration and runtime registry change are merged and deployed.
- No enrollment, profile, quiz-result, or learner-progress rows may be created or modified by the mapping.
- Public assessment JSON and answer-key files are retired.
- Assessment runtime remains `disabled_public_keys_retired_server_scoring_not_implemented`.
- Scored assessments require private server-only answer keys, authenticated enrollment checks, and server-authoritative grading.

## Explicit non-completion status
This archive does not claim course completion, academic approval, dialect-speaker approval, audio/print verification, database registration, learner activation, or Pages deployment. No Supabase writes, main-branch changes, learner-record changes, or deployment actions were performed as part of this snapshot.
