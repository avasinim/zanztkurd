# Laki Courses Staging Runtime Test Matrix — 2026-12-31

## Purpose and boundary

This is a pre-activation test specification for the two Laki course candidates. It is not evidence that the tests have run. It does not register courses, alter Supabase, or modify learner records.

Grounded source files on branch `audit/laki-course1-topic20-24-review-2026-12-30`:
- `laki/course-content-manifest.json` (blob `9e9945f49e5e050a13c2592e594904e29fab90ac`): status `content_inventory_only_not_runtime_activation`; Course 1 has 9 numbered Sorani drafts; Course 2 has 40; runtime IDs/keys are null.
- `laki/runtime-integration-candidate.json` (blob `dac00e833b139d1ee2e4fcffcd7f724b384523c9`): proposal-only candidate IDs and key patterns; assessment disabled; no enrollment/progress writes.
- `laki/reader.html` (blob `34d9296157e8630c124dbdce1bcd29b4583c6a3b`): public reader serves Sorani learner Markdown, restricts files to course-specific patterns, scopes previous/next navigation to the current list, and displays a notice that scored assessment is disabled.
- Live Test/Production RPC inspection recorded in prior archive: neither environment currently contains Laki reader/completion branches.

## Candidate IDs (proposal only; not registered)

| Course | Candidate course ID | Candidate lesson keys | Count |
|---|---|---|---:|
| Course 1 — `ڕێنووسی سەرەتایی لەکی` | `laki-course-1` | `laki-course-1-lesson-{01..09}.html` | 9 |
| Course 2 — `ڕێزمان و مۆرفۆلۆجی لەکی` | `laki-course-2` | `laki-course-2-lesson-{01..40}.html` | 40 |

These are only the values proposed in the candidate JSON. Do not insert them into live tables until the integration migration, source conversion, and tests have been reviewed.

## Staging test matrix

All tests below must run in an isolated Test/staging project with dedicated test identities and disposable test enrollments. No real learner accounts or production records.

| ID | Test identity / setup | Action | Expected result | State mutation allowed? |
|---|---|---|---|---|
| AUTH-01 | No session | Call reader authorization for either Laki course | Deny; no lesson content returned | No |
| AUTH-02 | Authenticated, unverified identity | Request a protected Laki lesson | Deny with the platform's verification-required behavior | No |
| AUTH-03 | Verified user, no enrollment | Request protected Laki lesson | Deny; no content leak | No |
| AUTH-04 | Verified user enrolled in Course 1 only | Request Course 1 lesson 01 | Allow only Course 1 lesson 01 | No |
| AUTH-05 | Same Course 1 user | Request Course 2 lesson 01 | Deny; cross-course isolation | No |
| AUTH-06 | Verified user enrolled in Course 2 only | Request Course 2 lesson 01 | Allow only Course 2 lesson 01 | No |
| AUTH-07 | Same Course 2 user | Request Course 1 lesson 01 | Deny; cross-course isolation | No |
| AUTH-08 | User enrolled but enrollment withdrawn/cancelled/otherwise inactive | Request a lesson | Deny according to canonical active-enrollment states; reconcile Test/Production enum differences before running | No |
| AUTH-09 | Anonymous role | Attempt direct reader/completion RPC calls | Deny; no content or progress disclosure | No |
| AUTH-10 | Authenticated role | Attempt direct call to internal `private.complete_lesson_impl` | Must not be exposed as a client RPC; confirm API schema exposure and ACL design before test; desired client surface is the approved public wrapper only | No |
| PROG-01 | Enrolled user, first lesson | Complete Course 1 lesson 01 | Progress row created/updated for that user/course/key only | Yes, staging only |
| PROG-02 | Same user, skip lesson 02 and submit lesson 03 | Completion attempt | Reject with previous-lesson-required behavior; no progress advancement | No |
| PROG-03 | Same user, complete lesson 02 after lesson 01 | Completion attempt | Accept; only own progress changes | Yes, staging only |
| PROG-04 | Enrolled user, first lesson of Course 2 | Complete lesson 01 | Accept independently of Course 1 progress | Yes, staging only |
| PROG-05 | Course 1 user attempts Course 2 completion | Completion attempt | Reject; no cross-course progress write | No |
| PROG-06 | Unenrolled/withdrawn user | Completion attempt | Reject; no progress or enrollment mutation | No |
| PROG-07 | Repeat completion of an already completed lesson | Completion attempt | Idempotent result; no duplicate progress row | Yes, staging only |
| PROG-08 | Complete final lesson in each course | Completion attempt | Enrollment status transitions only when the exact course lesson count is satisfied (9 and 40 respectively); verify counts against registry | Yes, staging only |
| DATA-01 | Query course registry/content before/after test | Compare rows | Exactly two Laki course IDs and 49 approved numbered content keys; no duplicate key or cross-course association | Staging fixtures only |
| DATA-02 | Inspect source-to-runtime conversion | Compare Markdown source and rendered HTML | Reproducible conversion; source filename/provenance retained; no unsupported dialect examples introduced | No |
| DATA-03 | Inspect browser payload and network requests | Load reader and all course lessons | No answer keys, public assessment JSON, raw GitHub source fetch, or client-side scoring | No |
| UI-01 | Course 1 learner | Open first/last lesson | Correct title, Sorani disclosure, disabled scored-assessment notice, correct navigation boundaries | No |
| UI-02 | Course 2 learner | Open lesson 01, lesson 40, and supplementary draft | Navigation remains within the selected numbered/supplementary list section; no accidental jump between sections | No |
| REG-01 | Existing non-Laki course fixtures | Run reader and completion regression suite | Existing courses retain access, sequential completion, and enrollment behavior | Staging fixtures only |
| REG-02 | Existing Kelhuri course 12 | Reader authorization and completion | Resolve the previously identified completion-vs-reader-gate mismatch before Laki rollout; do not treat Laki tests as passing while this regression remains | Staging only |

