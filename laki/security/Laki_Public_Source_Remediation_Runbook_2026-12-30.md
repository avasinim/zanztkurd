# Laki Public Source Remediation Runbook

Date: 2026-12-30  
Status: current-tree remediation merged and live-smoke-verified; historical Git exposure remains unresolved.

## 1. Current verified state

- The current `main` tree contains **zero** `laki/assessments/*.json` files and the course manifest has no `assessmentFile` links.
- Live dashboard smoke run #381 verified that all 49 retired assessment URLs return HTTP 404. The Laki reader and all 12 Kelhuri orthography and 20 Kelhuri grammar lesson pages returned HTTP 200.
- The 66 learner-draft Markdown sources are sanitized. The current security audit checks both the manifest-linked source files and the learner-draft directory; the publication pipeline also sanitizes before HTML preview rendering and rejects visible-text or structural answer-key leakage.
- PR #715 moved the public Laki reader to same-origin learner documents. Live reader smoke #78 verified four sample learner documents load from the same origin. The curated staging artifact contained 66 sanitized learner copies, zero assessment JSON, and zero configured answer-key markers.
- PR #713 added sanitizer-before-render and sanitized-source fidelity checks. Its post-merge CI passed: 49 previews, zero public assessment JSON, zero structural answer-key leaks, and `scoredQuizSafeToDeploy=false`. Historical Git exposure remains `not_purged_or_verified`.
- PR #717 added the visible-text leak count to the concise CI audit output. The full audit already fails closed if text markers are detected.
- Follow-up PR #718 removes compact answer summaries from 10 current Course 2 learner-draft Markdown files (lessons 21–30), redacts answer-option details from 10 course source-crosscheck notes (lessons 8, 17–19, 23–25, 27–29) and five related public audit/closeout records (including Lesson 10, the Course 1 inventory, Course 2 closeout, consolidated archive, and Appendix 773). It expands sanitizer/publication-audit detection to compact numbered sequences, indexed answer values, and answer-verdict lines. Questions/options remain; answer summaries are not learner content.
- PR #718 CI passed on head `e6f30f93607833fdbc25fb9ce63502d1f3b243b3`; all seven post-merge push workflows passed. Runtime-preview artifact #18230710140 (306,994 bytes): 49 source-only previews, zero public assessment JSON, zero structural/text answer-key leaks, and `scoredQuizSafeToDeploy=false`. Curated Pages candidate #18229312169 (1,064,126 bytes) is a CI artifact only; staging did not deploy.
- Live dashboard smoke #391 verified dashboard, student dashboard, learning page, lesson catalog, Laki reader, and all 12 Kelhuri orthography plus 20 Kelhuri grammar lesson routes returned HTTP 200; all 49 retired assessment URLs returned HTTP 404. Laki reader smoke #79 confirmed 20 Course 1 + 45 Course 2 links and four sample same-origin learner documents. These are route-level live checks, not proof of scored-assessment activation.
- A redundant PR #719 was closed because its branch was based on an older divergent commit; the same remediation had already merged in #718. Its branch/history were not deleted.
- The old 49 assessment versions are retired for scored use. PR #712 proposed 49 public JSON files with 244 unscored prompts/options and no answer-key fields, but it was not merged because publishing them would reintroduce public assessment JSON endpoints.
- Nine teacher/research answer-key or assessment-bank files were found in the diff of PR #144. None of those nine files are present in current `main`; PR #144 was closed with a security warning. Its public PR diff and branch/history were not erased.
- PR #151 was closed after a full review of all 98 changed files. Two word-formation lesson drafts contain explicit five-item quiz answer keys (four A/B keys plus a guidance answer), and the associated QA file confirms the key. Several other teacher-preparation files mention future answer-key preparation only; those planning notes are not actual answer keys. The PR's public diff/branch/history remain accessible unless separately remediated.

## 2. Immediate publication controls

1. Keep all Laki scored assessments disabled.
2. Keep the public reader on sanitized same-origin learner copies only; never load assessment JSON or grade in the browser.
3. Keep test-only preview artifacts separate from deployment and database import. A successful CI artifact is not evidence that a runtime or scored assessment was activated.
4. Do not treat zero markers in the current tree or a preview artifact as proof that Git history, pull-request diffs, forks, caches, or clones are clean.
5. Keep new answer keys, grading explanations, and scoring logic out of public Git, static assets, downloadable artifacts, and client-readable database rows.
6. PR #151 is closed. Do not reopen or merge its 98-file branch as-is: it contains two answer-key-bearing word-formation drafts and needs a fresh, sanitized, rights-reviewed replacement if any material is later selected for publication.

## 3. Current-tree remediation completed

The following non-history-rewriting changes are merged:

1. Retired all 49 public assessment JSON files and removed manifest assessment links.
2. Sanitized the 66 learner-draft Markdown sources while preserving learner-facing prose and prompts.
3. Added regression tests for answer-section removal and preservation of rubrics/teacher notes where appropriate.
4. Served sanitized learner documents from same-origin Pages paths and updated live smoke tests.
5. Sanitized source Markdown before HTML preview rendering; compare rendered HTML with sanitized source, not raw answer-bearing source.
6. Added publication-security checks for both structured answer-key fields and visible text markers in learner HTML.
7. Corrected course-page disclosures so practice is explicitly unscored and scored assessment is disabled.
8. Preserved the evidence-bounded Course 2 pathway archive: 40 learner drafts are mapped generally to 24 proposed topics; neither count is a formally approved syllabus.

