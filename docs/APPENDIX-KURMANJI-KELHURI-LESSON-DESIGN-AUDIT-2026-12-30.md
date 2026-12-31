# پاشکۆی پشکنینی دیزاین و پێکهاتەی بەشەکانی وانەکان

**بەروار:** 2026-12-30  
**مەودا:** کۆرسەکانی کورمانجی و ڕێنووسی کەڵهوڕی  
**جۆری پشکنین:** خوێندنەوەی تەنها؛ هیچ ناوەڕۆکی قوتابی یان داتای پێشکەوتن نەگۆڕدرا.

## ١. کورمانجی — کۆرسی یەکەم و دووەم

لە production ـی `public.lesson_content` پشکنین کرا:

| کۆرس | ژمارەی وانە | ناوەڕۆکی پڕ |
|---|---:|---:|
| کورمانجی ١ | ٢٦ | ٢٦ |
| کورمانجی ٢ | ١٢ | ١٢ |
| **کۆی گشتی** | **٣٨** | **٣٨** |

- هەموو ٣٨ کلیلی وانە لە بنکەدراوەدا ناوەڕۆکی HTML ـی بەتاڵ‌نەبوویان هەیە.
- بەشە سەرەکییەکان بە `section.klesson-card` جیاکراونەتەوە و بە `h2` ناونراون.
- لە ناوەڕۆکەکاندا خشتە، لیستی ڕیزکراو و لیستی خاڵ‌دار بە پێی پێویستی بابەت بەکارهاتوون؛ ژمارەی خشتەکان بە پێی وانە جیاوازە و نەبوونی خشتە لە وانەیەکی شیکارییەوە بە تەنیا کێشە نییە.
- لە پشکنینی markup ـی ناوەڕۆکی ئەم ٣٨ وانەیەدا هیچ `script`، `iframe`، `onclick` یان `onerror` ـێک نەدۆزرایەوە.
- پەڕەی وانەکان ناوەڕۆکەکە بە کلیلی تایبەتی وانە لە `lesson_content` بار دەکەن؛ بۆیە پشکنینی HTML ـی پەڕە بە تەنیا بەڵگەی باربوونی ناوەڕۆکی live نییە.

## ٢. کەڵهوڕی — کۆرسی ڕێنووسی ١٢ وانەیی

هەموو ١٢ پەڕەی `kelhuri-orthography-lesson-01.html` تا `lesson-12.html` لە `main` پشکنین کران:

- هەموو ١٢ فایلەکە هەن و ناوی کلیلی وانەکەیان لە ناو پەڕەکەدا هەیە.
- هەموو ١٢ پەڕەکە `courses/kelhuri-orthography/kelhuri-progress.js` بانگ دەکەن.
- بەشە ناوەڕۆکییەکان و خشتەکان لە پەڕەکاندا بە شێوەی جیاواز بەکارهاتوون؛ ئەمە لەگەڵ جیاوازیی بابەتی وانەکان دەگونجێت.
- سەرچاوەکان لە وانەی ١٢دا کۆکراونەتەوە؛ لە پشکنینی ناونیشانی بەشەکاندا لە وانەکانی ١ تا ١١ بەشی «سەرچاوەکان» نەدۆزرایەوە.

## ٣. بڕیاری دیزاین

- بۆ وانەکانی کورمانجی، بنەمای دیزاینی بەشەکان `klesson-card` ـە؛ ناونیشان، دەق، تێبینی و خشتەکان لە ناو ئەم چوارچێوەیەدا ڕێکخراون.
- بۆ وانەکانی ڕێنووسی کەڵهوڕی، پەڕەکان چوارچێوەی `content-page-body` و بەشە قوڵەکانی `lesson-deep` بەکاردەهێنن.
- ئەم پشکنینە پشتڕاستی دەکاتەوە کە پێکهاتەی بنەڕەتیی کارتی وانە و ناونیشانەکان هەیە؛ بەڵام پشکنینی visual regression لە وێبگەڕ و لە مۆبایل/دێسکتۆپدا ئەنجام نەدراوە. بۆیە هیچ بانگەشەیەک لەسەر تەواوبوونی بینینی هەموو breakpoint ـەکان ناکرێت.
- هیچ دەستکارییەک لە ناوەڕۆکی زمانی، نموونەکان، سەرچاوەکان یان داتابەیسی production ئەنجام نەدرا.

