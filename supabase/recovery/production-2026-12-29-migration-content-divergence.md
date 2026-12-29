# Production Supabase migration content divergence — 2026-12-29

**Status: read-only evidence note. No database, migration history, project settings, secrets, or executable migration files were changed.**

## Scope

- Repository base: `main` at `8f43141855c6b2cdb160c6ed2221873fbe4c4065`.
- Production project: `hjpmorabqdhuchpnowiw`.
- Compared production `supabase_migrations.schema_migrations.statements` with repository migration files for a targeted set of shared version prefixes, using read-only SQL and GitHub file reads.
- This is a targeted content check, not a complete reconciliation of all 65 production records.

## Confirmed same-version content divergence

Version: `20261226124934`  
Name: `enable_kelhuri_grammar_progress`

The production migration history stores a single `DO $$ ... $$` statement which:
- iterates over the existing `public.can_read_lesson_content` and `public.complete_lesson` functions;
- reads their current definitions with `pg_get_functiondef`;
- checks whether the Kelhuri course identifier is already present;
- injects the 20-lesson Kelhuri branch into the existing function definitions using text replacement and dynamic `EXECUTE`;
- inserts the Kelhuri course row with `ON CONFLICT DO NOTHING`.

The repository file at `supabase/migrations/20261226124934_enable_kelhuri_grammar_progress.sql` instead:
- contains a reconstructed course-row upsert;
- defines replacement versions of the functions directly with `CREATE OR REPLACE FUNCTION`;
- is explicitly labelled in its own comments as reconstructed from the deployed function definition and course row, not as a verbatim recovery of the historical migration.

These are materially different SQL implementations, even though the version and name match. The local file's current header already acknowledges that it is reconstructed. Matching version/name therefore does not establish content equivalence or safe replay.

## Other inspected records

A targeted read-only retrieval covered these additional shared version prefixes:
- `20261007152000` — `admin_dashboard`
- `20261007160000` — `change_owner_email`
- `20261010073609` — `restrict_anon_lesson_access_rpc`
- `20261010073644` — `index_lesson_content_course_id`
- `20261011104927` — `align_course_2_to_source_lessons_25_27`
- `20261013085913` — `admin_progress_reporting_consistency`
- `20261024122051` — `add_kurmanji_courses_and_protected_lessons`

Retrieval alone is not recorded as proof of byte-for-byte or semantic equivalence for those files. They remain to be compared systematically. This note does not claim that the targeted set is exhaustive or that it resolves the previously recorded second SQL-divergent same-name case.

## Safety decision

- Do not run `migration repair`, `db push`, reset, or any migration replay to address this divergence.
- Do not replace the local file with the production statement automatically: the recorded production statement depends on the live function definitions at execution time, and the reconstructed local implementation is not the same operation.
- Preserve both records as evidence until the original migration source or a separately reviewed equivalence analysis is recovered.
- Any eventual reconciliation must be tested only in an explicitly authorized isolated test project, with a checkpoint and independent review. Production schema and migration history remain untouched.

## References

- Previous read-only inventory: `supabase/recovery/production-2026-12-29-migration-drift-audit.md`.
- Recovery archive: `supabase/recovery/production-2026-12-28/README.md`.
- Supabase migration history stores applied versions and statements; local files and remote history are separate records. See https://supabase.com/docs/reference/cli/supabase-migration-list and https://supabase.com/docs/guides/deployment/branching/github-integration.
