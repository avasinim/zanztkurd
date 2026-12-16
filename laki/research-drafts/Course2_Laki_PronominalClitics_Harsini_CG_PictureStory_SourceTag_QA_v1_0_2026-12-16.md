# Course 2 — Harsini clitic evidence: CG picture-story source-tag QA

**Date:** 2026-12-16  
**Status:** source-code expansion verified; example-by-example task crosswalk remains partial; learner release HOLD.  
**Required credit:** گردەکۆ و کۆکردنەوە: سابیر ژاکاو

## 1. Research question

Does the source tag `CG[LakH]` identify a published grammar source, or does `CG` identify a data-gathering task?

## 2. Source-code expansion

Mohammadirad (2020), Chapter 1 §1.5.2.1, Table 3, p.38, explicitly lists the picture-story task **Chore girl** with the code **CG**. The table is headed “The picture stories used as a part of elicitation tasks for data gathering.” It describes the Chore girl story as Mary’s friends coming to play, but she repeatedly has something to do.

Therefore, where a Harsini example is tagged `CG[LakH]`, `CG` is the task/source code for the Chore girl picture-story elicitation; `LakH` identifies Laki Harsini. It is not a citation abbreviation for “grammar” and must not be interpreted as a reference to Belelli (2016).

This gives a more precise task-level interpretation than the general corpus caveat: **CG-tagged examples belong to the picture-story elicitation stream**, not to the dissertation’s natural-speech corpus or automatically to a published grammar source.

## 3. Keep the provenance streams distinct

Mohammadirad (2020) distinguishes:
- natural data (Chapter 1 §1.5.1);
- elicitation tasks, including picture stories (Chapter 1 §1.5.2.1, Table 3, p.38), filling-the-gap and conjugation tables;
- published sources (Chapter 1 §1.5.3, Table 6, p.47).

The thesis explicitly says that natural data were not compiled for Laki Harsini. Table 6 lists Belelli (2016) as a supplementary source for Harsini. These are separate provenance channels. The fact that Belelli (2016) is listed as a supplementary source does not convert an example tagged `CG[LakH]` into a published-source example.

## 4. Cross-check against Belelli’s revised 2021 book

Belelli’s revised 2021 monograph contains a Harsini corpus example with the same lexical frame:
- example (210), §3.6, printed p.118: `kam-ī xamīr=a bin=ī=a ma-sīn-ī`, glossed as “little-INDF1 dough=DRCT from=BP.3SG=IND IND-get.PRS-3SG”, with translation “She gets a bit of dough from her” and text locator `[1:68]`;
- the same corpus sentence is repeated as example (259), §3.11.2, printed p.138.

This is a corpus-attested Harsini token in Belelli’s published description. It is **not automatically the same token** as any similarly worded Mohammadirad example carrying a `CG[LakH]` tag. The matching lexical material is useful for source comparison, but token identity must not be asserted without a direct cross-reference in the sources.

## 5. Example-level implications and remaining work

- For each example tagged `CG[LakH]`, record the Chore girl picture-story elicitation provenance.
- Keep examples tagged `EL[LakH]` distinct; the available abbreviation list does not explicitly expand `EL`, so do not equate it with CG or assign it a specific task without further evidence.
- Keep examples explicitly cited to Belelli (2016) distinct from CG-tagged elicitation examples.
- Do not use the broad statement “Harsini data mainly from published sources and/or elicitation” to erase the source tags attached to individual examples.
- The complete one-to-one mapping of every CG-tagged numbered example to a Belelli (2016) page, where one exists, remains to be checked. No claim is made that every CG-tagged example has a published counterpart.

## 6. QA decision

**PASS — code expansion:** CG is explicitly the Chore girl picture-story code in the thesis’s elicitation-task table.

**PASS — provenance distinction:** CG-tagged Harsini examples are identifiable as picture-story elicitation data, not natural-corpus tokens and not automatically published-grammar quotations.

**PARTIAL PASS — source crosswalk:** Belelli’s 2021 revised book independently attests the similar `kam-ī xamīr=a bin=ī=a ma-sīn-ī` form at text locator `[1:68]`; identity with a Mohammadirad CG-tagged token is not established.

**HOLD — complete example-level crosswalk and learner release:** continue checking each CG-tagged item against the corresponding Belelli 2016/2021 page and retain uncertainty where no exact match is demonstrated. Independent variety-specific review, full learner-facing Laki prose and piloting remain required.

No assessment example, transcription, gloss, translation or printed locator was changed. No canonical lesson ID, live `lessons/index.json` entry, production data, merge or deployment was changed.

## References