## ٤. هەنگاوی دواتر

هەنگاوی داهاتوو پشکنینی بینراوی پەڕەکانە لە مۆبایل و دێسکتۆپ، بە تایبەتی ڕێکخستنی خشتەکان، ناونیشانە فرەهێڵەکان، نیشاندانی نموونەی لاتینی لە ناو دەقی RTL و بەکارهێنانی keyboard focus. هەر گۆڕانکارییەکی دیزاین پێویستە بە پشکنینی سەرچاوەی ناوەڕۆک جیا بکرێتەوە و دەستکارییەکی خۆکار لە داتای وانەکاندا نەکرێت.


---

## پاشکۆی زیادە — چاککردنی پەیامی دۆخی تۆماربوونی کەڵهوڕی

**بەروار:** 2026-12-30  
**PR:** [#763](https://github.com/avasinim/zanztkurd/pull/763)  
**Commit:** `40fe086da9cd23edc4b4f9e20fc3287444549d75`

لە پشکنینی `student-dashboard.html` دۆزرایەوە کە کاتێک خوێندنەوەی دۆخی تۆماربوون بۆ کۆرسی `kelhuri-orthography-12` هەڵەی مۆڵەت یان خوێندنەوەی ڕوویدەدا، پەیامی تایبەتی «دۆخی تۆماربون نەخوێندرایەوە» لە هەنگاوی دواتردا بە پەیامی گشتی دەگۆڕدرا. ئەمە لەگەڵ ڕەفتاری پێشتر بۆ `kelhuri-grammar-20` یەکسان نەبوو.

**چاکسازی:** ناسنامەی `kelhuri-orthography-12` زیاد کرا بۆ هەمان fallback؛ پەیامی ڕاستگۆیانەی ناتوانرێت دۆخی تۆماربوون بخوێندرێتەوە دەمێنێتەوە و دوگمەی خۆتۆمارکردنیش بەردەست دەبێت.

**سنووری گۆڕانکاری:** تەنها یەک هێڵ لە JavaScript ـی پەنێڵ گۆڕدرا؛ هیچ migration، داتای قوتابی، تۆماربوون یان پێشکەوتنێک دەستکاری نەکرا. PR #763 بە سەرکەوتوویی تێکەڵ کرا. پشکنینی runtime ـی هەژماری خوێندکار هێشتا جیاوازە و ئەنجام نەدراوە.


---

## پاشکۆی زیادە — ستایلی ئەکادیمیی خشتە و نوێکردنەوەی cache

**بەروار:** 2026-12-30  
**PR ـەکان:** [#766](https://github.com/avasinim/zanztkurd/pull/766)، [#767](https://github.com/avasinim/zanztkurd/pull/767)  
**Commit ـی ستایل:** `d261ffb57daea8a5565664c0c9645b79ae30e397`  
**Commit ـی cache-busting:** `3192b4804cb2ea6ebdf8e87846af85f7aa14c3cb`

### چاکسازیی ستایل
- بۆ خشتەکانی ناو `.klesson-card` ـی وانەکانی کورمانجی، ستایلی یەکگرتووی ئەکادیمی زیاد کرا: ڕەنگی کاغەزی و سەوزی دارستانی، سنووری نەرم، ڕیزە جیاوازەکان و خوێندنەوەی ڕوون.
- بۆ خشتەکانی ناو وانەکانی ڕێزمانی کەڵهوڕی، ستایلی هاوتا لە `courses/kelhuri-grammar/kelhuri-lesson.css` زیاد کرا.
- لە شاشەی بچووکدا خشتەکان بە شێوەی ئاسۆیی دەجوڵێن، بۆ ئەوەی خانەکان لە قەبارەی زۆر بچووکدا نەچنە ناو یەک.

### چاکسازیی cache
لە پشکنینی دوایین‌دا دەرکەوت کە هەموو پەڕەکان هەمان ژمارەی وەشانی پێشووی CSS بەکاردەهێنن. بۆ ئەوەی وێبگەڕەکان ستایلی نوێ وەربگرن، query version ـی CSS لە ٥٨ پەڕەدا نوێ کرایەوە:
- ٣٨ پەڕەی وانەکانی کورمانجی (٢٦ + ١٢).
- ٢٠ پەڕەی وانەکانی ڕێزمانی کەڵهوڕی؛ لەم پەڕانەدا هەردوو stylesheet ـی هاوبەش و تایبەتی کەڵهوڕی نوێ کرانەوە.

### بەڵگەی بڵاوکردنەوە
- PR #766 و PR #767 بە سەرکەوتوویی تێکەڵ کران.
- Pages build و deploy بۆ commit ـی `3192b4804cb2ea6ebdf8e87846af85f7aa14c3cb` سەرکەوتوو بوو؛ هەموو سێ job ـی build، report-build-status و deploy سەرکەوتوون.
- پشکنینی ناوەڕۆکی فایلەکانی main پشتڕاستی کردەوە کە query version ـی نوێ لە وانەکانی سەرەتا و کۆتایی هەردوو کۆرسەکەدا هەیە و وەشانی کۆن نەماوە.

### سنووری بەڵگە
ئەمە پشکنینی ساختاری CSS و بڵاوکردنەوەی GitHub Pages ـە؛ screenshot ـی وێبگەڕ و visual regression ـی دەستی لە مۆبایل/دێسکتۆپ ئەنجام نەدراوە. پشکنینی live smoke ـی ڕێڕەوە گشتییەکانیش لە کاتی نووسینی ئەم پاشکۆیەدا هێشتا لە کاردایە. هیچ ناوەڕۆکی وانە، داتای قوتابی، داتابەیسی production یان پێشکەوتنی خوێندکار نەگۆڕدرا.


---

## پاشکۆی زیادە — چاکسازیی پشکنینی live و تۆمارکردنی بڵاوکردنەوە

**بەروار:** 2026-12-30  
**PR ـەکان:** [#767](https://github.com/avasinim/zanztkurd/pull/767)، [#769](https://github.com/avasinim/zanztkurd/pull/769)  
**Commit ـی cache version:** `3192b4804cb2ea6ebdf8e87846af85f7aa14c3cb`  
**Commit ـی چاکسازیی live smoke:** `e06fb0bb0b1daf49ca0d264acee9e905ae101b59`

### دۆزینەوە و چاکسازی

- لە پشکنینی live ـی پێش PR #769، ڕێڕەوەکانی وانەکانی کەڵهوڕی بە HTTP 200 وەڵامیان دەدایەوە؛ بەڵام assertion ـی workflow وەشانی کۆنی `kelhuri-lesson.css` ـی بەراورد دەکرد.
- پشکنینی سەرچاوەی `.github/workflows/live-dashboard-smoke.yml` دەرخست کە وەشانی CSS ـی وانەکانی ڕێزمانی کەڵهوڕی لە پەڕەکاندا `20261230-academic-tables` بوو، بەڵام پشکنەر `20261230-compiler-credit` ـی چاوەڕوان دەکرد.
- PR #769 تەنها assertion و URL ـی stylesheet ـی پشکنەری live ـی نوێ کردەوە؛ هیچ دەستکارییەک لە دەقی وانە، نموونە زمانەوانی، داتای قوتابی یان Supabase نەکرا.
- پێش تێکەڵکردن، سێ workflow ـی PR (#769) ـی Validate lesson navigation، Validate Laki test-only runtime preview و Validate Avasin Laki pathway integration هەموویان بە `success` کۆتاییان هات.

### بڵاوکردنەوە

- PR #769 بە سەرکەوتوویی تێکەڵ کرا؛ commit: `e06fb0bb0b1daf49ca0d264acee9e905ae101b59`.
- Pages build and deployment بۆ ئەم commit ـە بە `success` تەواو بوو: [run 52768715235](https://github.com/avasinim/zanztkurd/actions/runs/52768715235).

### دۆخی پشکنینی live و سنووری بەڵگە

- Live dashboard smoke check بۆ commit ـی نوێ دروست کرا: [run 52768718058](https://github.com/avasinim/zanztkurd/actions/runs/52768718058).
- لە کاتی زیادکردنی ئەم پاشکۆیەدا ئەم run ـە هێشتا `in_progress` بوو؛ بۆیە هیچ بانگەشەیەک لەسەر `All live probes passed` یان تەواوبوونی پشکنینی live ناکرێت. ئەنجامی کۆتایی دەبێت لە تۆمارەکانی Actions بپشکنرێت و ئەگەر سەرکەوتوو بوو، لە پاشکۆیەکی دواتردا زیاد بکرێت.
- پشکنینی screenshot/visual regression لە مۆبایل و دێسکتۆپ هێشتا ئەنجام نەدراوە؛ هەروەها session ـی ڕاستەقینەی خوێندکار بۆ تۆماربوون و پێشکەوتنی وانەکان تاقی نەکراوەتەوە.
- هیچ داتای خوێندکار، enrollment، progress یان production database لەم قۆناغەدا نەگۆڕدرا.


---

## ئەنجامی کۆتایی پشکنینی live

- [Live smoke run 52768718058](https://github.com/avasinim/zanztkurd/actions/runs/52768718058): `completed / success`، کاتی نوێکردنەوە `2026-12-30T14:22:36Z`.
- Job `probe` (163327673635): success؛ کۆتایی log: `All live probes passed` لە `2026-12-30T14:22:33Z`.
- `style.css?v=20261230-compiler-credit` و `courses/kelhuri-grammar/kelhuri-lesson.css?v=20261230-academic-tables` هەردووکیان HTTP 200 بوون.
- Deployی پێشووتر [52768715235](https://github.com/avasinim/zanztkurd/actions/runs/52768715235) success بوو.
- ئەم بەڵگەیە پشکنینی HTTP و assertion ـەکانی workflow پشتڕاست دەکاتەوە؛ نەک visual regression یان sessionی تۆماربوونی خوێندکار. ئەو دوو پشکنینە هێشتا ماون.

---

## نوێکردنەوەی بەستەری داشبۆردی کەڵهوڕی — 2026-12-31

- PR #772 (`e2af593ee35912ce776878b552a778668a2c629b`): بەستەری پێشکەوتنی کەڵهوڕی ڕاستەوخۆ بۆ `student-dashboard.html` گۆڕدرا؛ بەستەری پێشوو بە compatibility redirect کار دەکرد.
- [Live smoke run 52905359846](https://github.com/avasinim/zanztkurd/actions/runs/52905359846) بۆ commit ی #772 بە success تەواو بوو.
- PR #773 (`43a6cf54660b7a3d142901804995ea0871b56875`): وەشانی cache ی `kelhuri-progress.js` لە هەموو ٢٠ وانە گۆڕدرا بۆ `20261231-dashboard`.
- پشکنینەکانی Validate lesson navigation، Check Kelhuri student release، Validate Kelhuri research package، Enforce protected lesson noindex، Validate Laki test-only runtime preview و Validate Avasin Laki pathway integration بۆ #773 سەرکەوتوو بوون.
- [Live smoke run 52905607093](https://github.com/avasinim/zanztkurd/actions/runs/52905607093) بۆ #773 لە کاتی تۆمارکردندا هێشتا in_progress بوو؛ Deployی ئەم commit ـە و پشکنینی sessionی ڕاستەقینەی خوێندکار لەم تۆمارەدا پشتڕاست نەکراون.
- هیچ داتای خوێندکار یان داتابەیس نەگۆڕدرا.

---

## بەڵگەی کۆتایی live — 2026-12-31

- [Pages deployment 52905967694](https://github.com/avasinim/zanztkurd/actions/runs/52905967694): success.
- [Live dashboard smoke 52905969552](https://github.com/avasinim/zanztkurd/actions/runs/52905969552): completed / success، commit `d02a1ad2b96cafcda305c25faa7c08bf64da3d2a`.
- Job `probe` (163791732427): success؛ لۆگی کۆتایی `All live probes passed`.
- وانەکانی 01 و 20ی ڕێزمانی کەڵهوڕی HTTP 200 بوون. Workflowی ئێستا cache queryی `20261231-dashboard` پشکنین دەکات؛ ئەنجامی شکستی پێشوو بۆ commitی کۆنە، نەک ئەم runە.
- پشکنینی sessionی ڕاستەقینەی قوتابی و visual regression هێشتا نەکراون. هیچ داتابەیس یان داتای خوێندکار نەگۆڕدرا.


---

## پاشکۆی زیادە — پشکنینی Live بۆ پەڕەکانی وانە و داشبۆرد

**بەروار:** 2026-12-31  
**Commit ـی بنەڕەت:** `62d2a1891c07e246478afe62ac24607dc9c5e011`  
**PR ـی چاکسازیی تۆماربوون:** [#778](https://github.com/avasinim/zanztkurd/pull/778)  
**Live smoke run:** [52907535582](https://github.com/avasinim/zanztkurd/actions/runs/52907535582)

### ئەنجامی تاقیکردنەوە
- هەموو ٦ workflow ـی push بۆ commit ـی سەرەوە تەواو بوون و `success` بوون: Dashboard browser redirect smoke، Live dashboard smoke check، Validate Laki test-only runtime preview، Enforce protected lesson noindex، Validate lesson navigation، و Validate Avasin Laki pathway integration.
- لە Live smoke، پێش پشکنین ٩٠ چرکە چاوەڕێ کرا بۆ تەواوبوونی بڵاوکردنەوەی GitHub Pages؛ پاشان هەر ڕێڕەوێک تا سێ جار هەوڵی پشکنینی وەرگیرا.
- ڕێڕەوە گشتییەکان: `dashboard.html`، `student-dashboard.html`، `learning.html`، `dashboard.html?smoke=1`، `lessons/catalog.html` و کاتەلۆگی کۆرسی ڕێزمانی کەڵهوڕی پشکنین کران.
- ١٢ وانەی ڕێنووسی کەڵهوڕی و فایلەی progress، ٢٠ وانەی ڕێزمانی کەڵهوڕی، ٢٦ وانەی کورمانجی یەکەم، ١٢ وانەی کورمانجی دووەم و ٢٧ وانەی دەنگناسیی کورمانجی لە ڕێڕەوی Live پشکنین کران؛ هەروەها CSS و JavaScript ـی پەیوەندیدار.
- URL ـە کۆنەکانی assessment ـی تاقیکردنەوەی لاکی بە مەبەستی پاراستن پشکنین کران؛ هەموویان `HTTP 404` یان دایەوە و workflow بە ڕوونی `Retired public assessment URL returned 404 as required.` تۆمار کرد.
- کۆتایی لۆگی job: `All live probes passed`.

### سنووری بەڵگە
ئەمە پشکنینی HTTP و ڕێڕەوی گشتیی پەڕەکانە؛ بەڵگەی چوونەژوورەوەی هەژماری قوتابی، تۆماربوونی ڕاستەقینە لە کۆرس، یان خوێندنەوەی ناوەڕۆکی تایبەتی لە داتابەیسی production نییە. هیچ داتای قوتابی، migration یان گۆڕانکارییەکی داتابەیسی production لەم پشکنینەدا نەکرا.
