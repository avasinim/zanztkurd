# پاشکۆی یەکگرتووی پێشکەوتن و بەڵگەکانی هەردوو کۆرسی لەکی — ٢٨ی کانوونی یەکەمی ٢٠٢٦

**کۆگای پڕۆژە:** `avasinim/zanztkurd`  
**لقی بنەڕەت لە کاتی دروستکردنی ئەم پاشکۆیە:** `main`  
**کۆمیتی بنەڕەت:** `963061b92105a23ddf9fa357233e8826f4027ef2`  
**مەبەست:** کۆکردنەوەی ئەو کارانەی تا ئەم بەروارە لەسەر کۆرسی ١ و ٢ی لەکی کراون، لەگەڵ بەڵگەی پشکنین، سنوورەکان و کارە ماوەکان. ئەم پاشکۆیە تۆماری بەڵگەییە؛ بە تەنیا هیچ وانەیەک لە runtime چالاک ناکات.

## ١. پوختەی دۆخی ڕاستەقینە

- پەڕە گشتییەکانی ڕێڕەوی لەکی و پەڕەی جیاوازی هەردوو کۆرس لە `main` هەن و لە GitHub Pages بڵاوکراونەتەوە.
- کۆرسی ١: ٩ ڕەشنووسی وانەی ژمارەدار، لەگەڵ مۆدیولی پشتیوانی و بابەتی پێشنیارکراو. ئەم ٩ وانەیە بەڵگەی تەواوبوونی سیلابسی مێژوویی ٢٥ وانە نین.
- کۆرسی ٢: ٤٠ ڕەشنووسی وانەی سۆرانی، لەگەڵ پاشکۆ و assessment. ژمارەی ٤٠ ژمارەی فایل/ڕەشنووسە، نە ژمارەی سیلابسی فەرمی؛ پەیوەندیی ٢٤ بابەتی مێژوویی و زنجیرەی ٣٥–٧٧ هێشتا دەبێت بە بەڵگە یەکلا بکرێتەوە.
- کۆی پێشبینینی runtime: ٤٩ وانە (٩ + ٤٠)، بەڵام هێشتا لە `lessons/index.json` و داتابەیسی learner runtime وەک دوو کۆرسی فەرمی تۆمار نەکراون.
- دەقی فێرخواز دەتوانێت بە سۆرانی بڵاوبکرێتەوە؛ نەبوونی دەنگی WAV یان پەسەندی قسەکەری هەرسین نابێت ڕێگریی بڵاوکردنەوەی دەقی سۆرانی بێت. ئەمە بە مانای پشتڕاستکردنەوەی هەموو نموونە زمانەوانییەکان نییە.

## ٢. بەڵگەی پێشبینینی ٤٩ وانە

لە workflow run `52309874274`، artifact ـی تاقیکردنەوەی تەنیا preview دروست کرا:

- ناوی artifact: `laki-test-only-preview-52309874274`
- Artifact ID: `18055823253`
- قەبارە: 330,531 bytes
- SHA-256: `fd79aff65c29c607941aa128aa44907c258a7287d822869b9dba24e4dea71bed`
- workflow لەسەر `main` و کۆمیتی `a71f7f7f85221cf32749c6c95e7724b9e544a88f` جێبەجێ کرا.

ئەنجامی ناو artifact:
- `preview-summary.json`: دۆخی `test_only_preview_not_database_import`؛ ٩ وانەی Course1 + ٤٠ وانەی Course2؛ ٤٩ assessment؛ نزیکەی 1,147,998 byte HTML.
- `preview-fidelity-audit.json`: ٤٩/٤٩ پشکنینی ساختاری سەرکەوتوو، ٠ شکستی پشکنین.
- `learner-draft-readiness.json`: ٤٩/٤٩ پشکنینی پێکهاتە و پەیوەندی assessment سەرکەوتوو.
- ٤٩ پەڕەی protected-shell دروست کراون؛ هەموویان `laki-runtime.js` و نیشانەی کۆرسیان هەبوو.
- `shell-preview-summary.json` بە ڕوونی دەڵێت `runtimeRegistration=false` و `databaseWrites=false`.

