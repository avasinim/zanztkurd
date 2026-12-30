# Avasin Laki — Course Content Status Checkpoint

**Date:** 2026-12-30  
**Repository:** https://github.com/avasinim/zanztkurd  
**Scope:** Read-only content inspection of current-main course pages and the existing Course 1 syllabus reconciliation.  
**Purpose:** Preserve an evidence-based statement of what the two public course pages currently claim and what remains unresolved.

## Evidence inspected

- `laki-course-1.html` on current default branch; blob SHA: `dd25d4e43fd6e28107a10ee02951d8ced8088a4c`.
- `laki-course-2.html` on current default branch; blob SHA: `7aa95fb4530dffff73453155bc2c8d31278dfcc1`.
- `laki/archive/Course1_Syllabus_Coverage_Reconciliation_2026-12-28.md`; blob SHA: `73aef731a83e7ffa06b46c21c37e44f361f91e20`.
- Existing public-ref remediation checkpoint on archive branch; blob SHA at inspection: `094ca684e16a559de753a72e3d2d9fd430875b97`.

## Course 1 — observed state

The public page identifies 9 numbered Sorani lessons. It explicitly states these lessons mainly cover Harsin sound/phonology topics and do not by themselves constitute a complete basic Laki orthography syllabus.

The syllabus reconciliation classifies:
- 9 numbered lessons as published Sorani learner material;
- 6 supporting modules;
- 5 proposed topics;
- one duplicate/archived item.

The historical record mentions a 25-topic broad scope but does not recover the complete historical list of 25 lesson titles. Do not invent missing titles or renumber the existing 9 lessons as if they were the complete historic course.

Coverage gaps identified in the reconciliation include a coherent writing-system/grapheme pathway, sound-to-writing relationships, long vowels and diphthongs/glides as a standalone treatment, consonant clusters, dialect comparison based on distinct evidence, and a learner-facing Laki text pilot. The source *The Laki Variety of Harsin* is Harsin-specific and must not be generalized to all Laki varieties.

The project’s Avasin spelling conventions remain an internal pedagogical proposal, not an established standard for all Laki.

## Course 2 — observed state

The public page currently records:
- 40 Sorani lesson drafts;
- 24 proposed curriculum topics;
- a separate historical continuation record numbered 35–77.

The page explicitly records unresolved discrepancies between two historical lists for lessons 35–40. The current draft identifiers 35–40 are also different in content from those historical lists. These three sequences must remain separate until original evidence and a curriculum decision reconcile them.

The course page reports supporting source work, especially for Harsin, but this does not establish a completed, formally approved 24-topic curriculum or a one-to-one mapping for all 40 drafts.

## Language, evidence, and review boundary

- Sorani learner prose is a valid interim delivery language and should not be blocked by missing audio.
- Missing audio or Harsin-speaker approval must not be represented as completed review.
- Do not invent Laki examples, inflectional paradigms, dialect-wide rules, or source citations.
- For each Laki example, preserve source form, morphological segmentation, word-by-word gloss, linguistic analysis, variety/location, source locator, and confidence/status separately.
- Structural HTML/preview checks are not a substitute for linguistic review, academic source verification, Sorani proofreading, RTL/print review, or speaker validation.

## Runtime and publication boundary

This checkpoint does not change or establish:
- Supabase course registrations or lesson-content mappings;
- learner enrollment, completion, or progress;
- scored assessment runtime;
- GitHub Pages deployment or live publication;
- public Git history remediation.

The existing separate runtime/security audit remains controlling: no Laki course rows or lesson-content mappings were found in production or test Supabase, no safe scored assessment runtime was established, and historical Git answer-material exposure has not been purged or fully verified. Keep scored assessments disabled.

## Next safe work sequence

1. Reconcile the Course 1 basic orthography syllabus using recoverable source records; do not fabricate the missing historic 25-title list.
2. Build an explicit Course 2 crosswalk among the 24 proposed topics, 40 current drafts, and historic 35–77 sequence, marking unresolved items rather than forcing matches.
3. Run lesson-by-lesson source and locator review, then Sorani editorial and RTL/print QA.
4. Keep learner practice unscored until private answer storage and server-side authorization/grading are implemented and tested.
5. Complete public Git history/ref exposure remediation and safe Supabase migration reconciliation before considering public deployment or learner-runtime activation.

## Change record

This is a documentation-only archive checkpoint. It does not modify course pages, lesson drafts, database objects, Git refs outside the archive branch, Pages settings, or deployment state.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
