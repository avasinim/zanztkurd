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

- **12 of 13** same-name candidates have production SQL statement text exactly matching the local file at a different version prefix after trimming outer whitespace.
- **1 of 13** (`20261123091305` production versus local `20261123230000_enforce_lesson_completion_prefix.sql`) is not byte-for-byte identical, but a fresh direct comparison of the full production `statements` array with the local file found the SQL bodies identical after removing line comments and normalizing whitespace. The differing text is limited to comments/formatting; both versions contain the same active/completed-enrollment guard in `can_read_lesson_content`.

### Correction: lesson access enrollment guard

An earlier version of this report incorrectly stated that the local `can_read_lesson_content(text,text)` definition omitted the active/completed-enrollment guard. This was false. A fresh read-only query of production `supabase_migrations.schema_migrations` for version `20261123091305`, compared directly with the current local file, confirmed normalized SQL equality. Both definitions reject non-owner users without an active or completed enrollment before checking lesson order.

Accordingly, this candidate is **not a confirmed access-control divergence**. It is a normalized SQL-equivalence candidate, but it remains subject to the separate duplicate local version-prefix collision described above. No authorization test was performed and no migration history change is proposed.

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


## Second batch: 13 further production-only records reviewed

The SQL statement summaries for the next 13 unmapped records (versions `20261010085738` through `20261012113124`) were retrieved read-only. None has a local migration file with the same migration name.

| Production version | Migration | Initial classification |
|---|---|---|
| 20261010085738 | add_academic_feedback_and_reactions | Creates academic feedback/reactions tables, public read policy and authenticated write policies |
| 20261010085813 | protect_academic_reaction_identities | Removes public reaction identity reads; exposes aggregate counts through a view |
| 20261010085829 | protect_academic_feedback_user_ids | Restricts raw feedback rows; exposes a public projection view |
| 20261010090229 | tighten_academic_feedback_grants_and_index | Column-level grants and indexes for feedback/reactions; grants on aggregate views |
| 20261010090624 | add_public_homepage_site_feedback | Creates homepage feedback submissions table, RLS and initial grants |
| 20261010090909 | add_owner_site_feedback_moderation_rpcs | Adds owner-gated moderation RPCs |
| 20261010091214 | grant_public_access_to_homepage_site_feedback | Grants anon/authenticated SELECT and INSERT on site feedback submissions |
| 20261010105417 | create_public_academic_library | Creates library_books table, RLS, indexes and storage-related metadata |
| 20261010105626 | split_public_and_owner_library_read_policies | Splits public published-book read policy and owner read policy |
| 20261010121241 | owner_only_lesson_content_updates | Adds owner-only lesson-content UPDATE policy |
| 20261012112911 | tighten_public_table_grants_and_feedback_index | Adds feedback user index and changes library policy |
| 20261012113025 | allow_site_owner_to_bypass_lesson_completion_gates | Replaces complete_lesson RPC to give site owners a progression/verification bypass |
| 20261012113124 | restrict_anon_mutations_on_private_app_tables | Revokes anon mutations and selected reads from private app tables |

### Review priorities

1. **Public feedback data path:** inspect the complete sequence of table grants, RLS policies, public views, and owner moderation RPCs. The sequence contains multiple successive tightening migrations, so reviewing an isolated early statement would be misleading.
2. **Academic feedback/reactions:** inspect the final grants and view definitions together; the history deliberately changes from public raw-table reads to restricted rows and public projections/aggregates.
3. **Library access:** compare final grants, RLS policies, and storage policies before concluding that published library content is public and unpublished content is owner-only.
4. **Lesson content:** the owner-only UPDATE policy is a narrow historical change; verify final policies and grants together with the later protected-content migrations.
5. **Completion RPC:** the owner bypass is a historical function replacement and must be compared with later replacements before describing current behavior.

These are initial classifications from production migration statements, not findings that the current live database is vulnerable or safe. No current policy/grant catalog audit was run in this pass. No database, migration history, project settings, secrets, or executable migration files were changed.

**Remaining statement-level review:** 15 of the 43 production-only records have been reviewed in the first batch and 13 in this batch; 15 records remain for the final batch.


