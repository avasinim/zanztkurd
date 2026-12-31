# Laki Publication and Runtime Gate Audit — 2026-12-31

## Purpose

Record a read-only audit of the repository's existing Laki publication and validation workflows. This document distinguishes public reading material, generated protected-shell previews, database runtime activation, and learner enrollment/progress.

## Repository evidence on `main`

### 1. Existing Laki reader smoke workflow

File: `.github/workflows/laki-reader-smoke.yml`

- Trigger: push to `main` when reader/course pages, learner drafts, or the workflow itself change.
- Waits for GitHub Pages, then fetches the published reader and both course landing pages.
- Verifies the reader's Markdown renderer and sanitizer markers, same-origin learner-draft paths, and absence of raw GitHub source URLs.
- Checks 20 Course 1 links and 45 Course 2 links, then fetches four representative learner documents.
- This is a post-publication static-site smoke test. It does not create database courses, enrollments, learner progress, or assessment scoring.

### 2. Existing Laki runtime-preview workflow

File: `.github/workflows/validate-laki-runtime-preview.yml`

- Runs on pull requests and pushes to `main`.
- Executes unit tests for runtime contract consistency, protected routes/shells, Markdown rendering, preview fidelity, learner-draft readiness, and assessment-publication security.
- Builds an isolated preview for 49 lessons: 9 Course 1 and 40 Course 2.
- Explicit assertions require `runtimeRegistration == false`, `databaseWrites == false`, preview status `test_only_preview_not_deployed`, and assessment runtime disabled.
- Uploads preview/audit artifacts for seven days.
- Therefore, a green run proves the isolated preview contract and safety assertions, not live course activation.

### 3. Existing Laki manifest and pathway workflows

Files:
- `.github/workflows/validate-laki-content-manifest.yml`
- `.github/workflows/validate-laki-pathway.yml`

These validate source-only lesson manifests, retired public assessment files, pathway routes, and publication gates. They do not apply Supabase migrations or activate enrollment/progress.

### 4. Existing database validation precedent

File: `.github/workflows/validate-kelhuri-migration-replay.yml`

This workflow replays a selected migration against a disposable PostgreSQL service with explicit setup and assertions. It is a useful testing pattern, but it is specific to a Kelhuri migration and does not validate the Laki proposal or resolve remote Test/Production migration history.

## Current interpretation

| Layer | Evidence | Status |
|---|---|---|
| Public Sorani reading documents | Existing reader and course pages; post-publication smoke workflow | Published/readable layer |
| Laki source manifest and preview | 49-lesson isolated preview, protected shell checks | Validated preview only |
| Laki database course registration | No Laki runtime activation in the audited state | Not active |
| Enrollment and saved progress | No Laki enrollment/progress rows in the audited state | Not active |
| Assessment scoring | Public answer-key exposure retired; server scoring not implemented | Disabled |
| Production database rollout | Migration provenance and duplicate local version unresolved | Blocked |

## Required next gates

1. Complete a canonical mapping of all local migration files against Test and Production migration histories. Remote history version/name presence alone does not prove the SQL body checksum.
2. Resolve the duplicate local version prefix `20261123230000` without blindly renaming a file or rewriting remote history.
3. Keep Test and Production function changes separate: their current function security modes and helper architecture differ.
4. Define and run synthetic learner acceptance tests in Test before any Test database application.
5. Only after Test acceptance, prepare a separately reviewed Production plan and explicit approval gate.
6. Preserve static reader publication as a separate deliverable; do not imply that it activates enrollment, progress, or assessment.

## Safety boundary

This audit performed no database writes, migration applications, migration-history repairs, Git merges, deployments, Auth user creation, course/content inserts, enrollment creation, or progress writes. No claim of Laki runtime activation is made.

## Source workflow links

- [Laki reader smoke](https://github.com/avasinim/zanztkurd/blob/main/.github/workflows/laki-reader-smoke.yml)
- [Laki runtime preview](https://github.com/avasinim/zanztkurd/blob/main/.github/workflows/validate-laki-runtime-preview.yml)
- [Laki content manifest validation](https://github.com/avasinim/zanztkurd/blob/main/.github/workflows/validate-laki-content-manifest.yml)
- [Laki pathway validation](https://github.com/avasinim/zanztkurd/blob/main/.github/workflows/validate-laki-pathway.yml)
- [Kelhuri migration replay example](https://github.com/avasinim/zanztkurd/blob/main/.github/workflows/validate-kelhuri-migration-replay.yml)
- [Test-only Laki runtime proposal PR #900](https://github.com/avasinim/zanztkurd/pull/900)
