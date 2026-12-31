# Laki Test/Production Migration Ledger Exact Crosswalk — 2026-12-31

## Scope
Fresh read-only `list_migrations` results were parsed independently from:
- Test: `juwsjljbdwyncicybwoq`
- Production: `hjpmorabqdhuchpnowiw`

No SQL, schema, migration ledger, grants, project settings, or learner data were changed.

## Exact result
| Category | Count |
|---|---:|
| Test ledger entries | 39 |
| Production ledger entries | 66 |
| Migration names present in both | 17 |
| Shared names with identical version | 0 |
| Shared names with different versions | 17 |
| Test-only names | 22 |
| Production-only names | 49 |

**Critical finding:** all 17 migration names shared by Test and Production have different 14-digit versions. There are no exact version/name pairs shared between the two live ledgers. This is stronger than merely saying the ledgers have different counts: the same named migration was recorded under different versions in every shared-name case.

## Shared names — every version differs

| Migration name | Test version | Production version |
|---|---|---|
| activate_kurmanji_dengnasi_course_production | 20261124112742 | 20261124112806 |
| add_course2_lesson01_morpheme_segmentation_20261123 | 20261123084214 | 20261123084235 |
| clarify_kurmanji_course2_lesson10_nonverbal_negation_20261123 | 20261123083112 | 20261123083123 |
| classify_kurmanji_course2_lesson12_as_review_20261123 | 20261123082815 | 20261123082827 |
| correct_course2_lesson04_case_ezafe_20261123 | 20261123084921 | 20261123084926 |
| correct_course2_lesson05_ezafe_clarity | 20261123085446 | 20261123085602 |
| correct_kurmanji_course2_lesson11_word_order_20261123 | 20261123082158 | 20261123082224 |
| enforce_lesson_completion_prefix | 20261123091232 | 20261123091305 |
| enrich_course2_lesson02_affix_examples_20261123 | 20261123084500 | 20261123084505 |
| enrich_course2_lesson03_gender_number_ezafe_20261123 | 20261123084745 | 20261123084749 |
| enrich_course2_lesson07_pronouns_ergativity | 20261123085655 | 20261123085718 |
| fix_course2_lesson03_ezafe_table_headings | 20261123092121 | 20261123092131 |
| fix_course2_lessons09_11_sorani_spelling | 20261123085841 | 20261123085909 |
| narrow_kurmanji_course2_lesson06_scope_20261123 | 20261123082949 | 20261123082959 |
| standardize_course1_sorani_spelling | 20261123092605 | 20261123092625 |
| standardize_kurmanji_course2_lesson09_aspect_gloss_20261123 | 20261123083305 | 20261123083316 |
| sync_kurmanji_course1_content | 20261123090559 | 20261123090640 |

## Test-only migration names (22)
- activate_kurmanji_dengnasi_course — 20261124093604
- add_kelhuri_grammar_course_progress — 20261226070526
- add_kelhuri_orthography_12_progress — 20261230135316
- add_kurmanji_courses_and_protected_lessons_test — 20261020052024
- add_student_has_enrollment_rpc — 20261021051149
- enforce_full_lesson_prefix_progression — 20261121064227
- grant_lesson_prefix_helper_to_authenticated — 20261226112821
- harden_course_enrollment_test — 20261021111049
- harden_kelhuri_progress_rpc — 20261226071515
- lock_down_owner_admin_rpcs_test — 20261021070238
- mirror_production_rls_policies_for_kurmanji_test — 20261020052347
- reconcile_kurmanji_seed_content — 20261118062448
- register_kurmanji_test_courses — 20261021052625
- remove_redundant_student_enrollment_insert_policy_test — 20261021112047
- restore_owner_admin_dashboard_rpcs_test — 20261021070221
- restrict_anon_table_privileges_test — 20261021060103
- restrict_student_enrollment_insert_status — 20261021054729
- restrict_test_rpc_anon_execution — 20261020052056
- revoke_authenticated_truncate_test — 20261021111825
- test_baseline_schema — 20261020052016
- tighten_profile_trigger_and_course_indexes — 20261021053900
- validate_kurmanji_release_course_data_and_progression — 20261024121045