## Final batch: remaining 15 production-only records reviewed

The final 15 production-only records were retrieved read-only. Ten have exact SQL statement text matches in local files under different version prefixes (and, in some cases, normalized migration names); five remain without a direct local-file match.

### Ten exact SQL matches found

The following production statement arrays match the listed local migration file byte-for-byte after trimming outer whitespace:

| Production version | Production migration name | Exact local file |
|---|---|---|
| 20261123082224 | correct_kurmanji_course2_lesson11_word_order_20261123 | 20261123120000_correct_kurmanji_course2_lesson11_word_order.sql |
| 20261123082827 | classify_kurmanji_course2_lesson12_as_review_20261123 | 20261123124000_classify_kurmanji_course2_lesson12_as_review.sql |
| 20261123082959 | narrow_kurmanji_course2_lesson06_scope_20261123 | 20261123130000_narrow_kurmanji_course2_lesson06_scope.sql |
| 20261123083123 | clarify_kurmanji_course2_lesson10_nonverbal_negation_20261123 | 20261123132000_clarify_kurmanji_course2_lesson10_nonverbal_negation.sql |
| 20261123083316 | standardize_kurmanji_course2_lesson09_aspect_gloss_20261123 | 20261123134000_standardize_kurmanji_course2_lesson09_aspect_gloss.sql |
| 20261123084235 | add_course2_lesson01_morpheme_segmentation_20261123 | 20261123140000_add_course2_lesson01_morpheme_segmentation.sql |
| 20261123084505 | enrich_course2_lesson02_affix_examples_20261123 | 20261123150000_enrich_course2_lesson02_affix_examples.sql |
| 20261123084749 | enrich_course2_lesson03_gender_number_ezafe_20261123 | 20261123160000_enrich_course2_lesson03_gender_number_ezafe.sql |
| 20261123084926 | correct_course2_lesson04_case_ezafe_20261123 | 20261123170000_correct_course2_lesson04_case_ezafe.sql |
| 20261124112806 | activate_kurmanji_dengnasi_course_production | 20261124130000_activate_kurmanji_dengnasi_course.sql |

These are exact statement matches, not permission to change migration history. In particular, the Dengnasi activation migration is historical production evidence; do not replay it against production.

### Five records still without a direct local-file match

| Production version | Migration | Initial classification |
|---|---|---|
| 20261012113514 | ensure_site_owner_rls_bypass_for_admin_tables | Owner RLS policies across admin-managed tables |
| 20261012113654 | harden_student_enrollment_function_search_path | Sets empty search_path on student_has_enrollment |
| 20261012113925 | reduce_overlapping_owner_rls_policies | Replaces broad owner ALL policies with action-specific policies |
| 20261012113938 | optimize_library_books_owner_read_policy | Combines public-published and owner-read library policy |
| 20261014073809 | restrict_legacy_academic_feedback_public_read | Removes a legacy public academic-feedback read policy |

These five affect RLS/search_path or policy cleanup and need current policy/function/grant comparison before any equivalence conclusion.

## Complete review totals for the 43 production-only versions

- 43/43 production-only migration records had their stored statement text retrieved and reviewed at a summary/classification level.
- 12 of the 13 same-name candidates are exact SQL matches to local files at different version prefixes.
- 1 same-name candidate (`enforce_lesson_completion_prefix`) is materially divergent: production includes an enrollment guard in `can_read_lesson_content`; the local counterpart does not.
- 10 additional different-name candidates are exact SQL matches to local files at different version prefixes.
- 33 production-only records have no direct exact local-file match established by this audit (the 5 above plus 28 records from the first two batches, for which statement-level candidate matching against all local files has not yet been completed). This does not prove that no later migration or current database object provides equivalent behavior.

Therefore, the audit establishes **22 byte-exact SQL remap candidates, 1 additional normalized SQL-equivalence candidate (comments/formatting differ), 0 confirmed SQL divergences in the reviewed same-name cohort, and 33 unresolved/no-direct-file-match records** among the 56 production-only versions. The 22 exact matches are not automatically safe to remap: the local duplicate timestamp collision, full migration ordering, current schema state, and the separately documented divergence still require a controlled recovery design.

