# Course 2 phonetics and phonology — source-backed content audit

**Date:** 2026-12-28  
**Course ID:** `phonetics-phonology-kurdik`  
**Scope:** lessons 25–32 only  
**Primary source checked:** Sabir Jakaw, *فۆنێتیک و فۆنۆلۆجی کوردیک* (664-page OCR Library copy; printed page numbers below).

## Audit boundary

This document records a read-only content review of the eight production `content_html` fields for `course-2-25.html` through `course-2-32.html`. The review selected only `lesson_key`, `title`, and `content_html` for those eight keys, filtered to the course ID. No student, enrollment, authentication, progress, or unrelated records were queried. No production content was changed, and no migration or database write was performed.

The source-page map establishes that the book discusses a topic; it does not by itself validate every lesson explanation or example. Examples should retain the source's stated linguistic variety and analysis. Do not relabel general Kurdish or cross-variety examples as Kalhori without independent evidence.

## Findings and correction priorities

| Lesson | Topic | Source evidence | Audit disposition |
|---|---|---|---|
| 25 | Phonological function and role | pp. 191–193 introduce phonological rules, underlying/phonetic representation and the relation to other linguistic levels. | The lesson broadens into specialized inventories (minimal pairs, allophone/allochrone/diaphone, chroneme, grapheme/allograph, diacritics). Keep only classifications supported by explicit sources. Any claimed minimal pair should include the variety, meanings, IPA forms and a single relevant contrast; do not infer minimal-pair status from an unglossed list. |
| 26 | Rules, underlying representation, neutralization and assimilation | pp. 191–195; neutralization examples pp. 194–195; assimilation pp. 196–199. | Preserve the source-attested examples `ڕێنوس/ڕێنووس`, `سنور/سنوور`, `چاو/چاڤ` as examples within Jakaw's stated analysis. Preserve assimilation examples only with their conditioning environment and direction where the source provides it. Do not generalize the book's analysis beyond its stated variety/framework. |
| 27 | Dissimilation, deletion and metathesis | pp. 206–220. | The topic sequence aligns with the source. For examples at morpheme boundaries, distinguish phonological deletion from suffix allomorphy, morphological alternation, spelling conventions and ordinary speech variation. State the underlying form and environment before assigning a sound process. |
| 28 | Sound replacement | pp. 221–223. | The source discusses replacement and examples such as `باران/واران`, `بەهار/وەهار`, `چاو/چاڤ`, `ئاو/ئاڤ`. Label these according to the source's comparison; do not present a bare pair as a productive rule in a specific dialect without evidence. |
| 29 | Insertion, weakening and strengthening | pp. 228–237. | Strong title/body alignment. Keep the categories distinct (insertion, weakening/laxing, lowering, fortition/raising). Verify each additional example and do not convert general cross-variety correspondences into a local dialect rule. |
| 30 | Vowel duration and length | pp. 244–246; the source directly discusses short/long contrasts, IPA length marking, and examples `سوور/سور`, `دوور/دور`, `سنوور/سنور`. | Retain these source-attested examples. Review other spelling variants separately; do not imply that every spelling difference is a measured phonetic length contrast. |
| 31 | Suprasegmentals and stress | pp. 244–248; stress levels, final-syllable tendency and examples including `پارە`, `نەمام`, `بژی`, `سەرو` appear on pp. 247–248. | The core content and cited examples have direct source support. Keep the source's qualification that the final-syllable tendency has exceptions. A claim about an individual speaker's actual stress realization still needs audio evidence. |
| 32 | Consonant clusters, tone, intonation, trill and pause | Trill/rhotic articulation pp. 145–146; non-segmental features incl. pause p. 244; clusters pp. 249–251; tone/intonation pp. 252–253. | **Priority correction.** Current section 32.4 discusses vocal-fold vibration, F0 and pitch; it does not explain consonant trill as described on pp. 145–146. Add a distinct trill explanation and explicitly distinguish it from vocal-fold vibration/F0. Current section 32.5 defines airflow closure in stop-consonant production, not a pause in connected speech. Do not call stop closure a prosodic pause. Page 244 only lists pause as a non-segmental feature; it does not support a detailed pause taxonomy. Until a stronger source is found, state only what is supported or clearly mark the pause subsection as limited. |

