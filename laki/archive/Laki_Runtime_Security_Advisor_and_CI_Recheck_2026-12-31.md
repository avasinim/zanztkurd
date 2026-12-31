# Laki Runtime Security Advisor Recheck and PR CI — 2026-12-31
Read-only follow-up to the Laki runtime activation review.

## Live Supabase Security Advisor results
Both connected projects returned current Security Advisor findings at 2026-12-31.

### Test project `juwsjljbdwyncicybwoq`
- `authenticated_security_definer_function_executable`: 7 findings.
- `auth_leaked_password_protection`: 1 finding (feature disabled).
- The seven functions named by the advisor are: `admin_list_enrollments`, `admin_list_progress`, `admin_list_users`, `admin_set_enrollment_status`, `enroll_in_course`, `is_site_owner`, and `student_has_enrollment`.
- The Laki reader and completion functions in Test are not among this advisor's SECURITY DEFINER findings because their public wrappers are SECURITY INVOKER; the private completion helper is not in the exposed public schema.

### Production project `hjpmorabqdhuchpnowiw`
- `authenticated_security_definer_function_executable`: 11 findings.
- `auth_leaked_password_protection`: 1 finding (feature disabled).
- The advisor includes the Test list plus `admin_list_site_feedback`, `admin_moderate_site_feedback`, `can_read_lesson_content`, and `complete_lesson`.
- Production reader/completion functions are SECURITY DEFINER and callable by authenticated role as exposed public RPCs. Their bodies include authentication, verification, enrollment, course/key, and progression checks. Advisor findings are still valid hardening items; their intended callers and authorization checks need function-by-function review before changing EXECUTE grants or security modes.

## Interpretation and limits
- These are warnings, not evidence by themselves that a user can bypass the function's internal checks or access another user's records.
- Do not blindly revoke EXECUTE from the course reader/completion RPCs: the authenticated learner path depends on them. Instead review each function's intended caller, body authorization, owner, ACL, and whether it belongs in the exposed API schema.
- Do not switch a SECURITY DEFINER function to INVOKER without checking the tables and RLS behavior it relies on. Preserve the existing Test/Production security model for Laki's first integration patch.
- Leaked-password protection is an Auth project setting. No setting change was made.
- No grants, revokes, function bodies, Auth settings, database rows, or schema objects were changed.

## Supabase documentation / current platform changes
The current Supabase Data API security documentation confirms that grants determine whether a role can reach an object and RLS determines which rows it can access; both controls are needed. It also documents broad default privileges for new objects on existing projects and recommends disabling automatic exposure / revoking defaults where appropriate.
The current changelog notes that automatic Data API exposure for new public tables is being disabled by default and enforced on all projects from 2026-10-30. Therefore, the previously unverified exposed-schema setting must be checked in Dashboard or Management API before finalizing the Laki Data API grants. Do not infer exposure solely from RLS or from a null `current_setting('pgrst.db_schemas', true)`.
The November 4, 2026 Supabase CLI v3 breaking change makes database commands local by default and requires explicit hosted targeting/confirmation. No CLI migration command was run in this review.

References:
- Supabase [Securing your API](https://supabase.com/docs/guides/api/securing-your-api)
- Supabase [Breaking Change: Data API automatic table exposure](https://supabase.com/changelog)
- Supabase [CLI v3 breaking change](https://supabase.com/changelog/supabase-cli-v3)

## Latest PR #847 CI verification
- PR #847 latest checked head: `01c06a5481d1c0c34f36c9e05622b45b0bf3fd6d`.
- PR state: open, Draft; GitHub reports mergeable.
- Compare to `main`: 65 commits ahead, 0 behind.
- Seven PR workflows on this exact head completed successfully:
  - Validate Laki content manifest — `52969465843`
  - Laki Course 1 and 2 pathway regression — `52969465928`
  - Stage curated GitHub Pages without Laki assessment keys — `52969465893`
  - Validate Laki test-only runtime preview — `52969466033`
  - Validate Avasin Laki pathway integration — `52969465876`
  - Validate lesson navigation — `52969465820`
  - Validate Supabase bootstrap schema — `52969465859`
- The CI workflows validate repository artifacts and isolated preview fixtures; they do not apply a live Test or Production migration and do not deploy GitHub Pages.
- No merge or deployment was performed.

## Remaining gate
1. Check the actual Data API exposed-schema setting through the Supabase Dashboard or Management API for each project.
2. Recover authoritative per-environment schema-only snapshots and applied migration artifacts.
3. Prepare environment-specific Laki migration patches and run the synthetic Test acceptance matrix.
4. Review the Security Advisor findings separately; do not bundle unrelated hardening into the Laki activation migration.
5. Production migration and Pages deployment remain separate approval gates.
