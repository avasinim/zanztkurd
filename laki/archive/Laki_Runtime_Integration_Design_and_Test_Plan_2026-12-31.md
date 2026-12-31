# Laki Runtime Integration Design and Test Plan

**Date:** 2026-12-31  
**Status:** Design only — not an executable migration and not activated  
**Candidate course IDs:** `laki-course-1`, `laki-course-2`  
**Candidate lessons:** 9 + 40 = 49

## 1. Verified current schema contract

The following existing tables have matching core definitions in Production and Test:

- `public.courses(id, title, description, total_lessons, created_at)`; primary key `id`.
- `public.lesson_content(lesson_key, course_id, title, content_html, updated_at)`; primary key `lesson_key`, not the pair `(course_id, lesson_key)`.
- `public.enrollments(user_id, course_id, status, enrolled_at, completed_at)`; primary key `(user_id, course_id)`.
- `public.lesson_progress(user_id, course_id, lesson_key, completed_at)`; primary key `(user_id, course_id, lesson_key)`.

All four tables have RLS enabled in both projects. The shared columns and primary keys were inspected live. `profiles.full_name` differs between environments but is not part of the proposed Laki change.

**Important key constraint:** because `lesson_content.lesson_key` is globally unique, the two Laki courses must use disjoint keys. The existing candidate patterns satisfy this:

- Course 1: `laki-course-1-lesson-01.html` through `laki-course-1-lesson-09.html`.
- Course 2: `laki-course-2-lesson-01.html` through `laki-course-2-lesson-40.html`.

Do not shorten these to simple `lesson-01.html` keys.

## 2. Existing authorization behavior

Live RLS policy inspection confirms:

- `courses` is publicly readable; inserts, updates and deletes are site-owner-only.
- `lesson_content` is readable by authenticated enrolled learners only when the reader gate permits the exact course/key, or by the site owner.
- `enrollments` and `lesson_progress` are readable by the owning learner or site owner; direct writes are site-owner-only.
- Learner enrollment goes through `enroll_in_course(text)`, which checks authentication, verified email/phone (except site owner), and course existence.
- Learner completion goes through `complete_lesson(text,text)`, which checks authentication, verification, active/completed enrollment, valid lesson key, sequential completion, and writes progress as `auth.uid()`.

No new learner-facing direct table-write policy is needed for Laki. Do not weaken existing policies.

## 3. Exact runtime changes required

### A. Course and content registration

After review, add two course rows:
- `laki-course-1`: `total_lessons = 9`, title and description must explicitly disclose that the nine numbered lessons are mainly Harsin phonology and do not constitute a complete basic Laki orthography syllabus.
- `laki-course-2`: `total_lessons = 40`, description must disclose that the numbered content is a Sorani learner-draft sequence based mainly on Harsin sources, not a Laki-wide standardized grammar.

Insert exactly 49 `lesson_content` rows, with the globally unique keys above. Render each canonical Markdown source through the reviewed Markdown-to-HTML renderer. Preserve source path and provenance in the generated artifact/release manifest. Do not add supplementary drafts as numbered lessons without a separate syllabus decision.

### B. Reader gate

Add both Laki course branches to `public.can_read_lesson_content(text,text)`:
- Course 1 order is generated for 1–9 with the exact Course 1 key prefix.
- Course 2 order is generated for 1–40 with the exact Course 2 key prefix.
- Return false for all unknown IDs and keys.
- Keep the current authentication, enrollment and sequential-prefix checks.

Production currently implements this function as SECURITY DEFINER; Test currently implements it as SECURITY INVOKER. Do not change either project's security mode as an incidental part of Laki enablement. Both current definitions set an empty search_path.

### C. Completion RPC

The completion implementation must use the same exact lesson-order arrays as the reader gate. It must:
- reject any key not in the selected course's order;
- require verified email or phone unless the site-owner exception applies;
- require active/completed enrollment;
- preserve sequential completion for learners;
- insert progress only for `auth.uid()`;
- count completion against the exact 9- or 40-key order, not unrelated progress rows;
- mark enrollment completed only when the exact course total is reached.