No database objects, migration history, project settings, secrets, or executable migration files were changed.


## Current production security-catalog snapshot (read-only)

A read-only catalog query inspected current RLS policies and table grants for courses, enrollments, lesson progress, quiz results, profiles, site owners, lesson content, academic feedback/reactions, site feedback submissions, and library books. A separate function query inspected selected security-definer RPC definitions, search_path configuration, and EXECUTE ACLs.

### Confirmed controls in the current catalog

- `lesson_content` SELECT is limited to authenticated users and requires either site-owner status or an active/completed enrollment plus `can_read_lesson_content(course_id, lesson_key)`. The current `can_read_lesson_content` definition itself checks enrollment before applying the sequential lesson-prefix rule.
- Student reads of `enrollments` and `lesson_progress` are owner-row scoped; site-owner policies are separate.
- Quiz-result SELECT/INSERT/UPDATE/DELETE policies scope student rows to `auth.uid()`, with a separate site-owner exception.
- Library SELECT is limited to published books for anon/authenticated users, with an owner exception; owner-only write policies are present.
- Site-feedback SELECT is restricted by policy to `moderation_status = 'approved'`; INSERT policy constrains pending status, user association, and input lengths.
- The inspected security-definer functions (`can_read_lesson_content`, `complete_lesson`, `student_has_enrollment`, `is_site_owner`, and the two site-feedback moderation RPCs) have an empty search_path and explicit EXECUTE ACLs for authenticated/service_role, with no PUBLIC EXECUTE grant detected across the public-schema security-definer functions.
- Site-feedback moderation RPCs explicitly check site-owner status before listing or changing feedback.

### Follow-up items (not declared vulnerabilities)

1. **Academic feedback public view:** `academic_feedback_public` currently has `security_invoker=true` and SELECT grants for anon/authenticated, while the underlying `academic_feedback` table has no anon SELECT grant in the inspected grant catalog. This combination may make the public view unreadable to anon users. Verify intended public-read behavior with a safe role-context test before changing grants.
2. **Academic reactions aggregate:** the expected aggregate view name was not present in the current public view catalog query; only `academic_feedback_public` was found among public views with academic/feedback names. Confirm whether the aggregate is a table, a differently named view, or was removed.
3. **Owner predicate:** `is_site_owner()` currently includes a hard-coded email-based exception in addition to the `site_owners` table lookup. The literal is intentionally omitted from this report. Confirm whether this exception is still required and whether the owner registry is intended to be the sole authority. Do not remove or alter it without an explicitly reviewed recovery plan.
4. **RPC behavioral coverage:** function definitions were inspected, but no role-switched execution tests were run. Do not infer end-to-end authorization from catalog metadata alone.

This snapshot does not establish that the database is wholly secure or insecure. It records current catalog facts and follow-up checks only. All queries were read-only; no grants, policies, functions, data, settings, or migration history were changed.


## Academic feedback/reactions: follow-up role-context verification

A follow-up read-only check ran inside explicit read-only transactions with `SET LOCAL ROLE anon` and `SET LOCAL ROLE authenticated`.

- Both roles returned `visible_rows = 0` from `academic_feedback_public`.
- The underlying `academic_feedback` table currently has zero rows, so this test cannot distinguish an intentionally empty public feed from a view blocked by underlying-table RLS.
- Current RLS catalog shows only an authenticated INSERT policy on `academic_feedback`; there is no SELECT policy for anon or authenticated in the inspected policy list. The view is `security_invoker=true`, and its grants alone do not bypass the underlying table's RLS.
- Current `academic_reactions` has authenticated INSERT, SELECT-own-row, and DELETE-own-row policies. It contains one row. No public aggregate view was found among public views with academic/feedback names.

**Updated conclusion:** the public feedback view's intended read behavior is not established, and the absence of a SELECT policy is a concrete reason to investigate whether the view is intentionally non-readable. Because the base table is empty, the role-context count result is inconclusive about actual intended content visibility. Do not add a SELECT policy or change view security mode without confirming the product's intended privacy boundary.

No data was inserted or modified. Role changes were transaction-local and read-only; each transaction was rolled back.