## Specific Lesson 32 terminology guardrails

- **Consonant trill:** repeated articulatory contacts while air passes (pp. 145–146). Do not conflate this with vocal-fold vibration or fundamental frequency.
- **Stop closure:** temporary obstruction/closure of the airflow in producing a stop consonant. This is an articulatory phase, not an utterance pause.
- **Prosodic pause:** a break or interval in connected speech. The source page located in this audit (p. 244) names pause among non-segmental features but does not provide a detailed classification. Do not invent one.
- **Tone vs intonation:** preserve the distinction on pp. 252–253 between lexical tone and phrase/sentence intonation.

## Recommended implementation sequence

1. Correct Lesson 32's conceptual mismatch first: separate trill from vocal-fold vibration and separate prosodic pause from stop closure. Keep any unsupported pause taxonomy out.
2. Review Lesson 25's specialized terminology and minimal-pair inventories against explicit source definitions and variety labels.
3. Review Lesson 27's boundary examples to distinguish deletion from morphological/allomorphic and orthographic alternations.
4. Review Lesson 28's variety labels and rule claims.
5. Keep the source-attested examples in Lessons 26, 30 and 31; make only narrow clarifications where the lesson overgeneralizes.
6. Re-run the course's relevant validators and route checks after any approved learner-facing source change.

## Source and release limitations

- Page numbers refer to the printed page numbers shown in the book, not a repository lesson numbering scheme.
- OCR can contain recognition errors; verify page images before copying any wording or examples into learner-facing content.
- The source's general Kurdish examples are not automatically Kalhori examples.
- This audit is a correction plan, not a replacement lesson text and not approval to write to production Supabase.
- No learner-facing production lesson has been edited or redeployed as part of this audit.


## Follow-up source-page verification (2026-12-28)

A second focused pass checked the source text for printed pp. 191–193 and 206–223. The PDF's rendered page images were unavailable in this read, so this pass relies on extracted OCR text and must not be treated as visual/OCR correction.

- **pp. 191–193 (Lesson 25 framework):** the author connects phonological rules/processes with phonetic realization, underlying and phonetic representations, and morphological/lexical/syntactic levels. The passage supports a broad theoretical introduction; it does not, by itself, define every specialist term or validate an inventory of minimal pairs. Lesson 25's glossary and examples therefore still need separate, term-by-term evidence.
- **pp. 206–207 (Lesson 27 dissimilation):** the source defines dissimilation as adjacent/nearby sounds becoming less alike and contrasts its effect with assimilation. Examples include consonant and nasal patterns. Some examples involve lexical or morphological forms; the lesson should not automatically treat every pair as a purely phonological alternation.
- **pp. 208–214 (Lesson 27 deletion/elision):** the source describes deletion at word/syllable onset, medial position and word-final position, and also discusses deletion at morpheme boundaries. It explicitly includes examples whose forms may be analyzed in morphological contexts (including suffix-related cases). When reusing them, identify the exact segment, position and conditioning context; do not flatten all into one undifferentiated deletion rule.
- **pp. 215–220 (Lesson 27 metathesis):** the source defines metathesis as a change in the ordering/position of segments, often consonants, and gives examples with different segment sequences. The author also distinguishes ordinary metathesis from atypical/non-natural transpositions and discusses syllable-shape implications. Preserve that distinction rather than describing every spelling variant as the same process.
- **pp. 221–223 (Lesson 28 replacement):** the source describes one phoneme/sound being replaced by another without a lexical meaning change in the stated cases, and gives correspondences including /b/–/w/, /t/–/d/, /w/–/v/, /ʃ/–/ʒ/ and /s/–/z/, with lexical examples. These are source-level correspondences in the book's Kurdish analysis; they are not automatically productive rules for Kalhori.

**Updated disposition:** the source-topic alignment for Lessons 27–28 is strengthened, but example-level classification and dialect attribution remain open. Lesson 25's broad framework is supported; its specialized glossary/minimal-pair inventory is not thereby cleared. No lesson body, production database row, or student data was changed or accessed in this follow-up.

 
## Lesson 26 focused source verification (printed pp. 194–205)