**سنووری ئەم سەرکەوتنە:** ئەمانە پشکنینی ساختاری و گونجاندنی فایلن؛ پشکنینی تەواوی زمانەوانی، پەسەندی سیلابس، تۆمارکردنی فێرخواز، تاقیکردنەوەی persisted progress یان چالاکسازیی production نین.

## ٣. ئاسایشی assessment و نمرەدان

پشکنینی artifact ـەکە ئەمانەی دۆزییەوە:
- ٤٩ assessment JSON لە سەرچاوەی گشتی هەن.
- ٢٤٥ خانەی `correctOption` و ٢٤٥ ڕوونکردنەوەی نمرەدان لە فایلە گشتییەکاندا هەن.
- `scoredQuizSafeToDeploy=false` و `assessmentRuntime=not_integrated`.
- پشکنینی HTMLی learner لەو preview ـەدا دەرخستنی answer keyی ڕاستەوخۆی نەدۆزییەوە، بەڵام ئەمە کلیلی وەڵام لە repo یان مێژووی Git ناشارێتەوە.

PR #519 بەڕێگای نمرەدانی لای browser لە خوێنەری گشتی لابرد و ئاگادارییەکی ڕوونی ناچالاکیی نمرەدان زیاد کرد. بەڵام answer key و grading explanation لە مێژووی گشتیی Git هێشتا هەن. بۆ scored quiz پێویستە کلیلی وەڵام لە server-only بپارێزرێت، grading لە server بکرێت، authorization/enrollment و RLS پشکنرێن و E2Eی synthetic تێپەڕێت. تا ئەو کاتە نمرەدانی فەرمی ناچالاک دەمێنێتەوە.

## ٤. بەڵگە و چاکسازییەکانی ناوەڕۆک

- PR #553: پشکنینی سەرچاوەیی Topic 20 بۆ دوو نموونەی پێکهاتەی وشە لە هەرسین؛ فۆرم و پەڕەی چاپکراو تۆمار کراون، ناکۆکیی ناونیشانی گروپی سەرچاوە بە ئاشکرا پارێزراوە، و هیچ گشتی‌کردنەوەیەک بۆ هەموو شێوەزارەکانی لەکی نەکراوە.
- PR #560: سەرچاوەی کۆرپەسی هەرسین (Belelli 2021، DOI `10.48564/unibafd-53x0k-zxv69`) و زانیاریی تۆمارکردنی دەنگ و transcript زیاد کرا؛ ڕوون کراوەتەوە کە transcript بۆ پشکنینی فۆرمی سەرچاوە بەکاردێت و دەنگ/پەسەندی قسەکەر مەرجی دەقی سۆرانی نییە. PR merged؛ merge commit `247e20f20f77e43f4a4f589eba3a5152338d7d0e`.
- PR #561: بەڵگەی سەرچاوە و metadataی کۆرپەس زیاتر ڕوون کراوەتەوە؛ PR merged بە commit `1c0baa95882b7d0bf6cea4a0d1f40cf18538e207`.
- PR #550: پۆلێنکردنی پاشکۆکانی Course1؛ جیاکردنەوەی وانەی بنەڕەتی لە مۆدیولی پشتیوان و بابەتی پێشنیارکراو.
- PR #545: ژمارەی پاشکۆکانی Course1 ڕاست کرایەوە.
- PR #519: ناچالاککردنی نمرەدانی لای browser و زیادکردنی validatorی fail-closed.
- توێژینەوەی Ahmadi et al. (2023) و کتێبی Belelli (2021) وەک بەڵگەی سنووردار بەکارهاتوون. ئەو بەڵگانە جیاوازیی نێوان نووسینی بەڵگەدار، ترانسکریپشنی توێژینەوەیی و پێشنیاری ڕێنمایی ئاڤاسین دەپارێزن؛ هیچ یەکێک بە تەنیا ستانداردی گشتیی ڕێنووسی لەکی ناساندووە.