## Academic feedback: historical intent and final access boundary clarified

A further read-only comparison retrieved the archived production SQL for migrations `20261010090000_secure_public_academic_feedback_and_totals` and `20261014073809_restrict_legacy_academic_feedback_public_read`, then compared those statements with the current production catalog.

### Findings

- The earlier migration deliberately created a public SELECT policy on `academic_feedback`, limited SELECT to the public projection columns (`id`, `author_name`, `body`, `created_at`), and created `academic_feedback_public` as a `security_invoker=true` view.
- The later migration `20261014073809_restrict_legacy_academic_feedback_public_read` explicitly drops that public SELECT policy. The current catalog matches this later restriction: the only current policy on `academic_feedback` is authenticated INSERT; there is no SELECT policy for anon or authenticated.
- Column-level SELECT grants on the four projection columns remain for anon/authenticated, but grants do not override RLS. Consequently, the current public view returning zero rows is consistent with the later intentional policy removal; it is not evidence by itself of a broken grant or accidental drift.
- The previously unidentified aggregate is a table, not a view: `academic_reaction_totals`. It has RLS enabled, anon/authenticated SELECT grants, and a public-read policy. Its current values are `agree = 0` and `like = 1`.
- Current row counts are zero for `academic_feedback` and `academic_feedback_public`. `academic_reactions` contains one row. No individual reaction identity is publicly selectable.

### Revised assessment

The earlier follow-up item describing `academic_feedback_public` as potentially unintentionally unreadable is superseded. The production history shows a deliberate later restriction of public feedback reads. Do not restore public SELECT or alter the view security mode unless the product owner explicitly changes the intended privacy policy.

The earlier note that no aggregate *view* was found remains technically true, but the follow-up now identifies the intended aggregate *table* `academic_reaction_totals`; this item is resolved.

All queries were read-only. No data, grants, policies, views, functions, settings, or migration history were changed. The archived SQL files are reconstructed evidence, not original migration bytes and must not be executed.


## Final five production-only records: current-catalog comparison

The five remaining production-only records without a direct local-file match were revisited using their archived production statement text and a fresh read-only query of current production policy/function catalogs.

### Findings

1. **`20261012113514 ensure_site_owner_rls_bypass_for_admin_tables`** — this historical migration created broad owner `FOR ALL` policies on courses, enrollments, lesson progress, quiz results, profiles, and owner registry, plus owner INSERT/DELETE policies on lesson content. The next policy-cleanup migration replaced the broad policies with action-specific policies. Current catalog contains those action-specific policies and the separate lesson-content owner INSERT/UPDATE/DELETE policies. The broad historical policies are not present by name. This is consistent with the later cleanup sequence.
2. **`20261012113654 harden_student_enrollment_function_search_path`** — current `student_has_enrollment(text)` has `search_path = ''`; the current function definition confirms the hardening is present.
3. **`20261012113925 reduce_overlapping_owner_rls_policies`** — current policies across courses, enrollments, lesson progress, quiz results, profiles, owner registry, and library books match the action-specific policy structure described in the archived SQL. Student row-scoped SELECT/INSERT/UPDATE/DELETE conditions remain present where expected.
4. **`20261012113938 optimize_library_books_owner_read_policy`** — current library SELECT policy uses the optimized scalar-subquery form for `auth.uid()` and `is_site_owner()`, while allowing public reads only for published books. This matches the archived final policy expression.
5. **`20261014073809 restrict_legacy_academic_feedback_public_read`** — addressed in the separate academic-feedback follow-up: the archived migration drops the public feedback SELECT policy, and the current catalog has no SELECT policy on `academic_feedback`.

### Classification update

- The final five records now have current-catalog evidence consistent with their archived production effects or later superseding policy state.
- This is not a byte-for-byte match to a local migration file and does not change the earlier count of 33 records without a direct local-file match.
- Current catalog state cannot prove the full historical order or recover original migration file bytes. The 22 exact SQL remap candidates remain candidates only; the lesson-enrollment guard divergence remains a hard stop; and the duplicate local version prefix remains unresolved.
- No remapping, replay, migration repair, schema change, policy change, data write, setting change, or secret access was performed.

