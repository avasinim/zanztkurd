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


## Completed SQL-body comparison of the 13 same-name candidates

A direct comparison was completed against the production `schema_migrations.statements` records for all 13 candidates. Seven additional candidates were compared in this pass; six were exact matches, and one was materially different. Together with the five previously inspected candidates, the resulting classification is:

- **12 of 13** same-name candidates have production SQL statement text exactly matching the local file at a different version prefix.
- **1 of 13** is materially different: production version `20261123091305`, `enforce_lesson_completion_prefix`, versus local file `20261123230000_enforce_lesson_completion_prefix.sql`.

### Confirmed divergence: lesson access enrollment guard

The production `can_read_lesson_content(text,text)` function checks that a non-owner user has an active or completed enrollment for the requested course before checking the lesson sequence. The local file's corresponding function returns after the owner check and then validates course/lesson ordering and completed-prefix progress, but does **not** contain the same enrollment guard.

This is a material access-control difference. The local file must not be treated as an equivalent replacement for the production migration record, and the two versions must not be remapped or replayed as though interchangeable. This finding is based on direct SQL statement text comparison, not a live authorization test.

### Exact matches in the completed pass

These seven production versions match their corresponding local SQL files byte-for-byte after trimming the outer whitespace:
- `20261123085602` → `20261123190000_correct_course2_lesson05_ezafe_clarity.sql`
- `20261123085718` → `20261123200000_enrich_course2_lesson07_pronouns_ergativity.sql`
- `20261123085909` → `20261123210000_fix_course2_lessons09_11_sorani_spelling.sql`
- `20261123090640` → `20261123220000_sync_kurmanji_course1_content.sql`
- `20261123091515` → `20261123233000_fix_course2_lesson01_spelling.sql`
- `20261123092131` → `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`
- `20261123092625` → `20261123234000_standardize_course1_sorani_spelling.sql`

The five candidates reviewed in the earlier pass also matched exactly. Exact statement equality does not by itself authorize changing production migration history: the duplicate local version prefix remains unresolved, and the overall mapping still needs a controlled, separately approved recovery plan.

No database, migration history, schema, project setting, secret, or executable migration was changed during this comparison.


## First 15 of the 43 remaining production-only records: statement review

The production SQL statements for the first 15 unmapped records (versions `20261007133042` through `20261009171955`) were retrieved read-only and inspected by purpose. None has a local migration file with the same migration name. This is a scope-limited review; it does not prove that no later migration or current schema object provides equivalent behavior.

| Production version | Migration | Initial classification |
|---|---|---|
| 20261007133042 | harden_security_definer_rpc_permissions | Security-sensitive function EXECUTE grants/revokes |
| 20261007135545 | preserve_completed_course_enrollments | Enrollment RPC behavior; later enrollment migrations exist |
| 20261008053944 | add_course_fk_indexes_and_optimize_rls | Two course-id indexes |
| 20261008054015 | optimize_user_rls_auth_uid_initplan | Recreates owner-scoped RLS policies using initplan-friendly auth.uid() |
| 20261008054043 | make_site_owner_table_only_authority | Replaces site-owner predicate with site_owners-table lookup |
| 20261008055104 | align_course_completion_and_harden_rpc | Security-definer lesson completion RPC and course sequencing |
| 20261008060447 | restore_owner_admin_editor_roles | Sensitive account-role restoration; contains a personal email literal in production SQL, intentionally not reproduced here |
| 20261008061315 | harden_rpc_search_paths_preserve_signatures | Security-definer admin RPC definitions and search-path hardening |
| 20261008113217 | protect_lesson_content | Creates lesson_content table, RLS, and authenticated read policy |
| 20261008140945 | allow_completed_enrollments_to_read_lessons | Expands lesson-content read policy to completed enrollments |
| 20261008141312 | add_student_enrollment_access_rpc | Adds student_has_enrollment security-definer RPC |
| 20261009084023 | allow_verified_phone_course_enrollment | Replaces enrollment RPC to accept email- or phone-verified accounts |
| 20261009084950 | allow_phone_verified_lesson_completion | Guarded text replacement in complete_lesson verification check |
| 20261009091718 | enforce_course1_owner_sequential_completion | Replaces lesson completion RPC with sequencing and completion logic |
| 20261009171955 | create_student_scoped_quiz_results | Creates student-scoped quiz result table and RLS policies |

### Priority and handling

- **Highest review priority:** RPC EXECUTE grants, security-definer functions, search_path, lesson-content RLS, enrollment checks, and student quiz-result policies. These affect authorization and data access.
- **Sensitive historical SQL:** the role-restoration record includes a personal email literal. Any further archival or quotation must redact it; the original production history remains the authoritative source.
- **No replay recommendation:** these records are historical evidence, not a deployment queue. Several later production records alter the same functions/policies, so applying an early historical statement today could regress behavior.
- **No schema equivalence conclusion:** current object definitions, policy catalogs, grants, and the complete migration chain must be compared before deciding whether any behavior is already represented by current local files.
- **Remaining scope:** 28 of the 43 production-only records have not yet received this statement-level review.

No database objects, migration history, project settings, secrets, or executable migration files were changed.
