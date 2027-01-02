# پێداچوونەوەی تەکنیکی بۆ تۆمارکردن و پێشکەوتنی کۆرسی دستور زمانی کوردی

**دۆخی ئێستا — 2027-01-02، دوای PR #963 و #964:** کۆرسی ٢٠ وانەیی لە main و GitHub Pages چالاکە؛ پەڕەکانی وانە بۆ خوێندنەوە گشتییە و UIی خۆتۆمارکردن/پێشکەوتن بۆ داشبۆرد و پەڕەکانی وانە زیاد کراوە. Migrationی `20270102071116_add_kurdish_grammar_20_progress` لە Test و Production جێبەجێ و پشتڕاست کراوەتەوە. پشکنینی liveی دوای PR #964 هەموو ٢٣ ڕێڕەوی کۆرس و پشکنینی داشبۆردی گشتی بە PASS تەواو کردووە. هێشتا هیچ تاقیکردنەوەی end-to-end بە هەژماری خوێندکاری ڕاستەقینە نەکراوە؛ هیچ enrollment یان lesson_progressی خوێندکار دروست نەکراوە. ئەم بەڵگەنامەیە تۆماری پشکنینی کۆدە و سنووری تاقیکردنەوەکانە.

> **تێبینیی کاتی و مێژوویی:** بەشەکانی خوارەوە تۆماری قۆناغە جیاوازەکانی پشکنینن؛ هەندێک لە دێڕە کۆنەکان وەک «هێشتا نییە» یان «هیچ migrationێک نەکراوە» تەنها بۆ کاتی نووسینی ئەو بەشە دروست بوون. دۆخی ئێستا لە سەرەوە و لە دوا checkpoint ـەکاندا دیاری کراوە: migration لە Test جێبەجێ و پشتڕاست کراوەتەوە، بەڵام لە Production نەکراوە؛ UI لە branch/PR #963 ـە و هێشتا لە main/live نییە. بەشی «CLI migration scaffold» تەنها قۆناغی دروستکردنی فایل و replayی disposable تۆمار دەکات؛ دێڕەکانی «هیچ migrationێک بۆ Test نەچووە» پێش جێبەجێکردنی دواتری Test نووسراون و نابێت وەک دۆخی ئێستا بخوێندرێنەوە.

## بەڵگەی پشکنینی کۆد

- `courses/kurdish-grammar/lesson-01.html` تا `lesson-20.html` لە branchی کاردا هەموویان CDNی Supabase، `supabase-config.js`، `script.js` و `kurdish-grammar-progress.js` بار دەکەن؛ ئەم پەیوەستکردنە لە main/liveدا هێشتا نییە.
- کارتی `kurdishGrammarCourseCard` لە branchی کاردا status، progress bar، enrollment button و mappingی `COURSES` بە ناسنامەی `kurdish-grammar-20`ی هەیە؛ main/live هێشتا وەشانی پێشووی static ـە.
- `supabase/schema.sql` فەنکشنی `enroll_in_course(text)` بە پشکنینی بوونی کۆرس لە `public.courses` بەکاردەهێنێت.
- `complete_lesson(text,text)` لیستی ناسراوی course ID و lesson key هەیە؛ بۆیە زیادکردنی کارت یان جاڤاسکریپت بە تەنها بەس نییە.
- نموونەی پێشکەوتنی کەڵهوڕی `courses/kelhuri-grammar/kelhuri-progress.js` ـە؛ دەتوانرێت وەک نموونەی UI بخوێندرێتەوە، بەڵام ID، ڕێڕەوی فایل و کلیلی وانەکانی نابێت بۆ کۆرسی جیاواز کۆپی بکرێن.

## بەڵگەی live و CI

- Workflowی `Kurdish grammar course live smoke check`، run `53262367492`، لە 2027-01-02 بە success تەواو بوو.
- لۆگی job `164944084961` دەڵێت هەموو ٢٣ ڕێڕەوی گشتی HTTP 200یان وەرگرتووە: index، learning، catalog و ٢٠ وانە.
- هەمان live smoke ناوەڕۆکی نوێی ئاگادارکردنەوەی `learning.html` پشتڕاست کردەوە و دەقی کۆنی هەڵەی خۆتۆمارکردن ڕەت کردەوە.
- Workflowی navigation `53262367526` و پشکنینی isolated Laki preview `53262367559` هەردووکیان success بوون.
- وەرگرتنی وێبی سەربەخۆ لە هەمان کاتدا هێشتا دەقی کۆنی ئاگادارکردنەوەی پیشان دا؛ ئەم جیاوازییە وەک crawler/cache discrepancy تۆمار دەکرێت، نەک بەڵگەی deployment failure. لۆگی live smokeی GitHub بە داواکاریی HTTPی ڕاستەوخۆ و ناوەڕۆکی نوێ success ـە.

## پشکنینی ژینگەی تاقیکردنەوە — read-only

- پڕۆژەی `zanztkurd-kurmanji-test` لە Supabase بە دۆخی `ACTIVE_HEALTHY` دۆزرایەوە؛ پڕۆژەی production بە هیچ شێوەیەک بۆ ئەم پشکنینە بەکارنەهاتووە.
- `public.courses` لە testدا کۆرسی کورمانجی و کەڵهوڕی تێدایە؛ `kelhuri-grammar-20` و `kelhuri-orthography-12` ناسنامەی جیاوازن. ناسنامەی پێشنیارکراوی `kurdish-grammar-20` لە لیستی ئێستای کۆرسەکاندا نییە.
- `public.enrollments`، `public.lesson_progress` و `public.profiles` لە پشکنینی خشتەکاندا ٠ ڕیزیان هەبوو؛ هیچ داتای خوێندکاری تاقیکردنەوەیی لەوانەدا نەبوو.
- لە Testدا `public.complete_lesson(text,text)` تەنها wrapperێکی `SECURITY INVOKER` ـە و بانگی `private.complete_lesson_impl(text,text)` دەکات؛ implementation ـەکە `SECURITY DEFINER` و `search_path` ـی بەتاڵی هەیە. ئەمە لە وەشانی production جیاوازە؛ نابێت functionی production بەسەر Testدا بنووسرێتەوە.
- Implementationی ئێستا کلیلی وانەکانی کورمانجی و کەڵهوڕ دەناسێت، بەڵام کۆرسی نوێی `آموزش زبان کوردی` و کلیلی `lesson-01.html` تا `lesson-20.html`ی ئەو پەڕانەی `courses/kurdish-grammar/` بە ناوی course IDی سەربەخۆ تێدا نییە.
- لە 2027-01-02 migrationی زیادکردنی `kurdish-grammar-20` لە Test جێبەجێ کرا؛ هیچ enrollment، lesson_progress، profile یان داتای قوتابی دروست/گۆڕدراوە نییە.

## پشکنینی وردی ڕێڕەوی پێشکەوتن — 2027-01-02

