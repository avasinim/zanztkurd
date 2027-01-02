# Avasin Laki Courses — Consolidated Backup and Activation Status — 2026-12-31

## Purpose

This is the consolidated checkpoint for work completed on the two Laki courses and their runtime pathway. It records what is preserved, what is already publicly readable, and what remains blocked. It is an audit/backup document, not an activation claim.

## Repository and preserved branches

Repository: https://github.com/avasinim/zanztkurd

The following work is preserved in committed Git branches and open pull requests:

| Workstream | PR | Current recorded state | Scope |
|---|---:|---|---|
| Course 1 evidence, syllabus and release-readiness audit | [#891](https://github.com/avasinim/zanztkurd/pull/891) | Open, Draft; GitHub currently reports mergeable | Consolidated audit and archive; no content/runtime changes |
| Course 2 all-40 source/bibliography audit | [#890](https://github.com/avasinim/zanztkurd/pull/890) | Open, Draft; GitHub currently reports mergeable | Four range reports and bibliography corrections; text-level audit |
| Student dashboard Laki preview cards | [#898](https://github.com/avasinim/zanztkurd/pull/898) | Open, Draft; GitHub currently reports mergeable | Preview-only frontend; no runtime enrollment or progress |
| Test-only runtime function delta | [#900](https://github.com/avasinim/zanztkurd/pull/900) | Open, Draft; mergeability pending GitHub recalculation after latest archive commits | Review-only SQL proposal and acceptance/provenance documents |

This checkpoint itself is committed on the runtime proposal branch. On the latest status check, PRs #890, #891 and #898 are all open Draft PRs and GitHub reports them mergeable; PR #900 is open Draft and its mergeability is still pending recalculation. Git history and the PR branches preserve the authored changes; this document does not claim a separate downloadable database backup or a GitHub release/tag.

## Course 1 — preserved state

- 9 numbered Sorani learner drafts and 11 active supplementary resources are inventoried.
- 20 active reader links are recorded in the Course 1 page; one duplicate archival draft remains excluded.
- The public Course 1 overview and Sorani learner links already exist on the published site.
- The audit explicitly warns that Lessons 2–9 are primarily Harsin phonetics/phonology, not a complete general Laki orthography course.
- Runtime course ID and lesson keys remain unset in the Course 1 content manifest.
- No WAV listening completion or Harsin speaker approval is claimed.

## Course 2 — preserved state

- 40 numbered Sorani learner drafts are preserved.
- Source/bibliography cross-check reports cover Lessons 1–16, 17–24, 25–32 and 33–40.
- Bibliography locator corrections were made for Lessons 8, 12, 19, 25, 28, 33 and 34.
- This was a text-level source/bibliography pass, not full page-image/audio QA.
- The current 40-draft sequence is not yet approved as the official course numbering; the historic 35–77 sequence and current draft identities need explicit reconciliation.
- No WAV listening or Harsin speaker approval is claimed.

## Learner access and dashboard

- Public Sorani overview/reader pages exist on the published site.
- The dashboard preview cards are still in PR #898 and are explicitly preview-only. They do not enable enrollment, saved progress, or assessment.
- No Laki course has been inserted into the Supabase course catalog or runtime registry in this workstream.

## Runtime activation — not yet complete

Both Supabase projects were inspected read-only:
- Test project has no Laki course/content/enrollment/progress rows.
- Production project has no Laki course/content/enrollment/progress rows.
- Test and Production use different completion-function implementations/security modes; they require separate reviewed migrations.
- The Test function delta is a `.sql.proposed` review artifact only. Live Test function-body comparison shows the existing logic is preserved when only the two proposed Laki branches and completion IDs are removed.
- The 20-case Test acceptance matrix has not been executed.
- No Test or Production migration was applied; no Auth users, profiles, enrollments, progress rows, or Laki lesson rows were created.

### Hard blockers before runtime activation

1. Repository migration directory has 37 files. Test history has 39 rows; Production has 66.
2. Exact local timestamp/version matches: Test 0; Production 10.
3. Normalized-name candidate matches: Test 8; Production 23. Name matches do not prove SQL-body equivalence.
4. Two local migration files share version `20261123230000`.
5. Each environment needs its own migration/body/effect reconciliation and a uniquely versioned migration sequence.
6. Test-only synthetic learner acceptance tests must pass before any Production change.
7. Production requires its own separate function delta and explicit final review.

No migration-history repair, `db push`, migration application, Production write, PR merge, or Pages deployment was performed as part of this checkpoint.

## Activation decision

**Current truthful status: Sorani course reading material is publicly available; dashboard discovery is proposed; learner enrollment/progress runtime is not activated.**

The user has asked to activate the courses. However, applying a migration while the histories are unreconciled and the local migration version is duplicated risks damaging the existing Kurmanji/Kelhuri production pathway. For that reason, no unsafe shortcut was taken. Activation is blocked by the technical gates above, not by missing audio: Sorani text work can continue independently of audio approval.

## Next required sequence

1. Reconcile the 8 Test and 23 Production same-name migration candidates against SQL bodies and live effects.
2. Resolve the duplicate local migration version without rewriting applied remote history.
3. Establish a canonical Test baseline; create and review a unique Test-only migration.
4. Apply only to Test, import idempotently, and execute the 20-case acceptance matrix with synthetic Test accounts.
5. Build a separate Production delta from Production's own function definitions and migration baseline.
6. Obtain final approval for Production application, content import, merge to `main`, and Pages deployment.
7. Verify the live site, enrollment, lesson gating, completion counts and learner progress after deployment.

## Key linked artifacts

- [Course 1 audit PR #891](https://github.com/avasinim/zanztkurd/pull/891)
- [Course 2 audit PR #890](https://github.com/avasinim/zanztkurd/pull/890)
- [Dashboard preview PR #898](https://github.com/avasinim/zanztkurd/pull/898)
- [Test runtime proposal PR #900](https://github.com/avasinim/zanztkurd/pull/900)
- [Migration provenance audit](Supabase_Migration_Provenance_Audit_2026-12-31.md)
- [Migration name reconciliation](Supabase_Migration_Name_Reconciliation_2026-12-31.md)
- [Migration live-effect reconciliation](../proposals/test-only/Supabase_Migration_Live_Effect_Reconciliation_2026-12-31.md) — eight named migrations found in both remote histories, 31 selected lesson rows with matching Test/Production hashes, and separate runtime-function security modes.
- [Eight-migration reconciliation ledger](../proposals/test-only/Eight_Migration_Reconciliation_Ledger_2026-12-31.md) — local Git blob IDs, Test/Production recorded versions, current effect evidence, and the safe decision not to rename or repair historical migrations yet.
- [Test function source comparison](Test_Laki_Runtime_Function_Source_Comparison_2026-12-31.md)
- [Test acceptance matrix](Laki_Test_Runtime_Acceptance_Matrix_2026-12-31.md)

**Final note:** This is a committed repository checkpoint and audit trail. It is not evidence that the runtime has been activated or that a full database backup was exported.


## CI verification addendum — 2026-12-31

The latest PR head `defc5b292544fac78fa6727d6b4465cc1578e3fd` completed four GitHub Actions runs successfully:

| Check | Run | Result |
|---|---:|---|
| Validate Avasin Laki pathway integration | [52980100044](https://github.com/avasinim/zanztkurd/actions/runs/52980100044) | Passed |
| Validate Laki test-only runtime preview | [52980099819](https://github.com/avasinim/zanztkurd/actions/runs/52980099819) | Passed |
| Stage curated GitHub Pages without Laki assessment keys | [52980099812](https://github.com/avasinim/zanztkurd/actions/runs/52980099812) | Passed |
| Validate lesson navigation | [52980099897](https://github.com/avasinim/zanztkurd/actions/runs/52980099897) | Passed |

The pathway validator checks the two course inventories (9 + 40 numbered drafts), the 20 + 45 reader resources, same-origin reader links, the non-activation manifest status, unset runtime IDs, absence of public assessment-key links, and public route/sitemap consistency. The runtime-preview workflow unit-tests the source-only contract and builds 49 protected HTML shells and a 49-lesson preview outside the repository; its own assertions explicitly require no runtime registration and no database writes.

These are source-level, preview, staging, and navigation checks. They do **not** prove a live Supabase migration, real learner enrollment/progress, scoring, speaker/audio approval, or public activation. The migration-history and environment-specific function blockers above remain unchanged. The successful staging workflow is not treated as a live Pages deployment.



## Appendix — complete migration name map (2026-12-31)

A full read-only mapping of all 37 local migration filenames against the current Test (39 rows) and Production (66 rows) histories has been added:

- [Complete local migration-to-history name reconciliation](../proposals/test-only/Complete_Local_Migration_History_Name_Map_2026-12-31.md)

This is a version/name mapping only; it does not establish remote SQL-body checksum equivalence. The duplicate local timestamp and environment-specific history differences remain unresolved. No database writes, history repairs, merge, or deployment were performed.
