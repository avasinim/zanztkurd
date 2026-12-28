# Course 2 phonetics and phonology — source-backed content audit

**Date:** 2026-12-28  
**Course ID:** `phonetics-phonology-kurdik`  
**Scope:** lessons 25–32 only  
**Primary source checked:** Sabir Jakaw, *فۆنێتیک و فۆنۆلۆجی کوردیک* (664-page OCR Library copy; printed page numbers below).

## Audit boundary

This document records a read-only content review of the eight production `content_html` fields for `course-2-25.html` through `course-2-32.html`. The review selected only `lesson_key`, `title`, and `content_html` for those eight keys, filtered to the course ID. No student, enrollment, authentication, progress, or unrelated records were queried. No production content was changed, and no migration or database write was performed.

The source-page map establishes that the book discusses a topic; it does not by itself validate every lesson explanation or example. Examples should retain the source's stated linguistic variety and analysis. Do not relabel general Kurdish or cross-variety examples as Kalhori without independent evidence.

## Findings and correction priorities

| Lesson | Topic | Source evidence | Audit disposition |
|---|---|---|---|
| 25 | Phonological function and role | pp. 191–193 introduce phonological rules, underlying/phonetic representation and the relation to other linguistic levels. | The lesson broadens into specialized inventories (minimal pairs, allophone/allochrone/diaphone, chroneme, grapheme/allograph, diacritics). Keep only classifications supported by explicit sources. Any claimed minimal pair should include the variety, meanings, IPA forms and a single relevant contrast; do not infer minimal-pair status from an unglossed list. |
| 26 | Rules, underlying representation, neutralization and assimilation | pp. 191–195; neutralization examples pp. 194–195; assimilation pp. 196–199. | Preserve the source-attested examples `ڕێنوس/ڕێنووس`, `سنور/سنوور`, `چاو/چاڤ` as examples within Jakaw's stated analysis. Preserve assimilation examples only with their conditioning environment and direction where the source provides it. Do not generalize the book's analysis beyond its stated variety/framework. |
| 27 | Dissimilation, deletion and metathesis | pp. 206–220. | The topic sequence aligns with the source. For examples at morpheme boundaries, distinguish phonological deletion from suffix allomorphy, morphological alternation, spelling conventions and ordinary speech variation. State the underlying form and environment before assigning a sound process. |
| 28 | Sound replacement | pp. 221–223. | The source discusses replacement and examples such as `باران/واران`, `بەهار/وەهار`, `چاو/چاڤ`, `ئاو/ئاڤ`. Label these according to the source's comparison; do not present a bare pair as a productive rule in a specific dialect without evidence. |
| 29 | Insertion, weakening and strengthening | pp. 228–237. | Strong title/body alignment. Keep the categories distinct (insertion, weakening/laxing, lowering, fortition/raising). Verify each additional example and do not convert general cross-variety correspondences into a local dialect rule. |
| 30 | Vowel duration and length | pp. 244–246; the source directly discusses short/long contrasts, IPA length marking, and examples `سوور/سور`, `دوور/دور`, `سنوور/سنور`. | Retain these source-attested examples. Review other spelling variants separately; do not imply that every spelling difference is a measured phonetic length contrast. |
| 31 | Suprasegmentals and stress | pp. 244–248; stress levels, final-syllable tendency and examples including `پارە`, `نەمام`, `بژی`, `سەرو` appear on pp. 247–248. | The core content and cited examples have direct source support. Keep the source's qualification that the final-syllable tendency has exceptions. A claim about an individual speaker's actual stress realization still needs audio evidence. |
| 32 | Consonant clusters, tone, intonation, trill and pause | Trill/rhotic articulation pp. 145–146; non-segmental features incl. pause p. 244; clusters pp. 249–251; tone/intonation pp. 252–253. | **Priority correction.** Current section 32.4 discusses vocal-fold vibration, F0 and pitch; it does not explain consonant trill as described on pp. 145–146. Add a distinct trill explanation and explicitly distinguish it from vocal-fold vibration/F0. Current section 32.5 defines airflow closure in stop-consonant production, not a pause in connected speech. Do not call stop closure a prosodic pause. Page 244 only lists pause as a non-segmental feature; it does not support a detailed pause taxonomy. Until a stronger source is found, state only what is supported or clearly mark the pause subsection as limited. |

## Specific Lesson 32 terminology guardrails

- **Consonant trill:** repeated articulatory contacts while air passes (pp. 145–146). Do not conflate this with vocal-fold vibration or fundamental frequency.
- **Stop closure:** temporary obstruction/closure of the airflow in producing a stop consonant. This is an articulatory phase, not an utterance pause.
- **Prosodic pause:** a break or interval in connected speech. The source page located in this audit (p. 244) names pause among non-segmental features but does not provide a detailed classification. Do not invent one.
- **Tone vs intonation:** preserve the distinction on pp. 252–253 between lexical tone and phrase/sentence intonation.

## Recommended implementation sequence

1. Correct Lesson 32's conceptual mismatch first: separate trill from vocal-fold vibration and separate prosodic pause from stop closure. Keep any unsupported pause taxonomy out.
2. Review Lesson 25's specialized terminology and minimal-pair inventories against explicit source definitions and variety labels.
3. Review Lesson 27's boundary examples to distinguish deletion from morphological/allomorphic and orthographic alternations.
4. Review Lesson 28's variety labels and rule claims.
5. Keep the source-attested examples in Lessons 26, 30 and 31; make only narrow clarifications where the lesson overgeneralizes.
6. Re-run the course's relevant validators and route checks after any approved learner-facing source change.

## Source and release limitations

- Page numbers refer to the printed page numbers shown in the book, not a repository lesson numbering scheme.
- OCR can contain recognition errors; verify page images before copying any wording or examples into learner-facing content.
- The source's general Kurdish examples are not automatically Kalhori examples.
- This audit is a correction plan, not a replacement lesson text and not approval to write to production Supabase.
- No learner-facing production lesson has been edited or redeployed as part of this audit.
