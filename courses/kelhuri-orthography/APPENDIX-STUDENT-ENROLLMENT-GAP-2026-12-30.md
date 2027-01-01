# پاشکۆی پشکنین — کێشەی چالاکی و پێشکەوتنی کۆرسی ڕێنووسی کەڵهوڕی

**بەروار:** 2026-12-30  
**جۆری کار:** تەنها تۆماری پشکنین؛ هیچ گۆڕانکارییەکی کۆد یان داتابەیس لەم پاشکۆیەدا نەکراوە.  
**لقی بنەڕەت:** `main`  
**HEADی بنەڕەت لە کاتی پشکنین:** `a1612463c169786b2d7ca271ff00009f835b9435`

## پوختەی دۆزینەوە

کۆرسی نوێی **ڕێنووسی باوی کەڵهوڕی (١٢ وانە)** لە پەڕەی فێربون و کاتەلۆگی وانەکاندا بەردەستە، بەڵام لە پەنێڵی خوێندکاردا تەنها وەک پێشبینین/خوێندنەوەی سەربەخۆ پیشان دەدرێت. هیچ دوگمەی خۆتۆمارکردن، دۆخی بەشداربون، یان پێشکەوتنی ١٢ وانەیی بۆی نەبەستراوە.

## بەڵگەی کۆدی پشکنراو

- `student-dashboard.html` (SHA: `d2cbac5564ec462f1761888c235604b050fe6a5b`): کارتی `kelhuriOrthographyCard` تەنها دەقی «پێشبینین و خوێندنەوەی سەربەخۆ» و بەستەری پەڕەی کۆرسەکەی هەیە.
- هەمان فایل: لە `COURSES` ـدا هیچ ڕێکخستنێک بۆ کۆرسی ١٢ وانەیی کەڵهوڕی نییە؛ تەنها `kelhuriGrammar20` بە ناسنامەی `kelhuri-grammar-20` هەیە.
- `courses/kelhuri-grammar/kelhuri-progress.js` (SHA: `ce7dc7496e831d952ae0a09cfc9c200f41193681`): ناسنامەی کۆرسی ڕێزمانی ٢٠ وانەیی بەکار دەهێنێت و ئەمە بە کۆرسی ڕێنووس ناگۆڕدرێت.
- `supabase/schema.sql`: ناسنامەی `orthography-kurdik` بۆ کۆرسی جیاوازی ٢٦ وانەیی زوانی کوردیک تۆمار کراوە؛ نابێت بۆ کۆرسی ١٢ وانەیی کەڵهوڕی بەکاربهێنرێت.
- `supabase/migrations/20261226124934_enable_kelhuri_grammar_progress.sql`: ڕێڕەوی `complete_lesson` بۆ `orthography-kurdik` بە کلیلی وانە کۆنەکانی `017.html` تا `058.html` و ژمارەی کۆرسی ٢٦ دانراوە؛ ئەمە لەگەڵ ١٢ وانەی نوێی کەڵهوڕی ناگونجێت.
- `learning.html` و `lessons/catalog.html`: هەردوو کۆرسی کەڵهوڕی بە ڕێڕەوی جیاواز پیشان دەدرێن؛ بەڵام ئەمە بەڵگەی خۆتۆمارکردن و پاشەکەوتکردنی پێشکەوتن نییە.

## بڕیاری پاراستنی داتا

هیچ migration، SQL، گۆڕانکاریی production Supabase، دەستکاری داتای قوتابی، یان گۆڕانکاریی نهێنییەکان نەکراوە. تەنها زیادکردنی ناسنامەی نوێی کۆرس، تۆماری `courses`، و زیادکردنی ڕێڕەوی ١٢ وانەیی بۆ RPC ـی `complete_lesson` پێویستی بە پلانی جیاواز و مۆڵەتی تایبەتی production database هەیە.

## پێشنیاری کار بۆ قۆناغی داهاتوو