Mohammadirad, Masoud. 2020. *Pronominal clitics in Western Iranian languages: Description, mapping, and typological implications*. Chapter 1 §1.5.2.1, Table 3, p.38; §1.5.3, Table 6, p.47; §1.5.1, p.32. https://masoudmohammadirad.github.io/Mohammadirad_PHD_thesis.pdf

Belelli, Sara. 2021. *The Laki variety of Harsin: Grammar, texts, lexicon*. §3.6, p.118, example (210); §3.11.2, p.138, example (259), both with text locator [1:68]. https://doi.org/10.20378/irb-51703

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 7. Example-by-example crosswalk — §305 — 2026-12-16

A complete scan of the Harsini appendix subsection (§8.3.1.7, pp.384–387) distinguishes **two actual CG-tagged examples** from three examples that have explicit Belelli citations. Do not group these five examples under one provenance label.

| Mohammadirad (2020) item | Source tag/citation in thesis | Belelli 2021 comparison | Provenance decision |
|---|---|---|---|
| (1007), `dūs-al=ī hāt-in`, p.384 | `CG[LakH]` | No exact matching token located in the searchable seven-text corpus/book text. | Chore girl picture-story elicitation; no published-token match established. |
| (1012), `deŋ=yān-e ma-ka-n`, p.384–385 | Explicit `(Belelli 2016:225)`; **not** tagged CG | Text 1, item [1:63], chapter 6 glossed text, printed p.354: `daŋ=yān=a ma-ka-n`, “They invite them.” | Published-source attribution is explicit in the thesis; a corresponding utterance occurs in Belelli’s 2021 text corpus. Preserve the source’s transcription differences (`deŋ` vs `daŋ`; `-e` vs `=a`) rather than silently harmonizing them. |
| (1016), `kam-ī xamīr-a bin=ī-a ma-sīn-ī`, p.385 | Explicit `(Belelli 2016:225)`; **not** tagged CG | Example (210), §3.6, p.118, and repeated as (259), §3.11.2, p.138; Text 1 [1:68]. | Explicit published-source attribution; same lexical/utterance material independently present in the 2021 book. Retain transcription/segmentation differences as printed. |
| (1017), `ya Marī-a ow=š dā-a-s=ē`, p.385 | `CG[LakH]` | No exact matching token located in the searchable seven-text corpus/book text. | Chore girl picture-story elicitation; no published-token match established. |
| (1020), `ni-ma-zān-im ča bin=ī hāt`, p.386 | Explicit `(Belelli 2016:186)`; **not** tagged CG | Text 4, item [4:124], chapter 6 glossed text, printed p.294: `nimazānim ča binī hāt`, “I don’t know what happened to her (or) when she came back here.” | Explicit published-source attribution; corresponding utterance is present in Belelli’s 2021 text corpus. Preserve source-specific spacing and segmentation. |

### 7.1 What this crosswalk establishes

1. In the complete inspected Harsini Appendix 3 subsection, the actual `CG[LakH]` tags occur on (1007) and (1017). They are picture-story elicitation examples under the code defined in Chapter 1 Table 3.
2. Examples (1012), (1016) and (1020) are not CG-tagged. The thesis explicitly cites Belelli (2016:225, 225, 186), respectively.
3. Belelli’s 2021 revised book supplies corresponding text-corpus evidence for the three explicitly cited examples: [1:63], [1:68], and [4:124]. These are cross-source correspondences, not grounds for rewriting the original 2020 transcription.
4. No exact token match was located for the two CG-tagged examples (1007) and (1017) in the searchable 2021 book/corpus text. This negative search result is limited to the accessible searchable text; it is not proof that no related token exists anywhere in Belelli’s 2016 dissertation or source materials.
5. The 2021 book is a revised and updated version of Belelli’s dissertation defended in 2016. The bibliographic identity of the dissertation/book is verified, but a page-number equivalence between the 2016 dissertation pages cited by Mohammadirad and the 2021 book pages must not be assumed.

### 7.2 QA decision

**PASS — source-tag inventory:** the two CG-tagged examples are isolated correctly: (1007) and (1017).

**PASS — explicit published-source links:** (1012), (1016) and (1020) are directly attributed by Mohammadirad to Belelli (2016), and corresponding material is located in Belelli’s 2021 book/corpus at [1:63], [1:68] and [4:124].

**PARTIAL PASS — CG-to-Belelli crosswalk:** no exact 2021 corpus match located for (1007) or (1017); no claim of nonexistence or of a matching 2016 page is made.

**HOLD — final provenance of CG items and learner release:** retain the elicitation provenance; do not relabel either as a Belelli corpus token without direct evidence. Independent variety-specific review, full learner-facing Laki prose and piloting remain required.

### 7.3 Source locators

