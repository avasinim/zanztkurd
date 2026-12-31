# Course 1 — Curriculum Gap Analysis and Completion Pathway
Date: 2026-12-31
Branch: audit/laki-course1-topic20-24-review-2026-12-30
Status: PROPOSED CURRICULUM MAP — NOT A FORMAL APPROVAL OR RUNTIME RELEASE

## Executive finding

The current nine numbered learner drafts are a Harsin-focused phonetics/phonology sequence. They are useful foundations, but they do not by themselves teach a complete introductory Laki writing course. The repository already contains eleven supplementary drafts that address writing systems, project orthography, grapheme evidence, sound-writing correspondence, word boundaries/half-space, punctuation, composition/revision, compounds, evidence-based reading/writing, and a capstone. These are mostly Sorani-language instructional/methodological materials. They do not establish a community-approved Laki alphabet or a standardized Laki orthography.

The course can be completed as a Sorani-taught, evidence-based introduction to (a) documented Harsin sound structure and (b) the Avasin project's explicitly provisional writing/editorial conventions. It must not be marketed as a standardized orthography for all Laki varieties.

## A. Existing numbered sequence (retain as a clearly labelled phonology foundation)

| Existing lesson | Actual subject | Recommended role |
|---|---|---|
| 01 | Sound, letter, phoneme | Foundation |
| 02 | Harsin vowel system | Harsin phonology unit |
| 03 | Harsin consonant system | Harsin phonology unit |
| 04 | Harsin syllable structure | Harsin phonology unit |
| 05 | Harsin short /i/ deletion | Harsin phonology unit |
| 06 | Harsin vowel coalescence | Harsin phonology unit |
| 07 | Harsin /n/ insertion/retention | Harsin phonology unit |
| 08 | Harsin stress | Harsin phonology unit |
| 09 | Harsin /t/ and /a/ in imperative/clitic contexts | Harsin morphophonology case study |

These should not be retitled as a general Laki orthography alphabet course. The evidence is primarily Belelli's Harsin variety and must retain that scope.

## B. Existing supplementary drafts — proposed learner pathway

This is a proposed instructional ordering of existing files, not approval of their numbering as historical or official lesson numbers.

| Sequence | Existing draft | Learning role | Editorial gate |
|---:|---|---|---|
| A | Intro: Language Variety and Research Method | Distinguish variety, geography, corpus, source type and evidence limits | Keep Harsin and Kouhdasht evidence separate |
| B | Writing Systems and Avasin Project Orthography | Distinguish script, orthography, transcription and internal project convention | Clearly label Avasin rules as provisional project conventions |
| C | Proposed Topic 06: Grapheme Evidence and Inventory Method | Method for establishing grapheme inventory | Do not publish an unverified Laki alphabet |
| D | Proposed Topic 15: Sound-Writing Correspondence Evidence | Method for evaluating sound/grapheme correspondences | Do not infer graphemes from phoneme inventory alone |
| E | Morphological Boundaries: Hyphen, Clitic Equals (Harsini) | Read linguistic segmentation marks in Harsin transcriptions | Do not turn hyphen/equal signs into learner orthography rules |
| F | Word Boundaries, Spacing and Half-Space (Avasin) | Apply project-specific spacing and U+200C conventions | Keep as Avasin editorial policy, not a Laki-wide rule |
| G | Punctuation and Editorial Conventions (Avasin) | Apply project editorial conventions | Label as platform style policy |
| H | Proposed Topic 20: Compounds and Nominal Structure | Distinguish compounds, phrases, morphemes and clitics | No spelling decision without direct evidence |
| I | Text Composition, Revision and Editorial Checklist | Compose and revise Sorani learner texts; log edits | State clearly that this is not a Laki writing proficiency test |
| J | Proposed Topic 24: Evidence-Based Reading and Writing Laki Examples | Record source forms, locators, segmentation, gloss and analysis | Keep source transcription separate from Avasin proposal |
| K | Proposed Topic 25: Final Evidence-Based Writing Capstone | Integrate evidence documentation and project editorial workflow | Capstone report may be in Sorani; unverified Laki forms stay marked pending |

## C. Proposed course architecture