The follow-up read of pp. 194–205 sharpens the Lesson 26 evidence and the way its examples should be described:

- **Neutralization / non-phonemic variation (pp. 194–195):** the author explicitly places ڕێنوس/ڕێنووس, سنور/سنوور, and چاو/چاڤ among examples that do not change lexical/semantic meaning in the described Kurdish system. Page 195 specifically explains the ڕێنوس/ڕێنووس spelling/phonetic-form contrast and states that it does not produce a lexical or semantic difference. These should be introduced as examples of the author's neutralization/non-phonemic analysis, not presented as minimal pairs.
- **Assimilation types (pp. 196–197):** the source distinguishes total and partial assimilation and explains them in terms of how much of a segment's features change. Lesson text should preserve this distinction rather than use “assimilation” as one undifferentiated label.
- **Examples and environments (pp. 198–199):** examples are grouped by segment correspondences, including /s/–/z/, /ʃ/–/ʒ/, /b/–/p/ and /b/–/w/. The author explicitly discusses voicing and articulatory-feature similarities. When examples are reused, retain the exact form and avoid implying that every listed variant is a regular alternation in every Kurdish variety.
- **Direction (pp. 200–201):** the author defines progressive and regressive assimilation as distinct directions of influence and supplies separate examples. The lesson should state which segment is the trigger and which segment changes; do not infer direction from a pair without tracing the source's explanation.
- **Further conditioning and scope (pp. 202–205):** the source continues with voicing-based and other assimilation patterns, including direct/contact and distant/non-immediate contexts. It also explicitly notes that some correspondences are lexical/phonological and do not alter word meaning. These classifications belong to the book's stated Kurdish analysis; dialect-specific generalization still requires independent support.

**Lesson 26 disposition:** source support is strong for the core distinction between neutralization and assimilation, total/partial assimilation, and progressive/regressive direction. The main editorial risk is not lack of source support for the named examples; it is mislabelling neutralized/non-phonemic variants as minimal pairs, omitting the conditioning environment/direction, or generalizing the author's examples to Kalhori without evidence. The PDF returned extracted text only; rendered page images were unavailable for pp. 194–205, so OCR-sensitive forms should be checked against a visual copy before learner-facing quotation.


## Lesson 27 detailed source review (printed pp. 206–220)

The next focused review confirms the three-part topic sequence but also shows why the examples need sub-classification:

- **Dissimilation (pp. 206–207):** the author defines the process as sounds becoming less alike, in contrast with assimilation. The page 206 examples include repeated rhotics and forms such as پاششێو/پارشێو and دەست‌شۆیی/دەست‌شۆری. Page 207 then discusses nasal /n/–/m/ patterns in forms such as تەنبور/تەمبور and گونبەد/گومبەد, and explicitly distinguishes cases that do or do not carry a lexical function/meaning difference. Lesson wording must preserve that distinction: not every pair is automatically a productive phonological rule or a meaning-changing contrast.
- **Deletion / elision (pp. 208–214):** the source explicitly covers initial, medial and final deletion, then separately discusses consonant and vowel deletion, including morpheme-boundary and inflection/derivation contexts. Examples range from word-initial loss (e.g. ئورمێ/ورمێ, ددان/دان), medial loss (e.g. مەیدان/مەیان, منداڵ/مناڵ), final loss (e.g. ڕاست/ڕاس, ماست/ماس), and morphological contexts such as vowel loss with suffixes. The lesson should name the exact segment and location, and distinguish phonological deletion from morphologically conditioned alternation or conventional spelling. Do not treat every pair as the same deletion rule.
- **Metathesis (pp. 215–220):** the source defines metathesis as a change in the order/position of sounds or syllabic components. Its examples include بەفر/بەرف, ڕفاندن/فڕاندن, جومعەت/جوعمە, ڕوانین/نواڕین, and others. The author explicitly distinguishes ordinary metathesis from atypical/non-natural transposition and separately discusses transposition that changes syllable shape (e.g. جگەر/جەرگ). Lesson 27 should not flatten all these into one homogeneous process; it should state which segments exchange positions and whether syllable structure changes.
- **Variety and scope:** the book's examples and explanations are framed as Kurdish-system observations with regional and lexical contexts. They are not sufficient to label every form as Kalhori or to claim a productive rule in Kalhori without independent evidence.

