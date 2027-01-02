# Laki Runtime Gate Snapshot — 2026-12-31

## Fresh read-only verification

Queried the connected Supabase Test project (zanztkurd-kurmanji-test) and Production project (zanztkurd) for the two proposed course IDs, laki-course-1 and laki-course-2.

| Environment | courses rows | lesson_content rows | enrollments rows | lesson_progress rows |
|---|---:|---:|---:|---:|
| Test | 0 | 0 | 0 | 0 |
| Production | 0 | 0 | 0 | 0 |

The query was read-only and scoped to those two course IDs. No data was inserted, updated, or deleted.

## Current release gates

| Gate | Current evidence | State |
|---|---|---|
| Public Sorani reading material | Existing public reader/overview links; pathway CI passes | Available |
| 49 protected shell preview | CI validates 9 + 40 shells and explicitly asserts no DB writes/runtime registration | Passed as preview only |
| Test runtime functions | Test-only SQL remains a .sql.proposed review artifact; no migration applied | Not active |
| Migration provenance | 37 local files vs 39 Test / 66 Production history rows; name/version mapping exists, SQL-body equivalence unresolved | Blocked |
| Duplicate local migration version | Two files share 20261123230000 | Blocked |
| Course catalog/content import | Zero Laki rows in both environments | Not done |
| Synthetic learner acceptance matrix | 20 cases documented, not executed | Not done |
| Production runtime delta | Must be derived separately from Production's own function definitions | Not authored/applied |
| Learner enrollment/progress | Zero Laki rows in both environments | Not active |
| Audio / Harsin speaker approval | Not verified; must not block Sorani text publication | Pending, non-blocking for Sorani |

## Interpretation

The four successful PR workflows prove source-level validation, navigation, preview-shell generation, and staging behavior. They do not prove database registration or learner functionality. The current live database state confirms that neither Test nor Production has any Laki course registration, lesson content, enrollment, or progress rows.

The 20-case acceptance matrix itself says it must not run until migration provenance is reconciled, a reviewed Test migration is applied, the Test course/content rows are imported, and dedicated synthetic Test-only learners exist. Those prerequisites are not met. Running the learner matrix now would be misleading because the Laki runtime entities do not exist.

## Safe next sequence

1. Resolve the duplicate local migration version and establish the authoritative Test baseline without rewriting already-applied history.
2. Obtain SQL-body provenance/checksum evidence for unresolved local/Test/Production migration candidates.
3. Author and review a uniquely versioned Test-only migration from the live Test function definitions.
4. Apply to Test only after approval, then idempotently import the 2 course rows and 49 learner lesson rows into Test.
5. Create synthetic Test-only learners and run all 20 acceptance cases, including security, cross-course isolation, completion counts, and regression checks.
6. Build a separate Production delta from Production's live function architecture and obtain explicit release approval.

## Safety record

This snapshot involved only reads. No migration was applied, no migration history was repaired, no course/content/enrollment/progress rows were written, no Auth users were created, and no merge or deployment occurred.