1. لە کۆددا ناسنامەیەکی نوێ و تایبەت بۆ کۆرسی ڕێنووسی کەڵهوڕی دیاری بکرێت؛ ناسنامەی `orthography-kurdik` بەکارنەهێنرێت.
2. بەستەری ١٢ وانەکە بە شێوەی یەکگرتوو بۆ enrollment/progress دیاری بکرێت؛ کلیلەکانی وانە بە پێی ناوی فایلە ڕاستەقینەکان بێت.
3. پێش هەر migration ـێک، schema، RPC، RLS و validator ـەکان لە test project تاقی بکرێنەوە.
4. تەنها دوای پەسەندی جیاوازی production database، migration و پشکنینی هەژماری قوتابی ئەنجام بدرێت.

## سنووری ئەم پشکنینە

ئەم پاشکۆیە پشکنینی کۆد و تۆماری ڕێڕەوەکانە؛ هیچ داواکارییەکی production Supabase نەکراوە و هیچ ئەنجامێکی هەژماری قوتابی بە ڕاستەوخۆ پشتڕاست نەکراوەتەوە.


---

## پاشکۆی نوێ — چالاککردنی production و پشتڕاستکردنەوە

**کاتی جێبەجێکردن:** 2026-12-30  
**پڕۆژە:** Supabase production `zanztkurd` — `hjpmorabqdhuchpnowiw`  
**Migration:** `20261230140400_activate_kelhuri_orthography_12_progress`

### ئەنجامی جێبەجێکردن

- Migration بە سەرکەوتوویی لە production جێبەجێ کرا.
- لە `public.courses` ـدا دوو کۆرسی کەڵهوڕی پشتڕاست کرانەوە:
  - `kelhuri-grammar-20` — ٢٠ وانە.
  - `kelhuri-orthography-12` — ١٢ وانە.
- فەرمانی `public.complete_lesson(text,text)` بۆ کۆرسی نوێ ڕێڕەوی ١٢ وانەیی بە کلیلی فایلە ڕاستەقینەکان وەردەگرێت.
- هەژمارکردنی تەواوکردن بۆ هەردوو کۆرسی کەڵهوڕی بە جیاوازییەوە لە هەمان RPC ـدا دانرا.
- مۆڵەتەکان پشکنران: `anon` ناتوانێت RPC بانگ بکات؛ `authenticated` دەتوانێت. فەرمانەکە `SECURITY DEFINER` ـە و `search_path` ـی بەتاڵی هەیە؛ پشکنینی ناوەڕۆکی فەرمانەکەش پشتڕاستی کردەوە کە پێویستی بە هەژماری چوونەژوورەوە، پشتڕاستکردنەوەی ئیمەیڵ/مۆبایل، تۆماربوونی کۆرس و تەواوکردنی وانەی پێشوو پارێزراوە.
- Migration لە مێژووی production تۆمارکرا بە وەشانی `20261230140400`.

### سنووری پشتڕاستکردنەوە

ئەم پشکنینە پشتڕاستی کردەوە کە تۆماری کۆرس و RPC لە production ئامادەن. هیچ تۆماربوونی قوتابی، داتای قوتابی، یان وانەیەکی تەواوکراو بە دەستی دروست نەکرا. پشکنینی تەواوی session ـی خوێندکار و UI ـی live بە هەژماری قوتابی لەم قۆناغەدا نەکراوە.

### تێبینیی security

پشکنینی Supabase Security لە ئاستی پڕۆژەدا ئاگادارکردنەوەی هەبوو بۆ فەرمانە `SECURITY DEFINER` ـەکانی `authenticated`؛ ئەم ئاگادارکردنەوەیە بۆ چەند فەرمانێکی بەردەوامی پڕۆژە بوو، نەک تەنها بۆ migration ـی ئەم کۆرسە. مۆڵەتی `anon` بۆ `complete_lesson` بە ڕوونی نەبوو و لە پشکنینی ڕاستەوخۆدا `false` بوو. ئەم ئاگادارکردنەوە گشتییە لە پاشکۆدا تۆمار کرا؛ هیچ دەستکارییەکی فراوانی مۆڵەتەکانی فەرمانەکانی تر نەکرا.

