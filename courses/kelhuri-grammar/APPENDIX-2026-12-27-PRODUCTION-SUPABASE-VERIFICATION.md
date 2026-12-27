# Kelhuri grammar — production Supabase verification
Date: 2026-12-27

## Production state verified (read-only)

Project: `zanztkurd` (`hjpmorabqdhuchpnowiw`).

- Supabase migration history already contains `20261226124934 enable_kelhuri_grammar_progress`.
- `public.courses` contains `kelhuri-grammar-20`, titled `ڕێزمان و مۆرفۆلۆژیی کەڵهوڕی`, with `total_lessons = 20`.
- `public.enrollments` and `public.lesson_progress` exist and have row-level security enabled.
- `public.complete_lesson(text,text)` and `public.enroll_in_course(text)` both exist, allow the `authenticated` role, and deny the `anon` role.
- The deployed completion function explicitly recognizes `kelhuri-grammar-20` and the ordered lesson keys `lesson-01.html` through `lesson-20.html`; it checks enrollment and sequential completion for ordinary learners.
- Aggregate-only progress check: one existing progress row for this course; its lesson key matches the expected 20-lesson pattern. No row contents, account identifiers, or student records were read.
- Aggregate enrollment check: zero enrollment rows for this course at the time of this check.

## Important correction to earlier notes

The 2026-12-26 appendix said that no progress rows existed. That was a point-in-time statement and is now superseded by this later read-only check. The current production database contains one valid-format progress record. No attempt was made to identify its owner or alter it.

The earlier investigation also incorrectly inferred from the repository's `supabase/schema.sql` that the completion function did not recognize the Kelhuri course. The live production function does recognize it, and the production migration history confirms that the activation migration was already applied. Therefore, no duplicate production migration was necessary or executed on 2026-12-27.

## Repository consistency gap

- The migration history contains `20261226124934 enable_kelhuri_grammar_progress`, but the corresponding migration source file is not present under `supabase/migrations/` on the current `main` branch.
- The baseline `supabase/schema.sql` course seed omitted the Kelhuri course. This branch adds the 20-lesson Kelhuri course to that baseline seed so a fresh schema setup includes the same course identity.
- This documentation and baseline-file correction do not execute SQL against either Supabase project.

## Security and verification notes

- The production completion and enrollment RPCs are `SECURITY DEFINER` and callable by authenticated users; this is required by the current write path under the student-table RLS policies, but Supabase's security advisor flags authenticated-executable definer functions for review. The advisor also flags existing admin functions and the leaked-password protection setting. No broad permission changes were made as part of this verification.
- The pure helper `has_completed_lesson_prefix` is executable by `anon` in production. It accepts arrays and returns a boolean; it does not read or write student records. This differs from the stricter test-project grant and is recorded for a separate least-privilege review rather than changed without a dedicated impact check.
- No enrollment was created, no progress was inserted/updated/deleted, and no production migration was run during this verification.
- A signed-in, verified learner browser test is still required to prove the full enrollment → lesson completion → dashboard progress flow end to end.

## Result

The production database already has the Kelhuri course registration and completion RPC support. The remaining work is repository migration-source reconciliation and a real authenticated learner acceptance test—not applying the same production migration again.
