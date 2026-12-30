# Laki Public Source Remediation Runbook

Date: 2026-12-30  
Status: planning only; no source-tree cleanup or Git-history rewrite has been executed.

## 1. Confirmed exposure

- The public repository currently contains 49 `laki/assessments/*.json` files with `correctOption` and grading `explanation` fields. Earlier audits counted 245 correct-option values and 245 grading explanations.
- The publication sanitizer reports configured answer-key markers in all 66 files under `laki/learner-drafts/`.
- GitHub code search on `main` found explicit Sorani `وەڵام:` answer lines in 21 learner-draft files. These are answer-bearing lesson-source passages, not merely metadata.
- Nine separate teacher/research key files were previously identified under `laki/research-drafts/`; these need separate classification and must not be copied into learner-facing publication.
- The latest staging candidate removes the assessment JSON directory and creates 66 sanitized learner copies, but the public source tree and historical commits remain exposed.

## 2. Immediate publication controls (non-destructive)

1. Keep all Laki scored assessments disabled.
2. Keep the public reader on sanitized same-origin learner copies only; never load assessment JSON or grade in the browser.
3. Keep the Pages candidate as a no-deploy artifact until source remediation and publication review are complete.
4. Do not treat a zero-marker candidate artifact as proof that the Git repository or its history is private.
5. Keep new answer keys, grading explanations, and scoring logic out of public Git, static assets, downloadable artifacts, and client-readable database rows.

## 3. Current-tree content remediation

This phase can be prepared as ordinary reviewed commits, without rewriting history:

1. Preserve all learner-facing teaching content while removing answer-only blocks from the 66 learner-draft source files. Keep prompts and blank exercise templates where they are pedagogically useful.
2. Review every source-to-sanitized diff; do not rely solely on regex or marker counts. Reject any output that removes teaching prose, source examples, or learner instructions unnecessarily.
3. Remove the 49 compromised public assessment JSON files from the current public source tree after recording their inventory. Do not reuse the existing question wording/options for a scored release.
4. Keep teacher/research answer-key files in a non-public location; do not move them into another public repository or static directory.
5. Retain the source/provenance record without reproducing answer content. Add CI checks for answer labels, key fields, answer-section headings, and accidental answer-table values.

A normal deletion or sanitized replacement commit improves the current tree only. It does not erase older commits, forks, cached commit URLs, or pull-request references.

## 4. Git-history remediation preflight (not authorized/executed)

History rewriting is a separate high-impact operation. Before any force-push:

1. Freeze new changes to affected Laki paths and inventory every branch, tag, pull-request ref, and other ref that reaches affected content.
2. Resolve or deliberately close affected open pull requests, preserve their review records where possible, and record the impact list. Earlier inventory identified 21 open Draft PRs touching Laki assessment JSON; the full current PR/ref inventory must be refreshed at execution time.
3. Complete a fork inventory. The prior GitHub connector attempt to enumerate forks failed, so fork count and fork owners are unknown. Do not assume there are no forks.
4. Create and verify a mirror backup outside the working repository. Run `git-filter-repo` only in a disposable mirror clone, first as a dry-run/review exercise; record first changed commits and all changed refs.
5. Choose the exact content-removal method only after the full inventory. Removing whole paths from all history and re-adding sanitized learner files is one possible approach, but it can remove historical lesson versions and must be reviewed against every renamed/moved path and teacher-key location.
6. Verify all branches and writable refs after rewriting; inspect the changed-ref list and confirm no unrelated project history was lost.
7. Coordinate re-cloning/rebasing with collaborators. Old clones must not merge or push tainted history back.
8. Only after an explicit separate owner approval may a mirror force-push be attempted. Do not disable branch protections or update refs as part of this planning PR.
9. After any approved rewrite, assess whether GitHub Support can remove cached commit views or pull-request references. Support eligibility is not guaranteed for assessment answers that are not credentials or personal data; do not promise full erasure.
10. Recheck forks, cached commit URLs, old PRs, and all public refs after the operation. Record residual exposure honestly.

GitHub's official guidance warns that rewriting changes commit hashes, can invalidate signatures and PR diffs, risks losing collaborators' work, and does not by itself remove copies in forks, clones, cached views, or PR references. See: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

## 5. Scored-assessment reactivation gate

Do not reactivate scored testing until all conditions are met:

- New assessment items are authored from reviewed lesson content; retire the existing compromised 49 versions.
- Answer keys and grading explanations are stored server-only.
- Scoring is performed server-side using verified user identity and enrollment/lesson authorization.
- The browser cannot submit authoritative score/pass/user IDs or directly write result rows.
- Tests cover unauthenticated, unenrolled, cross-user, malformed, duplicate/replay, retired-version, and answer-leak cases.
- A security-matched staging end-to-end test passes and the public artifact/source audits show no key leakage.

## 6. Explicitly out of scope

This runbook does not authorize or perform a force-push, mirror rewrite, branch-protection change, PR closure, repository-visibility change, Pages settings change, deployment, Supabase migration, production database write, student-data operation, or credential change. Each high-impact operation requires its own explicit approval and checkpoint.
