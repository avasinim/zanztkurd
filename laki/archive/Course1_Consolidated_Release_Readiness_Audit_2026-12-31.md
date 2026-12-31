# Course 1 — Consolidated Curriculum and Release Readiness Audit
Date: 2026-12-31
Base: current `main` when branch `audit/course1-complete-review-current-main-2026-12-31` was created.

## Executive finding
Course 1's Sorani learner materials are already published through the Avasin course page and reader routes. The repository inventory currently records 9 numbered learner drafts, 11 supplementary resources, and one excluded archival duplicate. The course page contains 20 active reader links (9 numbered + 11 supplementary). This is not equivalent to a complete, approved Laki orthography curriculum or to protected-course runtime activation.

The central academic gap remains curriculum alignment: Lesson 1 is a conceptual introduction; Lessons 2–9 primarily describe Harsin phonetics and phonology. The title currently recorded in the main-branch manifest and page is `ڕێنووسی سەرەتایی لەکی`. The earlier planning label `ڕێنووسی سەرەتایی و لەکی` should not be silently substituted; the project owner must approve any title or syllabus change.

## Verified current-main inventory
- Manifest: `laki/course-content-manifest.json`, 9 numbered lessons.
- Supplementary inventory: 11 active resources:
  - 6 support/method modules.
  - 5 proposed topics (including proposed topics 06, 15, 20, 24, 25).
- Excluded archival duplicate: `Course1_Letter_Grapheme_Sound_and_Phoneme_Learner_Draft_2026-12-22.md`; its material was incorporated into Lesson 01 and it is not a current active resource.
- Course page: `laki-course-1.html`; 20 reader links verified in current main source (9 numbered + 11 supplementary).
- All 9 numbered manifest entries currently have `publicationState: public_sorani_draft`, while `runtimeCourseId` and `runtimeLessonKey` remain null.
- Manifest status remains `content_inventory_only_not_runtime_activation`.

## Consolidated audit sources
1. `Course1_Nine_Lessons_Source_Locator_and_Evidence_Audit_2026-12-31.md` — source sections, printed-page evidence, dialect scope, uncertainty and audio limitations for Lessons 1–9.
2. `Course1_Nine_Lessons_Syllabus_Alignment_and_Release_Gaps_2026-12-31.md` — comparison between the current nine-lesson sequence and the advertised orthography learning goal.
3. `Course1_Supplementary_11_Drafts_Content_and_Curriculum_Audit_2026-12-31.md` — classification and review of all 11 supplementary files.
These three audits are included alongside this consolidated report in this branch.

## Evidence and academic scope
- Lessons 2–9 are primarily Harsin-specific phonetics/phonology, based on Belelli (2021). They must not be generalized to all Laki varieties.
- Lesson 1 introduces sound/letter/phoneme/grapheme concepts but does not establish a complete, approved Laki grapheme inventory.
- Printed-page checks are recorded for the Lesson 3 consonant chart, Lesson 4 syllable examples, Lesson 8 stress examples, and Lesson 9 imperative/clitic examples. Source forms and print-vs-digital discrepancies remain documented rather than automatically normalized.
- Lesson 6 distinguishes directly attested examples from reconstructed/internal forms. Lesson 7 records that two examples share a corpus locator and are not independent audio records. Lesson 9 distinguishes Fattah-derived evidence from a corpus-located example and retains uncertainty.
- WAV listening was not completed in the source audit. No Harsin speaker approval is claimed. These limits apply to the specific sound/speaker claims, not to publication of the Sorani learner text.

## Supplementary material classification
The 11 resources divide into six support/method modules and five proposed syllabus topics. Some are editorial/method guidance for the Avasin project rather than Laki-wide linguistic rules. In particular:
- Avasin punctuation, composition, spacing/half-space and project orthography documents are project editorial guidance; they do not by themselves establish Laki-wide norms.
- The grapheme-inventory and sound-writing correspondence proposals are methods/templates, not approved lists or correspondences.
- Proposed topics retain proposal status; their numbers are not approved official lesson sequence numbers.
- Harsin morphological hyphen/clitic notation is descriptive transcription practice and must remain distinct from Avasin learner-facing spacing policy.

