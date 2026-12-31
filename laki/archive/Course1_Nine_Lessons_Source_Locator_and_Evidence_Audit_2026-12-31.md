# Course 1 — Nine-Lesson Source Locator and Evidence Audit (2026-12-31)

## Scope
Text-level review of the nine numbered Course 1 learner drafts on branch `audit/laki-course1-topic20-24-review-2026-12-30`. The review checked source references, section/page/example locators, dialect scope, and explicit uncertainty notes. It did not listen to WAV files or independently inspect PDF page images in this pass.

## Overall result
The nine files form a Sorani learner-draft sequence focused mainly on Harsin phonetics/phonology. They do **not** constitute a complete introductory Laki orthography course. The repository's public course-scope disclosure is therefore important and should remain in place. No new Laki orthographic standard or unverified example should be inferred from these descriptive Harsin lessons.

## Lesson-by-lesson findings

| Lesson | Main source locator visible in draft | Evidence status / follow-up |
|---|---|---|
| 1 — Sound, letter, phoneme, grapheme | Belelli (2021), §2.2.2, p.58 for a limited Harsin vowel contrast; Odden (2005), ch.1, pp.1–18 for general concepts | Correctly separates general phonological concepts from Harsin-specific evidence. It explicitly contains no Harsin example in this version. This is acceptable for a conceptual introduction, but it is not an orthography inventory lesson. |
| 2 — Harsin vowel system | Belelli (2021), §2.2, pp.54–58; Table 5; §2.2.1–2.2.2 | Nine core vowel phonemes are distinguished from two marginal vowel qualities in less integrated Persian loans. Draft records a page-image check for Table 5 and the central placement of /i/. WAV checks remain specific follow-up only. |
| 3 — Harsin consonant system | Belelli (2021), §2.1, p.39; §2.1.2, printed pp.48–49; Table 4 | Correctly marks /ŋ/, /ɫ/, /ř/ as uncertain and separates semivowels and marginal phonemes. The draft itself says the Table 4 page image still needs checking; WAV listening is not a general blocker for the Sorani text. |
| 4 — Syllable structure | Belelli (2021), §2.4–2.4.2, pp.60–63; Table 6 | A concrete unresolved source-form discrepancy is recorded: PDF text layer has `māɫ` and `siɫm`, while an earlier image-check note records `māl` and `silm`. The draft explicitly treats both as provisional because the page image was not directly re-opened in that review. Do not normalize either form or label one OCR error until the actual page image is checked. |
| 5 — Short /i/ deletion | Belelli (2021), §2.5.2, pp.67–68; corpus DOI cited in the draft | Draft separates printed morphological /i/ from the corresponding audible realization and says WAV listening remains uncompleted. Preserve this distinction; a corpus locator is not proof of audio listening. |
| 6 — Vowel coalescence | Belelli (2021), §2.5.1, pp.63–66, examples (1)–(13); corpus DOI | Draft distinguishes attested source examples (1)–(7) from starred reconstructed/internal forms (8)–(13). Do not present starred forms as directly observed speech. |
| 7 — /n/ insertion/retention | Belelli (2021), §2.5.2, p.67, example (17); §3.3.1, pp.93–94, examples (92)–(93) | Important duplicate-evidence caution: examples (17) and (93) share locator `[4:151]` and the same utterance but have different source analyses. They are not two independent audio records. The draft appropriately preserves competing analyses and uncertainty. |
| 8 — Stress | Belelli (2021), §2.6, pp.69–70; corpus locators [5:21] and [6:147] | Draft preserves differences between digital text and printed-page forms without automatic normalization. WAV remains unchecked for the specific stress claims. |
| 9 — /t/ and /a/ in imperative/clitic contexts | Belelli (2021), §2.5.2, pp.67–68; §3.13.6.3, pp.167–169, examples (340)–(341); Fattah (2000) secondary examples | Correctly distinguishes the Fattah-derived example (340) from corpus-located example (341), preserves the uncertain `EU?` analysis, and does not call /t/ a general imperative suffix. WAV listening is explicitly not claimed. |

## Cross-lesson consistency
- Lesson 1 distinguishes transcription/phoneme evidence from an Avasin spelling decision.
- Lesson 2's nine-core-vowel inventory is explicitly Harsin-specific and does not become a Laki-wide alphabet.
- Lesson 3's uncertain consonant statuses remain marked as uncertain.
- Lesson 4's unresolved `ɫ/l` form discrepancy is not silently normalized.
- Lessons 5–7 distinguish printed forms, reconstructed forms, competing analyses, corpus locators, and actual audio verification.
- Lessons 8–9 preserve differences between printed and digital source forms and distinguish secondary citations from direct corpus evidence.

## Prioritized remaining checks
1. **Lesson 4, Table 6, printed p.60:** inspect the actual PDF page image and resolve the `māɫ/māl` and `siɫm/silm` discrepancy, recording the page-image evidence and retaining both readings in the audit trail if ambiguity remains.
2. **Lesson 3, Table 4:** inspect the actual page image for table layout/order and record the result. Do not infer uncertain phoneme status from layout alone.
3. **Lessons 5, 6, 8, 9:** if audio claims are needed for publication, listen to only the cited WAV segments and record the exact clip/segment and claim verified. Do not mark an entire lesson audio-verified from a partial sample.
4. Keep Lesson 1's conceptual scope explicit. It should not be relabeled as a complete Laki alphabet or spelling standard without a separately evidenced orthographic inventory and dialect policy.

## Release boundary
These nine drafts are present and contain source references and explicit evidence limits. This audit does not certify the complete Course 1 orthography curriculum, full audio alignment, speaker approval, runtime activation, deployment, or production readiness. Sorani learner text can continue independently of missing speaker approval or audio review; only the affected empirical claims remain bounded.

## Files reviewed
- `Course1_Lesson01_Sound_Letter_Phoneme_Learner_Draft_2026-12-21.md` — `0a806d6af4d9f20909afb41eb4d59de59fe45591`
- `Course1_Lesson02_Harsin_Vowel_System_Learner_Draft_2026-12-21.md` — `bd58308f532c6ad20ddf93eaa1b946f7f1bc28f4`
- `Course1_Lesson03_Harsin_Consonant_System_Learner_Draft_2026-12-21.md` — `96714e1bb4014c2a4904bd8e84db2ec36867ad2b`
- `Course1_Lesson04_Harsin_Syllable_Structure_Learner_Draft_2026-12-21.md` — `7fe3c368bc06f414525cb711b47f58d58a21f443`
- `Course1_Lesson05_Harsin_Short_I_Deletion_Learner_Draft_2026-12-21.md` — `7f3ac3e5b5ee99dc9b1e4e2919e6f7f05f1ef1a1`
- `Course1_Lesson06_Harsin_Vowel_Coalescence_Learner_Draft_2026-12-21.md` — `8de80337754492c07c41febbac546ac85c803bec`
- `Course1_Lesson07_Harsin_N_Insertion_Retention_Learner_Draft_2026-12-21.md` — `1e9a2336ce719c6c324e65ddb6798abd49ea0532`
- `Course1_Lesson08_Harsin_Stress_Learner_Draft_2026-12-21.md` — `4d000878841c670f4c5d0edde77fe43fd377a37a`
- `Course1_Lesson09_Harsin_T_in_Imperative_Learner_Draft_2026-12-21.md` — `53dd23b21472439409de7bb42c7ae921f2a2109f`