- پشکنینی نوێی `private.complete_lesson_impl(text,text)` لە Testدا پشتڕاستی کردەوە کە ناسنامەکانی `kelhuri-grammar-20` و `kelhuri-orthography-12` بە شێوەی تایبەتی لە functionەکەدا هەن. `kelhuri-grammar-20` بۆ کۆرسی کەڵهوڕە؛ بۆیە بە هیچ شێوەیەک نابێت بۆ کۆرسی فارسی‌زمانی `آموزش زبان کوردی` بەکاربهێنرێت.
- لە Testدا wrapperی گشتی `public.complete_lesson` بەڕاستی `SECURITY INVOKER` ـە و تەنها بانگی helperی ناو `private` دەکات. Helperەکە `SECURITY DEFINER` ـە و `SET search_path TO ''`ی هەیە؛ ئەم جیاوازییە دەبێت لە هەر زیادکردنێکدا بپارێزرێت و پێش گۆڕانکارییەک لە production بە شێوەی جیاواز پشتڕاست بکرێتەوە.
- Functionی تاقیکردنەوە بۆ زۆربەی کۆرسەکان `has_completed_lesson_prefix` بەکاردەهێنێت؛ تاقیکردنەوەی نوێ دەبێت ڕیزبەندیی وانەکان، ڕەتکردنەوەی وانەی پێشوو، دووبارە نیشانکردنی هەمان وانە، تەواوبوونی کۆرس لە ٢٠ وانەدا، و پاراستنی داتای بەکارهێنەری تر بپشکنێت.
- ناسنامەی `kurdish-grammar-20` هێشتا تەنها ناوی پێشنیارکراوە؛ پێش هەر migrationێک دەبێت لە schemaی بنەڕەتی و Testدا دووبارەبوونەوەی نەبوونی پشتڕاست بکرێتەوە.
- Supabase CLI لەم ژینگەی کارکردنەدا دانەمەزراوە. هەوڵی وەرگرتنی وەشانی نوێ لە ڕێگەی `npx` بە timeout کۆتایی هات؛ بۆیە هیچ migration fileێک بە دەستی دروست نەکراوە. پێویستە CLI بە شێوەی دروست ئامادە بکرێت و `supabase migration new` بۆ دروستکردنی ناوی migration بەکاربهێنرێت.
- پشکنینی changelogی Supabase تێبینییەکی گرنگی دۆزییەوە: CLI v3 لە 2026-11-04ەوە بە شێوەی بنەڕەتی بۆ local کار دەکات و پێش گۆڕانکاریی hosted داوای پشتڕاستکردنەوە دەکات. پێش بەکارهێنانی CLI دەبێت فەرمان و flagەکان بە `--help` بپشکنرێن؛ هیچ flagێکی کۆن یان بانگکردنی hosted بە گومانەوە بەکارنەهێنرێت.

## پێویستییەکانی جێبەجێکردن

1. پشتڕاستکردنەوەی ناسنامەی یەکتای کۆرس؛ `kurdish-grammar-20` تەنها پێشنیارە تا لە Test و schemaی بنەڕەتی دووبارەبوونەوەی نەبێت.
2. زیادکردنی ڕیزی کۆرس بە کۆی ٢٠ وانە و کلیلی `lesson-01.html` تا `lesson-20.html`.
3. لە Testدا زیادکردنی branchی ئەم course IDیە لە `private.complete_lesson_impl`؛ پاراستنی wrapperی `SECURITY INVOKER`، دۆخی `SECURITY DEFINER`ی helper، `search_path`ی بەتاڵ، گەڕانەوەی تەنها بۆ خاوەن داتا، و پشکنینی تەواوکردنی وانەکان بە ڕیز.
4. زیادکردنی ڕێکخستنی کۆرس لە `student-dashboard.html`، بە total برابر 20، بەستەری فێربوون، و دۆخی تۆماربوون/پێشکەوتن.
5. زیادکردنی کلایەنتی پێشکەوتن بۆ هەموو ٢٠ پەڕە؛ تەنها بۆ هەژماری پشتڕاستکراو و خوێندکاری تۆمارکراو. هیچ ناوەڕۆکی وانە نابێت بە هۆی تۆمارکردنی پێشکەوتن قوفڵ بکرێت.
6. تاقیکردنەوەی migration replay و sequential completion بە synthetic learner لە ژینگەی disposable/test؛ پاشان validator و live smoke نوێ بکرێنەوە.
7. پێش هەر گواستنەوەیەک بۆ production، پشکنینی security و approvalی جیاواز پێویستە؛ هیچ production migration بە مۆڵەتی بەردەوامی گشتیی repo ڕێگەپێدراو نییە.

## سنووری پاراستن

- هیچ migrationێک لەم پشکنینەدا دروست نەکراوە یان جێبەجێ نەکراوە.
- هیچ داتای production، تۆماربوونی خوێندکار، هەژمار، نهێنی یان settingێک نەگۆڕدراوە.
- تا پێش مۆڵەتی جیاواز بۆ کاری production، دۆخی بەردەستبوون هەر ئەوەیە: وانەکان بۆ خوێندنەوە بەردەستن؛ خۆتۆمارکردن و پێشکەوتنی تایبەتی چالاک نین.

## پشکنینی ڕێکخستنی frontend و داشبۆرد — 2027-01-02

- کارتی `kurdishGrammarCourseCard` لە `student-dashboard.html` هەیە، بەڵام تەنها بەستەری پەڕەی کۆرسە؛ هیچ `status`، `progress` یان دوگمەی خۆتۆمارکردنی تایبەت بەو کۆرسەی تێدا نییە.
- شێوازی `COURSES` لە سکریپتی داشبۆرددا ناسنامەی `kurdish-grammar-20`ی تێدا نییە؛ هەروەها mappingی `requestedCourse` بۆ هایلایتکردنی کارتی کۆرس ئەم ناسنامەیە ناناسێت.
- هەموو پەڕەکانی `courses/kurdish-grammar/lesson-01.html` تا وانەی ٢٠ تەنها `../../script.js` بار دەکەن. بە پێچەوانەوە، پەڕەکانی کەڵهوڕی Supabase client، `supabase-config.js` و `kelhuri-progress.js` بار دەکەن. ئەمە پشتڕاست دەکاتەوە کە وانەکانی کۆرسی فارسی‌زمانی نوێ هێشتا هیچ progress client ـێکیان نییە.
- `script.js` لیستی وانە پارێزراوەکانی خۆی بە pattern ـی ناوی فایل دەناسێت؛ `lesson-01.html`ی کۆرسی نوێ لەو لیستەدا نییە. نابێت بە شێوەی گشتی ئەم pattern ـە زیاد بکرێت، چونکە ناوی `lesson-01.html` لە کۆرسی کەڵهوڕیشدا بەکاردێت و پەڕەکانی کۆرسی نوێ دەبێت بۆ خوێندنەوەی گشتی بمێننەوە.
- هەر progress clientێکی داهاتوو دەبێت بە ڕێڕەوی فولدەری کۆرسەکە ناسنامەی کۆرس دیاری بکات، نەک تەنها بە basename؛ ئەمە ڕێگری دەکات لە تێکەڵکردنی `lesson-01.html`ی کەڵهوڕی و `lesson-01.html`ی کۆرسی دستور زمانی کوردی.
- پێش چالاککردنی frontend، پێویستە backendی تایبەت بە `kurdish-grammar-20` لە Testدا بە شێوەی پارێزراو و بە synthetic learner تاقی بکرێتەوە. تا ئەو کاتە، کارتی ستاتیکی و دەستگەیشتنی خوێندنەوە دەبێت وەک خۆی بمێنێتەوە و هیچ دوگمەیەکی خۆتۆمارکردنی کارنەکراو زیاد نەکرێت.