All queries in this follow-up were read-only.


## Superseding clarification: academic feedback privacy and site-owner predicate

This section supersedes the earlier tentative wording in the "Follow-up items" and "Academic feedback/reactions" sections above where those sections suggested the public feedback view might simply be broken or that its intended public-read behavior was unknown.

### Academic feedback

The archived production migration sequence establishes the intent more clearly: migration `20261010090000_secure_public_academic_feedback_and_totals` introduced public feedback reading, while the later migration `20261014073809_restrict_legacy_academic_feedback_public_read` deliberately dropped the public SELECT policy. The current catalog matches that later restriction. The zero-row role-context test is therefore not evidence of a broken public view; the absence of a base-table SELECT policy reflects the later privacy boundary. Do not restore public SELECT or alter the view's security mode absent an explicit product decision to change that boundary.

The aggregate is the `academic_reaction_totals` table, not a view. Its current public-readable aggregate contains only aggregate values; the individual reaction identity remains protected. These findings supersede the earlier exploratory note that the aggregate might be missing.

### Site-owner predicate

A fresh read-only inspection of the production `is_site_owner()` function confirms that it is `SECURITY DEFINER`, uses an empty `search_path`, and returns true for either a matching `site_owners.user_id = auth.uid()` row **or** a hard-coded email-based fallback. The literal is deliberately omitted from this report. The owner registry currently contains one row.

Consequently, the owner registry is **not currently the sole authority** for this predicate. This is a material governance/design dependency: changing or removing the fallback could affect access for the account relying on it, while leaving it in place means owner authorization is not exclusively registry-controlled. No change was made. Before any future removal, confirm the intended owner account is represented in the registry and prepare a reviewed, tested transition that preserves authorized access. Do not expose the literal in public audit artifacts.

All checks in this section were read-only. No function, grant, policy, row, setting, or migration history was changed.


### Aggregate and row-count snapshot

The read-only production snapshot also recorded:
- `academic_feedback`: 0 rows.
- `academic_feedback_public`: 0 visible rows.
- `academic_reactions`: 1 row.
- `academic_reaction_totals`: `agree = 0`, `like = 1`.

These counts are point-in-time observations, not a guarantee of future values. The one reaction's identity is not included in this report. This completes the factual follow-up originally recorded in PR #655 while retaining the corrected privacy interpretation above.


## Correction log — 2026-12-29

A fresh direct read-only query of production migration version `20261123091305` retrieved the complete `statements` array. Comparing it with local `20261123230000_enforce_lesson_completion_prefix.sql` after removing SQL line comments and normalizing whitespace produced identical SQL bodies. The previous enrollment-guard divergence finding was incorrect and is superseded by the correction above. The raw texts are not byte-identical because comments and formatting differ. The duplicate local timestamp collision remains unresolved; no migration remapping, repair, replay, or database write was performed.


---

## Current production catalog reconciliation — 2027-01-01

**Read-only verification against the production catalog.** This section classifies the current effects of the earlier production-only migration records. It does not reconstruct their original migration files or authorize history repair.

### RPC and enrollment chain

- The current `enroll_in_course(text)` preserves an already-completed enrollment rather than resetting it, checks that the account is email- or phone-verified (unless site owner), and uses a security-definer function with an empty `search_path`.
- The current `complete_lesson(text,text)` likewise accepts email- or phone-verified accounts, checks active/completed enrollment, applies sequential lesson completion, and has an empty `search_path`.
- `student_has_enrollment(text)` exists as a security-definer function with an empty `search_path`.
- `can_read_lesson_content(text,text)` checks active/completed enrollment before lesson order. Its current function definition has an empty `search_path`.
- The current admin account listing reports verification as email-confirmed **or** phone-confirmed; its function is security-definer with an empty `search_path`.
- Current enrollment/progress policies are action-specific; student SELECT policies scope rows to `auth.uid()`, with separate owner policies. The broad historical owner policies are not present under their former names.

These observations are consistent with the final behavior of several early enrollment, completion, search-path, and RLS migrations. They are current-state observations, not proof of every historical intermediate transition.

