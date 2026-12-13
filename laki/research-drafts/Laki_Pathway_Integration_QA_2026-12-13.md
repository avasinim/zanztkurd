# Avasin Laki Pathway — Integration QA Checkpoint

**Date:** 2026-12-13  
**Branch:** `feat/avasin-laki-pathway-activation-2026-12-12`  
**Scope:** Read-only integration review of the pathway page, South Ring selector, and live lesson manifest. No production or `main` changes.

## Checks completed

- The South Ring selector in `lessons/catalog.html` contains a Laki choice (`data-language="laki"`) and routes it to `../laki.html`.
- The South Ring choice in `learning.html` now routes directly to `laki.html`; a pre-change handler excerpt and original blob SHA are preserved in `laki/archive/learning_laki_route_fix_prechange_2026-12-13.md`.
- The catalog handler routes that choice to `../laki.html`, which resolves from `lessons/catalog.html` to the repository-root pathway page.
- The landing page declares RTL Kurdish page metadata and canonical URL `https://avasinim.github.io/zanztkurd/laki.html`.
- `laki/curriculum-status.json` parses as JSON and retains the draft-content policy.
- The live `lessons/index.json` was inspected separately; Laki lessons are not registered there. This is consistent with the publication gate: no incomplete Laki lesson is exposed as a live lesson.

## Findings / limits

- **Route review: PASS (source-level)** — both South Ring entry points route to the Laki landing page. The `learning.html` handler was corrected after finding it previously displayed a generic catalog fallback instead of opening the Laki page.
- **Publication separation: PASS** — pathway landing page exists, while unfinished Laki lessons remain outside the live lesson index.
- **Runtime/browser test: NOT RUN** — this review inspected repository source files; it did not execute a browser session or GitHub Actions workflow.
- **Main branch: unchanged by this checkpoint** — this note is committed only to the feature branch.

## Catalog metadata reconciliation — resolved

- The page description already reported **58 Kurdish-language lessons and 65 Kurmanji lessons**; Open Graph and Twitter descriptions incorrectly reported 38 Kurmanji lessons.
- The 58 Kurdish-language lessons are represented by the two registered course groups (26 + 32) in `lessons/index.json`.
- The 65 Kurmanji lessons are represented by the three course pages (26 + 12 + 27) and the learning-path summary in `learning.html`.
- Updated the Open Graph and Twitter descriptions to match the verified 65-lesson Kurmanji total. The three description fields now consistently report 58 and 65.
- The course-count wording was not changed; this correction was limited to the conflicting lesson totals.

## Incoming `main` changes — source-level reconciliation

The two incoming `main` commits were reviewed. Their substantive changes add `kelhuri-grammar-research.html`, a dashboard card, a research-register link in `learning.html`, and a sitemap entry. Those text/source changes have now been carried into this feature branch without removing the Laki route correction. The `sitemap.xml.gz` blob from `main` was copied unchanged into the feature branch after confirming that `sitemap.xml` is byte-identical on both refs. Both compressed-sitemap blob SHAs now match (`44ea8c6d3e947e91340bf944721030978a548844`). No merge, rebase, or cherry-pick was performed; this is a targeted source-level reconciliation.

## Disposition

The Laki selector-to-landing-page integration is source-level verified for both South Ring entry points. The catalog lesson totals agree across description, Open Graph and Twitter metadata. Incoming `main` source changes are carried into the feature branch, and the `sitemap.xml.gz` blob is identical on `main` and the feature branch. Internal relative links referenced by `laki.html` and `kelhuri-grammar-research.html` were checked against files on the feature branch and resolve at source level. Browser/runtime testing remains not run. The pathway remains draft-only and is not approved for public course release.

## Laki pathway validator and sitemap correction — 2026-12-13

- Added `scripts/validate_laki_pathway.py` and `.github/workflows/validate-laki-pathway.yml`. The source-level validator checks both Laki entry routes, landing-page metadata, local assets, sitemap inclusion, valid draft curriculum JSON, and separation from the live lesson index.
- The first CI attempt correctly identified that `laki.html` was missing from `sitemap.xml`. Added the canonical landing-page URL and regenerated `sitemap.xml.gz` deterministically (`gzip.compress(..., mtime=0)`).
- The regenerated gzip was independently decompressed and verified against the updated XML: 8,854 source bytes and 602 compressed bytes; the gzip CRC and payload passed decompression.
- The corrected validator's CI run is pending. Browser/runtime testing has not been performed.
- The Laki learner courses remain unpublished. No merge to `main`, deployment, or change to the `main` ref was performed.