A normal deletion or sanitized replacement commit improves the current tree only. It does not erase older commits, forks, cached commit URLs, or pull-request references.

## 4. Git-history remediation preflight (not authorized/executed)

History rewriting is a separate high-impact operation. No force-push, mirror rewrite, branch deletion, or ref cleanup has been executed. Before any such operation:

1. Freeze new changes to affected Laki paths and inventory every branch, tag, pull-request ref, and other ref that reaches affected content.
2. Refresh the full PR/ref inventory. The 21 older assessment JSON PRs have been closed with warnings; additional PRs #144, #148, #704, #705, #707, #708, #709, #710, and #712 were also closed as superseded or security-held. Their closure does not erase their diffs or branches.
3. Complete a fork inventory. The prior GitHub connector attempt to enumerate forks failed, so fork count and fork owners are unknown. Do not assume there are no forks.
4. Create and verify a mirror backup outside the working repository. Run `git-filter-repo` only in a disposable mirror clone, first as a dry-run/review exercise; record first changed commits and all changed refs.
5. Choose the exact content-removal method only after the full inventory. Removing whole paths from all history and re-adding sanitized learner files is one possible approach, but it can remove historical lesson versions and must be reviewed against every renamed/moved path and teacher-key location.
6. Verify all branches and writable refs after rewriting; inspect the changed-ref list and confirm no unrelated project history was lost.
7. Coordinate re-cloning/rebasing with collaborators. Old clones must not merge or push tainted history back.
8. Only after separate explicit owner approval may a mirror force-push be attempted. Do not disable branch protections or update refs as part of routine remediation.
9. After any approved rewrite, assess whether GitHub Support can remove cached commit views or pull-request references. Support eligibility is not guaranteed for ordinary educational answer keys; do not promise full erasure.
10. Recheck forks, cached commit URLs, old PRs, and all public refs after the operation. Record residual exposure honestly.

GitHub's official guidance warns that rewriting changes commit hashes, can invalidate signatures and PR diffs, risks losing collaborators' work, and does not by itself remove copies in forks, clones, cached views, or PR references. See: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

## 5. Scored-assessment reactivation gate

Do not reactivate scored testing until all conditions are met:

- New assessment items are authored from reviewed lesson content; retire the existing compromised 49 versions permanently for scored use.
- Answer keys and grading explanations are stored server-only.
- Scoring is performed server-side using verified user identity and enrollment/lesson authorization.
- The browser cannot submit authoritative score/pass/user IDs or directly write result rows.
- Tests cover unauthenticated, unenrolled, cross-user, malformed, duplicate/replay, retired-version, and answer-leak cases.
- A security-matched staging end-to-end test passes and the public artifact/source audits show no key leakage.
- Confirm the deployed Edge Function JWT verification mode and authorization behavior before implementation; CORS/origin checks alone are not authentication.

## 6. Explicit non-actions and remaining limitations

This runbook records the state after the PR closures and merges above. It does not authorize or perform any future force-push, mirror rewrite, branch deletion, branch-protection change, repository-visibility change, Pages settings change, deployment configuration change, Supabase migration, production database write, student-data operation, or credential change. Each high-impact operation requires its own explicit approval and checkpoint.

Current residual limitations:
- Git history and public PR diffs may still contain previously exposed answer keys or teacher material.
- Forks, caches, and clones have not been inventoried or purged.
- PR #151 is closed and unmerged; its 98-file public diff contains two confirmed word-formation answer-key drafts. The branch and historical commits remain public; closure is not erasure.
- No scored assessment is active; server-side scoring has not been implemented.


## 7. Compact-key remediation closeout — 2026-12-30

- PR #718 merged as `04a442d80284ead98c0793ffcbce43eb85120451`. Ten Course 2 learner-draft files had compact answer summaries removed; ten public source-crosscheck archive files had explicit option/key values or answer verdicts redacted. Learner questions and options remain.
- The sanitizer and publication audit now detect compact numbered option sequences, indexed answer values, and answer-verdict lines. The audit scans all top-level Markdown files in `laki/archive/` as well as manifest sources, learner drafts, and generated HTML.
- All PR checks passed. Post-merge workflows passed: manifest, navigation, pathway, runtime preview, noindex, live dashboard smoke #52724720133, Laki reader smoke #52724720169, and Pages build/deployment #52724718239.
- Live dashboard smoke verified all 49 retired assessment URLs return HTTP 404. Laki reader smoke verified same-origin source paths and sample learner documents. Pages deployment completed; this is not evidence of scored quiz activation.
- Current-tree checks do not erase older Git commits, PR diffs, branches, forks, caches, or clones. Those remain unresolved and require a separate approved history/ref remediation plan.


## 8. Open-PR key-leak review — 2026-12-30

- A follow-up open-PR inventory found PR #596. Its source-crosscheck archive diff disclosed five explicit assessment option keys/verdicts. PR #596 was commented and closed unmerged; its public diff/branch/commits remain accessible and are not erased by closure. No key material from that diff was merged to current main.
- Reviewed open Laki PRs #98 and #111: their research appendix/page diffs had no answer-key markers. PR #706 (activation audit) and #653 (Course 1 pathway archive) also had no answer-key values in their reviewed diffs. They remain open in their existing states and unmerged; this is not approval to activate Laki runtime.
- PR #719 was a duplicate compact-key-remediation proposal superseded by merged PR #718; it is closed and unmerged.
- Remaining historical exposure includes closed PR diffs/branches and any forks, caches, clones, or historical Git refs. No ref deletion, history rewrite, or force-push was performed.