## ٥. Migration history و هۆکاری وەستانی runtime activation

پشکنینی read-onlyی production و repo ئەمانەی پشتڕاست کردووەتەوە:
- production: ٦ کۆرس، ١٣٩ `lesson_content`، ١٤ enrollment، ٦١ progress row.
- هیچ course ID یان lesson row ـێکی Laki لە production یان test project نییە.
- `lessons/index.json` کۆرسی لەکی تۆمار ناکات؛ preview ـەکانیش بە ئاشکرا test-only ـن.
- production migration history: ٦٥ version؛ repo: ٣٦ فایل بە ٣٥ versionی جیاواز (دوو فایل versionی هاوبەشیان هەیە).
- تەنیا ٩ version ID هاوبەشن؛ ٥٦ versionی remote لە ناو migration directoryی ئێستادا نییە؛ ٢٦ versionی یەکتای local لە تۆماری productionدا نییە.
- لە پشکنینی ناوەڕۆکی SQLدا ٢٩ تۆماری remote لەگەڵ SQLی local دەگونجێن (هەندێک بە ناو/versionی جیاواز)؛ ٢ تۆماری هاوناو/هاوversion ناوەڕۆکیان جیاوازە. ئەم پەیوەندییە بەڵگەی یەکسانیی مێژووی migration نییە.
- PR #503 تۆماری ٣٤ migrationی remote-only وەک فایلە `.sql.txt` ـی ناچالاک لە `supabase/recovery/production-2026-12-28/` ئەرشیف کرد. ئەمانە لە migration directory دەرەوەن، هەندێک metadata/formattingی ڕەسەنیان نییە، و یەک فایل بەهۆی زانیاریی هەستیار پاککراوەتەوە. **هیچ‌کام نابێت جێبەجێ بکرێن.**
- workflowی `Supabase Preview` لە main بەهۆی `Remote migration versions not found in local migrations directory` شکستی هەیە.

### گەڕانی سەرچاوەی ڕەسەن

لە ٢٨ی کانوونی یەکەمی ٢٠٢٦دا:
- لقی پاشەکەوتکراوی پەیوەندیدار بە migration، ledger reconciliation و source recovery پشکنراون؛ چەند لق بە inventoryی ١٤، ١٦ یان ٣٥ فایل هەبوون.
- لە `fix/kelhuri-migration-source-reconciliation` هەمان lineageی ٣٥ فایل و migrationی کێڵهوری هەبوو، نە ٣٤ فایلە ڕەسەنە ونبووەکان.
- سێ ناوی migrationی remote-only لە دوو لقی پاشەکەوتکراودا بە پشکنینی path 404 بوون.
- گەڕانی کۆدی گشتیی GitHub بۆ سێ ناوی دیاریکراوی migration هیچ copyیەکی سەربەخۆی نەدۆزییەوە.
- ئەم گەڕانە بەڵگەی پشکنینی لقی ناسراو و سەرچاوە گشتییەکانە؛ بانگەشەی پشکنینی هەموو backupی دەرەکی یان private repository ناکرێت.

**پاراستنی داتابەیس:** تا دۆزینەوە و ڕێکخستنی سەرچاوەی ڕەسەن و یەکسانکردنی schema/security، هیچ `migration repair`، `db push`، `reset`، `apply_migration` یان production write ئەنجام نەدراوە و نابێت بە خۆڕایی بکرێت.

## ٦. بەڵگەنامە و پاشکۆ پەیوەندیدارەکان