## Release blockers and recommended order
1. **Curriculum decision:** approve whether the existing nine lessons should be presented as a Harsin phonetics/phonology module within Course 1, and decide the exact public course title. Do not silently rewrite the title or claim that the current nine lessons fully teach orthography.
2. **Orthography learner content:** add Sorani learner instruction for evidence-based grapheme inventory, writing/sound correspondence, word boundaries and clitics, spacing/half-space, punctuation, loanwords/proper names, and reading/writing practice. Every Laki-specific example needs source form, segmentation, word-by-word gloss, meaning, dialect, locator, and confidence.
3. **Avasin policy record:** separately approve project editorial rules (including spacing and punctuation) and label them as platform conventions, not pan-Laki linguistic facts.
4. **Evidence QA:** perform only the remaining targeted page-image/audio checks that are necessary for claims made in the lessons; log exact locators and what was actually verified. No blanket audio-verified status from partial clips.
5. **Protected runtime:** reconcile current Test/Production schemas and migration histories; use Test-only migration and synthetic-account acceptance tests first. Production changes, merge to main and Pages deployment require explicit approval and separate verified steps. Assessment scoring and public answer keys remain disabled.

## What this PR changes
- Adds three existing detailed Course 1 audits to the current-main branch.
- Adds this consolidated release-readiness report.
- No learner-facing lesson text, course title, course page, manifest, assessment, runtime function, database object, enrollment, progress row, main branch or deployment is changed.

## Status statement
Course 1's Sorani content inventory is published, and its 20 active reader links are present in the current main-branch course page. Course 1 is **not yet academically complete as a general Laki orthography course**, and protected runtime activation is not complete. Missing WAV listening or speaker approval does not block the existing Sorani text; it limits only the claims that depend on that evidence.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو

## Live runtime read-only recheck (2026-12-31)
A read-only SQL check was run against both linked Supabase projects after the content audits:

| Environment | Laki course rows | Laki lesson-content rows | Laki enrollment rows | Laki progress rows |
|---|---:|---:|---:|---:|
| Test (`zanztkurd-kurmanji-test`) | 0 | 0 | 0 | 0 |
| Production (`zanztkurd`) | 0 | 0 | 0 | 0 |

The query also confirmed the three existing public core functions (`can_read_lesson_content`, `complete_lesson`, `enroll_in_course`) are present in each environment. This is not evidence that either Laki course is registered or that the reader/completion gates recognize Laki keys. No rows, functions, policies, grants, migrations, or project settings were changed.

The current migration ledgers remain divergent (Test: 39 entries; Production: 66 entries), so a Test migration must not be copied/replayed into Production. Before applying any DDL, recover/reconcile authoritative schema-only snapshots and migration provenance for each environment. Data API exposed-schema settings remain unverified. No runtime activation is claimed.


## Security Advisor read-only check (2026-12-31)
Supabase Security checks were run in both linked environments after the runtime recheck. These are existing project-level findings; this audit did not change Auth settings, function privileges, function security modes, grants, or exposed-schema configuration.

| Finding | Test | Production |
|---|---:|---:|
| Leaked password protection disabled | 1 | 1 |
| SECURITY DEFINER functions executable by authenticated role | 7 | 11 |

The Test warning list includes several existing administrative functions and `public.enroll_in_course(text)`. The Production warning list additionally includes `public.can_read_lesson_content(text,text)` and `public.complete_lesson(text,text)`, both currently SECURITY DEFINER and callable by authenticated users. The exact intended access model and function-body authorization checks must be reviewed before any new Laki runtime branch is deployed. The linter finding alone does not prove an exploitable vulnerability, but it is a release-security review item and must not be dismissed without inspection.

The shared leaked-password-protection warning is an Auth hardening recommendation, separate from Laki runtime wiring. No account-security setting was changed.

### Required security gate before runtime migration
1. Review the complete bodies and ACLs of each flagged function, especially Production `can_read_lesson_content` and `complete_lesson`, and document the authorization checks and intended caller roles.
2. Preserve the existing Test/Production differences: Test completion uses a SECURITY INVOKER public wrapper delegating to a private SECURITY DEFINER helper; Production completion is a public SECURITY DEFINER implementation. Do not replace either with the other environment's function definition.
3. Keep Laki access behind the existing enrollment, account-verification, sequential lesson, owner-bypass and invalid-key checks. Do not grant new direct table writes or anonymous function execution as a shortcut.
4. Re-run Security checks and the synthetic learner acceptance matrix after any proposed Test-only change. Production remains untouched until a separate reviewed migration and explicit approval.

