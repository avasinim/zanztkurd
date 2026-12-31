# Laki Live Migration History — Exact Version and Name Diff

**Date:** 2026-12-31  
**Scope:** Read-only comparison of the live Supabase migration ledgers for Production and Test  
**Production project:** `hjpmorabqdhuchpnowiw`  
**Test project:** `juwsjljbdwyncicybwoq`  
**Status:** Provenance blocker; no migration was applied

## 1. Exact live results

The live migration ledgers were retrieved independently using the Supabase migration-list operation and compared by both version and migration name.

| Measure | Production | Test |
|---|---:|---:|
| Migration rows | 66 | 39 |
| Exact version strings shared | `0` | `0` |
| Exact migration names shared | `17` | `17` |
| Unique names in this environment | 49 | 22 |

There are **zero exact version-string matches** between the two live ledgers. Seventeen migration names appear in both environments, but every one of those 17 names has a different version string in Production and Test. The shared names are listed below.

This means the two ledgers are not a single common migration sequence with a few pending migrations. Test has a separately versioned migration history and cannot be treated as a byte-for-byte migration-history mirror of Production.

## 2. Shared migration names with different version strings

| Migration name | Production version | Test version |
|---|---|---|
| correct_kurmanji_course2_lesson11_word_order_20261123 | 20261123082224 | 20261123082158 |
| classify_kurmanji_course2_lesson12_as_review_20261123 | 20261123082827 | 20261123082815 |
| narrow_kurmanji_course2_lesson06_scope_20261123 | 20261123082959 | 20261123082949 |
| clarify_kurmanji_course2_lesson10_nonverbal_negation_20261123 | 20261123083123 | 20261123083112 |
| standardize_kurmanji_course2_lesson09_aspect_gloss_20261123 | 20261123083316 | 20261123083305 |
| add_course2_lesson01_morpheme_segmentation_20261123 | 20261123084235 | 20261123084214 |
| enrich_course2_lesson02_affix_examples_20261123 | 20261123084505 | 20261123084500 |
| enrich_course2_lesson03_gender_number_ezafe_20261123 | 20261123084749 | 20261123084745 |
| correct_course2_lesson04_case_ezafe_20261123 | 20261123084926 | 20261123084921 |
| correct_course2_lesson05_ezafe_clarity | 20261123085602 | 20261123085446 |
| enrich_course2_lesson07_pronouns_ergativity | 20261123085718 | 20261123085655 |
| fix_course2_lessons09_11_sorani_spelling | 20261123085909 | 20261123085841 |
| sync_kurmanji_course1_content | 20261123090640 | 20261123090559 |
| enforce_lesson_completion_prefix | 20261123091305 | 20261123091232 |
| fix_course2_lesson03_ezafe_table_headings | 20261123092131 | 20261123092121 |
| standardize_course1_sorani_spelling | 20261123092625 | 20261123092605 |
| activate_kurmanji_dengnasi_course_production | 20261124112806 | 20261124112742 |

The same-name relationship is evidence of likely parallel work, not proof that the SQL bodies are identical. Bodies and resulting schema/data effects require source-level and catalog-level reconciliation.

## 3. Production-only migration names

The following 49 names are present only in the Production ledger:

```
harden_security_definer_rpc_permissions
preserve_completed_course_enrollments
admin_dashboard
change_owner_email
add_course_fk_indexes_and_optimize_rls
optimize_user_rls_auth_uid_initplan
make_site_owner_table_only_authority
align_course_completion_and_harden_rpc
restore_owner_admin_editor_roles
harden_rpc_search_paths_preserve_signatures
protect_lesson_content
allow_completed_enrollments_to_read_lessons
add_student_enrollment_access_rpc
allow_verified_phone_course_enrollment
allow_phone_verified_lesson_completion
enforce_course1_owner_sequential_completion
create_student_scoped_quiz_results
allow_site_owner_to_bypass_lesson_prerequisite
remove_duplicate_lesson_navigation_from_content
align_lesson_content_owner_rls
enforce_sequential_lesson_content_access
restrict_anon_lesson_access_rpc
index_lesson_content_course_id
count_phone_verified_accounts_in_admin
add_academic_feedback_and_reactions
protect_academic_reaction_identities
protect_academic_feedback_user_ids
secure_public_academic_feedback_and_totals
tighten_academic_feedback_grants_and_index
add_public_homepage_site_feedback
add_owner_site_feedback_moderation_rpcs
grant_public_access_to_homepage_site_feedback
create_public_academic_library
split_public_and_owner_library_read_policies
owner_only_lesson_content_updates
align_course_2_to_source_lessons_25_27
tighten_public_table_grants_and_feedback_index
allow_site_owner_to_bypass_lesson_completion_gates
restrict_anon_mutations_on_private_app_tables
ensure_site_owner_rls_bypass_for_admin_tables
harden_student_enrollment_function_search_path
reduce_overlapping_owner_rls_policies
optimize_library_books_owner_read_policy
admin_progress_reporting_consistency
restrict_legacy_academic_feedback_public_read
add_kurmanji_courses_and_protected_lessons
fix_course2_lesson01_spelling
enable_kelhuri_grammar_progress
activate_kelhuri_orthography_12_progress
```

## 4. Test-only migration names

The following 22 names are present only in the Test ledger:

```
test_baseline_schema
add_kurmanji_courses_and_protected_lessons_test
restrict_test_rpc_anon_execution
mirror_production_rls_policies_for_kurmanji_test
add_student_has_enrollment_rpc
register_kurmanji_test_courses
tighten_profile_trigger_and_course_indexes
restrict_student_enrollment_insert_status
restrict_anon_table_privileges_test
restore_owner_admin_dashboard_rpcs_test
lock_down_owner_admin_rpcs_test
harden_course_enrollment_test
revoke_authenticated_truncate_test
remove_redundant_student_enrollment_insert_policy_test
validate_kurmanji_release_course_data_and_progression
reconcile_kurmanji_seed_content
enforce_full_lesson_prefix_progression
activate_kurmanji_dengnasi_course
add_kelhuri_grammar_course_progress
harden_kelhuri_progress_rpc
grant_lesson_prefix_helper_to_authenticated
add_kelhuri_orthography_12_progress
```

## 5. Consequences for Laki

1. Do not copy Production migrations into Test by assuming the version ledger is shared.
2. Do not replay the 49 Production-only migration names into Test as a batch; some may be represented by different Test migrations or by a different schema design.
3. Do not infer that a shared name means identical SQL or identical data effects.
4. Build a per-object reconciliation matrix for the course/content tables, RLS policies, functions, grants, triggers, and defaults before creating a Test migration.
5. Keep Test and Production migrations separately authored against each environment's verified baseline. The Test Laki change must not rewrite existing Test migration history.
6. The 17 same-name migration pairs need body/hash comparison where source SQL is available; where source SQL is missing, the live catalog is the authority for current state, not an inferred migration body.

## 6. Next safe evidence required

- Authoritative schema-only exports for both projects (excluding data), produced from each project's current state.
- The source SQL or cryptographic hashes for each of the 17 same-name migration pairs.
- Per-project Data API exposed-schema settings.
- A reviewed migration baseline and explicit decision about how each project's migration ledger will be maintained going forward.

Supabase's current environment guidance describes separate staging and production projects and recommends reconciling existing remote changes with `supabase db pull --remote` before introducing new local migrations. It also warns that schema diffs do not capture DML, so course and lesson content inserts need explicit data-migration handling. See:
- https://supabase.com/docs/guides/deployment/managing-environments
- https://supabase.com/docs/guides/local-development/overview

## 7. Non-actions

This was a read-only comparison. No schema, data, grants, default privileges, functions, migration history, settings, course rows, lesson content, enrollments, or progress rows were changed. No migration was applied, no PR was merged, and no deployment occurred.