ئەم پاشکۆیە جێگرەوەی ئەو تۆمارانە نییە؛ ئەوانە وردەکاریی تایبەتی خۆیان دەپارێزن:
- `laki/archive/Laki_Both_Courses_Integrated_Publication_Readiness_2026-12-27.md`
- `laki/archive/Laki_Runtime_Integration_Gap_Audit_2026-12-28.md`
- `laki/archive/Course1_Syllabus_Coverage_Reconciliation_2026-12-28.md`
- `laki/archive/Course1_21_File_Inventory_and_Sorani_Content_Closeout_2026-12-27.md`
- `laki/archive/Course2_Lessons01_40_Sorani_Draft_Review_Closeout_2026-12-27.md`
- `laki/archive/Course2_24_Themes_to_40_Drafts_Initial_Crosswalk_2026-12-27.md`
- `laki/archive/Laki_Course1_Supplement_Classification_Audit_2026-12-28.md`
- `laki/archive/Laki_PR519_Client_Scoring_Hold_and_Live_Closeout_2026-12-28.md`
- `laki/archive/Topic20_Harsini_Compounds_Evidence_Crosscheck_2026-12-28.md`
- Issue #565: https://github.com/avasinim/zanztkurd/issues/565 — تۆماری هەنگاوەکانی migration recovery و بۆشاییەکانی runtime activation.

## ٧. کارە ماوەکان بە ڕیزبەندیی پێویستی

1. دۆزینەوەی سەرچاوەی ڕەسەنی ٣٤ migrationی remote-only و چارەسەرکردنی migration history بە reviewی ورد؛ هیچ replayی فایلە `.sql.txt` ـەکان مەکەن.
2. یەکسانکردنی test/staging security و schema لەگەڵ production بە پشکنینی پارێزراو و بێ داتای فێرخواز.
3. دیاریکردنی canonical course ID و lesson key بۆ هەردوو کۆرس؛ گواستنەوەی ٤٩ ڕەشنووسی Markdown بۆ contractی `lesson_content.content_html` بە adapterی پشکنراو.
4. تۆمارکردنی کۆرس و ڕیزبەندیی وانەکان لە staging؛ زیادکردنی completion sequence، RLS و authorization.
5. گواستنەوەی answer key بۆ server-only و جێبەجێکردنی server-side grading؛ تاقیکردنەوەی enrolled/non-enrolled، prerequisite، completion و abuse.
6. QAی سۆرانی، RTL/Unicode، مۆبایل، چاپ و accessibility؛ پێداچوونەوەی زمانەوانیی هەر وانە بە locatorی سەرچاوە.
7. یەکلاکردنەوەی سیلابسی Course1 و Course2؛ جیاکردنەوەی ڕەشنووسی ئێستا لە ژمارە و ناونیشانی فەرمی.
8. تەنیا دوای CI و staging E2Eی سەرکەوتوو، پلان و بڕیاری deploymentی production.

## ٨. ئەوەی ئەم پاشکۆیە نایڵێت

- ناڵێت هەردوو کۆرس لە learner dashboard یان runtime چالاکن.
- ناڵێت ٤٩ وانە بە تەواوی لە ڕووی زمانەوانی و سیلابس پەسەند کراون.
- ناڵێت scored quiz ئامادەی deployment ـە.
- ناڵێت migration history چارەسەر کراوە.
- هیچ قسەیەک لەسەر زیادکردنی دەنگ، approvalی قسەکەر، یان وەرگێڕانی دەقی فێرخواز بۆ لەکی وەک مەرجی دەقی سۆرانی نییە.

**بڕیاری پاشکۆ:** پێشکەوتنی ناوەڕۆک، پشکنینی ساختاری ٤٩ وانە، بەڵگەی توێژینەوە و recovery audit بە یەک تۆمار کۆکرانەوە. پەڕە گشتییەکان بڵاوکراونەتەوە؛ چالاکسازیی learner runtime و production هێشتا بەهۆی بۆشاییی registration، assessment security و migration governance ڕانەگەیشتووە.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو



## ٩. پاشکۆی نوێکردنەوەی Course1 و پشکنینی CI — ٢٨ی کانوونی یەکەمی ٢٠٢٦

### چاکسازییە تێکەڵکراوەکان
- PR #619: ڕوونکردنەوەی بەڵگەی Table 5ی بزوێنی /i/ لە وێنەی چاپکراوی p.54؛ پاشکۆی inventory نوێ کراوەتەوە. تێکەڵکراوە.
- PR #621: لە وانەی ٠٤ پرسیاری ٨ بە «text layerی PDF» سنووردار کرا؛ وەڵامی `qwi.rān.xwan` لەگەڵ assessment JSON یەکسانە. کلیلی پرسیاری ٥ بێ گۆڕانکاریی ناخوازی گەڕێندرایەوە. تێکەڵکراوە.
- PR #622: پاشکۆی Course1 بۆ پشکنینی وانەکانی ٠٤ و ٠٧–٠٩ و سنووری بەڵگە زیاد کرا؛ تەنیا فایلێکی ئەرشیفی Markdown گۆڕا. تێکەڵکراوە بە commit `37cdab1499a3cb6d4b291358a008061785de588d`.
- پشکنینی کۆمیتی PR #622: `validate`، `preview-adapter` و `validate-laki-pathway` سەرکەوتوون؛ `Supabase Preview` بەهۆی دۆخی preview جێبەجێ نەکرا لە PR.

### پشکنینی دوای تێکەڵکردن
لە check-runی کۆمیتی main بە SHAی `37cdab1499a3cb6d4b291358a008061785de588d`:
- `build`: success
- `preview-adapter`: success
- `validate`: success
- `validate-laki-pathway`: success
- `enforce-noindex`: success
- `report-build-status`: success
- `Supabase Preview`: failure؛ هەمان کێشەی ناسراوی migration versions not found in local migrations directory.
- `deploy`: cancelled؛ بۆیە ئەم check-runە بەڵگەی deployی تەواو نییە.
- `probe`: لە کاتی تۆمارکردنی ئەم پاشکۆیەدا in progress بوو؛ لە ئەنجامی deploymentدا هیچ بانگەشەیەک ناکرێت.

### دۆخی ناوەڕۆکی Course1
- ٩ وانەی ژمارەدار و assessmentی هەر یەک لە manifestدا هەن؛ هەموو runtime ID و lesson key ـەکان بە مەبەست `null` ـن.
- مۆدیولی «سیستەمی نووسین و ڕێنووسی پڕۆژەی ئاڤاسین» و چەند ڕەشنووسی Topic 06/15/20/24/25 لە readerدا وەک پاشکۆ/پێشنیار بەردەستن؛ ئەمانە نابێت بە وانەی ژمارەدار و پەسەندکراو هەژمار بکرێن.
- سیلابسی مێژوویی ٢٥ بابەت بە تەواوی بە ناونیشان و ناوەڕۆکی تاک‌تاک نەگەڕێندراوەتەوە؛ هیچ ناونیشانێک لە خۆمانەوە دانانرێت.
- جیاوازیی `qwi.rān.xwan` و `gwi.rān.xwan` لە text layer و وێنەی چاپکراوی p.63 هێشتا کراوەیە و پێویستی بە پشکنینی وێنەی ڕەسەن هەیە.

### بڕیاری پاراستن
ئەم پاشکۆیە تەنیا بەڵگەی گۆڕانکارییەکان و دۆخی CI نوێ دەکاتەوە. هیچ runtime registration، assessment import، Supabase write، migration repair، enrollment یان production data change ئەنجام نەدراوە. بە تایبەتی، شکستی `Supabase Preview` و هەڵوەشاندنەوەی `deploy` بە شێوەی ڕوون تۆمار کراون؛ سەرکەوتنی static validation نابێت بە چالاکبوونی کۆرس یان deployment لێک بدرێتەوە.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## ١١. ڕوونکردنەوەی بۆشایی Diphthongs/Glides لە Course1 — ٢٩ی کانوونی یەکەمی ٢٠٢٦

