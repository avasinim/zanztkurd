# Kelhuri student progress — security and integration review
Date: 2026-12-26
Branch: `feat/kelhuri-student-progress-test`
Test Supabase project: `zanztkurd-kurmanji-test` (`juwsjljbdwyncicybwoq`)

## Verified
- The branch head reviewed for this note was `b7772f593e4816714e7a7092215276488693e0f0`; it is 56 commits ahead of `main` (`49c0f8272f15606dc6d81100ddfeac372f1d62de`), with no commits behind.
- The student release workflow for that head completed successfully (run `51914431931`). This is a static/release-gate check, not an authenticated end-to-end enrollment test.
- The test database contains the `kelhuri-grammar-20` course row with 20 lessons. At the last count, this course had zero enrollment rows and zero lesson-progress rows; no test learner was created.
- RLS is enabled on `courses`, `enrollments`, and `lesson_progress`.
- `courses` has a public read policy. Enrollment and progress reads are limited to the authenticated row owner or site owner. Student writes to progress are performed through the completion RPC rather than a broad client insert policy.
- `public.complete_lesson(text,text)` is SECURITY INVOKER and executable by authenticated users; its implementation is `private.complete_lesson_impl(text,text)`, SECURITY DEFINER, with execute granted to authenticated/service_role and no PUBLIC/anon grant. The private schema usage is granted to authenticated users.
- `public.can_read_lesson_content(text,text)` is SECURITY INVOKER and executable by authenticated users.
- `public.enroll_in_course(text)` and `public.is_site_owner()` remain SECURITY DEFINER functions, executable by authenticated users. These are shared existing RPCs; this review did not alter them.
- The lesson progress client script uses the current lesson filename as the key (for example `lesson-01.html`), reads only the signed-in user's course enrollment/progress, and invokes `complete_lesson` for completion. The dashboard calculates the 20 lesson progress total from the same `lesson-01.html` … `lesson-20.html` key pattern.

## Isolation and release boundary
- This branch changes `supabase-config.js` to point at the isolated test project. That file must never be merged into production `main`.
- No production Supabase project, production migration, production credentials, student data, or Pages deployment was changed by this review.
- The branch is intentionally not merged. It contains 56 commits beyond `main`; it must not be merged wholesale. Any eventual production release must be reconstructed as a clean, minimal change set from `main`, with a separately reviewed production migration and production configuration retained.
- The successful workflow does not prove that a real learner can enroll, complete lesson 1, and be blocked from lesson 2 until lesson 1 is complete.

## Remaining verification
1. Run a real authenticated test using a dedicated test learner account: sign in, enroll, complete lesson 1, verify progress count is 1/20, then verify lesson 2 is gated until lesson 1 is recorded.
2. Verify a second non-enrolled account cannot read another user's enrollment or progress rows.
3. Inspect the complete Supabase Advisor output and resolve only findings attributable to this course, without weakening existing shared RPC protections.
4. Build a minimal production release branch from `main`; do not merge the 56-commit test branch.

## Decision
Test-project security and static integration checks are encouraging, but learner end-to-end behavior remains unverified. Keep the course's production enrollment/progress integration disabled until the dedicated test learner flow passes and a minimal production change set is reviewed.
