# Course 2 Lessons 35–39 Closing-Mark Cleanup — 2026-12-31

## Scope
A targeted read-back audit of Course 2 lessons 31–40 found four standalone Markdown lines containing only `****` in lessons 35, 36, 37, and 39. These were empty formatting remnants adjacent to the final course closing signature. They carried no instructional text and were removed.

## Files corrected
- `laki/learner-drafts/Course2_Lesson35_Harsini_Secondary_Prepositions_Arin_Varin_Learner_Draft_2026-12-22.md`
  - Commit: `16511692e757e2ccf4853f70fa937fe74e66ec0f`
  - Blob: `c1497c09870e0682c433ee441b03c19dd8f22d5c`
- `laki/learner-drafts/Course2_Lesson36_Harsini_Disjunctive_and_Negative_Paired_Conjunctions_Learner_Draft_2026-12-22.md`
  - Commit: `f4d59ab4990a54a96968f8c7628cba7f0a38d4df`
  - Blob: `e9fcdea41b3f48ba79f49e9b9096ae820b5071de`
- `laki/learner-drafts/Course2_Lesson37_Harsini_Postverbal_Particles_Functions_Learner_Draft_2026-12-22.md`
  - Commit: `02d5729d6190cfeb7139b3ad8c6cace78825d5a3`
  - Blob: `b639159908da759b7b37b5c44c85354b97bcd7c9`
- `laki/learner-drafts/Course2_Lesson39_Harsini_Definite_Suffix_vs_Clitic_A_Learner_Draft_2026-12-22.md`
  - Commit: `ed78e2caca042deeb3d85c0537e629ca839eba72`
  - Blob: `cbaf11ec415730c251024b710da7d616d488e490`

## Read-back verification
Each of the four corrected files was fetched again from the PR branch after its update. For every file:
- the closing signature `گردەکۆ و کۆکردنەوە: سابیر ژاکاو` occurs exactly once;
- the file ends with that closing signature;
- no standalone `****` line remains.

The existing pathway regression test checks all 40 numbered Course 2 draft files for exactly one final closing signature. It was triggered by the learner-draft commits and completed successfully as GitHub Actions run `52967762336` (workflow run 63) on commit `ed78e2caca042deeb3d85c0537e629ca839eba72`. The subsequent branch commits only added archive documentation; no learner-draft files changed after the successful run.

## Scope and safety
This was a formatting-only cleanup. No lesson examples, source forms, glosses, citations, dialect claims, or lesson numbering were changed. No WAV audio was listened to and no speaker approval is claimed.

No Supabase SQL, migrations, grants/revokes, course rows, content imports, learner records, merges to `main`, or Pages deployments were performed.


## PR synchronization snapshot after cleanup
PR #847 remains open and Draft. Its current head is `e75440e339101517bc4c31d36acf4bf0bc6180b2`. GitHub reports `mergeable: false` at the latest metadata read. A fresh compare against `main` reports the branch as diverged, 54 commits ahead and 3 behind, with merge base `27f071d78b46995be3b3e62b07599a611e5ce5d2`. The latest `main` comparison must be reconciled before merge; no merge, rebase, or deployment was performed.
