# Live Supabase Laki Runtime Read-only Audit
Date: 2026-12-31
Repository: `avasinim/zanztkurd`
PR: #847
Scope: Test and Production project metadata, schema contract, authorization functions, RLS, migration ledgers. Read-only inspection only.

## Projects and availability
- Test: `juwsjljbdwyncicybwoq` (`zanztkurd-kurmanji-test`), status `ACTIVE_HEALTHY`, PostgreSQL 17.11.
- Production: `hjpmorabqdhuchpnowiw` (`zanztkurd`), status `ACTIVE_HEALTHY`, PostgreSQL 17.12.

## Direct Laki registration/content check
Both projects currently have exactly these seven course IDs:
- `kelhuri-grammar-20`
- `kelhuri-orthography-12`
- `kurmanji-course-1`
- `kurmanji-course-2`
- `kurmanji-dengnasi-27`
- `orthography-kurdik`
- `phonetics-phonology-kurdik`

Neither project has `laki-course-1` or `laki-course-2`.
Both projects returned zero Laki rows in:
- `public.courses`
- `public.lesson_content`
- `public.enrollments`
- `public.lesson_progress`

No Laki learner content, enrollment, or progress was inserted or changed.

## Current core table contract
The four runtime tables have matching core definitions in Test and Production:
- `courses`: primary key `id`.
- `lesson_content`: primary key `lesson_key` (globally unique, not composite); foreign key `course_id -> courses.id`.
- `enrollments`: primary key `(user_id, course_id)`; foreign keys to `auth.users` and `courses`.
- `lesson_progress`: primary key `(user_id, course_id, lesson_key)`; foreign keys to `auth.users` and `courses`.

RLS is enabled (not FORCE RLS) on all four core tables in both projects. The policies for these four tables compare equal between environments: public course read; site-owner course/content/progress/enrollment writes; enrolled learner/owner reads; lesson-content reads gated by enrollment and `can_read_lesson_content`.

One known non-core schema difference remains:
- Test `profiles.full_name`: nullable, no default.
- Production `profiles.full_name`: NOT NULL, default `''::text`.
Do not assume the entire schemas are interchangeable.

## Live function map and exact security modes
Test:
- `private.complete_lesson_impl(text,text)`: PL/pgSQL, SECURITY DEFINER, empty configured search_path.
- `public.complete_lesson(text,text)`: SQL wrapper, SECURITY INVOKER, empty configured search_path; delegates to the private helper.
- `public.can_read_lesson_content(text,text)`: PL/pgSQL, SECURITY INVOKER, empty configured search_path.
- `public.enroll_in_course(text)`: PL/pgSQL, SECURITY DEFINER, empty configured search_path.

Production:
- `public.complete_lesson(text,text)`: PL/pgSQL implementation, SECURITY DEFINER, empty configured search_path.
- `public.can_read_lesson_content(text,text)`: PL/pgSQL, SECURITY DEFINER, empty configured search_path.
- `public.enroll_in_course(text)`: PL/pgSQL, SECURITY DEFINER, empty configured search_path.

Neither environment's Laki runtime functions contain either Laki course ID. The reader gate and completion path do not recognize Laki keys. Do not replace the Test public wrapper with the Production implementation; Test changes must target `private.complete_lesson_impl`. Production changes must target its public implementation. Preserve the current SECURITY mode, owner, grants, authentication checks, and empty search_path.

The current helper implementations contain branches for existing courses. A separate pre-existing mismatch was observed: the Test and Production completion functions include a `kelhuri-orthography-12` branch, while neither reader-gate function includes that branch. This is outside the Laki change and must be reviewed separately rather than silently bundled into a Laki migration.

## Migration ledgers
- Test live ledger: 39 entries; latest `20261230135316 add_kelhuri_orthography_12_progress`.
- Production live ledger: 66 entries; latest `20261230140400 activate_kelhuri_orthography_12_progress`.
- These are different histories. Do not replay one environment's migration list into the other.
- Repository branch migration directory was previously verified at 37 SQL files with 37 unique versions. This is not proof of matching live SQL bodies.

## Default privileges and Data API exposure
Both environments currently have identical broad default privileges in schema `public` for objects created by `postgres` and `supabase_admin`:
- future tables: `anon`, `authenticated`, and `service_role` receive broad table DML privileges;
- future sequences: those roles receive sequence privileges;
- future functions: those roles receive EXECUTE.

This is a future-object privilege risk; it does not by itself prove anonymous access to existing rows. No default privileges or existing grants were changed.

The database setting query did not expose the Data API's configured exposed-schema list (`current_setting('pgrst.db_schemas', true)` returned null). Therefore Data API schema exposure remains **unverified** and must be checked in project settings/Management API before designing the final grants. RLS is enabled on all four core tables, but RLS and Data API exposure are separate controls.