## Production-only migration names (49)
- activate_kelhuri_orthography_12_progress — 20261230140400
- add_academic_feedback_and_reactions — 20261010085738
- add_course_fk_indexes_and_optimize_rls — 20261008053944
- add_kurmanji_courses_and_protected_lessons — 20261024122051
- add_owner_site_feedback_moderation_rpcs — 20261010090909
- add_public_homepage_site_feedback — 20261010090624
- add_student_enrollment_access_rpc — 20261008141312
- admin_dashboard — 20261007152000
- admin_progress_reporting_consistency — 20261013085913
- align_course_2_to_source_lessons_25_27 — 20261011104927
- align_course_completion_and_harden_rpc — 20261008055104
- align_lesson_content_owner_rls — 20261010053830
- allow_completed_enrollments_to_read_lessons — 20261008140945
- allow_phone_verified_lesson_completion — 20261009084950
- allow_site_owner_to_bypass_lesson_completion_gates — 20261012113025
- allow_site_owner_to_bypass_lesson_prerequisite — 20261010052621
- allow_verified_phone_course_enrollment — 20261009084023
- change_owner_email — 20261007160000
- count_phone_verified_accounts_in_admin — 20261010074016
- create_public_academic_library — 20261010105417
- create_student_scoped_quiz_results — 20261009171955
- enable_kelhuri_grammar_progress — 20261226124934
- enforce_course1_owner_sequential_completion — 20261009091718
- enforce_sequential_lesson_content_access — 20261010053905
- ensure_site_owner_rls_bypass_for_admin_tables — 20261012113514
- fix_course2_lesson01_spelling — 20261123091515
- grant_public_access_to_homepage_site_feedback — 20261010091214
- harden_rpc_search_paths_preserve_signatures — 20261008061315
- harden_security_definer_rpc_permissions — 20261007133042
- harden_student_enrollment_function_search_path — 20261012113654
- index_lesson_content_course_id — 20261010073644
- make_site_owner_table_only_authority — 20261008054043
- optimize_library_books_owner_read_policy — 20261012113938
- optimize_user_rls_auth_uid_initplan — 20261008054015
- owner_only_lesson_content_updates — 20261010121241
- preserve_completed_course_enrollments — 20261007135545
- protect_academic_feedback_user_ids — 20261010085829
- protect_academic_reaction_identities — 20261010085813
- protect_lesson_content — 20261008113217
- reduce_overlapping_owner_rls_policies — 20261012113925
- remove_duplicate_lesson_navigation_from_content — 20261010053512
- restore_owner_admin_editor_roles — 20261008060447
- restrict_anon_lesson_access_rpc — 20261010073609
- restrict_anon_mutations_on_private_app_tables — 20261012113124
- restrict_legacy_academic_feedback_public_read — 20261014073809
- secure_public_academic_feedback_and_totals — 20261010090000
- split_public_and_owner_library_read_policies — 20261010105626
- tighten_academic_feedback_grants_and_index — 20261010090229
- tighten_public_table_grants_and_feedback_index — 20261012112911

## Consequence for Laki rollout
1. Do not replay the Test ledger into Production or Production into Test.
2. Do not infer that a same-named migration performed identical SQL. The ledger only records version/name; it does not prove SQL body equivalence.
3. Recover the exact SQL artifacts for each environment's applied history and reconcile against live schema. In particular, the 49 Production-only entries and 22 Test-only entries require explanation from their owning migration sources.
4. Build a separate additive Laki migration for each environment only after schema and provenance recovery. Preserve the distinct completion function architecture, grants, status CHECK values, index names, ownership, RLS, and empty search_path.
5. No Laki course registration/content import is safe to proceed until the above is reconciled and the Test acceptance matrix is executed.

## Repository and rollout status at audit time
- PR #847 branch: `docs/laki-course1-2-pathways-current-main-2026-12-31`
- Compare with `main`: 45 commits ahead, 2 behind, diverged.
- PR remains open and Draft.
- The latest archive-only commit had no new Actions run returned at the time of this note. Seven workflows had passed on the preceding commit `69a9d1a005bef07788e5f47ccd7f90384b2b472a`.
- No database write, migration, content import, merge to `main`, or Pages deployment occurred.

## Source limitation
This is a fresh exact crosswalk of the two live migration ledgers, not a complete schema dump or a recovery of missing SQL bodies. A schema-only export and exact historical migration SQL are still required.
