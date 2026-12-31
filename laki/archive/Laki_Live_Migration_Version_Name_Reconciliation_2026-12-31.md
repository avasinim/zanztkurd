# Laki — Live Supabase Migration Version/Name Reconciliation (2026-12-31)

## Scope

This is a fresh read-only comparison of the exact migration version/name pairs returned by Supabase for the Test and Production projects against SQL migration filenames present in the repository `main` tree at the time of this check.

Projects:
- Test: `juwsjljbdwyncicybwoq`
- Production: `hjpmorabqdhuchpnowiw`

Repository source: `supabase/migrations/*.sql` on `main`.

This comparison checks filename identity only. It does not compare SQL bodies, prove schema equivalence, or establish that a missing local file was never applied. No migration history, schema, data, grants, or project settings were changed.

## Counts

| Metric | Test | Production |
|---|---:|---:|
| Live Supabase migration rows | 39 | 66 |
| SQL migration files on repository main | 37 | 37 |
| Exact version AND name matches | 0 | 9 |
| Live rows with no same-version local filename | 39 | 56 |
| Same version but different name | 0 | 1 |
| Local filenames with no same-version live row | 37 | 27 |
| Duplicate local version identifiers on PR branch | 0 | 0 |

The repository `main` tree contains 37 SQL migration files but only 36 unique version identifiers because two different files use version `20261123230000`. On the PR branch, this collision has now been resolved without rewriting history: `fix_course2_lesson03_ezafe_table_headings.sql` was moved to the unused version `20261123230100`. The original `enforce_lesson_completion_prefix` migration retains `20261123230000`. The new version is absent from both live Test and Production migration histories. The branch now has 37 unique local version identifiers; `main` remains unchanged until the PR is reviewed and merged.

## Test findings

All 39 live Test migration version/name pairs have no same-version local filename. The live Test history is environment-specific, with names such as `test_baseline_schema`, `register_kurmanji_test_courses`, and Test-specific security hardening. This does not mean the Test database has no schema; it means the current shared local migration directory is not a matching representation of its migration history.

## Production findings

Production has 9 exact version/name matches, 56 live rows without a same-version local filename, and one version/name mismatch:

| Version | Live Production name | Repository filename name |
|---|---|---|
| `20261010090000` | `secure_public_academic_feedback_and_totals` | `align_lesson_content_owner_rls` |

The mismatch is an identity conflict, not proof that either SQL body matches the other. Do not rename or replay either migration based only on this result.

Production also has 27 local migration filenames with no same-version live row. Several local versions differ from the live production versions around the November course-content edits; names that appear semantically similar are not sufficient evidence of identity.

## Decision

**Migration provenance is unresolved in both environments. Do not apply, repair, mark-applied, or replay migrations based on filename matching alone.**

In particular:
1. Do not run the shared repository migration directory against Test as if it were a Test baseline.
2. Do not copy Production migration history to Test or vice versa.
3. Do not mark missing migrations as applied to silence drift.
4. Do not rename the version/name mismatch without inspecting historical SQL and schema state.
5. Obtain authoritative schema-only dumps and exact migration SQL artifacts from each environment; compare definitions and data-independent state before building environment-specific Laki migrations.

## Safe Laki activation path

1. The duplicate local version has been resolved on the PR branch as `20261123230100`; after review/merge, verify the same unique-version inventory on `main`.
2. Recover or reconstruct the Test migration provenance from its environment-specific baseline and migration artifacts.
3. Recover the Production migration SQL for the 56 live versions absent locally and inspect the single name mismatch.
4. Compare schema-only snapshots for both environments, especially RLS policies, function bodies/security modes, grants, triggers, defaults, and indexes.
5. Build a separate Test-only Laki migration that preserves Test's SECURITY INVOKER public wrappers and private SECURITY DEFINER helper.
6. Execute the synthetic-user authorization and sequential-progress test matrix in Test before any Production work.
7. Prepare a separate Production migration from Production's own verified snapshot.
8. Keep learner scoring disabled. Do not import Laki content or change Production until the Test gate passes and the required release authorization is explicit.

This archive is an evidence record, not a migration or activation operation.
