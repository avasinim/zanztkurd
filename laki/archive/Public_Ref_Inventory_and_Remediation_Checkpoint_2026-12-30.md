# Avasin Laki — Public Ref Inventory and Remediation Checkpoint

**Date:** 2026-12-30  
**Repository:** https://github.com/avasinim/zanztkurd  
**Base branch:** `main`  
**Base commit:** `25a4507de2a76855b5e7d618d8b3a1434a5800dd`  
**Status:** read-only investigation record; no public-source remediation or deployment performed.

## Purpose

Preserve a durable checkpoint of the latest Laki assessment-answer exposure investigation, Git ref inventory, curated Pages staging verification, and the blockers that must be resolved before public deployment or learner-runtime activation.

This report is an audit note, not a declaration that all Git refs have been scanned for answer-bearing content.

## Latest public Git ref inventory

Read-only GitHub REST inspection of `GET /repos/avasinim/zanztkurd/git/refs/heads` returned:

- 2,528 branch refs.
- 1,632 distinct commit SHAs referenced by those branch refs.
- 583 branch names matching Laki/course/assessment/answer-related terms.
- Matching branch-name categories included: 143 backup, 141 docs, 139 fix, 64 feat, 35 audit, 31 review, 9 archive, and a small number in other categories.

Interpretation and limitations:

- Matching a branch name is only a triage signal. It does not prove that the branch tree contains answer-bearing material.
- The branch ref count is not the same as a count of unique trees or unique commits; 1,632 distinct commit SHAs were observed.
- No complete per-ref tree/content scan has yet established which refs expose answer-bearing files.
- This inventory did not establish a complete authoritative tag or fork inventory. Forks, mirrors, clones, caches, downloaded copies, and external archives remain outside its scope.
- A remediation plan must inventory all relevant refs and open PR source branches, deduplicate commit/tree scans, and preserve a restricted backup before any history rewrite is considered.

## Assessment material exposure

Targeted file-by-file audit previously identified 66 files under `laki/learner-drafts/` that contain answer-bearing material. The repository is public; the original Markdown and Git history remain publicly accessible.

The curated Pages staging artifact excludes all 49 Laki assessment JSON files and contains 66 sanitized learner-facing Markdown copies. That does not remediate the original public source or Git history.

## Latest curated Pages staging verification

- PR: https://github.com/avasinim/zanztkurd/pull/704
- Latest staging run audited: `52693210130`
- Stage job: `163074767434`, succeeded.
- Prepare and deploy jobs: skipped.
- 66 sanitized learner Markdown copies generated.
- 49 source assessment JSON files identified; 0 included in the staged artifact.
- 66 original learner-draft files still counted as answer-marker-bearing in the public repository.
- `public_draft_answer_key_gate=blocked`.
- `deployment=not_performed_staging_only`.

Downloaded artifact:

- Name: `curated-pages-candidate-52693210130`
- Artifact ID: `18216059193`
- Size: 1,046,866 bytes
- SHA-256: `15a595e31a24446a77618ebcf108ee9d87589e43ae4070c97324913fea830242`
- Created: `2026-12-30T06:16:21Z`
- Expires: `2027-01-06T06:16:20Z`
- Inspected archive: 294 entries, 66 non-empty learner-facing Markdown copies, 0 configured answer-key marker hits in those copies, and 0 Laki assessment JSON files.

This proves only the contents of this staging artifact at audit time. It does not prove that the live Pages site has deployed it or that source/history exposure has been removed.

## Laki course inventory and runtime boundary

The current course-content manifest on main records:

- Course 1: 9 numbered lesson drafts.
- Course 2: 40 numbered lesson drafts.
- Total: 49 numbered lesson drafts.
- All entries are public Sorani drafts; runtime course IDs and lesson keys remain null.
- Manifest status: `content_inventory_only_not_runtime_activation`.

The runtime integration candidate remains proposal-only:

- Candidate namespaces: `laki-course-1` and `laki-course-2`.
- Status: `proposal_only_not_active`.
- No Laki course registration or 49 lesson mappings have been written to Supabase.
- No learner enrollment/progression activation is established by the static reader or Pages staging artifact.

## Required safe sequence

1. Produce a complete ref manifest for branches, tags, open PR source refs, and other relevant refs; record exact commit SHAs and scan scope.
2. Scan all distinct reachable commits/trees for the 66 known answer-bearing learner drafts and other answer-bearing assets, recording file paths, blob SHAs, and affected refs.
3. Identify forks and external copies where possible; explicitly document what cannot be inspected.
4. Preserve a restricted full backup and verify its integrity before rewriting history.
5. Prepare a deterministic history rewrite plan, including branch/tag mapping, protected refs, PR consequences, force-push coordination, and recovery instructions.
6. Obtain explicit owner approval before changing repository visibility, rewriting Git history, force-pushing, deleting refs/files, or otherwise disrupting collaborators.
7. Independently verify that public source URLs and public Git history no longer expose answer material.
8. Only after verification, review the curated Pages workflow and its source-history remediation gate; never bypass the fail-closed answer-key gate.
9. Separately complete safe Supabase migration reconciliation, then implement the two Laki course IDs and 49 lesson mappings with reviewed migrations and end-to-end learner tests.
10. Keep scored assessments disabled until answer keys are private/server-side and authentication, grading, authorization, and rate-limit tests pass.

## Explicit non-actions

During this checkpoint:

- No branch, tag, ref, file, repository visibility, or Git history was changed.
- No Pages settings were changed and no Pages deployment was performed.
- No Supabase migration repair, push, reset, replay, SQL write, schema/policy/function change, or learner-data change was performed.
- No claim is made that the Laki courses are active in the protected learner runtime.

## Related audit records

- PR #704 staging artifact and current-head audit: https://github.com/avasinim/zanztkurd/pull/704
- PR #707 live smoke test hardening: https://github.com/avasinim/zanztkurd/pull/707
- Issue #565 migration/security reconciliation: https://github.com/avasinim/zanztkurd/issues/565
- Public ref inventory comment: https://github.com/avasinim/zanztkurd/pull/704#issuecomment-8212225854
- Current staging artifact audit comment: https://github.com/avasinim/zanztkurd/pull/704#issuecomment-8212186895

## Integrity and change control

This file is a checkpoint based on read-only GitHub API observations and the previously recorded artifact inspection. Re-run the inventory and artifact checks before relying on them for a later deployment decision. Do not treat this report as approval to rewrite history or activate production learner access.


## Incremental tree scan of matching branch tips (2026-12-30)

A fresh read-only ref listing returned 2,529 total branch refs, 584 name-matching Laki/course/assessment/answer refs, and 508 distinct tip commit SHAs among those matching refs.

Recursive Git tree inspection was completed for the first 40 of those 508 distinct matching tip commits:

- 40/40 tree requests succeeded.
- 0 trees were marked truncated.
- 40/40 contained exactly 115 matching paths under `laki/learner-drafts/` and `laki/assessments/`.
- Each inspected tree contained 66 learner-draft Markdown paths and 49 assessment JSON paths.

Interpretation:
- This confirms that these first 40 sampled branch-tip trees all carry the same 66+49 path inventory.
- It does not yet prove that the file contents are identical, that all 508 matching tip trees have the same inventory, or that all 66 Markdown files contain answer material at every historical point.
- It is a tip-tree scan only, not a complete scan of every ancestor commit, tag, fork, or external mirror.
- Continue scanning the remaining 468 distinct matching tip commits in bounded batches; after that, inspect file blob SHAs/content signatures to determine whether there are distinct historical variants.

No refs, branches, tags, files, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed during this scan.


## Continued matching-tip tree scan: positions 41–80 of 508 (2026-12-30)

A further 40 distinct matching branch-tip commits were inspected in five bounded batches. All 40 recursive tree requests succeeded and none were truncated.

Results:
- Positions 41–45: 5 trees each contained 66 learner-draft paths and 49 assessment JSON paths.
- Positions 46–48: 3 older backup tips contained 0 paths under either target directory.
- Positions 49–56: 8 older backup tips contained 0 paths under either target directory.
- Positions 57–64: 8 older backup tips contained 0 paths under either target directory.
- Positions 65–72: 8 older backup tips contained 0 paths under either target directory.
- Positions 73–80: 8 older backup/review tips contained 0 paths under either target directory.

Cumulative matching-tip scan:
- 80 of 508 distinct matching tip commits inspected.
- 45 trees contain the current 115-path inventory (66 learner drafts + 49 assessment JSON files).
- 35 trees contain neither target directory.
- 0 request errors; 0 truncated trees.

Interpretation:
- The matching refs do not all point to the same content era: some older tips predate the current Laki draft/assessment directories.
- This is path-presence evidence only. It does not establish file-content identity, answer-bearing status in each historical file version, or absence of equivalent answer material under differently named paths.
- The remaining 428 matching tip commits still need scanning. Ancestor commits, tags, forks, and external mirrors are not covered by this sample.

No repository refs, branches, tags, files outside this archive, settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued matching-tip tree scan: positions 81–120 of 508 (2026-12-30)

A further 40 distinct matching branch-tip commits were inspected in five batches. All 40 recursive tree requests succeeded and none were truncated.

Results:
- Positions 81–88: 8 trees contained 0 paths under `laki/learner-drafts/` or `laki/assessments/`.
- Positions 89–96: 8 trees contained 0 such paths.
- Positions 97–104: 8 trees contained 0 such paths.
- Positions 105–112: 8 trees contained 0 such paths.
- Positions 113–120: 8 trees contained 0 such paths.

Cumulative matching-tip scan:
- 120 of 508 distinct matching tip commits inspected.
- 45 trees contain the current 115-path inventory (66 learner drafts + 49 assessment JSON files).
- 75 trees contain neither target directory.
- 0 request errors; 0 truncated trees.

Interpretation:
- This sample indicates many older matching backup/review refs predate the current Laki draft and assessment directories.
- Absence of these two exact directories does not prove absence of answer-bearing content elsewhere under other names or formats.
- The remaining 388 matching tip commits still need scanning. Ancestor commits, tags, forks, and external mirrors are not covered by this sample.
- No file contents were compared in this batch.

No repository refs, branches, tags, files outside this archive, settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Integrity revalidation and next-scan gate

A fresh read of the archive file and pull-request metadata was performed before extending this checkpoint.

- The archive file exists on `audit/laki-public-ref-inventory-archive-2026-12-30`; current blob SHA at revalidation: `b0db1021ef3c123da340379bf971263a2d40d9e7`.
- PR #704 remains open and in Draft state; it is not merged. Its curated Pages workflow remains a proposed, opt-in path, not proof of a live deployment.
- PR #707 remains open and in Draft state; it is not merged. Its live-smoke guard is not evidence that the public assessment URLs currently return 404.
- The prior recorded matching-tip tree-scan totals (120/508) are retained as checkpoint observations, but this file does not yet include a complete ref-to-SHA manifest or per-tree response evidence. Treat those aggregate counts as provisional until a reproducible manifest and content/blob comparison are archived.
- No new claim is made here that the remaining 388 tips were scanned. The next safe step is to preserve a complete ref-to-tip manifest, deduplicate tip SHAs, then inspect recursive trees in bounded batches and compare blob SHAs for the 66 learner-draft and 49 assessment paths.

Safety boundary remains unchanged: no force-push, ref deletion, history rewrite, repository visibility change, Pages setting change, Supabase write, or learner-data change is authorized by the user's request to continue and archive work.


## Fresh ref snapshot and bounded tree checks (2026-12-30)

A fresh read-only request to the GitHub heads-ref endpoint returned 2,529 branch refs. Filtering branch names with the terms `laki`, `course`, `assessment`, or `answer` returned 647 matching refs and 564 distinct tip commit SHAs in this snapshot. This differs from the earlier 584/508 snapshot; the earlier counts must not be mixed with this fresh inventory.

For this fresh snapshot, positions 121–130 in the connector-returned matching-ref order were checked by resolving each commit tree and fetching its recursive tree:

- 10/10 commit and tree requests succeeded.
- 0/10 recursive trees were truncated.
- All 10 sampled trees contained 0 files under the exact paths `laki/learner-drafts/` and `laki/assessments/`.

These are ten sampled branch-tip trees only. They do not establish that the remaining tips or ancestor commits are clean, and absence of those exact paths does not prove absence of answer-bearing material elsewhere. No file contents, refs, branches, tags, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.

Next step: save a reproducible full ref-to-SHA manifest for this fresh 2,529-ref response, then scan the 564 distinct matching tips in bounded batches and compare all relevant blob SHAs/content signatures. Do not treat the previous 120/508 checkpoint as the same snapshot.


## Continued fresh-snapshot tree scan: positions 131–135 (2026-12-30)