### بەڵگەی migration

فایلی migration ـی ئەم گۆڕانکارییە لە هەمان commit ـدا لە `supabase/migrations/20261230140400_activate_kelhuri_orthography_12_progress.sql` پاشکۆ کراوە. ئەم فایلە سەرچاوەی migration ـی جێبەجێکراوە، نەک هەوڵێکی دووبارە جێبەجێکردن.


---

## پاشکۆی پشکنینی runtime ـی production و Test — 2027-01-01

**جۆری پشکنین:** خوێندنەوەی تۆماری migration، دۆخی function، مۆڵەتەکان و RLS؛ هیچ نووسینێک لە داتابەیس نەکرا.

### ١. دڵنیایی لە تۆماری migration

- لە production، migration ـی `20261230140400_activate_kelhuri_orthography_12_progress` لە لیستی migration ـە جێبەجێکراوەکاندا هەیە.
- لە Test، هاوتای تاقیکردنەوەیی بە وەشانی `20261230135316_add_kelhuri_orthography_12_progress` تۆمار کراوە.
- لە هەردوو ژینگەدا ڕیزی کۆرسی `kelhuri-orthography-12` بە ١٢ وانە و `kelhuri-grammar-20` بە ٢٠ وانە هەیە.
- لە production، `public.complete_lesson(text,text)` بە `SECURITY DEFINER` و `search_path` ـی بەتاڵ کار دەکات؛ `anon` مۆڵەتی بانگکردنی نییە و `authenticated` مۆڵەتی هەیە.
- لە Test، `public.complete_lesson` وەک wrapper ـێکی `SECURITY INVOKER` کار دەکات و implementation ـەکەی لە `private.complete_lesson_impl` ـدایە؛ implementation ـی ناوخۆیی `SECURITY DEFINER` ـە، `search_path` ـی بەتاڵی هەیە، `anon` ناتوانێت بانگی بکات و `authenticated` دەتوانێت.
- لە هەردوو ژینگەدا RLS ـی `enrollments` و `lesson_progress` ڕێگە بە خوێندنەوەی تەنها داتای خۆی دەدات؛ policy ـی نووسینی ڕاستەوخۆ بۆ خوێندکار نییە. پاشەکەوتکردن دەبێت لە ڕێگەی RPC ـی پارێزراوەوە بێت.

### ٢. بەڵگەی کۆد و تاقیکردنەوە

- فایلەکانی ١٢ وانەی ڕێنووس هەموویان `courses/kelhuri-orthography/kelhuri-progress.js` بانگ دەکەن.
- پەنێڵی خوێندکار ناسنامەی `kelhuri-orthography-12`، ژمارەی ١٢ وانە، enrollment، و خوێندنەوەی پێشکەوتن بەکار دەهێنێت.
- workflow ـی `Check Kelhuri student release` لە commit ـی پشکنراودا بە سەرکەوتوویی تەواو بوو؛ هەموو ٥ گامی کاری پشکنین، لەوانە HTML regression، release gate و validator ـی کۆرسی ١٢ وانە، سەرکەوتوو بوون.
- ئەم workflow ـە پشکنینی static ـە؛ session ـی ڕاستەقینەی خوێندکار و تەواوکردنی وانە بە هەژماری خوێندکار تاقی ناکاتەوە.
- workflow ـی migration replay ـی PostgreSQL تەنها migration ـی ڕێزمانی ٢٠ وانەیی دەکاتەوە؛ نابێت سەرکەوتنی ئەوە بە تاقیکردنەوەی migration ـی ڕێنووسی ١٢ وانەیی لێک بدرێتەوە.

### ٣. ئاگادارکردنەوەی security و سنووری بڕیار

