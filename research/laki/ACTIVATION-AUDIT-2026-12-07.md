# Avasin Laki Courses — Activation Audit

**Date:** 2026-12-07  
**Working branch:** `feat/laki-courses-activation-2026-12-07`  
**Base:** `main`  
**Status:** Repository audit recorded; no production activation.

## Confirmed site structure

- The South Ring (`بازنەی باشور`) already exists in `lessons/catalog.html`.
- The Laki choice (`data-language="laki"`) already exists inside `#southChoices`.
- The current catalog controller only enables the catalog for `central-course` and `phonetics`. Laki therefore falls through to the generic coming-soon message.
- The current `lessons/index.json` contains the existing central/Kurmanji catalog data, not a Laki course registry.
- `COURSE-REGISTRY.md` and `PROJECT-CONTINUITY.md` currently document the existing central and Kurmanji courses; they do not define the two Laki courses.

## Existing Laki research material found on earlier test branches

- Branch `feat/laki-appendices-397-400-test-2026-11-26` contains `laki-research.html` and `research/laki/appendices-397-400.md`.
- These are explicitly marked as test/research material, not a complete published curriculum.
- The appendices cover causal, purpose, temporal, and conditional clauses (397–400).
- Research safeguards in those files correctly limit generalization to Harsini Laki and prohibit invented corpus examples.
- Branch `feat/laki-research-refresh-from-main-2026-11-27` also contains the Laki research page and appendix material. These branches are references for recovery, not production-ready course data.

## Intended course identities

1. `ڕێنووسی سەرەتایی و لەکی`
2. `ڕێزمان و مۆرفۆلۆجی لەکی`

## Safety boundaries

- Do not modify `main` directly.
- Do not change existing Kurmanji or central-course content, catalog mappings, or production data.
- Do not publish placeholder lesson cards or guessed lesson counts.
- Do not treat the research appendix page as the complete Laki curriculum.
- Preserve source transliteration and mark the scope of Harsini evidence; do not generalize to all Laki varieties without comparative evidence.
- Do not merge or deploy without final review and explicit approval.

## Next implementation steps

1. Recover and inventory the actual Laki lesson texts and their source references from prior project materials.
2. Deduplicate and validate the lesson inventory; separate Course 1 (orthography) from Course 2 (grammar/morphology).
3. Verify every linguistic example against Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, and other cited sources; label theoretical examples clearly.
4. Build a Laki-specific catalog data source and course pages without changing the existing central/Kurmanji mappings.
5. Update the Laki selection handler so only `laki` opens the Laki catalog.
6. Run catalog, navigation, progress, access-control, and regression tests before proposing a pull request.

**Current verified result:** Laki is present as a South Ring selection, but its course catalog and lesson content are not yet wired into the live catalog. No production files were changed by this audit.
