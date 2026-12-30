# Laki assessment: server-side scoring design
Date: 2026-12-28
Status: design proposal only; not deployed

## Why this is required

The repository is public. The current 49 assessment JSON files contain 245 `correctOption` fields and 245 grading `explanation` fields. Those values are publicly readable from the repository. The learner HTML preview currently has no detected answer-key structure, but that does not make the assessment source private.

There is a second integrity issue: the recovered production definition for `public.lesson_quiz_results` grants authenticated users their own INSERT and UPDATE operations, and the recovered policies check row ownership rather than whether the submitted score was actually earned. A browser client can therefore be treated as untrusted for `passed`, `score`, `total_questions`, and `passed_at`. RLS ownership alone does not prove a score.

## Required trust boundaries

1. Browser sends only a lesson key and selected option IDs. It never sends a user ID, score, pass flag, total question count, correct option, or explanation.
2. Edge Function validates the bearer token with Supabase Auth and obtains the user ID from the validated JWT only.
3. Edge Function verifies an active enrollment and that the lesson belongs to that enrolled Laki course. This cannot be enabled until the Laki course IDs and lesson rows exist and the current production access policy is reconciled.
4. The grading key is stored server-side. No anon/authenticated role receives SELECT access to it; no client policy is created for the key table.
5. The Edge Function compares submitted option IDs to server-held keys and computes score, total, pass state, and pass timestamp itself.
6. Only the server/service role may insert or update quiz-result rows. Authenticated learners may read only their own result rows.
7. Rate limiting, attempt idempotency, duplicate question/answer rejection, payload size limits, and audit logging are required.

## Suggested data separation

- Learner-safe assessment table or view: lesson key, assessment version, question IDs, prompts, and option IDs/text only.
- Server-only key table: lesson key, assessment version, question ID, correct option ID, and grading-only explanation.
- Result table: user ID, lesson key, assessment version, score, total, pass state, attempt ID, and server-generated timestamps.

Do not put the server-only key table in a schema exposed to PostgREST unless the API exposure and grants are explicitly proven safe. If a public-schema table is used for operational reasons, enable RLS, create no anon/authenticated policies, revoke all table privileges from anon/authenticated, and grant only the server role. The service-role secret must exist only in Edge Function secrets and must never be embedded in the browser bundle or repository.

## Existing result-table policy change required

Before scored quizzes are enabled:
- Remove authenticated INSERT, UPDATE, and DELETE privileges/policies on `public.lesson_quiz_results`.
- Retain authenticated SELECT only for the row where `user_id = auth.uid()`.
- Permit result writes only through the trusted server path.
- Add database constraints such as `score <= total_questions` and consistent pass-state invariants, but do not rely on constraints alone to authenticate the score.
- Verify owner/admin operational access separately and preserve least privilege.

The recovered production SQL is evidence, not an executable migration. Production migration history is currently inconsistent with the local migration directory. Do not repair migration history, push, reset, apply SQL, or write production data until original migration history and SQL are reconciled.

## Proposed request/response contract

Request:
```json
{
  "lessonKey": "laki-course-1-lesson-01.html",
  "answers": [
    { "questionId": "q1", "optionId": "b" }
  ]
}
```

The function derives the user identity from the validated JWT. It rejects unknown lesson keys, inactive/missing enrollment, duplicate question IDs, unknown option IDs, missing/extra questions, oversized payloads, and unsupported assessment versions.

Response (after server-side grading):
```json
{
  "attemptId": "server-generated-id",
  "score": 4,
  "totalQuestions": 5,
  "passed": false
}
```

Never return correct option IDs or grading-only explanations in the response. Learner feedback must be a separate, deliberately reviewed safe field.

## Acceptance tests before any activation

- Anonymous request rejected.
- Invalid/expired JWT rejected.
- User A cannot submit as User B.
- User without active enrollment rejected.
- Course 1 user cannot submit Course 2 assessment without its own enrollment.
- Unknown lesson key and stale assessment version rejected.
- Duplicate, missing, extra, and unknown option IDs rejected.
- Forged `score`, `passed`, `total_questions`, `passed_at`, and `user_id` fields ignored or rejected.
- Authenticated client cannot INSERT/UPDATE/DELETE result rows directly.
- Authenticated client cannot SELECT any answer key or grading explanation.
- Server calculates and stores result; learner can SELECT only their own result.
- Rate-limit and replay/idempotency behavior tested.
- Full synthetic end-to-end test passes in a security-matched staging environment.

## Release blockers

1. Move the current grading material out of public repository and plan Git-history cleanup with explicit approval; do not assume deleting current files erases public history or caches.
2. Resolve production migration-history drift with original migration evidence; no blind migration repair.
3. Create and validate Laki course records and lesson content in staging.
4. Implement the trusted Edge Function and private key store.
5. Close client-side quiz-result write privileges.
6. Pass the acceptance suite above before production activation.

## Explicit non-actions in this change

No SQL was executed. No database rows, RLS policies, migrations, Edge Functions, assessment JSON, Git history, enrollment, or progress records were changed. This document is a design artifact only.


## Security addendum — previously published keys are compromised

The 49 existing assessment JSON files contain 245 correct-option values and 245 grading explanations, and have been publicly reachable. Therefore, moving those same values into a private table does **not** restore the secrecy or assessment integrity of those existing questions. The previous answer-key values must be treated as compromised, not as reusable secrets.

Before a scored release:

1. Retire the existing 49 assessment versions for scored use. Do not copy their correct-option values or grading explanations into the new private store and call them secure.
2. Author a fresh assessment version with new question wording and new option sets, grounded in the reviewed lesson content. The new answer keys and grading explanations must be generated and stored only in the server-only store; do not commit them to public Git, static JSON, HTML, JavaScript, source maps, or downloadable artifacts.
3. Keep learner prompts and options separate from grading keys. The browser may receive the learner-safe prompts/options, but never correct-option IDs, answer-derived hints, or grading-only explanations.
4. Add a versioned acceptance test proving that every active assessment version has a private key record, no key fields appear in any client response or build artifact, and retired versions cannot be submitted for a scored attempt.
5. Treat Git-history cleanup as a separate exposure-reduction task, not as the mechanism that makes the old assessments safe again. GitHub documents that history rewrites change commit hashes, can affect open pull requests and clones, and do not automatically remove copies in forks or cached commit views. GitHub Support's sensitive-data removal process is not a guaranteed removal path for ordinary educational answer keys.

Until fresh assessment items, server-side scoring, enrollment authorization, result-write restrictions, and staging acceptance tests are complete, scored quizzes remain disabled. This addendum is design-only: no database, migration, Edge Function, assessment file, or production setting was changed.


## Runtime boundary audit — keep Laki out of the legacy browser-scored quiz engine

A separate repository-wide runtime review found an existing generic quiz implementation in the root `lesson.html`:

- `renderQuiz(quiz)` reads each question's `correct` or `answer` value in the browser, calculates the score client-side, and declares a pass when every question is answered correctly.
- On pass, `markQuizPassed()` uses the browser Supabase client to upsert `user_id`, `lesson_id`, `passed`, `score`, `total_questions`, `passed_at`, and `updated_at` directly into `lesson_quiz_results`.
- Recovered production migration records show authenticated student INSERT/UPDATE/DELETE policies on that table; a later recovered policy definition also allows student-owned INSERT/UPDATE/DELETE. These are recovery records, not executable migration files, and must not be applied blindly.

This generic quiz path is not the Laki assessment runtime. The current `laki/reader.html` loads only the learner-draft Markdown and displays a notice that scored assessments are disabled; `laki/runtime-integration-candidate.json` explicitly says `assessmentRuntime=not_integrated_client_side_reader_only`. Preserve this separation. Do not pass Laki assessment JSON or answer keys into the generic `lesson.html` `quiz` field, and do not treat its client-calculated result as authoritative progress or a Laki score.

Before any future scored release, the generic browser-scoring/write path must either be replaced with a trusted server request or be strictly excluded from the Laki course routes. The Laki endpoint must validate the user JWT, derive the user ID server-side, check active enrollment and lesson eligibility, grade with fresh private keys, and persist the result through a narrowly scoped server-only operation. The browser must not send score/pass/user ID fields or write authoritative result rows directly.

Supabase's current guidance distinguishes a user JWT from a publishable API key and notes that privileged server clients bypass RLS; therefore the implementation must authenticate the user separately and scope any privileged operation to the verified user. The project's current JWT signing mode and actual deployed policies still require a test-environment verification before selecting the Edge Function auth wrapper. References: https://supabase.com/docs/guides/functions/auth and https://supabase.com/docs/guides/functions/auth-headers.

This is a repository/code and recovered-schema review only. No browser runtime, SQL, migration, Edge Function, Supabase project, or student record was changed.


## Edge Function feasibility review — existing project patterns and JWT compatibility

Repository inspection found only two deployed-source Edge Function implementations: `translate-page` and `translate-text`. Both enforce origin/method/body-shape limits, but neither authenticates a signed-in user or authorizes course enrollment. Origin/CORS checks are not user authentication. No Laki scoring function or repository-pinned `supabase/config.toml` was found. Consequently, the existing translation functions are not a safe drop-in template for scoring.

The current Laki candidate remains `proposal_only_not_active` and explicitly declares `assessmentRuntime=not_integrated_client_side_reader_only`. Keep that invariant until a separately reviewed scoring endpoint and its tests exist.

Current Supabase documentation (checked 2026-12-30) recommends `@supabase/server` with `withSupabase({ auth: 'user' })` for signed-in user requests, leaving platform `verify_jwt` enabled by default and using the user-scoped `ctx.supabase` client for RLS-protected operations. The privileged `ctx.supabaseAdmin` bypasses RLS and must only be used for narrowly scoped server operations with identity derived from verified claims. Important compatibility gate: Supabase's current `auth: 'user'` wrapper expects asymmetric JWT signing keys; if this project still uses the legacy HS256 JWT secret, that wrapper rejects those tokens. Before choosing the implementation, verify the project's current JWT signing mode in the test project and choose either the supported user-auth wrapper or a carefully tested legacy-token `getUser(token)` flow. Never disable JWT verification merely to silence a 401 without adding equivalent in-handler authentication.

Official references reviewed:
- https://supabase.com/docs/guides/functions/auth
- https://supabase.com/docs/guides/functions/auth-headers
- https://supabase.com/docs/guides/functions/auth-legacy-jwt
- https://supabase.com/docs/guides/database/postgres/row-level-security

Implementation acceptance criteria remain: verify caller identity; derive user ID from verified claims, never request JSON; check active enrollment and lesson/assessment version; accept only assessment ID/version plus selected option IDs; grade with fresh private keys; persist through server-only least-privilege code; return only attempt summary; rate-limit and reject replay/retired versions; test unauthorized, unenrolled, cross-user, malformed, duplicate, retired-version, and key-leak cases. No Edge Function, config, migration, SQL, Supabase project, or student data was changed in this review.