Environment-specific implementation matters:
- Production's `public.complete_lesson` contains the SECURITY DEFINER implementation.
- Test's `public.complete_lesson` is a SECURITY INVOKER wrapper delegating to `private.complete_lesson_impl`, which is SECURITY DEFINER.
- Therefore the Test migration must update the private helper, not replace its wrapper with the Production body. The Production migration must update the Production implementation separately.

Keep the existing function owner, SECURITY mode, empty search_path, auth checks, and role grants. Do not add anon EXECUTE. Revoke default/public EXECUTE on any newly created helper unless a reviewed call path requires it; grant only the necessary role. Avoid creating a new helper if adding the two branches to the existing implementation is sufficient.

### D. Enrollment

No new enrollment RPC is required. Existing `enroll_in_course(text)` already checks the course row and applies the account-verification rule. Test it with the two new IDs after the course rows exist.

### E. Assessment

Assessment/scoring remains disabled. Do not publish quiz JSON, answer keys, browser scoring, or learner score rows. The protected runtime only records lesson completion.

## 4. Test-only acceptance matrix

Use synthetic test accounts and synthetic rows only. Never use real learner accounts or modify existing learner progress.

| Test | Expected result |
|---|---|
| Anonymous request to read Laki content | Denied |
| Authenticated but unverified account enrolls | Denied |
| Verified account enrolls in Course 1 | Active enrollment |
| Verified account enrolls in Course 2 | Active enrollment |
| Enrolled learner reads lesson 01 | Allowed |
| Enrolled learner reads lesson 02 before lesson 01 completion | Denied |
| Learner completes lesson 01 | Progress written for auth.uid(); lesson 02 unlocks |
| Learner submits a key from the other Laki course | Rejected |
| Learner submits an out-of-range key (00, 10 for C1, 41 for C2) | Rejected |
| Learner submits a valid-looking but nonexistent key | Rejected |
| Learner tries to complete without enrollment | Denied |
| Learner tries to complete before verification | Denied |
| Course 1 has exactly 9 completed keys | Enrollment completes |
| Course 2 has exactly 40 completed keys | Enrollment completes |
| Extra/unrelated progress key exists | Does not count toward Laki completion |
| Another user's progress exists | Does not unlock or count for current user |
| Site owner reads content and inspects course | Allowed under existing owner path |
| Existing non-Laki course reader/completion tests | No regression |
| Public answer-key scan | No answer key or assessment payload exposed |
| Re-run RLS and grants inspection | No new anon content access or learner table-write path |

Also test duplicate insertion, rollback, partial content import, and idempotent re-run behavior. Course/content insertion must be one transaction and must not alter enrollments or progress.

## 5. Deployment sequence and stop conditions

1. Obtain authoritative schema-only snapshots and reconcile each environment's migration provenance.
2. Review the environment-specific function definitions and migration owners/grants.
3. Build and apply a Test-only migration under a unique, collision-free version after the provenance gate is resolved.
4. Insert only the two course rows and 49 lesson-content rows in Test.
5. Run the entire acceptance matrix with synthetic accounts; inspect actual RLS behavior through the API, not only SQL owner-context queries.
6. Build a separate Production migration from the authoritative Production snapshot; do not promote the Test SQL blindly.
7. Obtain explicit approval before any Production migration, course/content insert, merge to `main`, or Pages deployment.
8. Deploy the public course index only after backend authorization and content are live; otherwise the links must remain explicitly preview/draft-only.

Stop if any function's security mode, owner, grants, search_path, policy, exposed schema, or table definition differs from the reviewed baseline.

## 6. Verified blockers and non-actions

- Neither project currently contains either Laki course ID or Laki lesson-content, enrollment, or progress rows.
- Neither backend reader/completion path currently recognizes Laki course IDs.
- Production and Test are not schema-equivalent. Their reader/completion implementations intentionally differ in security mode and call structure.
- Default privileges in both projects broadly grant access to future public tables/functions. No grant or default privilege was changed.
- Data API exposed-schema settings remain unverified.
- Migration provenance remains incomplete; no schema migration should be run yet.

This document is a design/test contract only. No SQL migration was added to the active migrations directory. No database writes, migrations, grants, revokes, enrollment/progress changes, production merge, or deployment were performed.
