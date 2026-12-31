# Laki Public Course Scope Disclosure Regression — 2026-12-31

## Purpose
Protect the learner-facing distinction between published Sorani drafts, proposed syllabus topics, historical lesson numbering, dialect-specific evidence, and runtime activation.

## Read-only review of current public pages

### Course 1 — `laki-course-1.html`
- Displays nine numbered Sorani lessons.
- Explicitly says the nine lessons primarily cover Harsin phonology and do not constitute a complete introductory Laki orthography syllabus.
- Distinguishes Harsin evidence from claims about all Laki varieties.
- States that project orthography is a project proposal, not an established community-wide standard.
- States scoring is disabled.
- Does not present speaker approval or audio as a general prerequisite for reading the Sorani drafts.

### Course 2 — `laki-course-2.html`
- Distinguishes the 24 proposed syllabus topics from the 40 current Sorani learner drafts.
- Preserves the historical 35–77 sequence separately and explains the unresolved 35–40 numbering conflict.
- States current draft numbers are file identities, not official lesson numbering.
- Identifies Harsin Harsin as the scope of most detailed source review, not a proxy for all Laki varieties.
- States scoring is disabled.

## Regression guard added
`laki/tests/test_catalog_reader_boundaries.py` now checks that the above public disclosures remain present, alongside the existing catalog, manifest, source-file, runtime-inventory, and reader-boundary checks.

## Verification status
- GitHub source files were fetched and reviewed on the audit branch.
- Required disclosure strings were checked against the current page text before adding the assertions.
- The updated test is wired into the existing branch-check workflow; the workflow path filters include both course pages and the runtime candidate.
- A workflow run for the latest commit was not returned by the GitHub connector at review time. Therefore CI execution is **not claimed** and the local Python test has not been represented as executed.
- No production/Test Supabase changes, deployments, learner-data writes, course activation, or speaker/audio approvals were performed.

## Result
Public course pages already communicate the important scope limitations. The change makes those disclosures regression-protected so future page edits cannot silently remove them.
