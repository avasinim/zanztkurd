# پشکنینی نوێی مۆڵەت و runtime ـی کۆرسەکانی لەکی

**بەروار:** ٣١ی کانوونی یەکەمی ٢٠٢٦  
**لقی Git:** `audit/laki-course1-topic20-24-review-2026-12-30`  
**شێوازی کار:** تەنیا خوێندنەوە؛ هیچ SQLی گۆڕانکاریکەر جێبەجێ نەکرا.

## پڕۆژەکانی پشکنین

- Production: `zanztkurd`، Postgres 17.12، دۆخ `ACTIVE_HEALTHY`.
- Test: `zanztkurd-kurmanji-test`، Postgres 17.11، دۆخ `ACTIVE_HEALTHY`.

## ١. ناوی کۆرس و داتای لەکی

پشکنینی ڕاستەوخۆی `public.courses` و ژماردنی `lesson_content`، `enrollments` و `lesson_progress` ئەمانەی پشتڕاست کردەوە:

- لە هیچ کام لە دوو پڕۆژەکەدا `laki-course-1` یان `laki-course-2` لە `public.courses` نییە.
- هیچ ڕیزی `lesson_content`، `enrollments` یان `lesson_progress` بۆ ئەو دوو ناسنامەیە نییە.
- Production هەفت ناسنامەی کۆرسی هەیە، بەڵام هەموویان ناسنامەی کۆرسەکانی دیکەن؛ هەبوونیان بە مانای کۆرسی لەکی نییە.
- مانیفێستی Git هێشتا ٩ وانەی ژمارەدار بۆ Course 1 و ٤٠ وانەی ژمارەدار بۆ Course 2 دەناسێنێت، بەڵام runtime IDs لە مانیفێستدا null ـن.

## ٢. فەنکشنی `can_read_lesson_content`

| تایبەتمەندی | Production | Test |
|---|---|---|
| زمان | PL/pgSQL | PL/pgSQL |
| Security mode | SECURITY DEFINER | SECURITY INVOKER |
| search_path | خاڵی `''` | خاڵی `''` |
| Laki branches | نییە | نییە |
| ACL | postgres، authenticated، service_role | postgres، authenticated، service_role |

هەردوو وەشانەکە پێش مۆڵەتدان، `auth.uid()`، enrollmentی چالاک/تەواوبوو و زنجیرەی وانە تەواوکراوەکان دەپشکنن؛ بەڵام ناسنامەی لەکی لە لیستی کۆرسە ناسراوەکاندا نییە.

## ٣. فەنکشنی `complete_lesson`

- Production: فەنکشنی PL/pgSQLی ڕاستەوخۆ و `SECURITY DEFINER` ـە؛ کۆدی ناوخۆی تێدایە.
- Test: wrapperێکی SQL و `SECURITY INVOKER) ـە کە بانگی `private.complete_lesson_impl` دەکات.
- `private.complete_lesson_impl` لە Test هەیە، بەڵام لە Production بەو ناوە نەدۆزرایەوە.
- هیچ کام لە وەشانەکان `laki-course-1` یان `laki-course-2` قبوڵ ناکەن.
- ACLی فەنکشنی گشتییەکان بۆ `authenticated` و `service_role` دیارە؛ `anon` لە ACLی ڕاستەوخۆدا نییە.

## ٤. RLS و جیاوازییەکانی Test

بۆ هەر دوو پڕۆژەکە RLS لەسەر `courses`، `enrollments`، `lesson_content` و `lesson_progress` چالاکە. ناو و مەبەستی policy ـە سەرەکییەکان لە دوو ژینگەکەدا هاوشێوەن:
- خوێندنەوەی گشتیی کاتالۆگی کۆرسەکان.
- خوێندنەوەی enrollmentی خۆی بەکارهێنەر و ڕێگەپێدانی owner.
- خوێندنەوەی ناوەڕۆکی وانە لە ڕێگەی `can_read_lesson_content`.
- خوێندنەوەی تۆماری پێشکەوتنی خۆی بەکارهێنەر و ڕێگەپێدانی owner.
- نووسین/سڕینەوەی ئەم خشتانە بۆ owner.

بەڵام دوو جیاوازیی گرنگ هەن:
1. Check constraintی `enrollments.status`: Production `active/completed/withdrawn`؛ Test `active/completed/cancelled`.
2. شێوازی جێبەجێکردنی `can_read_lesson_content` و `complete_lesson` لە Production و Test جیاوازە؛ Test mirrorی تەواوی authorizationی Production نییە.

## ٥. خاڵی پێویستی بە پشکنینی زیاتر

`public.is_site_owner()` لە هەردوو ژینگەدا `SECURITY DEFINER` ـە و لەگەڵ خشتەی `site_owners`، fallbackێکی پشتبەستوو بە emailیشی هەیە. پێش گۆڕینی authorization دەبێت ئەم fallback ـە لە ڕووی ownership، گۆڕینی email، verified state و گۆڕینی tokenدا بە شێوەی جیاواز review بکرێت. هیچ email یان ناسنامەی کەسی لەم پاشکۆیەدا تۆمار نەکراوە.

## ٦. بڕیاری ئێستا

**Runtime activation: BLOCKED — وەک خۆی دەبێت بمێنێتەوە تا migration و staging tests تەواو بن.**

پێش هەر گۆڕانکارییەک پێویستە:
1. schema-only exportی نوێ و migration provenanceی Production بەدەست بێت؛
2. ناسنامەی فەرمیی دوو کۆرسی لەکی و ژمارەی وانەکانی runtime بە بڕیارێکی ڕوون جێگیر بکرێت؛
3. دەقی وانەکان لە `lesson_content` بخرێنە staging، نەک Production؛
4. مۆڵەتی enrollment، زنجیرەی وانە، owner و student لە هەردوو ڕێگای خوێندنەوە/تەواوکردندا بە JWTی تاقیکراوەوە بپشکنرێت؛
5. migrationی پارێزراو، rollback، و هەمان policy/constraint لە Test و Productionدا هاوتا بکرێن؛
6. دوای سەرکەوتنی staging و پشکنینی security، تەنیا ئەوسا داوای ڕێگەپێدان بۆ Production deployment بکرێت.

## ٧. سنووری ئەم کارە

- تەنیا SELECT و metadata inspection جێبەجێ کرا.
- هیچ INSERT/UPDATE/DELETE، migration، enrollment، progress، Edge Function deployment، یاخود Pages deployment نەکرا.
- هیچ دەقی وانە یان داتای فێرخواز نەگوازرایەوە.
- هیچ گۆڕانکارییەک لە `main` نەکرا.

## سەرچاوەی فنی

- [Supabase Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security)
- [Supabase Database Functions — SECURITY DEFINER vs INVOKER](https://supabase.com/docs/guides/database/functions#security-definer-vs-invoker)
- [Supabase Changelog](https://supabase.com/changelog.md) — پشکنینی ٣١ی کانوونی یەکەمی ٢٠٢٦؛ breaking changesی نوێی ناڕاستەوخۆیەوە پەیوەندیدار بە storage/extension/CLI کاریگەریی ڕاستەوخۆیان لەم SQL read-only audit ـەدا نەبوو.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
