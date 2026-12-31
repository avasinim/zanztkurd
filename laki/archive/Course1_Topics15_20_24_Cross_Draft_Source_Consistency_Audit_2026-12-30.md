# Course 1 Topics 15, 20, and 24 — Cross-Draft Source Consistency Audit (2026-12-30)

## Scope
Read-only editorial/evidence audit of the current branch drafts:
- Topic 15: sound–writing correspondence evidence.
- Topic 20: compounds and nominal structure.
- Topic 24: evidence-based reading/writing and clitic examples.

Branch: `audit/laki-course1-topic20-24-review-2026-12-30`.

This review does not approve a Laki alphabet, a general orthographic standard, speaker consent, audio transcription, or runtime publication.

## Source cross-checks

### Topic 15
The learner draft records `kwirdī harsīnī!`, glosses the two words as “Kurdish” and “Harsini”, and gives corpus locator `[1:12]` at 00:20 in Text 1, *Nameyna*. The source book identifies the phrase at `[1:12]` and the text begins on printed p.231. The phrase is evidence of a documented Harsini expression and its source transcription only.

The official Bamberg corpus record describes seven Harsin texts with WAV audio and PDF transcriptions. The Topic 15 draft correctly states that the WAV was not listened to in this audit and that the example does not establish a Kurdish-script spelling, grapheme correspondence, or general Laki spelling rule.

### Topic 20
The two cited forms are:
- `māŋašöw` ‘moonlight night’, analysed `māŋ + -a- + šöw`.
- `pīražin` ‘old woman’, analysed `pīr + žin`.

Belelli (2021), §3.1.5.2, printed pp.85–86 distinguishes the open-compound marker `=a` from the morphological linker `-a-` in lexical compounds. The source explicitly gives `māŋašöw` and `pīražin` on p.86 and refers to §4.3.2. The draft correctly does not insert `-a-` into the analysis of `pīražin`, and correctly warns against treating `-a-` as the Avasin half-space U+200C or as a universal spelling rule.

The official University of Bamberg PDF confirms that §4.3.2, Determinative compounds, begins at printed p.222, while the direct statement listing both forms and explaining the morphological linker is on printed p.86 (§3.1.6), where it explicitly cross-references §4.3.2. The Topic 20 learner draft previously cited p.225 without direct page-image confirmation. This was corrected in commit `02d85fcc1b6453ebbb8344340f96de813251f1b0`: p.86 is now the direct locator, with §4.3.2 retained as the cross-reference. Exact page within §4.3.2 remains unverified; do not reintroduce p.225 without page-image evidence.

### Topic 24
The two examples are accurately aligned with Belelli (2021), §2.5.3, printed p.68:
- Example (20), `xwaš=(i)m=a=yān=a m-āy`, corpus locator `[1:120]`; the source sound transcription `[ˈxwaˑʃmaˌjɑːna]` covers the clitic sequence, not the following `m-āy`.
- Example (21), `tö hawās=(i)t=a darpeykar-il-a bu`, corpus locator `[6:168]`; the source sound transcription `[haˈwɑːsta]` covers `hawās=(i)t=a`, not the complete sentence.

The learner draft preserves the full written examples while explicitly limiting the scope of each sound transcription. This is correct and should remain unchanged unless the full WAV passages are listened to and checked.

## Cross-draft findings
1. All three drafts consistently label their empirical material as Harsin/Harsini evidence, not universal Laki evidence.
2. Topic 15 separates source transcription, gloss, translation, and the pending audio check.
3. Topic 20 distinguishes the morphological linker `-a-` from the enclitic/open-compound marker `=a`.
4. Topic 24 distinguishes complete source examples from partial phonetic transcriptions; no full-sentence audio claim is made.
5. These examples are from different corpus locations and serve different teaching purposes; they must not be merged into a single invented paradigm or generalized into an orthographic inventory.

## Remaining evidence gates
- Listen to the exact WAV segments for Topic 15 Text 1 at 00:20 and Topic 24 locators `[1:120]` and `[6:168]`; record exact file names, start/end times, and any mismatch.
- Compare the printed page images for Topic 15 p.231, Topic 20 §4.3.2 (around p.222 onward), and Topic 24 p.68.
- Keep all audio/speaker approval gates explicit. Absence of audio review does not block preparing Sorani explanatory text, but it does block claims that the audio was verified.
- Course 1 remains syllabus-incomplete; these three evidence-rich drafts do not constitute approval of the basic Laki orthography course.

## Non-actions
- No main-branch changes.
- No Pages deployment or public runtime activation.
- No Supabase writes or migration changes.
- No learner records or assessment keys changed.
- No speaker consent or audio verification inferred.

## Sources
- Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. University of Bamberg Press. DOI: 10.20378/irb-51703.
- Belelli, Sara. 2021. *The Laki Variety of Harsin: Corpus and Sound Files*. DOI: 10.48564/unibafd-53x0k-zxv69.
- Official corpus record: https://fd-repo.uni-bamberg.de/records/53x0k-zxv69
- Book PDF: https://unora.unior.it/retrieve/dfd1bedd-a9ee-d55a-e053-3705fe0af723/fisba51703.pdf

**Final status:** cross-draft consistency reviewed; audio and print-image verification remain pending; no runtime activation.