**Lesson 27 disposition:** direct source support is strong for dissimilation, deletion/elision and metathesis as topics. The unresolved risk is example-level analysis: lexical/morphological alternations, regional forms, orthographic variation and syllable-shape-changing transpositions must be distinguished explicitly. This read returned extracted OCR text only; page images were unavailable, so OCR-sensitive spellings should be checked visually before quotation in learner-facing material. No lesson body or production database content was changed.


## Lesson 28 detailed source review (printed pp. 221–223)

A focused read of the source confirms that the author's heading is **Replacement** (جێگرتنەوەی دەنگ; p. 221), but the definition is narrower and more carefully qualified than a general sound-change rule:

- The author describes a phoneme in a syllable or morpheme being replaced by another phoneme, without changing the lexical meaning/semantic structure in the cases under discussion. The text says this pattern is more active in morphology and lexicology, is relatively broad, and varies with linguistic, environmental and regional development. It compares the phenomenon with assimilation but does not say they are identical.
- The source groups correspondences by segment pairs/sequences, including /b/→/w/ (باران/واران, بەهار/وەهار, خراب/خراو, سەبز/سەوز), /t/→/d/ (سەت/سەد and other listed forms), /w/↔/v/ forms (چاو/چاڤ/چاو; ئاو/ئاڤ/ئاڤ-like variants), /ʃ/↔/ʒ/ forms, /s/↔/z/ forms, /d/↔/y/ examples, and additional liquid/uvular/velar and nasal/glide correspondences on p. 223.
- These are presented as source-level correspondences and lexical/regional variants, not as evidence that each pair is a productive sound rule in every dialect. Some rows show chains or multiple forms rather than a simple two-form alternation; the lesson must preserve the direction/sequence actually printed and must not silently normalize OCR-sensitive spellings.
- The source explicitly frames the examples in a broad Kurdish linguistic and regional setting. They cannot be relabelled Kalhori solely because they appear in this book.

**Lesson 28 disposition:** the source directly supports the topic and the author's replacement analysis, including the absence of lexical-meaning change in the described cases and its morphology/lexicon/regional scope. The lesson should explain that scope, distinguish replacement from assimilation, and label examples as source-specific correspondences rather than universal or Kalhori-specific rules. Rendered page images were unavailable; the extracted text contains OCR spacing/character errors, especially on p. 223, so those forms require visual verification before learner-facing quotation. No learner-facing lesson or production database content was changed.



## Lesson 29 detailed source review (printed pp. 228–237)

A focused read of the Library OCR for pp. 228–237 confirms that Lesson 29's three main process groups are present in the source, but the author's distinctions and example environments matter:

- **Epenthesis / insertion (pp. 228–229):** the author calls the process “دەرکەوتن” and gives examples of an inserted glide in morphological/phonological environments. Examples include /y/ between vowel-final stems and plural material (مامۆستا + ی + ان → مامۆستایان; خەنە + ی + ان → خەنەیان; برا + ی + ان → برایان), and /w/ in forms such as خانو + و + ان → خانوان and چەقۆ + و + ان → چەقۆوان. The same section also discusses /w/ deletion in some forms and consonant-cluster emergence in derivational forms (e.g. ئازمایش/ئازمایشت, پاداش/پاداشت). Therefore, do not reduce the entire section to one generic “insert any sound” rule: name the inserted segment, morphological boundary/environment and any accompanying deletion or cluster formation.
- **Weakening / laxing (pp. 230–232):** the author presents weakening as a broad articulatory process and gives consonant correspondences such as /k/→/x/, /ɣ/→/x/, /q/→/x/, /y/→/e/, /b/→/w/, /w/→/v/ (with further /v/~/w/ forms), and initial glottal-/h/ correspondences. Examples include سوراخ/سوراک, غەم/خەم, داغ/داخ, باران/واران, بەهار/وەهار, چاو/چاڤ/چاو and ئەنار/هەنار. These are source-level Kurdish correspondences, not automatically a productive Kalhori weakening rule; preserve the exact direction and the author's framing.
- **Lowering / falling (pp. 232–235):** this is a separate vowel/articulatory process, not merely another label for consonant weakening. The author describes tongue lowering and gives several vowel correspondences, including /e/→/a/ and other reductions/changes in vowel quality, with examples such as نێو/ناو, جێ/جا, مێ/ما, سەرد/سارد, ئێستە/ئێستا, and گەلێک/گەلەک. The OCR uses inconsistent symbols and spacing; do not copy phonetic symbols or normalize the examples without checking the printed page visually.
- **Fortition / strengthening (pp. 236–237):** the source contrasts this with weakening and gives /d/→/t/ and /b/→/p/ examples (مەهاباد/مەهابات, کود/کوت, کردتان/کرتتان, حەب/حەپ, خراب/خراپ). It then discusses the reverse /t/→/d/ correspondence as assimilation (Absorption) in examples such as لەگەڵت/لەگەڵد and سەت/سەد; keep that separate from the fortition examples rather than merging both directions into one rule.
- **Raising / high (p. 237):** the author distinguishes raising from lowering and gives /u/→/uː/ examples (سور/سوور, پور/پوور, جور/جوور, سنور/سنوور), plus a vowel-quality correspondence involving the schwa-like symbol and /e/. Do not confuse raising with consonant fortition; the author treats them as separate processes in the same section.