پشکنینی دەقی تەواوی `laki/learner-drafts/Course1_Lesson02_Harsin_Vowel_System_Learner_Draft_2026-12-21.md` دەرخست کە بابەتی diphthong بە تەواوی لە کۆرسدا غایب نییە:
- پرسیاری ٥ی وانەی ٠٢ بە ئاماژە بە Belelli (2021، §2.3) زنجیرەکانی `/ey/` و `/wi/` دەهێنێتەوە و هۆکاری نەناسینی خۆکارانەیان وەک diphthong یان فۆنیمی سەربەخۆ دەپرسی.
- بەشی ٩ی هەمان وانە پرسیاری شیکاری و کلیلی وەڵامی ئەم خاڵە هەیە؛ وەڵامەکە دەڵێت سەرچاوە لە زۆربەی دۆخەکاندا ئەم زنجیرانە وەک پێکهاتەی VC/CV یان کۆمەڵەی دەنگی شیکاری دەکات.
- وانەی ٠٢ هەروەها inventoryی هەرسین و نیشانەی درێژیی بزوێن جیا دەکاتەوە و ئاگاداری دەدات کە درێژیی فۆنێتیکی بە خۆکارانە نابێت ببێتە پیتی جیاوازیی ڕێنووسی ئاڤاسین.

**ڕاستکردنەوەی دۆخی سیلابس:** بۆشاییی پێشوو نابێت بە «نەبوونی بابەتی diphthong/glide» تێبگەیەنرێت. دۆخی دروست ئەوەیە کە باسێکی سەرەتایی و بەڵگەدار لە وانەی ٠٢ هەیە، بەڵام وانەیەکی سەربەخۆی diphthong/glide نییە و پێویستە مەودای درێژیی بزوێن و glide بە پشکنینی تەواوی §2.3 و locatorی نموونەکان هەڵبسەنگێندرێت. هیچ نموونە، inventory یان یاسای نوێ لەم پاشکۆیەدا زیاد نەکراوە.

ئەم بەڵگەیە تەنیا بۆ Harsin ـە؛ داتای Kuhdasht یان شێوەزارەکانی تر نابێت تێکەڵ بکرێت. هیچ وانەی ژمارەدار، assessment، runtime key، enrollment، Supabase schema یان production data ناگۆڕێت.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## ١٢. پاشکۆی پشکنینی Topic 06/15 و دۆخی CI — ٢٩ی کانوونی یەکەمی ٢٠٢٦

### پشکنینی ناوەڕۆکی Topic 06
پەڕگەی `Course1_Proposed_Topic06_Grapheme_Evidence_and_Inventory_Method_Learner_Draft_2026-12-23.md` دووبارە خوێندرایەوە. ناوەڕۆکەکە جیاوازیی نێوان فۆرمی سەرچاوە، دەنگ، ترانسکریپشن، شیکردنەوەی فۆنۆلۆژی و گرافیمی کاندید دەپارێزێت. نموونەکانی DEMO بە ڕوونی ساختە و ڕێکارین و هیچ ئەلفبێ یان گرافیمی لەکی پەسەند ناکات. بڕیاری پۆلێنکردن: وەک پاشکۆ/مۆدیولی ڕێکار بمێنێتەوە، نە وانەی ژمارەدار.