Using the same fresh branch-ref response recorded above (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 131–135: all five commit/tree lookups succeeded.
- 0/5 recursive trees were truncated.
- 0/5 contained files under the exact `laki/learner-drafts/` or `laki/assessments/` directories.

Cumulative observations for this fresh snapshot: positions 121–135 checked (15 trees total); all 15 contain neither exact target directory. This is still a small bounded sample, not a scan of all 564 tips, ancestor commits, tags, forks, or alternate paths. No blob contents were compared in this batch.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 136–140 (2026-12-30)

Using the same fresh branch-ref response recorded above (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 136–140: all five commit/tree lookups succeeded.
- 0/5 recursive trees were truncated.
- 0/5 contained files under the exact `laki/learner-drafts/` or `laki/assessments/` directories.

Cumulative observations for this fresh snapshot: positions 121–140 checked (20 trees total); all 20 contain neither exact target directory. This is a bounded sample only; it does not establish that the remaining tips, ancestor commits, tags, forks, or alternate paths are clean. No blob contents were compared in this batch.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 141–145 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 141–145: all five commit/tree lookups succeeded.
- 0/5 recursive trees were truncated.
- 0/5 contained files under the exact `laki/learner-drafts/` or `laki/assessments/` directories.

Cumulative observations for this fresh snapshot: positions 121–145 checked (25 trees total); all 25 contain neither exact target directory. This is a bounded sample only. It does not establish that the remaining tips, ancestor commits, tags, forks, or alternate paths are clean. No blob contents were compared in this batch.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 146–150 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 146–150: all five commit/tree lookups succeeded.
- 0/5 recursive trees were truncated.
- 0/5 contained files under the exact `laki/learner-drafts/` or `laki/assessments/` directories.

Cumulative observations for this fresh snapshot: positions 121–150 checked (30 trees total); all 30 contain neither exact target directory. This is a bounded sample only. It does not establish that the remaining tips, ancestor commits, tags, forks, or alternate paths are clean. No blob contents were compared in this batch.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 151–155 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 151–155: all five commit/tree lookups succeeded.
- 0/5 recursive trees were truncated.
- 0/5 contained files under the exact `laki/learner-drafts/` or `laki/assessments/` directories.

Cumulative observations for this fresh snapshot: positions 121–155 checked (35 trees total); all 35 contain neither exact target directory. This is a bounded sample only. It does not establish that the remaining tips, ancestor commits, tags, forks, or alternate paths are clean. No blob contents were compared in this batch.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 156–160 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 156–160: all five commit/tree lookups succeeded.
- 0/5 recursive trees were truncated.
- 0/5 contained files under the exact `laki/learner-drafts/` or `laki/assessments/` directories.

Cumulative observations for this fresh snapshot: positions 121–160 checked (40 trees total); all 40 contain neither exact target directory. This is a bounded sample only. It does not establish that the remaining tips, ancestor commits, tags, forks, or alternate paths are clean. No blob contents were compared in this batch.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 161–165 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 161–165: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- Positions 161, 162, and 165: neither exact target directory was present.
- Position 163 (`ci/laki-reader-live-smoke-2026-12-27`): 66 blobs under `laki/learner-drafts/`; 0 under `laki/assessments/`.
- Position 164 (`clarify-laki-harsin-corpus-provenance-course1-2026-12-28`): 66 blobs under `laki/learner-drafts/`; 49 under `laki/assessments/`.

Cumulative observations for this fresh snapshot: positions 121–165 checked (45 trees total). Of these, 42 contain neither exact target directory; one contains 66 learner-draft files; one contains 66 learner-draft and 49 assessment files; one further clean result is included in the 42. These findings confirm that some branch tips retain the sensitive-path files, so do not treat the repository history as remediated. This is path-presence inventory only; blob contents and alternate paths were not examined in this batch. The remaining tips, ancestor commits, tags, forks, and external mirrors are not yet fully checked.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Targeted content confirmation on a branch retaining both Laki paths (2026-12-30)

Read-only file-content inspection on `clarify-laki-harsin-corpus-provenance-course1-2026-12-28` confirmed that the path-presence finding is materially security-relevant:

1. Course 1 learner Markdown `laki/learner-drafts/Course1_Lesson01_Sound_Letter_Phoneme_Learner_Draft_2026-12-21.md` (blob `312a73f35fa2dad030c0271d3311dc467666b78e`) contains an explicit answer-key heading at line 108, a key section at line 120, and a consolidated answer-key statement at line 153.
2. Course 2 learner Markdown `laki/learner-drafts/Course2_Lesson01_Word_Formation_Intro_Learner_Draft_2026-12-21.md` (blob `58ee223e765e8dda27e5083a105052afdaf0284b`) contains worked answers at lines 183–195 and explicit correct options at lines 202, 208, 214, 220, and 226.
3. Course 1 assessment JSON `laki/assessments/Course1_Lesson01_Sound_Letter_Phoneme_Learner_Draft_2026-12-21.json` (blob `1d75dd087d0756e0abdd583bc6f8a725d22a8810`) contains five `correctOption` fields at lines 24, 44, 64, 84, and 104.
4. Course 2 assessment JSON `laki/assessments/Course2_Lesson01_Word_Formation_Intro_Learner_Draft_2026-12-21.json` (blob `70973f8769194429092ad2d81f6458ffb78c99a6`) contains five `correctOption` fields at lines 24, 44, 64, 84, and 104.

This confirms answer material in representative learner Markdown and assessment JSON from both courses. It does not by itself establish the exact exposure status of every one of the 66 Markdown and 49 JSON files; the previous targeted 66-file audit and separate 49-path inventory remain distinct evidence. The safe conclusion remains: do not deploy public learner Markdown while answer material is present, and keep scored assessments disabled until keys are private/server-side and the runtime is verified. No source file, branch ref, Pages setting, Supabase object, or learner record was changed.


## Continued fresh-snapshot tree scan: positions 166–170 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 166–170: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- All five contain 66 blobs under `laki/learner-drafts/` and 49 blobs under `laki/assessments/`.
- Refs: `docs/appendix-770-live-kelhuri-course-verification`, `docs/appendix-laki-assessment-and-pages-2026-12-29`, `docs/clarify-laki-publication-vs-course-activation-2026-12-28`, `docs/correct-laki-archive-smoke-status-2026-12-27`, and `docs/course1-learner-pathway-crosswalk-2026-12-29`.

Cumulative observations for this fresh snapshot: positions 121–170 checked (50 trees total). Positions 121–162 and 165 have neither exact target directory (43 trees); positions 163–164 and 166–170 contain both target directories (7 trees). This is a bounded sample only, not a full scan of all 564 tips, ancestors, tags, forks, or alternate paths. Presence does not by itself prove every file's contents; earlier targeted checks directly confirmed answer material in representative Markdown and JSON files. No blob contents were inspected in this batch.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 171–175 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 171–175: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- All five contain 66 blobs under `laki/learner-drafts/` and 0 blobs under `laki/assessments/`.
- Refs: `docs/course1-lessons01-09-pedagogical-review-2026-12-27`, `docs/course1-lessons03-06-evidence-review-2026-12-27`, `docs/course1-lessons07-09-evidence-review-2026-12-27`, `docs/course1-pedagogy-archive-unicode-fix-2026-12-27`, and `docs/course1-support-and-proposed-modules-review-2026-12-27`.
- Four distinct recursive tree SHAs were observed; positions 171 and 174 share the same tree SHA.

Cumulative observations for this fresh snapshot: positions 121–175 checked (55 tip commits total). Positions 121–162 and 165 have neither exact target directory (43 trees); positions 163–164 and 166–170 contain both target directories (7 trees); positions 171–175 contain learner-draft files only (5 trees). These are path-presence results, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. The learner-draft paths remain present in these five additional branch tips, so they must not be treated as sanitized merely because the assessment directory is absent.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 176–180 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 176–180: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- Positions 176–178 each contain 66 blobs under `laki/learner-drafts/` and 0 under `laki/assessments/`.
- Positions 179–180 contain neither exact target directory; their trees are older/smaller snapshots (258 and 263 entries respectively).
- Refs: `docs/course2-24-theme-40-draft-crosswalk-2026-12-27`, `docs/course2-clause-bibliography-precision-2026-12-27`, `docs/course2-crosswalk-version-reconciliation-2026-12-27`, `docs/course2-decision-register-numbering-fix-2026-11-23`, and `docs/course2-decisions-closeout-2026-11-23`.

Cumulative observations for this fresh snapshot: positions 121–180 checked (60 tip commits total). Positions 121–162 and 165, 179–180 have neither exact target directory (45 trees); positions 163–164 and 166–170 contain both target directories (7 trees); positions 171–178 contain learner-draft files only (8 trees). This is a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. The three Course 2 review branches in positions 176–178 retain all 66 learner-draft paths, so the public Markdown answer-material concern remains unresolved.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 181–185 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 181–185: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- All five contain 66 blobs under `laki/learner-drafts/`.
- Position 181 (`docs/course2-learner-pathway-crosswalk-2026-12-29`) also contains 49 blobs under `laki/assessments/`.
- Positions 182–185 contain 0 blobs under `laki/assessments/`.
- Refs: `docs/course2-learner-pathway-crosswalk-2026-12-29`, `docs/course2-lesson04-sorani-first-readiness-2026-12-27`, `docs/course2-lessons06-10-bibliography-and-answerkeys-2026-12-27`, `docs/course2-lessons11-15-bibliography-closeout-2026-12-27`, and `docs/course2-lessons16-20-citations-closeout-2026-12-27`.

Cumulative observations for this fresh snapshot: positions 121–185 checked (65 tip commits total). Positions 121–162 and 165, 179–180 have neither exact target directory (45 trees); positions 163–164, 166–170, and 181 contain both target directories (8 trees); positions 171–178 and 182–185 contain learner-draft files only (12 trees). This remains a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. All five additional tips retain learner-draft paths; the pathway crosswalk branch retains both public target directories.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 186–190 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 186–190: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- Positions 186–189 each contain 66 blobs under `laki/learner-drafts/` and 0 under `laki/assessments/`.
- Position 190 (`docs/course2-live-status-refresh-2026-11-23`) contains neither exact target directory; its tree has 259 entries.
- Refs: `docs/course2-lessons21-25-citations-closeout-2026-12-27`, `docs/course2-lessons26-30-citations-closeout-2026-12-27`, `docs/course2-lessons31-35-pedagogical-review-2026-12-27`, `docs/course2-lessons36-40-closeout-2026-12-27`, and `docs/course2-live-status-refresh-2026-11-23`.

Cumulative observations for this fresh snapshot: positions 121–190 checked (70 tip commits total). Positions 121–162 and 165, 179–180, 190 have neither exact target directory (46 trees); positions 163–164, 166–170, and 181 contain both target directories (8 trees); positions 171–178 and 182–189 contain learner-draft files only (16 trees). This remains a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. The four Course 2 closeout/review branches in positions 186–189 retain all 66 learner-draft paths.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 191–195 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 191–195: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- Position 191 (`docs/course2-morphology-terminology-closeout-2026-11-23`) contains neither exact target directory; its tree has 264 entries.
- Position 192 (`docs/course2-phonetics-audit-2026-12-28`) contains 66 blobs under `laki/learner-drafts/` and 49 under `laki/assessments/`.
- Positions 193–195 each contain 66 blobs under `laki/learner-drafts/` and 0 under `laki/assessments/`.
- Refs: `docs/course2-morphology-terminology-closeout-2026-11-23`, `docs/course2-phonetics-audit-2026-12-28`, `docs/course2-supplementary-five-modules-review-2026-12-27`, `docs/course2-word-order-bibliography-precision-2026-12-27`, and `docs/course2-word-order-clause-candidate-check-2026-12-27`.

Cumulative observations for this fresh snapshot: positions 121–195 checked (75 tip commits total). Positions 121–162 and 165, 179–180, 190–191 have neither exact target directory (47 trees); positions 163–164, 166–170, 181, and 192 contain both target directories (9 trees); positions 171–178, 182–189, and 193–195 contain learner-draft files only (19 trees). This remains a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. Position 192 confirms another Course 2 audit branch retains both public target directories.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 196–200 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 196–200: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- All five contain 66 blobs under `laki/learner-drafts/` and 49 blobs under `laki/assessments/`.
- Refs: `docs/laki-activation-architecture-audit-2026-12-28`, `docs/laki-activation-audit-appendix-2026-12-29`, `docs/laki-archive-49-lesson-preview-audit-2026-12-28`, `docs/laki-archive-assessment-security-audit-2026-12-28`, and `docs/laki-archive-complete-migration-map-2026-12-28`.

Cumulative observations for this fresh snapshot: positions 121–200 checked (80 tip commits total). Positions 121–162 and 165, 179–180, 190–191 have neither exact target directory (47 trees); positions 163–164, 166–170, 181, 192, and 196–200 contain both target directories (14 trees); positions 171–178 and 182–189, 193–195 contain learner-draft files only (19 trees). This remains a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. All five additional Laki activation/archive audit branch tips retain both target directories, including all 49 assessment JSON paths.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 201–205 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 201–205: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- All five contain 66 blobs under `laki/learner-drafts/` and 49 blobs under `laki/assessments/`.
- Refs: `docs/laki-archive-full-recovery-inventory-2026-12-28`, `docs/laki-archive-live-schema-recovery-audit-2026-12-28`, `docs/laki-archive-live-smoke-verify-2026-12-28`, `docs/laki-archive-migration-content-reconciliation-2026-12-28`, and `docs/laki-archive-migration-content-reconciliation-addendum-2026-12-28`.

Cumulative observations for this fresh snapshot: positions 121–205 checked (85 tip commits total). Positions 121–162 and 165, 179–180, 190–191 have neither exact target directory (47 trees); positions 163–164, 166–170, 181, 192, and 196–205 contain both target directories (19 trees); positions 171–178 and 182–189, 193–195 contain learner-draft files only (19 trees). This remains a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. All five additional recovery/schema/smoke/migration reconciliation branch tips retain both target directories, including all 49 assessment JSON paths.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 206–210 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 206–210: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- All five contain 66 blobs under `laki/learner-drafts/` and 49 blobs under `laki/assessments/`.
- Refs: `docs/laki-archive-migration-policy-audit-2026-12-28`, `docs/laki-archive-migration-recovery-pr503-2026-12-28`, `docs/laki-archive-migration-risk-classification-2026-12-28`, `docs/laki-archive-pr489-2026-12-28`, and `docs/laki-archive-preview-fix-2026-12-28`.

Cumulative observations for this fresh snapshot: positions 121–210 checked (90 tip commits total). Positions 121–162 and 165, 179–180, 190–191 have neither exact target directory (47 trees); positions 163–164, 166–170, 181, 192, and 196–210 contain both target directories (24 trees); positions 171–178 and 182–189, 193–195 contain learner-draft files only (19 trees). This remains a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. All five additional migration-policy/recovery/risk/PR/preview branch tips retain both target directories, including all 49 assessment JSON paths.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 211–215 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 211–215: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- All five contain 66 blobs under `laki/learner-drafts/` and 49 blobs under `laki/assessments/`.
- Refs: `docs/laki-archive-runtime-contract-ci-db-audit-2026-12-28`, `docs/laki-archive-runtime-contract-pr495-2026-12-28`, `docs/laki-archive-section122-2026-12-28`, `docs/laki-archive-section123-2026-12-28`, and `docs/laki-archive-shell-preview-pr493-2026-12-28`.

Cumulative observations for this fresh snapshot: positions 121–215 checked (95 tip commits total). Positions 121–162 and 165, 179–180, 190–191 have neither exact target directory (47 trees); positions 163–164, 166–170, 181, 192, and 196–215 contain both target directories (29 trees); positions 171–178 and 182–189, 193–195 contain learner-draft files only (19 trees). This remains a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. All five additional runtime-contract/section/archive preview branch tips retain both target directories, including all 49 assessment JSON paths.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Continued fresh-snapshot tree scan: positions 216–220 (2026-12-30)

Using the same fresh branch-ref response (647 matching refs; 564 distinct matching tip SHAs), five additional distinct tip commits were resolved and their recursive Git trees inspected:

- Positions 216–220: all five commit/tree lookups succeeded; 0/5 recursive trees were truncated.
- All five contain 66 blobs under `laki/learner-drafts/`.
- Positions 216, 217, 219, and 220 each contain 49 blobs under `laki/assessments/`; position 218 contains 0 assessment blobs.
- Refs: `docs/laki-archive-supabase-runtime-audit-2026-12-28`, `docs/laki-b2306da-pages-closeout-2026-12-28`, `docs/laki-clause-types-source-provenance-audit-2026-12-27`, `docs/laki-completion-rpc-implementation-audit-2026-12-28`, and `docs/laki-consolidated-archive-closeout-refresh`.

Cumulative observations for this fresh snapshot: positions 121–220 checked (100 tip commits total). Positions 121–162 and 165, 179–180, 190–191 have neither exact target directory (47 trees); positions 163–164, 166–170, 181, 192, 196–217, and 219–220 contain both target directories (33 trees); positions 171–178, 182–189, 193–195, and 218 contain learner-draft files only (20 trees). This remains a bounded path-presence scan, not a full scan of all 564 tips, ancestors, tags, forks, alternate paths, or blob contents. The source-provenance branch at position 218 still contains learner drafts but no assessment directory; the other four new branch tips retain both target directories.

No refs, branches, tags, files outside this archive, repository settings, Git history, Pages settings, Supabase objects, or learner data were changed.


## Follow-up publication-gate status revalidation (2026-12-30)

A fresh read of the archive and current pull-request metadata confirmed:

- The bounded fresh-snapshot ref-tree scan is documented through positions 216–220 (100 distinct tip commits checked across positions 121–220 of 564 matching distinct tips).
- PR #704 (curated Pages deployment gate) remains open, Draft, and unmerged at head `2aae8e41005bc88595aaef2a8d94f52e22143937`.
- PR #707 (live dashboard smoke checks) remains open, Draft, and unmerged at head `cb0da77e083d788abb3b8a1374a64af1153a60af`.
- Therefore no Pages deployment, production course activation, or answer-key exposure remediation is established by these PR states. The known source-history exposure gate remains a blocker; staging a sanitized artifact alone does not remove public Git history exposure.

This was a read-only status revalidation plus archive documentation. No PR was merged, no workflow dispatched, no Pages setting changed, and no repository refs, Git history, Supabase objects, or learner data were modified.


## Follow-up check: PR #705 sanitizer/Pages audit (2026-12-30)

- PR #705 remains open, Draft, and unmerged. Latest observed head: `2bb162c1e47a82a8e0f4e1d485ec23dcdcfec5a8`; base main at `25a4507de2a76855b5e7d618d8b3a1434a5800dd`.
- Four workflows for this exact head were queued at the time of inspection: Laki pathway integration, lesson navigation, Laki test-only runtime preview, and curated Pages staging. No success conclusion was yet available for this head.
- PR #705's changes include generating local learner-only copies with `scripts/sanitize_laki_learner_drafts.py`, checking for 66 output Markdown files, and switching the reader to same-origin learner-draft copies rather than raw GitHub learner-draft URLs. This is a staged code change only while the PR remains Draft/unmerged; it does not establish a deployed Pages artifact or erase public source/history exposure.
- The PR's own appended audit text records the prior root-path Pages deployment behavior and states the Pages source setting still needs owner action. Scored assessments remain disabled pending remediation and runtime safeguards.

No merge, workflow dispatch, Pages setting change, deployment, ref/history rewrite, Supabase write, or learner-data change was performed.


## PR #705 CI result and blocking validator mismatch (2026-12-30)

For PR #705 merge candidate containing head `2bb162c1e47a82a8e0f4e1d485ec23dcdcfec5a8`:

- Curated Pages staging run `52697235338`: success.
- Lesson navigation run `52697235348`: success.
- Laki test-only runtime preview run `52697235466`: success.
- Laki pathway integration run `52697235366`: failure in `scripts/validate_laki_pathway.py`. Exact log: validator still requires the old raw GitHub learner-draft URL `raw.githubusercontent.com/avasinim/zanztkurd/main/laki/learner-drafts/`, which PR #705 intentionally removes from the reader in favor of same-origin sanitized copies. This is a stale validator expectation, not evidence that the sanitizer itself failed. It must be updated to validate the new same-origin fetch and source-link behavior, then rerun the integration workflow.
- PR #705 remains open, Draft, and unmerged; a subsequent head update was observed, so the four run outcomes above apply to the prior candidate head, not automatically to the newest PR head.

No code fix, rerun, merge, Pages deployment, setting change, history rewrite, Supabase write, or learner-data change was performed in this check.


## PR #705 latest-head CI revalidation (2026-12-30)

Latest observed PR head: `7096a8faa76a9c863102f6962a4842818c288aca`. Four pull_request workflows for this exact head completed successfully:

- Validate Avasin Laki pathway integration — run `52697308280` — success.
- Validate lesson navigation — run `52697308301` — success.
- Validate Laki test-only runtime preview — run `52697308267` — success.
- Stage curated GitHub Pages without Laki assessment keys — run `52697308292` — success.

This confirms the stale raw-GitHub URL expectation in the pathway validator was corrected in the newer head and the integration workflow now passes. These are PR validation/staging results only. The PR remains open and Draft at the time checked; no merge or Pages deployment was performed. Public Git history/source answer-key exposure and learner-platform registration/progression remain separate unresolved gates. Scored assessment remains disabled.

No production Supabase, migration, Pages setting, Git ref, Git history, or learner data was modified.


## PR #705 current-head validation refresh (2026-12-30)

- Refreshed PR metadata: PR #705 remains open, Draft, and unmerged. Current head is `180706ada30fe373062d1a8845d88dbc168c9856` (newer than the previously recorded passing head).
- All four pull_request workflows for this exact current head completed successfully:
  - Laki test-only runtime preview: `52697432480`.
  - Lesson navigation: `52697432419`.
  - Avasin Laki pathway integration: `52697432426`.
  - Curated Pages staging: `52697432453`.
- PR #704 and #707 were also rechecked and remain open, Draft, and unmerged.
- Passing CI does not equal deployment. The current PR state confirms no merge; the known public source/history answer-material exposure gate and learner-platform registration/progression work remain unresolved. Keep scored assessments disabled until keys are private/server-side and authorization/grading controls are validated.

This was read-only status verification and archive documentation only. No PR merge, deployment, Pages settings change, Git history/ref rewrite, Supabase write, or learner-data change was performed.


## PR #705 newest-head CI and security gate recheck (2026-12-30)

- Refreshed PR #705: still open, Draft, unmerged; latest head `9bb011f8c07e740b724e2fbbc400a938ea9f03bc`.
- Four workflows for this exact head completed successfully: pathway integration `52697925616`, lesson navigation `52697925576`, test-only runtime preview `52697925686`, curated Pages staging `52697925640`.
- The staging job `163090084035` succeeded and uploaded artifact `18217868491`, SHA-256 `e680f8ceec078d2d9fe3dbcee7c3836035ac867c33cf3ba340db63127fb9aa57`, size 1,060,747 bytes. Its own report states: 49 source assessment JSON files; 0 assessment JSON files in candidate; 66 sanitized learner Markdown copies; 66 source learner drafts still contain answer-key markers; `public_draft_answer_key_gate=blocked`; `deployment=not_performed`.
- Interpretation: the curated candidate removes assessment JSON and generates learner copies, but the original public source/history exposure remains unresolved. The successful workflow is a staging validation, not a release authorization or deployment. Do not bypass the blocked gate or set the manual public-history-remediated attestation while the 66 source files remain exposed.
- PR #704 and #707 remain open/Draft/unmerged at their latest checked heads.

No merge, deployment, Pages setting change, source/history rewrite, ref deletion, Supabase write, migration, or learner-data change was performed.


## Corrective audit: sanitizer leaked explicit answer labels; fixed and reverified (2026-12-30)

### Finding
- A manual scan of the earlier staged artifact `18217868491` found 56 residual answer-labelled lines across learner Markdown copies. The sanitizer's configured patterns recognized headings such as `کلیلی وەڵام` but missed ordinary/bold labels `وەڵام:` and `**وەڵام:**`.
- This invalidated the earlier broad conclusion that zero answer material remained in learner copies. The old artifact must not be used for publication.

### Remediation on PR #705 branch
- Updated `scripts/sanitize_laki_learner_drafts.py` to remove plain and Markdown-bold answer labels, recognize standalone answer headings, and include those labels in the fail-closed residual scan.
- Added regression tests in `tests/test_laki_learner_draft_sanitizer.py` for plain labels, bold labels, standalone answer sections, and ordinary prose mentioning the word “answer”.
- Retained and ran the existing five sanitizer regression tests in `scripts/test_sanitize_laki_learner_drafts.py`.
- Updated the curated Pages staging workflow to run both test suites before building the candidate.
- A first intermediate CI attempt failed because the initial pattern was too broad and removed ordinary prose; the sanitizer was refined so the ordinary-prose regression passes without dropping general discussion of the word “وەڵام”.

### Latest exact-head verification
- PR #705 current recorded head at this check: `2a6dff81b69db3670bbe763f9f5f07e18f933139`; state: open; draft: true; merged: false.
- Four workflows for head `2a6dff81b69db3670bbe763f9f5f07e18f933139` all completed successfully: pathway integration `52698525248`, lesson navigation `52698525367`, test-only runtime preview `52698525247`, curated Pages staging `52698525267`.
- Latest staged artifact `18219242361`, size 1,068,218 bytes. Independent ZIP inspection found 66 learner Markdown copies, 0 Laki assessment JSON files, 0 residual answer-label matches, 0 answer-key heading matches, and 0 `correctOption` / grading-explanation markers in the learner copies.
- Staging report still records 49 assessment JSON files in source, 66 source learner drafts with answer-key markers, `public_draft_answer_key_gate=blocked`, and `deployment=not_performed`. This is a safe staging artifact check, not source/history remediation, not a live deployment, and not course activation.

No merge, deployment, Pages setting change, public Git history rewrite, ref deletion, Supabase write, migration, or learner-data change was performed. The source/history exposure gate remains blocked; scored quizzes remain disabled.


## Exact-head correction and latest artifact verification (2026-12-30)

- A follow-up refresh found PR #705 advanced again to head `2a6dff81b69db3670bbe763f9f5f07e18f933139`. The immediately preceding four successful runs for `4bbf2514...` were not the final head; this correction records the exact current-head runs.
- Four workflows for exact head `2a6dff81b69db3670bbe763f9f5f07e18f933139` completed successfully: pathway integration `52698564301`, lesson navigation `52698564308`, test-only runtime preview `52698564358`, curated Pages staging `52698564240`.
- Latest-head artifact ID `18218003847` was downloaded and independently scanned: 296 ZIP entries, 66 learner Markdown files, 0 Laki assessment JSON files; 0 answer-label lines, 0 answer-key headings, and 0 `correctOption` / grading-explanation markers in the 66 learner copies.
- The staging run's source-side gate remains blocked because 66 original learner-draft source files still contain answer material. No deployment was performed. The sanitized artifact is only a candidate, not source-history cleanup or learner-course activation.
- PR #705 remains open/Draft/unmerged at this verification. Keep scored assessments disabled and do not attest that public source/history exposure has been remediated.


## Latest PR #705 head and repeat artifact inspection (2026-12-30)

- Refreshed PR #705 head is `dd9b9712d60553116fa214df87913184ddfd1e6c`; PR remains open, Draft, unmerged.
- Four workflows for this exact head all completed successfully: curated Pages staging `52698919986`, test-only runtime preview `52698919866`, lesson navigation `52698919812`, and pathway integration `52698919809`.
- Latest staged artifact `18218838112` was independently downloaded and inspected: 296 ZIP entries; 66 learner Markdown copies; 0 assessment JSON files. Scans found 0 plain/bold answer labels, 0 answer-key headings, 0 `correctOption` markers, and 0 grading-explanation markers in the learner copies.
- Staging log confirms six sanitizer tests passed, `remainingKeyMarkerCount=0`, `sourceFilesWithKeyMarkers=66`, `public_draft_answer_key_gate=blocked`, and `deployment=not_performed`.
- Read-only GitHub repository metadata confirms the repository remains public. Main currently contains 66 learner-draft Markdown files and 49 assessment JSON files; an example public assessment JSON includes `correctOption` and grading explanation fields. The public source/history exposure is therefore still real and is not cured by the clean staged artifact.

No PR was merged, no Pages deployment/settings changed, no repository visibility or Git history changed, no refs deleted, and no Supabase/database action performed. Keep scored assessments disabled and the source-remediation gate blocked.


## Exact-head PR #705 staging artifact recheck (2026-12-30)

- Refreshed PR #705 is open/Draft/unmerged at head `f3149f3eef92f68dc070a4cb391223cbe2909328`.
- All four workflows for this exact head completed successfully: lesson navigation `52699830465`, curated Pages staging `52699830466`, test-only runtime preview `52699830468`, and pathway integration `52699830599`.
- Staging run `52699830466` uploaded artifact `18219222535`, size 1,068,101 bytes; ZIP SHA-256 `0dadd5baf4e4be7a50e84bf57726e506decd3739c3670befeeda6a8e2676baaf`. Independent inspection found 296 entries, 66 learner Markdown copies, 0 Laki assessment JSON files, and 0 matches for plain/bold answer labels, answer-key headings, `correctOption`, grading-explanation, or correct-answer markers in the learner copies.
- The staging log reports 7 sanitizer tests passed, 66 source learner drafts still containing answer-key markers, 49 source assessment JSON files, `public_draft_answer_key_gate=blocked`, and `deployment=not_performed`; Pages settings unchanged.
- This confirms the current staged learner copies are clean against the checked marker set. It does not remediate public source/history exposure, make old assessment items secure, deploy Pages, or activate learner progress/scored assessment. Keep the release gate blocked.

No merge, deployment, Pages setting change, source/history rewrite, ref deletion, Supabase write, migration, or learner-data change was performed.


## Runtime and assessment contract review (2026-12-30)

Read-only review of the current main-branch integration proposal and implementation files:

- `laki/runtime-integration-candidate.json` (blob `32d3749fdedcf3cac03efaa35e633da2d0bdebe2`) explicitly declares `status=proposal_only_not_active`. It proposes Course 1 = 9 lessons and Course 2 = 40 lessons, with candidate IDs `laki-course-1` and `laki-course-2`; it explicitly says this file does not register courses, publish `lesson_content`, or authorize enrollment. Its course publication gates preserve the known Course 1 syllabus limitation and Course 2 source-provenance review.
- `laki/laki-runtime.js` (blob `f3fef99d424528685c14e74f442d83a81cc54953`) is a protected-lesson completion controller, not a standalone registration mechanism. It validates the course/lesson key pattern and calls `window.markLessonComplete(courseId, lessonKey)`; if that host function is absent it displays that lesson persistence is not ready. Therefore the script alone does not activate either course. Generated protected lesson shells, database course/lesson rows, content HTML, and the trusted completion RPC integration are all prerequisites.
- The first public Course 1 assessment JSON inspected (`Course1_Lesson01_Sound_Letter_Phoneme_Learner_Draft_2026-12-21.json`, blob `1d75dd087d0756e0abdd583bc6f8a725d22a8810`) embeds `correctOption` and grading `explanation` in each question object. This confirms that the public assessment source is not a learner-safe payload. Do not fetch these files from the browser or ship them in a Pages artifact.
- `laki/security/Laki_Assessment_Server_Scoring_Design_2026-12-28.md` (blob `5c8a2d80be3982ff48e8d4aff03c0af20624a227`) specifies the correct trust boundary: browser sends only lesson key and selected option IDs; server validates JWT and enrollment; keys remain server-only; server calculates score/pass; clients cannot write result rows; learners can read only their own results; rate limits and replay/idempotency tests required. It remains a design proposal, not deployed code.

### Consequence / next safe implementation sequence

1. Keep the 66 sanitized Markdown copies as the only candidate public learner-draft payload; keep all assessment JSON and keys out of browser fetches and Pages artifacts.
2. Before any scored quiz release, implement a learner-safe assessment payload separately from a private server-side key store and a trusted scoring endpoint; enforce server-only result writes and learner-own-row reads.
3. Keep course registration/progression on hold until original Supabase migration history is reconciled, then add reviewed course records, 49 lesson mappings, and deterministic Markdown-to-sanitized-HTML import in a controlled staging migration.
4. Generate protected lesson shells only after the actual runtime course registry and completion RPC contract are verified; test sequential progression with synthetic users before production.

No SQL, Edge Function, migration, database row, course registry, enrollment, learner progress, source file, Git history, or deployment was changed in this review.


## Course 2 gap review: word order and dialect-comparison supplements (2026-12-30)

Read-only review of the current main-branch manifest, crosswalk, and two supplementary learner drafts. This narrows the interpretation of the earlier gap list: both priority themes have supporting Sorani materials, but neither is yet a completed, formally numbered, fully evidence-backed course unit.

### 1. Word order and sentence structure

- Current supplementary draft: `laki/learner-drafts/Course2_Supplementary_Candidate_Harsini_Word_Order_and_Sentence_Structure_Method_Learner_Draft_2026-12-26.md`, blob `837610868dd0b63ae01da8cfa51d506438097eb3`.
- It is explicitly a proposed unnumbered Sorani methodology module, not a formal lesson and not a general Laki/Harsin word-order grammar.
- Its comparative references are Rasekh-Mahand (2024:236), whose primary field data are from Češin, and Kazemi (2020:1062–1064), whose Laki examples require source/variety-level checking. The module expressly says these sources are not direct Harsin evidence and do not establish an unconditional rule for all Laki.
- It also contains one direct Harsin relative-clause example cross-referenced to Course 2 Lesson 27 and Belelli (2021:86), example (67), locator [4:126]. That supports analysis of that particular relative-clause construction only; it does not fill the missing general word-order unit or prove simple-clause S/O/V order.
- Safe next work: build a bounded evidence table of comparable Harsin simple, negative, interrogative, and embedded clauses from source-located examples, preserving original forms, segmentation, word-by-word gloss, translation, variety, and confidence. Do not write a generalized Harsin word-order rule unless the source corpus supports it.

### 2. Dialect comparison

- Current supplementary draft: `laki/learner-drafts/Course2_Proposed_Dialect_Comparison_and_Variation_Method_Learner_Draft_2026-12-23.md`, blob `7fb9aea229d3c1374f20156582219c6ea783b3bb`.
- It is a methodology draft, not an empirical dialect-comparison dataset. It correctly distinguishes endonym/exonym, variety label, recording location, speaker origin, source type, sample size, source locator, and counterevidence.
- Its stated research examples include Harsin, Češin, and corpus methodology. It does not provide a complete matched dataset across Harsin, Kuhdasht, Delfan, and Holeylan; therefore it cannot be advertised as a completed comparative Laki dialect lesson.
- Safe next work: create an evidence inventory only for varieties with traceable sources and comparable data. For any variety without verified source material, mark the cell as unavailable rather than infer a form or fill it from Harsin.

### 3. Course 2 closeout decision

The existing 24-theme/40-draft crosswalk identifies word order (theme 14 in the current public-page ordering) as a high-priority coverage gap and dialect comparison (theme 23 in that same page ordering) as a methodological supplement without a full empirical comparison. The crosswalk also warns that these page-order numbers are not formal syllabus numbering and differ from earlier research theme clusters. The 40 numbered files remain draft identifiers, not a 40-lesson approved syllabus.

**Accurate current classification:**
- 40 numbered Sorani Course 2 learner drafts exist.
- Word-order/sentence-structure methodology supplement exists, plus one source-located Harsin relative-clause example; full general Harsin word-order coverage remains unverified.
- Dialect-comparison methodology supplement exists; a complete matched dialect dataset/lesson does not.
- No formal approval of the 24-theme sequence or mapping of the historical 35–77 list is established by these files.

No lesson text, syllabus numbering, source form, course manifest, runtime registry, database, assessment key, deployment, or learner record was changed in this review.


## Incremental public-ref tree scan — positions 221–230 (2026-12-30)

Fresh read-only snapshot of public branch refs returned 2,529 refs; 647 branch names matched the Laki/course/assessment/answer triage expression; deduplication by tip SHA yielded 564 distinct matching tip trees. Positions below continue the same deduplicated ordered tip list used in the preceding 121–220 scan. All 10 recursive Git tree requests succeeded and none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 221 | `docs/laki-consolidated-archive-dec28-course1-closeout` | 66 | 49 | both full target directories |
| 222 | `docs/laki-consolidated-progress-archive-2026-12-28` | 66 | 49 | both full target directories |
| 223 | `docs/laki-corpus-access-audit-2026-12-19` | 0 | 0 | neither target directory |
| 224 | `docs/laki-course1-21-file-inventory-closeout-2026-12-27` | 66 | 0 | learner drafts only |
| 225 | `docs/laki-course1-assessment-pilot-closeout-2026-12-27` | 66 | 2 | learner drafts + partial assessment directory (not the 49-file current inventory) |
| 226 | `docs/laki-course1-closeout-lessons07-09-and-pr621-2026-12-28` | 66 | 49 | both full target directories |
| 227 | `docs/laki-course1-diphthong-coverage-clarification-2026-12-29` | 66 | 49 | both full target directories |
| 228 | `docs/laki-course1-direct-source-evidence-addendum-2026-12-28` | 66 | 49 | both full target directories |
| 229 | `docs/laki-course1-lessons01-03-audit-backup-2026-12-28` | 66 | 49 | both full target directories |
| 230 | `docs/laki-course1-lessons04-07-audit-backup-2026-12-28` | 66 | 49 | both full target directories |

**Cumulative positions 121–230:** 48 trees contain neither target directory; 40 contain the full 66 learner-draft + 49 assessment inventory; 21 contain learner drafts only; and 1 contains learner drafts plus only 2 assessment JSON files. These categories total 110 inspected distinct tip trees. This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure or exhaustively locate every historical copy.

No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 231–240 (2026-12-30)

The branch-ref snapshot was refreshed and deduplicated again: 2,529 public branch refs; 647 matching Laki/course/assessment/answer branch names; 564 distinct matching tip SHAs. All 10 recursive trees below were fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 231 | `docs/laki-course1-lessons08-09-audit-backup-2026-12-28` | 66 | 49 | both full target directories |
| 232 | `docs/laki-course1-orthography-evidence-2026-12-28` | 66 | 49 | both full target directories |
| 233 | `docs/laki-course1-syllabus-coverage-reconciliation-2026-12-28` | 66 | 49 | both full target directories |
| 234 | `docs/laki-course1-syllabus-gap-audit-2026-12-28` | 66 | 49 | both full target directories |
| 235 | `docs/laki-course1-topic06-15-and-ci-closeout-2026-12-29` | 66 | 49 | both full target directories |
| 236 | `docs/laki-course1-topic06-15-closeout-rebased-2026-12-29` | 66 | 49 | both full target directories |
| 237 | `docs/laki-course1-topic06-evidence-audit-2026-12-29` | 66 | 49 | both full target directories |
| 238 | `docs/laki-course1-topic15-source-audit-2026-12-29` | 66 | 49 | both full target directories |
| 239 | `docs/laki-course1-vowel-table-audit-reconciliation-2026-12-28` | 66 | 49 | both full target directories |
| 240 | `docs/laki-course2-19-refinements-publication-record-2026-12-27` | 66 | 0 | learner drafts only |

**Cumulative positions 121–240:** 48 trees contain neither target directory; 49 contain the full 66 learner-draft + 49 assessment inventory; 22 contain learner drafts only; and 1 contains learner drafts plus only 2 assessment JSON files. These categories total 120 inspected distinct tip trees. This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors.

No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 241–250 (2026-12-30)

Fresh branch-ref snapshot: 2,529 public branch refs; 647 matching Laki/course/assessment/answer branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees below fetched successfully and none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 241 | `docs/laki-course2-40-draft-review-closeout-2026-12-27` | 66 | 0 | learner drafts only |
| 242 | `docs/laki-course2-40-draft-structural-audit-2026-12-28` | 66 | 49 | both full target directories |
| 243 | `docs/laki-course2-lesson02-assessment-closeout-2026-12-27` | 66 | 3 | learner drafts + partial assessment directory |
| 244 | `docs/laki-course2-lesson02-source-crosscheck-2026-12-28` | 66 | 49 | both full target directories |
| 245 | `docs/laki-course2-lesson03-adpositions-crosscheck-2026-12-28` | 66 | 49 | both full target directories |
| 246 | `docs/laki-course2-lesson03-assessment-closeout-2026-12-27` | 66 | 4 | learner drafts + partial assessment directory |
| 247 | `docs/laki-course2-lesson04-assessment-closeout-2026-12-27` | 66 | 5 | learner drafts + partial assessment directory |
| 248 | `docs/laki-course2-lesson04-audit-backup-2026-12-28` | 66 | 49 | both full target directories |
| 249 | `docs/laki-course2-lesson04-conjunctions-crosscheck-2026-12-28` | 66 | 49 | both full target directories |
| 250 | `docs/laki-course2-lesson04-live-smoke-closeout-2026-12-27` | 66 | 5 | learner drafts + partial assessment directory |

**Cumulative positions 121–250:** 48 trees contain neither target directory; 54 contain the full 66 learner-draft + 49 assessment inventory; 23 contain learner drafts only; and 5 contain learner drafts plus a partial assessment directory (respectively 2, 3, 4, 5, and 5 JSON files). These categories total 130 inspected distinct tip trees. This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors.

No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 251–260 (2026-12-30)

Fresh branch-ref snapshot: 2,529 public branch refs; 647 matching Laki/course/assessment/answer branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees below fetched successfully and none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 251 | `docs/laki-course2-lesson04-source-boundary-labels-2026-12-28` | 66 | 49 | both full target directories |
| 252 | `docs/laki-course2-lesson05-assessment-closeout-2026-12-27` | 66 | 6 | learner drafts + partial assessment directory |
| 253 | `docs/laki-course2-lesson05-audit-backup-2026-12-28` | 66 | 49 | both full target directories |
| 254 | `docs/laki-course2-lesson05-morphology-gloss-labels-2026-12-28` | 66 | 49 | both full target directories |
| 255 | `docs/laki-course2-lesson05-pronouns-source-crosscheck-2026-12-28` | 66 | 49 | both full target directories |
| 256 | `docs/laki-course2-lesson06-assessment-closeout-2026-12-27` | 66 | 7 | learner drafts + partial assessment directory |
| 257 | `docs/laki-course2-lesson06-demonstratives-crosscheck-2026-12-28` | 66 | 49 | both full target directories |
| 258 | `docs/laki-course2-lesson07-interrogatives-crosscheck-2026-12-28` | 66 | 49 | both full target directories |
| 259 | `docs/laki-course2-lesson07-source-gloss-boundaries-2026-12-28` | 66 | 49 | both full target directories |
| 260 | `docs/laki-course2-lesson09-source-gloss-boundaries-2026-12-28` | 66 | 49 | both full target directories |

**Cumulative positions 121–260:** 48 trees contain neither target directory; 62 contain the full 66 learner-draft + 49 assessment inventory; 23 contain learner drafts only; and 7 contain learner drafts plus a partial assessment directory (2, 3, 4, 5, 5, 6, and 7 JSON files). These categories total 140 inspected distinct tip trees. This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors.

No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 261–270 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 261 | `docs/laki-course2-lesson10-source-gloss-labels-2026-12-28` | 66 | 49 | both full target directories |
| 262 | `docs/laki-course2-lesson14-analysis-labels-2026-12-28` | 66 | 49 | both full target directories |
| 263 | `docs/laki-course2-lesson16-17-example-labels-2026-12-28` | 66 | 49 | both full target directories |
| 264 | `docs/laki-course2-lesson19-morphology-labels-2026-12-28` | 66 | 49 | both full target directories |
| 265 | `docs/laki-course2-lesson19-morphology-labels-refresh-2026-12-28` | 66 | 49 | both full target directories |
| 266 | `docs/laki-course2-lesson20-22-analysis-labels-2026-12-28` | 66 | 49 | both full target directories |
| 267 | `docs/laki-course2-lessons01-03-audit-backup-2026-12-28` | 66 | 49 | both full target directories |
| 268 | `docs/laki-course2-lessons06-10-audit-backup-2026-12-28` | 66 | 49 | both full target directories |
| 269 | `docs/laki-course2-lessons23-27-evidence-audit-2026-12-28` | 66 | 49 | both full target directories |
| 270 | `docs/laki-course2-lessons28-32-evidence-audit-2026-12-28` | 66 | 49 | both full target directories |

**Cumulative positions 121–270:** 48 trees contain neither target directory; 72 contain the full 66 learner-draft + 49 assessment inventory; 23 contain learner drafts only; and 7 contain learner drafts plus partial assessment directories (2, 3, 4, 5, 5, 6, and 7 JSON files). These categories total 150 inspected distinct tip trees. This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure.

No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 271–280 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 271 | `docs/laki-course2-lessons33-37-evidence-audit-2026-12-28` | 66 | 49 | both full target directories |
| 272 | `docs/laki-course2-lessons38-40-evidence-audit-2026-12-28` | 66 | 49 | both full target directories |
| 273 | `docs/laki-course2-numbering-clarification-2026-12-26` | 66 | 0 | learner drafts only |
| 274 | `docs/laki-cross-course-coherence-audit-2026-12-27` | 66 | 0 | learner drafts only |
| 275 | `docs/laki-final-audit-index-and-publication-check-2026-12-27` | 66 | 49 | both full target directories |
| 276 | `docs/laki-final-deployment-closeout-2026-12-27` | 66 | 49 | both full target directories |
| 277 | `docs/laki-fresh-supabase-drift-audit-2026-12-28` | 66 | 49 | both full target directories |
| 278 | `docs/laki-harsin-corpus-audit-clean-2026-12-19` | 0 | 0 | neither target directory |
| 279 | `docs/laki-harsini-syntax-continuation-2026-12-20` | 0 | 0 | neither target directory |
| 280 | `docs/laki-inline-markup-audit-2026-12-28` | 66 | 49 | both full target directories |

**Cumulative positions 121–280:** 50 trees contain neither target directory; 78 contain the full 66 learner-draft + 49 assessment inventory; 25 contain learner drafts only; and 7 contain learner drafts plus partial assessment directories (2, 3, 4, 5, 5, 6, and 7 JSON files). These categories total 160 inspected distinct tip trees. This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure.

No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 281–290 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 281 | `docs/laki-integrated-publication-readiness-2026-12-27` | 66 | 0 | learner drafts only |
| 282 | `docs/laki-integrated-readiness-closeout-2026-12-27` | 66 | 0 | learner drafts only |
| 283 | `docs/laki-interactive-assessment-pilot-closeout-2026-12-27` | 66 | 1 | learner drafts + partial assessment directory |
| 284 | `docs/laki-latest-main-pages-smoke-closeout-2026-12-28` | 66 | 49 | both full target directories |
| 285 | `docs/laki-learner-readiness-audit-2026-12-28` | 66 | 49 | both full target directories |
| 286 | `docs/laki-live-smoke-and-current-pages-closeout-2026-12-28` | 66 | 49 | both full target directories |
| 287 | `docs/laki-live-smoke-final-closeout-2026-12-27` | 66 | 49 | both full target directories |
| 288 | `docs/laki-live-supabase-drift-audit-2026-12-28` | 66 | 49 | both full target directories |
| 289 | `docs/laki-pr519-live-closeout-2026-12-28` | 66 | 49 | both full target directories |
| 290 | `docs/laki-pr522-course1-orthography-evidence-closeout-2026-12-28` | 66 | 49 | both full target directories |

**Cumulative positions 121–290:** 50 trees contain neither target directory; 84 contain the full 66 learner-draft + 49 assessment inventory; 27 contain learner drafts only; and 8 contain learner drafts plus partial assessment directories (1, 2, 3, 4, 5, 5, 6, and 7 JSON files). These categories total 170 inspected distinct tip trees. This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure.

No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 291–300 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 291 | `docs/laki-preview-artifact-audit-2026-12-28` | 66 | 49 | both full target directories |
| 292 | `docs/laki-preview-fidelity-audit-2026-12-28` | 66 | 49 | both full target directories |
| 293 | `docs/laki-production-migration-recovery-archive-2026-12-28` | 66 | 49 | both full target directories |
| 294 | `docs/laki-progression-helper-test-2026-12-28` | 66 | 49 | both full target directories |
| 295 | `docs/laki-publication-audit-2026-12-27` | 66 | 49 | both full target directories |
| 296 | `docs/laki-reader-activation-closeout-2026-12-27` | 66 | 0 | learner drafts only |
| 297 | `docs/laki-reader-archive-encoding-fix-2026-12-27` | 66 | 0 | learner drafts only |
| 298 | `docs/laki-rls-rpc-permission-audit-2026-12-28` | 66 | 49 | both full target directories |
| 299 | `docs/laki-runtime-contract-pr467-archive-2026-12-28` | 66 | 49 | both full target directories |
| 300 | `docs/laki-runtime-gap-audit-2026-12-28` | 66 | 49 | both full target directories |

**Cumulative positions 121–300:** 50 trees contain neither target directory; 92 contain the full 66 learner-draft + 49 assessment inventory; 29 contain learner drafts only; and 8 contain learner drafts plus partial assessment directories (1, 2, 3, 4, 5, 5, 6, and 7 JSON files). These categories total 180 inspected distinct tip trees. This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure.

No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 301–310 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 301 | `docs/laki-runtime-gap-audit-pr136-2026-12-28` | 66 | 49 | both full target directories |
| 302 | `docs/laki-runtime-schema-compatibility-audit-2026-12-28` | 66 | 49 | both full target directories |
| 303 | `docs/laki-schema-drift-audit-2026-12-28` | 66 | 49 | both full target directories |
| 304 | `docs/laki-server-side-assessment-security-design-2026-12-29` | 66 | 49 | both full target directories |
| 305 | `docs/laki-supabase-production-test-audit-2026-12-28` | 66 | 49 | both full target directories |
| 306 | `docs/laki-test-preview-adapter-archive-2026-12-28` | 66 | 49 | both full target directories |
| 307 | `docs/reorder-laki-archive-sections-2026-12-27` | 66 | 49 | both full target directories |
| 308 | `feat/activate-laki-course-pathways-2026-12-16` | 0 | 0 | neither target directory |
| 309 | `feat/add-kelhuri-course-to-learning-dashboard-2026-12-08` | 0 | 0 | neither target directory |
| 310 | `feat/avasin-laki-pathway-activation-2026-12-12` | 0 | 0 | neither target directory |

**Cumulative positions 121–310:** this batch adds 7 full-both trees and 3 trees with neither target directory. The prior cumulative summary for positions 121–300 reported 50 neither, 92 full-both, 29 learner-only, and 8 partial-assessment trees; these categories sum to 179, not the stated 180. Accordingly, the cumulative category tally is explicitly marked unresolved by one tree pending row-by-row reconciliation; do not silently infer its classification. The arithmetic after this batch is 53 neither, 99 full-both, 29 learner-only, 8 partial-assessment, and 1 previously unclassified = 190 trees.

This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 311–320 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 311 | `feat/deploy-curated-pages-without-laki-assessments-2026-12-29` | 66 | 49 | both full target directories |
| 312 | `feat/kelhuri-orthography-course-preview-2026-12-08` | 0 | 0 | neither target directory |
| 313 | `feat/kelhuri-orthography-course-preview-main-2026-12-08` | 0 | 0 | neither target directory |
| 314 | `feat/kurmanji-course-nav-panels-2026-11-27` | 0 | 0 | neither target directory |
| 315 | `feat/laki-appendices-397-400-test-2026-11-26` | 0 | 0 | neither target directory |
| 316 | `feat/laki-courses-activation-2026-12-07` | 0 | 0 | neither target directory |
| 317 | `feat/laki-preview-review-artifact-2026-12-28` | 66 | 49 | both full target directories |
| 318 | `feat/laki-protected-route-resolution-2026-12-28` | 66 | 49 | both full target directories |
| 319 | `feat/laki-protected-shell-preview-2026-12-28` | 66 | 49 | both full target directories |
| 320 | `feat/laki-public-reader-activation-2026-12-27` | 66 | 0 | learner drafts only |

**Cumulative count correction and reconciliation (positions 121–320):** the previously published cumulative category totals contained arithmetic errors, not an unknown/unclassified tree. Re-adding the recorded batch rows gives positions 121–280 = 50 neither, 78 full-both, 25 learner-only, 7 partial; positions 281–290 add 0 neither, 7 full-both, 2 learner-only, 1 partial; positions 291–300 add 0 neither, 8 full-both, 2 learner-only, 0 partial; positions 301–310 add 3 neither, 7 full-both, 0 learner-only, 0 partial; positions 311–320 add 5 neither, 4 full-both, 1 learner-only, 0 partial. Therefore corrected cumulative totals are **58 neither, 104 full-both, 30 learner-only, and 8 learner-plus-partial-assessment** = 200 distinct tip trees. The prior “one unclassified” statement is withdrawn; it arose from incorrect addition.

This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 321–330 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 321 | `feat/laki-reader-assessment-course1-lesson01-2026-12-27` | 66 | 42 | learner drafts + partial assessment |
| 322 | `feat/laki-reader-assessment-course1-lesson03-2026-12-27` | 66 | 43 | learner drafts + partial assessment |
| 323 | `feat/laki-reader-assessment-course1-lesson04-2026-12-27` | 66 | 44 | learner drafts + partial assessment |
| 324 | `feat/laki-reader-assessment-course1-lesson05-2026-12-27` | 66 | 45 | learner drafts + partial assessment |
| 325 | `feat/laki-reader-assessment-course1-lesson06-2026-12-27` | 66 | 46 | learner drafts + partial assessment |
| 326 | `feat/laki-reader-assessment-course1-lesson07-2026-12-27` | 66 | 47 | learner drafts + partial assessment |
| 327 | `feat/laki-reader-assessment-course1-lesson08-2026-12-27` | 66 | 48 | learner drafts + partial assessment |
| 328 | `feat/laki-reader-assessment-course1-lesson09-2026-12-27` | 66 | 49 | both full target directories |
| 329 | `feat/laki-reader-assessment-course2-lesson22-2026-12-27` | 66 | 23 | learner drafts + partial assessment |
| 330 | `feat/laki-reader-assessment-course2-lesson23-2026-12-27` | 66 | 24 | learner drafts + partial assessment |

**Cumulative positions 121–330:** prior reconciled totals were 58 neither, 104 full-both, 30 learner-only, 8 learner-plus-partial-assessment. This batch adds 1 full-both tree (49 JSON) and 9 learner-plus-partial-assessment trees (42, 43, 44, 45, 46, 47, 48, 23, and 24 JSON). Corrected totals: **58 neither, 105 full-both, 30 learner-only, 17 learner-plus-partial-assessment** = 210 distinct tip trees.

This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 331–340 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 331 | `feat/laki-reader-assessment-course2-lesson24-2026-12-27` | 66 | 25 | learner drafts + partial assessment directory |
| 332 | `feat/laki-reader-assessment-course2-lesson25-2026-12-27` | 66 | 26 | learner drafts + partial assessment directory |
| 333 | `feat/laki-reader-assessment-course2-lesson26-2026-12-27` | 66 | 27 | learner drafts + partial assessment directory |
| 334 | `feat/laki-reader-assessment-course2-lesson27-2026-12-27` | 66 | 28 | learner drafts + partial assessment directory |
| 335 | `feat/laki-reader-assessment-course2-lesson28-2026-12-27` | 66 | 29 | learner drafts + partial assessment directory |
| 336 | `feat/laki-reader-assessment-course2-lesson29-2026-12-27` | 66 | 30 | learner drafts + partial assessment directory |
| 337 | `feat/laki-reader-assessment-course2-lesson30-2026-12-27` | 66 | 31 | learner drafts + partial assessment directory |
| 338 | `feat/laki-reader-assessment-course2-lesson31-2026-12-27` | 66 | 32 | learner drafts + partial assessment directory |
| 339 | `feat/laki-reader-assessment-course2-lesson32-2026-12-27` | 66 | 33 | learner drafts + partial assessment directory |
| 340 | `feat/laki-reader-assessment-course2-lesson33-2026-12-27` | 66 | 34 | learner drafts + partial assessment directory |

**Cumulative positions 121–340:** prior reconciled totals were 58 neither, 105 full-both, 30 learner-only, 17 learner-plus-partial-assessment. This batch adds 10 learner-plus-partial-assessment trees (25–34 JSON). Corrected totals: **58 neither, 105 full-both, 30 learner-only, 27 learner-plus-partial-assessment** = 220 distinct tip trees.

This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 341–350 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 341 | `feat/laki-reader-assessment-course2-lesson34-2026-12-27` | 66 | 35 | learner drafts + partial assessment directory |
| 342 | `feat/laki-reader-assessment-course2-lesson35-2026-12-27` | 66 | 36 | learner drafts + partial assessment directory |
| 343 | `feat/laki-reader-assessment-course2-lesson36-2026-12-27` | 66 | 37 | learner drafts + partial assessment directory |
| 344 | `feat/laki-reader-assessment-course2-lesson37-2026-12-27` | 66 | 38 | learner drafts + partial assessment directory |
| 345 | `feat/laki-reader-assessment-course2-lesson38-2026-12-27` | 66 | 39 | learner drafts + partial assessment directory |
| 346 | `feat/laki-reader-assessment-course2-lesson39-2026-12-27` | 66 | 40 | learner drafts + partial assessment directory |
| 347 | `feat/laki-reader-assessment-course2-lesson40-2026-12-27` | 66 | 41 | learner drafts + partial assessment directory |
| 348 | `feat/laki-reader-assessment-pilot-course1-lesson02-2026-12-27` | 66 | 2 | learner drafts + partial assessment directory |
| 349 | `feat/laki-reader-assessment-pilot-course2-lesson01-2026-12-27` | 66 | 1 | learner drafts + partial assessment directory |
| 350 | `feat/laki-reader-assessment-pilot-course2-lesson02-2026-12-27` | 66 | 3 | learner drafts + partial assessment directory |

**Cumulative positions 121–350:** prior totals were 58 neither, 105 full-both, 30 learner-only, 27 learner-plus-partial-assessment. This batch adds 10 learner-plus-partial-assessment trees (35, 36, 37, 38, 39, 40, 41, 2, 1, and 3 JSON). Corrected totals: **58 neither, 105 full-both, 30 learner-only, 37 learner-plus-partial-assessment** = 230 distinct tip trees.

This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 351–360 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 351 | `feat/laki-reader-assessment-pilot-course2-lesson03-2026-12-27` | 66 | 4 | learner drafts + partial assessment directory |
| 352 | `feat/laki-reader-assessment-pilot-course2-lesson04-2026-12-27` | 66 | 5 | learner drafts + partial assessment directory |
| 353 | `feat/laki-reader-assessment-pilot-course2-lesson05-2026-12-27` | 66 | 6 | learner drafts + partial assessment directory |
| 354 | `feat/laki-reader-assessment-pilot-course2-lesson06-2026-12-27` | 66 | 7 | learner drafts + partial assessment directory |
| 355 | `feat/laki-reader-assessment-pilot-course2-lesson07-2026-12-27` | 66 | 8 | learner drafts + partial assessment directory |
| 356 | `feat/laki-reader-assessment-pilot-course2-lesson08-2026-12-27` | 66 | 9 | learner drafts + partial assessment directory |
| 357 | `feat/laki-reader-assessment-pilot-course2-lesson09-2026-12-27` | 66 | 10 | learner drafts + partial assessment directory |
| 358 | `feat/laki-reader-assessment-pilot-course2-lesson10-2026-12-27` | 66 | 11 | learner drafts + partial assessment directory |
| 359 | `feat/laki-reader-assessment-pilot-course2-lesson11-2026-12-27` | 66 | 12 | learner drafts + partial assessment directory |
| 360 | `feat/laki-reader-assessment-pilot-course2-lesson12-2026-12-27` | 66 | 13 | learner drafts + partial assessment directory |

**Cumulative positions 121–360:** prior totals were 58 neither, 105 full-both, 30 learner-only, 37 learner-plus-partial-assessment. This batch adds 10 learner-plus-partial-assessment trees (4 through 13 JSON). Corrected totals: **58 neither, 105 full-both, 30 learner-only, 47 learner-plus-partial-assessment** = 240 distinct tip trees.

This remains a branch-tip tree scan, not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors. It does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 361–370 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 361 | `feat/laki-reader-assessment-pilot-course2-lesson13-2026-12-27` | 66 | 14 | learner drafts + partial assessment directory |
| 362 | `feat/laki-reader-assessment-pilot-course2-lesson14-2026-12-27` | 66 | 15 | learner drafts + partial assessment directory |
| 363 | `feat/laki-reader-assessment-pilot-course2-lesson15-2026-12-27` | 66 | 16 | learner drafts + partial assessment directory |
| 364 | `feat/laki-reader-assessment-pilot-course2-lesson16-2026-12-27` | 66 | 17 | learner drafts + partial assessment directory |
| 365 | `feat/laki-reader-assessment-pilot-course2-lesson17-2026-12-27` | 66 | 18 | learner drafts + partial assessment directory |
| 366 | `feat/laki-reader-assessment-pilot-course2-lesson18-2026-12-27` | 66 | 19 | learner drafts + partial assessment directory |
| 367 | `feat/laki-reader-assessment-pilot-course2-lesson19-2026-12-27` | 66 | 20 | learner drafts + partial assessment directory |
| 368 | `feat/laki-reader-assessment-pilot-course2-lesson20-2026-12-27` | 66 | 20 | learner drafts + partial assessment directory |
| 369 | `feat/laki-reader-assessments-course2-lessons20-21-2026-12-27` | 66 | 22 | learner drafts + partial assessment directory |
| 370 | `feat/laki-research-refresh-from-main-2026-11-27` | 0 | 0 | neither target directory |

**Cumulative positions 121–370:** prior totals through position 360 were 58 neither, 105 full-both, 30 learner-only, and 47 learner-plus-partial-assessment. This batch adds 1 neither tree and 9 learner-plus-partial-assessment trees (14–22 assessment JSON files). Corrected totals: **59 neither, 105 full-both, 30 learner-only, 56 learner-plus-partial-assessment** = 250 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 371–380 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 371 | `feat/laki-runtime-content-manifest-2026-12-28` | 66 | 49 | both full target directories |
| 372 | `feat/laki-runtime-contract-candidate-2026-12-28` | 66 | 49 | both full target directories |
| 373 | `feat/laki-test-only-markdown-adapter-2026-12-28` | 66 | 49 | both full target directories |
| 374 | `feat/publish-laki-course-overviews-2026-12-16` | 0 | 0 | neither target directory |
| 375 | `feat/publish-laki-course-previews-2026-12-16` | 0 | 0 | neither target directory |
| 376 | `feature/kurmanji-dengnasi-course-package-2026-11-24` | 0 | 0 | neither target directory |
| 377 | `fix/assessment-team-weblog-skip-navigation-2026-11-21` | 0 | 0 | neither target directory |
| 378 | `fix/catalog-kalhuri-course-route` | 66 | 0 | learner drafts only |
| 379 | `fix/catalog-kelhuri-course-discovery-2026-12-28` | 66 | 49 | both full target directories |
| 380 | `fix/catalog-remove-duplicate-course-panels` | 66 | 49 | both full target directories |

**Cumulative positions 121–380:** prior totals through position 370 were 59 neither, 105 full-both, 30 learner-only, and 56 learner-plus-partial-assessment. This batch adds 4 neither trees, 5 full-both trees, and 1 learner-only tree. Corrected totals: **63 neither, 110 full-both, 31 learner-only, 56 learner-plus-partial-assessment** = 260 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 381–390 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 381 | `fix/course-1-kurdish-copy-keyboard-accessibility-2026-11-21` | 0 | 0 | neither target directory |
| 382 | `fix/course-2-kurdish-terminology-2026-11-21` | 0 | 0 | neither target directory |
| 383 | `fix/course1-archived-duplicate-public-link-2026-12-27` | 66 | 0 | learner drafts only |
| 384 | `fix/course1-lesson01-minimal-pair-precision-2026-12-28` | 66 | 49 | both full target directories |
| 385 | `fix/course1-lesson02-oxford-citation-table-note-2026-12-28` | 66 | 49 | both full target directories |
| 386 | `fix/course1-lesson02-stale-vowel-placement-note-2026-12-27` | 66 | 0 | learner drafts only |
| 387 | `fix/course1-lesson02-vowel-table-position-2026-12-27` | 66 | 0 | learner drafts only |
| 388 | `fix/course1-lesson04-audio-not-blocker-2026-12-28` | 66 | 49 | both full target directories |
| 389 | `fix/course1-lesson04-record-source-form-conflict-2026-12-28` | 66 | 49 | both full target directories |
| 390 | `fix/course1-lesson04-source-onset-examples-2026-12-28` | 66 | 49 | both full target directories |

**Cumulative positions 121–390:** prior totals through position 380 were 63 neither, 110 full-both, 31 learner-only, and 56 learner-plus-partial-assessment. This batch adds 2 neither, 5 full-both, and 3 learner-only trees. Corrected totals: **65 neither, 115 full-both, 34 learner-only, 56 learner-plus-partial-assessment** = 270 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 391–400 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 391 | `fix/course1-lesson05-quiz-inline-code-2026-12-27` | 66 | 0 | learner drafts only |
| 392 | `fix/course1-lesson06-heading-sequence-2026-12-27` | 66 | 0 | learner drafts only |
| 393 | `fix/course1-lesson08-heading-sequence-2026-12-27` | 66 | 0 | learner drafts only |
| 394 | `fix/course1-lesson08-sorani-editorial-typo-2026-12-28` | 66 | 49 | both full target directories |
| 395 | `fix/course1-lesson09-kwiš-source-vowel-2026-12-28` | 66 | 49 | both full target directories |
| 396 | `fix/course1-lesson14-spi-gloss-2026-11-24` | 0 | 0 | neither target directory |
| 397 | `fix/course1-lesson19-question-gloss-2026-11-23` | 0 | 0 | neither target directory |
| 398 | `fix/course1-lessons12-26-sorani-spelling-2026-11-23` | 0 | 0 | neither target directory |
| 399 | `fix/course1-sorani-spelling-2026-11-23` | 0 | 0 | neither target directory |
| 400 | `fix/course1-spi-color-gloss-2026-11-23` | 0 | 0 | neither target directory |

**Cumulative positions 121–400:** prior totals through position 390 were 65 neither, 115 full-both, 34 learner-only, and 56 learner-plus-partial-assessment. This batch adds 5 neither, 2 full-both, and 3 learner-only trees. Corrected totals: **70 neither, 117 full-both, 37 learner-only, 56 learner-plus-partial-assessment** = 280 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 401–410 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 401 | `fix/course2-lesson01-morpheme-example-2026-11-23` | 0 | 0 | neither target directory |
| 402 | `fix/course2-lesson01-sorani-spelling-2026-11-23` | 0 | 0 | neither target directory |
| 403 | `fix/course2-lesson01-wana-suffix-etymology-2026-12-28` | 66 | 49 | both full target directories |
| 404 | `fix/course2-lesson02-ezafe-vs-reduplication-linker-2026-12-28` | 66 | 49 | both full target directories |
| 405 | `fix/course2-lesson02-noun-phrase-structure-2026-11-23` | 0 | 0 | neither target directory |
| 406 | `fix/course2-lesson02-peyvist-spelling-2026-11-23` | 0 | 0 | neither target directory |
| 407 | `fix/course2-lesson03-ezafe-table-headings-2026-11-23` | 0 | 0 | neither target directory |
| 408 | `fix/course2-lesson03-gender-number-ezafe-2026-11-23` | 0 | 0 | neither target directory |
| 409 | `fix/course2-lesson04-assessment-na-na-wording-2026-12-28` | 66 | 49 | both full target directories |
| 410 | `fix/course2-lesson04-case-ezafe-forms-2026-11-23` | 0 | 0 | neither target directory |

**Cumulative positions 121–410:** prior totals through position 400 were 70 neither, 117 full-both, 37 learner-only, and 56 learner-plus-partial-assessment. This batch adds 7 neither and 3 full-both trees. Corrected totals: **77 neither, 120 full-both, 37 learner-only, 56 learner-plus-partial-assessment** = 290 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 411–420 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 411 | `fix/course2-lesson05-ezafe-clarity-2026-11-23` | 0 | 0 | neither target directory |
| 412 | `fix/course2-lesson05-pronoun-alternation-direct-object-2026-12-28` | 66 | 49 | both full target directories |
| 413 | `fix/course2-lesson06-scope-refresh-2026-11-23` | 0 | 0 | neither target directory |
| 414 | `fix/course2-lesson07-pronouns-ergativity-2026-11-23` | 0 | 0 | neither target directory |
| 415 | `fix/course2-lesson08-har-emphatic-function-precision-2026-12-28` | 66 | 49 | both full target directories |
| 416 | `fix/course2-lesson09-aspect-gloss-2026-11-23` | 0 | 0 | neither target directory |
| 417 | `fix/course2-lesson10-nonverbal-negation-2026-11-23` | 0 | 0 | neither target directory |
| 418 | `fix/course2-lesson11-source-correction-2026-11-23` | 0 | 0 | neither target directory |
| 419 | `fix/course2-lesson12-review-classification-2026-11-23` | 0 | 0 | neither target directory |
| 420 | `fix/course2-lessons09-11-sorani-spelling-2026-11-23` | 0 | 0 | neither target directory |

**Cumulative positions 121–420:** prior totals through position 410 were 77 neither, 120 full-both, 37 learner-only, and 56 learner-plus-partial-assessment. This batch adds 8 neither and 2 full-both trees. Corrected totals: **85 neither, 122 full-both, 37 learner-only, 56 learner-plus-partial-assessment** = 300 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 421–430 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 421 | `fix/course2-sorani-spelling-2026-11-24` | 0 | 0 | neither target directory |
| 422 | `fix/dashboard-course-isolation` | 66 | 0 | learner drafts only |
| 423 | `fix/dashboard-course-summary-wording-2026-11-24` | 0 | 0 | neither target directory |
| 424 | `fix/dashboard-kurmanji-course-progress-links-2026-11-23` | 0 | 0 | neither target directory |
| 425 | `fix/dengnasi-remove-author-sources-course-page-2026-11-27` | 0 | 0 | neither target directory |
| 426 | `fix/kelhuri-avasin-course-design-2026-12-26` | 0 | 0 | neither target directory |
| 427 | `fix/kelhuri-course-avasin-brand-visual-2026-12-27` | 66 | 0 | learner drafts only |
| 428 | `fix/kelhuri-course-index-avasin-spelling-2026-12-27` | 66 | 2 | learner drafts + partial assessment directory |
| 429 | `fix/kelhuri-course-index-source-policy` | 66 | 49 | both full target directories |
| 430 | `fix/kelhuri-course-index-source-policy-2026-12-28-b` | 66 | 49 | both full target directories |

**Cumulative positions 121–430:** prior totals through position 420 were 85 neither, 122 full-both, 37 learner-only, and 56 learner-plus-partial-assessment. This batch adds 5 neither, 2 learner-only, 1 learner-plus-partial-assessment, and 2 full-both trees. Corrected totals: **90 neither, 124 full-both, 39 learner-only, 57 learner-plus-partial-assessment** = 310 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 431–440 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 431 | `fix/kelhuri-course-requested-spelling-2026-12-28` | 66 | 49 | both full target directories |
| 432 | `fix/kelhuri-course-sources-final-lessons-only` | 66 | 49 | both full target directories |
| 433 | `fix/kelhuri-course-sources-final-lessons-only-v2` | 66 | 49 | both full target directories |
| 434 | `fix/kurmanji-course-2-keyboard-accessibility-2026-11-21` | 0 | 0 | neither target directory |
| 435 | `fix/kurmanji-course-overview-keyboard-accessibility-2026-11-21` | 0 | 0 | neither target directory |
| 436 | `fix/kurmanji-course1-sync-test-content-2026-11-23` | 0 | 0 | neither target directory |
| 437 | `fix/laki-course1-assessment-parity-lessons01-06-current-main-2026-12-29` | 66 | 49 | both full target directories |
| 438 | `fix/laki-course1-assessment-parity-lessons03-05-current-main-2026-12-29` | 66 | 49 | both full target directories |
| 439 | `fix/laki-course1-assessment-parity-lessons3-5-2026-12-29` | 66 | 49 | both full target directories |
| 440 | `fix/laki-course1-assessment-parity-lessons7-8-2026-12-29` | 66 | 49 | both full target directories |

**Cumulative positions 121–440:** prior totals through position 430 were 90 neither, 124 full-both, 39 learner-only, and 57 learner-plus-partial-assessment. This batch adds 3 neither and 7 full-both trees. Corrected totals: **93 neither, 131 full-both, 39 learner-only, 57 learner-plus-partial-assessment** = 320 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 441–450 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,529 public branch refs; 647 matching branch names; 564 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 441 | `fix/laki-course1-assessment-titles-01-09` | 66 | 49 | both full target directories |
| 442 | `fix/laki-course1-evidence-notes-2026-12-27` | 66 | 0 | learner drafts only |
| 443 | `fix/laki-course1-lesson02-table5-visual-audit` | 66 | 49 | both full target directories |
| 444 | `fix/laki-course1-lesson04-pdf-text-layer-quiz-consistency-2026-12-28` | 66 | 49 | both full target directories |
| 445 | `fix/laki-course1-section-numbering-2026-12-27` | 66 | 0 | learner drafts only |
| 446 | `fix/laki-course1-supplement-count-11-2026-12-28` | 66 | 49 | both full target directories |
| 447 | `fix/laki-course1-syllabus-scope-2026-12-28` | 66 | 49 | both full target directories |
| 448 | `fix/laki-course2-36-39-section-numbering-2026-12-27` | 66 | 0 | learner drafts only |
| 449 | `fix/laki-course2-assessment-parity-lessons01-03-2026-12-29` | 66 | 49 | both full target directories |
| 450 | `fix/laki-course2-assessment-parity-lessons01-03-current-main-2026-12-29` | 66 | 49 | both full target directories |

**Cumulative positions 121–450:** prior totals through position 440 were 93 neither, 131 full-both, 39 learner-only, and 57 learner-plus-partial-assessment. This batch adds 7 full-both and 3 learner-only trees. Corrected totals: **93 neither, 138 full-both, 42 learner-only, 57 learner-plus-partial-assessment** = 330 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 451–460 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication (the snapshot has grown by one ref and one distinct tip since the prior checkpoint). Positions below are from this refreshed ordering. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 451 | `fix/laki-course2-assessment-parity-lessons19-20-2026-12-29` | 66 | 49 | both full target directories |
| 452 | `fix/laki-course2-assessment-parity-lessons30-31-current-main-2026-12-29` | 66 | 49 | both full target directories |
| 453 | `fix/laki-course2-assessment-parity-lessons34-35-current-main-2026-12-29` | 66 | 49 | both full target directories |
| 454 | `fix/laki-course2-assessment-parity-lessons36-37-current-main-2026-12-29` | 66 | 49 | both full target directories |
| 455 | `fix/laki-course2-assessment-parity-lessons39-40-2026-12-29` | 66 | 49 | both full target directories |
| 456 | `fix/laki-course2-assessment-parity-lessons39-40-clean-2026-12-29` | 66 | 49 | both full target directories |
| 457 | `fix/laki-course2-assessment-parity-lessons39-40-current-main-2026-12-29` | 66 | 49 | both full target directories |
| 458 | `fix/laki-course2-assessment-parity-lessons39-40-main-latest-2026-12-29` | 66 | 49 | both full target directories |
| 459 | `fix/laki-course2-assessment-titles-01-05` | 66 | 49 | both full target directories |
| 460 | `fix/laki-course2-assessment-titles-06-10` | 66 | 49 | both full target directories |

**Cumulative positions 121–460:** prior totals through position 450 were 93 neither, 138 full-both, 42 learner-only, and 57 learner-plus-partial-assessment. This batch adds 10 full-both trees. Corrected totals: **93 neither, 148 full-both, 42 learner-only, 57 learner-plus-partial-assessment** = 340 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 461–470 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 461 | `fix/laki-course2-assessment-titles-11-15` | 66 | 49 | both full target directories |
| 462 | `fix/laki-course2-assessment-titles-11-15-rebased` | 66 | 49 | both full target directories |
| 463 | `fix/laki-course2-assessment-titles-16-20` | 66 | 49 | both full target directories |
| 464 | `fix/laki-course2-assessment-titles-16-20-rebased` | 66 | 49 | both full target directories |
| 465 | `fix/laki-course2-assessment-titles-21-25` | 66 | 49 | both full target directories |
| 466 | `fix/laki-course2-assessment-titles-26-30` | 66 | 49 | both full target directories |
| 467 | `fix/laki-course2-assessment-titles-26-30-rebased` | 66 | 49 | both full target directories |
| 468 | `fix/laki-course2-assessment-titles-31-35` | 66 | 49 | both full target directories |
| 469 | `fix/laki-course2-assessment-titles-31-35-rebased` | 66 | 49 | both full target directories |
| 470 | `fix/laki-course2-assessment-titles-35-40` | 66 | 49 | both full target directories |

**Cumulative positions 121–470:** prior totals through position 460 were 93 neither, 148 full-both, 42 learner-only, and 57 learner-plus-partial-assessment. This batch adds 10 full-both trees. Corrected totals: **93 neither, 158 full-both, 42 learner-only, 57 learner-plus-partial-assessment** = 350 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 471–480 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 471 | `fix/laki-course2-lesson01-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 472 | `fix/laki-course2-lesson07-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 473 | `fix/laki-course2-lesson07-assessment-parity-current-main-2026-12-29` | 66 | 49 | both full target directories |
| 474 | `fix/laki-course2-lesson08-adverb-glosses-and-source-audit-2026-12-28` | 66 | 49 | both full target directories |
| 475 | `fix/laki-course2-lesson09-attributive-order-assessment-and-source-audit-2026-12-28` | 66 | 49 | both full target directories |
| 476 | `fix/laki-course2-lesson10-approximation-combination-source-note-2026-12-28` | 66 | 49 | both full target directories |
| 477 | `fix/laki-course2-lesson10-approximation-combination-source-note-pr-2026-12-28` | 66 | 49 | both full target directories |
| 478 | `fix/laki-course2-lesson14-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 479 | `fix/laki-course2-lesson14-assessment-sync-2026-12-29` | 66 | 49 | both full target directories |
| 480 | `fix/laki-course2-lesson15-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |

**Cumulative positions 121–480:** prior totals through position 470 were 93 neither, 158 full-both, 42 learner-only, and 57 learner-plus-partial-assessment. This batch adds 10 full-both trees. Corrected totals: **93 neither, 168 full-both, 42 learner-only, 57 learner-plus-partial-assessment** = 360 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 481–490 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 481 | `fix/laki-course2-lesson16-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 482 | `fix/laki-course2-lesson17-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 483 | `fix/laki-course2-lesson18-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 484 | `fix/laki-course2-lesson20-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 485 | `fix/laki-course2-lesson23-remove-duplicate-clitic-note-2026-12-28` | 66 | 49 | both full target directories |
| 486 | `fix/laki-course2-lesson25-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 487 | `fix/laki-course2-lesson26-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 488 | `fix/laki-course2-lesson27-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 489 | `fix/laki-course2-lesson28-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 490 | `fix/laki-course2-lesson29-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |

**Cumulative positions 121–490:** prior totals through position 480 were 93 neither, 168 full-both, 42 learner-only, and 57 learner-plus-partial-assessment. This batch adds 10 full-both trees. Corrected totals: **93 neither, 178 full-both, 42 learner-only, 57 learner-plus-partial-assessment** = 370 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 491–500 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 491 | `fix/laki-course2-lesson30-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 492 | `fix/laki-course2-lesson31-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 493 | `fix/laki-course2-lesson33-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 494 | `fix/laki-course2-lesson33-assessment-parity-current-main-2026-12-29` | 66 | 49 | both full target directories |
| 495 | `fix/laki-course2-lesson34-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 496 | `fix/laki-course2-lesson35-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 497 | `fix/laki-course2-lesson36-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 498 | `fix/laki-course2-lesson37-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 499 | `fix/laki-course2-lesson38-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 500 | `fix/laki-course2-lesson39-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |

**Cumulative positions 121–500:** prior totals through position 490 were 93 neither, 178 full-both, 42 learner-only, and 57 learner-plus-partial-assessment. This batch adds 10 full-both trees. Corrected totals: **93 neither, 188 full-both, 42 learner-only, 57 learner-plus-partial-assessment** = 380 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 501–510 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 501 | `fix/laki-course2-lesson40-assessment-parity-2026-12-29` | 66 | 49 | both full target directories |
| 502 | `fix/laki-curated-pages-staging-from-main-2026-12-29` | 66 | 49 | both full target directories |
| 503 | `fix/laki-lesson02-table5-final-main-2026-12-28` | 66 | 49 | both full target directories |
| 504 | `fix/laki-lesson02-table5-rebase-main-2026-12-28` | 66 | 49 | both full target directories |
| 505 | `fix/laki-lesson14-crossref-or-2026-12-27` | 66 | 49 | both full target directories |
| 506 | `fix/laki-lesson16-additive-particle-terminology-2026-12-28` | 66 | 49 | both full target directories |
| 507 | `fix/laki-lesson17-past-ending-min-environment-2026-12-28` | 66 | 49 | both full target directories |
| 508 | `fix/laki-lesson18-past-participle-example-355-2026-12-28` | 66 | 49 | both full target directories |
| 509 | `fix/laki-lesson21-example382-corpus-locator-2026-12-28` | 66 | 49 | both full target directories |
| 510 | `fix/laki-lesson28-perfect-3pl-form-2026-12-28` | 66 | 49 | both full target directories |

**Cumulative positions 121–510:** prior totals through position 500 were 93 neither, 188 full-both, 42 learner-only, and 57 learner-plus-partial-assessment. This batch adds 10 full-both trees. Corrected totals: **93 neither, 198 full-both, 42 learner-only, 57 learner-plus-partial-assessment** = 390 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 511–520 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 511 | `fix/laki-lesson29-prohibitive-paradigm-2026-12-28` | 66 | 49 | both full target directories |
| 512 | `fix/laki-lesson37-evidence-review-boundary-2026-12-28` | 66 | 49 | both full target directories |
| 513 | `fix/laki-lesson37-example301-form-2026-12-28` | 66 | 49 | both full target directories |
| 514 | `fix/laki-lesson37-example301-segmentation-2026-12-28` | 66 | 49 | both full target directories |
| 515 | `fix/laki-lesson37-review-boundary-current-main-2026-12-28` | 66 | 49 | both full target directories |
| 516 | `fix/laki-lesson37-review-boundary-v2-2026-12-28` | 66 | 49 | both full target directories |
| 517 | `fix/laki-lesson37-source-form-or` | 66 | 49 | both full target directories |
| 518 | `fix/laki-page-gate-recognition-2026-12-28` | 66 | 49 | both full target directories |
| 519 | `fix/laki-preview-markdown-tables-tasklists-2026-12-28` | 66 | 49 | both full target directories |
| 520 | `fix/laki-reader-smoke-pipefail-2026-12-27` | 66 | 0 | learner drafts only |

**Cumulative positions 121–520:** prior totals through position 510 were 93 neither, 198 full-both, 42 learner-only, and 57 learner-plus-partial-assessment. This batch adds 9 full-both and 1 learner-only tree. Corrected totals: **93 neither, 207 full-both, 43 learner-only, 57 learner-plus-partial-assessment** = 400 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 521–530 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 521 | `fix/laki-reader-smoke-pipefail-rebased-2026-12-27` | 66 | 0 | learner drafts only |
| 522 | `fix/laki-reader-smoke-regex-2026-12-27` | 66 | 0 | learner drafts only |
| 523 | `fix/laki-reader-smoke-regex-check-20261227` | 66 | 0 | learner drafts only |
| 524 | `fix/laki-reader-smoke-regex-check-20261227b` | 66 | 0 | learner drafts only |
| 525 | `fix/laki-reader-validator-archive-exclusion-2026-12-27` | 66 | 0 | learner drafts only |
| 526 | `fix/laki-smoke-extended-regex-20261227` | 66 | 0 | learner drafts only |
| 527 | `fix/laki-smoke-literal-allowlist-check-20261227` | 66 | 0 | learner drafts only |
| 528 | `fix/laki-topic20-compound-linker-evidence-2026-12-29` | 66 | 49 | both full target directories |
| 529 | `fix/learning-course-count-20261227` | 66 | 0 | learner drafts only |
| 530 | `fix/learning-course-two-description-2026-12-27` | 66 | 48 | learner drafts + partial assessment |

**Cumulative positions 121–530:** prior totals through position 520 were 93 neither, 207 full-both, 43 learner-only, and 57 learner-plus-partial-assessment. This batch adds 1 full-both, 8 learner-only, and 1 learner-plus-partial-assessment tree. Corrected totals: **93 neither, 208 full-both, 51 learner-only, 58 learner-plus-partial-assessment** = 410 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 531–540 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 531 | `fix/learning-page-kurmanji-course-links-2026-11-23` | 0 | 0 | neither |
| 532 | `fix/live-smoke-block-public-laki-assessments-2026-12-30` | 66 | 49 | both full target directories |
| 533 | `fix/live-smoke-learning-course-count-20261227` | 66 | 0 | learner drafts only |
| 534 | `fix/live-smoke-learning-course-count-v2` | 66 | 1 | learner drafts + partial assessment |
| 535 | `fix/live-smoke-probe-laki-reader-20261227` | 66 | 0 | learner drafts only |
| 536 | `fix/pause-dengnasi-course-redesign-2026-11-24` | 0 | 0 | neither |
| 537 | `fix/remove-course2-progress-link-homepage-2026-11-24` | 0 | 0 | neither |
| 538 | `fix/remove-duplicate-course2-progress-home-link-2026-11-24` | 0 | 0 | neither |
| 539 | `fix/revert-course1-seed-scope-2026-11-23` | 0 | 0 | neither |
| 540 | `fix/show-dengnasi-course-dashboard-card-2026-11-27` | 0 | 0 | neither |

**Cumulative positions 121–540:** prior totals through position 530 were 93 neither, 208 full-both, 51 learner-only, and 58 learner-plus-partial-assessment. This batch adds 6 neither, 1 full-both, 2 learner-only, and 1 learner-plus-partial-assessment tree. Corrected totals: **99 neither, 209 full-both, 53 learner-only, 59 learner-plus-partial-assessment** = 420 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 541–550 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 541 | `fix/supabase-bootstrap-schema-course-count-2026-12-27` | 66 | 49 | both full target directories |
| 542 | `improve/laki-course1-corpus-source-and-audio-independent-review-2026-12-28` | 66 | 49 | both full target directories |
| 543 | `improve/laki-course2-lesson06-gloss-segmentation-2026-12-28` | 66 | 49 | both full target directories |
| 544 | `improve/laki-lesson28-reconstructed-paradigms-2026-12-28` | 66 | 49 | both full target directories |
| 545 | `kurmanji-courses` | 0 | 0 | neither |
| 546 | `publish/course2-progress-page-2026-11-23` | 0 | 0 | neither |
| 547 | `qa/laki-manifest-assessment-validator-2026-12-28` | 66 | 49 | both full target directories |
| 548 | `qa/laki-runtime-contract-consistency-2026-12-28` | 66 | 49 | both full target directories |
| 549 | `release/laki-course1-lesson01-catalog-alignment-2026-12-27` | 66 | 0 | learner drafts only |
| 550 | `release/laki-course2-learner-refinements-2026-12-27` | 66 | 0 | learner drafts only |

**Cumulative positions 121–550:** prior totals through position 540 were 99 neither, 209 full-both, 53 learner-only, and 59 learner-plus-partial-assessment. This batch adds 2 neither, 6 full-both, and 2 learner-only trees. Corrected totals: **101 neither, 215 full-both, 55 learner-only, 59 learner-plus-partial-assessment** = 430 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Incremental public-ref tree scan — positions 551–560 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 10 recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 551 | `release/laki-sorani-content-2026-12-26` | 66 | 0 | neither |
| 552 | `review/c2-course12-consolidated-matrix-2026-11-23` | 0 | 0 | neither |
| 553 | `review/c2-course12-matrix-source-status-refresh-2026-11-23` | 0 | 0 | neither |
| 554 | `review/laki-course1-supplement-classification-2026-12-28` | 66 | 49 | both full target directories |
| 555 | `security/disable-client-side-laki-scoring-2026-12-28` | 66 | 49 | both full target directories |
| 556 | `security/laki-assessment-answer-key-exposure-audit-2026-12-28` | 66 | 49 | both full target directories |
| 557 | `security/laki-assessment-grading-material-audit-2026-12-28` | 66 | 49 | both full target directories |
| 558 | `security/laki-sanitize-public-learner-drafts-2026-12-30` | 66 | 49 | both full target directories |
| 559 | `security/stage-pages-without-laki-assessments-2026-12-29` | 66 | 49 | both full target directories |
| 560 | `test/laki-assessment-schema-integrity-2026-12-29` | 66 | 49 | both full target directories |

**Cumulative positions 121–560:** prior totals through position 550 were 101 neither, 215 full-both, 55 learner-only, and 59 learner-plus-partial-assessment. This batch adds 2 neither, 7 full-both, and 1 learner-only tree. Corrected totals: **103 neither, 222 full-both, 56 learner-only, 59 learner-plus-partial-assessment** = 440 inspected distinct tip trees.

This is a branch-tip tree scan only; it is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors, and does not prove erasure. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Final public-ref tree scan — positions 561–565 (2026-12-30)

Fresh read-only branch-ref snapshot: 2,530 public branch refs; 648 matching branch names; 565 distinct matching tip SHAs after deduplication. All 5 remaining recursive trees fetched successfully; none was truncated.

| Position | Branch ref | Learner drafts | Assessment JSON | Classification |
|---:|---|---:|---:|---|
| 561 | test/laki-inline-markup-fidelity-2026-12-28 | 66 | 49 | both full target directories |
| 562 | test/laki-learner-draft-readiness-2026-12-28 | 66 | 49 | both full target directories |
| 563 | test/laki-preview-structural-fidelity-2026-12-28 | 66 | 49 | both full target directories |
| 564 | test/laki-shell-runtime-contract-2026-12-28 | 66 | 49 | both full target directories |
| 565 | work/laki-course-completion-2026-12-21 | 68 | 0 | learner drafts only |

**Final cumulative positions 121–565:** prior totals through position 560 were 103 neither, 222 full-both, 56 learner-only, and 59 learner-plus-partial-assessment. This batch adds 4 full-both and 1 learner-only tree. Final totals: **103 neither, 226 full-both, 57 learner-only, 59 learner-plus-partial-assessment** = 445 inspected distinct tip trees.

Position 565 is a notable outlier: it contains 68 Markdown files in laki/learner-drafts/ and no laki/assessments/*.json; the other four contain 66 learner drafts and 49 assessment JSON files each. These counts describe branch-tip tree contents only, not whether all files are current, safe, deployed, or historically reachable.

This completes the 565-entry deduplicated branch-tip list generated from the current API response. It is not a complete scan of every commit reachable from all refs, forks, tags, caches, or external mirrors; the refs endpoint's pagination behavior was previously observed to be unreliable, so it is not an authoritative exhaustive ref manifest. No erasure claim. No refs, branches, tags, source files, repository visibility, Git history, Pages settings, Supabase objects, or learner data were changed by this scan.


## Follow-up CI remediation checkpoint — PR #708 (2026-12-30)

PR #708 (`security/laki-sanitize-public-learner-drafts-2026-12-30`) remains Draft/open/unmerged. Latest head: `415f3ff48f19905000daa085408f255117442a80`. All five checks passed at this head: Laki content manifest, lesson navigation, pathway integration, test-only runtime preview, and curated Pages staging.

Repairs made on the PR branch only:
- Corrected escaped Bash line continuations in the staging workflow.
- Removed an invalid assertion that pre-filter source marker count must be zero; the field is audit context, while the sanitizer fails closed if any configured marker remains in its generated learner copies.
- Restored the Avasin closing attribution on 18 learner drafts whose last line was a task after answer-key removal; restored the learner-status disclosure in Course 2 Lesson 36.
- Added the explicit Lesson 37 statement that WAV/native-speaker review is not a general completion or publication prerequisite.
- Clarified CI success text to say that all 66 sanitized learner copies, not the pre-filter sources, contain zero configured answer-key markers.

Latest test-only preview reports 49/49 numbered lesson drafts ready, 49 protected HTML shells, 49 linked assessments, and 244 assessment questions. It explicitly reports `runtimeRegistration=false` and `databaseWrites=false`; this is not production activation.

Latest staging artifact: `curated-pages-candidate-without-laki-assessments-52708372321`, ID `18222549716`, 706,514 bytes, SHA-256 `9d16432b70071dbd2e6848791499e36e7baf2c4221ff3271188e316ead561c4a`, expires 2027-01-06. Audit reports 49 assessment JSON files in source and 0 in candidate; `deployment=not_performed`; `pages_settings=unchanged`. The artifact includes the reader only; this PR's reader currently points to raw GitHub `main` Markdown, so sanitized source would only be served after merge. PR #704 has a separate same-origin reader + sanitized-copy workflow, and PR #707 expects same-origin fetching in live smoke; coordinate these before merging to avoid incompatible reader/workflow versions.

Unresolved blockers: 49 assessment JSON files and historical Git copies remain publicly reachable; public source/history exposure is not remediated by the staging artifact. PR #708 does not rewrite history, remove assessment JSON, change repository visibility, deploy Pages, alter Pages settings, modify Supabase, or activate learner courses. Supabase production/test migration-history drift and missing Laki runtime course/lesson registrations remain separate blockers.


## Curated Pages candidate expanded answer-marker verification — PR #710 (2026-12-30)

PR #710 remains Draft/open/unmerged against `main`, latest verified head `990ba70614cd5d53ce9b54f7b1f6a3bd8a3861a7`, mergeable at last read. Four workflows passed at this head: curated Pages staging, Avasin Laki pathway integration, lesson navigation, and test-only runtime preview.

A prior independent inspection found an inline answer-option disclosure (`وەڵامی C`) in a learner-facing status/audit line that was outside the original marker set. The sanitizer, regression test, and artifact marker scan were extended to redact/detect explicit answer-option labels. The regenerated staging artifact was downloaded and inspected:

- Artifact: `curated-pages-candidate-without-laki-assessments-52712531673`, ID `18224307786`
- 296 archive entries
- 66 non-empty learner Markdown copies
- 0 assessment JSON files in the candidate
- 0 configured and expanded answer-key/option marker hits in the 66 copies
- Reader uses same-origin learner-draft fetching; no raw GitHub URL in the reader
- SHA-256: `169865d52acf2bc4036196f3242774b7944d17e7def0625539a7c6ae070e7afb`

This is a finite marker-based artifact audit, not a proof against every possible semantic disclosure. The source audit still reports 66 answer-bearing originals in public repository/history and 49 assessment JSON files in public source. The artifact is `deployment=not_performed`; `pages_settings=unchanged`. No PR merge, Pages deployment/settings change, repository visibility change, Git history rewrite, Supabase write, or learner-record change was performed.

The expanded audit finding and artifact hash were logged in PR #710 comment 8215111568. This checkpoint is archival evidence only and does not change the remaining source/history exposure or production course activation blockers.


## Course-page to sanitized-reader route reconciliation — PR #710 (2026-12-30)

Read-only route audit at PR #710 head `990ba70614cd5d53ce9b54f7b1f6a3bd8a3861a7` compared both course landing pages, the 66-file learner-draft directory, and the reader's filename allowlist.

- Course 1 page: 20 reader links.
- Course 2 page: 45 reader links.
- Total: 65 unique learner-facing routes; every linked filename exists in the source draft directory, with no missing or duplicate links.
- All 65 linked filenames pass the reader's course-specific allowlist.
- The 66th Markdown file is `Course1_Letter_Grapheme_Sound_and_Phoneme_Learner_Draft_2026-12-22.md`. It is explicitly marked `[ئەرشیڤ]` and says its shared content was merged into Course 1 Lesson 01; the reader allowlist intentionally excludes this archived duplicate. Therefore the 65-route/66-file difference is explained, not a missing learner lesson.
- Reader fetches only same-origin `learner-drafts/` copies and contains no `raw.githubusercontent.com` fetch.

File blob SHAs at the audited head:
- `laki-course-1.html`: `791eb4ed222c0168e1237660fb36f83796a9b24b`
- `laki-course-2.html`: `ade3f4a88bfd52d1ff417f9a4670d0cafcb61ccf`
- `laki/reader.html`: `833ca381da427cbdf699f02ce475784945e34db4`

This resolves the reader-route count discrepancy only. It does not establish linguistic approval, public-source/history remediation, Pages deployment, database registration, enrollment/progression activation, or scored-assessment safety. PR #710 remains Draft/unmerged; no deployment or database write was performed.


## Bold answer-option sanitizer regression and CI checkpoint — PR #710 (2026-12-30)

A targeted review found a sanitizer edge case: standalone bold answer options (for example `**A) ...**` or bold numbered choices) could be misclassified as a new bold section boundary and terminate removal of an answer-key block. The sanitizer now recognizes bold option-label lines and keeps dropping them while an answer-key block is active. Added a regression test covering both Markdown heading-based and bold-heading-based answer blocks, while asserting that the next learner task/teacher note is preserved.

At PR #710 head `94518e87d5a013a4fbe3edc4daa35869e00385fa`:
- Sanitizer regression suite: 18 tests passed.
- Four GitHub Actions workflows passed: curated Pages staging, Laki pathway integration, lesson navigation, and test-only runtime preview.
- Staging run: `52714885347`; job `163145907769` completed successfully.
- Artifact: `curated-pages-candidate-without-laki-assessments-52714885347`, ID `18224474218`, 1,064,681 bytes; created 2026-12-30T08:47:49Z; expires 2027-01-06T08:47:47Z.
- Uploaded ZIP SHA-256: `9152ed202da13ddf687b8aa72e2018407f892f9b0d2ec3d5e934682b4e830ead`.
- Build log confirms 66 sanitized learner copies, zero configured key markers in generated copies, 49 source assessment JSON files, and successful public route checks.
- Source exposure audit still counts 66 answer-bearing source drafts; 49 assessment JSON remain in public source/history. The staging artifact excludes assessment JSON and is not deployed.

PR #710 remains Draft/open/unmerged. `deployment=not_performed`; `pages_settings=unchanged`. This regression fix and staging success do not remediate public source/history exposure, do not make scored assessments safe, and do not activate Laki course enrollment/progression in Supabase. No production database write, Pages deployment/settings change, repository visibility change, or history rewrite was performed.


## Refreshed PR #710 CI and curated artifact audit — head 94518e8 (2026-12-30)

PR #710 was refreshed after the earlier route reconciliation. Latest read-only PR metadata: open, Draft, unmerged, base `main`, head `94518e87d5a013a4fbe3edc4daa35869e00385fa`, mergeable at time of check.

All four pull-request workflows completed successfully at this head:
- Validate lesson navigation — run 52714885312
- Validate Avasin Laki pathway integration — run 52714885346
- Stage curated GitHub Pages without Laki assessment keys — run 52714885347
- Validate Laki test-only runtime preview — run 52714885317

Downloaded and independently inspected the newest curated Pages staging artifact:
- Artifact: `curated-pages-candidate-without-laki-assessments-52714885347`
- Artifact ID: `18224474218`
- Size: 1,064,681 bytes
- SHA-256: `9152ed202da13ddf687b8aa72e2018407f892f9b0d2ec3d5e934682b4e830ead`
- ZIP entries: 296
- Sanitized learner Markdown copies: 66
- Laki assessment JSON files in candidate: 0
- Expanded answer-key marker hits in the 66 copies: 0
- Reader uses same-origin `learner-drafts/` fetch; no raw GitHub URL in reader.
- Embedded security audit reports `source_assessment_json_count=49`, `source_answer_key_exposure_count=66`, `deployment=not_performed`, and `pages_settings=unchanged`.

The artifact's zero-marker result is limited to the configured/expanded marker patterns and is not a guarantee against every semantic disclosure. It is staging-only. The 66 source drafts and 49 assessment JSON files remain exposed in the public source/history; no Pages deployment or settings change was performed.

The landing-page and reader blob SHAs remain unchanged from the earlier route audit:
- Course 1 page: `791eb4ed222c0168e1237660fb36f83796a9b24b`
- Course 2 page: `ade3f4a88bfd52d1ff417f9a4670d0cafcb61ccf`
- Reader: `833ca381da427cbdf699f02ce475784945e34db4`

No merge, source-history rewrite, repository visibility change, Supabase write, learner registration, or production activation was performed.


## Refreshed test-only Laki runtime preview and assessment security audit — PR #710 (2026-12-30)

At PR #710 head `94518e87d5a013a4fbe3edc4daa35869e00385fa`, the test-only runtime preview workflow completed successfully (run 52714885317). Its artifact was downloaded and independently inspected:
- Artifact: `laki-test-only-preview-52714885317`
- Artifact ID: `18226525058`
- SHA-256: `492875e0d81da0041cb67524f14407afa9b7b72346ca91ecc4a702e0564179d7`
- 9 Course 1 lessons + 40 Course 2 lessons = 49 preview records.
- 49 assessment files linked; 244 assessment questions.
- Structural source-to-HTML fidelity audit: 49/49 passed, 0 failed. The audit explicitly scopes itself to structural fidelity, not linguistic review.
- The preview reports `test_only_preview_not_database_import`.
- Protected-shell preview: 49/49 shells generated, but `runtimeRegistration=false` and `databaseWrites=false`.

Assessment security audit in the same artifact:
- 49 public assessment JSON files contain 244 answer-key fields and 244 grading-explanation fields.
- Generated learner HTML structural answer-key leaks: 0 detected by the audit.
- `scoredQuizSafeToDeploy=false`; `assessmentRuntime=not_integrated`.
- Required before scored quizzes: remove answer keys from public source and reachable history, store them in a server-only service/schema, implement server-side scoring with authenticated enrollment checks, and test authorization/RLS/abuse limits and synthetic end-to-end flows.

This confirms successful test-only rendering and structural preservation, not correctness of Laki linguistic analysis, human academic approval, production registration, enrollment/progression activation, or safe scored assessment release. No database import/write or production deployment occurred.


## Critical correction: inline answer keys in test-only runtime preview — PR #710 (2026-12-30)

A deeper inspection of the downloaded test-only preview artifact `laki-test-only-preview-52714885317` (artifact ID `18226525058`, SHA-256 `492875e0d81da0041cb67524f14407afa9b7b72346ca91ecc4a702e0564179d7`) found that the previous security audit was incomplete.

- The preview contains 49 `content_html` records.
- 39/49 records contain learner-visible answer-key text or answer explanations in the rendered HTML.
- Breakdown: all 9 Course 1 lessons and 30 of 40 Course 2 lessons.
- Marker scan found 71 answer-key heading markers, 43 explicit “correct answer” markers, and 56 inline answer-label markers across the generated HTML.
- The previous audit only searched for JSON-like structure tokens (`correctOption`, `"questions"`, `"explanation"`) and therefore reported zero despite the visible text. That zero finding is withdrawn and superseded by this correction.

This artifact is test-only, carries `test_only_preview_not_database_import`, and was not deployed or imported. Nevertheless, its `content_html` is not safe for learner delivery or database import.

### Remediation pushed, validation pending

A fail-closed fix was pushed to the existing draft PR #710 branch:
- Head: `18d4ed59ecd4d23787e34958836b8d2c26aac58a`
- Runtime preview builder now applies the shared learner-draft sanitizer before Markdown-to-HTML rendering and records the sanitized-source hash.
- Structural fidelity audit now compares the sanitized learner source with rendered HTML.
- Assessment security audit now checks rendered learner-visible text markers as well as JSON-like structure markers.
- Regression tests now reject inline answer text and scan all 49 built preview lessons.

At the time of this archive entry, GitHub Actions had not yet reported a workflow run for the new head; validation remains pending. Do not treat the fix as passed until CI runs and a fresh artifact is independently inspected.

No production database import, deployment, merge, repository visibility change, Git-history rewrite, or source-key remediation was performed. The 66 public learner-draft originals and 49 public assessment JSON files remain a separate source/history exposure issue.


## Follow-up state after sanitizer fix push — PR #710 head b330351 (2026-12-30)

The draft PR #710 branch now points to `b33035143e3719a82ea26aa7e2353eef7c2fcb6d`. This includes the five-file remediation commit `cc05eec0e1451f1a20d931f16c9d8003e1a2c324`, a follow-up scan correction `18d4ed59ecd4d23787e34958836b8d2c26aac58a`, and a documentation clarification commit `b33035143e3719a82ea26aa7e2353eef7c2fcb6d`.

The PR remains open, Draft, unmerged, and based on `main`. At the latest check, GitHub Actions had not produced any workflow run for the new head; the only reported check was the Supabase Preview check, completed as `skipped`. Therefore:
- The sanitizer-before-render change is committed but NOT CI-validated.
- No new runtime preview artifact exists for the fixed builder.
- The previous artifact `18226525058` remains a known-bad test-only artifact and must not be imported or deployed.
- The fix is pending until CI is actually triggered, all tests pass, and a fresh artifact is independently scanned for visible answer text.

No deployment, merge, database import, or source/history remediation was performed.


## Sanitized runtime preview revalidated on latest main — PR #713 (2026-12-30)

A new draft PR was created from the latest `main` to avoid the one-commit migration drift that made the earlier PR #710 branch unmergeable. PR: https://github.com/avasinim/zanztkurd/pull/713

- PR #713 head: `5e845a5beea7f8f4f3aea32c831520ac6f6a632c`; base `main` at `333984f73cf9fad31883d1b699dedff2fbec5931`.
- Changes: shared sanitizer runs before Markdown-to-HTML preview rendering; provenance records raw-source and sanitized-source SHA-256 plus sanitizer version; fidelity audit compares sanitized source; security audit scans rendered text as well as structural markers; regression tests cover inline Sorani answer-key text and all 49 preview records.
- GitHub Actions:
  * Validate Laki test-only runtime preview — run `52716863766`, success.
  * Validate Avasin Laki pathway integration — run `52716861308`, success.
  * Validate lesson navigation — run `52716861316`, success.
- Downloaded preview artifact: `laki-test-only-preview-52716863766`, artifact ID `18226577854`, size 307,254 bytes, SHA-256 `0c7d93cc691959d41f03aea0c0a97785e1b811ea084cec991ce1f8590b47c22b`, created `2026-12-30T09:00:53Z`, expires `2027-01-06T09:00:53Z`.
- Independently inspected ZIP: 56 entries; 49 preview lesson records; course counts 9 + 40; 49/49 structural fidelity pass; zero answer-key marker hits in visible rendered HTML; zero answer-key structure leaks; zero answer-key text leaks.
- Provenance comparison: all 49 lessons have `sourceSha256 == learnerSourceSha256`; sanitizer version 1 made zero edits to the already-cleaned Markdown sources in this latest `main` tree.
- Security report: `publicRepositoryAssessmentFiles=0`, `publicSourceContainsAnswerKeys=false`, `historicalGitExposure=not_purged_or_verified`, `scoredQuizSafeToDeploy=false`, and `assessmentRuntime=disabled_public_keys_retired_server_scoring_not_implemented`.

This is a test-only preview, not production import or course activation. Structural fidelity is not linguistic/academic approval. The PR remains Draft and unmerged. No database writes or Pages deployment occurred. Historical Git exposure, forks/caches/clones, server-side scoring, course registry IDs, and 49 production lesson mappings remain unresolved.


## Refreshed Supabase registration and migration inventory — Laki activation gate (2026-12-30)

Read-only checks were run against the active production project `zanztkurd` (`hjpmorabqdhuchpnowiw`) and test project `zanztkurd-kurmanji-test` (`juwsjljbdwyncicybwoq`). Both report `ACTIVE_HEALTHY`.

### Live course registry / lesson-content join

The same read-only query was run in both projects:

```sql
select c.id, c.title, c.total_lessons,
       count(lc.lesson_key) as registered_lesson_content_rows
from public.courses c
left join public.lesson_content lc on lc.course_id = c.id
group by c.id, c.title, c.total_lessons
order by c.title;
```

- No Laki course row exists in either production or test.
- No Laki lesson-content row exists in either project.
- Production currently has six course rows. The Kelhuri course row has 20 expected lessons but 0 joined `lesson_content` rows; this is separate from Laki and is not counted as Laki activation.
- Test currently has six course rows; its listed lesson-content rows belong to the existing Kurmanji courses. No Laki registry or lesson rows appear.
- Therefore the 49 Laki lesson previews are not registered or available through the production learner progression system.

### Remote migration inventory

- Production: 65 applied migration records; latest `20261226124934 enable_kelhuri_grammar_progress`.
- Test: 38 applied migration records; latest `20261226112821 grant_lesson_prefix_helper_to_authenticated`.
- Shared migration names: 17; all 17 have different version IDs between production and test.
- Production-only migration names: 48; test-only migration names: 21.
- No migration name containing `laki` appears in either remote history.

These are remote migration-history facts, not proof of SQL equivalence or an instruction to repair the histories. Given the existing history drift and unresolved source provenance, do not apply a Laki migration, run `db push`, use migration repair, or perform direct DDL until the original migration provenance and environment-specific schema differences are reconciled.

No database objects, course rows, lesson-content rows, enrollments, or learner progress records were changed by this audit.


## Current branch-tip comparison after assessment retirement — PR #710 vs #713 (2026-12-30)

Recursive Git tree checks were performed for both current PR head commits; both trees were untruncated.

| Ref | Learner Markdown files | Public assessment JSON |
|---|---:|---:|
| PR #710 head `b33035143e3719a82ea26aa7e2353eef7c2fcb6d` | 66 | 49 |
| PR #713 head `5e845a5beea7f8f4f3aea32c831520ac6f6a632c` | 66 | 0 |

PR #713 is based on the latest `main` tree after public assessment JSON retirement. PR #710 still has the old public assessment JSON in its branch-tip tree. PR #713's clean current tree does not mean historical Git exposure has been removed: its parent history still descends from earlier commits where the answer keys existed. The old PR #710 branch is not merged and should not be used as a deployment source.


## Latest-main PR #713 rebase, CI, and fresh artifact inspection — 2026-12-30

PR #713 was updated with a merge commit that includes the latest `main` change `bac0b9414d39dc01b134bf3c468a10b05279b879` while retaining the five preview-sanitization files. The PR branch is now based on the latest `main` with no commits behind it.

- PR #713 head: `8b0d9f5fc3e0a7323a68de8ed0afc91e905ee573`
- Branch: `fix/laki-preview-sanitize-main-2026-12-30`
- Base: `main` at `bac0b9414d39dc01b134bf3c468a10b05279b879`
- Compare: ahead 6, behind 0.
- PR remains Draft, open, and unmerged. GitHub REST API reports `mergeable=true`, `mergeable_state=clean`.

### CI at the rebased head

All three required workflows completed successfully:
- Runtime preview: run `52717882720`
- Laki pathway integration: run `52717882734`
- Lesson navigation: run `52717882644`

The Supabase Preview check is `skipped`; no Supabase deployment or migration was attempted.

### Fresh runtime artifact

- Artifact: `laki-test-only-preview-52717882720`
- Artifact ID: `18226452648`
- Size: 307,246 bytes
- SHA-256: `0cd328bb014c64133ccd771d4e4d4c25bcefc119e282fe722487f9a560f3cfaa`
- Created: `2026-12-30T09:07:18Z`; expires: `2027-01-06T09:07:17Z`.
- ZIP independently inspected: 56 entries.
- Preview: 49 lesson records (9 Course 1 + 40 Course 2).
- Structural fidelity: 49/49 pass, 0 fail; scope explicitly excludes linguistic review.
- Rendered learner HTML: zero configured answer-key text markers and zero answer-key structure markers across all 49 lessons.
- Sanitizer provenance: all 49 records carry sanitizer version 1; all 49 raw-source hashes equal sanitized-source hashes, meaning no edits were required to the already-clean current-main Markdown sources.
- Public assessment JSON source count: 0.
- Security report: current public source answer-key marker count 0; historical Git exposure remains `not_purged_or_verified`; `scoredQuizSafeToDeploy=false`; assessment runtime remains disabled and server-side scoring is not implemented.
- Protected shell preview: 49 files, `runtimeRegistration=false`, `databaseWrites=false`, `test_only_protected_shell_preview_not_deployed`.

This independently confirms the preview sanitation fix remains effective after rebasing onto latest main. It does NOT mean production course registration, learner enrollment/progression, or scored assessment runtime is active. No database write, Pages deployment, PR merge, repository visibility change, or history rewrite was performed.


## PR #713 moved from Draft to Ready for Review — 2026-12-30

After the latest-main rebase, all three required CI workflows passed and the fresh preview artifact was independently inspected. PR #713 was then marked Ready for Review (not merged).

- PR: https://github.com/avasinim/zanztkurd/pull/713
- Head remains `8b0d9f5fc3e0a7323a68de8ed0afc91e905ee573`
- Base remains `main` at `bac0b9414d39dc01b134bf3c468a10b05279b879`
- State: open; Draft: false; merged: false; mergeable: true.

This transition requests review only. It does not merge code, deploy Pages, import course content, or change Supabase.
