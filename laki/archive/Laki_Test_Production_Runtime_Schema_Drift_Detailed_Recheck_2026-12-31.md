# Laki Test/Production Core Runtime Schema Drift — Read-only Recheck
Date: 2026-12-31

## Scope and method
Read-only catalog queries were run independently against:
- Test project: `juwsjljbdwyncicybwoq`
- Production project: `hjpmorabqdhuchpnowiw`

Scope: the four runtime tables (`courses`, `lesson_content`, `enrollments`, `lesson_progress`), their constraints, indexes, RLS flags/policies, role table grants, relevant function definitions/security modes/grants, and public-schema default privileges. This is a targeted catalog audit, **not** a complete authoritative schema-only export.

No SQL writes, DDL, migrations, grants/revokes, content imports, course registrations, enrollments, progress changes, project-setting changes, or deployments were performed.

## Confirmed shared structure
Both environments have the same core table columns and primary keys for these four tables. Both enable RLS on all four tables; neither has FORCE ROW LEVEL SECURITY enabled.

Both have the same core RLS policy intent:
- courses are publicly readable; mutations are site-owner-only;
- lesson content is readable to enrolled authenticated learners only when the reader gate allows the exact course/key, or to the site owner;
- enrollments and lesson progress are readable to the owning learner or site owner;
- direct table mutations are constrained by site-owner policies.

Both use the same primary-key shapes:
- courses: `(id)`
- lesson_content: `(lesson_key)` — globally unique, not composite with course_id
- enrollments: `(user_id, course_id)`
- lesson_progress: `(user_id, course_id, lesson_key)`

## Material differences requiring separate environment handling

### 1. Enrollment status CHECK
- Test allows `active`, `completed`, `cancelled`.
- Production allows `active`, `completed`, `withdrawn`.

Do not assume the status vocabulary is interchangeable. Any migration or runtime change must preserve the intended status semantics per environment and verify all application references.

### 2. Index names
Equivalent course_id indexes exist but names differ:
- Test: `enrollments_course_id_idx`, `lesson_content_course_id_idx`, `lesson_progress_course_id_idx`
- Production: `idx_enrollments_course_id`, `idx_lesson_content_course_id`, `idx_lesson_progress_course_id`

The primary-key indexes are aligned in purpose. Avoid migrations that assume one environment's secondary index names exist in the other.

### 3. Table-level grants
- Both allow anon SELECT on `courses`; anon table grants were not returned for the other three runtime tables.
- Test's authenticated grants include additional `REFERENCES` and `TRIGGER` privileges on the four runtime tables compared with Production.
- Production grants authenticated INSERT on `enrollments`; Test's authenticated grant listing does not include INSERT there.
- Existing RLS policies still restrict direct learner mutations; enrollment is intended to use the guarded RPC. Reconcile grants explicitly before changing them; this audit made no grant changes.

### 4. Reader/completion function security architecture
- Test `public.can_read_lesson_content(text,text)`: SECURITY INVOKER.
- Production `public.can_read_lesson_content(text,text)`: SECURITY DEFINER.
- Test `public.complete_lesson(text,text)`: SECURITY INVOKER SQL wrapper delegating to `private.complete_lesson_impl(text,text)`, which is SECURITY DEFINER.
- Production `public.complete_lesson(text,text)`: SECURITY DEFINER implementation; no matching private helper was returned in the targeted query.
- Relevant inspected functions are owned by postgres and have an empty configured search_path.
- Existing routine grants returned authenticated, postgres, and service_role; no anon EXECUTE grant was returned for these inspected functions.

**Do not copy Production function bodies/security modes into Test.** A Test migration must preserve its wrapper/private-helper architecture; a Production migration must preserve its public SECURITY DEFINER implementation. The reader gate's security mode must likewise be preserved independently.

### 5. Default privileges
Both environments show broad default privileges for objects created by postgres and supabase_admin in public:
- future tables: anon/authenticated receive broad table privileges by default;
- future sequences: anon/authenticated receive sequence privileges by default;
- future functions: anon/authenticated receive EXECUTE by default.

This is a future-object privilege risk, not proof that anon can write current runtime tables. No default privileges were changed. Any new function migration must explicitly review/restrict execution grants as appropriate, and any new table migration must explicitly review grants and RLS.

## Laki runtime status remains unchanged
The separate fresh row-count check recorded zero Laki course rows, zero Laki lesson_content rows, zero Laki enrollments, and zero Laki lesson_progress rows in both Test and Production. Existing reader/completion functions do not yet recognize `laki-course-1` or `laki-course-2`.

Candidate lesson keys remain globally unique:
- Course 1: `laki-course-1-lesson-01.html` through `laki-course-1-lesson-09.html`
- Course 2: `laki-course-2-lesson-01.html` through `laki-course-2-lesson-40.html`

## PR and CI snapshot
PR #847 remains open and Draft, head `69a9d1a005bef07788e5f47ccd7f90384b2b472a`. Comparison with current main reported 44 commits ahead and 2 behind; branch is diverged. Seven GitHub Actions workflows on this exact head completed successfully:
- Validate Laki content manifest
- Validate lesson navigation
- Stage curated GitHub Pages without Laki assessment keys
- Laki Course 1 and 2 pathway regression
- Validate Avasin Laki pathway integration
- Validate Supabase bootstrap schema
- Validate Laki test-only runtime preview

These CI results validate repository checks and a test-only preview; they do not mean the Supabase databases or live Pages site have been activated.

## Required next gates
1. Obtain authoritative schema-only snapshots and reconcile full migration provenance independently for Test and Production.
2. Build separate environment-specific migration candidates; preserve status CHECK, grants, RLS, function security modes, ownership, and search_path.
3. Run the synthetic-account acceptance matrix in an isolated Test environment and verify no cross-user or cross-course access.
4. Keep assessment scoring and answer-key delivery disabled until a server-authoritative design exists.
5. Require explicit approval before Test/Production database writes, merging PR #847 into main, or deploying Pages.

No database changes or deployment were made by this audit.
