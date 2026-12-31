# Laki Protected Runtime Integration — Read-only Source Audit
Date: 2026-12-31
Branch: `audit/laki-course1-topic20-24-review-2026-12-30`
Repository: `avasinim/zanztkurd`

## Scope and safety
This is a repository-source audit of the Laki protected lesson runtime. It compares the current branch's Laki manifest, runtime candidate, browser gate, Laki completion controller, and committed Supabase migration source. It is not a database migration or activation. No Supabase writes, learner-row reads/writes, deployment, main-branch change, or course enrollment was performed.

## Confirmed repository state
- `laki/course-content-manifest.json` has two course inventories: Course 1 has 9 numbered Sorani drafts; Course 2 has 40. All are marked `public_sorani_draft`; every `runtimeCourseId` and `runtimeLessonKey` is null.
- `laki/runtime-integration-candidate.json` explicitly remains `proposal_only_not_active`. Proposed IDs are `laki-course-1` and `laki-course-2`; proposed keys are `laki-course-{1|2}-lesson-{NN}.html`.
- `script.js` recognizes both Laki route patterns, assigns those proposed course IDs, and expects 9/40 lesson keys. It checks authentication, enrollment, and sequential access using the server RPCs.
- The Laki reader at `laki/reader.html` loads Sorani Markdown drafts from the repository. It displays an explicit notice that scored assessment is disabled.
- `laki/laki-runtime.js` delegates completion to `window.markLessonComplete`, which calls the server-authoritative `complete_lesson` RPC; it does not maintain client-side progress.

## Blocking server-side mismatch
The browser routes and candidate manifest are ahead of the database functions:

1. `public.can_read_lesson_content(text,text)` in the committed sequential-access migration `20261123230000_enforce_lesson_completion_prefix.sql` contains branches for the existing phonetics, Kurmanji courses, and Kurdish orthography. It has no Laki course branch and returns false for an unrecognized course ID.
2. `public.complete_lesson(text,text)` in the later committed migration `20261230140400_activate_kelhuri_orthography_12_progress.sql` contains branches for phonetics, Kurmanji, Kelhuri grammar, Kelhuri orthography, and Kurdish orthography. It has no Laki branch and raises `COURSE_NOT_FOUND` for either proposed Laki ID.
3. The same completion function only counts completion for its enumerated course IDs. Even if a course row were inserted alone, Laki completion would still fail.
4. The browser's enrollment check calls `student_has_enrollment(p_course_id)`; there is no Laki course/enrollment registration in the live read-only inventory recorded in the separate Supabase recheck archive.
5. Protected lesson content is loaded from `public.lesson_content` by `lesson_key`, and the SELECT policy depends on owner status or an active/completed enrollment plus `can_read_lesson_content`. The live read-only recheck found no Laki course row or Laki lesson-content row in either production or test.

Therefore the route names in JavaScript do not activate the courses. An ordinary learner cannot be given a working protected course by merely publishing the reader page or adding course rows.

## Additional release constraints
- Course 1's nine numbered drafts are predominantly Harsin phonology, not a complete basic Laki orthography syllabus. Keep the incomplete-syllabus disclosure gate; do not advertise it as a complete introductory orthography course.
- Course 2 has 40 Sorani learner drafts, but each lesson still needs source/provenance and editorial review appropriate to its content before protected publication.
- Public assessment JSON/answer keys remain retired. Scored assessment must remain disabled until server-only answer keys and authenticated server-authoritative scoring are designed and tested.
- Harsin, Kuhdasht, Delfan, and Holeylan evidence must not be conflated. No speaker approval or audio validation is implied by this audit.
- The production and test migration histories were found to differ in the prior read-only recheck. Do not apply, repair, reset, or push migrations until the exact remote migration state and local source history are reconciled.

## Required implementation sequence before activation
1. Prepare a reviewed migration that registers only the approved course IDs and lesson counts, and adds explicit 9-lesson and 40-lesson ordering to both `can_read_lesson_content` and `complete_lesson`. Preserve owner/enrollment/verification rules, prefix completion, and completion-count semantics.
2. Validate all proposed keys against the manifest and generated protected shells; ensure each content row uses the exact expected `lesson_key`, `course_id`, and `content_html`.
3. Validate the migration against both environments' actual schema and migration histories. Do not blindly replay a migration or use migration repair to conceal divergence.
4. Add Laki-specific server integration tests: first lesson access; later lesson denied before predecessor completion; allowed after predecessor completion; un-enrolled user denied; owner access; invalid key denied; completion totals 9 and 40; course completion status set only at the exact final lesson.
5. Keep assessment disabled. Then run the full repository test suite, stage and inspect the diff, and request explicit approval before production migration or deployment.

## Outcome
**Status: NOT READY FOR PROTECTED ACTIVATION.** The exact blocking defect is now identified in source: the front-end recognizes Laki, but the deployed server-side lesson-read and completion functions do not recognize either Laki course ID. The safest next work is a separately reviewed, test-backed migration proposal, not a production write.

## Evidence files inspected
- `laki/course-content-manifest.json`
- `laki/runtime-integration-candidate.json`
- `scripts/validate_laki_runtime_contract.py`
- `script.js`
- `laki/laki-runtime.js`
- `laki/reader.html`
- `supabase/migrations/20261123230000_enforce_lesson_completion_prefix.sql`
- `supabase/migrations/20261226124934_enable_kelhuri_grammar_progress.sql`
- `supabase/migrations/20261230140400_activate_kelhuri_orthography_12_progress.sql`
