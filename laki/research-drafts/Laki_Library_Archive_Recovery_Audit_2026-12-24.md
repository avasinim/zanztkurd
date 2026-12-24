# Laki Library Archive Recovery Audit — 2026-12-24
Branch: `work/laki-course-completion-2026-12-21`

## Purpose
Inspect previously saved Avasin Laki source archives for recoverable original lesson text, appendix text, and continuity indexes. Preserve all originals; do not silently merge numbering systems.

## Files located and inspected
The following Library files were found, materialized as read-only copies, and inspected:
1. `Avasin_Laki_Research_Archive_v1.3.docx`
   - SHA-256: `1163cb2868939427034eb6f7fde37a20ef74b29c0901be0a7806256253bb8666`
   - 100 nonempty paragraphs; 4 tables.
   - Sections 77–160 are explicitly summarized by topic in a table; the archive states the complete text of all appendices 77–160 is not collected in this file. It is a progress register, not a verbatim lesson/appendix archive.
   - Includes course scope, source boundaries, and a small set of later appendices (163–165), but not the missing verbatim lessons 1–34.
2. `Avasin_Laki_Appendices_330-406_Archive_v1.0.docx`
   - SHA-256: `00c102168032e40fc85def9dbe2a13d9dbbf13bf47e57a206764c300057e93ab`
   - Contains a 77-row continuity table for numbered entries 330–406, with Sorani and academic English titles.
   - The file explicitly says it is not a verbatim copy of all lesson texts. It records topic/title continuity and selected QA notes only.
   - Entry 406 (indefinite pronouns/adjectives) overlaps thematically with older Appendix 382; the source itself says the two records need comparison and should not be treated as independent without checking.
3. `Avasin_Laki_Research_Continuation_2026-12-17.docx`
   - SHA-256: `de4a77341a166c3ec9c97bc0cf51e321d16fdaa3d7613335fcb41cb8d9fb1269`
   - Contains summaries for conversation sections §355–§375. The document explicitly says these are conversation section numbers, not lesson numbers in the 330–406 archive; they must not be conflated.
4. `Avasin_Laki_Research_Appendix_Continuation_2026-12-21.docx`
   - SHA-256: `0b87b3ada5fde1a80a4f867ea1eb9716bc3433ab28f6df21964f19b27486baa3`
   - Contains conversation sections 476–481, with summaries and caveats. It explicitly states these are not proof of publication or completion; 479–481 require source verification.
5. `Avasin_Laki_Lessons_73-77_Audit_Addendum_v0.1.docx`
   - SHA-256: `8b2e63122341eff57fa1a85a3e457ba7f1319280c7bce586891f2cb9b48ca2fb`
   - Contains audit notes for lessons 73–77, not replacement learner lesson texts; source-paradigm checks remain open.
6. `Avasin_Laki_Research_Appendix_v1.3.docx`
   - SHA-256: `eaf60c6b093b39e3079a4367f2de27f0a97a57a9e6680930c08fe0d8219badbc`
   - Contains a comparative table for Kakavandi and Harsini clitics and the A-past contrast; not a full lesson archive.
7. `Avasin_Laki_Appendices_382-387_Archive_v1.6.docx`
   - SHA-256: `d5356c08984ee75b48992a9d895e3f15a23c0907283df661414da93355cb9b52`
   - Contains appendices 382–387 and source-specific notes, including corrections on Harsini clitic/A-past distinctions.
8. `Avasin_Laki_Research_Log_v0.3.docx`
   - SHA-256: `0a70018d6bf2344fe35b68d3fe041ac14eff56e9ee4cdca4fe21c997de8498f1`
   - Research log inspected as an independent record; it does not supply a complete verbatim archive of missing lessons 1–34.

## Recovery findings
- **Recovered:** authoritative saved archive artifacts and several structured continuity indexes; the 330–406 table gives 77 distinct topic/title entries.
- **Not recovered from these files:** complete original learner-facing text for lessons 1–34; complete verbatim texts for every appendix 77–381; full audio/transcript corpus.
- **Do not conflate numbering:** course lesson IDs 1–40 in the current branch; historic continuity entries 330–406; conversation sections §355–§375; later conversation sections 476–481; appendices 382–387. These are distinct record systems.
- The 330–406 index is useful for source recovery and curriculum crosswalks, but cannot be copied into the current 1–40 course as if it were the same syllabus.
- Existing project decisions remain: keep Harsin, Kakavandi, Kuhdasht, Cheshin and other variety evidence separate; preserve source forms and locators; do not invent missing Laki text.

## Next actions
1. Search earlier conversation/library artifacts for verbatim lesson texts 1–34 and appendix text 77–381, using exact titles and known locator phrases.
2. Compare entry 406 with Appendix 382 before deciding whether one is a duplicate, revision, or different scope.
3. Reconcile the 330–406 index with the current 40-draft sequence only as a documented crosswalk; do not renumber without owner approval.
4. Keep learner-language production and speaker validation as separate gates from archive recovery.

## Decision
Archive recovery has advanced: source documents and continuity tables are located and checksummed. Full verbatim recovery is **not complete**. Both courses remain **HOLD**. No learner draft, numbering, catalog, manifest, main branch, production data, or live site was changed.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
