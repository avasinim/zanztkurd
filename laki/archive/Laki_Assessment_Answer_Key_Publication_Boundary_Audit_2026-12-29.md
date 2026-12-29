# Laki assessment answer-key publication boundary audit

**Date:** 2026-12-29  
**Repository baseline:** `a89b70594d2a7e1bc85f3fab8d91ed7969bc18cc`  
**Scope:** Public repository exposure, current learner reader, existing Pages staging workflow, and proposed PR #641.  
**Status:** Security review only; no deployment, repository visibility change, history rewrite, database change, or quiz activation.

## Executive finding

The repository is **public**. The 49 Laki assessment JSON files under `laki/assessments/` are therefore publicly reachable from the repository and its raw-file endpoints. The assessment source contains answer-key fields and grading explanations. Removing these files from a GitHub Pages build does not make them private.

The current Laki reader does not load assessment JSON or render scored questions. It displays a notice that scored assessments are temporarily inactive. The existing runtime-preview security audit also explicitly reports that the source assessment material remains public and that scored quizzes are not safe to deploy.

## Findings

1. **Public source exposure — confirmed.** Repository metadata reports `private=false` and `visibility=public`. The source tree contains 49 assessment JSON files.
2. **Assessment material — confirmed by source audit contract.** `scripts/audit_laki_assessment_publication_security.py` counts answer-key and explanation fields in the public source and labels the result `security_review_only_not_scored_quiz_ready`. Its required remediation includes moving keys out of the public repository and into a server-only service.
3. **Learner reader — currently inactive for scoring.** `laki/reader.html` fetches learner Markdown, renders it, and displays an explanatory notice that scored testing is disabled. It does not fetch assessment JSON.
4. **Existing Pages staging workflow — useful artifact control only.** `.github/workflows/stage-pages-without-laki-assessments.yml` creates a non-deployed artifact without the assessment directory. This is a staging check, not a privacy boundary for the public Git repository.
5. **PR #641 — defense in depth, not remediation.** The proposed manual deployment removes `laki/assessments/` from the Pages artifact and verifies the 49 corresponding Pages URLs return 404. Its own description acknowledges that public Git history/raw-file access remains. It also requires Pages to be configured to use GitHub Actions before it can deploy. Therefore it must not be described as making the answer keys private.

## Decision

- Keep scored Laki assessments inactive.
- Do not claim that a Pages-only exclusion protects answer keys while the repository remains public.
- Treat PR #641 only as a possible additional Pages-artifact hardening measure; it is not sufficient to authorize scored quiz activation.
- No production setting or Pages source configuration was changed as part of this audit.

## Required security path before scored quiz activation

1. Move correct answers and grading explanations to a server-only store that is not shipped to browsers or present in public source.
2. Remove the answer-key material from the public repository and address reachable Git history. Merely deleting current files is insufficient while old commits remain reachable.
3. Implement authenticated, server-side answer validation and scoring, with enrollment/authorization checks and appropriate abuse controls.
4. Send browsers only learner-safe prompts and options; never send correct answers or grading explanations to client code.
5. Add tests proving that unauthenticated users cannot retrieve keys, browser bundles contain no keys, scoring occurs server-side, and protected endpoints enforce authorization.
6. Re-run a full publication and history audit before enabling any scored assessment.

## Explicit limitations

- This audit reviewed repository visibility, the assessment security audit script, the Laki reader, the Pages staging workflow, and the proposed PR #641 diff.
- It did not download and manually inspect all 49 assessment JSON payloads or exhaustively scan every Git object and historical commit for duplicate copies of answer keys.
- No repository visibility, history, Pages configuration, database, student data, or assessment runtime was changed.
