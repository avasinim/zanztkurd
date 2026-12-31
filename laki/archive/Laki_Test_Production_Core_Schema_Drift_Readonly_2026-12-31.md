# Laki Test/Production Core Schema Drift — Read-only Recheck — 2026-12-31

## Scope
Read-only PostgreSQL catalog queries against Test project `juwsjljbdwyncicybwoq` and Production project `hjpmorabqdhuchpnowiw`. The queries inspected core table columns, enrollment status constraints, core RLS policy names, and the reader/completion function security modes. No SQL writes or configuration changes were made.

## Core table contract
The four course-runtime tables retain the same core column contract in both environments:
- `courses(id, title, description, total_lessons, created_at)`
- `lesson_content(lesson_key, course_id, title, content_html, updated_at)`
- `enrollments(user_id, course_id, status, enrolled_at, completed_at)`
- `lesson_progress(user_id, course_id, lesson_key, completed_at)`

Important existing key constraints:
- `lesson_content.lesson_key` is globally unique as the table primary key; it is not a composite `(course_id, lesson_key)` key.
- `enrollments` primary key is `(user_id, course_id)`.
- `lesson_progress` primary key is `(user_id, course_id, lesson_key)`.

## Confirmed environment differences

| Area | Test | Production |
|---|---|---|
| `profiles.full_name` | nullable text, no default | NOT NULL text, default `''::text` |
| `enrollments.status` CHECK | `active, completed, cancelled` | `active, completed, withdrawn` |
| `public.can_read_lesson_content(text,text)` | SECURITY INVOKER | SECURITY DEFINER |
| `public.complete_lesson(text,text)` | SECURITY INVOKER wrapper | SECURITY DEFINER implementation |
| `private.complete_lesson_impl(text,text)` | exists, SECURITY DEFINER | not present in the queried private function inventory |

Both environments pin the inspected key functions to an empty `search_path`. Core RLS policy names and the 16 policy entries on the four course-runtime tables matched in the query.

## Implications for Laki
1. Do not create one shared migration and replay it blindly in both environments.
2. Preserve Test's public INVOKER completion wrapper and its private DEFINER helper; do not overwrite it with Production's public DEFINER body.
3. Preserve Production's current function security modes when preparing its separate migration.
4. Do not change the `profiles.full_name` nullability/default or enrollment status vocabulary as an incidental side effect of Laki registration.
5. Continue using unique, globally disjoint lesson keys because `lesson_content.lesson_key` is globally unique.
6. Keep authorization, verification, enrollment, sequential reading, and progress checks explicit in each environment's acceptance tests.

## Activation status
A separate read-only check reconfirmed zero Laki course rows, lesson-content rows, enrollments, or progress rows in both environments, and neither current reader nor completion function contains the candidate `laki-course-` IDs.

## Required next steps
- Obtain authoritative schema-only exports and migration artifacts for each environment.
- Build and review separate Test and Production migrations from their own verified current definitions.
- Run the synthetic Test acceptance matrix before considering Production.
- Obtain explicit approval before any Production migration, learner-content import, merge into `main`, or Pages deployment.

## Not performed
No migrations, SQL writes, grants/revokes, RLS changes, function replacements, Auth setting changes, learner records, or deployments.