### Indexes and policy optimization

The current catalog contains the course foreign-key indexes on `enrollments(course_id)` and `lesson_progress(course_id)`, plus `lesson_content(course_id)`. The current RLS predicates use initplan-friendly scalar `(SELECT auth.uid())` forms in the inspected student-row policies. This is consistent with the corresponding optimization migrations.

### Quiz-result table naming clarification

The production table is `public.lesson_quiz_results`, not `public.quiz_results`. The table exists, has RLS enabled, and its SELECT/INSERT/UPDATE/DELETE policies scope student rows to `auth.uid()`, with a separate site-owner exception. The earlier query against the assumed name `quiz_results` returned no table; that was a naming mismatch, not evidence that quiz-result storage is absent.

### Academic feedback, reactions, site feedback, and library

- `academic_feedback` has RLS enabled and currently permits authenticated INSERT for the user's own row; public SELECT remains intentionally removed by the later privacy migration.
- `academic_reaction_totals` is the public-readable aggregate table. Individual `academic_reactions` rows remain user-scoped.
- `site_feedback_submissions` permits pending submissions subject to input constraints and allows public reads only for approved submissions; moderation remains owner-controlled.
- `library_books` allows public reads of published books and owner reads/writes through separate policies.

These catalog facts are consistent with the later privacy and access-control sequence already described above. They are not a blanket security certification.

### Kelhuri course runtime boundary

The production course registry contains `kelhuri-grammar-20` (20 lessons) and `kelhuri-orthography-12` (12 lessons). The current `complete_lesson` RPC explicitly recognizes both course IDs and their lesson-key patterns.

The production `lesson_content` table currently contains 139 rows for the Kurmanji/other registered content paths, but no rows for either Kelhuri course. The Kelhuri lessons are delivered as static HTML pages; their progress scripts read the user's own `lesson_progress` rows and submit completion through `complete_lesson`. Therefore, the absence of Kelhuri rows in `lesson_content` is not, by itself, evidence that the static course pages are unavailable.

One forward-compatibility note: `can_read_lesson_content(text,text)` currently has a lesson-order branch for `kelhuri-grammar-20`, but not `kelhuri-orthography-12`. Since the orthography course currently has no `lesson_content` rows and uses static HTML, this audit did not establish a current student-facing failure from that omission. If Kelhuri orthography content is ever moved into `lesson_content`, the read-gate branch must be added and tested before that move.

### Remaining owner-authority dependency

The current `is_site_owner()` predicate still has an email-based fallback in addition to the `site_owners` registry. The literal is intentionally omitted. The registry is therefore not the sole authority today. This remains a governance decision and must not be changed without a separately reviewed transition preserving authorized access.

### Reconciliation outcome

- The 33 records without direct local-file matches remain **unmapped as source files**; current catalog state provides evidence that several of their effects are present or superseded.
- Current-state equivalence does not recover original migration bytes, prove historical ordering, or establish that a proposed version remap is safe.
- The 22 byte-exact SQL candidates and one normalized SQL-equivalence candidate remain candidates only.
- The duplicate local version prefix `20261123230000` remains unresolved.
- Supabase Preview still fails with `Remote migration versions not found in local migrations directory.`; the latest Pages build/deploy and live route probe succeeded independently.
- No production or test database objects, migration history, policies, grants, functions, data, settings, or secrets were changed. No student-row data was queried.


---

## Name-only migration alignment inventory — 2027-01-01

A fresh read-only comparison of the Production migration ledger with the filenames currently present in `main` was performed using the migration basename only. This is a filename-indexing aid, not a SQL equivalence test and not a migration-history repair plan.

- Production ledger entries inspected: **66**.
- Local SQL migration files inspected: **37**.
- Remote/local basename matches: **22**.
- Production entries with no same-basename local file: **44**.
- Local files with no same-basename Production entry: **15**.

### Same-basename pairs

