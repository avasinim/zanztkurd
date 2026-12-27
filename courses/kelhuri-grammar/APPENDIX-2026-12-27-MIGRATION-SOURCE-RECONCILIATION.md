# Kelhuri migration-source reconciliation
Date: 2026-12-27

## What was repaired

- Restored a checked-in file at `supabase/migrations/20261226124934_enable_kelhuri_grammar_progress.sql`, matching the version and name already present in the production migration history.
- Important provenance: the original historical SQL file was missing from GitHub. The checked-in SQL is a **reconstruction** from the deployed production `public.complete_lesson(text,text)` definition and verified course row, not a verbatim recovery of the original file.
- The reconstructed migration inserts/updates the 20-lesson Kelhuri course record and installs the deployed completion RPC behavior, including the 20 ordered lesson keys, enrollment/verification gates, sequential completion check, progress write, and course completion status update.
- Updated `supabase/schema.sql` so a fresh baseline also seeds the Kelhuri course and recognizes its 20 lesson keys when completing lessons.

## Production safety

- Production already has migration version `20261226124934`; the restored file is for source-history reconciliation. **Do not reapply it to production.**
- No SQL was executed against production during this repository repair.
- No enrollment or lesson-progress records were changed.

## Remaining checks

- CI must parse/validate the reconstructed SQL and the schema baseline.
- A clean ephemeral/test database replay should be used to validate the reconstructed migration against the preceding schema. The migration must not be replayed against production.
- The signed-in verified learner acceptance test remains outstanding.
