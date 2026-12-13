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

## Incoming `main` changes — reconciliation required

Compared with the feature branch merge base, `main` contains two commits. The substantive commit adds `kelhuri-grammar-research.html`, a dashboard card linking to it, a link in `learning.html`, and its sitemap entry; the second commit updates the compressed sitemap. These files are not yet present on this feature branch. `learning.html` is changed on both sides: the feature branch has the Laki route correction and existing course selector, while `main` adds the Kelhuri research entry and other learning-page changes. Preserve both sets of changes during a future reconciliation. No merge, rebase, or cherry-pick was performed.

## Disposition

The Laki selector-to-landing-page integration is source-level verified for both South Ring entry points. The catalog lesson totals agree across description, Open Graph and Twitter metadata. Incoming `main` changes are documented for a later non-destructive reconciliation. The pathway remains draft-only and is not approved for public course release.