## Required test execution order

1. Verify Test Data API exposed schemas in Dashboard. Confirm `private` is not client-exposed, or document the approved reason if it is. Review effective grants and function dependencies.
2. Reconcile Test/Production enrollment status values and the differing SECURITY INVOKER/DEFINER modes. Do not copy Production function security modes into Test without a deliberate security review.
3. Create an isolated staging-only migration branch and temporary course fixtures; keep candidate IDs out of Production.
4. Implement both reader authorization and completion registry branches together. Do not enable completion if the reader gate does not recognize the same course and lesson keys.
5. Execute AUTH tests first. Any unauthorized content access is an immediate stop condition.
6. Execute PROG tests with dedicated test accounts; snapshot before/after rows and prove no other user's records changed.
7. Execute DATA, UI, and REG tests. Verify all 49 numbered lesson keys and exact per-course counts.
8. Only after all checks pass, prepare a separate release review. Deployment and Production writes require explicit approval.

## Release blockers that remain visible

- Course 1's nine numbered lessons are not a complete general Laki basic-orthography syllabus; the current site explicitly discloses this. Do not label the course complete without closing that syllabus gap or presenting it transparently as a limited Harsin phonology module.
- Course 2's 40 numbered learner resources are Sorani drafts. They require source/provenance and content QA; they are not active protected lesson content.
- Scored assessments remain disabled. No public answer keys or browser-side scoring may be reintroduced.
- Laki runtime IDs/keys are unset and no Laki runtime branch exists in the inspected live RPC definitions.
- The Test `private` schema has `authenticated` USAGE and EXECUTE on the internal SECURITY DEFINER implementation. Data API exposure is still unverified; do not assume the schema name itself prevents exposure.
- The Test and Production function security modes differ. Production currently uses SECURITY DEFINER for both public reader/completion RPCs, while Test uses SECURITY INVOKER wrappers and a private SECURITY DEFINER implementation.
- The previously observed Kelhuri lesson-12 reader/completion gate mismatch needs a separate regression resolution.

## Current execution status

`SPECIFIED_NOT_EXECUTED`. This matrix is a plan, not a test report. No RPCs were invoked, no synthetic enrollment/progress fixtures were created, no schema or ACL changes were made, and no migrations or deployments occurred during preparation of this document.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو

## Read-only privilege recheck — 2026-12-31

A subsequent catalog/ACL query against the connected Test and Production projects returned:

| Check | Test | Production |
|---|---|---|
| private schema exists | Yes | Not present in queried schemas |
| authenticated has USAGE on private | Yes | N/A |
| anon has USAGE on private | No | N/A |
| private.complete_lesson_impl(text,text) is SECURITY DEFINER | Yes | N/A |
| authenticated has EXECUTE on that function | Yes | N/A |
| anon has EXECUTE on that function | No | N/A |
| public.can_read_lesson_content(text,text) | SECURITY INVOKER | SECURITY DEFINER |
| public.complete_lesson(text,text) | SECURITY INVOKER | SECURITY DEFINER |

Both projects' queried public functions had authenticated EXECUTE and no anon EXECUTE. The inspected functions have an empty configured search_path.

**Interpretation:** Test currently grants the authenticated role schema usage and execute privilege on a SECURITY DEFINER implementation in private. This is a concrete privilege-surface finding and must be resolved or explicitly justified before Laki staging. It does **not** establish that the function is reachable through PostgREST: the configured Data API exposed-schema list was not available from the database query, and must be checked in the Supabase Dashboard/API settings. Do not claim exploitability or safety based on schema naming alone.

**No changes made:** this was read-only SQL catalog inspection only. No grants, function definitions, project settings, data, migrations, or deployments were changed. The Test/Production security-mode difference remains a release blocker; do not copy either mode without reviewing the function body, caller privileges, schema exposure, and RLS behavior together.

## Lesson 32 content spot-check — examples (238) and (307)

Direct readback of `laki/learner-drafts/Course2_Lesson32_Harsini_Adpositional_Clitics_and_Verbal_Particles_Learner_Draft_2026-12-22.md` confirms that example (238) is **not missing morphological segmentation**. Lines 33–43 include the source form, six segmented units (`kīš=a`, `m-ār-ī`, `b-e=ar`, `āyl`, `m-et=e=r`, `küza`), word-by-word gloss, idiomatic translation, and a linguistic explanation distinguishing `=ar` and `=r` as `PART` from directional `=ar` (`DRCT`).

Example (307) is explicitly labelled as a secondary Fattah (2000:448) citation, not direct Harsin corpus evidence. The lesson warns against treating `=(i)rā/=(a)rā` as a verified productive Harsin particle. Its analytical question at line 138 reinforces that evidence limitation.

**QA correction:** a prior handoff described example (238) as having a blank segmentation field. The current branch file does not support that description; the field is populated. No lesson edit was needed for either example. Cross-reference labels to lessons 3, 5, 33, and 34 are present in the lesson, but their target filenames were not independently verified in this spot-check.