## پشکنینی Security Advisorsی پڕۆژەی Test — 2027-01-02

- Security Advisor لە `zanztkurd-kurmanji-test`دا ٢ جۆر تێبینیی هەبوو: ٧ فەنکشنی `SECURITY DEFINER` لە schemaی `public` کە `authenticated` دەتوانێت بانگیان بکات؛ هەروەها چالاک‌نەبوونی Leaked Password Protection.
- فەنکشنەکانی دۆزراوە بریتین لە `admin_list_enrollments`، `admin_list_progress`، `admin_list_users`، `admin_set_enrollment_status`، `enroll_in_course`، `is_site_owner` و `student_has_enrollment`.
- پشکنینی read-onlyی definition و privilege پشتڕاستی کردەوە کە هەموو ئەم فەنکشنانە `search_path`ی بەتاڵیان هەیە و `anon` مۆڵەتی `EXECUTE`ی نییە؛ `authenticated` مۆڵەتی بانگکردنیان هەیە. فەنکشنە admin ـەکان پێش گەڕاندنەوەی داتا `is_site_owner()` پشکنین دەکەن؛ `enroll_in_course`ش `auth.uid()` و پشتڕاستکردنەوەی هەژمار پشکنین دەکات و تەنها بۆ خاوەن هەژمارەکە تۆمار دروست دەکات.
- ئەم Advisor warning ـە بەخۆی بەڵگەی exploit نییە، بەڵام هەر فەنکشنی `SECURITY DEFINER`ی public دەبێت بە چاودێری و reviewی authorization بمێنێتەوە. بەتایبەتی پێش بەکارهێنانی `enroll_in_course` بۆ کۆرسی نوێ، دەبێت authorization و course existence لە Testدا بە synthetic learner تاقی بکرێنەوە.
- دوو تێبینیی performance لەسەر indexی بەکارهێنەنەکراوی `enrollments_course_id_idx` و `lesson_progress_course_id_idx` تۆمار کرا؛ لە پەیوەندی بە کارەکەی ئێمەدا هیچ indexێک نەسڕدرایەوە.
- ئەم Advisor ـانە تەنها بۆ Test و لە 2027-01-02 کۆکراونەتەوە؛ هیچ ڕێکخستنێک، function، password policy یان schema نەگۆڕدرا. هەمان پشکنین بۆ production جیاوازە و بە مۆڵەتی جیاواز پێویستە.

## پشکنینی ژوورتر بۆ schema و ڕێڕەوی completion — 2027-01-02

### دۆخی ڕاستەقینەی تۆماری کۆرسەکان لە Test

- Queryی ڕاستەوخۆی `public.courses` ٧ کۆرسی تۆمارکراوی دۆزییەوە: `kelhuri-grammar-20`، `kelhuri-orthography-12`، دوو کۆرسی کورمانجی، `kurmanji-dengnasi-27`، `orthography-kurdik` و `phonetics-phonology-kurdik`.
- `kurdish-grammar-20` لەو ٧ ناسنامەیەدا نییە؛ ئەمە بە queryی ناوەڕۆکی خشتە پشتڕاست کراوەتەوە، نەک تەنها بە پێشبینی یان لە ژماردنی rowsی metadata.
- `public.courses.id` کلیلی سەرەکیی `text`ە؛ `enrollments` و `lesson_progress` هەردووکیان foreign keyیان بۆ `courses.id` هەیە. بۆیە تۆماری کۆرس دەبێت پێش هەر خۆتۆمارکردن یان completion زیاد بکرێت.

### شێوازی پارێزراوی completion لە Test

- `public.complete_lesson(text,text)` فەنکشنێکی `SECURITY INVOKER`ە و `search_path`ی بەتاڵی هەیە؛ تەنها بانگکردنی `private.complete_lesson_impl` دەکات.
- `private.complete_lesson_impl(text,text)` فەنکشنی `SECURITY DEFINER`ە، `search_path`ی بەتاڵی هەیە، `anon` ناتوانێت بانگی بکات و `authenticated` دەتوانێت. لە ناوەوە `auth.uid()`، پشتڕاستکردنەوەی هەژمار، تۆماربوونی خوێندکار و پێش‌تێپەڕاندنی وانەکان بە ڕیز پشکنین دەکات.
- helper ـەکە هێشتا branchی `kurdish-grammar-20`ی تێدا نییە. branchی کەڵهوڕی `lesson-01.html` تا `lesson-20.html` بەکاردهێنێت؛ کۆرسی فارسی‌زمانی نوێش هەمان شێوازی ناوی فایلەکان بەکاردهێنێت، بەڵام دەبێت بە course IDی جیاواز بناسرێت. لە `lesson_progress`دا ناسنامەی کۆرس بەشێکە لە primary key، بۆیە دوو کۆرس بە هەمان lesson key تێکەڵ نابن.
- helper ـەکە لە کۆتایی، ژمارەی تەواوکردن لە `lesson_progress` دەژمێرێت و تەنها ئەو کۆرسانەی لە لیستی completion ـدا هەن دەتوانن enrollment ـیان بگۆڕدرێت بۆ `completed`. بۆ کۆرسی نوێ، زیادکردنی branch لە دروستکردنی `lesson_order`دا بەس نییە؛ دەبێت ناسنامەکە لە لیستی کۆرسانی ژماردنی completion ـیش زیاد بکرێت.
- `has_completed_lesson_prefix` فەنکشنێکی `SECURITY INVOKER` و `IMMUTABLE`ە؛ پێش‌تێپەڕاندنی هەموو وانە پێشووەکان بە ڕیز دڵنیادەکاتەوە. دەتوانرێت هەمان یاسا بۆ ٢٠ وانەی ئەم کۆرسە بەکاربهێنرێت، بە مەرجی ئەوەی `lesson_order`ی دروست بۆ ناسنامەی نوێ پێناسە بکرێت.
- RLS لەسەر `courses`، `enrollments`، `lesson_progress` و `lesson_content` چالاکە. سیاسەتەکانی `enrollments` و `lesson_progress` خوێندنەوە بە خاوەن `auth.uid()` یان خاوەنماڵپەڕ سنوردار دەکەن. هیچ policy، grant یان function لەم پشکنینەدا نەگۆڕدرا.
- پەڕەکانی ئەم کۆرسە HTMLی ئاشکران، نەک `lesson_content`ی داتابەیس؛ بۆیە نابێت بە زیادکردنی ڕیزی `lesson_content` ناوەڕۆکی وانەکان قوفڵ بکرێت. ڕێڕەوی پێشکەوتن دەبێت تەنها enrollment و lesson completion تۆمار بکات، بەبێ گۆڕینی دەستگەیشتنی خوێندنەوە.

### ڕێگریکردن لە migrationی نادروست

