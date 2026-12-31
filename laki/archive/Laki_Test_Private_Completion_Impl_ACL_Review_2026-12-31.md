# Test RPC Private Implementation and ACL Inspection — 2026-12-31

## Scope
Read-only inspection of Test Supabase project `juwsjljbdwyncicybwoq`. Retrieved exact definition and metadata for `private.complete_lesson_impl(text,text)`, plus grants on the implementation and public wrapper.

## Exact implementation findings
- Function exists in schema `private`: `private.complete_lesson_impl(p_course_id text, p_lesson_key text)`.
- Language: PL/pgSQL; return: JSONB.
- Owner: `postgres`.
- `SECURITY DEFINER` is enabled.
- Function-level `search_path` is set to the empty string.
- Its body is substantively the same course-routing and validation flow as Production's public `complete_lesson` definition at the time of inspection.
- It contains the Kelhuri orthography 12-lesson branch `kelhuri-orthography-12`.
- It does **not** contain `laki-course-1` or `laki-course-2`.

## Security checks inside implementation
The function body checks:
1. `auth.uid()` exists, else `AUTH_REQUIRED`.
2. User is site owner or has confirmed email/phone, else `EMAIL_NOT_VERIFIED`.
3. Course ID and lesson key map to a recognized ordered lesson list, else `COURSE_NOT_FOUND` / `INVALID_LESSON`.
4. User has active/completed enrollment unless site owner, else `NOT_ENROLLED`.
5. Sequential prefix completion for non-first lessons (with existing owner/Kurdik exception), else `PREVIOUS_LESSON_REQUIRED`.
6. Upserts lesson progress and updates enrollment completion when completed count reaches course total.

These are code-path observations, not an executed test of all cases.

## ACL observations
Information-schema routine privileges show:
- `private.complete_lesson_impl`: EXECUTE granted to `postgres`, `authenticated`, and `service_role`.
- `public.complete_lesson`: EXECUTE granted to `postgres`, `authenticated`, and `service_role`.
- `public.can_read_lesson_content`: EXECUTE granted to `postgres`, `authenticated`, and `service_role`.
- No `anon` EXECUTE grant appeared in these routine-privilege rows.

Important nuance: the public wrapper is SECURITY INVOKER and calls a SECURITY DEFINER implementation. Authenticated role also has direct EXECUTE on the private implementation. The implementation itself performs identity, verification, enrollment, lesson-key and sequence checks. This direct grant should nevertheless be explicitly reviewed: a schema named `private` is not by itself an access-control boundary, and function ACLs alone do not establish whether the API exposes the schema. A separate schema-privilege / API-exposure review is still required. Do not infer exploitability from the grant alone.

## Laki implications
- Test implementation is not missing; earlier uncertainty is resolved.
- It supports the same non-Laki course branches as Production, including Kelhuri orthography 12.
- It has no Laki course branches.
- Test `can_read_lesson_content` remains SECURITY INVOKER while Production's version is SECURITY DEFINER.
- Test public `complete_lesson` remains an invoker wrapper; Production public `complete_lesson` is a direct definer implementation.
- The prior Test-vs-Production security-mode mismatch remains material.

## Next safe checks
1. Inspect `private` schema USAGE grants and PostgREST exposed-schema configuration; confirm whether authenticated clients can address the private schema directly.
2. Compare the exact Test implementation with Production's current public definition using normalized function bodies, and record only meaningful differences.
3. Do not change ACLs or function definitions during this audit.
4. Only after explicit approval, stage a least-privilege design that preserves server-side checks and blocks unintended direct invocation where appropriate.
5. Laki runtime still needs separate branches in both read authorization and completion RPCs, plus staging tests and curriculum approval.

## Safety boundary
Only SELECT metadata/function-definition queries were run. No RPC was invoked, no progress or enrollment rows were changed, and no SQL writes, migrations, deployments, or production changes occurred.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