| Production ledger version | Migration name | Local filename version |
|---|---|---|
| `20261007152000` | `admin_dashboard` | `20261007152000` |
| `20261007160000` | `change_owner_email` | `20261007160000` |
| `20261010052621` | `allow_site_owner_to_bypass_lesson_prerequisite` | `20261010070000` |
| `20261010053512` | `remove_duplicate_lesson_navigation_from_content` | `20261010080000` |
| `20261010053830` | `align_lesson_content_owner_rls` | `20261010090000` |
| `20261010053905` | `enforce_sequential_lesson_content_access` | `20261010091000` |
| `20261010073609` | `restrict_anon_lesson_access_rpc` | `20261010073609` |
| `20261010073644` | `index_lesson_content_course_id` | `20261010073644` |
| `20261010074016` | `count_phone_verified_accounts_in_admin` | `20261010074200` |
| `20261011104927` | `align_course_2_to_source_lessons_25_27` | `20261011104927` |
| `20261013085913` | `admin_progress_reporting_consistency` | `20261013085913` |
| `20261024122051` | `add_kurmanji_courses_and_protected_lessons` | `20261024122051` |
| `20261123085602` | `correct_course2_lesson05_ezafe_clarity` | `20261123190000` |
| `20261123085718` | `enrich_course2_lesson07_pronouns_ergativity` | `20261123200000` |
| `20261123085909` | `fix_course2_lessons09_11_sorani_spelling` | `20261123210000` |
| `20261123090640` | `sync_kurmanji_course1_content` | `20261123220000` |
| `20261123091305` | `enforce_lesson_completion_prefix` | `20261123230000` |
| `20261123091515` | `fix_course2_lesson01_spelling` | `20261123233000` |
| `20261123092131` | `fix_course2_lesson03_ezafe_table_headings` | `20261123230000` |
| `20261123092625` | `standardize_course1_sorani_spelling` | `20261123234000` |
| `20261226124934` | `enable_kelhuri_grammar_progress` | `20261226124934` |
| `20261230140400` | `activate_kelhuri_orthography_12_progress` | `20261230140400` |

### Interpretation and hard stops

- The pairs above are matched by basename only. A matching name does **not** establish that the SQL bodies are identical, that the local file is the original source, or that replaying it would be safe.
- Several pairs have different version prefixes. In particular, both `enforce_lesson_completion_prefix` and `fix_course2_lesson03_ezafe_table_headings` currently use local prefix `20261123230000`. This is a duplicate local version collision and makes a mechanical remap unsafe.
- The 44 Production-only names and 15 local-only names are retained as separate unresolved sets. A local-only name may be a renamed or reconstructed source; a Production-only name may have an equivalent effect in a differently named local file or in later catalog state. Neither inference is established by names alone.
- This inventory does not replace the earlier SQL-body comparison (22 byte-exact candidates plus one normalized SQL-equivalence candidate) or the current-catalog reconciliation. Those are separate evidence classes and must not be added together as if they were independent migration counts.
- No migration was renamed, fabricated, replayed, repaired, applied, or deleted. No database object, setting, grant, policy, student record, or secret was changed or queried for this filename comparison.



---

## Critical shared-version prefix content collision — 2027-01-01

A further read-only comparison checked not only which version prefixes are shared, but also whether the local filename migration name agrees with the Production ledger name for each shared prefix.

**One shared prefix is a confirmed different-migration collision:**

| Version prefix | Production ledger name | Local file name |
|---|---|---|
| `20261010090000` | `secure_public_academic_feedback_and_totals` | `align_lesson_content_owner_rls` |

The Production ledger's `20261010090000` statement array creates the public academic-feedback projection and aggregate reaction totals, changes grants/policies, and installs the aggregate-maintenance trigger. The local file `supabase/migrations/20261010090000_align_lesson_content_owner_rls.sql` instead replaces the SELECT policy on `public.lesson_content`. These are different migration operations, not alternate formatting of the same SQL.

The local `align_lesson_content_owner_rls` file is already a same-name candidate for Production version `20261010053830`; its local prefix `20261010090000` therefore collides with an unrelated Production migration version. A mechanical timestamp remap of that file to its same-name Production record would create a version collision with the Production academic-feedback migration.

The other shared version prefixes were name-checked in the same comparison; this was the only shared-prefix case where the Production ledger migration name differed from the local filename basename.

### Consequences