- ڕێنمایی فەرمیی CLI پشتڕاست دەکاتەوە کە `supabase migration new <name>` فایلێکی بە timestamp لە `supabase/migrations/` دروست دەکات. هەروەها ڕێنمایی CLI دەڵێت پێش هەر فەرمانێک `--help` بپشکنرێت، چونکە ڕێکخستنی v3 جیاوازیی هەیە.
- هەوڵی بانگکردنی CLI لە ژینگەی کارکردندا بە timeout کۆتایی هات؛ باینەری `supabase` بەردەست نەبوو و فەرمانی `migration new` جێبەجێ نەکرا. بۆیە هیچ ناوی migrationێک بە دەستی دانەنرا و هیچ فایلێکی SQL بە ناوی timestampی خەیاڵی دروست نەکرا.
- هەنگاوی دروست: دابینکردنی CLIی فەرمی و پشتڕاستکردنەوەی وەشان و `migration new --help`؛ پاشان دروستکردنی فایل، نووسینی SQLی زیادکەرەوە، reviewی function/security، و تاقیکردنەوەی replay. تا ئەو کاتە هیچ migrationێک بۆ Test یان Production نەنێردراوە.

## پشکنینی کۆتایی enrollment و سنووری migration — 2027-01-02

- `public.enroll_in_course(text)` بە شێوەی گشتی کار دەکات: `auth.uid()` پشکنین دەکات، بۆ هەژماری پشتڕاستکراو enrollment دروست/نوێ دەکاتەوە، و پێش ئەوە دڵنیادەبێتەوە کە `course_id` لە `public.courses` هەیە. لەبەر ئەوە بۆ کۆرسی نوێ پێویست ناکات ئەم فەنکشنە بگۆڕدرێت؛ زیادکردنی rowی کۆرس بە transaction و branchی تایبەت لە `private.complete_lesson_impl` پێویستە.
- Schemaی Test پشتڕاستی کردەوە: `courses` کلیلی `id`ی `text` هەیە؛ `enrollments` و `lesson_progress` بە `(user_id, course_id)` و `(user_id, course_id, lesson_key)` یەکتا دەبن. هەردوو خشتە foreign keyیان بۆ `courses.id` هەیە و status تەنها `active`، `completed` یان `cancelled` دەبێت.
- پێشنیاری rowی کۆرس بۆ migrationی داهاتوو: `id='kurdish-grammar-20'`، ناونیشانی `آموزش زبان کوردی`، `total_lessons=20`؛ بەڵام ئەم row ـە هێشتا نەخراوەتە ناو Test. دەقی description پێش نووسینی migration دەبێت لەگەڵ metadataی کۆرس لە catalog یەکسان بکرێتەوە.
- بۆ completion، کلیلی وانەکان بە شێوەی `lesson-01.html` تا `lesson-20.html` دیاری دەکرێن؛ پێویستە هەمان ناسنامە لە branchی `lesson_order` و لیستی کۆرسانی ژماردنی `completed_count` زیاد بکرێت. لەبەر ئەوەی `enroll_in_course` generic ـە، لە migrationی نوێدا نابێت بە بێ پێویستی دووبارە پێناسە بکرێت.
- پشکنینی ڕێنمایی Supabase CLI لە ڕێگای ژینگەی کاردا بەردەوام نەبوو: `npx --yes supabase@latest --version`یش دوای ٦٠ چرکە timeout بوو. CLI بەردەست نییە و هیچ migration file دروست نەکراوە. هەنگاوی داهاتوو دەبێت CLI لە CI/runnerێکی پشتڕاستکراو دابین بکرێت و `supabase migration new` بەڕاستی جێبەجێ بکرێت؛ تا ئەو کاتە migration بە دەستی ناونیشان‌نەکراو دروست ناکرێت.
- هیچ queryی نووسین، `INSERT`، `UPDATE`، `DELETE`، `apply_migration` یان گۆڕانکارییەکی schema لەم قۆناغەدا ئەنجام نەدراوە. هەموو پشکنینەکانی ئەم بەشە read-only بوون.

## پشکنینی نوێی CLI، migration ledger و advisors — 2027-01-02

- Changelog و ڕێنمایی فەرمی CLI پشتڕاست کرانەوە. CLI v3 بە شێوەی بنەڕەتی فەرمانەکانی `db push`، `db pull` و `migration list` بۆ local stack دەبات؛ بۆ hosted project دەبێت flag ـی نوێی `--remote` بە ئاگایی بەکاربهێنرێت. هیچ فەرمانی remote لەم کارەدا جێبەجێ نەکرا.
- ژینگەی container: Node.js `v22.16.0` و npm `10.9.2` هەن؛ بەڵام binaryی `supabase` نییە. هەوڵی دووەمی دابینکردن بە installerی فەرمیی GitHub بەهۆی نەبوونی DNS/network (`Could not resolve host: raw.githubusercontent.com`) سەرکەوتوو نەبوو. دووبارەکردنەوەی هەمان ڕێگا بێ‌سوودە؛ پێویستە CI runnerێکی network-enabled بەکاربهێنرێت.
- Migration ledgerی Test بە خوێندنەوە پشکنرا: تا ئێستا ٣٨ migration هەیە؛ کۆتاییین `20261230135316_add_kelhuri_orthography_12_progress` ـە. هیچ migrationی `kurdish-grammar-20` تێدا نییە.
- Advisorsی نوێی Test: هیچ health finding نییە؛ Security هەمان ٧ SECURITY DEFINER function ـی پێشتر تۆمارکراو و هۆشداریی Leaked Password Protectionی ناچالاک پیشان دەدات؛ Performance دوو unused index پیشان دەدات. هیچ‌کام لەم پشکنینەدا نەگۆڕدراون، چونکە لە scopeی چالاککردنی کۆرسدا نین و گۆڕینیان پێویستی بە پشکنینی جیاواز هەیە.
- هیچ migration، schema change، seed insert، enrollment، یان student progress write لەم قۆناغەدا نەکراوە. پشکنینەکان read-only بوون.

## CLI migration scaffold و تاقیکردنەوەی isolated replay — 2027-01-02

