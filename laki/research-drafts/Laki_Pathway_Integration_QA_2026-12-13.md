# Avasin Laki Pathway — Integration QA Checkpoint

**Date:** 2026-12-13  
**Branch:** `feat/avasin-laki-pathway-activation-2026-12-12`  
**Scope:** Read-only integration review of the pathway page, South Ring selector, and live lesson manifest. No production or `main` changes.

## Checks completed

- The South Ring selector contains a Laki choice (`data-language="laki"`).
- The catalog handler routes that choice to `../laki.html`, which resolves from `lessons/catalog.html` to the repository-root pathway page.
- The landing page declares RTL Kurdish page metadata and canonical URL `https://avasinim.github.io/zanztkurd/laki.html`.
- `laki/curriculum-status.json` parses as JSON and retains the draft-content policy.
- The live `lessons/index.json` was inspected separately; Laki lessons are not registered there. This is consistent with the publication gate: no incomplete Laki lesson is exposed as a live lesson.

## Findings / limits

- **Route review: PASS** — selector and destination agree.
- **Publication separation: PASS** — pathway landing page exists, while unfinished Laki lessons remain outside the live lesson index.
- **Runtime/browser test: NOT RUN** — this review inspected repository source files; it did not execute a browser session or GitHub Actions workflow.
- **Main branch: unchanged by this checkpoint** — this note is committed only to the feature branch.

## Existing catalog metadata issue — follow-up required

The catalog page's description metadata contains differing course/lesson totals across its description and Open Graph/Twitter descriptions. This appears outside the single-line Laki routing change in this PR. Do not silently rewrite the totals as part of this pathway checkpoint; reconcile the authoritative catalog counts in a separate scoped change.

## Disposition

The Laki selector-to-landing-page integration is source-level verified. The pathway remains draft-only and is not approved for public course release.