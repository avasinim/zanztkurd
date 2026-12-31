# Laki Runtime Migration Design — Function and Access Contract
Date: 2026-12-31
Branch: `audit/laki-course1-topic20-24-review-2026-12-30`
Status: design note only; NOT executable migration.

## Why this note exists
The source audit established that browser routes and completion UI exist, while the server RPCs do not recognize either Laki course ID. This note narrows the implementation contract so a future migration can be authored and reviewed without guessing or touching production.

## Canonical IDs and lesson keys
| Course | Course ID | Total | Exact lesson key sequence |
|---|---|---:|---|
| Course 1 | `laki-course-1` | 9 | `laki-course-1-lesson-01.html` … `laki-course-1-lesson-09.html` |
| Course 2 | `laki-course-2` | 40 | `laki-course-2-lesson-01.html` … `laki-course-2-lesson-40.html` |

These are candidate identifiers in the repository, not registered production IDs. The manifest remains inventory-only; do not fill its runtime IDs until registration is approved and verified.

## Server functions that must agree
### `public.can_read_lesson_content(p_course_id text, p_lesson_key text)`
- Add explicit branches for the two Laki IDs and generate the ordered keys with `generate_series(1,9)` and `generate_series(1,40)`.
- Preserve current behavior: unauthenticated false; site owner bypass; active/completed enrollment required for learners; unknown course or unknown lesson key false; first lesson available; subsequent lesson requires the entire preceding prefix in `lesson_progress`.
- Keep this function as the single authority used by the `lesson_content` SELECT RLS policy and the browser sequence preflight.
- Preserve function grants and security-definer/search-path hardening from the exact remote definition, not from a guessed historical migration.

### `public.complete_lesson(p_course_id text, p_lesson_key text)`
- Add both Laki IDs to the ordered-key resolver and the recognized course completion-count branch.
- Preserve auth and email/phone verification checks, enrollment check, owner behavior, prefix requirement, and existing upsert semantics.
- Count only keys belonging to the resolved Laki lesson order. Read `total_lessons` from `public.courses`; only mark enrollment completed when count reaches that exact total.
- Unknown course and malformed/out-of-range key must raise the existing errors, not silently record progress.
- Preserve function grants and hardening from the exact remote definition.

### Course registration and lesson content
- Register course rows only after the Course 1 incomplete-syllabus disclosure is approved and Course 2 draft/provenance gate is signed off.
- Content rows must have matching `course_id`, exact `lesson_key`, and generated `content_html`. Preserve source Markdown path and reproducible build provenance.
- Do not import public quiz JSON or answer keys. Keep assessment disabled.
- Confirm the exact `lesson_content` uniqueness/index constraints before designing an upsert. The source repository history has previously documented schema/migration divergence; do not assume a local schema snapshot equals production.

## Required automated test matrix
Run against an isolated test project with synthetic users only. Do not use production learner accounts or mutate existing learner progress.

| Case | Expected |
|---|---|
| unauthenticated request to either course | denied |
| enrolled verified learner opens lesson 01 | allowed |
| learner opens lesson 02 before lesson 01 completion | denied |
| learner completes lesson 01 then opens lesson 02 | allowed |
| learner skips lesson 02 and requests lesson 03 | denied |
| un-enrolled learner requests lesson 01 | denied |
| owner requests any valid lesson | allowed, preserving owner policy |
| malformed course/lesson pairing | denied / existing invalid-key error |
| Course 1 completion count | bounded to 9 exact keys |
| Course 2 completion count | bounded to 40 exact keys |
| final lesson completed | enrollment becomes completed exactly once |
| non-final lesson completed | enrollment remains active |
| learner A attempts to read learner B's progress | denied by existing RLS |
| public/anon tries to read answer keys | no public answer-key objects exist |

## Migration-history and rollout gates
1. Reconcile production and test migration histories first. Their versions have previously diverged; the current repository contains recovery notes warning against treating reconstructed SQL as original migration bytes.
2. Read exact live definitions of `can_read_lesson_content`, `complete_lesson`, `student_has_enrollment`, relevant policies, grants, constraints, and course rows in both environments.
3. Generate a new uniquely versioned migration only after reconciling remote histories. Never use `migration repair`, `db reset`, or `db push` to hide the mismatch.
4. Apply to an isolated test environment only after explicit authorization; run the matrix above, read back function definitions and rows, and run all repository tests.
5. Production rollout requires separate explicit approval, a verified backup/rollback plan, and a final diff/read-back. Do not deploy Pages or seed content as a substitute for server registration.

## Release decision
**No migration has been authored or applied in this commit.** The current source branch does not provide enough trustworthy evidence to generate a safe executable migration: live production/test migration histories diverge, the production function definitions must be treated as authoritative, and Course 1's curriculum gate remains open. This document is a concrete implementation and test contract, not a claim of activation.
