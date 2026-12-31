# Laki Migration Provenance — Live Inventory Recheck

**Date:** 2026-12-31  
**Repository base:** `main` at the time of inspection  
**Supabase Production:** `hjpmorabqdhuchpnowiw`  
**Supabase Test:** `juwsjljbdwyncicybwoq`

## Live migration counts

| Source | Count | Exact 14-digit version matches to local SQL |
|---|---:|---:|
| Production migration history | 66 | 10 |
| Test migration history | 39 | 0 |
| Local `supabase/migrations/*.sql` files | 37 | 36 unique prefixes |

The local directory has two SQL files sharing prefix `20261123230000`:
- `20261123230000_enforce_lesson_completion_prefix.sql`
- `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`

## Name-level matches

A matching migration name does not prove matching SQL, but it helps identify possible provenance links.

- 22 Production migration names match a local filename stem; only 10 of those have an exact 14-digit version match.
- 8 Test migration names match local filename stems, but none have the same version prefix. Their local prefixes differ from the Test history versions.
- The remaining live migration names have no local filename-stem match in the current repository tree.

## Implications

1. The current local migration directory is not a complete, authoritative reconstruction of Production migration history.
2. The Test migration history uses a distinct version sequence; it cannot be treated as a simple mirror of local or Production prefixes.
3. The duplicate local version prefix is itself a migration-history hazard.
4. Neither live project has any migration named for Laki; neither has `laki-course-1` or `laki-course-2` in `public.courses`.
5. Do not run `db push`, `apply_migration`, or a new Production migration based only on the current local folder or a guessed missing migration.

## Required recovery evidence

Before any schema migration:
- obtain a schema-only snapshot from each live project;
- recover the exact SQL/provenance for live migrations missing locally;
- resolve the duplicate local prefix;
- compare the resulting schema definitions, constraints, policies, function bodies, grants, default privileges, and exposed-schema settings separately for Production and Test;
- only then prepare a Test-only migration and validate it with synthetic accounts.

## Non-actions

This inventory was read-only. No migration, SQL write, schema export, database change, deployment, or learner-data mutation was performed. The migration counts are current list results and may change after future migrations.
