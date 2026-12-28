# Production migration recovery archive — 2026-12-28

**Status: non-executable evidence archive only.** Every recovered file ends in `.sql.txt` and is outside `supabase/migrations/`. Do not execute, rename into a migration directory, or use these files for `migration repair`, `db push`, or reset.

## Provenance
- Source: production project `hjpmorabqdhuchpnowiw`, table `supabase_migrations.schema_migrations`.
- Source fields: `version`, `name`, and `statements`.
- 34 records not mapped to existing local migrations by exact name or the previously verified 10 renamed-SQL mappings.
- Statement-array order is preserved. These are reconstructions from recorded statements, **not original migration file bytes**; original comments/formatting and exact file framing may be unavailable.
- The archive does not resolve migration-history drift or prove any SQL should be replayed.

## Privacy and sanitization
- Automated scans found no JWT-like token, private-key header, service-role key, password literal, API-key assignment, or bearer token.
- One record (`20261008060447_restore_owner_admin_editor_roles`) contained two email literals. Both were replaced with `[REDACTED_EMAIL]`; that text is intentionally not exact and must not be executed.
- Phone-like pattern scan found no matches. Automated scans cannot guarantee that every sensitive datum has been identified.

## Required review
1. Compare each recovered statement with deployment history, backups, and schema state.
2. Recover original migration files from source control/deployment records where possible.
3. Resolve the two known SQL-divergent same-name records and five local-only migrations separately.
4. Only after independent review, design a test-only migration reconciliation. No production writes are authorized by this archive.
