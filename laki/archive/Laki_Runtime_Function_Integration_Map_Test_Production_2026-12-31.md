# Laki Runtime Function Integration Map — Test and Production
Date: 2026-12-31

## Purpose
This note records the exact current live function architecture and the safe integration points for the two proposed Laki course IDs. It is a design/preflight artifact, not executable SQL.

No SQL writes, DDL, migrations, grants/revokes, settings, course rows, content imports, enrollments, progress, or deployments were performed.

## Proposed runtime identities
- Course 1 ID: `laki-course-1`
- Course 1 total: 9 lessons
- Course 1 keys: `laki-course-1-lesson-01.html` through `laki-course-1-lesson-09.html`
- Course 2 ID: `laki-course-2`
- Course 2 total: 40 lessons
- Course 2 keys: `laki-course-2-lesson-01.html` through `laki-course-2-lesson-40.html`
- Combined: 49 globally unique lesson keys.

The four runtime tables and their key shapes are already present in both environments. Fresh count checks found zero Laki rows in `courses`, `lesson_content`, `enrollments`, and `lesson_progress` in both environments.

## Current live function architecture — directly inspected

### Test project: `juwsjljbdwyncicybwoq`
- `public.can_read_lesson_content(text,text)`: SECURITY INVOKER, STABLE, empty configured search_path.
- `public.complete_lesson(text,text)`: SECURITY INVOKER SQL wrapper that calls `private.complete_lesson_impl(text,text)`.
- `private.complete_lesson_impl(text,text)`: SECURITY DEFINER, empty configured search_path.
- The private helper currently contains the sequential-completion and course-key logic for the existing courses.
- The public wrapper must remain a wrapper; do not replace it with the Production PL/pgSQL body.

### Production project: `hjpmorabqdhuchpnowiw`
- `public.can_read_lesson_content(text,text)`: SECURITY DEFINER, STABLE, empty configured search_path.
- `public.complete_lesson(text,text)`: SECURITY DEFINER PL/pgSQL implementation, empty configured search_path.
- No corresponding `private.complete_lesson_impl` was returned in the targeted Production function query.
- Preserve the existing Production public implementation; do not introduce the Test wrapper/private-helper structure into Production.

### Existing authorization and progression logic to preserve
Both environments' live function bodies include:
- Reject missing `auth.uid()`.
- Require email or phone verification except for site owner.
- Require an active/completed enrollment for non-owner completion.
- Validate the requested lesson key against the ordered lesson array.
- Enforce sequential completion using the environment's current prefix helper.
- Write progress for `auth.uid()` only.
- Count completed keys against the selected course's ordered lesson list.
- Mark enrollment completed only after completed count reaches `courses.total_lessons`.

The reader gate also requires an active/completed enrollment for non-owner users, rejects unknown course IDs/keys, and uses the completed-prefix helper before allowing later lessons. Keep these checks intact.

## Exact missing integration points

### A. Reader gate
The current `can_read_lesson_content` branch list recognizes existing Kurmanji, Kelhuri, phonetics, and orthography IDs, but does not recognize either Laki ID.

Required additions to the ordered lesson list in BOTH environments:
```sql
ELSIF p_course_id = 'laki-course-1' THEN
  SELECT array_agg('laki-course-1-lesson-' || lpad(n::text, 2, '0') || '.html' ORDER BY n)
    INTO lesson_order FROM generate_series(1, 9) AS g(n);
ELSIF p_course_id = 'laki-course-2' THEN
  SELECT array_agg('laki-course-2-lesson-' || lpad(n::text, 2, '0') || '.html' ORDER BY n)
    INTO lesson_order FROM generate_series(1, 40) AS g(n);
```

### B. Completion implementation
Required matching additions to the ordered lesson list in:
- Test: `private.complete_lesson_impl(text,text)`
- Production: `public.complete_lesson(text,text)`

Use the same two ordered arrays above. Add both IDs to the existing branch that counts progress by `lesson_order`, rather than the special grouped-count branch used by `orthography-kurdik`.

Do not change the completion helper's owner bypass, verification checks, enrollment checks, sequential checks, status updates, or result JSON contract.

### C. Course and lesson content rows
The existing generic `enroll_in_course(text)` path checks that a course row exists; no new enrollment RPC is indicated by this inspection.

The course/content import must be idempotent and use:
- `courses`: exactly 2 course rows, totals 9 and 40.
- `lesson_content`: exactly 49 rows with the keys above.
- no assessment JSON or answer-key payloads.
- no learner enrollment/progress fixtures in Production.

Before any import, verify every HTML shell against the corresponding Sorani learner source and ensure all 49 target files are present. Structural fidelity is not linguistic/source approval.

## Privilege and security requirements
- Keep function owners and empty configured search_path.
- Test: preserve `public.complete_lesson` as SECURITY INVOKER wrapper; update only the private SECURITY DEFINER helper for completion behavior.
- Production: preserve `public.complete_lesson` as SECURITY DEFINER implementation.
- Preserve each environment's current reader-gate security mode independently.
- Preserve current routine grants; no anon EXECUTE. Explicitly re-read grants after any candidate migration.
- Do not broaden table grants or create learner direct-write policies.
- Recheck default privileges before creating any new function/table; existing public-schema default privileges are broad.
- Keep RLS enabled and preserve the existing owner/enrollment access policy structure.

## Existing repository migration precedent inspected
Repository file:
`supabase/migrations/20261024122051_add_kurmanji_courses_and_protected_lessons.sql`

It demonstrates the current production-style approach: register course rows, seed lesson_content, add course-key branches to `can_read_lesson_content` and `complete_lesson`, retain empty search_path, and explicitly revoke public/anon execution before granting authenticated execution.

This file is a Kurmanji migration, not a Laki migration, and is not a safe template to replay: the live Test and Production histories differ materially, and Test uses a wrapper/private-helper completion architecture.

## Minimum acceptance checks before import/activation
1. Course rows exist exactly once with totals 9 and 40.
2. Exactly 9 and 40 lesson_content keys exist, assigned to the correct course IDs.
3. Anonymous read and execution denied.
4. Authenticated unverified account cannot enroll or complete.
5. Verified non-enrolled account cannot read lesson content or complete.
6. Enrolled verified user can read lesson 1 in each course.
7. Lesson 2 remains locked until lesson 1 is completed.
8. Completing lesson 1 unlocks lesson 2; later lessons require the full preceding prefix.
9. Cross-course key use and out-of-range keys are rejected.
10. A user cannot read or complete another user's progress.
11. Completion totals are bounded to 9/40 and ignore unrelated lesson keys.
12. Site-owner bypass behavior remains exactly as currently intended.
13. Existing non-Laki course read/completion regression suite passes.
14. Public learner HTML contains no answer keys or scoring payloads.
15. Post-migration function security modes, owners, search_path, grants, RLS policies, and default privileges are re-read and compared.

## Stop conditions
- Do not write a Test migration until authoritative schema-only snapshots and migration provenance have been reconciled.
- Do not apply any migration to Production without separate explicit approval and a Production-specific artifact.
- Do not merge PR #847 into main or deploy Pages as part of this preflight.
- Do not claim Laki activation until live rows, runtime function support, real authenticated synthetic-account tests, and deployed learner access are all verified.