### پشکنینی ناوەڕۆکی Topic 15
ڕەشنووسی `Course1_Proposed_Topic15_Sound_Writing_Correspondence_Evidence_Learner_Draft_2026-12-23.md` جیاوازیی فۆرمی سەرچاوە، ترانسکریپشن، segmentation و gloss دەپارێزێت و هاوتاییی یەک‌بەیەک دانانێت. بەڵام کەیس‌ستەدیی کۆرپەسەکە نموونەی وشەیی locatorدار لە خودی کۆرپەس نادات؛ بۆیە هیچ بانگەشەی هاوتاییی دەنگ/گرافیم لەو وانەیەوە پشتڕاست ناکرێتەوە. بڕیاری پۆلێنکردن: ڕەشنووسی پێشنیارکراو بمێنێتەوە تا نموونەی ڕاستەقینە و locatorی چاپ/دەنگ زیاد بکرێت؛ نابێت بە یاسای ڕێنووسی پەسەندکراو بڵاو بکرێتەوە.

### پشکنینی CIی commitی `76652b802c0d6fae9a545af14324b242e694212e`
لە کاتی پشکنینی سەرەتای ئەم پاشکۆیە:
- `build`، `validate`، `validate-laki-pathway`، `preview-adapter` و `enforce-noindex`: success.
- `Supabase Preview`: failure بەهۆی migration-history drift.
- `probe`: لە پشکنین‌دابوو و `deploy`: queued؛ ئەو دۆخانە بەڵگەی deploymentی تەواو نەبوون.

### بڕیاری پاراستن
ئەم پاشکۆیە تەنیا پشکنینی ناوەڕۆک و دۆخی CI تۆمار دەکات. هیچ ژمارەی وانە، سیلابسی فەرمی، inventoryی گرافیم، assessment، runtime key، enrollment، Supabase schema یان production data ناگۆڕێت. چالاکسازیی learner runtime هێشتا بە migration governance، course registration، mappingی وانەکان و assessment security وەستاوە.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## پاشکۆی ٣٠ی کانوونی یەکەم ٢٠٢٦ — لابردنی کلیلی نمرەدان لە بانکە گشتییەکانی لاکی

- لە PR #712، هەموو ٤٩ فایلە JSON ـی laki/assessments/ بۆ ڕاهێنانی بێ‌نمرە گۆڕدران؛ ٢٤٤ پرسیار پارێزراون، بەڵام ٤٨٨ خانەی correctOption و explanation لابراون.
- هەر فایلێک status=unscored_practice_only و scoringEnabled=false هەیە؛ ڕێنماییی فێرخواز دەڵێت ئەم بانکە تەنیا بۆ ڕاهێنانی بێ‌نمرەیە. هیچ وەڵامی ڕاست یان شیکردنەوەی نمرەدان لە JSON ـە گشتییەکاندا نییە.
- پشکنینەکان نوێ کرانەوە: content-manifest، pathway، runtime-preview، security audit، readiness، unit tests و live smoke. پەڕەی کۆرسی ١ و ٢ ئێستا بە ڕوونی بێ‌نمرەبوونی ڕاهێنانەکان و ناچالاکبوونی نمرەدان دەردەخەن.
- ئەم پاککردنەوەیە مێژووی Git ناگۆڕێت؛ کلیلی کۆن لە کۆمیتە گشتییەکانی پێشوو دەرکەوتووە، بۆیە وشەسازی و هەڵبژاردەی ئەم ٢٤٤ پرسیارە نابێت بۆ هەڵسەنگاندنی نمرەدار بەکاربهێنرێت.
- ٩ پەڕگەی مامۆستا/توێژینەوە هێشتا لە برانچی گشتیی PR #144 ـی کراوەدا هەن. ئەم PR ـە نەیانسڕیوەتەوە و نەیگواستووەتەوە؛ پێویستە پێش هەر پاککردنەوەیەکی داهاتوو ڕێگای ئەرشیفی تایبەت بۆیان دابین بکرێت.
- دۆخی پڕۆژە: PR #712 و PR #708 هەردووکیان Draft و نەmergeکراون؛ هیچ deployment، Pages setting، Supabase، production database یان student data نەگۆڕدراوە. نمرەدان هێشتا ناچالاکە و runtime هێشتا تۆمار نەکراوە.