**Lesson 29 disposition:** the source directly supports the broad sequence insertion, weakening/laxing, lowering, strengthening/fortition and raising. The editorial requirement is to keep these categories separate, identify the segment and direction for each example, distinguish morphology-conditioned insertion from purely phonological alternation, and avoid calling broad Kurdish/regional correspondences Kalhori without independent evidence. The read returned extracted OCR only; rendered page images were unavailable, and several vowel symbols/forms are OCR-sensitive. Visual verification is required before copying detailed IPA or ambiguous spellings into learner-facing text. No learner-facing lesson body, production database row, or student data was changed or queried in this source-only follow-up.


## Lesson 30 detailed source review (printed pp. 244–246)

A focused read of the OCR text for pp. 244–246 clarifies that the source distinguishes phonological length from non-contrastive duration variation:

- **Prosodic setting (p. 244):** the author lists energy, intonation, pause, sound duration, melody and tone among non-segmental/prosodic dimensions. This is a broad inventory; the page does not itself provide a detailed taxonomy for every item.
- **Length as a potentially contrastive feature (p. 245):** the source describes duration/length and shortness at the lexical/phonological level and gives Kurdish examples «سوور/سور», «دوور/دور», «سنوور/سنور». It also contrasts short /u/ and long [uː], and mentions «بەران» /bærɑn/ versus «باران» /bɑrɑn/ in discussing vowel duration/quality. It identifies the IPA length mark /ː/ and gives long-vowel notation examples including /iː/, /ɑː/, /oː/ and /uː/.
- **Non-contrastive duration variation (p. 246):** the author separately describes allochronic duration differences that do not change lexical meaning, with examples such as «زانا، دارا، سارا، مانا، کارا، خارا، زارا» and «شیری، چینی، پیری، کیوی», where vowel duration may vary by syllable/context. Lesson 30 must not present every measurable duration difference as a phonemic length contrast.
- **Interpretive boundary:** distinguish (1) a length contrast that can differentiate lexical items, (2) context- or syllable-conditioned duration differences without lexical contrast, and (3) spelling differences alone. A written long-vowel spelling is not by itself acoustic measurement; do not infer a speaker's actual duration from orthography alone.
- **Variety and OCR:** the examples are presented in the book's broader Kurdish analysis, not established here as Kalhori-specific. The PDF returned extracted OCR only; rendered page images were unavailable. The IPA and examples should be visually checked before exact learner-facing quotation.

**Lesson 30 disposition:** the source directly supports the core length/shortness topic and the distinction between contrastive length and non-contrastive duration variation. Retain the already-attested «سوور/سور», «دوور/دور», «سنوور/سنور» examples with the author's stated analysis, but keep the other examples and any acoustic claims separately qualified. No learner-facing lesson body, production database row, or student data was changed or queried.


## Lesson 31 detailed source review (printed pp. 247–248)

A focused read of the OCR text for pp. 247–248 confirms the source's treatment of stress as a suprasegmental/prosodic feature and adds important qualifications:

