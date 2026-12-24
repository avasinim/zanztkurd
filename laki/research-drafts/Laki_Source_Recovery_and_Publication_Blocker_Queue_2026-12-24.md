# Laki Source-Recovery and Publication-Blocker Queue
Date: 2026-12-24
Branch: `work/laki-course-completion-2026-12-21`

## Purpose
Convert the recovered historical archives and current inventory audits into a prioritized, evidence-based work queue. This is a blocker register, not a claim that source recovery or publication has been completed.

## Priority 1 — Resolve course architecture before editing learner drafts
| ID | Blocker | Evidence / current state | Required output | Status |
|---|---|---|---|---|
| A1 | Course1 historical Lesson 1 and current Lesson01 mismatch | Research Log v0.3 plans L1 as “Language, variety, research method”; current Lesson01 is internally labelled a proposed Lesson5 concept module | Owner-approved Course1 syllabus and mapping | OPEN |
| A2 | Course2 outline vs current drafts | Closeout Snapshot calls its outline 24 themes; branch contains 40 learner drafts | Owner-approved mapping/lesson count | OPEN |
| A3 | Course2 historical 35–77 index | Snapshot says it is a continuity index, not original lesson texts | Recover originals and verify each mapping | OPEN |
| A4 | Three incompatible 35–40 records | 2026-11-28 grouped block; 2026-12-06 six-topic checkpoint; current branch's L35–40 are different topics | Owner decision based on recovered source text | OPEN |
| A5 | Course2 topic overlaps | L03/L32–35; L04/L36; L14/L38; L05/L12/L26/L31; L02/L39/L40; L08/L09/L30 | Approved progression and merge/separation decisions | OPEN |

## Priority 2 — Recover original text, not just summaries
| ID | Recovery target | What the archive establishes | Required action | Status |
|---|---|---|---|---|
| B1 | Course1 historical Lessons1–25 | Earlier 1–25 work is described as preparatory research notes; full authoritative numbered sequence is not in the closeout snapshot | Search prior conversation/library packages for original texts; preserve version and provenance | OPEN |
| B2 | Course2 Lessons1–34 | Closeout Snapshot explicitly says these and other earlier materials must be recovered/audited before claiming a complete 1–77 archive | Recover original lesson text, not reconstruct from summaries | OPEN |
| B3 | Appendix texts 77–160 | Research Archive v1.3 records topic summaries and audit status, and explicitly says it does not contain full text of every appendix | Recover original appendices and match each to current source audit | OPEN |
| B4 | Appendices 161 onward / later archives | Archive v1.3 includes later appendix records (e.g. 163–165), but not a full verbatim collection of all historical appendices | Inventory actual Library files and identify missing ranges; do not infer missing content | OPEN |

## Priority 3 — Source-level validation tasks explicitly recorded in Research Archive v1.3
| ID | Target | Historical note | Required verification | Status |
|---|---|---|---|---|
| C1 | Appendices 77–84 | Phonology: sounds, vowels/consonants, sound-letter relation, syllables, clusters, stress; some prior examples/tables uncertain | Re-check directly against source PDF and correct uncertain tables | OPEN |
| C2 | Appendices 85–101 | Noun morphology, number, definiteness, Ezafe, pronouns, demonstratives, adjectives, interrogatives, indefinites, adverbs, affixes, conjunctions | Verify each example and form against source PDF | OPEN |
| C3 | Appendices 102–128 | Verbal system, stems, moods, personal endings, tense, copula, syntax; some earlier conjugation tables uncertain | Reconcile every paradigm with cited source pages | OPEN |
| C4 | Appendices 129–132 | Word formation, derivation, reduplication, compounds | Verify examples directly against source text | OPEN |
| C5 | Appendices 133–155 | Follow-up phonology, stress, copula, irregular verbs, moods, tense/aspect, perfect/pluperfect, infinitive/participle | Prioritize uncertain verb tables and source-page alignment | OPEN |
| C6 | Appendices 156–159 | Modality, physical/psychological states, coordination, subordination | Verify all examples and numbering against source PDF | OPEN |
| C7 | Appendix 160 | Summary of coordination/subordination, not a new independent topic | Retain as synthesis, not a standalone new lesson unless approved | REVIEW |
| C8 | Harsin audio corpus | Research Log v0.3 confirms metadata for seven Harsin texts but says PDF/WAV download and alignment had not succeeded at that time | Recover corpus PDF/WAV, align tokens/transcription/audio, document speaker/recording scope | OPEN |
| C9 | Other varieties | Research Archive v1.3 separates Harsin, Kakavandi, Kuhdasht, and Cheshin evidence; source coverage is uneven | Keep variety-specific source packs; no transfer of paradigms across varieties without evidence | OPEN |

## Priority 4 — Laki learner-language pilot and quality gates
| ID | Gate | Current evidence | Required output | Status |
|---|---|---|---|---|
| D1 | Actual Laki learner prose | Full-inventory checks found Sorani instructional prose in all 21 Course1 files and all 40 Course2 files | A small pilot written in a specifically approved variety, with speaker/teacher review | OPEN |
| D2 | Orthography policy | No universal Laki standard established; Avasin guidance is a project proposal | Owner-approved project style sheet with explicit variety and transcription policy | OPEN |
| D3 | Source fidelity | Existing source audits cover many topics but some source images, WAV, and speaker validation remain open | Mark every example verified / needs correction / unsupported, with exact source locator | OPEN |
| D4 | Language review | Sorani scaffolding is not proofread Laki learner text | Independent Laki speaker/teacher review and recorded revisions | OPEN |
| D5 | Pedagogical QA | Current crosswalks reveal overlap and unresolved sequence | Lesson progression, prerequisite map, exercise/answer key review | OPEN |
| D6 | Technical QA | Latest branch CI not run for current HEAD; earlier manifest validator succeeded on a prior commit | Run/confirm manifest validation at final candidate commit, then render/UI QA | OPEN |
| D7 | Publication approval | Neither course has owner-approved final syllabus or Laki-language completeness | Explicit owner approval after all gates pass | BLOCKED |

## Source and archive boundaries
- Research Archive v1.3 is a progress register and topic summary, not a complete archive of every original appendix.
- Closeout Snapshot 2026-11-28 says lessons 1–34 and missing historical texts must be recovered, not reconstructed from memory.
- Harsin data is Harsin data. Kakavandi, Kuhdasht, Cheshin, Delfan, Holeylan, and other varieties require separate source attribution.
- The Avasin writing system is an educational/project proposal, not a universal Laki standard.
- No learner draft, numbering, catalog, manifest, `main`, production data, or live site was changed by this queue.

## Current decision
**Both Course1 and Course2 remain HOLD for publication/activation.** The shortest safe path is: (1) owner-approved syllabus/numbering, (2) recovery of original missing texts and appendices, (3) source verification, (4) Laki-language pilot with speaker review, (5) full learner language and pedagogical QA, (6) final technical and owner approval.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
