# Laki Private Schema Exposure and Function ACL Follow-up — 2026-12-31

## Verified database facts

Read-only SQL metadata checks were run against Test project `juwsjljbdwyncicybwoq` and Production project `hjpmorabqdhuchpnowiw`.

### Schema USAGE
| Project | Schema | anon USAGE | authenticated USAGE | service_role USAGE |
|---|---|---:|---:|---:|
| Test | `private` | false | true | false |
| Test | `public` | true | true | true |
| Production | `private` | schema absent from queried namespace result | schema absent from queried namespace result | schema absent from queried namespace result |
| Production | `public` | true | true | true |

The Test project has a `private` schema. `authenticated` has USAGE on it, while `anon` and `service_role` do not. Production has no `private` schema in the inspected schema list.

### Function EXECUTE ACL
Test ACL metadata:
- `private.complete_lesson_impl(text,text)`: EXECUTE to `postgres`, `authenticated`, `service_role`.
- `public.complete_lesson(text,text)`: EXECUTE to `postgres`, `authenticated`, `service_role`.
- `public.can_read_lesson_content(text,text)`: EXECUTE to `postgres`, `authenticated`, `service_role`.

Production ACL metadata:
- `public.complete_lesson(text,text)` and `public.can_read_lesson_content(text,text)`: EXECUTE to `postgres`, `authenticated`, `service_role`.

The reported ACL arrays did not list `anon`. This is not a complete audit of inherited privileges, role membership, API exposure, or every effective privilege path.

## API exposure is not confirmed
The SQL session returned NULL for `current_setting('pgrst.db_schemas', true)` and `current_setting('pgrst.db_extra_search_path', true)` in both projects. These NULL values do **not** prove which schemas are configured as exposed by the hosted Data API. The Supabase project metadata tool does not return the Data API exposed-schema setting either.

Therefore:
- We have confirmed that Test `authenticated` has database USAGE on `private` and EXECUTE on the definer implementation.
- We have **not** confirmed whether `private` is exposed through PostgREST / the Data API.
- Do not claim that the implementation is reachable by client REST calls until the Dashboard Data API exposed-schema configuration (or an authorized API-level test) is checked.

## Security interpretation
The Test implementation is SECURITY DEFINER, owned by postgres, with empty search_path, and it performs its own `auth.uid()`, verification, enrollment, course-key, and sequence checks. This reduces some risks but does not replace a least-privilege API boundary. A schema called `private` is not automatically inaccessible: Test's `authenticated` role currently has USAGE on it.

The direct EXECUTE grant to authenticated on the internal implementation is broader than necessary if all clients are intended to call only `public.complete_lesson`. However, do not revoke it based on this audit alone: first verify actual API exposure and all internal dependencies/call paths, then stage and regression-test any ACL change.

## Required owner-side check
In the Supabase Dashboard for the Test project, inspect **Integrations → Data API → Exposed schemas** and verify whether `private` is included. Repeat for Production if a private schema is later introduced. Record the setting without changing it during this audit.

## Laki status
Neither Test nor Production reader/completion RPC definitions contain Laki course branches. No Laki activation or DB changes were made. Future Laki runtime work must add matching, ordered course branches to both the reader authorization and completion implementation, with staging-only tests and preservation of existing course behavior.

## Safety
Only SELECT metadata/function-definition queries and project metadata reads were run. No RPC invocation, SQL write, migration, grant change, deployment, learner progress change, or enrollment change occurred.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
