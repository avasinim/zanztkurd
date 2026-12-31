# Complete Local Migration-to-History Name Reconciliation — 2026-12-31

## Scope and method

Read-only comparison of all SQL filenames in `main:supabase/migrations/` against the current Supabase migration-history listings for:

- Test project `zanztkurd-kurmanji-test` (`juwsjljbdwyncicybwoq`): **39** recorded rows.
- Production project `zanztkurd` (`hjpmorabqdhuchpnowiw`): **66** recorded rows.
- Local repository `main`: **37** SQL files.

Matching is by normalized migration name (filename timestamp removed; known date suffix ignored where applicable). A name match is a candidate mapping only. The Management API history exposes version and name, not the SQL body or a checksum. Therefore this table does **not** prove that a remote applied SQL body equals the current Git file.

## Full local-file mapping

| Local migration file | Test history candidate(s) | Production history candidate(s) |
|---|---|---|
| `20261007152000_admin_dashboard.sql` | — | `20261007152000` / `admin_dashboard` |
| `20261007160000_change_owner_email.sql` | — | `20261007160000` / `change_owner_email` |
| `20261010060000_repair_site_owner_email_fallback.sql` | — | — |
| `20261010070000_allow_site_owner_to_bypass_lesson_prerequisite.sql` | — | `20261010052621` / `allow_site_owner_to_bypass_lesson_prerequisite` |
| `20261010073609_restrict_anon_lesson_access_rpc.sql` | — | `20261010073609` / `restrict_anon_lesson_access_rpc` |
| `20261010073644_index_lesson_content_course_id.sql` | — | `20261010073644` / `index_lesson_content_course_id` |
| `20261010074200_count_phone_verified_accounts_in_admin.sql` | — | `20261010074016` / `count_phone_verified_accounts_in_admin` |
| `20261010080000_remove_duplicate_lesson_navigation_from_content.sql` | — | `20261010053512` / `remove_duplicate_lesson_navigation_from_content` |
| `20261010090000_align_lesson_content_owner_rls.sql` | — | `20261010053830` / `align_lesson_content_owner_rls` |
| `20261010091000_enforce_sequential_lesson_content_access.sql` | — | `20261010053905` / `enforce_sequential_lesson_content_access` |
| `20261010110000_standardize_sabir_source_cards.sql` | — | — |
| `20261011104927_align_course_2_to_source_lessons_25_27.sql` | — | `20261011104927` / `align_course_2_to_source_lessons_25_27` |
| `20261013085913_admin_progress_reporting_consistency.sql` | — | `20261013085913` / `admin_progress_reporting_consistency` |
| `20261024122051_add_kurmanji_courses_and_protected_lessons.sql` | `20261020052024` / `add_kurmanji_courses_and_protected_lessons_test` | `20261024122051` / `add_kurmanji_courses_and_protected_lessons` |
| `20261123120000_correct_kurmanji_course2_lesson11_word_order.sql` | `20261123082158` / `correct_kurmanji_course2_lesson11_word_order_20261123` | `20261123082224` / `correct_kurmanji_course2_lesson11_word_order_20261123` |
| `20261123124000_classify_kurmanji_course2_lesson12_as_review.sql` | `20261123082815` / `classify_kurmanji_course2_lesson12_as_review_20261123` | `20261123082827` / `classify_kurmanji_course2_lesson12_as_review_20261123` |
| `20261123130000_narrow_kurmanji_course2_lesson06_scope.sql` | `20261123082949` / `narrow_kurmanji_course2_lesson06_scope_20261123` | `20261123082959` / `narrow_kurmanji_course2_lesson06_scope_20261123` |
| `20261123132000_clarify_kurmanji_course2_lesson10_nonverbal_negation.sql` | `20261123083112` / `clarify_kurmanji_course2_lesson10_nonverbal_negation_20261123` | `20261123083123` / `clarify_kurmanji_course2_lesson10_nonverbal_negation_20261123` |
| `20261123134000_standardize_kurmanji_course2_lesson09_aspect_gloss.sql` | `20261123083305` / `standardize_kurmanji_course2_lesson09_aspect_gloss_20261123` | `20261123083316` / `standardize_kurmanji_course2_lesson09_aspect_gloss_20261123` |
| `20261123140000_add_course2_lesson01_morpheme_segmentation.sql` | `20261123084214` / `add_course2_lesson01_morpheme_segmentation_20261123` | `20261123084235` / `add_course2_lesson01_morpheme_segmentation_20261123` |
| `20261123150000_enrich_course2_lesson02_affix_examples.sql` | `20261123084500` / `enrich_course2_lesson02_affix_examples_20261123` | `20261123084505` / `enrich_course2_lesson02_affix_examples_20261123` |
| `20261123160000_enrich_course2_lesson03_gender_number_ezafe.sql` | `20261123084745` / `enrich_course2_lesson03_gender_number_ezafe_20261123` | `20261123084749` / `enrich_course2_lesson03_gender_number_ezafe_20261123` |
| `20261123170000_correct_course2_lesson04_case_ezafe.sql` | `20261123084921` / `correct_course2_lesson04_case_ezafe_20261123` | `20261123084926` / `correct_course2_lesson04_case_ezafe_20261123` |
| `20261123190000_correct_course2_lesson05_ezafe_clarity.sql` | `20261123085446` / `correct_course2_lesson05_ezafe_clarity` | `20261123085602` / `correct_course2_lesson05_ezafe_clarity` |
| `20261123200000_enrich_course2_lesson07_pronouns_ergativity.sql` | `20261123085655` / `enrich_course2_lesson07_pronouns_ergativity` | `20261123085718` / `enrich_course2_lesson07_pronouns_ergativity` |
| `20261123210000_fix_course2_lessons09_11_sorani_spelling.sql` | `20261123085841` / `fix_course2_lessons09_11_sorani_spelling` | `20261123085909` / `fix_course2_lessons09_11_sorani_spelling` |
| `20261123220000_sync_kurmanji_course1_content.sql` | `20261123090559` / `sync_kurmanji_course1_content` | `20261123090640` / `sync_kurmanji_course1_content` |
| `20261123230000_enforce_lesson_completion_prefix.sql` | `20261123091232` / `enforce_lesson_completion_prefix` | `20261123091305` / `enforce_lesson_completion_prefix` |
| `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql` | `20261123092121` / `fix_course2_lesson03_ezafe_table_headings` | `20261123092131` / `fix_course2_lesson03_ezafe_table_headings` |
| `20261123233000_fix_course2_lesson01_spelling.sql` | — | `20261123091515` / `fix_course2_lesson01_spelling` |
| `20261123234000_standardize_course1_sorani_spelling.sql` | `20261123092605` / `standardize_course1_sorani_spelling` | `20261123092625` / `standardize_course1_sorani_spelling` |
| `20261123235900_correct_course1_lesson19_question_glosses.sql` | — | — |
| `20261124001000_correct_course1_lesson14_spi_gloss.sql` | — | — |
| `20261124003000_standardize_course2_sorani_spelling.sql` | — | — |
| `20261124130000_activate_kurmanji_dengnasi_course.sql` | `20261124093604` / `activate_kurmanji_dengnasi_course`; `20261124112742` / `activate_kurmanji_dengnasi_course_production` | `20261124112806` / `activate_kurmanji_dengnasi_course_production` |
| `20261226124934_enable_kelhuri_grammar_progress.sql` | — | `20261226124934` / `enable_kelhuri_grammar_progress` |
| `20261230140400_activate_kelhuri_orthography_12_progress.sql` | — | `20261230140400` / `activate_kelhuri_orthography_12_progress` |

