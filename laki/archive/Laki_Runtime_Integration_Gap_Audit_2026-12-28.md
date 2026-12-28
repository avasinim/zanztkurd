# Laki Runtime Integration Gap Audit — 2026-12-28

## Scope and evidence

This audit records a read-only inspection of `main` at `cf0a7bcbe6ab1f2a0fd2208990abd74255c68205`. It does not activate courses, change learner data, or alter Supabase.

## Verified current state

- `laki/course-content-manifest.json` inventories 9 numbered Course 1 drafts and 40 numbered Course 2 drafts. It deliberately leaves runtime course IDs and lesson keys unset.
- `lessons/index.json` is the existing protected lesson catalog. Its course metadata and lesson entries cover existing Kurdish pathways; it does not register either Laki course.
- `script.js` function `courseIdForTarget()` recognizes Kurmanji course routes and existing phonetics routes, then falls back to `orthography-kurdik`. There is no Laki route mapping.
- `script.js` function `isProtectedLessonTarget()` does not recognize Laki reader routes or the Markdown draft paths.
- `lessonOrderFor()` returns existing course sequences and has no 9-lesson or 40-lesson Laki sequence.
- Supabase migrations on the repository's migration directory include Kurmanji and Kelhuri progression work but no Laki course registration or Laki-specific completion sequence.
- The public Laki reader is a separate static Markdown reader with optional client-side assessments. It is not evidence of protected lesson enrollment or persisted learner progression.

## Required work before production activation

1. Approve canonical course IDs and stable lesson IDs/keys for both pathways.
2. Define a runtime content adapter from the 49 Markdown drafts and their assessment JSON to the platform's expected lesson HTML/content contract. Preserve source Markdown and generated output provenance.
3. Extend the course registry/catalog and route recognition only after IDs and route naming are fixed.
4. Add and review a migration for course registration and lesson ordering, including RLS policies and the completion RPC. Do not copy production data or assume test and production schemas are identical.
5. Add isolated tests for enrolled learner, non-enrolled learner, sequential prerequisite enforcement, assessment rendering, completion persistence, and owner bypass.
6. Run staging end-to-end checks with synthetic accounts and no production learner records.
7. Deploy only after CI and staging evidence pass, then verify the public pages and persisted progression.

## Explicit non-actions

- No production migration or SQL write was run.
- No enrollment, learner profile, quiz result, or progress record was changed.
- No audio or speaker approval is treated as a blocker for publishing Sorani drafts.
- The 9 Course 1 drafts are not represented as a complete basic-orthography syllabus; Course 2's 40 drafts are not yet a registered runtime course.

## CI checkpoint

At the time of this audit, the Laki pathway validator, lesson navigation validator, and protected-lesson noindex check had passed on `main`. The live dashboard smoke check was still running; this document does not claim its success.
