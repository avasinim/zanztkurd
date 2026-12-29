# Production Supabase migration drift audit — 2026-12-29

**Status: read-only audit. No database, migration history, project settings, or secrets were changed.**

## Scope and evidence

- Repository ref audited: `main` at `fbc20b7abbb640a27f0bfce13c1fd0d7ab8744f0`.
- Supabase production project: `hjpmorabqdhuchpnowiw` (`zanztkurd`).
- Supabase test project: `juwsjljbdwyncicybwoq` (`zanztkurd-kurmanji-test`).
- GitHub Supabase Preview check on the production project failed with: `Remote migration versions not found in local migrations directory.`
- Read-only inventory on 2026-12-29 found 65 production migration-history records and 36 files in `supabase/migrations/`.
- Nine version prefixes are shared exactly; 56 production history versions have no exact-prefix file in the current local migration directory.
- The 36 local files contain 35 unique version prefixes: 26 local version prefixes are not present in production history.
- Two local files share the same version prefix, `20261123230000`:
  - `20261123230000_enforce_lesson_completion_prefix.sql`
  - `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`

These counts compare version prefixes only. They do not establish that differently timestamped files are semantically equivalent, nor that any SQL should be replayed.

## Existing recovery evidence

`supabase/recovery/production-2026-12-28/README.md` documents 34 recovered production migration statement records stored as non-executable `.sql.txt` evidence. It explicitly says these are reconstructions from recorded statements, not original migration file bytes; one recovered record contains redacted email literals and must not be executed. The archive itself warns that it does not resolve migration-history drift or prove that SQL should be replayed.

## Interpretation

The Supabase GitHub integration compares the migration versions recorded in the target project's history with files under `supabase/migrations`. Supabase's current GitHub-integration documentation states that a history version with no matching file causes the migration step to fail. The observed check output is consistent with that condition.

This is migration-history/repository drift. It is not evidence that the recent Laki assessment validator caused a schema problem. The failed check is associated with the production Supabase project, not the separate Kurmanji test project.

## Safe next steps (not performed)

1. Recover original migration files from source control/deployment records where possible; preserve the existing recovery archive unchanged.
2. Build a reviewed mapping for every production-only and local-only version, including SQL-equivalence checks for renamed or re-timestamped migrations.
3. Resolve the duplicate local version prefix before any migration tooling is run.
4. Test any proposed reconciliation only in an explicitly authorized isolated test environment, after a checkpoint and independent review.
5. Do not use `migration repair`, `db push`, reset, or placeholder/no-op migrations as a shortcut. Do not alter production migration history or schema as part of this audit.

## References

- Supabase GitHub integration — migrations and failure conditions: https://supabase.com/docs/guides/deployment/branching/github-integration
- Supabase branching overview: https://supabase.com/docs/guides/deployment/branching
- Existing recovery archive: `supabase/recovery/production-2026-12-28/README.md`
- Failed Supabase Preview check: https://github.com/avasinim/zanztkurd/runs/162294646155
