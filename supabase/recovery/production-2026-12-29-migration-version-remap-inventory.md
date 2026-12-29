# Production migration version remap inventory — 2026-12-29

**Read-only inventory. No database, migration history, executable migration, project setting, or secret was changed.**

## Baseline

- Repository: `avasinim/zanztkurd`
- Audited main commit: `494cddbfc44794f47a535282c6cb78efaebe28b3`
- Production project: `hjpmorabqdhuchpnowiw`
- Read-only migration inventory: 65 production records; 36 local SQL files.
- Nine production versions have an exact local version-prefix match.
- Fifty-six production records have no exact local version-prefix match.
- Twenty-six unique local version prefixes are absent from production history; there are 27 local files in this group because two files share prefix `20261123230000`.

## Same-name, different-version candidates

Thirteen of the 56 production-only version prefixes have a local file with the exact same migration name but a different timestamp. These are candidates for historical remapping, **not yet proof of SQL equivalence**.

| Production version | Migration name | Local file version |
|---|---|---|
| 20261010052621 | allow_site_owner_to_bypass_lesson_prerequisite | 20261010070000 |
| 20261010053512 | remove_duplicate_lesson_navigation_from_content | 20261010080000 |
| 20261010053830 | align_lesson_content_owner_rls | 20261010090000 |
| 20261010053905 | enforce_sequential_lesson_content_access | 20261010091000 |
| 20261010074016 | count_phone_verified_accounts_in_admin | 20261010074200 |
| 20261123085602 | correct_course2_lesson05_ezafe_clarity | 20261123190000 |
| 20261123085718 | enrich_course2_lesson07_pronouns_ergativity | 20261123200000 |
| 20261123085909 | fix_course2_lessons09_11_sorani_spelling | 20261123210000 |
| 20261123090640 | sync_kurmanji_course1_content | 20261123220000 |
| 20261123091305 | enforce_lesson_completion_prefix | 20261123230000 |
| 20261123091515 | fix_course2_lesson01_spelling | 20261123233000 |
| 20261123092131 | fix_course2_lesson03_ezafe_table_headings | 20261123230000 |
| 20261123092625 | standardize_course1_sorani_spelling | 20261123234000 |

## Targeted SQL review

The production statements and corresponding local files were retrieved read-only for the first five candidates in the table. The executable SQL bodies appear aligned in the inspected excerpts; local comments and formatting differ. This is a preliminary manual comparison, not a byte-for-byte proof, a complete semantic proof, or authorization to change migration history.

The remaining eight same-name candidates have not yet received the same SQL-body comparison. All 43 other production-only versions have no exact same-name local file in this inventory. They may have differently named equivalents, may be represented in recovery records, or may lack a recoverable local source; each needs independent evidence.

## Duplicate local version collision

Two distinct local files share version prefix `20261123230000`:
- `20261123230000_enforce_lesson_completion_prefix.sql`
- `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`

The production history contains distinct versions for these two migration names (`20261123091305` and `20261123092131`). The current local timestamp collision must be resolved only after a complete source/history review and a separately approved test plan. Do not silently rename either file.

## Decision and safe next steps

1. Preserve this inventory as evidence.
2. Complete SQL-body comparisons for the remaining eight same-name candidates.
3. Search source-control/deployment records for original files corresponding to the 43 unmapped production names.
4. Compare the 26 local-only unique versions against production statements and deployment evidence; do not assume they are unrun or safe to apply.
5. Keep the duplicate timestamp unresolved until the historical source is recovered.
6. Do not use `migration repair`, `db push`, reset, placeholder migrations, or replay to force alignment. No production or test database operation is proposed by this report.

Supabase documents that a history version without a matching migration file fails the branching migration step. That explains the integration failure mode but does not determine which local files are semantically equivalent.
