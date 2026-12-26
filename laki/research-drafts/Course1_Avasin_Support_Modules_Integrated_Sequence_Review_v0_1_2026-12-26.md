# Course 1 Avasin Support Modules — Integrated Sequence Review v0.1

**Date:** 2026-12-26  
**Branch:** `work/laki-course-completion-2026-12-21`  
**Status:** editorial review; not an approved syllabus or publication manifest.

## 1. Scope checked

Four current unnumbered support modules were fetched from the work branch:

| Module | Current blob SHA | Distinct instructional job |
|---|---|---|
| Writing systems and Avasin project orthography | `3101a3713300638a480258b08a84f78d0c20e4` | Distinguish writing system, orthography, scientific transcription, source form and project proposal |
| Word boundaries, spacing and half-space | `71c6dc841b2ba4aacf1ce9be61d693f2bb1c730d` | Distinguish morphological, clitic and written-word boundaries; apply project spacing policy |
| Punctuation and editorial conventions | `ae3cdaa705e8e7238e5c54130393543d7ade5cd8` | Apply punctuation and spacing around punctuation in ordinary editorial prose; preserve punctuation in source data |
| Text composition, revision and editorial checklist | `e30f03c1e2dd5b3ee9b717a599715bbaa97c6684` | Plan, draft, revise and record changes; coordinate the other editorial checks |

The current sequence is a set of support modules, not a verified historical sequence of numbered Laki lessons.

## 2. Boundary decisions

1. **Writing systems module is foundational.** It owns the distinction between source form, scientific transcription and Avasin project rendering. Other modules should refer to this distinction rather than re-explain it.
2. **Word-boundary module owns spacing decisions.** It distinguishes morphological and clitic analysis from orthographic word boundaries. It does not infer a Laki-wide half-space rule.
3. **Punctuation module owns punctuation marks and their local spacing.** Its examples are Sorani editorial examples, not Laki linguistic evidence. General spacing around punctuation should be cross-referenced to the punctuation module, not treated as evidence for compound or clitic boundaries.
4. **Composition module is the integration layer.** It owns purpose, audience, organization, revision and change log. It should route technical questions to the relevant support module rather than restate all rules.

## 3. Overlap and editorial risks

- Punctuation and word-boundary modules both discuss spacing. This is acceptable only if the scope remains explicit: punctuation-adjacent spaces belong to punctuation; word/compound/clitic segmentation belongs to the boundary module.
- Composition checklist mentions spacing, punctuation, half-space and word/clitic boundaries. This is an integration checklist, not a second authority for those decisions.
- Writing-systems and boundary modules both warn against treating source transcription as learner orthography. Keep one common principle, with a cross-reference.
- The four modules contain project-specific proposals. None establishes a Laki-wide standard or replaces target-variety speaker/teacher validation.

## 4. New applied activity

The composition module now includes a five-scenario integrated exercise that routes issues to the correct support module. It uses no new Laki forms and assesses source preservation, distinction between linguistic analysis and editorial policy, and uncertainty handling.

Updated learner draft:
`laki/learner-drafts/Course1_Text_Composition_Revision_and_Editorial_Checklist_Avasin_Learner_Draft_2026-12-22.md`

New blob SHA: `614bb9ea59e6bc1d5a48cadd007f652f6f47dc45`; commit: `f750eefd7f9cd7a7e60bc6b69bbcef2192d488bb`.

## 5. Release and next work

**Current status (2026-12-26):** These modules remain unnumbered support drafts, not an approved numbered syllabus. Their learner-facing explanations are in Sorani; speaker approval and audio checks are not general prerequisites for completing that prose. Before formal publication, the project owner still needs to approve their scope and the proposed Avasin editorial policy, and the files need RTL/Unicode, mobile, print and accessibility QA. Teacher/speaker review applies only to specific Laki forms or linguistic claims that actually require it. These modules do not establish a Laki-wide orthographic standard.

Next safe task: run a consistency pass over the four support modules for repeated rules, cross-reference targets, section order and footer placement, then record the owner-approved relationship of these support modules to the two courses.

No Laki-wide linguistic rule, new lexical form, historical lesson number, catalogue change, `main` change or live deployment was made.
## 6. Cross-module consistency pass and applied corrections

A second pass checked the four source modules' current headings, numbered-section sequences, footer placement, Unicode replacement characters, triple-yeh scan, declared module scope and syllabus-position metadata.

**Structural findings before correction**
- All four modules had sequential numbered headings.
- All four had one occurrence of the requested Sabir Zhakaw footer phrase.
- No triple-yeh sequence or U+FFFD replacement character was detected in the four checked files.
- The punctuation module had its closing footer before its final applied exercise (section 10); it has now been moved to the actual end.
- The punctuation and composition modules stated specific letter-coded syllabus placements (K/L and B/F/G/J/K). The historical course sequence and those letter mappings have not been independently established in the current evidence set. Those placement lines have therefore been removed rather than presented as confirmed curriculum structure.

**Corrected files**
- Punctuation module: `laki/learner-drafts/Course1_Punctuation_and_Editorial_Conventions_Avasin_Learner_Draft_2026-12-22.md`; new blob SHA `fd5a2efd4cd279fda54964d618f51b48331a602b`; commit `2c8f3d22475ced663bb62c877d49aa08140e225a`.
- Composition module: `laki/learner-drafts/Course1_Text_Composition_Revision_and_Editorial_Checklist_Avasin_Learner_Draft_2026-12-22.md`; new blob SHA `77b6a8dd661a8ccd0bf2fa539fb30370f2c6bb91`; commit `ed25a32d0a5aba863f847d168299afd49d639dcb`.

**Interpretation:** Removing the unverified syllabus labels does not remove lesson content. It prevents proposed support modules from appearing to have a confirmed historical place in the official course sequence. The four modules remain unnumbered support drafts. No Laki form, linguistic rule, or official lesson number was added.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## ٨. نوێکردنەوەی دۆخ — 2026-12-26

- کاری کۆتایی و کلیلی وەڵام بۆ مۆدیولی سیستەمی نووسین و مۆدیولی سنووری وشە/نیم‌مەودا زیاد کرا.
- مۆدیولی خاڵبەندی پێشتر ئەرکی کرداری و rubric ـی هەبوو؛ مۆدیولی نووسینی دەقیش ئەرکی کۆتایی و چالاکیی یەکخراوی هەبوو.
- هەموو چوار مۆدیول ڕاهێنان و تاقیکردنەوە و کاری کۆتایییان هەیە؛ کاری کۆتایییان بە دەقی سۆرانییە و هیچ فۆرمی نوێی لەکی دروست ناکەن.
- پەسەندی قسەکەری هەرسین و گوێگرتن لە WAV مەرجی گشتیی تەواوکردنی دەقی سۆرانی نین. پشکنینیان تەنیا بۆ بانگەشە و فۆرمی لەکیی دیاریکراوی پێویست بە بەڵگە ماوەتەوە.
- ئەم چوار مۆدیولە هێشتا بێ‌ژمارەن؛ ژمارەدانان و پەیوەندییان بە سیلابسی فەرمی بێ بڕیاری خاوەن پڕۆژە ناگۆڕدرێت.
