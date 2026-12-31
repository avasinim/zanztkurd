# Supabase Schema Drift and Default Privileges Audit — Laki Readiness

**Date:** 2026-12-31  
**Production:** `hjpmorabqdhuchpnowiw`  
**Test:** `juwsjljbdwyncicybwoq`  
**Method:** Read-only Postgres catalog queries and generated TypeScript schema types. No DDL, DML, grants, revokes, or project settings were changed.

## 1. Schema inventory comparison

The public schema is not identical between Production and Test.

| Object | Production | Test |
|---|---:|---:|
| Public tables | 12 | 6 |
| Public functions | 17 | 12 |
| Public RLS policies | 39 | 22 |
| Public views | 1 | 0 |
| Public triggers | 5 | 0 |

Production-only public tables:
- `academic_feedback`
- `academic_reaction_totals`
- `academic_reactions`
- `lesson_quiz_results`
- `library_books`
- `site_feedback_submissions`

Production-only public view:
- `academic_feedback_public`, with `security_invoker=true` and SELECT grants to anon/authenticated.

Production-only public triggers:
- `academic_feedback_author_name_trigger`
- `academic_reaction_totals_delete`
- `academic_reaction_totals_insert`
- `protect_student_number`
- `guard_site_feedback_submission`

Test-only profile policies are named `Users can read own profile` and `Users can update own profile`; Production instead has self/owner profile policies. These are not the same policy set.

## 2. Shared table differences

The shared table definitions are mostly aligned, but `public.profiles.full_name` differs:
- Production: `text NOT NULL DEFAULT ''`
- Test: `text NULL`, no default

The remaining shared public table columns and primary keys returned by the catalog inspection matched. Foreign-key catalog row ordering differed, but the referenced relationships were the same.

## 3. Function drift

The public RPC definitions are not interchangeable between projects:
- Production `can_read_lesson_content(text,text)` is SECURITY DEFINER; Test is SECURITY INVOKER.
- Production `complete_lesson(text,text)` is SECURITY DEFINER with its completion logic in the public function; Test is SECURITY INVOKER and delegates to `private.complete_lesson_impl(text,text)`, which is SECURITY DEFINER.
- `admin_list_enrollments`, `admin_list_progress`, `admin_list_users`, `admin_set_enrollment_status`, `enroll_in_course`, `is_site_owner`, and `student_has_enrollment` have differing bodies between the two projects.
- Production has additional feedback/admin, trigger, and academic-reaction functions; Test has a separate new-user profile trigger function and private completion helper.

The full function bodies were inspected to compare definitions. This audit intentionally does not copy any personal email or account identifiers from function bodies into the repository.

## 4. Default privileges — migration safety warning

Catalog inspection of `pg_default_acl` shows broad default grants in the `public` schema for objects created by both `postgres` and `supabase_admin`:

- New tables: default DML and other table privileges are granted to `anon`, `authenticated`, and `service_role`.
- New sequences: SELECT, UPDATE, and USAGE are granted to those roles.
- New functions: EXECUTE is granted to `anon`, `authenticated`, and `service_role`.

This is a **future-object privilege default**, not proof that current anonymous users can write existing tables. Existing table grants are currently narrower, and all inspected public tables have RLS enabled with at least one policy. However, any new migration that creates a public table or function must explicitly account for these defaults, RLS/policies, and function EXECUTE grants. A table created without RLS could be exposed more broadly than intended; a new SECURITY DEFINER function may be callable by anon unless its privileges are explicitly restricted.

No default privileges were changed in this audit. Do not apply a blanket revoke until the complete application grant model and migration ownership are reconciled.

## 5. Impact on Laki migration plan

The earlier live inventory showed:
- No `laki-course-1` or `laki-course-2` course rows in either project.
- No Laki lesson content, enrollments, or progress rows.
- Neither live reader/completion RPC recognizes Laki IDs.
- Local migration history does not provide a trustworthy one-to-one reconstruction of either live project.

This new schema comparison adds a further blocker: Test is not a schema-equivalent clone of Production. It has six fewer public tables, seventeen fewer policies, five fewer public functions, no production view, and no production triggers. A Test-only Laki migration must not be promoted blindly to Production, nor should Production be treated as a safe mirror of Test.

## 6. Required before any migration

1. Recover authoritative schema-only snapshots for both projects from Supabase CLI/Dashboard, including schemas, roles, grants, policies, views, triggers, functions, extensions, and default privileges.
2. Reconcile each live project's migration history to its own schema; do not assume Test and Production share the same migration sequence.
3. Decide whether Test is intentionally a reduced schema or has drifted. Do not copy all Production objects into Test merely to make counts match.
4. Design Laki table/content and RPC changes against the actual target project separately.
5. Explicitly revoke default EXECUTE on new public functions where anon access is not intended; grant only required roles.
6. Explicitly set RLS, policies, and minimum table grants for any new public table. Verify exposed Data API schemas in Dashboard.
7. Run synthetic authorization and sequential-progress tests in Test; only after those pass, prepare a separate Production migration for approval.

## 7. Non-actions and limitations

- This is a catalog-based schema inventory, not a downloadable `pg_dump --schema-only` file.
- Data API exposed-schema settings were not available from the inspected SQL catalog and remain unverified.
- No users, emails, student numbers, enrollments, progress, or content rows were exported.
- No migration, schema, data, grant, default privilege, setting, branch, or deployment was changed.
