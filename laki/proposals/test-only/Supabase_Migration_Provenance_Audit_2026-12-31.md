# Supabase Migration Provenance Audit for Laki Runtime — 2026-12-31

Status: **read-only audit; no migration history was changed**.

## Sources inspected

- Repository `avasinim/zanztkurd`, `main`, directory `supabase/migrations/`.
- Supabase Test project `juwsjljbdwyncicybwoq`, project name `zanztkurd-kurmanji-test`.
- Supabase Production project `hjpmorabqdhuchpnowiw`, project name `zanztkurd`.
- Supabase documentation for migration history and CLI v3 behavior.

## Exact-version comparison

| Source | Count |
|---|---:|
| SQL migration files in repository `main` | 37 |
| Migration-history rows in Test | 39 |
| Test history versions exactly matching a tracked repository filename | 0 |
| Migration-history rows in Production | 66 |
| Production history versions exactly matching a tracked repository filename | 10 |

These are exact timestamp/version comparisons, not semantic equivalence. Similar migration names with different timestamps are not automatically the same migration.

### Local duplicate version defect

Two tracked SQL files share version `20261123230000`:

- `20261123230000_enforce_lesson_completion_prefix.sql`
- `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`

This duplicate must be resolved in the repository migration sequence before using it as a canonical CLI migration set. Do not arbitrarily rename or rewrite historical files until their applied status and dependency order are established.

### Test history not represented by exact local versions

The Test history contains 39 entries, all with versions absent from the 37 tracked local filenames. It begins with a Test-specific baseline at `20261020052016`, then Test-specific setup and hardening entries. It also contains Kurmanji and Kelhuri changes whose local repository equivalents may use different timestamps or names.

### Production history not represented by exact local versions

Production has 66 history rows; 56 do not exactly match tracked local versions. The history includes earlier security, RLS, Auth, feedback, library, course, and lesson-content migrations. Some later Kurmanji content migrations have corresponding local files under different timestamps. This does not establish whether the SQL effects are identical.

## Interpretation

1. The repository's current `supabase/migrations/` directory is **not a clean, exact timestamp mirror** of either hosted project's migration history.
2. Test and Production have distinct migration histories and function-security implementations; they must not share one blindly generated migration.
3. Do not run `supabase migration repair`, `db push`, `db pull`, or `apply_migration` as a shortcut. Repair changes migration-history metadata; push/pull can alter remote state or history. First reconstruct the canonical baseline and classify every discrepancy.
4. Supabase CLI v3 now defaults database commands to the local stack; hosted targets require explicit `--remote`, and hosted mutations require confirmation. Any future CLI workflow must pin and record the CLI version and explicitly name the target project.
5. A clean Laki migration version must be chosen only after the duplicate timestamp and historical provenance are reconciled.

## Recommended recovery sequence

1. Preserve immutable exports of both projects' migration history rows and schema-only snapshots.
2. Build a reconciliation ledger: local file, Test history row, Production history row, semantic match evidence, checksum, dependencies, and decision.
3. Resolve the duplicate local version without rewriting already-applied history.
4. Establish separate canonical baselines for Test and Production.
5. Only then create a fresh Test migration with a unique version and apply it to Test after review.
6. Run the 20-case Test acceptance matrix; retain read-back evidence for function source, SECURITY modes, ACLs, RLS, and `search_path`.
7. Author a separate Production delta from Production's own definitions and history. Do not apply it without explicit release approval.

## Laki runtime status

- 49 candidate Laki lesson keys: unique, no collision with current `lesson_content.lesson_key` values in either environment.
- Neither environment currently contains the two Laki course rows or Laki lesson-content/enrollment/progress rows.
- The Test function delta remains a review-only `.sql.proposed` file outside `supabase/migrations/`.
- No migration was applied, no migration history repaired, no content imported, no learner accounts created, and no Production or Pages deployment performed.

## Supabase CLI v3 compatibility note

Supabase's current CLI v3 guidance states that database commands target the local stack by default; use `--remote` to target a hosted project. Hosted mutations prompt for confirmation and unattended runs require `--yes`. This audit used the connected Supabase read-only migration-history listing and did not run CLI mutations.

References:
- https://supabase.com/docs/reference/cli/supabase-migration-list
- https://supabase.com/docs/reference/cli/supabase-migration-repair
- https://supabase.com/docs/guides/local-development/cli/migrating-to-v3
- https://supabase.com/changelog/supabase-cli-v3