- Do not treat all ten shared version prefixes as proof of same-name or same-content history.
- Do not rename `20261010090000_align_lesson_content_owner_rls.sql` to a Production version or run migration repair on the basis of the basename match.
- Preserve the Production academic-feedback statement and the local lesson-content policy file as distinct evidence.
- Resolve this collision only in a separately reviewed reconciliation design that accounts for the complete migration order and the actual Supabase CLI/integration matching semantics.

This was a read-only comparison. No migration file, database object, migration-history row, policy, grant, data, project setting, or secret was changed.


---

## Crosswalk of the name-only sets to existing SQL evidence — 2027-01-01

This section adds the already-established SQL-body and recovery-archive evidence to the name-only counts above. It supersedes any reading of the 44 remote-only and 15 local-only basename sets as wholly unresolved.

The sets reconcile as follows:

- **44 Production entries without a same-basename local file** comprise:
  - **10** entries whose full stored SQL statement arrays were previously confirmed byte-exact matches to differently named local files (listed in the existing “Final batch” section above).
  - **34** entries represented by non-executable recovered statement archives under `supabase/recovery/production-2026-12-28/`. These are reconstructions from the Production ledger's `statements` arrays, not original migration file bytes; one has redacted email literals and is explicitly not executable.
- **15 local filenames without a same-basename Production entry** comprise:
  - **10** local counterparts for those differently named, byte-exact SQL matches.
  - **5** local-only files for which this inventory has not established a Production counterpart.

### Ten different-name exact SQL counterparts

| Production version and name | Local file |
|---|---|
| `20261123082224_correct_kurmanji_course2_lesson11_word_order_20261123` | `20261123120000_correct_kurmanji_course2_lesson11_word_order.sql` |
| `20261123082827_classify_kurmanji_course2_lesson12_as_review_20261123` | `20261123124000_classify_kurmanji_course2_lesson12_as_review.sql` |
| `20261123082959_narrow_kurmanji_course2_lesson06_scope_20261123` | `20261123130000_narrow_kurmanji_course2_lesson06_scope.sql` |
| `20261123083123_clarify_kurmanji_course2_lesson10_nonverbal_negation_20261123` | `20261123132000_clarify_kurmanji_course2_lesson10_nonverbal_negation.sql` |
| `20261123083316_standardize_kurmanji_course2_lesson09_aspect_gloss_20261123` | `20261123134000_standardize_kurmanji_course2_lesson09_aspect_gloss.sql` |
| `20261123084235_add_course2_lesson01_morpheme_segmentation_20261123` | `20261123140000_add_course2_lesson01_morpheme_segmentation.sql` |
| `20261123084505_enrich_course2_lesson02_affix_examples_20261123` | `20261123150000_enrich_course2_lesson02_affix_examples.sql` |
| `20261123084749_enrich_course2_lesson03_gender_number_ezafe_20261123` | `20261123160000_enrich_course2_lesson03_gender_number_ezafe.sql` |
| `20261123084926_correct_course2_lesson04_case_ezafe_20261123` | `20261123170000_correct_course2_lesson04_case_ezafe.sql` |
| `20261124112806_activate_kurmanji_dengnasi_course_production` | `20261124130000_activate_kurmanji_dengnasi_course.sql` |

### Five local-only files with no established Production counterpart

- `20261010060000_repair_site_owner_email_fallback.sql`
- `20261010110000_standardize_sabir_source_cards.sql`
- `20261123235900_correct_course1_lesson19_question_glosses.sql`
- `20261124001000_correct_course1_lesson14_spi_gloss.sql`
- `20261124003000_standardize_course2_sorani_spelling.sql`

These five must not be assumed unrun, redundant, or safe to apply. Their history and effects remain separate review items.

### Count interpretation

The 34 archived statement records are not 34 missing live schema effects, and the ten exact SQL matches are not automatic permission to change migration history. The 22 same-basename pairs, ten different-name exact SQL matches, 34 archived records, and five local-only files are distinct crosswalk categories. The duplicate local timestamp and the shared-prefix content collision documented above remain hard stops for any mechanical remap.

No database, migration history, executable migration file, project setting, policy, grant, student data, or secret was changed in this clarification.
