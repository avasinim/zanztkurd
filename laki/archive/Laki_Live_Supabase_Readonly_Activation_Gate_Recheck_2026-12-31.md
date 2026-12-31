# Laki Courses — Live Supabase Read-only Activation Gate Recheck (2026-12-31)

## Scope and method

This is a fresh read-only recheck of the two Supabase projects connected to the Avasin repository. It supersedes older migration-count snapshots where the live count differs. Only metadata, catalog counts, function metadata, and Supabase security issue summaries were read. No SQL writes, migrations, grants, revokes, imports, enrollments, progress changes, or project settings changes were performed.

Projects checked:
- Test: `zanztkurd-kurmanji-test` (`juwsjljbdwyncicybwoq`)
- Production: `zanztkurd` (`hjpmorabqdhuchpnowiw`)

Both projects reported `ACTIVE_HEALTHY`.

## Live course/content counts

| Check | Test | Production |
|---|---:|---:|
| Registered course rows | 7 | 7 |
| Laki course rows (`laki-course-1`, `laki-course-2`) | 0 | 0 |
| Laki `lesson_content` rows | 0 | 0 |
| Laki enrollments | 0 | 0 |
| Laki lesson progress rows | 0 | 0 |
| All `lesson_content` rows | 65 | 139 |
| All enrollment rows | 1 | 14 |
| All lesson progress rows | 5 | 64 |

The Laki candidate course IDs are not registered in either database. The 49 generated lesson HTML files remain a repository/preview artifact and have not been imported into either database.

## Live migration history counts

| Environment | `supabase_migrations.schema_migrations` rows |
|---|---:|
| Test | 39 |
| Production | 66 |

These are live database migration-history row counts as of this check. They differ from older repository/local-file counts and must not be interpreted as proof that local migration files fully represent either database's migration provenance. Reconcile exact version/name lists and schema snapshots before designing or applying any Laki migration.

## Runtime function gate

The following public functions were inspected in both environments:
- `can_read_lesson_content(text, text)`
- `complete_lesson(text, text)`
- `enroll_in_course(text)`

None of the three function definitions contains either candidate Laki course ID (`laki-course-1` or `laki-course-2`). Therefore the existing reader/completion path is not yet Laki-enabled.

Observed security metadata:
- Test: `can_read_lesson_content` and `complete_lesson` are SECURITY INVOKER; `enroll_in_course` is SECURITY DEFINER.
- Production: all three are SECURITY DEFINER.
- All inspected functions have an empty configured `search_path`.
- For the inspected signatures, `anon` has no EXECUTE privilege; `authenticated` has EXECUTE.

Do not replace the Test wrappers with Production function bodies or homogenize security modes. Any eventual environment-specific migration must preserve each project's existing security model, auth checks, owner, grants, and search-path settings.

## Current security issue summaries

Supabase security issue checks completed in both projects:
- Test: 7 authenticated-callable SECURITY DEFINER warnings; leaked-password protection disabled.
- Production: 11 authenticated-callable SECURITY DEFINER warnings; leaked-password protection disabled.

These are existing project-level findings, not introduced by this read-only check. Review each function's intended authorization and body before changing permissions or security mode. Do not bulk-revoke EXECUTE or change unrelated auth settings as part of Laki activation.

## Release decision

**NOT READY for database activation in either environment.**

Blocking evidence:
1. Neither database has the two Laki course rows.
2. Neither database has any of the 49 Laki lesson content rows.
3. The current reader/completion functions do not recognize either Laki course ID.
4. Test/Production migration histories are 39/66 rows and still require exact provenance reconciliation with repository migrations and schema-only snapshots.
5. Authorization and sequential-progress acceptance tests have not been executed against synthetic Test accounts.

## Safe next sequence

1. Obtain and reconcile authoritative schema-only snapshots and exact migration version/name lists for Test and Production.
2. Build a Test-only migration that preserves Test's SECURITY INVOKER public wrappers and private SECURITY DEFINER completion helper.
3. Verify exact course IDs, globally unique lesson keys, reader authorization, sequential completion, cross-course isolation, and owner path with synthetic Test users.
4. Prepare a separate Production migration from the Production snapshot; do not copy the Test migration blindly.
5. Import only the 49 validated Sorani learner HTML records after Test passes; keep assessment/scoring disabled.
6. Require explicit approval before Production migration/content import, merging PR #847 to `main`, or deploying GitHub Pages.

This document records a read-only gate recheck only. It does not activate the Laki courses.
