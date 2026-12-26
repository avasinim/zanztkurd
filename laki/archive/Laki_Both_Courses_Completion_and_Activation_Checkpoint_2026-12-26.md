# Avasin Laki — Both Courses Completion and Activation Checkpoint
Date: 2026-12-26
Working branch: `work/laki-course-completion-2026-12-21`

## Scope and user decision

The two Laki courses are to be prepared in Sorani:
1. `ڕێنووسی سەرەتایی و لەکی`
2. `ڕێزمان و مۆرفۆلۆژی لەکی`

Laki-language learner prose, Harsin speaker approval, and audio recording are not general prerequisites for completing Sorani learner material. A targeted source or dialect uncertainty must be identified locally and documented; it must not block unrelated work. Do not invent Laki examples, paradigms, or source facts.

## Course 1 — current working record

- Numbered learner drafts 01–09 are present, with exercises, quizzes, answer material, and Avasin closing footer.
- Introductory module and proposed topics 06, 15, 20, 24 and 25 are recorded as supplementary material, not silently promoted to canonical numbering.
- Topic 25 capstone is a Sorani evidence-based writing project with a 100-point rubric.
- Integrated QA and sequence/gap maps are recorded in the research-drafts folder and progress supplement.
- Structural QA previously reported zero triple-yeh, replacement characters, and bidi controls in the checked lesson set.

## Course 2 — current working record

- Forty numbered Sorani learner drafts (Lessons 01–40) have structural QA records: each contains exercises, assessment/test material, answer material, sources, and one Avasin footer.
- The 24-theme / 40-draft / historical 35–77 numbering reconciliation remains explicitly unresolved. No formal numbering is invented.
- Cross-lesson audits preserve distinct topics where evidence differs: nominal morphology/indefiniteness, adpositions/clitics, complex verbs, adjectives/adverbs, conjunctions/subordination, and other overlaps.
- Supplementary Sorani modules cover clause analysis, reduplication/compounding, and the Theme 22 sentence-structure methodology.
- Theme 22 now includes the directly attested Harsin relative-clause example from Lesson 27, example (67), Belelli (2021:86), corpus locator [4:126]: `nám qār-al=ī gi dir-in`. The source form was checked and corrected to `nám`. This is evidence for that relative-clause sequence only, not a general SOV rule.
- The 40-draft QA is structural/editorial, not a certification of every linguistic claim or a completed formal syllabus.

## Recent appendices and verification

- Progress supplement sections 92–94 record the Theme 22 source evidence, exact-form correction, and activation review.
- Coverage map Theme 22 has been updated.
- Fetch-back confirmed the exact source form in Lesson 27, Theme 22, coverage map, and progress supplement.
- Theme 22 learner draft QA: one Avasin footer; zero triple-yeh, replacement characters, or bidi controls.

## Activation review — do not bypass repository safety

The repository default branch is `main` and GitHub Pages is enabled. Existing open PRs include:
- PR #148, “Publish separate Laki Course 1 and Course 2 programme pages” (head `feat/publish-laki-course-overviews-2026-12-16`, base `main`). It changes six files and provides separate course programme pages, but its publication note still says final learner lessons must be in Laki. That note is inconsistent with the user's current decision that Sorani learner content is acceptable and should be revised before merging.
- PR #144, “Activate the Avasin Laki academic pathway” (head `feat/avasin-laki-pathway-activation-2026-12-12`, base `main`). It contains a broad historical research/archive payload and a curriculum migration register; it is not a clean, direct publication of the current 40 Course 2 drafts and Course 1 learner drafts.

The current working branch `work/laki-course-completion-2026-12-21` is not safe to merge directly into `main`: GitHub compare reports it as diverged (3,315 commits ahead and 1,204 behind, with a large capped file list). This must be reconciled against current `main` before publication. Do not force-push, merge the divergent branch, alter the live lesson index, or claim that GitHub Pages has activated these drafts. The user has requested activation, so the next implementation step is a clean, minimal publication branch based on current `main`, updating the existing programme-page route and only the validated learner content/status files, followed by repository tests and live-page verification.

## Release boundary

This checkpoint is an archive of completed work and current release status. It is not itself a deployment, a merge, or a claim that the two courses are already live.

## Final activation check (2026-12-26)

A fresh GitHub metadata read confirmed PR #148 is open and non-draft but currently reports `mergeable=false` and `mergeable_state=dirty`; it is 8 commits ahead and 1,206 behind `main`. It must not be merged in this state. PR #144 is still a draft and its branch is also substantially diverged (1,853 ahead / 1,209 behind). No existing PR currently provides a clean, verified path to activate the full Sorani learner drafts.

Therefore the requested append/archive work is saved on the working branch, while live activation remains pending a clean release branch from current `main`, selective reapplication of reviewed files, refreshed publication wording, successful automated checks, and verification of the deployed Pages URLs.


## Final publication result (2026-12-26)

The Sorani learner-content release was merged through PR #162, merge commit `7e31efa7f7f9acc7efe47649862dc4f8331a8681`. The post-merge Laki pathway validator passed (run 51960759136), GitHub Pages build/deploy passed (run 51960757547), and lesson navigation plus public SEO checks passed (runs 51960759203 and 51960759305).

The 66 learner documents and updated course pages are on `main`. Public routes:
- `https://avasinim.github.io/zanztkurd/laki.html`
- `https://avasinim.github.io/zanztkurd/laki-course-1.html`
- `https://avasinim.github.io/zanztkurd/laki-course-2.html`

Direct rendered-page fetch was not available through this assistant; deployment success and main-branch source were verified.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
