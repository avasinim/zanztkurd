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
