# Course 1 — Learner Pathway Page Integration
Date: 2026-12-31
Branch: audit/laki-course1-topic20-24-review-2026-12-30
Status: BRANCH CHANGE VERIFIED BY READBACK — NOT DEPLOYED

## Change made

Updated `laki-course-1.html` with a learner-facing section `#course1-learning-path` before the existing numbered lesson list. The section groups all existing material into five Sorani-taught stages:

1. Language and evidence foundations: introductory research-method module and numbered Lesson 01.
2. Harsin sound foundations: numbered Lessons 02–09.
3. Writing systems and grapheme evidence: Avasin project orthography, proposed Topic 06, proposed Topic 15.
4. Word boundaries and editorial conventions: Harsin morphological segmentation, Avasin spacing/half-space and punctuation, proposed Topic 20.
5. Writing and evidence practice: composition/revision, proposed Topic 24, proposed Topic 25 capstone.

The section links to the nine numbered lessons and all eleven supplementary drafts (20 unique reader links total). It states that the sequence is a proposed learning route, does not create official lesson numbering, and does not imply runtime activation or a community-approved Laki standard. Existing numbered lesson and supplementary-resource lists remain in place.

## Regression guard

Added `check_course1_learning_path()` to `laki/tests/test_catalog_reader_boundaries.py`. It checks:
- the pathway section exists;
- all five stage labels are present;
- exactly 20 unique course-1 reader targets are linked;
- every linked Markdown target exists under `laki/learner-drafts`;
- the page explicitly says the proposed sequence does not create official lesson numbering.

Commit containing the page change: `704b88bff86839af4d652a9ec7c8be6a83201286`.
Commit containing the regression guard: `cd73f6b1550117d3dbd74da31197bc9ef13af9ce`.

## Verification status

The updated page was fetched again from the same branch. Readback confirmed the pathway section, all five stages, and all eleven supplementary file names. All 20 unique link targets were checked against the previously fetched repository files and the numbered lesson inventory.

GitHub Actions lookup for the latest test commit returned no workflow runs. Therefore CI success is **not** claimed. The local Python regression script was not executed in this session.

## Explicitly not done

- No commit to `main`.
- No GitHub Pages deployment.
- No Supabase schema, course, content, enrollment, progress, or RPC changes.
- No assessment/scoring activation.
- No audio listening or speaker approval.
- No claim that the course is complete or active.

## Remaining Course 1 gates

1. Detailed content and source review of the eleven supplementary drafts.
2. Confirm exact route and reader behavior in a browser/E2E test.
3. Complete course-level assessment design and server-side answer-key/scoring plan, or explicitly publish without scoring.
4. Finish runtime integration and test against a staging environment before any production release.
5. Owner approval for any Avasin project orthography choices; do not describe them as community-wide standards.

