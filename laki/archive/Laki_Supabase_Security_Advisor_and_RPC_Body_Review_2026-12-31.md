# Supabase Security Advisor Review — Laki Readiness — 2026-12-31

## Scope and method

Read-only review of current Supabase security issues and function definitions in:
- Test: `juwsjljbdwyncicybwoq`
- Production: `hjpmorabqdhuchpnowiw`

Used the current Supabase Security Advisor issue feed and read-only `pg_get_functiondef` inspection. No grants, function bodies, auth settings, schema exposure settings, migrations, data, or deployment were changed.

## Advisor findings

| Finding | Test | Production | Interpretation |
|---|---:|---:|---|
| Leaked Password Protection Disabled | 1 warning | 1 warning | Auth hardening gap; independent of Laki runtime activation |
| Authenticated SECURITY DEFINER function executable | 7 affected functions | 11 affected functions | Requires owner/authorization-path review; warning does not itself prove exploitability |

Test affected function set:
- `public.admin_list_enrollments()`
- `public.admin_list_progress()`
- `public.admin_list_users()`
- `public.admin_set_enrollment_status(uuid,text,text)`
- `public.enroll_in_course(text)`
- `public.is_site_owner()`
- `public.student_has_enrollment(text)`

Production affected function set includes the above common functions and:
- `public.admin_list_site_feedback(text)`
- `public.admin_moderate_site_feedback(uuid,text)`
- `public.can_read_lesson_content(text,text)`
- `public.complete_lesson(text,text)`

## Function-body review relevant to Laki

Production:
- `public.can_read_lesson_content(text,text)` is SECURITY DEFINER, has an empty search_path, rejects `auth.uid() IS NULL`, grants owner bypass, requires an active/completed enrollment, validates the course-specific lesson key, and enforces the completed-lesson prefix.
- `public.complete_lesson(text,text)` is SECURITY DEFINER, has an empty search_path, rejects a null UID, checks verified email/phone except for site owner, validates the course/lesson key, requires active/completed enrollment except for owner, enforces sequential completion (with the existing orthography-kurdik exception), and writes progress for `auth.uid()`.
- Neither function currently contains either Laki course ID or its proposed lesson-key pattern. This is another confirmation that Laki is not active in Production.

Test:
- `public.can_read_lesson_content(text,text)` is SECURITY INVOKER and also has no Laki branch.
- `public.complete_lesson(text,text)` is a SECURITY INVOKER SQL wrapper around `private.complete_lesson_impl`.
- The private implementation is SECURITY DEFINER and the earlier ACL audit found `authenticated` has schema USAGE and EXECUTE. Whether PostgREST exposes `private` remains unverified.
- Test and Production therefore differ materially in security mode. Do not copy one environment's function definition into the other without a security review.

## Risk interpretation

1. The advisor warning for the two Production lesson RPCs is material because both are callable by authenticated clients and execute with definer privileges. The bodies inspected include user identity, verification, enrollment, course/key, and sequential-progress checks; these are positive safeguards, but they do not replace endpoint-level negative tests with non-owner identities.
2. The admin SECURITY DEFINER warnings should be reviewed as a set. The inspected admin list/set functions check `public.is_site_owner()` before returning or changing privileged records. This is reassuring but not a substitute for verifying the owner predicate, grants, and denial behavior through real authenticated test identities.
3. The `is_site_owner()` helper itself is SECURITY DEFINER and callable by authenticated clients; it returns a boolean and does not return protected records. Its owner identity rule should still be reviewed and documented.
4. Leaked Password Protection is a separate Auth setting. Enablement is an owner-side Dashboard decision; it is not required to add Laki course IDs and was not changed.
5. No advisor finding was dismissed as harmless solely because the function body contains checks.

## Laki-specific release gates

- Do not add Laki to the Production reader or completion RPCs yet.
- First align Test and Production security architecture: decide which public RPCs are intentionally SECURITY DEFINER, ensure empty search_path and explicit identity/authorization checks, and keep internal implementation helpers outside the exposed Data API schema.
- Confirm Data API exposed schemas in Dashboard. SQL catalog inspection cannot prove the hosted PostgREST exposed-schema configuration.
- Run negative tests with disposable non-owner authenticated accounts: anonymous, unverified, verified but unenrolled, wrong-course enrollment, withdrawn enrollment, and skipped lesson.
- Confirm that owner bypass is deliberate and that no caller can supply another user's ID to progress completion.
- Review all 11 Production advisor-flagged SECURITY DEFINER functions, not only the Laki-related pair, before changing shared security patterns.

## Status

`READ_ONLY_REVIEW_COMPLETE; NO_REMEDIATION_APPLIED`.

The advisor returned complete security checks for both projects, but the findings above remain open. No production or test schema/configuration was modified. No Laki course activation, public assessment, or learner-progress writes were performed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
