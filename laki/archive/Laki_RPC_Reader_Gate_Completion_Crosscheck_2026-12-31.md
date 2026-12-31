# Laki Runtime RPC Cross-Check — Reader Authorization vs Completion
Date: 2026-12-31
Branch: `audit/laki-course1-topic20-24-review-2026-12-30`
Method: read-only direct inspection of `pg_get_functiondef` for public RPCs in Production and Test.

## Critical verified mismatch: Kelhuri orthography reader gate
Production `public.complete_lesson(text,text)` explicitly recognizes:
- `kelhuri-orthography-12` with keys `kelhuri-orthography-lesson-01.html` through `kelhuri-orthography-lesson-12.html`.

But Production `public.can_read_lesson_content(text,text)` does **not** contain a `kelhuri-orthography-12` branch. It does contain `kelhuri-grammar-20` and other course branches. Therefore the completion RPC knows the 12-lesson Kelhuri orthography course while the reader authorization RPC does not list it. This is a verified function-definition inconsistency; the exact user-visible impact depends on how the page invokes the read gate and must be tested with an authenticated staging account.

Test `public.can_read_lesson_content` also lacks `kelhuri-orthography-12`. Test `public.complete_lesson` is only a SQL wrapper that calls `private.complete_lesson_impl`; this query did not retrieve the private implementation, so do not claim whether it has or lacks the Kelhuri 12 branch without separately inspecting that exact private function.

## Current security modes and definitions
| Function | Production | Test |
|---|---|---|
| `can_read_lesson_content(text,text)` | PL/pgSQL, STABLE, SECURITY DEFINER, empty search_path | PL/pgSQL, STABLE, SECURITY INVOKER, empty search_path |
| `complete_lesson(text,text)` | PL/pgSQL, SECURITY DEFINER, empty search_path | SQL wrapper, SECURITY INVOKER, empty search_path, calls `private.complete_lesson_impl` |

Production completion RPC enforces authenticated identity, email/phone verification (except site owner), valid course/lesson key, active/completed enrollment (except site owner), sequential completion, progress upsert, and enrollment completion update. It has existing branches for Kurmanji, Kelhuri grammar, Kelhuri orthography, and Kurdik orthography. Preserve all of them in any future migration.

Production reader RPC checks authenticated identity, site-owner bypass, active/completed enrollment, known course ID, lesson key membership, and completed-prefix progression. It currently has branches for Kurmanji courses, Kelhuri grammar, and Kurdik orthography; the Kelhuri orthography 12 branch is absent.

## Laki remains absent
Neither Production nor Test reader/completion definitions contain `laki-course-1` or `laki-course-2`. The prior live read-only audit also found no Laki course, lesson content, enrollment, or progress rows.

## Required next steps (do not execute as part of this archive)
1. Retrieve and inspect the exact Test `private.complete_lesson_impl` definition and ACLs.
2. Reconcile the reader gate gap for Kelhuri orthography with the owner of that release; do not assume this Laki audit is authorization to patch a different course.
3. Design Laki branches for both `can_read_lesson_content` and `complete_lesson` using distinct candidate IDs and verified lesson keys.
4. Test on an isolated staging project with test identities and explicit assertions for anonymous denial, unverified user denial, unenrolled user denial, first lesson access, sequential gating, completion counts, and non-regression of all existing course branches.
5. Align Test security modes with Production before using Test as an authorization sign-off environment.
6. Do not apply migrations to Production until provenance, review, staging tests, and explicit authorization are complete.

## Safety
Only SELECT metadata/function-definition queries were run. No SQL writes, migrations, enrollment/progress changes, Edge Function changes, or Pages deployment occurred.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
