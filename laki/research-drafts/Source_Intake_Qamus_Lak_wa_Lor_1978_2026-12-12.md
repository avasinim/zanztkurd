# Source Intake — *Qāmūs (Lak) wa (Lor)* / Laki–Lori Dictionary

**Intake date:** 2026-12-12  
**Source supplied by:** User, current conversation attachment `فەرهەنگی لەک و لوڕ (1).pdf`  
**Status:** Source identified; preliminary structural inspection completed; lexical extraction not yet audited.

## 1. Bibliographic information visible in the scan

- Title page (PDF page 3): `قاموس (لک) و (لر)` — *Dictionary of Lak and Lor*.
- Compiler/collector as printed: Hamid Izadpanah (حمید ایزدپناه).
- Research and comparison credit as printed: Mahmoud Zamar(dar) (محمود زامدار); transliteration of the surname should be checked against a reliable catalogue before final bibliography normalization.
- Imprint visible on title page: Kurdish Scientific Academy Press / مطبعة المجمع العلمي الكردي, Baghdad, 1978.
- The cover also uses the title form `فرهنگ لکی و لری`.
- Treat the spelling and romanization of author names as provisional until checked against an authoritative catalogue or another copy.

## 2. Visible organization and page observations

- PDF pages 1–23 contain title pages and introductory/contextual material.
- The dictionary's alphabetical material is visible from PDF page 24 onward (printed page 23).
- PDF page 24 has three parallel columns headed **Lori**, **Kermanshahi**, and **Persian**. Preserve these as three distinct source columns; do not silently relabel Kermanshahi as Laki or treat all Lori entries as Laki.
- Pages 24–32 were visually inspected as a preliminary sample. The pages are scanned images; the Files text extractor returned no searchable text. The entries require manual transcription and checking against high-resolution page images.
- Pagination discrepancy resolved by direct inspection of the user-supplied Library PDF: the PDF opens successfully and its actual structure/metadata report 232 pages. The earlier Files page renderer count of 150 is a renderer/indexing discrepancy, not the physical page count. Continue citing both PDF page index and printed page number; in the inspected dictionary range, PDF page index = printed page + 1.

## 3. How this source can contribute to the Avasin Laki project

1. **Lexical documentation:** build a controlled lexical database from entries explicitly labelled Lak/Laki, with the original script, source page, exact gloss, and any usage notes.
2. **Comparative evidence:** compare entries across the book's Lori, Kermanshahi, and Persian columns only where the alignment is clear.
3. **Dialect mapping:** retain the source's own labels and geographical descriptions. Do not infer that a word is shared across all Laki varieties merely because it appears in a comparative dictionary.
4. **Historical lexicography:** use the 1978 date as a historical snapshot, not as evidence that every form is current or universally used.
5. **Course support:** use verified entries as lexical examples in Laki orthography, phonology, and morphology lessons only after checking the exact form and dialect attribution.

## 4. Required extraction schema

Each transcribed entry must have separate fields:

| Field | Requirement |
|---|---|
| Source form | Exact spelling as printed; no silent normalization |
| Column/dialect label | Lak/Laki, Lori, Kermanshahi, or Persian exactly as source marks it |
| Persian gloss | Verbatim gloss, separately translated if needed |
| PDF page | 1-indexed page in the supplied PDF |
| Printed page | Page number visible in the book |
| Entry/letter | Alphabetical headword or section |
| Context/notes | Usage, variant, grammatical information, if present |
| Avasin form | Separate proposed educational spelling; never overwrite source form |
| Confidence | Verified / needs second reader / unclear scan |
| Review | Reviewer and date |

## 5. Evidence and editorial safeguards

- Do not use this dictionary alone to establish phonological rules, productive morphology, paradigms, or syntax.
- Do not merge the Lori and Kermanshahi columns into a single “Laki” list.
- Do not treat Persian glosses as precise semantic equivalents without contextual review.
- Keep source transcription, transliteration, Avasin spelling, and modern usage judgments in separate fields.
- Flag illegible, ambiguous, or damaged entries instead of guessing.
- Verify author, editor/researcher names, publication details, and the pagination discrepancy before final citation.

## 6. Next controlled tasks

- Page-count discrepancy resolved: direct PDF inspection confirms 232 pages; the 150-page Files renderer count is not the physical PDF page count.
- Produce a high-resolution page inventory and identify the complete lexical section.
- Transcribe a small pilot set from clearly legible entries, retaining all three columns.
- Have the pilot checked independently before scaling extraction.
- Add only verified Lak/Laki entries to the course lexical bank; keep Lori and Kermanshahi comparison data in separate datasets.

## 7. Current disposition

**Useful source — preliminary intake only.** The scan is relevant and should be retained as a user-supplied research source. No complete OCR, dictionary extraction, or linguistic validation is claimed. The source PDF itself is not copied into the public repository; this note records its metadata and controlled use plan.
