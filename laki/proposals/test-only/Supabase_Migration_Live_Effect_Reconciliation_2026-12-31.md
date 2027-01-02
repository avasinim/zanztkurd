# Migration Reconciliation — Live Effect Evidence — 2026-12-31

Status: **read-only evidence collected; no migration history or database state changed**.

This report supplements the timestamp audit and name-level reconciliation. It adds the exact remote history versions for the eight candidate migrations, current content fingerprints, and current runtime-function fingerprints.

## 1. Eight same-name migrations are present in both remote histories

The eight repository migration files below each have a normalized-name match in both Test and Production. Their recorded remote versions differ between environments for seven of the eight rows; this is why exact timestamp matching alone was misleading.

| Local file stem | Test recorded version | Production recorded version |
|---|---:|---:|
| add_kurmanji_courses_and_protected_lessons | 20261020052024 | 20261024122051 |
| correct_course2_lesson05_ezafe_clarity | 20261123085446 | 20261123085602 |
| enrich_course2_lesson07_pronouns_ergativity | 20261123085655 | 20261123085718 |
| fix_course2_lessons09_11_sorani_spelling | 20261123085841 | 20261123085909 |
| sync_kurmanji_course1_content | 20261123090559 | 20261123090640 |
| enforce_lesson_completion_prefix | 20261123091232 | 20261123091305 |
| fix_course2_lesson03_ezafe_table_headings | 20261123092121 | 20261123092131 |
| standardize_course1_sorani_spelling | 20261123092605 | 20261123092625 |

This confirms that these named migration records exist in both environments. It does **not** prove the SQL bodies that were executed remotely are identical to the current local files. Supabase migration history records the applied version/name, not a cryptographic checksum of the SQL body.

## 2. Live lesson-content fingerprints

Read-only query compared current `md5(content_html)` and character lengths in Test and Production for:
- Course 1 lessons 01–26 (26 rows).
- Course 2 lessons 03, 05, 07, 09 and 11 (5 rows).

Result: **31 of 31 matching lesson keys have identical MD5 and character length in Test and Production.** There were no missing rows in either query result for this selected set.

This is evidence of current content parity for those 31 rows. It does not establish parity for every lesson or prove which historical SQL statement produced the content.

## 3. Live runtime-function fingerprints

Read-only catalog query returned:

| Function | Test security mode | Test definition MD5 | Production security mode | Production definition MD5 |
|---|---|---|---|---|
| `public.can_read_lesson_content` | INVOKER | `c5ff26b1e295068df93ac5cd0991365c` | DEFINER | `b10a01ad20fa985b77857e367a1d35f6` |
| `public.complete_lesson` | INVOKER | `4ef62c18ac0ec852838795e73397fb53` | DEFINER | `82d799d8e3c34a013e266f59021748dc` |
| `private.complete_lesson_impl` | DEFINER | `9825956ffc6c17e54bae417628ea3a30` | Not present under this signature | — |
| `public.has_completed_lesson_prefix` | INVOKER | `2fa1c9de3bfe5fc8cd623f67928a3aa4` | INVOKER | `2fa1c9de3bfe5fc8cd623f67928a3aa4` |

This is the decisive reason not to copy the Test migration into Production or vice versa. The reader and completion functions have different implementations and SECURITY modes. The helper implementation exists only in Test. A separate Production-specific Laki delta is required.

The Test Laki proposal remains designed for the Test architecture: extend `private.complete_lesson_impl`, preserve the public INVOKER wrapper, and extend the INVOKER reader. It must not be used as Production SQL.

## 4. Remaining provenance blocker

The local repository has two files with the same version prefix `20261123230000`:
- `20261123230000_enforce_lesson_completion_prefix.sql`
- `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`

Both have distinct remote history entries in both environments, with separate recorded versions shown above. The local duplicate must be reconciled in the repository's forward migration ledger without changing or repairing either remote history row.

## 5. Safe conclusion

- The eight candidate migration names are represented in both remote histories.
- The selected 31 content rows are currently byte-identical by MD5 and length across Test and Production.
- The runtime function architecture is materially different between Test and Production.
- Migration SQL body identity is still not proven solely by remote history names.
- No migration was applied, no history row was repaired, no content or learner data was changed, and no Production function was modified.

## 6. Next gate

Complete a per-migration body/effect ledger for all local files, preserve the environment-specific history versions, resolve the local duplicate version in a controlled forward-only repository change, then review and test a uniquely versioned Test-only migration. Production remains a separate later change requiring explicit approval.
