# Laki Runtime Security Advisor Recheck and Activation Blockers — 2026-12-31

## Scope
Read-only recheck of the existing Laki course activation gate after the pathway PR branch was synchronized with the latest `main`. No schema, data, grants, Auth settings, migration history, deployment, or learner state was changed.

## GitHub branch and validation
- PR: `#847`, draft.
- Merge commit synchronizing latest `main`: `a9b84c09b32274f594f00e0718aaa71292318faf`.
- At synchronization, compare reported 35 commits ahead and 0 behind; GitHub reported mergeable.
- The branch's SQL migration directory contains 37 files with 37 unique 14-digit versions. The duplicate `20261123230000` was resolved on the PR branch by moving the Course 2 ezafe-heading migration to `20261123230100`. The new version was checked against both live migration ledgers and was absent from each.
- All seven GitHub Actions workflows completed successfully on merge commit `a9b84c09b32274f594f00e0718aaa71292318faf`:
  - Validate Supabase bootstrap schema
  - Stage curated GitHub Pages without Laki assessment keys
  - Validate Avasin Laki pathway integration
  - Laki Course 1 and 2 pathway regression
  - Validate Laki test-only runtime preview
  - Validate Laki content manifest
  - Validate lesson navigation
- Supabase Preview check is separate and was skipped because the Git branch is not associated with a Supabase Branch. The GitHub Actions test-only runtime preview is not a live database deployment.

## Live security advisor recheck
Supabase Security Advisors were queried read-only on both projects at 2026-12-31.

### Test project `juwsjljbdwyncicybwoq`
- 7 authenticated-callable SECURITY DEFINER function warnings.
- 1 Auth warning: leaked-password protection is disabled.

### Production project `hjpmorabqdhuchpnowiw`
- 11 authenticated-callable SECURITY DEFINER function warnings.
- 1 Auth warning: leaked-password protection is disabled.

The warnings identify exposed RPC functions callable by the authenticated role. They are not, by themselves, proof of an authorization bypass. Existing function bodies and authorization checks must be reviewed individually. The Test and Production projects differ in schema and RPC security mode; do not bulk-change function grants or security modes as part of Laki activation. The existing Laki runtime design preserves these environment-specific differences.

Remediation guidance:
- SECURITY DEFINER callable-function lint: https://supabase.com/docs/guides/database/database-linter?lint=0029_authenticated_security_definer_function_executable
- Leaked-password protection: https://supabase.com/docs/guides/auth/password-security#password-strength-and-leaked-password-protection

## Laki activation state
The live projects still have no `laki-course-1` or `laki-course-2` course rows, Laki lesson-content rows, enrollments, or lesson-progress rows. The reader and completion RPCs do not yet recognize the proposed Laki course IDs.

Candidate runtime contract remains:
- Course 1: `laki-course-1`, 9 numbered lesson keys.
- Course 2: `laki-course-2`, 40 current draft lesson keys.
- Course 1 and Course 2 keys are disjoint.
- Scoring and answer-key delivery remain disabled.

## Stop conditions before activation
1. Obtain authoritative schema-only exports/snapshots and migration artifacts for Test and Production. The current migration-ledger comparison is only a version/name comparison; it does not prove SQL body or schema equivalence.
2. Reconcile each environment independently, preserving the Test INVOKER wrapper/private DEFINER implementation and Production function security modes.
3. Prepare and review a Test-only migration with a unique version, then run the synthetic authorization/progress acceptance matrix.
4. Only after Test passes, prepare a separate Production migration based on Production's own schema and obtain explicit approval before applying it.
5. Keep merge to `main`, Pages deployment, course content import, and any learner-data write behind their respective explicit release approvals.

## Actions explicitly not performed
- No migration or SQL write.
- No course registration or Laki content import.
- No enrollment or progress changes.
- No GRANT/REVOKE or Auth configuration change.
- No merge of PR #847 into `main`.
- No Production Pages deployment.
- No claim that either Laki course is live or activated.

## Conclusion
The pathway branch now passes all seven GitHub Actions workflows and has a unique local migration-version sequence. Runtime activation remains blocked by the missing authoritative per-environment schema/migration provenance and unexecuted Test acceptance matrix. The two courses are not yet live in Supabase.

## Follow-up after upstream main advanced
After the initial synchronization commit, `main` received one additional commit changing a single orthography-page wording line. The branch was synchronized again without force-push:
- New upstream `main` head: `27f071d78b46995be3b3e62b07599a611e5ce5d2`.
- Follow-up merge commit: `bc05b2fed6e5188eef356f0f5ad887ba95a8c59d`.
- Compare after the merge: 38 commits ahead, 0 behind; GitHub subsequently reported mergeable.
- The latest merge commit has its own PR checks. At the time of this note, several were successful and the remaining validation jobs were still running; Supabase Preview was skipped because there is no linked Supabase Branch. Do not treat the earlier seven-workflow success on `a9b84c09` as a result for this newer head.

## Latest live Laki row/function recheck
A read-only query against both Test and Production reconfirmed:
- Laki course rows: 0.
- Laki lesson-content rows: 0.
- Laki enrollments: 0.
- Laki progress rows: 0.
- The current reader and completion function definitions do not contain the candidate `laki-course-` IDs.
This confirms that the two Laki courses are still not registered in either live database.

## Latest upstream migration collision recheck
A later read-only tree comparison found that the current `main` branch again contains two migration files with version `20261123230000`:
- `20261123230000_enforce_lesson_completion_prefix.sql`
- `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`

The PR branch retains the repaired, unique sequence:
- `20261123230000_enforce_lesson_completion_prefix.sql`
- `20261123230100_fix_course2_lesson03_ezafe_table_headings.sql`

Both trees contain 37 migration files. Main has 36 unique versions; the PR branch has 37. The renamed file content is preserved on the PR branch. Because blindly synchronizing the current main tree would reintroduce the duplicate version, the branch has deliberately not been advanced to that latest main commit. Current GitHub compare shows the PR branch one commit behind, while GitHub reports the PR as mergeable. Resolve this migration-path collision deliberately during PR review; do not accept a merge result that restores duplicate versions.
