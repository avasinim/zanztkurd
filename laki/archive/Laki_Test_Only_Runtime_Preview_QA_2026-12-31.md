# Laki Test-Only Runtime Preview QA — 2026-12-31

## Scope and evidence

This note records inspection of GitHub Actions run `52977622277` on branch `feat/laki-dashboard-discovery-2026-12-31`, commit `d893daab63c41e0e3cd48fbd0972c94d68789892`.

Artifact: `laki-test-only-preview-52977622277` (307,076 bytes; artifact ID `18335211073`; SHA-256 `6b40afa7e28d7c76a0d11414f054d55e37c3416e4a0adde256a683db76e0c250`). The artifact was downloaded and its JSON reports and generated shell files inspected.

## Verified results

- Preview summary: `test_only_preview_not_database_import`.
- Candidate content rows: 49 total — 9 for `laki-course-1`, 40 for `laki-course-2`.
- Learner draft readiness: **49/49 pass, 0 fail**. Scope is document structure only, not linguistic review or assessment readiness.
- Sanitized Markdown-to-HTML fidelity: **49/49 pass, 0 fail**. Scope is structural comparison, not linguistic review.
- Generated protected HTML shells: **49/49**, with `runtimeRegistration=false` and `databaseWrites=false`.
- Candidate content rows retain source-file provenance and SHA-256 hashes; renderer and sanitizer versions are recorded. `assessmentIncludedInContentHtml=false`.
- Current public assessment-source scan: zero assessment JSON files and zero answer-key structures/text in the generated learner HTML.
- All five PR checks completed successfully:
  - Validate Avasin Laki pathway integration
  - Validate Laki test-only runtime preview
  - Validate lesson navigation
  - Check Kelhuri student release
  - Dashboard browser redirect smoke

## Security and release limitations

The assessment audit explicitly reports `historical_git_exposure=not_purged_or_verified`; prior answer-key files may remain in Git history, forks, caches, or clones. Scored quizzes are **not safe to deploy**. Public answer keys remain retired, assessment runtime remains disabled, and server-side scoring has not been implemented.

The preview artifact is not a database import and has not been deployed. It does not create courses, lesson-content rows, enrollments, profiles, or progress rows. It is not proof that a learner can enroll, read a protected lesson, or save progress in either environment.

## Front-end routing cross-check

A fresh read of current-main `script.js` confirms that the browser-side access gate already recognizes the two candidate Laki course IDs and lesson-key patterns. It maps `laki-course-1-lesson-NN.html` and `laki-course-2-lesson-NN.html` to their respective course IDs, defines the 9- and 40-lesson orders, checks authentication/enrollment/sequential access, and fetches `lesson_content.content_html` by `lesson_key`. The protected shell controller calls the existing `complete_lesson` RPC after content is loaded.

This browser-side recognition does **not** register either course in Supabase. The separate read-only database audit remains decisive: neither Test nor Production has the Laki course rows or Laki-aware runtime-function branches needed for actual enrollment, protected content access, and completion. The dashboard's active `COURSES` registry also remains unchanged; PR #898 adds preview-only cards, not active enrollment.

## Remaining gated work

1. Reconcile Test and Production schema snapshots and migration provenance before any runtime DDL.
2. Build and review a Test-only migration for the two course rows, 49 protected lesson-content rows, sequential reader gate, and server-authoritative completion behavior, preserving each environment's existing function security model.
3. Exercise the 20-case synthetic acceptance matrix in Test, including no-enrollment/anonymous denial, sequential lock/unlock, invalid and cross-course keys, 9/40 completion totals, owner path, and regression coverage.
4. Keep scored assessment disabled. Do not purge Git history or alter auth/profile policies as part of this runtime step without a separately reviewed plan.
5. Only after Test acceptance, prepare a Production-specific migration from Production's own reconciled snapshot and obtain explicit approval before any Production write, merge to `main`, or Pages deployment.

## Non-claims

This report does not claim linguistic correctness of all 49 lessons, Harsin speaker approval, WAV review, production activation, or successful learner enrollment/progress. Missing audio and speaker review remain outside the Sorani text-preview completion gate.
