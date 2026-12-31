# Laki Test-only Preview Artifact Inspection

Date: 2026-12-31

## Inspected build

- Repository: `avasinim/zanztkurd`
- Pull request: #847
- Branch: `docs/laki-course1-2-pathways-current-main-2026-12-31`
- Inspected head: `a9b84c09b32274f594f00e0718aaa71292318faf`
- GitHub Actions run: `52964496128` (Validate Laki test-only runtime preview)
- Artifact: `laki-test-only-preview-52964496128`
- Artifact ID: `18330245199`
- SHA-256: `3a3ea866aa86239a753539773cf140a835c38050268c39e02d41e83cb6b85220`
- Artifact expiry: 2027-01-07

## Workflow results at inspected head

Seven relevant GitHub Actions runs completed successfully:

- Validate Supabase bootstrap schema: `52964496201`
- Stage curated GitHub Pages without Laki assessment keys: `52964496111`
- Validate Avasin Laki pathway integration: `52964496132`
- Laki Course 1 and 2 pathway regression: `52964496223`
- Validate Laki test-only runtime preview: `52964496128`
- Validate Laki content manifest: `52964496307`
- Validate lesson navigation: `52964496158`

The Supabase Preview workflow was separately skipped because this PR branch is not associated with a Supabase Branch. It is not counted as a successful database preview.

## Artifact inspection

The downloaded ZIP contains a candidate lesson-content JSON, structural/fidelity/readiness/security reports, and 49 generated protected HTML shells.

- Course 1: 9 lesson candidates.
- Course 2: 40 lesson candidates.
- Total: 49.
- Learner-draft structural readiness: 49 passed, 0 failed. This is a document-structure check, not linguistic review or assessment readiness.
- Sanitized source-to-HTML structural fidelity: 49 passed, 0 failed. This does not establish correctness of the linguistic content.
- Public assessment source files in the inspected current tree: 0.
- Learner HTML answer-key structure leaks: 0.
- Learner HTML answer-key text leaks: 0.
- Public source answer keys detected: false.
- Scored quiz deployment safety: false.
- Historical Git exposure: not purged or verified.

The generated shell summary explicitly reports:
- `test_only_protected_shell_preview_not_deployed`
- `runtimeRegistration: false`
- `databaseWrites: false`

The preview controller delegates completion to the server-authoritative `markLessonComplete` integration; it does not store local progress. That integration is not proof of live Laki registration or a working production RPC.

## Release interpretation

This artifact is an inspectable, isolated, test-only candidate. It is not a deployed site, a database import, or an activated learner runtime.

Live activation remains blocked pending authoritative, environment-specific schema and migration provenance reconciliation; a Test-only migration and synthetic-account authorization/progress tests; and a separate Production migration plan. The current Test and Production databases previously showed no Laki course rows, lesson content, enrollments, or progress, and their reader/completion RPCs do not yet recognize the two Laki course IDs.

No database writes, migrations, grants, learner records, Production deployment, merge to `main`, or assessment activation were performed during this inspection.

## Branch synchronization note

At inspection time, the PR branch was 42 commits ahead and 1 behind current `main`. The one-behind difference is intentional: current `main` still contains a duplicate migration version, while the PR branch retains the repaired unique version `20261123230100`. Do not merge the duplicate version back into the PR branch merely to make the behind count zero; reconcile the upstream migration history first.
