# Appendix — Kelhuri public route verification (2026-12-28)

## Scope

This appendix records a read-only public-site check of the two Kelhuri courses. It does not certify authenticated enrollment, saved progress, production database behavior, or full linguistic correctness.

## Public entry points checked

- Learning pathway: https://avasinim.github.io/zanztkurd/learning.html
  - Displays the Kelhuri orthography course as 12 lessons.
  - Displays the Kelhuri grammar/morphology course as 20 lessons, with Sorani instructional text.
  - The page itself explicitly says that full live verification of enrollment and learner progress with a student account remains outstanding.
- Orthography course index: https://avasinim.github.io/zanztkurd/kelhuri-orthography.html
  - Opened from the learning pathway.
  - Shows the 12-lesson plan.
- Orthography lesson 01: https://avasinim.github.io/zanztkurd/kelhuri-orthography-lesson-01.html
  - Opened from the course index; lesson title and 1-of-12 indicator visible.
- Orthography lesson 12: https://avasinim.github.io/zanztkurd/kelhuri-orthography-lesson-12.html
  - Opened from the course index; lesson title and 12-of-12 indicator visible.
- Grammar course index: https://avasinim.github.io/zanztkurd/courses/kelhuri-grammar/index.html
  - Opened from the learning pathway; lists 20 lessons.
- Grammar lesson 01: https://avasinim.github.io/zanztkurd/courses/kelhuri-grammar/lesson-01.html
  - Opened from the index; title, lesson content, and next/previous navigation visible.
- Grammar lesson 20: https://avasinim.github.io/zanztkurd/courses/kelhuri-grammar/lesson-20.html
  - Opened from the index; title, consolidation content, source notes, and course navigation visible.

## Catalog discrepancy requiring care

The current GitHub `main` source for `lessons/catalog.html` contains the two visible direct-link cards for the independent Kelhuri courses. A public web extraction of the live catalog page still returned the older Region 03 “DIALECT” labels and did not expose those cards. This is an extraction/deployment/cache discrepancy, not proof by itself that the cards are absent in a normal browser. The current live dashboard smoke check is the authoritative pending probe for the catalog HTML assertions; record its final result separately when it completes.

## Verification boundary

- Read-only public navigation checks only; no login or enrollment action was performed.
- No production Supabase/database, migrations, student records, credentials, or production settings were changed.
- Public HTML availability does not prove authenticated student progress persistence.
