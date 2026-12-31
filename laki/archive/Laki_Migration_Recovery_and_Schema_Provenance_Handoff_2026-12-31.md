# Laki Activation — Migration Recovery and Schema Provenance Handoff
Date: 2026-12-31
Branch: `audit/laki-course1-topic20-24-review-2026-12-30`
Scope: repository evidence synthesis; no database writes or migration-history changes.

## Executive decision
Laki protected-runtime activation remains blocked. The blocker is not solved by adding two course rows or by adding branches to a guessed copy of the RPCs. Production migration history, repository migration files, and the original lesson-content table DDL are not yet reconciled sufficiently to create a safe executable migration.

## Reconciled facts from existing evidence

### Migration history
- The 2026-12-29 production inventory records 65 production migration versions and 36 local SQL files at the time of that inventory.
- It records 9 exact version-prefix matches, 56 production versions without an exact local prefix match, and 26 unique local-only prefixes (27 files, because two files share prefix `20261123230000`).
- Thirteen same-name/different-version candidates were reviewed: 12 match after outer-whitespace trimming; the remaining one (`20261123091305` versus local `20261123230000_enforce_lesson_completion_prefix.sql`) has normalized SQL-body equality after removing line comments and normalizing whitespace. The earlier claim that its enrollment guard differed was explicitly corrected.
- The duplicate local version collision remains unresolved: `20261123230000_enforce_lesson_completion_prefix.sql` and `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql` share a version prefix.
- The inventory's later review accounts for 22 SQL remap candidates and 33 production records without a direct local-file match; current-catalog evidence exists for some historical effects but cannot reconstruct original file bytes or prove the complete order.
- A separate same-version divergence is confirmed for `20261226124934_enable_kelhuri_grammar_progress`: production history stores a dynamic `DO $$` migration that edits existing function definitions, while the repository file is a reconstructed static `CREATE OR REPLACE FUNCTION` implementation. These are materially different operations.
- Production and test histories differ. The latest read-only recheck recorded 65 production migration records and 41 test records.

### Lesson-content schema provenance
- The repository's 2026-11-16 handoff concludes that `public.lesson_content` existed in the live environment before the Kurmanji integration.
- The original `CREATE TABLE` DDL and its origin were not found in the inspected tracked repository history.
- The handoff requests a schema-only export of the current relation, including columns/types/defaults, constraints/indexes, owner, RLS/policies, table and column grants, triggers, and dependent functions/views.
- Therefore, do not infer the exact unique constraint, upsert conflict target, column defaults, or policy dependencies from the browser query alone.

### Laki runtime
- Candidate IDs are `laki-course-1` (9 lessons) and `laki-course-2` (40 lessons); all 49 manifest entries remain draft-only with null runtime IDs and keys.
- Browser routes and the completion UI recognize the candidate IDs, but the committed `can_read_lesson_content` and `complete_lesson` server functions do not.
- Prior live read-only inspection found no Laki course row or Laki lesson-content row in either environment.
- Course 1 syllabus completeness and Course 2 source/provenance review remain independent content-release gates.
- Assessment remains disabled; no public answer key should be imported.

## Corrections to avoid repeating
1. Do not describe `20261123091305` as an enrollment-guard mismatch; the later direct comparison corrected that claim.
2. Do not say all 56 unmatched production versions are lost or have no semantic counterpart. The inventory includes remap candidates and later current-catalog evidence.
3. Do not say the migration histories have been reconciled. They have not.
4. Do not treat the reconstructed recovery SQL files as executable migrations.
5. Do not treat the presence of Laki route handlers as proof of database registration or learner activation.

## Safe next actions, in order
1. Obtain and archive the original `public.lesson_content` DDL or a fresh schema-only export from each environment. Compare relation definition, indexes/constraints, RLS policies, grants, triggers, and dependent functions.
2. Obtain the authoritative migration history and exact current function definitions for both environments. Preserve the remote statements as evidence; compare the 2026-12-26 dynamic migration and all later replacements explicitly.
3. Resolve the duplicate local version prefix using original source-control/deployment evidence. Do not silently rename or reorder files.
4. Reconcile the 65-production/41-test migration histories through a separately reviewed recovery plan. Do not use `migration repair`, `db push`, reset, or replay to manufacture alignment.
5. Only after those gates, draft a new Laki-specific migration against the verified live definitions and schema. Test in an isolated project with synthetic users and the full 14-case matrix in `Laki_Runtime_Migration_Design_and_Test_Contract_2026-12-31.md`.
6. Require independent review and explicit approval before any test-environment write; require separate approval and verified rollback before production.
7. Keep both courses unavailable to learners until server-side access, sequential completion, source mapping, enrollment, and assessment security pass.

## Current release state
**NOT READY — no executable Laki migration should be applied yet.** This is a governance and evidence handoff, not an activation. No database, migration ledger, course, enrollment, progress row, learner record, or deployment was changed.

## Related evidence
- `supabase/recovery/production-2026-12-29-migration-version-remap-inventory.md`
- `supabase/recovery/production-2026-12-29-migration-content-divergence.md`
- `docs/LESSON-CONTENT-PRE-KURMANJI-EXISTENCE-AND-MISSING-DDL-OWNER-HANDOFF-2026-11-16.md`
- `laki/archive/Laki_Protected_Runtime_Source_Audit_2026-12-31.md`
- `laki/archive/Laki_Runtime_Migration_Design_and_Test_Contract_2026-12-31.md`
- `laki/archive/Laki_Supabase_Runtime_Readiness_ReadOnly_Recheck_2026-12-30.md`

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