1. **Part I — Language and evidence foundations:** existing Lesson 01 plus pathway A.
2. **Part II — Harsin sound system:** existing Lessons 02–09, with explicit Harsin scope.
3. **Part III — Writing-system literacy:** pathways B–D. This teaches how to evaluate and document writing choices, not a standardized Laki alphabet.
4. **Part IV — Word representation and editorial conventions:** pathways E–H. Keep linguistic segmentation separate from spacing, punctuation and platform style.
5. **Part V — Reading, composition and evidence-based practice:** pathways I–K. Learner-facing instructional text and reports can be completed in Sorani; audio and speaker review are reserved for claims that genuinely require speech evidence or community endorsement.

## D. What is still missing before a defensible final learner release

1. **One editorial pass across all eleven supplementary drafts:** consistent terminology, lesson cross-references, title style, one closing signature, no unsupported Laki examples, and clear status labels.
2. **A single learner-facing course roadmap:** the current public page calls these resources appendices; a learner should be given a coherent route through them. The proposed order above is ready for editorial review but not yet wired into the page.
3. **A project orthography decision record:** define only the Avasin project conventions that the project owner has actually selected; record alternatives and unresolved grapheme/word-boundary choices. Never label this a community standard.
4. **Source and example verification:** each Laki example must retain exact source form, dialect, source/page/example/audio locator, morphological segmentation, word-by-word gloss, translation, analysis, provenance and uncertainty. No fabricated forms.
5. **Course-level assessment package:** current public assessment/scoring remains disabled. A future assessment needs independently authored learner questions, private server-side answer keys and tested server-authoritative scoring. Do not restore retired public answer-key JSON.
6. **Runtime and release work:** candidate IDs remain proposals; no Supabase course/content registration, enrollment/progress writes, or production deployment has been performed.

## E. Release language recommended for public use

“An introductory Sorani-taught learning pathway that combines documented Harsin phonetics/phonology with evidence-based reading, transcription literacy and Avasin project's provisional editorial conventions. It does not claim to teach a community-approved standardized orthography for all Laki varieties.”

## F. Non-blockers

- Missing audio does not block completion of Sorani explanations, reading exercises, source citations, or editorial methodology.
- Speaker approval is not a general blocker for explaining published sources in Sorani. It is required before presenting new speaker judgments, claiming community endorsement, or approving a variety-wide standard.
- The lack of a Laki standardized orthography must be disclosed, not “solved” by inventing one.

## G. Safety and scope invariants

- No changes to main branch, production Supabase, learner data, runtime activation, or Pages deployment are authorized by this curriculum map.
- Do not merge Harsin and Kouhdasht evidence.
- Preserve source spellings and transcriptions verbatim; record Avasin editorial proposals separately.
- Sorani learner text is acceptable when Laki audio or speaker review is unavailable.
- End each learner lesson with exactly one: “گردەکۆ و کۆکردنەوە: سابیر ژاکاو”.


## H. Supplementary draft editorial inventory check (2026-12-31)

A read-only inventory pass fetched all eleven supplementary learner drafts listed in section B. Each file was present; each had a source/references heading; each ended with exactly one required closing signature; and each identified itself as a draft or module rather than an approved numbered course lesson. This is a structural inventory check only: it does not certify the accuracy of every paragraph, citation, exercise answer, or learner-facing cross-reference.

A regression guard was added to `laki/tests/test_catalog_reader_boundaries.py` in commit `398c76c5158862596509918f90d3ea423e0ed142`. It checks existence, source heading, explicit draft/module status, and exactly one final closing signature for all eleven files. CI run status for this commit was not returned at the time of this archive update, so automated workflow success is not claimed.

**Remaining implementation:** detailed editorial/source review of each supplementary draft; learner roadmap integration into the Course 1 page; review/approval of project orthography decisions; and only then runtime planning. The eleven drafts remain proposal resources, not published approved lessons.

## Final status

The material inventory is substantially richer than the nine numbered lessons alone, but Course 1 is not yet a coherent approved course pathway. The next implementation step is the eleven-draft editorial pass and then the public learner roadmap, followed by a controlled runtime plan. This document itself does not activate or publish the course.
