# پشکنینی یەکخستنی کاتالۆگ، مانیفێست و readerی کۆرسەکانی لەکی

**بەروار:** ٣١ی کانوونی یەکەمی ٢٠٢٦  
**لق:** `audit/laki-course1-topic20-24-review-2026-12-30`  
**مەبەست:** دۆزینەوەی جیاوازیی نێوان ئەو فایلانەی لە پەڕەی کۆرسەکان پیشان دەدرێن، ئەوەی مانیفێست وەک وانەی ژمارەدار دەناسێنێت، و ئەوەی reader ڕێگەی خوێندنەوەی پێدەدات.

## ١. سەرچاوە و SHA

| فایل | SHA |
|---|---|
| `laki/course-content-manifest.json` | `9e9945f49e5e050a13c2592e594904e29fab90ac` |
| `laki-course-1.html` | `dd25d4e43fd6e28107a10ee02951d8ced8088a4c` |
| `laki-course-2.html` | `7aa95fb4530dffff73453155bc2c8d31278dfcc1` |
| `laki/reader.html` | `5158e9791d2fea346cf9a1d82085b97b1a114fa8` |
| `laki/laki-runtime.js` | `f3fef99d424528685c14e74f442d83a81cc54953` |
| `.github/workflows/stage-pages-without-laki-assessments.yml` | خوێندراوەتەوە لە هەمان لق؛ expected sanitized drafts = 66 |

## ٢. ژمارەی فایلەکان و ناکۆکییەکان

| پێوەر | کۆرسی ١ | کۆرسی ٢ |
|---|---:|---:|
| لینکی reader لە پەڕەی کۆرس | ٢٠ | ٤٥ |
| وانەی ژمارەدار لە مانیفێست | ٩ | ٤٠ |
| لینکی زیادەی دەرەوەی مانیفێست | ١١ | ٥ |
| فایلەکانی مانیفێست کە لە کاتالۆگدا نین | ٠ | ٠ |

Treeی GitHub کۆی ٦٦ فایل لە `laki/learner-drafts/` پشتڕاست کردەوە:
- ٢١ فایل بە ناوی Course1 (لەوانە یەک فایل orphan ـە و لە پەڕەی کۆرسدا لینک نییە).
- ٤٥ فایل بە ناوی Course2.
- Workflowی staging هەمان ژمارەی ٦٦ بۆ sanitizer چاوەڕێ دەکات.

## ٣. فایلە زیادەکانی کۆرسی ١

ئەم ١١ فایلە لە کاتالۆگی کۆرسی ١ لینک کراون، بەڵام لە ٩ وانەی مانیفێستدا نین:
1. `Course1_Intro_Language_Variety_and_Research_Method_Learner_Draft_2026-12-22.md`
2. `Course1_Morphological_Boundaries_Hyphen_Clitic_Equals_Harsini_Learner_Draft_2026-12-22.md`
3. `Course1_Proposed_Topic06_Grapheme_Evidence_and_Inventory_Method_Learner_Draft_2026-12-23.md`
4. `Course1_Proposed_Topic15_Sound_Writing_Correspondence_Evidence_Learner_Draft_2026-12-23.md`
5. `Course1_Proposed_Topic20_Compounds_and_Nominal_Structure_Evidence_Learner_Draft_2026-12-23.md`
6. `Course1_Proposed_Topic24_Evidence_Based_Reading_and_Writing_Laki_Examples_Learner_Draft_2026-12-23.md`
7. `Course1_Proposed_Topic25_Final_Capstone_Evidence_Based_Laki_Writing_Learner_Draft_2026-12-23.md`
8. `Course1_Punctuation_and_Editorial_Conventions_Avasin_Learner_Draft_2026-12-22.md`
9. `Course1_Text_Composition_Revision_and_Editorial_Checklist_Avasin_Learner_Draft_2026-12-22.md`
10. `Course1_Word_Boundaries_Spacing_and_Half_Space_Avasin_Draft_2026-12-22.md`
11. `Course1_Writing_Systems_and_Avasin_Project_Orthography_Learner_Draft_2026-12-22.md`

هەروەها فایلەکەی `Course1_Letter_Grapheme_Sound_and_Phoneme_Learner_Draft_2026-12-22.md` لە treeدا هەیە، بەڵام لە پەڕەی کۆرس لینک نییە و reader بە regex ـی خۆی ڕێگەی پێ نادات. ئەمە دەبێت وەک فایلێکی ئارشیڤ/ناچالاک بمێنێتەوە تا بڕیاری سیلابس بدرێت.

## ٤. فایلە زیادەکانی کۆرسی ٢

