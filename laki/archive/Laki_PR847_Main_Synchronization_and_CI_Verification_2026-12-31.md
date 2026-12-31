# PR #847 Main Synchronization and CI Verification
Date: 2026-12-31

## Branch synchronization
- Repository: `avasinim/zanztkurd`
- PR: #847 — Add Laki Course 1–2 learner pathways and repair Course 2 lesson closings
- Branch: `docs/laki-course1-2-pathways-current-main-2026-12-31`
- Current upstream `main` commit at synchronization: `aaf2507a76b1cd10441e1d7ff32cc43f0a921104` — “Keep Persian course language and align text by script (#862)”.
- Merge commit retaining Laki branch changes and current main tree: `5057daa5423e762e712ad3d98b6a19b62f38c841`.
- Compare result at verification: branch ahead 62, behind 0; merge base equals current main.
- GitHub PR metadata: open, Draft, `mergeable: true`.

## Main changes explicitly retained
The branch tree was overlaid with the latest main blobs for:
- `.github/workflows/live-dashboard-smoke.yml`;
- `courses/kurdish-orthography/index.html`;
- standalone lesson pages `lesson-01.html` through `lesson-12.html`;
- `courses/kurdish-orthography/sorani-orthography.css`.

The main course's Persian interface language and script-aware RTL/LTR presentation were preserved. The overview links to 12 standalone lesson pages. The separate Sorani orthography course remains separate from the Laki courses.

## Migration filename integrity
A fresh recursive tree check on the synchronized branch found:
- 37 SQL migration files;
- 37 unique 14-digit versions;
- repaired filename `20261123230100_fix_course2_lesson03_ezafe_table_headings.sql` present;
- duplicate filename `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql` absent.

This is repository filename integrity only; it does not establish live SQL body equivalence or authorize replay.

## Latest-head GitHub Actions
All seven PR workflows for merge commit `5057daa5423e762e712ad3d98b6a19b62f38c841` completed successfully:
- Validate Laki content manifest — run `52968771325`
- Validate lesson navigation — run `52968771328`
- Stage curated GitHub Pages without Laki assessment keys — run `52968771312`
- Validate Avasin Laki pathway integration — run `52968771397`
- Validate Laki test-only runtime preview — run `52968771326`
- Validate Supabase bootstrap schema — run `52968771385`
- Laki Course 1 and 2 pathway regression — run `52968771320`

The bootstrap workflow used isolated containers and fixture tests. It is not evidence that the live Supabase Test or Production projects were modified.

## Not performed
- PR #847 has not been merged to `main`.
- GitHub Pages has not been deployed from this PR branch.
- No Supabase migration, DDL, SQL write, course registration, lesson-content import, enrollment, progress update, grant/revoke, or project-setting change was performed.
- Laki courses are not claimed to be active in the live reader/runtime.

## Next gated work
1. Keep PR #847 Draft until review of its current complete diff and any final editorial checks.
2. Obtain authoritative schema-only snapshots and exact applied migration SQL artifacts separately for Test and Production.
3. Design and execute Test-only Laki integration in a safe isolated test context, with synthetic accounts and the 49-case authorization/progression acceptance plan.
4. Prepare a separate Production migration only after Test acceptance and explicit approval.
5. Obtain explicit approval before merge to `main`, Pages deployment, or Production data changes.
