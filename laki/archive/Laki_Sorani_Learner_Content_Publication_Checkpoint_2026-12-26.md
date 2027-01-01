# Avasin Laki — Sorani Learner Content Publication Checkpoint
Date: 2026-12-26
Release branch: `release/laki-sorani-content-2026-12-26`
Base: current `main` at `e818d986754d32d3fe68466a71823df6903c473b`

## User-approved learner language and evidence policy

Both courses are published as Sorani-language academic learner materials:
1. `ڕێنووسی سەرەتایی و لەکی`
2. `ڕێزمان و مۆرفۆلۆژی لەکی`

A Laki-language translation is not required for this publication. Harsin speaker approval and audio recording are not general release prerequisites. Specific uncertainties about a source reading, dialect, sound, or example remain marked within the relevant lesson; uncertainty in one claim does not block unrelated lesson material. Harsin evidence is labelled as Harsin and is not generalized to all Laki varieties.

## Published learner source files included in this release branch

- Course 1: 9 numbered learner drafts, 11 active supplementary resources, and 1 excluded archival draft (21 files in the inventory; 20 active learner-facing links).
- Course 2: 40 numbered learner drafts plus 5 supplementary modules (45 files and active learner-facing links).
- Total: 66 Markdown files in the two course inventories; 65 are linked as learner-facing resources, and 1 Course 1 file is explicitly excluded as an inactive archive.
- Each course page links directly to the public GitHub-rendered Markdown source. The pages distinguish numbered learner-draft IDs from formal syllabus numbering.

The lesson drafts include learning material, examples, exercises, short tests, answer material, and source notes as recorded in the working branch's structural QA. The supplementary modules are explicitly identified as unnumbered support material.

## Course numbering and evidence boundary

Course 1 has 9 numbered drafts in this release; the wider 25-topic planning record is not silently treated as 25 published numbered lessons. Course 2 has 40 numbered draft files, while the 24-theme proposed syllabus and historical 35–77 numbering records remain unreconciled. Therefore 01–40 are draft identifiers, not a declaration that the official Course 2 sequence contains 40 approved lessons. No missing or historical numbering is invented.

The content is Sorani-language academic instruction about Laki, with the dialect of each cited example identified where available. Comparative or uncertain claims remain bounded by their source. The direct Harsin relative-clause example added to Theme 22 is recorded as `nám qār-al=ī gi dir-in` (Lesson 27, example 67, Belelli 2021:86, corpus locator [4:126]); it supports that attested construction only, not a general SOV rule.

## Site integration

- Updated `laki.html` to disclose Sorani learner content availability and remove the obsolete requirement that learner prose must be written in Laki.
- Updated `laki-course-1.html` with links to 9 numbered lessons and 11 active supplementary resources; the separate archived duplicate is not linked.
- Updated `laki-course-2.html` with links to 40 numbered drafts and 5 supplements.
- Updated `scripts/validate_laki_pathway.py` to check the published Sorani content, expected lesson counts, all public source links, sitemap routes, and continued separation from `lessons/index.json`.
- Existing Laki URLs are already present in `sitemap.xml`.
- No Laki lessons were inserted into the live lesson index, database, or authentication-protected lesson catalog. This release publishes the Sorani learner documents through the course pages and GitHub-rendered Markdown links.

## Static release checks performed

Fetch-back from the release branch confirmed:
- 66 files exist in the course inventories (Course 1: 21, comprising 9 numbered drafts, 11 active supplementary resources, and 1 excluded archive; Course 2: 45).
- Course 1 page links 20 active resources (9 numbered drafts and 11 supplements); it does not link the excluded archive.
- Course 2 page links all 45 resources (40 numbered drafts and 5 supplements).
- Landing page and both course pages disclose Sorani learner content as published.
- The two course URLs are present in the sitemap.
- No Laki course entry was added to `lessons/index.json`.
- Obsolete blanket requirements for Laki-language learner prose were removed from the public pages.

The GitHub Actions workflow `Validate Avasin Laki pathway integration` runs the updated Python validator on pull requests to `main`. Its result must be checked before merging.

## Release boundary

This checkpoint records the content and static integration in the release branch. The live GitHub Pages site changes only after the release pull request is merged and Pages deployment completes. Do not describe the live site as updated until the deployed URLs are fetched and verified.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## Final activation result — 2026-12-26

- Pull request [#162](https://github.com/avasinim/zanztkurd/pull/162) was merged successfully by squash.
- Merge commit: `7e31efa7f7f9acc7efe47649862dc4f8331a8681`.
- Post-merge `Validate Avasin Laki pathway integration` completed successfully (run 51960759136).
- Post-merge GitHub Pages build and deployment completed successfully (run 51960757547).
- Post-merge lesson-navigation and public-lesson-SEO checks also completed successfully (runs 51960759203 and 51960759305).
- The public source tree on `main` contains the 66 learner documents and the updated landing/course pages. The Laki pathway validator confirmed the public links and confirmed that no Laki course was added to the live lesson index.

Published routes:
- `https://avasinim.github.io/zanztkurd/laki.html`
- `https://avasinim.github.io/zanztkurd/laki-course-1.html`
- `https://avasinim.github.io/zanztkurd/laki-course-2.html`

The Pages deployment job reports success. A direct HTTP page read was not available through this assistant's web fetch, so this checkpoint records the successful deployment job and verified main-branch source, not a separate browser-level inspection of the rendered page.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## Inventory count correction — 2026-12-31

A later fetch-back audit of `laki/course-content-manifest.json`, `laki/archive/Course1_21_File_Inventory_and_Sorani_Content_Closeout_2026-12-27.md`, and the current `laki-course-1.html` found that the original Course 1 count grouped one inactive archival file as a supplementary learner module. The accurate inventory is 9 numbered lessons + 11 active supplementary resources + 1 excluded archival duplicate = 21 files. The public Course 1 page links 20 active resources, not 21. Course 2 remains 40 numbered drafts + 5 supplements = 45 links. Across both inventories there are 66 files, but only 65 are active learner-facing links. The excluded Course 1 file is `Course1_Letter_Grapheme_Sound_and_Phoneme_Learner_Draft_2026-12-22.md`; its content was incorporated into Lesson 01 and it must not be counted as a separate published module.

This is a documentation/count correction only. It does not alter learner content, site pages, the manifest, database state, runtime activation, or deployment.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