- **Three stress levels (p. 247):** the author distinguishes primary stress, secondary stress and unstressed syllables, and describes their relative prominence/intensity in a word or syllable sequence. The text gives separate notation for primary and secondary stress and notes that unstressed syllables carry no stress mark. Lesson 31 should not collapse these into a binary stressed/unstressed distinction if it teaches the full source framework.
- **General placement tendency (p. 247):** the author states that stress in Kurdish generally falls on the final syllable, but immediately qualifies this with special cases. Keep it as a tendency, not an exceptionless rule.
- **Stress and lexical/grammatical interpretation (p. 248):** the source gives examples where stress placement/prominence is associated with different interpretations, including نەمام (small tree) versus نەمام (I went), بژی (congratulation/praise) versus بژی (live), سەرو (up/above) versus سەرو (your head/top), and ڕێزمان versus ڕێز مان. These examples should be presented with the source's intended stress marks and glosses only after checking the printed page visually; OCR does not preserve all accent marks reliably.
- **Stress versus spelling:** p. 248 warns about confusion between stress/accent and written representations of /و/ and /ی/. Do not infer a stress contrast merely from a spelling difference, nor treat identical-looking graphemes as proof of identical phonological form.
- **Variety and speaker realization:** the source speaks broadly about Kurdish. It does not by itself establish the same stress placement or lexical contrasts for every dialect, including Kalhori. A claim about a particular speaker's realized stress requires audio or dialect-specific evidence.

**Lesson 31 disposition:** the source supports primary/secondary/unstressed stress levels, a qualified final-syllable tendency, and examples where stress is associated with meaning differences. Keep the final-syllable statement qualified; preserve stress marks and glosses only after visual verification; and avoid dialect-wide or speaker-specific claims without further evidence. Rendered page images were unavailable, so this pass relies on extracted OCR. No learner-facing lesson body, production database row, or student data was changed or queried.


## Lesson 32 detailed source review (printed pp. 249–253)

A focused read of the OCR text for pp. 249–253 sharpens the support for consonant clusters and the distinction between lexical tone and intonation:

- **Consonant clusters (pp. 249–251):** the author defines a consonant cluster as two or more consonants occurring sequentially without an intervening vowel, and distinguishes initial/onset, final/coda and two-sided/medial patterns. The examples include initial clusters such as /sp/ and /gr/ (سپاس، سپی، گران، گرێ), final clusters such as /st/, /nʤ/ and /ŋg/ (پشت، ماست، دەست، دەشت، ڕاست; برنج، ڕەنج، گەنج; دەنگ، مانگ، بانگ), and two-sided examples such as خواست، خوارد، ڕسنت، خسنت. Preserve the source's positional categories; do not call a sequence a cluster if an intervening vowel is actually present in the relevant pronunciation.
- **Secondary articulation and labialized clusters (pp. 250–251):** the author separately describes simultaneous secondary articulation and gives forms with /xʷ/, /gʷ/ and /kʷ/ (e.g. خوێ، گوێ، کوێ). These are not simply the same thing as an ordinary linear consonant sequence; keep the secondary articulation explanation distinct from onset/coda cluster examples.
- **Gemination vs cluster (p. 250):** the author notes that some forms traditionally treated as consonant repetition/gemination (e.g. زللە، گڤڤە، بڤڤە، کەللە، شەققە، شەممە، گەممە) are better considered within the consonant-cluster discussion in the author's analysis. Preserve the author's terminology and do not silently substitute a universal phonological classification.
- **Lexical tone vs intonation (pp. 252–253):** the author distinguishes lexical tone (a pitch contrast associated with lexical/morphological meaning in tone languages) from intonation (pitch contour at phrase/sentence level). The text explicitly says Kurdish does not use tone to distinguish lexical items in the way tone languages do; in Kurdish, intonation contributes to semantic/pragmatic and syntactic functions such as question, statement, warning, surprise and discourse stance. Lesson 32 should not describe Kurdish as a lexical tone language based on the examples in this section.
- **Examples (p. 253):** the source illustrates intonational differences with «یادگاری من» as ordinary statement, question, exclamation and surprise; it illustrates pragmatic pitch differences on «باشە» (ordinary continuation, high contour for complaint/criticism, low contour for doubt, and rising/falling contours for agreement or surprise). Keep these examples tied to the source's pragmatic descriptions rather than assigning lexical tone contrasts.
- **Source boundary:** the book's examples are broad Kurdish-system examples and are not, by themselves, evidence of Kalhori-specific cluster distribution or intonation contours. The PDF returned extracted OCR only; rendered page images were unavailable, so exact symbols and OCR-sensitive forms require visual verification before learner-facing quotation.