- GitHub Actions runner بە `supabase/setup-cli@v3`، CLIی stable `3.8.0` دابەزاند. فەرمانەکانی `supabase --help`، `supabase migration --help` و `supabase migration new --help` پشکنران.
- CLI بە فەرمانی فەرمی `supabase migration new add_kurdish_grammar_20_progress` فایلەکەی دروست کرد: `supabase/migrations/20270102071116_add_kurdish_grammar_20_progress.sql`. timestamp لەلایەن CLI دروست کرا؛ خۆمان نەمان‌دانا.
- Migration تەنها course rowی `kurdish-grammar-20` زیاد دەکات و helperی ناوخۆیی `private.complete_lesson_impl` بە ناسنامەی جیاواز بۆ ٢٠ وانە نوێ دەکاتەوە. wrapperی گشتی `public.complete_lesson` وەک `SECURITY INVOKER` دەمێنێتەوە؛ helper ـەکەش `SECURITY DEFINER`، `search_path=''`، و مۆڵەتەکانی `authenticated/service_role` دەپارێزێت. `enroll_in_course` دەستکاری نەکرا.
- Workflowی `Validate Kurdish grammar progress migration` لە PostgreSQL `17.12`ی disposable بە سەرکەوتوویی replayی کرد. تاقیکردنەوەکان: course seed، ACLی anon/authenticated، wrapperی invoker، ڕەتکردنەوەی وانەی ٢ پێش وانەی ١، ڕەتکردنەوەی وانەی ٢١، تەواوکردنی هەموو ٢٠ وانە و دۆخی `completed`، و پشتڕاستکردنەوەی ئەوەی branchی `kelhuri-grammar-20` هێشتا کار دەکات. کۆتایی log: `KURDISH_GRAMMAR_PROGRESS_REPLAY_OK`.
- بەڵگەی CLI generation: [GitHub Actions run 53264134604](https://github.com/avasinim/zanztkurd/actions/runs/53264134604). بەڵگەی replayی migration: [GitHub Actions run 53264276289](https://github.com/avasinim/zanztkurd/actions/runs/53264276289).
- هەموو ئەم کارانە لە branchی `work/kurdish-grammar-cli-scaffold-20270102` ئەنجام دراون. هیچ migrationێک بۆ Supabase Test یان Production نەچووە؛ هیچ enrollment یان student progressی ڕاستەقینە دروست نەکراوە. ئەم replay ـە تەنها PostgreSQLی disposable بوو، نەک پەسەندکردنی remote database.


## پشکنینی جیاوازیی معماریی Production و Test — 2027-01-02

- پشکنینی read-onlyی Production دۆزییەوە کە لەو پڕۆژەیەدا public.complete_lesson(text,text) خۆی SECURITY DEFINER ـە و search_path=''ی هەیە؛ helperی private.complete_lesson_impl لە Production بوونی نییە.
- لە Test بە پێچەوانەوە، public.complete_lesson وەک SECURITY INVOKER دەمێنێتەوە و helperی private.complete_lesson_impl بە SECURITY DEFINER کار دەکات. هەردوو پڕۆژەکە anon لە EXECUTEی RPC ڕادەگرن و authenticated مۆڵەتیان هەیە.
- بۆیە migration بە شێوەی conditional نوێ کرایەوە: ئەگەر helperی private هەبێت، تەنها helperەکە نوێ دەکاتەوە و wrapperی INVOKER دەپارێزێت؛ ئەگەر helper نەبێت، خودی public RPC نوێ دەکاتەوە و SECURITY DEFINER، search_path='' و ACLی پێشووی function دەپارێزێت.
- دوو جۆری replayی جیاواز زیاد کرا: Test/helper architecture و Production/public-definer architecture. هەردووکیان لە PostgreSQLی disposable تاقی دەکرێنەوە؛ هیچ‌کام لە Production یان Testی بەکارهێنراوی ڕاستەقینەدا synthetic learner دروست ناکەن.
- پشکنینی Production تەنها metadata و function definition/privilege ـی خوێندنەوە بوو. هیچ migration، DDL، DML، enrollment یان progress write لە Production نەکراوە.
- PR #963 بەهۆی ئەم جیاوازییەوە تا سەرکەوتنی هەردوو replay و reviewی کۆتایی merge ناکرێت. بەستنی frontendیش تا کاتی ڕێککەوتنی جیاوازیی deploymentی backend و مۆڵەتی گونجاو بۆ Production چالاک ناکرێت.

- CIی دو-معماری لە run `53265110060` بە سەرکەوتوویی تەواو بوو: هەم شێوازی Test (helperی private + wrapperی INVOKER) و هەم شێوازی Production (RPCی publicی DEFINER) لە PostgreSQLی disposableدا replay کران؛ هەردووکیان ڕیزبەندیی ٢٠ وانە، ڕەتکردنەوەی وانەی ٢١، دۆخی completion، ACL و پاراستنی branchی کەڵهوڕیان تاقی کردەوە.

## پشکنینی دوو-ئەندامەیی و بەراوردی Production — 2027-01-02

- مایگرەیشنی `20270102071116_add_kurdish_grammar_20_progress.sql` لە Supabase Test جێبەجێ کرا و وەشانی migration لە ledgerدا تۆمارکرا.
- پشکنینی دوای جێبەجێکردن: ڕیزی کۆرسی `kurdish-grammar-20` بە `total_lessons=20` هەیە؛ helperی `private.complete_lesson_impl` هەر `SECURITY DEFINER` و `search_path=""` ـە؛ `anon` مۆڵەتی EXECUTE نییە و `authenticated` هەیە؛ wrapperی `public.complete_lesson` هەر `SECURITY INVOKER` ـە. هیچ enrollment یان lesson_progress ـێک بۆ ئەم course ID ـە دروست نەکراوە.
- لە Production تەنها SQLی خوێندنەوە بەکاربرا: `public.complete_lesson(text,text)` هەر `SECURITY DEFINER` و `search_path=""` ـە؛ `anon` بانگی ناکات و `authenticated` دەتوانێت بانگی بکات. کۆرس و تۆمارەکانی بەشداری/پێشکەوتنی ئەم ناسنامەیە هێشتا بوونیان نییە.
- بەراوردی دەقی function بە شێوەی خۆکار پشتڕاستی کردەوە کە ناوەڕۆکی function bodyی مایگرەیشن، لەگەڵ function bodyی Production یەکسانە بەجگە لە دوو زیادکردنی مەبەستدار: ناساندنی `kurdish-grammar-20` لە لیستی ڕیزبەندیی وانەکان و زیادکردنی لە completion-count allowlist. هیچ جیاوازییەکی تر لە function bodyدا نەدۆزرایەوە.
- لە PRدا دوو شێوازی پشتەوە بە شێوەی جیاواز پارێزراون: Test ـەکە helperی تایبەتی `SECURITY DEFINER` لە پشت wrapperی `SECURITY INVOKER` بەکاردەهێنێت؛ Production ـەکە functionی گشتیی `SECURITY DEFINER` بەکاردەهێنێت. مایگرەیشن لە هەر ژینگەیەکدا functionی هەمان شوێن نوێ دەکاتەوە و دۆخی security و `search_path`ی بەتاڵ دەپارێزێت.
- CIی PR #963: `Validate Kurdish grammar progress migration` run `53265110060` success؛ `Validate lesson navigation` run `53264636102` success؛ `Validate Avasin Laki pathway integration` و `Validate Laki test-only runtime preview` هەردووکیان success. Supabase Preview check skipped چونکە preview branches لە project integrationدا ناچالاکن.
- PR #963 هێشتا کراوەیە. چونکە repository ـەکە migrationی Supabase بە هۆی merge ـی PR دەتوانێت بۆ Production جێبەجێ بکات، PR ـەکە merge ناکرێت تا مۆڵەتی جیاوازی بەکارهێنەر بۆ migrationی Production وەرنەگیرێت. هیچ deployment یان Production write نەکراوە.

## زیادکردنی UIی enrollment و progress — 2027-01-02

- فایلە نوێیەکە: `courses/kurdish-grammar/kurdish-grammar-progress.js`. بە ناسنامەی تایبەتی `kurdish-grammar-20` کار دەکات و تەنها کلیلی `lesson-01.html` تا `lesson-20.html` دەناسێت؛ پاتەرنی گشتیی `script.js` بۆ ناوی فایلەکان نەگۆڕدراوە.
- هەموو ٢٠ پەڕەی وانە لە branchدا CDNی Supabase، configی publishable-keyی پێشوو، scriptی گشتی و progress clientی تایبەتی کۆرس بار دەکەن. خوێندنەوەی وانەکان گشتی دەمێنێتەوە؛ تۆمارکردن و پاشەکەوتکردنی پێشکەوتن تەنها بۆ هەژماری چوونەژوورەوە و بەشداربووی کۆرس کار دەکات.
- داشبۆرد `COURSES`، status، progress bar، enrollment action و requested-course highlightی `kurdish-grammar-20` وەرگرتووە. کلیلەکانی پێشکەوتن `lesson-01.html` تا `lesson-20.html`ن و لە `kelhuri-grammar-20` جیاوازن بە `course_id`.
- `scripts/validate_kurdish_grammar_progress_frontend.py` پشکنینی staticی dashboard و ٢٠ پەڕە ئەنجام دەدات؛ workflowی migration/replayیش `node --check` و ئەم validatorە جێبەجێ دەکات. CIی کۆمیتی نوێ پێویستە تەواو بێت پێش هەر داواکاریی merge.
- لە Testدا migration تۆمار کراوە و پشکنینی دوای جێبەجێکردن دڵنیایی دا: course row = 1؛ helperی private `SECURITY DEFINER` و `search_path`ی بەتاڵ؛ anon = no execute؛ authenticated = execute؛ wrapperی public `SECURITY INVOKER`؛ enrollment = 0 و progress rows = 0.
- لە Productionدا تەنها خوێندنەوە و بەراوردی function body کراوە. Migration وەک کۆد لە PRدا دەتوانێت functionی `public.complete_lesson`ی Production نوێ بکاتەوە و ناسنامەی کۆرس زیاد بکات؛ بەڵام هیچ جێبەجێکردن، merge یان deploymentێک ڕێگەپێدراو نییە تا مۆڵەتی جیاوازی بەکارهێنەر بۆ migrationی Production وەرنەگیرێت.
- `learning.html` هێشتا ئاگادارییەکەی پێشوو هەڵدەگرێت، چونکە deploymentی گشتی و Production DB هێشتا چالاک نەکراون. دوای مۆڵەتی Production و deploymentی بەڵگەدار، ئەو ئاگادارییە دەبێت بە شێوەی جیاواز نوێ بکرێتەوە.

## Checkpointی کۆتایی frontend + backend CI — 2027-01-02

- Commitی سەرەکیی ئەم checkpoint ـە: `05473fe3f3f56541f6ad7769871553f433889afe`؛ PR #963 کراوە و merge نەکراوە.
- Workflowی `Validate Kurdish grammar progress migration`، run `53270450040`: jobی `replay` success و jobی `replay-production-architecture` success. هەردووکیان migrationیان لە PostgreSQLی disposableدا جێبەجێ کرد و assertions ـەکانی خۆیان تێپەڕاند.
- لە هەمان runدا `node --check` و `scripts/validate_kurdish_grammar_progress_frontend.py` success بوون؛ validator هەموو ٢٠ پەڕە، script tags، ناسنامەی کۆرس و UIی dashboard پشتڕاست کردەوە.
- Check ـەکانی PR لەسەر commitی سەرەکی: `browser-smoke`, `check-release`, `validate-laki-pathway`, `validate`, `preview-adapter`, `replay` و `replay-production-architecture` هەموویان success؛ `Supabase Preview` skipped ـە چونکە integrationی preview branch ناچالاکە.
- پشکنینی دووبارەی داتابەیس: Test course row = 1، enrollment = 0، progress = 0؛ helperی Test `SECURITY DEFINER`، anon execute = false، authenticated execute = true. Production course row = 0، enrollment = 0، progress = 0؛ RPCی Production هەر `SECURITY DEFINER` و `search_path=""` ـە.
- دۆخی release: frontend و migration لە PRدا تەواو و CI ـیان سەرکەوتووە؛ بەڵام `main` و GitHub Pages/live هێشتا نەگۆڕدراون. تا مۆڵەتی جیاواز بۆ migrationی Production وەرنەگیرێت، PR merge و deployment ناکرێت.

## پشکنینی نوێی Security Advisors لە Test و Production — 2027-01-02

- لە پڕۆژەی Test، Security Advisor دوو جۆر ئاگادارکردنەوەی warning دا: ٧ فەنکشنی SECURITY DEFINER لە schemaی public کە roleی authenticated مۆڵەتی EXECUTEیان هەیە، و ناچالاک‌بوونی Leaked Password Protection.
- لە Production، هەمان جۆر ئاگادارکردنەوە هەیە؛ بەڵام ژمارەی فەنکشنە SECURITY DEFINER ـە public ـەکان ١١ە. ناوی ئەو فەنکشنانەی Advisor نیشانی دا: admin_list_enrollments، admin_list_progress، admin_list_site_feedback، admin_list_users، admin_moderate_site_feedback، admin_set_enrollment_status، can_read_lesson_content، complete_lesson، enroll_in_course، is_site_owner و student_has_enrollment.
- پشکنینی read-onlyی privilege و definition بۆ complete_lesson، enroll_in_course و is_site_owner لە هەردوو ژینگەدا پشتڕاستی کردەوە کە search_path بە شێوەی بەتاڵ ڕێکخراوە و anon مۆڵەتی EXECUTEی نییە؛ authenticated مۆڵەتی هەیە. لە Testدا complete_lesson wrapperی SECURITY INVOKER ـە؛ لە Productionدا خودی RPC ـەکە SECURITY DEFINER ـە. ئەم جیاوازییە لە پشکنینی migration/replayدا بە ئاگایی پارێزراوە.
- ئاگادارکردنەوەی Advisor بە تەنها بەڵگەی exploit یان شکستی authorization نییە؛ بەڵام دەبێت هەر فەنکشنی publicی SECURITY DEFINER بە پشکنینی ناوەڕۆکی authorization و ACL چاودێری بکرێت. هیچ grant، function، policy، password setting یان schema لەم پشکنینەدا نەگۆڕدرا.
- Leaked Password Protection لە هەردوو ژینگەدا ناچالاکە. چالاککردنی ئەم settingە گۆڕانکاریی Auth/Production ـە و لە scopeی ئەم PR ـەدا نییە؛ بۆیە تەنها وەک کاری جیاواز تۆمار کراوە.
- ئەم Advisor ـانە بە شێوەی read-only و لە 2027-01-02 وەرگیراون. هیچ Production migration، DDL، DML، enrollment یان student progress write نەکراوە. PR #963 هێشتا merge نەکراوە و بڵاوکردنەوەی frontend تا یەکلاکەرەوەی مۆڵەتی جیاوازی Production دواخراوە.

## پشکنینی وردیی فەنکشنە پارێزراوەکان و RLS — 2027-01-02

- پشکنینەکە read-only بوو و دەقی function definition، owner، SECURITY DEFINER، search_path و مۆڵەتی EXECUTEی anon و authenticated لە هەردوو پڕۆژەکەدا بەراورد کرا.
- لە Testدا ٧ فەنکشنی SECURITY DEFINERی public پشکنران؛ لە Productionدا ١١ فەنکشن. هەموو فەنکشنە SECURITY DEFINER ـە پشکنراوەکان search_path=''یان هەیە و anon مۆڵەتی EXECUTEی نییە. مۆڵەتی authenticated هەیە، بەڵام فەنکشنەکانی بەڕێوەبەر پێش دەرخستنی داتا/گۆڕینی داتا public.is_site_owner() بانگ دەکەن و ئەگەر بەکارهێنەر خاوەن ماڵپەڕ نەبێت NOT_SITE_OWNER دەگەڕێننەوە.
- فەنکشنەکانی admin_list_enrollments, admin_list_progress, admin_list_users و admin_set_enrollment_status لە هەردوو ژینگەدا پشکنران. لە Productionدا admin_list_site_feedback و admin_moderate_site_feedbackیش هەن و هەمان پشکنینی خاوەندارێتیان هەیە؛ ئەم دوو فەنکشنە لە Test ـی ئێستادا نەدۆزرایەوە. ئەمە جیاوازیی پێکهاتەی دوو ژینگەیە، نە بەڵگەی دەستگەیشتنی نەگونجاو.
- is_site_owner() لە هەردوو ژینگەدا تەنها بە ناسنامەی بەکارهێنەر لە site_owners یان ئیمەیڵی خاوەنی کۆنفیگکراو بڕیار دەدات؛ هەموو بانگکردنەکانی فەنکشنە admin ـە پشکنراوەکان پێش هەر کارێک ئەم پشکنینە جێبەجێ دەکەن.
- RLS لە هەردوو ژینگەدا چالاکە بۆ courses, enrollments, lesson_progress, profiles, site_owners و lesson_content. پۆلیسی خوێندنی enrollments و lesson_progress داتای خۆیی خوێندکار بە auth.uid() سنوردار دەکات و دەستگەیشتنی خاوەن ماڵپەڕ جیاواز ڕێگەپێدراوە. نووسین و سڕینەوەی تۆمارەکان بە پۆلیسی خاوەن ماڵپەڕ سنوردار کراون.
- پۆلیسی خوێندنی lesson_content بە can_read_lesson_content(course_id, lesson_key) پشت دەبەستێت. لە هەردوو ژینگەدا ئەم فەنکشنە هێشتا ناسنامەی kurdish-grammar-20 لە lesson-order ـەکەیدا نییە؛ لە Testدا SECURITY INVOKER ـە و لە Productionدا SECURITY DEFINER ـە. ئەمە بۆ شێوازی ئێستای کۆرس کاریگەریی ڕاستەوخۆی نییە، چونکە ٢٠ وانەکە پەڕەی HTML ـی گشتین و ناوەڕۆکیان لە lesson_content دانەنراوە. بەڵام ئەگەر دواتر ناوەڕۆکی ئەم کۆرسە لەو خشتەیەدا هەڵبگیرێت، پێویستە فەنکشنەکە و دوو معماریی Test/Production بە جیاوازی نوێ و تاقی بکرێنەوە.
- لە Productionدا site_feedback_submissions RLS ـی چالاکی هەیە: خوێندنەوە تەنها بۆ feedbackی پەسەندکراوە و ناردن تەنها بە دۆخی pending و سنووری درێژی ناوەڕۆک ڕێگەپێدراوە. Test لە پێکهاتەی ئێستادا ئەم خشتەیەی نییە.
- هیچ policy، grant، function، role، setting، داتا، enrollment یان progress لەم پشکنینەدا نەگۆڕدرا. ئەنجامەکان تەنها وەک تۆماری ئەمنیی read-only زیاد کران؛ هیچ هەڵەیەکی بەڵگەدار نەدۆزرایەوە کە پێویستی بە چاکسازیی دەستبەجێی Production هەبێت.
## پشکنینی یەکپارچەی داشبۆرد، وانەکان و RPC — 2027-01-02

- بەراوردی frontend و SQL پشتڕاستی کردەوە کە dashboard بۆ کۆرسی کەڵهوڕ `kelhuri-grammar-20` و کۆرسی کوردی ناوەندی `kurdish-grammar-20` دوو ناسنامەی جیاواز بەکاردەهێنێت. هەرچەندە ناوی فایلەکانی وانەیان هاوشێوەیە، هەموو خوێندنەوە/نووسینەکانی lesson_progress بە course_id فلتەر دەکرێن؛ بۆیە تۆمارەکان تێکەڵ نابن.
- progress client بە `window.ZANSTI_GET_SUPABASE_CLIENT()`ی هاوبەش کار دەکات؛ `script.js` ئەم singleton ـە پێش بارکردنی progress client دادەمەزرێنێت. RPC call ـەکە `complete_lesson` بە هەمان پارامەتەرەکانی SQL (`p_course_id`, `p_lesson_key`) بانگ دەکات.
- هەموو ٢٠ وانە لە index ـی کۆرسدا لینکی تایبەتیان هەیە. Script ـەکانی Supabase CDN، config، scriptی هاوبەش و progress client بە ڕیزبەندیی دروست بار دەکرێن.
- validatorی `scripts/validate_kurdish_grammar_progress_frontend.py` فراوان کرایەوە: جیاوازیی ناسنامەی دوو کۆرس، ژمارەی ٢٠ وانە، بەستەری index، integration contract ـەکانی client و ڕیزبەندیی script ـەکان بە شێوەی static دەپشکنێت.
- Commitی validator: `f40d5fe8db291f218e6dc9f50217387f3d1a3dfd`. هەموو ٧ پشکنینی CI سەرکەوتوون؛ replay ـی Test و Production architecture هەردووکیان success بوون. Supabase Preview skipped ـە چونکە preview integration ناچالاکە.
- ئەم پشکنینە کۆدی repository و CI تاقی دەکاتەوە؛ تاقیکردنەوەی browserی بەکارهێنەری ڕاستەقینە و enrollment/progressی Production نییە. هیچ Production migration، deployment، student data write یان enrollment ـێک لەم checkpoint ـەدا نەکراوە.

## Checkpointی دواهەمی CI و پشکنینی PR — 2027-01-02

- Commitی پشکنراو: `920494ee1977f2ee8b4cb7a38fb9b46540fd96de`؛ PR #963 هێشتا `open` و `mergeable` ـە و merge نەکراوە.
- Workflowی `Validate Kurdish grammar progress migration`، run `53273437241`: هەردوو jobی `replay` و `replay-production-architecture` بە `success` تەواو بوون. ئەمانە تەنها لە PostgreSQLی disposable بوون.
- لە PR checksدا browser redirect smoke run `53273440868` بە `success` تەواو بوو؛ `Check Kelhuri student release`، `Validate lesson navigation`، `Validate Avasin Laki pathway integration` و `Validate Laki test-only runtime preview`یش هەموویان success بوون.
- پشکنینی review threads هیچ threadێکی ماوەی reviewی نەدۆزییەوە. پشکنینی فایلە گۆڕدراوەکان ٣٣ فایل نیشان دا؛ scope ـەکە لە کۆرسی دستور زمانی کوردی، dashboard، migration، validator و workflow ـە پەیوەندیدارەکاندا سنووردارە.
- ئەم CI ـە پشکنینی static، replayی disposable و browser redirectی live دەکات؛ بەڵگەی تاقیکردنەوەی enrollmentی قوتابیی ڕاستەقینە یان deploymentی UIی نوێ نییە.
- سنووری release هەر وەک خۆیە: PR merge و deployment تا مۆڵەتی جیاوازی بەکارهێنەر بۆ migrationی Production دواخراون. هیچ Production migration، DDL/DML یان student-data write لەم checkpoint ـەدا نەکراوە.

## Checkpointی پشکنینی سنووری دەستگەیشتن — 2027-01-02

- بۆ زیادکردنی تاقیکردنەوەی ڕەتکردنەوەی دەستگەیشتن، لە هەردوو replay ـی Test و Production architecture ـدا دوو دۆخی نوێ زیاد کران: خوێندکاری تۆمارنەکراو دەبێت `NOT_ENROLLED` وەربگرێت؛ هەژماری پشتڕاست‌نەکراوی ئیمەیڵ/مۆبایل دەبێت `EMAIL_NOT_VERIFIED` وەربگرێت.
- تاقیکردنەوەکان لە ژینگەی PostgreSQLی disposableدا بە `SET ROLE authenticated` جێبەجێ دەکرێن؛ هیچ هەژماری ڕاستەقینە یان داتای قوتابی بەکارنەهاتووە.
- Workflowی `Validate Kurdish grammar progress migration`، run `53274518874`: هەردوو jobی `replay` و `replay-production-architecture` بە `success` تەواو بوون؛ لەوانەش frontend syntax/wiring، migration replay، پشکنینی SECURITY DEFINER/INVOKER، sequence guard، completionی ٢٠ وانە و جیاوازیی کۆرسی کەڵهوڕ.
- لە PR #963 هیچ review threadێکی کراوە و هیچ reviewێکی نوێ نییە. هەموو ٥ workflowی pull_request بۆ ئەم commit ـە success بوون.
- ئەم زیادکردنە تەنها test و documentation ـە. هیچ Production DB، migration، deployment یان student data نەگۆڕدراوە. تاقیکردنەوەی browserی قوتابیی ڕاستەقینە هێشتا نەکراوە.


## Checkpointی نوێی live و Production — 2027-01-02، دوای PR #964

- PR #963 بە commitی `fb592f8b77497c7fde9351106818aaa54ececb60` لە `main` یەکخرا؛ UIی کۆرس و بەستەری پێشکەوتن بۆ ٢٠ وانە و داشبۆرد زیاد کرا.
- Migrationی `20270102071116_add_kurdish_grammar_20_progress.sql` لە Test و Production جێبەجێ کرا. لە Production تەنها ڕیزی کۆرسی `kurdish-grammar-20` و ڕێکخستنی completion helper گۆڕدرا؛ هیچ enrollment یان lesson_progressی خوێندکار زیاد نەکرا.
- پشکنینی read-onlyی Production پشتڕاستی کردەوە: کۆرسەکە یەک ڕیزی هەیە بە `total_lessons=20`؛ enrollment و lesson_progressی ئەم کۆرسە هەردووکیان سفرن؛ کۆرسی `kelhuri-grammar-20` پارێزراوە. `public.complete_lesson` لە Production `SECURITY DEFINER` و `search_path=''`ی پاراستووە؛ `anon` مۆڵەتی EXECUTEی نییە و `authenticated` هەیە.
- PR #964 بە commitی `8a6eec5e4b84207551401c21c0f38b9fd3b2cfc5` لە `main` یەکخرا؛ ئاماژەی سەرچاوە لە وانەکانی ١–١٩ لابرا و لیستی سەرچاوەکان تەنها لە وانەی ٢٠ ماوەتەوە.
- Pages deployment run `53277869535` بە success تەواو بوو. Kurdish grammar live smoke run `53277871081` و job `164993513097` بە success تەواو بوون؛ هەموو ٢٣ ڕێڕەوی پشکنراو HTTP 200 و ناوەڕۆکی چاوەڕوانکراویان هەبوو.
- Live dashboard smoke run `53277871445` و job `164993514263` بە success تەواو بوون؛ لۆگ کۆتایی «All live probes passed»ی تۆمار کرد.
- پشکنینی کۆدی `kurdish-grammar-progress.js` پشتڕاستی کردەوە کە تەنها وانەکانی ئەم فولدەرە دەگرێتەوە، Supabase singletonی هاوبەش بەکاردەهێنێت، خوێندنەوەی وانەکان قوفڵ ناکات، و completion بە RPCی `complete_lesson` پاشەکەوت دەکات.
- **سنووری بەڵگە:** smoke testەکان HTTP، ناوەڕۆک، ڕێڕەوی گشتی داشبۆرد و فایلەکان پشتڕاست دەکەنەوە؛ بەڵام چوونەژوورەوەی خوێندکار، تۆمارکردنی ڕاستەقینە، completionی ٢٠ وانە بە هەژماری خوێندکار و نوێبوونەوەی progress لە UIدا end-to-end تاقی نەکراونەتەوە. ئەم تاقیکردنەوەیە نابێت بە بێ بەکارهێنەری synthetic/test یان هەژماری تاقیکردنەوەی ڕێگەپێدراو بانگەشە بکرێت.


## Checkpointی دواهەمی readiness و live smoke — 2027-01-02، دوای PR #965

- PR #965 بە commitی `dcbe34eae42aaf9ee9b1c6ca4d94f87df01b97a5` لە `main` یەکخرا؛ بەڵگەنامەی readiness نوێ کرایەوە بۆ ئەوەی دۆخی دوای PR #963 و #964 و migrationی Production بە ڕوونی تۆمار بکرێت.
- پشکنینی دواهەمی branchی `main` هەمان SHAی سەرەوە پشتڕاست کردەوە. هەموو workflowەکانی ئەم commitە سەرکەوتوون: `Validate lesson navigation`، `Validate Avasin Laki pathway integration`، `Validate Laki test-only runtime preview`، `Enforce protected lesson noindex`، `Kurdish grammar course live smoke check` و `Live dashboard smoke check`.
- Kurdish grammar live smoke run `53278299568` بە success تەواو بوو؛ هەموو ٢٣ ڕێڕەوی پەڕەی کۆرس و ٢٠ وانە HTTP 200یان وەرگرت و پشکنینی ناوەڕۆک، زمان/RTL، ناونیشان، ژمارەی یەکجاری دەقی `گردآوری: سابیر ژاکاو` و لینکەکانی وانەی پێشوو/دواتر PASS بوو.
- Live dashboard smoke run `53278299502` بە success تەواو بوو؛ `dashboard.html`، `student-dashboard.html`، `learning.html` و indexی کۆرسی دستور HTTP 200یان وەرگرت. هەموو live probes ـەکانی dashboard بە PASS کۆتاییان هات.
- Workflowی `Enforce protected lesson noindex` run `53278299504` بە success بوو و لۆگ «No lesson SEO changes needed»ی تۆمار کرد؛ پەڕە گشتییەکانی کۆرسی دستور لە scopeی noindexی وانە پارێزراوەکاندا نین.
- **دۆخی بەڵگە:** ئەم پشکنینانە deployment، HTTP routes و ناوەڕۆکی گشتی پشتڕاست دەکەنەوە؛ هێشتا browser test بە هەژماری synthetic خوێندکار، enrollmentی نوێ، completionی ڕاستەقینەی ٢٠ وانە و نوێبوونەوەی progress لە UIدا نەکراوە. تۆمارەکانی Productionی خوێندکار بێ گۆڕان ماون؛ هیچ enrollment یان lesson_progress بۆ ئەم کۆرسە دروست نەکراوە.
- **ڕوونکردنەوەی مێژوویی:** هەموو checkpointەکانی پێش ئەم بەشە تۆماری کاتی خۆیانن. ئەو دێڕانەی باس لە PRی نەmergeکراو، UIی نەبڵاوکراوە، یان migrationی نەکراو لە Production دەکەن، تەنها دۆخی ئەو کاتە پیشان دەدەن و نابێت وەک دۆخی ئێستا بخوێندرێنەوە. دۆخی ئێستا لە checkpointی «دوای PR #964» و ئەم checkpointەی دواوەدا کۆکراوەتەوە.
