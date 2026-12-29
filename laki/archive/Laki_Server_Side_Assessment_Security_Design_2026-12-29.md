# Laki server-side assessment security design

**Date:** 2026-12-29  
**Status:** Design only; no database or runtime changes authorized or performed.  
**Related audits:** `Laki_Assessment_Answer_Key_Publication_Boundary_Audit_2026-12-29.md`

## Objective

Restore scored Laki assessments only when answer keys and grading explanations are unavailable to browsers and public source, and when the server independently validates and records each attempt.

## Existing implementation facts

- `laki/reader.html` fetches learner Markdown from `laki/learner-drafts/`, renders it, and calls `showAssessmentNotice()`. The notice says scored testing is temporarily disabled. The reader does not fetch assessment JSON.
- The 49 assessment JSON files in `laki/assessments/` are in a public GitHub repository and contain `correctOption` and `explanation` fields.
- The current assessment security audit script explicitly reports `security_review_only_not_scored_quiz_ready`.
- A historical recovery copy of the `lesson_quiz_results` schema shows student-scoped SELECT, INSERT, UPDATE, and DELETE policies. Client-writable scores must not be trusted as authoritative assessment results.
- Existing Supabase Edge Functions provide a project pattern for bounded JSON parsing, CORS validation, method checks, and server-side secrets. These patterns are examples, not proof that the required auth/scoring endpoint already exists.

## Target architecture

### 1. Content separation

- Keep only learner-safe question prompts, option labels, stable question IDs, lesson IDs, and assessment version identifiers in public/client-delivered content.
- Move `correctOption`, grading explanations, scoring weights, and any answer-derived hints into a private server-only store.
- Do not place keys in public Git, static JSON, HTML, JavaScript bundles, source maps, downloadable artifacts, browser storage, or client-readable database schemas.
- Do not treat Pages artifact exclusion as a substitute for removing answer keys from the public repository and addressing reachable Git history.

### 2. Server-side attempt endpoint

A Supabase Edge Function (or equivalent trusted backend) should:

1. Accept only POST requests with a bounded JSON body.
2. Validate the request origin as a browser hardening measure, not as authentication.
3. Validate the user's access token with Supabase Auth and derive the user ID from the verified token; never accept a client-supplied user ID as authority.
4. Check the user's enrollment and lesson eligibility on the server.
5. Load the active assessment version and answer keys from a server-only store.
6. Validate question IDs and option IDs against that version; reject unknown, duplicate, missing, or malformed answers according to an explicit attempt policy.
7. Compute the score and pass/fail result on the server. Ignore or reject client-supplied score, pass flag, correct answers, and explanation fields.
8. Persist the attempt and result through a narrowly scoped server-side operation. Do not grant the browser direct INSERT/UPDATE authority over authoritative scores.
9. Return only the score/result summary and learner-safe feedback required by the product. Never return the answer key or private grading explanation.
10. Apply rate limits, replay/duplicate-submission handling, audit logging without answer leakage, and generic error responses.

### 3. Database and authorization boundary

- Put answer keys in a non-exposed schema or a private backend store that is not available through the public Data API.
- Enable RLS on exposed tables and grant only the minimum required privileges.
- Keep private answer-key reads server-only. Never expose a service-role or secret key in browser code.
- Prefer a narrow server-side function/endpoint with explicit authorization. Avoid broad `SECURITY DEFINER` functions; if one is proven necessary, keep it out of exposed schemas, verify caller identity and authorization inside it, restrict EXECUTE grants, pin its search_path, and run database security advisors.
- Students may read only their own attempt summaries. Authoritative attempt writes should be performed by the trusted backend, not by client-submitted score fields.
- Do not assume the existing `lesson_quiz_results` policies are safe for this design; inspect actual live schema and policies before proposing any migration.

### 4. Browser behavior

- Keep the current inactive notice until the complete server-side path is deployed and verified.
- When activated, send only question IDs and selected option IDs to the endpoint.
- Never download keys and never calculate the authoritative score in JavaScript.
- Do not store answer keys in localStorage/sessionStorage or embed them in page source.

## Required verification before activation

- Anonymous request cannot fetch assessment keys or submit an attempt.
- Authenticated but unenrolled user cannot submit an attempt for a protected course.
- A client cannot forge user ID, score, pass flag, correctOption, or explanation.
- Repeated/replayed submissions follow a documented policy and cannot inflate progress.
- Browser network responses, HTML, JavaScript bundles, source maps, and Pages artifacts contain no keys or grading explanations.
- Server independently calculates the expected result for correct, incorrect, malformed, duplicate, and cross-user submissions.
- A student can read only their own attempt summary; another student's result is inaccessible.
- Rate-limit and audit-log tests pass without logging secret answer material.
- Public repository and reachable Git history remediation is complete and independently reviewed.
- Test-project validation passes before any consideration of production changes.

## Safe implementation sequence

1. Keep all scored assessment UI disabled.
2. Build and test a server-only prototype against the dedicated test Supabase project only, after reviewing current Supabase documentation and actual test-project schema/policies.
3. Add synthetic users and synthetic attempts; do not use student records.
4. Validate endpoint authorization, scoring, rate limits, and browser network output.
5. Remove keys from the public repository and remediate reachable Git history under a separately reviewed, coordinated plan.
6. Re-run the publication/history audit and security review.
7. Only then propose a production migration/deployment plan for explicit authorization.

## Scope restrictions

This document does not authorize:
- production Supabase changes, migrations, data writes, secrets, or settings changes;
- production Pages source/configuration changes;
- rewriting public Git history or force-pushing branches;
- activating scored assessments or exposing answer keys to the browser.

The current inactive learner notice remains the safe behavior until the full sequence is completed.
