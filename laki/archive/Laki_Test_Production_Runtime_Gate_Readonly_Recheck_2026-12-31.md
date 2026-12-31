# Laki Test and Production Runtime Gate: Fresh Read-only Recheck

Date: 2026-12-31
Repository: `avasinim/zanztkurd`
PR: #847
Branch: `docs/laki-course1-2-pathways-current-main-2026-12-31`

## Scope

Read-only SQL catalog inspection was run independently against:
- Test project `juwsjljbdwyncicybwoq`
- Production project `hjpmorabqdhuchpnowiw`

The inspection queried the four shared runtime tables (`courses`, `lesson_content`, `enrollments`, `lesson_progress`), their columns/defaults/nullability, relevant function owners/security modes/configured search paths, and RLS policies. Separate read-only count queries checked existing Laki rows.

This is a targeted catalog snapshot, not a complete schema-only export. It does not establish Data API exposed-schema settings or reproduce every object, grant, trigger, index, constraint, or function body.

## Shared core table shape

Both environments returned the same columns for the four core tables:

- `courses`: `id text NOT NULL`, `title text NOT NULL`, `description text NOT NULL DEFAULT ''`, `total_lessons integer NOT NULL DEFAULT 0`, `created_at timestamptz NOT NULL DEFAULT now()`.
- `lesson_content`: `lesson_key text NOT NULL`, `course_id text NOT NULL`, `title text NOT NULL`, `content_html text NOT NULL`, `updated_at timestamptz NOT NULL DEFAULT now()`.
- `enrollments`: `user_id uuid NOT NULL`, `course_id text NOT NULL`, `status text NOT NULL DEFAULT 'active'`, `enrolled_at timestamptz NOT NULL DEFAULT now()`, `completed_at timestamptz NULL`.
- `lesson_progress`: `user_id uuid NOT NULL`, `course_id text NOT NULL`, `lesson_key text NOT NULL`, `completed_at timestamptz NOT NULL DEFAULT now()`.

The previous key/constraint audit remains relevant: `lesson_content.lesson_key` is globally unique; candidate Laki keys must remain globally disjoint from all existing lesson keys.

## Critical environment-specific RPC difference

| Function | Test | Production |
|---|---|---|
| `public.can_read_lesson_content(text,text)` | SECURITY INVOKER | SECURITY DEFINER |
| `public.complete_lesson(text,text)` | SECURITY INVOKER wrapper | SECURITY DEFINER implementation |
| `private.complete_lesson_impl(text,text)` | SECURITY DEFINER | not returned in the queried Production function set |
| `public.enroll_in_course(text)` | SECURITY DEFINER | SECURITY DEFINER |

All inspected functions were owned by `postgres` and had configured empty `search_path` (`search_path=""`).

**Do not copy a Production function body directly over the Test wrapper.** Any future Test migration must preserve the wrapper/private-helper architecture and its grants. Any Production migration must separately preserve its existing SECURITY DEFINER implementation and security checks. Function body, owner, ACL, search_path, and execution semantics require a per-environment exact review before a migration is authored or applied.

## RLS policies

Both environments returned the same policy set for the four core tables:
- Public SELECT on `courses`.
- Site-owner-only writes on `courses`, `lesson_content`, `enrollments`, and `lesson_progress`.
- Authenticated learner SELECT of `lesson_content` only through an active/completed enrollment plus `can_read_lesson_content(course_id, lesson_key)`, or site-owner access.
- Learners can read only their own enrollment and progress rows; site owners can read them as well.

This is a policy-definition comparison, not a complete effective-privilege audit. API exposed-schema configuration remains unverified.

## Laki runtime rows: fresh result

Each environment independently returned zero rows for all four checks:

| Check | Test | Production |
|---|---:|---:|
| Laki course rows | 0 | 0 |
| Laki lesson-content rows | 0 | 0 |
| Laki enrollment rows | 0 | 0 |
| Laki progress rows | 0 | 0 |

Course IDs checked: `laki-course-1`, `laki-course-2`.

## Activation decision

The Laki learner preview is not registered in either runtime database. The reader gate and completion RPCs have not been verified to authorize the two Laki course IDs. No learner-facing activation can be claimed.

Required before activation:
1. Obtain complete, authoritative schema-only exports and exact migration artifacts for each environment.
2. Reconcile migration ledgers and schema drift without blindly replaying a shared migration history.
3. Author separate Test and Production migration plans preserving the environment-specific function security architecture.
4. Apply only to Test after explicit approval, then run synthetic-account authorization, sequential completion, cross-course/key isolation, and non-Laki regression tests.
5. Review results and obtain separate explicit approval before Production migration, content import, merge to `main`, or Pages deployment.

## Changes made

No SQL writes, DDL, migrations, grants/revokes, course registrations, lesson-content imports, enrollments, progress changes, settings changes, or deployments were performed. No function definitions or security modes were altered.
