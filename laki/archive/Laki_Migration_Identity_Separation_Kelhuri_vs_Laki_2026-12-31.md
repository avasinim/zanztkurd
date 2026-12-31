# Laki Runtime — Migration Identity Separation and Course-Scope Check
Date: 2026-12-31
Branch: `audit/laki-course1-topic20-24-review-2026-12-30`
Scope: read-only cross-check of live migration ledger against repository migration source and course identity. No database writes.

## Key finding: latest migration records are Kelhuri, not Laki
The live migration ledgers end with different course-specific migration records:

| Environment | Latest migration | Name |
|---|---|---|
| Production | `20261230140400` | `activate_kelhuri_orthography_12_progress` |
| Test | `20261230135316` | `add_kelhuri_orthography_12_progress` |

These records concern the **Kelhuri orthography course**. They are not Laki course migrations and must not be counted as progress toward activating `laki-course-1` or `laki-course-2`.

The repository source `supabase/migrations/20261230140400_activate_kelhuri_orthography_12_progress.sql` (main branch blob SHA `265b26b69a76649252cde30ef16f8762ff849db9`) inserts course ID `kelhuri-orthography-12` and adds its 12 lesson keys to `public.complete_lesson`. The corresponding course appendix reports the production migration as applied and names `kelhuri-grammar-20` and `kelhuri-orthography-12`. Neither is a Laki course ID.

## Production/Test mismatch
- Production records version `20261230140400`; Test records `20261230135316`. Their version strings and names differ, so they are not a same-version mirror.
- The repository search located the production migration source. No matching test migration file was located in the current indexed repository search for `20261230135316 add_kelhuri_orthography_12_progress`; absence from search is not proof that no file exists on every branch.
- The Production migration source replaces the shared `complete_lesson` function and includes multiple course branches. Any Laki migration must be based on the exact current remote function definition and must preserve all existing course paths, including the distinct Kelhuri and Kurmanji identifiers.
- The earlier 67-versus-41 migration-count difference remains migration-history drift, not proof of a failed migration.

## Laki-specific implications
1. Do not reuse `kelhuri-orthography-12`, `kelhuri-grammar-20`, or `orthography-kurdik` for either Laki course.
2. Do not interpret the newest Production/Test migration entries as Laki activation.
3. Keep the candidate Laki IDs `laki-course-1` and `laki-course-2` unregistered until curriculum and runtime gates are satisfied.
4. A future Laki migration must be a separately versioned, reviewed change against the exact live `can_read_lesson_content` and `complete_lesson` definitions, with an isolated staging test and a verified rollback.
5. Preserve the current finding that neither environment had Laki course/content/enrollment/progress records in the previous live read-only query.

## Verification limits
- Live migration lists were read directly from both Supabase projects.
- The production migration file and Kelhuri course appendix were fetched from the repository's `main` branch. They establish that this particular migration belongs to Kelhuri, not Laki.
- This check did not execute the migration, modify either database, change migration history, alter learner records, or deploy Pages.
- This check did not prove full parity of all 67/41 migration records or inspect every remote function definition again.

## Decision
**Laki activation remains blocked.** The newest migration records are for a separate Kelhuri course. Migration-history drift and exact remote-function provenance still need reconciliation before any Laki runtime migration can be safely authored.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