ئەم ٥ فایلە لە پەڕەی کۆرسی ٢ لینک کراون، بەڵام لە ٤٠ وانەی ژمارەداردا نین:
1. `Course2_Proposed_Dialect_Comparison_and_Variation_Method_Learner_Draft_2026-12-23.md`
2. `Course2_Proposed_Foundations_of_Morphology_Morphemes_Stems_Affixes_Clitics_Learner_Draft_2026-12-23.md`
3. `Course2_Supplementary_Candidate_Harsini_Clause_Types_and_Subordination_Learner_Draft_2026-12-22.md`
4. `Course2_Supplementary_Candidate_Harsini_Word_Order_and_Sentence_Structure_Method_Learner_Draft_2026-12-26.md`
5. `Course2_Supplementary_Candidate_Reduplication_and_Compounding_Harsini_Learner_Draft_2026-12-22.md`

## ٥. کاریگەریی reader و ناوبەری

- `reader.html` بۆ کۆرسی ١ regexێکی فراوان بەکار دەهێنێت و فایلەکانی `Course1_...` ڕێگەپێدراو دەزانێت، جگە لە فایلێکی دیاریکراوی `Letter_Grapheme...`.
- بۆ کۆرسی ٢، regex هەم `LessonNN_...` و هەم `Proposed_...` و `Supplementary_...` ڕێگەپێدەدات.
- reader پەڕەی کۆرس دەخوێنێتەوە و هەموو لینکەکانی reader بە ڕیز دەگرێت بۆ previous/next. بۆیە ٥ بابەتی زیادەی کۆرسی ٢ لە ناوبەری previous/next وەک بەشێک لە هەمان زنجیرەی ٤٥ فایلدا دەکەون؛ هەروەها ١١ فایلە زیادەکەی کۆرسی ١ لە هەمان ڕیزدا دێن.
- مانیفێست تەنیا ٩ و ٤٠ وانەی ژمارەدار دەناسێنێت و بۆ هەموویان `runtimeCourseId` و `runtimeLessonKey` بەتاڵن.
- `laki-runtime.js` completion تەنیا بۆ ناسنامەی `laki-course-[12]` و `laki-course-[12]-lesson-NN.html` دەناسێت، و ژمارەی ١–٩ یان ١–٤٠ سنووردار دەکات. فایلە Proposed/Supplementary ـەکان نابێت وەک وانەی runtime تەواوبوون تۆمار بکرێن.
- پەڕەی کۆرسی ١ دەڵێت «٩ وانەی ژمارەدار»، بەڵام لە ژێر بەشی وانەکان ٢٠ لینک هەیە؛ پێویستە جیاوازیی وانەی ژمارەدار و پاشکۆ/ڕەشنووسی پێشنیارکراو لە UIدا ڕوون بکرێتەوە.

## ٦. چاکسازیی پێشنیارکراو

1. کاتالۆگی هەر کۆرسێک بە دوو بەش دابەش بکرێت: «وانە ژمارەدارەکان» و «پاشکۆ و ڕەشنووسی پێشنیارکراو».
2. مانیفێست بەرنامەی runtime و تەنیا وانە فەرمییەکان بگرێتەوە؛ فایلە Proposed/Supplementary ـەکان بە runtime lesson key مەبەسترێن.
3. previous/next لە reader تەنیا لە ناو هەمان جۆری بەشدا بڕوات؛ دوایین وانەی ژمارەدار نابێت بۆ پاشکۆی پێشنیارکراو بڕوات.
4. orphanی Course1 بە بڕیاری ڕوون یاخود لینک بکرێت و بە جۆری پاشکۆ بناسرێت، یان لە پەڕەی گشتی دوور بخرێتەوە؛ بەڵام فایلەکە بێ بەڵگە مەسڕدرێتەوە.
5. پێش migration/runtime، هەموو course ID و lesson key ـەکان بە مانیفێست، catalog، reader و server RPC هاوتا بکرێن.

## ٧. سنووری کار

ئەمە پشکنینی static لە GitHub branch ـە؛ هیچ فایلێکی کۆد لەم پاشکۆیەدا نەگۆڕدراوە. هیچ migration، DB write، deployment، seed، enrollment، progress write یان گۆڕینی main ئەنجام نەدراوە.

**بڕیاری پشکنین:** هەموو ٦٦ دەقی فێرخواز لە repository هەن، بەڵام کاتالۆگ و مانیفێست هاوتای تەواو نین. پێش چالاککردنی runtime دەبێت پەیوەندیی نێوان وانە ژمارەدار و پاشکۆکان لە reader و کاتالۆگدا ڕوون و یەکسان بکرێت.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
