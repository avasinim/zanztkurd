# Laki Test Runtime Acceptance Matrix — 2026-12-31

Status: **test plan only — not executed**  
Target: Supabase project `zanztkurd-kurmanji-test` (`juwsjljbdwyncicybwoq`)  
Related proposal: PR #900, `laki/proposals/test-only/laki_test_runtime_function_delta_2026-12-31.sql.proposed`

## Gate before running

Do not run this matrix until all of the following are true:

1. Migration history/provenance for the Test project has been reconciled with the repository migration directory.
2. The proposed function delta has been reviewed and converted into a uniquely versioned Test migration.
3. The migration is applied to **Test only** and its function definitions, SECURITY modes, ACLs, and empty `search_path` are read back and compared with the expected Test contract.
4. Course rows and learner-facing lesson content have been imported into Test with an idempotent, source-hashed import; no Production data is involved.
5. Dedicated synthetic learner accounts exist in Test only. Never use real learner accounts or Production identities for these tests.

The current proposal changes functions only. It deliberately does not create course rows, lesson-content rows, enrollments, progress, users, grants, or policies. Consequently, it is not independently sufficient to activate the courses.

## Candidate lesson-key contract

- Course 1: `laki-course-1-lesson-01.html` … `laki-course-1-lesson-09.html` (9 lessons).
- Course 2: `laki-course-2-lesson-01.html` … `laki-course-2-lesson-40.html` (40 lessons).
- Lesson keys are globally unique because `lesson_content.lesson_key` is the primary key.
- No quiz answer keys, assessment payloads, scoring endpoints, or public answer data are in scope.

## Acceptance cases

| # | Scenario | Expected result |
|---:|---|---|
| 1 | Anonymous request for either Laki lesson | Denied; no content or progress disclosure. |
| 2 | Authenticated but unverified learner attempts completion | Rejected with `EMAIL_NOT_VERIFIED`. |
| 3 | Verified learner with no enrollment requests Lesson 01 | Denied; no lesson content. |
| 4 | Verified learner with active Course 1 enrollment requests Lesson 01 | Allowed. |
| 5 | Same learner requests Course 1 Lesson 02 before Lesson 01 completion | Denied. |
| 6 | Learner completes Course 1 Lesson 01, then requests Lesson 02 | Allowed. |
| 7 | Learner with Course 1 enrollment requests a Course 2 key | Denied. |
| 8 | Learner requests Course 1 key 00 or 10 | Denied as invalid. |
| 9 | Learner requests Course 2 key 41 | Denied as invalid. |
| 10 | Learner completes Course 2 Lesson 01, then requests Lesson 02 | Allowed. |
| 11 | Learner requests Course 2 Lesson 03 with Lesson 02 incomplete | Denied. |
| 12 | Course 1 learner completes all 9 valid keys | Completion result reports 9/9 and marks only that enrollment completed. |
| 13 | Course 2 learner completes all 40 valid keys | Completion result reports 40/40 and marks only that enrollment completed. |
| 14 | Progress rows for another course exist for the same user | They do not contribute to Laki completion totals or prefix checks. |
| 15 | Progress rows belong to a different user | They do not unlock lessons or contribute to completion totals. |
| 16 | Site owner reads a valid Laki lesson without enrollment | Owner read bypass works as currently designed; this read-only test creates no learner progress. |
| 17 | Site owner requests an invalid Laki lesson key for which no `lesson_content` row exists | No lesson row is returned because there is no matching content row. Note: the current owner bypass in `can_read_lesson_content` returns true before validating the key; this test must not claim the gate itself rejects the key. |
| 18 | Existing non-Laki course sequential access and completion | Regression behavior unchanged. |
| 19 | Inspect function definitions, ACLs, SECURITY mode, `search_path` after migration | Match the audited Test contract; public completion wrapper remains SECURITY INVOKER and delegates to private SECURITY DEFINER helper. |
| 20 | Scan generated learner HTML and public assets for answer-key material | No answer keys or scoring secrets exposed; assessment runtime remains disabled. |

## Additional data-integrity checks

- Re-running the content import must not duplicate or overwrite unrelated course keys.
- Verify exact 9/40 `total_lessons` values before testing completion.
- Verify every imported `lesson_content.course_id` matches the intended course.
- Verify no duplicate lesson keys, missing sequence numbers, or cross-course key reuse.
- Verify rollback on any failed import; no partial course activation.
- Verify enrollment status vocabulary is the Test vocabulary: `active`, `completed`, `cancelled`. Do not copy Production's `withdrawn` status constraint into Test.
- Verify RLS remains enabled and no new direct learner write policy is introduced.
- Record the existing owner-bypass semantics: `can_read_lesson_content` returns true for site owners before validating course/key order. Do not silently change this global behavior in the Laki-only delta; separately decide whether owner access should be tightened.
- Verify no `anon` execute permission is added to runtime functions.
- Verify unrelated `kelhuri-orthography-12` reader/completion discrepancy remains untouched and is tracked separately.

## Rollback and stop conditions

Stop and roll back the Test migration if any security-mode, ACL, RLS, sequential-access, cross-user isolation, or non-Laki regression check fails. Do not proceed to Production. Do not merge the runtime proposal, import learner content into Production, enable assessment scoring, or deploy Pages as part of this test plan.

## Current execution status

- Candidate key collision preflight: passed (49 unique keys; zero collisions in both environments).
- Test runtime migration: **not applied**.
- Course/content import into Test: **not performed**.
- Synthetic account acceptance matrix: **not run**.
- Production migration: **not authored or applied**.
- Pages deployment and public learner activation: **not performed**.
