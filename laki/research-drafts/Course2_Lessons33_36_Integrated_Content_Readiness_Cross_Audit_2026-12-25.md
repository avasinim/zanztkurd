# Course 2 Lessons 33–36 — Integrated Content Readiness Cross-Audit
**Date:** 2026-12-25  
**Branch:** `work/laki-course-completion-2026-12-21`  
**Scope:** Current learner drafts, their source audits, cross-lesson boundaries, static structure and Unicode QA. This is a text/readiness review, not a release approval.

## 1. Read-back and lineage

All four current learner drafts and their corresponding source audits were fetched from the branch. Current learner blob SHAs:

| Lesson | Learner draft | Current SHA | Lines | U+200C | Footer | Static checks |
|---|---|---|---:|---:|---:|---|
| 33 | `Course2_Lesson33_Harsini_Prepositions_Bound_Pronouns_Morphophonology_Learner_Draft_2026-12-22.md` | `7e19ffb3d9cf1af017c38db7aee7f5787ec75c1b` | 148 | 0 | 1 | no triple-yeh, U+FFFD or bidi controls |
| 34 | `Course2_Lesson34_Harsini_Circumpositions_Postposed_Clitics_Learner_Draft_2026-12-22.md` | `86f5d8f30c20ccf8faaa1a41c5ee126442ddcb28` | 164 | 0 | 1 | no triple-yeh, U+FFFD or bidi controls |
| 35 | `Course2_Lesson35_Harsini_Secondary_Prepositions_Arin_Varin_Learner_Draft_2026-12-22.md` | `e5bd20aeea9851bfe15cc7f3a03af3d4845d7212` | 123 | 4 | 1 | no triple-yeh, U+FFFD or bidi controls |
| 36 | `Course2_Lesson36_Harsini_Disjunctive_and_Negative_Paired_Conjunctions_Learner_Draft_2026-12-22.md` | `c94a80793e118358dbe82eab91d6dc9a34b256bf` | 124 | 1 | 1 | no triple-yeh, U+FFFD or bidi controls |

Each draft contains exercises, a test, source references and one Avasin footer. All four include analytical questions/answers in the current text. Static checks do not establish linguistic correctness, rendered RTL quality or speaker acceptance.

## 2. Lesson-by-lesson review

### Lesson 33 — prepositions with bound pronouns and /n/
- Main evidence: Belelli (2021) §2.5.2 p.68; §3.11.1 pp.135–136; Table 3 p.xiii; examples (248)–(252).
- The current draft preserves `va-n=ī`, `=a-n=ī`, the distinct `DRCT` and `IND` instances of `=a` in example (250), and `ařā=y` versus `ař=e`.
- The source records `ařyān`, not reconstructed `*ařāyān`. `EU?` remains doubtful; /n/ is not asserted as unambiguously epenthetic in every case.
- The source audit records a prior correction to the summary row so that /n/ after `=a` is not incorrectly described as following `va`.
- Remaining: printed-page image check pp.68, 135–136; audio/transcript alignment for [2:58], [4:62], [3:6], [3:20], [6:11], [1:52], [2:91], [7:17]; Harsin-speaker validation and Sorani proofreading.

### Lesson 34 — circumpositions and postposed clitics
- Main evidence: Belelli (2021) §3.11.3, printed pp.141–142, examples (287)–(293); §3.13.2.2 p.155.
- The source audit reports all seven examples checked against the PDF text and no learner-form correction required. The source spelling `šöso=rā` in (290) is retained.
- Keep `=POST` distinct from `=PART`; the source itself leaves their possible relationship uncertain. Keep `=ava` as a possible southern Kurdish transfer in [1:61]/[1:112], not a confirmed Harsin form.
- Examples (292)–(293) are bounded: the source notes the postposed marker without an overt preceding counterpart and leaves its function unclear. Do not invent a missing first element or a definitive function.
- Remaining: printed image p.142; audio/transcript alignment [5:52], [2:78], [1:116], [6:71], [2:14], [4:68], [7:67]; Harsin-speaker validation and Sorani/pedagogical proofreading.

