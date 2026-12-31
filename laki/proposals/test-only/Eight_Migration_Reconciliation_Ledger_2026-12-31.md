# Eight-Migration Reconciliation Ledger — 2026-12-31

Scope: local SQL files on `main`, migration-history records in Test and Production, current live effect observations. Read-only inspection only.

**Important:** Git blob SHA below identifies the current repository file object. It is not a SQL-body checksum stored in Supabase history. The remote migration records expose version and name, not the original SQL text. Therefore this ledger deliberately distinguishes "history name/version present" from "remote SQL body proven identical".

## Ledger

| Local migration file | Git blob SHA | Characters | Test history version | Production history version | Current observable effect / review note |
|---|---|---:|---:|---:|---|
| `20261024122051_add_kurmanji_courses_and_protected_lessons.sql` | `06320c50a858e41d8ce21e7b4fdee3f6ae418cd9` | 136,818 | `20261020052024` | `20261024122051` | Large catalogue/content seed plus protected progression functions; Test/Production history versions differ. Current selected lesson content parity is separately evidenced below. |
| `20261123190000_correct_course2_lesson05_ezafe_clarity.sql` | `71af7b9093d05e7e44bbef3d7ca408778e457bd4` | 6,097 | `20261123085446` | `20261123085602` | Guarded content correction for Course 2 Lesson 5; current Test/Production row hashes match. |
| `20261123200000_enrich_course2_lesson07_pronouns_ergativity.sql` | `9a07b82b18cd1081f8fdc109fa5dff41d6591b36` | 6,184 | `20261123085655` | `20261123085718` | Content enrichment for Course 2 Lesson 7; current Test/Production row hashes match. |
| `20261123210000_fix_course2_lessons09_11_sorani_spelling.sql` | `05427095aeba5189fc09e331682f29837cfd6349` | 1,092 | `20261123085841` | `20261123085909` | Guarded exact spelling replacements in Course 2 Lessons 9 and 11; current row hashes match. |
| `20261123220000_sync_kurmanji_course1_content.sql` | `e6229909e736b3e124b855cb28254393d578f55c` | 40,518 | `20261123090559` | `20261123090640` | Guarded content sync for eight Course 1 lessons; current selected Course 1 rows 01–26 match across environments. |
| `20261123230000_enforce_lesson_completion_prefix.sql` | `f78c5da5523a3fe90f8ab69fa1b46e303d73f347` | 8,892 | `20261123091232` | `20261123091305` | Defines prefix sequencing helper and replaces reader/completion function logic. Production file explicitly replaces public SECURITY DEFINER functions; Test architecture now uses an INVOKER wrapper and private DEFINER implementation. Do not transplant this SQL between environments. |
| `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql` | `00aa1e10251086461c3dde6e43a2427473d1dea3` | 955 | `20261123092121` | `20261123092131` | Guarded single-row Course 2 Lesson 3 table-heading correction; current row hashes match. |
| `20261123234000_standardize_course1_sorani_spelling.sql` | `5ef77d9d52c4e83495abadbcd51a28be6c4b8335` | 3,060 | `20261123092605` | `20261123092625` | Guarded spelling normalization for Course 1 lessons; current selected Course 1 rows match. |

## What is proven

1. The eight normalized migration names are present in both remote migration histories with the exact versions in the table.
2. Current Test and Production content hashes and character lengths match for 31 selected rows: Course 1 lessons 01–26 and Course 2 lessons 03, 05, 07, 09, 11.
3. `public.has_completed_lesson_prefix` currently has the same definition MD5 in both environments: `2fa1c9de3bfe5fc8cd623f67928a3aa4`.
4. Runtime security architecture is not the same:
   - Test: `public.can_read_lesson_content` INVOKER; `public.complete_lesson` INVOKER; `private.complete_lesson_impl` DEFINER.
   - Production: `public.can_read_lesson_content` DEFINER; `public.complete_lesson` DEFINER; no matching `private.complete_lesson_impl` found.
5. The repository has 37 SQL migration files and exactly one duplicate version prefix: `20261123230000`, used by both sequencing and Course 2 Lesson 3 content correction.

## What is not proven

- Supabase migration history does not supply the original applied SQL body or a body checksum. The local Git blob SHA cannot be compared to a remote SQL-body checksum because no such checksum was returned.
- Current content equality does not prove every historical operation was identical or that every side effect is equal.
- No complete all-course content diff was performed in this pass.
- No migration repair or schema change has been made.

## Duplicate-version resolution decision

**Do not rename either historical file or rewrite remote history yet.** The two migrations were recorded under distinct versions in both environments, but those versions differ between Test and Production. Blindly renaming one file to a Test version would privilege one environment and misrepresent the other. Blindly assigning a new timestamp would make the local migration ledger diverge from both remote histories.

Safe next sequence:
1. Preserve both current SQL files unchanged as historical source artifacts.
2. Obtain the original deployment records / SQL bodies from the operator or deployment artifact that created the remote entries, if available.
3. Build an explicit canonical cross-environment mapping, including the eight rows above and every other migration.
4. Choose a forward-only local migration ledger policy that does not rewrite already-applied history.
5. Only then create a uniquely timestamped new Test migration using the Supabase CLI workflow and run acceptance tests in Test.
6. Keep Production migration separate and require explicit approval before applying it.

No SQL was executed against either project in this reconciliation step; no content, learner, Auth, migration-history, or schema rows were modified.
