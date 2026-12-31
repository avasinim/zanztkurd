# Laki Runtime Fresh Schema and Security Recheck — 2026-12-31

## Purpose
A second read-only check of both live Supabase environments after the dashboard preview work. No SQL writes or schema changes were made.

## Live project state
- Test project `juwsjljbdwyncicybwoq`: ACTIVE_HEALTHY, PostgreSQL 17.11.
- Production project `hjpmorabqdhuchpnowiw`: ACTIVE_HEALTHY, PostgreSQL 17.12.
- Both still have no `laki-course-1` or `laki-course-2` course registration and no Laki rows in `lesson_content`, `enrollments`, or `lesson_progress`.
- Both have the same core keys: `courses(id)`, `lesson_content(lesson_key)`, `enrollments(user_id,course_id)`, `lesson_progress(user_id,course_id,lesson_key)`; RLS is enabled.
- The two migration ledgers remain materially different: Test has 39 entries and Production has 66. The latest names/versions differ. Do not replay one ledger into the other.
- Test `profiles.full_name` remains nullable without a default; Production remains NOT NULL with default `''::text`.
- Production currently has five `lesson_progress` rows in total; none are Laki. Test has zero in that table. No learner progress was changed.

## Function contract re-read from live definitions

### Test
- `private.complete_lesson_impl(text,text)`: SECURITY DEFINER, owner postgres, empty search_path.
- `public.complete_lesson(text,text)`: SQL SECURITY INVOKER wrapper delegating to the private helper.
- `public.can_read_lesson_content(text,text)`: SECURITY INVOKER.
- `public.enroll_in_course(text)`: SECURITY DEFINER.

### Production
- `public.complete_lesson(text,text)`: PL/pgSQL SECURITY DEFINER implementation.
- `public.can_read_lesson_content(text,text)`: SECURITY DEFINER.
- `public.enroll_in_course(text)`: SECURITY DEFINER.

Both environments preserve owner postgres and empty configured search_path on these inspected functions. The Laki course IDs and Laki lesson-key arrays are absent from the live reader/completion function definitions. Any Test migration must update the private completion helper and preserve the public INVOKER wrapper; Production requires a separately authored public implementation. Do not transplant the Production function body into Test.

## Security Advisor observations (read-only)
- Test: 7 findings under `authenticated_security_definer_function_executable`; includes existing admin RPCs, `enroll_in_course`, `is_site_owner`, and `student_has_enrollment`. Also reports Auth leaked-password protection disabled.
- Production: 11 findings under the same lint; includes existing admin RPCs, `can_read_lesson_content`, `complete_lesson`, `enroll_in_course`, `is_site_owner`, and `student_has_enrollment`. Also reports Auth leaked-password protection disabled.
- These are existing project-wide findings, not introduced by this Laki preview branch. They require an independent permission/security review. Do not change grants, Auth settings, or function security as part of the Laki runtime change without a separately reviewed plan.

## Migration gate
A safe runtime migration is not ready to apply until authoritative schema-only snapshots and exact applied migration SQL are reconciled independently for Test and Production. The live migration ledgers are not interchangeable. Once reconciled, build and review a Test-only migration that adds the two courses (9 and 40 lessons), the 49 protected content rows, and matching reader/completion logic while preserving Test's function-security architecture. Exercise the synthetic acceptance matrix before preparing any Production-specific migration.

## Explicit non-actions
No DDL, DML, grants/revokes, RLS changes, Auth setting changes, learner records, course registrations, or content imports. No migration was applied. No Production activation, merge to main, or Pages deployment occurred.


## RLS and Auth-trigger cross-check
- The four course-runtime tables retain the same learner/owner read and owner-write policy structure in both environments; lesson-content reads require an authenticated active/completed enrollment and `can_read_lesson_content(course_id, lesson_key)`.
- Test `profiles` has self-SELECT and self-UPDATE policies, but no profile INSERT policy. Production has self/owner SELECT, INSERT, UPDATE and owner DELETE policies.
- Test's `auth.users` AFTER INSERT trigger calls `public.create_profile_for_new_user()`; Production's calls `public.handle_new_user()`. These are different bootstrap functions and must not be normalized as part of Laki course activation.
- Production has additional public-facing policy sets for feedback, reactions, library, and quiz results that are not present in Test's policy inventory. This is further evidence that full-schema parity must not be assumed.
- These observations are read-only. No policies, triggers, or profile records were changed.