## Findings

1. Local migration history has **37** files, while Test and Production report **39** and **66** applied-history rows respectively.
2. The two local files with the duplicate prefix `20261123230000` remain a hard local ordering/provenance defect:
   - `20261123230000_enforce_lesson_completion_prefix.sql`
   - `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`
3. Several local files have no direct name candidate in either history, including:
   - `20261010060000_repair_site_owner_email_fallback.sql`
   - `20261010110000_standardize_sabir_source_cards.sql`
   - `20261123235900_correct_course1_lesson19_question_glosses.sql`
   - `20261124001000_correct_course1_lesson14_spi_gloss.sql`
   - `20261124003000_standardize_course2_sorani_spelling.sql`
4. Some Production-only rows correspond to local migration files with different timestamp versions, while some Test-only rows represent test scaffolding or environment-specific repairs. These should not be treated as missing/failed migrations solely because names differ.
5. The two activation migrations for Kurmanji appear under environment-specific names/versions; they require source-level provenance review rather than filename normalization alone.
6. The earlier eight-migration ledger remains the stronger detailed record for the eight cross-environment same-name candidates, including local Git blob IDs and separate Test/Production versions.

## Decision

**Do not** rename files blindly, rewrite remote migration history, run `db push`, apply migrations, or merge the runtime proposal based on this mapping alone. Obtain the original deployed SQL artifacts or authoritative checksums for unresolved rows; then construct a canonical forward-only migration sequence. The duplicate local timestamp must be resolved by establishing the correct historical order and provenance first.

## Supabase change review

The Supabase changelog was checked before this read-only database inspection. The recent breaking changes found concern the HTTP extension, Storage signed URL token expiry, pg_net grants, CLI v3 behavior, and unrelated SDK changes; none changes the read-only migration-history listing used here. Current documentation was also searched for the Management API migration-history endpoint.

## Safety boundary

No SQL was applied. No database writes, history repairs, file renames, merges, or deployments were performed. This is a current snapshot of migration names and versions, not a database backup and not proof of body equivalence.