### Lesson 35 — secondary prepositions `arin/varin`
- Main evidence: Belelli (2021) §3.11.2, pp.136–141; examples (282)–(284) on p.141; lexicon p.448.
- Current draft SHA matches the latest source-audit lineage. The current-version audit reports a direct text comparison of examples (282)–(284): `arin=e` ‘to=BP.3SG’, `arin=ī` ‘from=BP.3SG’, and `varin=ī=a` ‘with=BP.3SG=IND’.
- Preserve Goal/Recipient, Source/Origin and Means/Instrument as three distinct relations. The final `=a` in `varin=ī=a` is `IND`, not part of the preposition. Keep the condition that the /n/-final variants occur only with bound pronouns; do not generalize beyond the Harsin evidence.
- The audit notes that the p.141 image check and independent lexicon p.448 check remain incomplete. Earlier audio locators [1:101], [4:62], [5:43] still need listening/alignment.
- Remaining: printed images pp.136–141, lexicon p.448, WAV, Harsin speaker and Sorani proofreading.

### Lesson 36 — disjunctive and negative paired conjunctions
- Main evidence: Belelli (2021) §3.12 p.144, examples (298)–(300); §3.14.1 pp.195–196, example (412).
- Prior source corrections are preserved: `baʕdan=a`, `ařā`, `řün=a`; the meaning of `řün` in (300) is ‘butter’, rendered in Sorani as «کەرە».
- Distinguish single `yā` from paired `yā … yā`; do not insert `=ö` into example (300), where it is absent. Example (412) is direct corpus evidence for `na … na`, but its source location is §3.14.1 p.196, not §3.12 p.144.
- Current draft's fifth test answer key was corrected to identify (412) as direct evidence at §3.14.1. The latest source audit reports direct current-draft comparison for (299) and (300); it explicitly does not claim a fresh re-read of (412) in the 2026-12-24 check.
- Remaining: printed images pp.144 and 196; re-check example (412); audio/transcript alignment [laki_conv_1, 5:15–5:18], [5:29], [1:46]; Harsin speaker and Sorani proofreading.

## 3. Cross-lesson alignment and risks
- Lessons 33–35 form a coherent adposition sequence but teach distinct structures: preposition + bound pronoun with /n/ (33), circumposition/postposed clitic (34), and secondary prepositions `arin/varin` (35). Keep their morphosyntactic categories separate.
- Lesson 36 is conjunction/coordination, not an adposition continuation. Its internal reference to Lesson 4 is appropriate; no false sequential reference to Lesson 35 should be reintroduced.
- Across all four lessons, Harsin corpus evidence must remain distinct from Fattah-mediated or Southern Kurdish forms. No cross-variety generalization is licensed by these drafts.
- These are Sorani teaching drafts explaining Harsin evidence, not completed learner-facing Laki-language lessons.

## 4. Disposition
All four lessons remain **HOLD**. Text/source-audit work is sufficient to continue without waiting for audio, but release still requires the outstanding printed-image checks, audio/transcript alignment, Harsin-speaker validation and Sorani pedagogical proofreading. No audio listening or speaker approval is claimed in this audit.

No learner draft was edited in this integrated review: the existing source audits already contain the supported form and explanation corrections, and no additional linguistic change was sufficiently justified. No numbering, syllabus manifest, catalogue, `main`, production data or live site was changed.

## Source
Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. Bamberg Studies in Kurdish Linguistics 2. University of Bamberg Press. DOI: https://doi.org/10.20378/irb-51703.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## 2026-12-26 — addendum: current learner-draft lineage and Sorani readiness

The four learner drafts 33–35 were read back again, alongside Lesson 03 and Lesson 32, to distinguish the instructional scopes. Their current blob SHAs are:

| Lesson | Current learner-draft SHA |
|---|---|
| 03 | `743fdf4a944c809e11a96a1761e14aae57e63c9d` |
| 32 | `0b46e131e641be6eff62e41a8161adf7075e8e41` |
| 33 | `c0c6879e5de7df6529319daecf3e3b5713b98132` |
| 34 | `a91b1947f3d42f18d92b7b79133cd5502e2e9ac2` |
| 35 | `24a4dc01bfcef87c2c16be5d3ef17f9404878ff5` |

Disposition: keep the lessons separate and cross-reference them. Lesson 32 distinguishes `DRCT` from verbal `PART`; Lesson 33 teaches bound-pronoun combinations and the attested `/n/` pattern; Lesson 34 treats circumpositions and `POST`; Lesson 35 treats the secondary prepositions `arin/varin` and preserves the three attested relations. The final `=a` in example (284) remains `IND`. The shared `/n/` does not justify segmenting `varin` as `va-n`.

The Sorani learner drafts can proceed without a general Harsin-speaker approval or audio gate. Printed-page/audio checks remain claim-specific evidence tasks; this addendum does not claim that those checks were performed. Publication readiness, RTL/mobile/print QA and owner authorization remain separate.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
