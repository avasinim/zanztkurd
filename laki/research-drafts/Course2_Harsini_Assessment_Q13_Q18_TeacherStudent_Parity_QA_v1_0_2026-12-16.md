# Course 2 — Harsini word-formation assessment Q13–Q18 teacher/student parity QA

**Date:** 2026-12-16  
**Status:** document parity and answer-key alignment audit; teacher/research only; Harsin-only; publication HOLD.  
**Primary source:** Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, Chapter 4 §§4.1–4.3, pp.213–225.  
**Artifacts compared:**
- `Harsini_Word_Formation_Assessment_Bank_v1_0_2026-12-09.md`
- `Harsini_Word_Formation_Assessment_Student_Copy_v1_0_2026-12-09.md`
- `Harsini_Word_Formation_Lesson_Draft_v4_11_2026-12-09.md`
- `Harsini_Word_Formation_Glossary_Consolidated_v1_5_2026-12-09.md`
- Existing source verification and derivation QA notes.

**Required credit:** گردەکۆ و کۆکردنەوە: سابیر ژاکاو

## 1. Finding

**A bounded artifact-completeness mismatch was found and repaired.**

The student copy contained all 18 question prompts (Q1–Q12 plus the six-item Derivation appendix Q13–Q18). The teacher bank contained the full Q1–Q12 prompts and the answer-key table for Q13–Q18, but it did not contain the corresponding Q13–Q18 question stems and options. This made the teacher bank incomplete as a standalone assessment source, even though its answer key already existed.

The first twelve question stems and A–D options were compared programmatically between the teacher bank and student copy: **12/12 exact match**. No change was made to Q1–Q12.

## 2. Repair

Added a teacher-facing section to the assessment bank containing the full Q13–Q18 prompts, all A–D options, the keyed correct answer, and a concise rationale for each. The existing Q13–Q18 answer-key table was retained and renumbered as section 10; it remains a compact key/reference.

The six added teacher prompts were compared against the student copy:
- Q13 `-man`: C
- Q14 `-sān`: D
- Q15 `-(i)ssān`: A
- Q16 `-dā(n)`: B
- Q17 `-wāna/-wānik`: C
- Q18 source classification of the listed agent-noun versus action-noun forms: D

All six prompt texts and A–D option sets now match the student copy. The answer keys and rationales match the existing teacher answer-key table.

## 3. Scoring and coverage check

- Q1–Q8: 8 points total (1 point each).
- Q9–Q12: 12 points total (3 points each).
- Q13–Q18: 6 points total (1 point each).
- Total: **26 points across 18 questions**.

The student copy and teacher bank both state the 26-point total. The six-question appendix is explicitly marked as supplementary Derivation coverage; it does not replace Q1–Q12.

## 4. Morphological evidence safeguards retained

- Q13 and Q14 test the recorded functions/examples of `-man` and `-sān`; the key explicitly prohibits inferring general productivity from a single example.
- Q15 preserves the source's `-(i)ssān` form and the printed seasonal examples.
- Q16 distinguishes the source's stated container-noun function of `-dā(n)` from the single cited example; no productivity claim is inferred.
- Q17 retains the distinct `kilik → kilkawāna` ‘ring’ and `mil → milwānik` ‘necklace’ pair as bounded examples.
- Q18 distinguishes the source's labels for the listed forms (-kar, -dar, -xwar as agent-noun forms; -gīrān, -banān as action-noun forms) from the analysis of whole lexical compounds containing them. In §4.1, the source first describes -ar/-ān as forming agent and action nouns from present stems, then lists these resulting forms as elements that commonly enter further suffixation and/or composition. The revised wording therefore avoids overcalling all five items simple derivational suffixes.

No new Laki form, segmentation, paradigm, etymology, productivity claim, or learner-facing Laki prose was created.

## 5. Evidence and release limits

This was a document-level parity and key audit, not a fresh page-image or corpus audit. The questions remain based on Harsini of Harsin as documented by Belelli; they must not be generalized to all Laki varieties.

No independent Laki expert/teacher review, learner pilot, item-difficulty analysis, reliability estimate, or psychometric validation was performed. The assessment remains a draft and is not approved for formal learner testing. V4.11 remains Sorani teacher/research prose; the glossary remains a pre-draft index/checklist.

No canonical lesson ID, learner release, `lessons/index.json` entry, production-data change, deployment, merge, or change to `main` was made. PR #144 remains Draft/open/unmerged. Publication HOLD remains.



## 7. Follow-up correction — live key and student-copy leakage check (2026-12-16)

A fresh read-back of the current teacher bank and student copy found that the earlier compact key list in this QA record was stale. The live teacher-bank key table is the controlling key and reads:

| Item | Current teacher key |
|---|---|
| Q13 | C |
| Q14 | D |
| Q15 | A |
| Q16 | B |
| Q17 | C |
| Q18 | D |

The six teacher-bank answer labels and the correct option contents were checked against the student stems/options. The student copy had also inadvertently retained an answer label and rationale after Q15, Q16 and Q18. Those three answer/rationale blocks have now been removed from the student copy; the question stems and A–D options remain unchanged. A read-back check confirms that the student copy contains no inline `وەڵامی ڕاست` or `هۆکار:` answer-key blocks. The teacher bank retains its answer key and rationales.

This supersedes the stale Q13–Q18 key list in §2 above. The previously reported exact option-text parity remains the intended control; the removal was limited to answer disclosure, not question wording or options. No learner pilot or psychometric validation is implied.

## 8. Academic source

Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. Bamberg Studies in Kurdish Linguistics 2. University of Bamberg Press. Chapter 4 §§4.1–4.3, pp.213–225. DOI: https://doi.org/10.20378/irb-51703.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**