## Migration design constraints
1. Recover authoritative schema-only snapshots and exact applied SQL artifacts independently for Test and Production.
2. Build a Test-only migration with a unique version after provenance reconciliation. Do not change the live database in this audit.
3. Preserve the Test wrapper/private-helper arrangement; update only the helper implementation in Test.
4. Update the Production public completion implementation separately.
5. Add the Laki branches to both reader gates and completion paths using the exact disjoint lesson-key arrays:
   - Course 1: `laki-course-1-lesson-01.html` through `laki-course-1-lesson-09.html`.
   - Course 2: `laki-course-2-lesson-01.html` through `laki-course-2-lesson-40.html`.
6. No quiz scoring or answer-key payloads; scoring remains disabled.
7. Use synthetic Test accounts only after the migration is prepared and approved for Test. Test auth verification, enrollment, first-lesson read, sequential lock/unlock, cross-course key rejection, invalid key rejection, user isolation, owner path, totals, and unrelated-course regressions.
8. Create a separate Production migration only after Test acceptance and explicit approval.

## Actions explicitly not taken
- No DDL, migration, SQL writes, grants/revokes, course/content rows, enrollments, learner progress, auth users, or project settings changed.
- No merge to `main`; no Pages deployment.
- No production activation is claimed.

## Supabase changelog review
The current changelog includes an `http` extension installation-schema change dated 2026-12-21. It does not apply to the current Laki course runtime path, and no extension changes were made. Other recent changelog items reviewed were unrelated to this read-only database audit.


## Fresh live schema/security recheck (2026-12-31, read-only)

The core table shapes and primary keys remain as recorded above, but a more detailed cross-environment inspection found additional differences that must be included in the migration stop conditions:

### Table and constraint differences
- `public.profiles.full_name`: Test is nullable with no default; Production is NOT NULL with default `''::text`.
- `public.enrollments.status` CHECK constraint: Test permits `active`, `completed`, `cancelled`; Production permits `active`, `completed`, `withdrawn`. Do not assume the same status vocabulary or generate shared SQL that writes an unsupported status.
- Production has `public.lesson_quiz_results` and additional public feature tables (feedback, reactions, library, etc.) not present in the Test table listing. Test and Production are not whole-schema clones.
- Existing Production `lesson_progress` has five rows, but the direct Laki-specific query returned zero rows for both Laki course IDs. No existing learner rows were modified.

### Function modes and grants, confirmed live
The current function metadata and definitions were re-read:
- Test `public.can_read_lesson_content(text,text)`: SECURITY INVOKER; empty configured search_path.
- Test `public.complete_lesson(text,text)`: SQL SECURITY INVOKER wrapper delegating to `private.complete_lesson_impl(text,text)`.
- Test `private.complete_lesson_impl(text,text)`: SECURITY DEFINER; empty configured search_path.
- Production `public.can_read_lesson_content(text,text)` and `public.complete_lesson(text,text)`: both SECURITY DEFINER; empty configured search_path.
- `public.enroll_in_course(text)` is SECURITY DEFINER in both.
- The inspected core function ACLs grant EXECUTE to `authenticated` and `service_role` (plus owner), not `anon`. Preserve each environment's current owner, ACL and security mode. Test completion changes belong in the private helper; Production completion changes belong in its public implementation.

### Supabase security linter snapshot
The current security issue check completed in both environments and reported:
- Both projects: leaked-password protection disabled (Auth warning).
- Test: 7 authenticated-callable SECURITY DEFINER function warnings.
- Production: 11 such function warnings, including its SECURITY DEFINER reader and completion RPCs.
These are existing environment findings, not introduced by this Laki work. They require separate owner/security review; do not opportunistically change their grants or modes as part of the Laki migration. Reference:
- [Supabase leaked password protection](https://supabase.com/docs/guides/auth/password-security#password-strength-and-leaked-password-protection)
- [Supabase database linter: authenticated SECURITY DEFINER functions](https://supabase.com/docs/guides/database/database-linter?lint=0029_authenticated_security_definer_function_executable)

### Updated stop conditions
Before any DDL:
1. Reconcile the different enrollment status CHECK constraints and Production-only tables.
2. Recover exact, authoritative schema snapshots and migration SQL provenance separately for Test and Production; the ledger versions alone do not reconstruct applied SQL.
3. Verify Data API exposed schemas in project settings/Management API; the database setting query did not establish this configuration.
4. Preserve Test's INVOKER wrapper/private DEFINER helper arrangement and Production's public DEFINER implementations exactly.
5. Keep the existing security-linter findings as separately tracked issues; do not weaken or silently rewrite auth, grants, RLS or security modes to make Laki work.

No SQL writes, DDL, migrations, grants/revokes, Auth settings, course/content rows, enrollments, progress, or project settings were changed in this recheck.