- Mohammadirad (2020), Appendix 3 §8.3.1.7.2–.3, pp.384–386, examples (1007), (1012), (1016), (1017), (1020).
- Belelli (2021), Chapter 6, Text 1 [1:63], printed p.354; Text 1 [1:68], §3.6 example (210) p.118 and §3.11.2 example (259) p.138; Chapter 6, Text 4 [4:124], printed p.294.
- Belelli (2021), acknowledgements, p.ii (PDF front matter): revised and updated version of the 2016 doctoral dissertation.

No student/teacher assessment wording, original source transcription, gloss, translation or example number was changed.


## 8. CG storyboard-image locator crosswalk — §308 — 2026-12-16

The numeric values following the two Harsini `CG[LakH]` tags map directly to numbered panels/sentences in the official TFS Working Group (2011) *Chore Girl* storyboard, not to footnotes or a separate elicitation task. The source is the exact storyboard cited for code CG in Mohammadirad (2020), Chapter 1 §1.5.2.1, Table 3, p.38.

| Harsini example | Numeric locator | TFS Chore Girl story-text item | Match |
|---|---:|---|---|
| (1007) `dūs-al=ī hāt-in`, ‘Her friends came over.’ | 6 | Item 6: “At 2pm her friends come over again and ask if she can come out to play.” | Direct lexical/event match: friends come over. The Harsini rendering is a shortened clause, not a full translation of the prompt. |
| (1017) `ya Marī-a ow=š dā-a-s=ē`, ‘This is Mary, and that is her mother.’ | 1 | Item 1: “This is Mary and her mother.” | Direct referential match; the Harsini clause explicitly expresses the two referents and the relation between them. |

The official storyboard has 19 numbered story-text items. Its instruction asks the fieldworker to explain the whole story in English and then ask the speaker to tell the story in their language. The item numbers 1 and 6 therefore function as panel/story-text locators. This interpretation is independently consistent with the formatting of the Harsini examples and the exact semantic correspondences above.

### 8.1 Revised QA decision

**PASS — CG code:** CG is the Chore Girl picture-story code (Mohammadirad 2020, Table 3, p.38).

**PASS — both example-level locators:** (1007) maps to Chore Girl item 6; (1017) maps to item 1. The numeric suffixes are storyboard item locators, not footnotes.

**PASS — provenance classification:** both examples are picture-story elicitation responses, distinct from EL filling-the-gap examples and explicit Belelli (2016) citations.

**PARTIAL PASS — exact response context:** the event/referent matches are clear, but the storyboard prompts are not verbatim transcriptions of the Harsini responses. Do not treat them as word-for-word translation pairs.

**HOLD — learner release:** independent Harsini/Laki specialist review, full learner-facing Laki prose and piloting remain required.

No student/teacher assessment wording, original source transcription, gloss, translation or example number was changed. No live lesson index, production data, merge or deployment was changed.

### 8.2 Source locators

- Mohammadirad (2020), Chapter 1 §1.5.2.1, Table 3, p.38: Chore girl = CG; TFS Working Group (2011b).
- Mohammadirad (2020), Appendix 3 §8.3.1.7.2–.3, pp.384–385: examples (1007) and (1017), with locators 6 and 1.
- TFS Working Group (2011), *Chore Girl*, story text items 1 and 6; instructions and storyboard metadata: https://www.totemfieldstoryboards.org/stories/chore_girl/

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 9. Storyboard target versus individual clitic examples — §309 — 2026-12-16

The official Chore Girl storyboard is designed to elicit deontic possibility (permission), circumstantial possibility (ability), deontic necessity (obligation), and modality/negation interactions. That is a task-level design, not a claim that every response is modal. The two Harsini CG-tagged tokens already crosswalked in §308 are not themselves modal examples: (1007), “Her friends came over” (story item 6), is used for 3SG possessor indexing on `dūs-al`; (1017), “This is Mary, and that is her mother” (item 1), is used for clitic placement/possessor indexing. In (1017), the source gloss distinguishes `ow=š` (`3SG=ADD`) from final `=ē` (`3SG:POS`); do not label `=š` as possessive. These two selected examples cannot establish Harsini's modal system or absence of modal forms in the full retelling. Dedicated target-vs-evidence QA created; no assessment or live lesson text changed.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**


## 10. Item 6 modal-context qualification — §309 follow-up — 2026-12-16

TFS lists Chore Girl item 6 among possible permission and ability contexts. The complete story-text item includes the friends' question whether Mary can come out to play. Harsini example (1007), however, records only “Her friends came over”; it matches the arrival event, not the modal question. Thus item 6 is a modal-target context, but the selected example token is non-modal. Do not treat this excerpt as evidence that the full retelling lacked a modal response. The thesis excerpt is selected for clitic analysis, not a complete modal-response transcript.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**
