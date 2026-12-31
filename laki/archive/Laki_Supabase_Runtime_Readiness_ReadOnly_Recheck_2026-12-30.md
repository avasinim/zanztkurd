# Laki Runtime Readiness — Live Supabase Read-Only Recheck

**Date:** 2026-12-30  
**Repositories/branch:** `avasinim/zanztkurd`, `audit/laki-course1-topic20-24-review-2026-12-30`  
**Scope:** Read-only inspection of the current production and test Supabase schemas, migration lists, course rows, lesson-content counts, and relevant RLS policies. No database writes were performed.

## 1. Projects inspected
- Production project ref: `hjpmorabqdhuchpnowiw`
- Test project ref: `juwsjljbdwyncicybwoq`

Both returned the expected public application tables. `public.lesson_content` has columns `lesson_key`, `course_id`, `title`, `content_html`, and `updated_at`; `public.courses` has `id`, `title`, `description`, and `total_lessons`. Both tables have RLS enabled in both projects.

## 2. Current production course/content inventory
The live production query returned these course rows and joined lesson-content counts:

| Course ID | Total lessons | Content rows |
|---|---:|---:|
| `kelhuri-grammar-20` | 20 | 0 |
| `kelhuri-orthography-12` | 12 | 0 |
| `kurmanji-course-1` | 26 | 26 |
| `kurmanji-course-2` | 12 | 12 |
| `kurmanji-dengnasi-27` | 27 | 27 |
| `orthography-kurdik` | 26 | 42 |
| `phonetics-phonology-kurdik` | 32 | 32 |

**No Laki course ID or Laki lesson-content row was present.** This confirms that neither proposed Laki course is registered in production at the time of this read-only check.

The current production result differs from older notes that described six course rows. The live read is authoritative for this recheck: seven rows were returned.

## 3. Current test course/content inventory
The test project returned the same seven course IDs. Joined lesson-content counts were:
- Kurmanji course 1: 26.
- Kurmanji course 2: 12.
- Kurmanji Dengnasi: 27.
- Kelhuri grammar: 0.
- Kelhuri orthography: 0.
- Kurdish orthography: 0.
- Kurdish phonetics/phonology: 0.

**No Laki course ID or Laki lesson-content row was present in test either.**

## 4. RLS observations
Both environments currently report RLS enabled for `courses`, `lesson_content`, `lesson_progress`, and `enrollments`.

The inspected lesson-content SELECT policy is enrollment/owner gated and calls `can_read_lesson_content(course_id, lesson_key)`. Insert/update/delete policies are owner-gated. This is an important runtime constraint: simply adding public lesson HTML or a course row does not establish learner access. Any Laki integration must verify the owner workflow, authenticated enrollment checks, sequential lesson-access function, and progress rules as a coherent whole.

## 5. Migration history observations
- Production returned 65 migration records.
- Test returned 41 migration records.
- Migration version IDs and migration names differ between environments, including corresponding Kurmanji and Kelhuri changes.
- Production includes two recent Kelhuri migrations: `20261226124934 enable_kelhuri_grammar_progress` and `20261230140400 activate_kelhuri_orthography_12_progress`.
- Test includes Kelhuri migrations with different version IDs and an additional hardening migration.
- No migration name in either returned list identifies a Laki activation.

The differing histories are not safe to reconcile by replaying, repairing, resetting, or blindly pushing migrations. Before any Laki migration is prepared, inspect the original repository migration files and compare actual SQL/schema/policies against both environments. This review did not modify migration history.

## 6. Activation blockers confirmed
1. Neither environment contains Laki course rows.
2. Neither environment contains Laki lesson-content rows.
3. Manifest lesson runtime IDs/keys remain null.
4. Runtime candidate remains `proposal_only_not_active`.
5. Course 1 still has a syllabus-scope gap: its nine numbered lessons are mainly Harsin phonology, not a complete basic orthography curriculum.
6. Course 2 has 40 Sorani drafts, but its publication gate still requires source-provenance review and transparent evidence-level disclosure.
7. Existing RLS requires more than public Pages output: course registration, protected content mapping, authenticated enrollment, and sequential-access checks must align.

## 7. Explicit non-actions
- No `INSERT`, `UPDATE`, `DELETE`, DDL, migration application, migration repair, migration reset, or migration push.
- No course registration or lesson-content seeding.
- No enrollment, profile, quiz-result, or progress-row changes.
- No assessment key publication or client-side scoring.
- No main-branch change or Pages deployment.

## 8. Recommended next implementation sequence
1. Finish Course 1 syllabus scope decision and Course 2 evidence matrix.
2. Inspect all relevant migration source files and runtime application code on the working branch.
3. Reconcile production/test schema and migration histories before authoring any DDL.
4. Design a minimal, reversible, protected Laki course/content integration with RLS and sequential access.
5. Validate it in a genuinely isolated test environment and run read-back queries.
6. Obtain editorial acceptance and deploy only through a reviewed merge/deployment path.

**Conclusion:** Live recheck confirms the Laki courses are not registered in either Supabase environment. This is a verified blocker, not a completed activation. The existing learner drafts and archives remain safely separate from production learner data.
