# Migration Reconciliation — Name-Level Follow-up — 2026-12-31

This supplements `Supabase_Migration_Provenance_Audit_2026-12-31.md`. It corrects an ambiguity in the first report: **zero exact version/timestamp matches** does not mean there are zero same-name migration records.

## Matching method

- Repository inventory: 37 `.sql` files under `supabase/migrations/` on `main`.
- Remote inventories: Test 39 rows; Production 66 rows.
- Compared normalized migration names after removing timestamp prefixes, `.sql`, separators, and environment suffixes `_test` / `_production`.
- A name match is only a **candidate identity**. It does not prove SQL body equality, checksum equality, or that the file is the exact SQL applied remotely.

## Results

| Measure | Test | Production |
|---|---:|---:|
| Remote migration rows | 39 | 66 |
| Local files with at least one normalized-name match | 9 | 23 |
| Exact timestamp/version matches | 0 | 10 |
| Remote rows with no exact local filename version | 39 | 56 |

## Candidate same-name pairs

### Test

| Local repository file | Remote history row |
|---|---|
| `20261024122051_add_kurmanji_courses_and_protected_lessons.sql` | `20261020052024 add_kurmanji_courses_and_protected_lessons_test` |
| `20261123190000_correct_course2_lesson05_ezafe_clarity.sql` | `20261123085446 correct_course2_lesson05_ezafe_clarity` |
| `20261123200000_enrich_course2_lesson07_pronouns_ergativity.sql` | `20261123085655 enrich_course2_lesson07_pronouns_ergativity` |
| `20261123210000_fix_course2_lessons09_11_sorani_spelling.sql` | `20261123085841 fix_course2_lessons09_11_sorani_spelling` |
| `20261123220000_sync_kurmanji_course1_content.sql` | `20261123090559 sync_kurmanji_course1_content` |
| `20261123230000_enforce_lesson_completion_prefix.sql` | `20261123091232 enforce_lesson_completion_prefix` |
| `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql` | `20261123092121 fix_course2_lesson03_ezafe_table_headings` |
| `20261123234000_standardize_course1_sorani_spelling.sql` | `20261123092605 standardize_course1_sorani_spelling` |
| `20261124130000_activate_kurmanji_dengnasi_course.sql` | `20261024121045 validate_kurmanji_release_course_data_and_progression` and `20261124112742 activate_kurmanji_dengnasi_course_production` are not the same normalized name; see note below. |

**Correction:** The ninth apparent Test pair above is not a normalized-name match. The verified Test normalized-name match count is **8**, not 9. The activation migration has no same-name Test history row. The list above is retained to make the rejected candidate explicit.

### Production

| Local repository file | Remote history row |
|---|---|
| `20261007152000_admin_dashboard.sql` | `20261007152000 admin_dashboard` |
| `20261007160000_change_owner_email.sql` | `20261007160000 change_owner_email` |
| `20261010070000_allow_site_owner_to_bypass_lesson_prerequisite.sql` | `20261010052621 allow_site_owner_to_bypass_lesson_prerequisite` |
| `20261010073609_restrict_anon_lesson_access_rpc.sql` | `20261010073609 restrict_anon_lesson_access_rpc` |
| `20261010073644_index_lesson_content_course_id.sql` | `20261010073644 index_lesson_content_course_id` |
| `20261010074200_count_phone_verified_accounts_in_admin.sql` | `20261010074016 count_phone_verified_accounts_in_admin` |
| `20261010080000_remove_duplicate_lesson_navigation_from_content.sql` | `20261010053512 remove_duplicate_lesson_navigation_from_content` |
| `20261010090000_align_lesson_content_owner_rls.sql` | `20261010053830 align_lesson_content_owner_rls` |
| `20261010091000_enforce_sequential_lesson_content_access.sql` | `20261010053905 enforce_sequential_lesson_content_access` |
| `20261011104927_align_course_2_to_source_lessons_25_27.sql` | `20261011104927 align_course_2_to_source_lessons_25_27` |
| `20261013085913_admin_progress_reporting_consistency.sql` | `20261013085913 admin_progress_reporting_consistency` |
| `20261024122051_add_kurmanji_courses_and_protected_lessons.sql` | `20261024122051 add_kurmanji_courses_and_protected_lessons` |
| `20261123190000_correct_course2_lesson05_ezafe_clarity.sql` | `20261123085602 correct_course2_lesson05_ezafe_clarity` |
| `20261123200000_enrich_course2_lesson07_pronouns_ergativity.sql` | `20261123085718 enrich_course2_lesson07_pronouns_ergativity` |
| `20261123210000_fix_course2_lessons09_11_sorani_spelling.sql` | `20261123085909 fix_course2_lessons09_11_sorani_spelling` |
| `20261123220000_sync_kurmanji_course1_content.sql` | `20261123090640 sync_kurmanji_course1_content` |
| `20261123230000_enforce_lesson_completion_prefix.sql` | `20261123091305 enforce_lesson_completion_prefix` |
| `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql` | `20261123092131 fix_course2_lesson03_ezafe_table_headings` |
| `20261123233000_fix_course2_lesson01_spelling.sql` | `20261123091515 fix_course2_lesson01_spelling` |
| `20261123234000_standardize_course1_sorani_spelling.sql` | `20261123092625 standardize_course1_sorani_spelling` |
| `20261124130000_activate_kurmanji_dengnasi_course.sql` | `20261124112806 activate_kurmanji_dengnasi_course_production` |
| `20261226124934_enable_kelhuri_grammar_progress.sql` | `20261226124934 enable_kelhuri_grammar_progress` |
| `20261230140400_activate_kelhuri_orthography_12_progress.sql` | `20261230140400 activate_kelhuri_orthography_12_progress` |

## Corrected interpretation

- The first audit's `0` Test and `10` Production figures were **exact version/timestamp matches only**.
- Normalized-name comparison finds **8 same-name candidate files in Test** and **23 in Production**.
- These candidates still require SQL-body comparison and schema/effect verification. A matching name alone cannot safely justify migration-history repair.
- Repository history still has a duplicate local version `20261123230000`, which must be resolved before using this directory as a canonical migration sequence.
- No remote history, schema, data, or repository `main` branch was modified by this follow-up.
