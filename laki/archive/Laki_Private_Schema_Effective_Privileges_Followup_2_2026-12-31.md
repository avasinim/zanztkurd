# Laki Private Schema Effective Privileges — Follow-up 2 — 2026-12-31

## Additional read-only SQL results

Both projects were queried separately for role-level PostgREST settings, schema ACLs, and effective function privileges.

### PostgREST role settings
For both Test (`juwsjljbdwyncicybwoq`) and Production (`hjpmorabqdhuchpnowiw`), `pg_db_role_setting` rows for `authenticator` and `postgres` did not contain `pgrst.db_schemas` or `pgrst.db_extra_search_path`. The authenticator settings returned were session preload libraries and lock/statement timeouts. This still does not reveal the hosted Data API Dashboard's exposed-schema configuration.

### Schema ACLs
Test:
- `public`: USAGE for anon, authenticated, service_role.
- `private`: ACL `{postgres=UC/postgres,authenticated=U/postgres}`; USAGE true for authenticated, false for anon and service_role.

Production:
- `public`: USAGE for anon, authenticated, service_role.
- No `private` schema row was returned.

### Effective function privileges
The explicit `has_function_privilege` checks confirmed:
| Project | Function | SECURITY DEFINER | anon EXECUTE | authenticated EXECUTE |
|---|---|---:|---:|---:|
| Test | `public.can_read_lesson_content(text,text)` | no | false | true |
| Test | `private.complete_lesson_impl(text,text)` | yes | false | true |
| Test | `public.complete_lesson(text,text)` | no | false | true |
| Production | `public.complete_lesson(text,text)` | yes | false | true |
| Production | `public.can_read_lesson_content(text,text)` | yes | false | true |

The effective privilege checks are stronger than relying on ACL text alone. In particular, anon does not have effective EXECUTE on the listed functions.

## Security conclusion (bounded)
On Test, an authenticated database role has both schema USAGE on `private` and effective EXECUTE on `private.complete_lesson_impl(text,text)`. This proves the Postgres privilege path exists for that role. It does **not** prove that a client can invoke the function over PostgREST: the hosted Data API exposed-schema setting remains unverified, and no HTTP/RPC request was made.

The internal SECURITY DEFINER implementation should ideally not be a client-facing API surface if clients are intended to call only `public.complete_lesson`. Before considering any ACL change, inspect the Test Dashboard's exposed schemas and trace all internal dependencies. Do not revoke EXECUTE or USAGE during this read-only audit.

## Laki activation
Still no Laki course rows/reader gate/completion branch in either project. No course activation, database writes, migrations, grants, deployments, or learner progress changes were made.

## Next verification
Owner-side Dashboard check: Test project → Integrations → Data API → Exposed schemas. Confirm whether `private` is included; do not change settings. If it is exposed, plan a staging-only RPC reachability check using a dedicated test identity before proposing least-privilege ACL adjustments.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
