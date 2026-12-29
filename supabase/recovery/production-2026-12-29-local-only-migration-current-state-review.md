# Local-only migration current-state review — 2026-12-29

## Scope and method

This is a read-only follow-up to the production migration drift inventory. It inspects five local migration files whose version/name did not appear as a direct production-history record in the reviewed inventory, then checks only the corresponding current production function or lesson-content state.

The review does **not** establish that any local migration was executed, nor that the current state came from that exact file. Later edits can produce the same visible result. MD5 guards are treated as safety boundaries, not bypassed.

## Findings

### 1. `20261010060000_repair_site_owner_email_fallback.sql`

- The current production `is_site_owner()` function still contains an email-based fallback in addition to the `site_owners` registry check.
- The function is `SECURITY DEFINER` with an empty `search_path`; its literal fallback value is intentionally omitted from this report.
- This is consistent with the functional effect described by the local file, but does not prove that this specific local migration was applied.
- The fallback is a governance dependency. Do not remove it or change the owner predicate without verifying the intended owner registry row and planning a reviewed, tested transition.

### 2. `20261010110000_standardize_sabir_source_cards.sql`

- The current production content query found 11 target lesson rows; all 11 still contain a `lesson-source-title` element.
- This confirms that source-card markup remains in those rows today. It does not prove the full historical migration body was applied, and the current content may have been subsequently edited.
- The student-facing source-reference boundary must be reviewed separately before any content cleanup. No lesson content was changed in this audit.

### 3. `20261123235900_correct_course1_lesson19_question_glosses.sql`

- Both target Sorani glosses are present in the current Course 1 Lesson 19 content.
- The current content MD5 differs from the migration's guarded pre-change MD5.
- The migration is therefore not safe to replay as-is; its guard would not match the current row. The visible corrections are present, but that alone does not establish historical execution of this file.

### 4. `20261124001000_correct_course1_lesson14_spi_gloss.sql`

- The corrected `سپی` gloss is present in the current Course 1 Lesson 14 content.
- The current content MD5 differs from the migration's guarded pre-change MD5.
- Do not replay the file or bypass its guard. The correction is already visible in current content; exact historical provenance remains unproven.

### 5. `20261124003000_standardize_course2_sorani_spelling.sql`

- The eight targeted Course 2 rows were checked.
- The current content contains `نییە` and `نموون` in all eight rows; `هەموو` appears in four of the eight rows.
- All inspected row hashes differ from the migration's listed pre-change hashes. This is a later/current content state, not evidence that the guarded migration can be replayed.
- Do not bypass the row-hash checks or replay this migration. Any remaining spelling cleanup requires a fresh content-specific review rather than re-running the historical update.

## Consolidated disposition

| Local file | Current-state evidence | Safe disposition |
|---|---|---|
| `20261010060000_repair_site_owner_email_fallback.sql` | Owner predicate retains registry plus fallback | Preserve; no authorization change |
| `20261010110000_standardize_sabir_source_cards.sql` | Source-card title markup remains in 11/11 target rows | Review learner-facing policy separately; no DB edit |
| `20261123235900_correct_course1_lesson19_question_glosses.sql` | Both corrected glosses present; hash changed | Do not replay |
| `20261124001000_correct_course1_lesson14_spi_gloss.sql` | Corrected gloss present; hash changed | Do not replay |
| `20261124003000_standardize_course2_sorani_spelling.sql` | Two target spellings present in 8/8; third in 4/8; hashes changed | Do not replay; review any residuals individually |

## Limits and safety

- These are point-in-time read-only observations.
- A matching current value does not prove the historical migration file was applied.
- A changed content hash can reflect legitimate later edits; it is not permission to replace or overwrite the row.
- No SQL writes, migration replay, migration repair, schema/policy/grant/function changes, student-data changes, project-setting changes, or secret reads were performed.
- No migration version remapping is proposed. The duplicate local version prefix and the previously documented lesson-enrollment guard divergence remain unresolved.
