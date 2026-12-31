# Laki Static Regression CI Result — 2026-12-31

## Result
**PASS** — GitHub Actions run `52939480930`, run number 5, workflow `Laki reader branch regression`, event `push`, tested commit `86971f11fc85d1ade5d74a9ce98c8ede464b6598`.

- Job: `static-reader-regression`
- Job conclusion: `success`
- Python: CPython 3.15.3
- Command: `python laki/tests/test_catalog_reader_boundaries.py`

## Exact test output
```text
course 1: section counts [9, 11]; 20 linked files exist
course 2: section counts [40, 5]; 45 linked files exist
Laki runtime inventory: 49 numbered sources, proposal-only IDs, all source files present; assessments disabled.
Public course pages: syllabus limits, dialect scope, draft/history distinction, and disabled scoring disclosures present.
Laki reader/catalog static regression checks passed.
```

## What this establishes
- The reader catalog has 20 linked files for Course 1 (9 numbered plus 11 supplementary) and 45 linked files for Course 2 (40 numbered plus 5 supplementary).
- All 49 manifest-numbered source files exist.
- Candidate runtime IDs remain proposal-only and assessment scoring remains disabled.
- Public course pages retain the checked syllabus, dialect-scope, draft/history, and disabled-scoring disclosures.
- Reader navigation boundary and sanitizer assertions pass.

## What this does not establish
This is a static repository regression test only. It is not a browser end-to-end test, source-page image/audio verification, speaker approval, assessment validation, Supabase authorization test, migration, production deployment, or course activation. The archive commit created after this run is documentation only; the passing run is tied to the exact tested commit above.

## Run
https://github.com/avasinim/zanztkurd/actions/runs/52939480930
