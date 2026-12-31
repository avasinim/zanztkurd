# Laki Runtime — Live Production/Test Schema and RPC Delta
Date: 2026-12-31
Repository: `avasinim/zanztkurd`
Branch: `audit/laki-course1-topic20-24-review-2026-12-30`
Method: read-only Supabase catalog inspection of production project `hjpmorabqdhuchpnowiw` and test project `juwsjljbdwyncicybwoq`. No lesson bodies, learner records, enrollments, or progress rows were read.

## Summary
The live `public.lesson_content` relation has matching key structural shape in both environments, but the environments are **not equivalent**. The enrollment status constraint and learner-facing RPC implementation/security modes differ. The test project is not a faithful authorization mirror of production for Laki activation testing.

## Confirmed matching lesson-content structure
Both environments expose the following `public.lesson_content` metadata:
- Columns: `lesson_key text NOT NULL`, `course_id text NOT NULL`, `title text NOT NULL`, `content_html text NOT NULL`, `updated_at timestamptz NOT NULL DEFAULT now()`.
- Primary key: `lesson_content_pkey (lesson_key)`.
- Foreign key: `lesson_content_course_id_fkey (course_id) REFERENCES courses(id) ON DELETE CASCADE`.
- RLS enabled.
- A course-id index exists in each environment, but the index names differ: production `idx_lesson_content_course_id`; test `lesson_content_course_id_idx`.
- Both expose the authenticated SELECT policy named `Enrolled users and owners can read lesson content`; owner-only INSERT/UPDATE/DELETE policies are also present in the inspected catalog.

This confirms the present relation structure, not the original DDL provenance. The recovered `20261008113217_protect_lesson_content.sql.txt` remains a reconstructed history record and must not be executed as an original migration.

## Confirmed environment differences

### 1. Enrollment status constraint
- Production: `enrollments_status_check` permits `active`, `completed`, `withdrawn`.
- Test: `enrollments_status_check` permits `active`, `completed`, `cancelled`.

The application and RPC paths must not assume these terminal statuses are interchangeable. Any test mirroring plan must deliberately resolve this difference rather than silently changing one side.

### 2. `can_read_lesson_content(text,text)`
- Production: PL/pgSQL, STABLE, `SECURITY DEFINER`, empty search_path; owner `postgres`; EXECUTE denied to anon and granted to authenticated.
- Test: PL/pgSQL, STABLE, `SECURITY INVOKER`, empty search_path; owner `postgres`; EXECUTE denied to anon and granted to authenticated.
- Both current definitions include authentication, owner bypass, active/completed enrollment check, course-specific lesson-order resolution, invalid-key rejection, and completed-prefix check.
- Neither current definition contains a Laki course branch.

This is a material execution-context difference. Do not change the test function to SECURITY DEFINER or production to INVOKER without reviewing dependencies, grants, RLS interactions, and role-context tests.

### 3. `complete_lesson(text,text)`
- Production: PL/pgSQL `SECURITY DEFINER` function with empty search_path; owner `postgres`; authenticated EXECUTE only (anon denied). It contains the course resolver and completion logic directly.
- Test: SQL `SECURITY INVOKER` wrapper with empty search_path; delegates to `private.complete_lesson_impl(text,text)`.
- Test private implementation: PL/pgSQL `SECURITY DEFINER`, empty search_path, owner `postgres`; authenticated EXECUTE only (anon denied).
- Neither implementation recognizes `laki-course-1` or `laki-course-2` in the retrieved definitions.

The test wrapper/implementation split is a different architecture from the current production function. A staging test against it cannot be treated as proof of production behavior.

## Other catalog observations
- Both environments have RLS enabled on `courses`, `enrollments`, `lesson_progress`, and `lesson_content`.
- `lesson_progress` primary key is `(user_id, course_id, lesson_key)` in both.
- `enrollments` primary key is `(user_id, course_id)` in both.
- Course-id indexes exist on lesson content and progress in both, with different names.
- The current catalog inspection included policies and table/column grant metadata. No learner content or user-specific rows were selected.
- Migration lists remain different: production lists 65 records; test lists 41 records. The test list includes its own baseline, mirrored policy and private completion-function migrations, while production history follows a different lineage.

## Consequences for Laki
1. Do not run Laki authorization E2E only against the present test RPCs and infer production readiness.
2. Before a Laki migration is authored, define which execution model is canonical for `can_read_lesson_content` and `complete_lesson`, and review it against production security-definer dependencies and grants.
3. Reconcile the enrollment terminal status vocabulary and all dependent application/RPC checks.
4. Add explicit Laki branches to both content-read and completion logic only after the canonical function source and test/production migration histories are reconciled.
5. Run role-context tests for anon, authenticated enrolled, authenticated not-enrolled, owner, first lesson, next lesson before/after prerequisite, invalid key, cross-user progress, and final lesson. Use synthetic accounts only.
6. Keep production untouched until the isolated environment faithfully represents the approved production security model and the complete test matrix passes.

## Safety decision
**NOT READY for Laki runtime activation.** The table structure itself is no longer an unknown at the column/key/FK level, but the historical origin of its DDL remains unrecovered and, more importantly, live function security/execution models and enrollment status constraints differ between environments.

No DDL, migration, migration ledger, table row, course registration, enrollment, learner progress, grant, policy, function, or project setting was changed. No deployment was performed.

## Evidence sources
- Read-only `list_tables(verbose=true)` for production and test.
- Read-only `list_migrations` for production and test.
- Read-only catalog query of columns, constraints, indexes, policies, table/column grants, and definitions/security metadata for `can_read_lesson_content`, `complete_lesson`, and `private.complete_lesson_impl`.
- `supabase/recovery/production-2026-12-28/20261008113217_protect_lesson_content.sql.txt` (reconstructed evidence only).
- `docs/LESSON-CONTENT-API-PRIVILEGES-DEFAULT-GRANTS-POSTGREST-EXPOSURE-AUDIT-2026-11-16.md`.
- `laki/archive/Laki_Runtime_Migration_Design_and_Test_Contract_2026-12-31.md`.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