This check does not change the runtime status: both environments still have zero Laki course/content/enrollment/progress rows, and neither course is activated.


### Function ACL and caller-role verification (read-only)
A second SQL pass checked effective EXECUTE privileges for `anon`, `authenticated`, and `PUBLIC` on the core runtime functions and the shared lesson-prefix helper in both projects.

| Function | Test: anon / authenticated / PUBLIC | Production: anon / authenticated / PUBLIC |
|---|---|---|
| `public.can_read_lesson_content(text,text)` | no / yes / no | no / yes / no |
| `public.complete_lesson(text,text)` | no / yes / no | no / yes / no |
| `public.enroll_in_course(text)` | no / yes / no | no / yes / no |
| `public.is_site_owner()` | no / yes / no | no / yes / no |
| `public.has_completed_lesson_prefix(text[],text[],integer)` | no / yes / no | no / yes / no |
| `private.complete_lesson_impl(text,text)` | no / yes / no | not present |

The explicit ACLs therefore do not show anonymous or PUBLIC EXECUTE on these inspected functions; the Security Advisor warnings are specifically about authenticated-role EXECUTE on SECURITY DEFINER functions, not anonymous access. This reduces the immediate concern but does not replace reviewing the authorization logic and the role/ownership assumptions of the privileged functions. The shared helper is SECURITY INVOKER; the private Test completion implementation is SECURITY DEFINER. No ACL or function was changed.

The core functions' visible authorization flow checks `auth.uid()`, verified email/phone for non-owner completion/enrollment, active/completed enrollment for completion, valid lesson keys, and sequential completion before progress writes. The reader gate checks authenticated identity, owner bypass, enrollment and sequential prefix. These checks were observed in the current function bodies; they have not yet been exercised with synthetic accounts against Laki keys because the Laki courses are not registered. The body of `is_site_owner()` is intentionally not reproduced in this audit.


### RLS policy and profile-bootstrap comparison (read-only, 2026-12-31)
A further catalog-only pass compared row-level security policies and triggers on the core course tables in Test and Production. RLS is enabled on `courses`, `lesson_content`, `enrollments`, `lesson_progress`, `profiles`, and `site_owners` in both environments.

- Both environments allow public SELECT of course catalog rows. Lesson-content SELECT is limited to authenticated users and is gated by owner status or an active/completed enrollment plus `can_read_lesson_content(course_id, lesson_key)`. Enrollment and progress reads are scoped to the learner or site owner. Course, lesson-content, enrollment, progress, and owner-registry writes are owner-policy controlled.
- The `profiles` policies differ. Test currently has authenticated self-read and self-update policies, but the catalog query returned no profile INSERT policy and no profile trigger. Production has authenticated self/owner SELECT and INSERT, owner DELETE, and self/owner UPDATE policies; it has a `protect_student_number` BEFORE UPDATE trigger.
- No triggers were returned for the selected core tables in Test. Production returned only the profile student-number protection trigger among those tables.
- The SQL-visible `pgrst.db_schemas` setting returned NULL in both projects; this does not establish the actual Data API exposed-schema configuration. Confirm it through project settings/Management API before changing grants or relying on schema exposure assumptions.

The Test profile-policy difference is a specific signup/profile-bootstrap compatibility check: inspect the current client signup path and any Auth-side hooks before synthetic account creation. Do not add an INSERT policy or trigger merely to make a test pass; first determine whether profiles are created by a trusted server-side path and whether the Test environment is intentionally narrower. This is an environment parity question, not yet a confirmed learner-facing failure.

No DDL, DML, policy, trigger, grant, Auth setting, or project setting was changed. Synthetic account tests have not yet been run. Laki remains unregistered in both environments and runtime activation remains incomplete.


### Auth signup trigger verification and clarification (read-only, 2026-12-31)
The previous RLS/profile comparison queried triggers attached to the selected `public` tables only. A separate query of `auth.users` confirms that both environments do have an AFTER INSERT signup trigger:

| Environment | Trigger on `auth.users` | Function |
|---|---|---|
| Test | `on_auth_user_created_profile` | `create_profile_for_new_user()` |
| Production | `on_auth_user_created` | `handle_new_user()` |

This is an important environment difference: profile bootstrap is implemented by different Auth trigger/function names in Test and Production. Therefore, the absence of a Test `profiles` INSERT RLS policy does not by itself imply signup cannot create profiles; the Test Auth trigger may perform the insert through its function's execution context. Before synthetic signup tests, inspect both trigger function definitions and their SECURITY DEFINER/search_path/owner behavior, then test a disposable verified and unverified account in Test. Do not change either trigger or policy based on names alone.

Clarification: the earlier statement “no profile trigger” refers only to triggers attached directly to `public.profiles`; it does not mean that no Auth signup trigger exists. No signup was attempted and no Auth user/profile data was created or modified.


### Auth profile-trigger function body comparison (read-only, 2026-12-31)
Both Auth signup triggers call a `SECURITY DEFINER` trigger function owned by `postgres`, with an explicitly empty `search_path` and schema-qualified writes to `public.profiles`. The inspected bodies use `ON CONFLICT (id) DO NOTHING`.

- Test `create_profile_for_new_user()` inserts `id` and nullable `full_name`; it does not generate a `student_number`.
- Production `handle_new_user()` generates an `AK-<year>-<six UUID hex chars>` student number and inserts `id`, `full_name`, and `student_number`.

This confirms the Test/Production signup bootstrap is not behavior-identical. It may be intentional for a test environment, but the difference must be reflected in the synthetic acceptance criteria: Test signup should verify profile creation and required fields without assuming a production-format student number unless that field is part of the Laki learner flow. If the application requires a student number before enrollment or progress, the Test setup must be reconciled deliberately before release. Do not copy the Production trigger into Test without checking uniqueness, UI expectations, and the intended test-data contract.

No function, trigger, profile row, or Auth user was changed. Both trigger function bodies were inspected read-only; no synthetic signup was executed.


### Learner dashboard and signup-path source inspection (read-only, 2026-12-31)
The current-main `auth.html` and `student-dashboard.html` source were inspected alongside the two live Auth trigger bodies.

- Email signup calls `sb.auth.signUp()` and passes only `full_name` in `options.data`; phone signup calls `sb.auth.signInWithOtp()` with `shouldCreateUser: true` and the same `full_name` metadata. Neither client path supplies a student number.
- The dashboard reads `profiles.full_name,student_number` and displays the student number as read-only. It does not create a profile or generate the number in the browser.
- The dashboard's `COURSES` configuration currently contains exactly seven IDs: `orthography-kurdik`, `phonetics-phonology-kurdik`, `kurmanji-course-1`, `kurmanji-course-2`, `kurmanji-dengnasi-27`, `kelhuri-grammar-20`, and `kelhuri-orthography-12`. There are zero Laki references in `student-dashboard.html`; no Laki enrollment card, course count entry, requested-course highlight mapping, or learner progress-card mapping exists.
- Enrollment UI calls `public.enroll_in_course(p_course_id)` for configured cards and displays `COURSE_NOT_FOUND` if the database has no matching course. Therefore, registering Laki rows/functions alone would still not make the Laki courses appear in the learner dashboard; a separate, coordinated frontend configuration/card update is required, including correct element IDs, 9/40 lesson totals, reader links, lesson-key prefixes, and requested-course routing.
- The dashboard derives the course count from the configured `COURSES` map; it does not dynamically discover all database courses. This means an unconfigured Laki course remains invisible even if a database row is later added.

The frontend source inspection confirms the earlier Test/Production profile-bootstrap difference is not caused by the signup form: both signup methods send the same `full_name` metadata, while the Auth trigger owns profile creation. The Test trigger currently creates no student number; the Production trigger does. Because the dashboard treats the number as display-only, this does not yet prove that the Laki enrollment path requires a number. Confirm the enrollment and downstream app requirements before deciding whether Test parity needs changing.

No frontend file, dashboard configuration, Auth code, database object, or user data was changed. This is a source audit only. The Laki runtime and learner dashboard remain unactivated.
