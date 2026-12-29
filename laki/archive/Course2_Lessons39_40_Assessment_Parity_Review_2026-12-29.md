# Laki Course 2 Lessons 39–40 Assessment Parity Review — 2026-12-29

## Purpose and scope

This note records the review boundary for PR #692. The change is an assessment-to-learner-quiz parity alignment, not a new linguistic source correction and not approval to activate scored assessments.

PR: https://github.com/avasinim/zanztkurd/pull/686

Files changed by the PR:
- `laki/assessments/Course2_Lesson39_Harsini_Definite_Suffix_vs_Clitic_A_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson40_Harsini_Indefinite_Suffixes_E_I_IK_Learner_Draft_2026-12-22.json`

## Lesson 39

The revised five-item assessment was compared with the learner-facing Lesson 39 draft on the PR base branch.

Parity findings:
- Q1 tests the learner draft's core distinction: nominal definiteness `-a/-ka` versus clitic `=a`.
- Q2 tests the `-ka` form after a noun ending in /ā/.
- Q3 preserves the two different glosses in example (32): `IND` and `DRCT`.
- Q4 tests the stress distinction stated in the learner draft.
- Q5 explicitly prevents the false generalization that every written `a` is the definite marker; the explanation retains the learner draft's distinct `IND`, `DRCT`, and `COP.PRS.3SG` functions.

The answer references and explanations are consistent with the learner-facing short quiz and lesson text inspected for this review. **No separate Lesson 39 source-crosscheck archive was found in the repository tree during this review.** Therefore this review records quiz parity only; it does not claim an independent re-verification of all linguistic claims against Belelli's publication or corpus.

## Lesson 40

The revised five-item assessment was compared with the learner-facing Lesson 40 draft. Its prompts and options preserve the distinctions in the draft:
- `-e` and `-ī` as the two recorded indefinite forms;
- the non-absolute distribution of `-īk` before a following element;
- `=a` in example (47) as `COP.PRS.3SG`, distinct from `-īk`;
- the position of `-e` at the end of the noun phrase in example (49);
- the limit on generalizing Harsin evidence to all Laki varieties.

The existing archive `Course2_Lesson40_Harsini_Indefinite_Suffixes_Source_Crosscheck_2026-12-29.md` records the source review and validates the five answer keys used in the earlier assessment version. The current PR changes the learner-facing wording/options and answer-key alignment; this parity review does not replace that source review.

## Validation boundary

- Both assessment JSON files contain five questions with sequential IDs and valid answer references.
- PR CI at head `4b409d8ab74fad649fae14e61aa8920afc615f8a`: all five checks completed successfully at the time of review.
- This note does not authorize or perform scored-assessment activation, runtime changes, publication of answer keys to learner pages, database changes, Supabase changes, or student-data operations.
- Keep PR #692 Draft until the independent Lesson 39 source-validation gap is resolved or explicitly accepted.

## Conclusion

PR #692 should be classified as **assessment-to-learner-quiz parity alignment**. Lesson 40 has a separate source-crosscheck record; Lesson 39's source claims were checked here for consistency with the learner draft, but no independent Lesson 39 source-crosscheck artifact was present. Do not describe this PR as a fresh source correction or full linguistic re-audit.