**Lesson 32 disposition:** pp. 249–251 directly support consonant clusters and their positional patterns, with a separate discussion of secondary articulation and gemination. Pp. 252–253 strongly support a distinction between lexical tone and sentence/phrase intonation and indicate that Kurdish uses intonation pragmatically rather than lexical tone in the manner described for tone languages. Keep the existing Lesson 32 priority corrections: explain consonant trill separately from vocal-fold vibration/F0, and do not confuse prosodic pause with stop closure. No learner-facing lesson body, production database row, or student data was changed or queried.


## Lesson 25 detailed source review (printed pp. 191–193)

A fresh focused read of pp. 191–193 makes the supported scope of Lesson 25 more precise:

- **Underlying vs phonetic representation (p. 191):** the author explicitly names and distinguishes the underlying representation (نواندنی ژێرەوەیی) and phonetic representation (نواندنی فۆنێتیکی). The discussion links phonological analysis to phonetic realization and to morphological, lexical, etymological, philological and syntactic levels. This supports an introductory explanation of how an underlying form relates to its phonetic realization, but the passage does not supply a full formal derivation model or a complete set of notation conventions.
- **Phonological rules/processes (pp. 191–192):** the author presents phonological rules and processes as an interconnected system with phonetic processes, and names broad process families including change, assimilation, weakening, raising, deletion, strengthening, replacement and neutralization, along with other labels. Page 192 explicitly frames the analysis around changes in the form/organization of sounds and phonemes in words and syllables. Lesson 25 can use this as a map of topics, but each process still needs its own definition and source evidence in its later lesson.
- **Non-contrastive vs meaning-changing differences (p. 193):** the author states that many internal processes do not change word meaning and are non-contrastive in the lexical sense described there; the text contrasts these with phonemic/meaning-distinguishing differences. The printed p. 193 image was rendered and visually checked. Its wording describes the processes as internal and meaning-neutral/non-contrastive, and says they are not minimal pairs; this audit therefore avoids the ambiguous label “non-neutral.” This supports teaching the contrast between a variation that leaves lexical meaning unchanged and a phonemic contrast that can distinguish meaning. It does not validate any arbitrary word-pair list as a minimal-pair set.
- **What these pages do not establish:** pp. 191–193 do not provide standalone definitions or sufficient examples for every specialized term appearing in Lesson 25's wider inventory (including allophone, allochrone, diaphone, chroneme, grapheme/allograph, diacritic, or a full minimal-pair catalogue). Those terms require their own reliable definitions and examples, or should be removed/qualified if the lesson presents them as established facts.
- **Minimal-pair evidence standard:** a list of similar-looking or similarly pronounced words is not enough. Each claimed minimal pair must identify the target variety, meanings, phonetic/phonemic transcriptions, and the single segmental contrast being tested. If the forms are neutralized variants, spelling variants, regional forms or morphological alternants, they must not be mislabeled as minimal pairs.
- **Source and variety boundary:** the passage is framed as broad Kurdish phonological analysis. It is not by itself evidence that all named processes, examples or specialist classifications apply identically to Kalhori. Keep the author's broad scope explicit and avoid importing examples into a Kalhori lesson without independent evidence.

**Lesson 25 disposition:** the source directly supports the introductory framework of underlying/phonetic representation, the relation between phonological rules and phonetic processes, and the broad distinction between non-contrastive variation and meaning-distinguishing contrasts. The specialist glossary and minimal-pair inventories remain uncleared by these pages and need term-specific sources. The printed page images for pp. 191–193 were rendered and visually checked in this follow-up. The OCR was compared against the images for the key framework and meaning-neutrality statements; any exact quotation or specialist notation beyond those checked passages still requires page-level verification. No learner-facing lesson body, production database row, or student data was changed or queried.
