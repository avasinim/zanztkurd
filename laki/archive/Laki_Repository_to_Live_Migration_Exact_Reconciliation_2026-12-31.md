# Laki Migration Provenance — Repository-to-Live Ledger Exact Reconciliation
Date: 2026-12-31

## Scope
Fresh read-only inputs:
- Repository directory `supabase/migrations/` on branch `docs/laki-course1-2-pathways-current-main-2026-12-31`.
- Test live migration ledger: project `juwsjljbdwyncicybwoq`.
- Production live migration ledger: project `hjpmorabqdhuchpnowiw`.

The repository directory contains 37 SQL migration files. The live ledgers contain 39 Test and 66 Production entries. This audit compares each local filename's 14-digit version and migration name against each live ledger's version/name pair. It does not compare SQL bodies and does not establish that a migration's effects are present or absent in the live schema.

No SQL writes, DDL, migrations, grants/revokes, settings, course rows, content imports, enrollments, progress, or deployments were performed.

## Exact reconciliation

| Match category | Test | Production |
|---|---:|---:|
| Exact version + exact name | 0 | 9 |
| Same name, different version (exclusive category) | 8 | 13 |
| Same version, different name only | 0 | 0 |
| Neither version nor name matches | 29 | 15 |

The categories above are mutually exclusive when assigned by priority: exact pair, then same-name/different-version, then same-version/different-name only, then no match. The Production same-version/different-name collision below overlaps with the same-name/different-version category for one local file; it is separately flagged and is not a valid exact match.

### Production exact version/name matches (9)
- `20261007152000_admin_dashboard.sql`
- `20261007160000_change_owner_email.sql`
- `20261010073609_restrict_anon_lesson_access_rpc.sql`
- `20261010073644_index_lesson_content_course_id.sql`
- `20261011104927_align_course_2_to_source_lessons_25_27.sql`
- `20261013085913_admin_progress_reporting_consistency.sql`
- `20261024122051_add_kurmanji_courses_and_protected_lessons.sql`
- `20261226124934_enable_kelhuri_grammar_progress.sql`
- `20261230140400_activate_kelhuri_orthography_12_progress.sql`

No exact version/name pair exists between the current repository directory and the Test ledger.

### Test same-name/different-version (8)
| Repository file | Test ledger version |
|---|---|
| `20261123190000_correct_course2_lesson05_ezafe_clarity.sql` | `20261123085446` |
| `20261123200000_enrich_course2_lesson07_pronouns_ergativity.sql` | `20261123085655` |
| `20261123210000_fix_course2_lessons09_11_sorani_spelling.sql` | `20261123085841` |
| `20261123220000_sync_kurmanji_course1_content.sql` | `20261123090559` |
| `20261123230000_enforce_lesson_completion_prefix.sql` | `20261123091232` |
| `20261123230100_fix_course2_lesson03_ezafe_table_headings.sql` | `20261123092121` |
| `20261123234000_standardize_course1_sorani_spelling.sql` | `20261123092605` |
| `20261124130000_activate_kurmanji_dengnasi_course.sql` | `20261124093604` |

### Production same-name/different-version (13)
| Repository file | Production ledger version |
|---|---|
| `20261010070000_allow_site_owner_to_bypass_lesson_prerequisite.sql` | `20261010052621` |
| `20261010074200_count_phone_verified_accounts_in_admin.sql` | `20261010074016` |
| `20261010080000_remove_duplicate_lesson_navigation_from_content.sql` | `20261010053512` |
| `20261010090000_align_lesson_content_owner_rls.sql` | `20261010053830` |
| `20261010091000_enforce_sequential_lesson_content_access.sql` | `20261010053905` |
| `20261123190000_correct_course2_lesson05_ezafe_clarity.sql` | `20261123085602` |
| `20261123200000_enrich_course2_lesson07_pronouns_ergativity.sql` | `20261123085718` |
| `20261123210000_fix_course2_lessons09_11_sorani_spelling.sql` | `20261123085909` |
| `20261123220000_sync_kurmanji_course1_content.sql` | `20261123090640` |
| `20261123230000_enforce_lesson_completion_prefix.sql` | `20261123091305` |
| `20261123230100_fix_course2_lesson03_ezafe_table_headings.sql` | `20261123092131` |
| `20261123233000_fix_course2_lesson01_spelling.sql` | `20261123091515` |
| `20261123234000_standardize_course1_sorani_spelling.sql` | `20261123092625` |

### Production same-version/different-name collision (1)
- Repository file: `20261010090000_align_lesson_content_owner_rls.sql`
- Production ledger at the same version: `20261010090000_secure_public_academic_feedback_and_totals`

This is a material provenance collision: the local filename and live Production ledger entry assign different migration names to the same version. Do not infer which SQL body ran from the version alone.

## Relationship to the separate live-ledger crosswalk
The prior live-ledger crosswalk found 17 migration names shared by Test and Production and confirmed that all 17 have different live versions. That finding remains correct.

This repository reconciliation answers a different question: whether a local file matches a live ledger by exact version/name. The repository has nine exact Production matches and zero exact Test matches. There is no contradiction: some repository migration names are not shared ledger names, and some live shared names have no corresponding local filename under that name.

## Operational consequence
1. Do not replay the repository migration directory into Test or Production.
2. Do not treat a same-name match as proof that local SQL body equals the applied SQL body.
3. Do not treat a version-only match as proof of identity; the Production collision above demonstrates why.
4. Recover exact applied SQL artifacts and authoritative schema-only snapshots independently for each environment.
5. Only after that recovery, prepare separate additive Laki migration candidates that preserve each environment's CHECK constraints, grants, RLS policies, function ownership, SECURITY INVOKER/DEFINER architecture, and empty search_path.
6. Keep the 49-lesson runtime acceptance matrix unexecuted until a safe isolated Test setup and synthetic test accounts are available.

## PR branch snapshot
At this audit, PR #847 was open, Draft, and reported mergeable. Its head was `f1b08f57a161afdcb21fe86d4e91a41edb28991a`. The branch was 46 commits ahead and 2 behind `main`. No new workflow runs were returned for this archive commit. No merge or deployment occurred.