- Supabase Security Advisor لە هەردوو ژینگەدا ئاگادارکردنەوەی گشتیی هەیە لەسەر فەرمانە `SECURITY DEFINER` ـەکان کە بۆ `authenticated` کراونەتەوە؛ ژمارەی ئەو فەرمانانە لە production و Test یەکسان نییە. ئەم ئاگادارکردنەوەیە بە تەنها بەڵگەی هەڵەی مۆڵەتی `anon` نییە؛ پشکنینی مۆڵەتی `complete_lesson` نیشانی دا `anon` ناتوانێت بانگی بکات.
- هەردوو ژینگە ئاگادارکردنەوەی «Leaked Password Protection Disabled» ـیان هەیە. ئەمە ڕێکخستنی گشتیی Auth ـە و لەم پشکنینەدا هیچ گۆڕانکارییەکی تێدا نەکرا.
- هیچ هەژماری خوێندکار، enrollment، lesson progress، migration، policy یان ڕێکخستنی production نەگۆڕدرا.
- ئەنجام: بەڵگەی کۆد و تۆماری migration پشتگیری لە ئامادەبوونی ڕێڕەوی enrollment/progress دەکەن؛ بەڵام تاقیکردنەوەی end-to-end بە هەژماری خوێندکار هێشتا ئەنجام نەدراوە. بۆیە نابێت بانگەشەی ئەوە بکرێت کە هەموو ڕەفتاری خوێندکار لە live ـدا بە تەواوی پشتڕاست کراوەتەوە.


---

## پاشکۆی جیاوازیی تۆماری migration ـی Supabase — 2027-01-01

**جۆری پشکنین:** تەنها خوێندنەوە و بەراوردی تۆماری migration ـی دوو پڕۆژە لەگەڵ فایلەکانی `supabase/migrations/` لە `main`. هیچ migration ـێک جێبەجێ نەکرا و هیچ تۆمارێکی داتابەیس نەگۆڕدرا.

### ئەنجامی بەراورد

- پڕۆژەی production بە ناوی `zanztkurd`: ٦٦ migration لە تۆماری remote هەیە؛ تەنها ١٠ وەشانیان لە فایلە local ـەکانی repository ـدا هاوتایان هەیە؛ ٥٦ وەشانی تۆماری remote لە فۆڵدەری local ـدا نەدۆزرایەوە.
- پڕۆژەی Test بە ناوی `zanztkurd-kurmanji-test`: ٣٩ migration لە تۆماری remote هەیە؛ هیچ‌کام لە وەشانەکانیان لە فایلە local ـەکانی repository ـدا هاوتایان نییە.
- لە repository ـدا ٣٧ فایل هەیە، بەڵام تەنها ٣٦ وەشانی جیاواز؛ دوو فایل هەمان وەشانی `20261123230000` بەکار دەهێنن:
  - `20261123230000_enforce_lesson_completion_prefix.sql`
  - `20261123230000_fix_course2_lesson03_ezafe_table_headings.sql`

### بەڵگەی CI و deployment

- لە commit ـی `0abfac69`، پشکنینی Supabase Preview بە هۆی ئەم هەڵەیە شکستی هێنا: `Remote migration versions not found in local migrations directory.`
- بەڵام GitHub Pages build و deploy سەرکەوتوو بوون.
- Live dashboard smoke check ـی هەمان commit سەرکەوتوو بوو؛ هەموو public route probe ـەکان تێپەڕین و URL ـە کۆنەکانی assessment بە 404 وەڵامیان دایەوە، وەک چاوەڕوان کراو.

### بڕیاری پاراستن

ئەم جیاوازییە نابێت بە زیادکردنی migration ـی ساختە، گۆڕینی migration version، `db push`، `migration repair`، یان جێبەجێکردنی SQL چارەسەر بکرێت. پێویستە سەرەتا مێژووی migration ـەکان لە Git و تۆماری remote بۆ هەر ژینگەیەک بە جیاوازی reconcile بکرێتەوە و ناوەڕۆکی فایلە مێژووییەکان پشتڕاست بکرێتەوە. تا ئەو کاتە، Supabase Preview failure بە blocker ـی migration history دادەنرێت؛ deployment ـی پەڕەی static بە تەنها ئەم blocker ـە چارەسەر ناکات.

هیچ گۆڕانکارییەک لە production، Test، تۆماری migration، policy، function، یان داتای قوتابی نەکرا.
