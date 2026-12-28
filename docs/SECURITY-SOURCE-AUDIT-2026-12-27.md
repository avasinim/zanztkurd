# پشکنینی پاراستنی سەرچاوەی کۆد و Supabase — 2026-12-27

## مەودا و شێوازی پشکنین
- پشکنینی تەنها-خوێندنەوەی `main` و فایلەکانی Supabase، auth، Edge Functions و تۆماری پشکنینی پێشووی `lesson_content`.
- هیچ پەیوەندییەکی نوێ بە production DB نەکرا؛ هیچ SQL، migration، داتای قوتابی، هەژمار یان setting ـێکی production نەخوێندرایەوە یان نەگۆڕدرا لەم قۆناغەدا.
- سەرچاوەی ڕێنمایی: [Supabase Securing your API](https://supabase.com/docs/guides/api/securing-your-api)، [RLS](https://supabase.com/docs/guides/database/postgres/row-level-security)، [Authorization headers](https://supabase.com/docs/guides/functions/auth-headers)، [Security Definer functions](https://supabase.com/docs/guides/database/functions).

## ئەنجامی چاکسازییەکانی کۆد
- لە `supabase/schema.sql` هەموو ٦ فەنکشنی ڕاستەقینەی `SECURITY DEFINER` بە `SET search_path = ''` پارێزراون؛ ناوەکانی schema لە جەستەی فەنکشنەکاندا بە `public.` و `auth.` دیاریکراون.
- لە `supabase/admin-dashboard.sql` هەموو ٤ RPC ـی بەڕێوەبەرایەتی بە `SET search_path = ''` پارێزراون.
- ئەمە تەنها baseline/bootstrap SQL و فایلەی reference ـی admin dashboard دەگۆڕێت؛ هیچ migration ـێکی مێژوویی دەست‌کاری نەکرا و هیچ SQL ـێک لە production جێبەجێ نەکرا.
- پشکنینی دووبارەی فایلەکان: ٦/٦ فەنکشنی definer لە `schema.sql` و ٤/٤ لە `admin-dashboard.sql` search_path ـی بەتاڵیان هەیە.

## ئەنجامی پشکنینی سەرچاوە
### باشەکان
- `supabase-config.js` تەنها publishable key ـی پڕۆژەیەک نیشان دەدات؛ هیچ `service_role` یان secret key ـێک لەو فایلەدا نیە. Publishable key نهێنی نیە و تەنها لەگەڵ RLS و grant ـی سنورداردا ئاساییە.
- `supabase/schema.sql` بۆ `profiles`، `courses`، `enrollments` و `lesson_progress`، RLS چالاک دەکات؛ policy ـە سەرەتاییەکان بۆ profile/enrollment/progress سنووری خاوەندارێتی بە `auth.uid()` بەکاردەهێنن.
- نووسینی progress لە baseline ـدا بە RPC ـی `complete_lesson` ڕێکخراوە، نەک بە نووسینی ڕاستەوخۆی client؛ فەنکشنەکانی admin ـیش پێش گەڕاندنەوەی داتای بەڕێوەبەر `is_site_owner()` دەپشکنن.

### خاڵە پێویستەکانی هەنگاوی داهاتوو
1. **`lesson_content` — مەترسییەکی پشتڕاست‌نەکراو / configuration gap:** لە migration/schema ـی بەردەستدا DDL ـی تەواوی خشتەکە، RLS flag و ACL ـەکانی دیار نیە. policy ـی SELECT هەیە، بەڵام policy بە تەنیا grant و RLS state پشتڕاست ناکات. ئەمە بەڵگەی دەرچوونی داتای گشتی نیە؛ بۆ بڕیاری ئاسایش، پشکنینی metadata-only لە production پێویستە.
2. **Edge Function ـی `translate-page` — پێویستی بە rate limit:** کۆدی frontend تەنها `apikey` ـی publishable دەنێرێت و JWT ـی هەژماری خوێندکار نادات؛ خودی function ـەکەش تەنها `Origin`، ژمارەی دەق و قەبارەی batch پشکنین دەکات. CORS/Origin بە تەنیا authorization نیە و لە non-browser request ـدا دەتوانرێت spoof بکرێت. قەبارەی هەر داواکارییەک سنوردارە، بەڵام rate limit ـی کەس/ناونیشانی IP لە کۆدەکەدا دیار نیە. ئەمە زیاتر مەترسیی abuse و availability ـە.
3. **Edge Function ـی `translate-text` — مەترسیی خەرجی بە مەرجی deployment:** لە repo ـدا caller ـێکی frontend بۆی نەدۆزرایەوە؛ function ـەکە API key ـی Google لە environment دەخوێنێتەوە و تەنها Origin و درێژی دەق پشکنین دەکات، بەڵام authorization ـی هەژماری بەکارهێنەر یان rate limit ـی ناوخۆیی دیار نیە. ئەگەر function ـەکە deploy کراوە و secret ـەکەی دانراوە، دەتوانێت ببێتە مەترسیی خەرجی. دۆخی deployment و config ـی دەرەوە لە repo پشتڕاست نەکراوەتەوە.
4. **`supabase/config.toml` نیە:** ڕێکخستنی `verify_jwt` بۆ Edge Function ـەکان لە repo pin نەکراوە. Supabase بە بنەڕەت JWT verification چالاک دەکات، بەڵام لە ڕێنمایی نوێدا publishable key لە `apikey` header دەتوانێت لە platform check ـەکە تێپەڕێت؛ بۆیە ئەو check ـە بە تەنیا ناسنامەی خوێندکار پشتڕاست ناکات. بۆ function ـی پارەخەرجکەر، authorization ـی ناو handler و rate limit پێویستن.
5. **Helper ـی `has_completed_lesson_prefix`:** لە migration ـی سەرچاوەدا فەنکشنی pure و immutable ـە و داتای DB ناخوێنێتەوە، بەڵام grant ـی default ـی PUBLIC لەو migration ـەدا بە ڕوونی revoke نەکراوە. ئەمە دەرچوونی داتای قوتابی نیشان نادات؛ بۆ least privilege دەتوانرێت لە پشکنینی داهاتوودا grant ـەکانی production metadata پشتڕاست و پاشان سنوردار بکرێن.
6. **Production Security Advisor:** پاشکۆی خوێندنەوەی 2026-12-27 پێشتر تۆماری کردووە کە advisor هەندێک `SECURITY DEFINER` ـی authenticated و هەڵبژاردەی leaked-password protection نیشان دەدات. لەم پشکنینەدا advisor ـی live دووبارە نەکراوەتەوە؛ بۆیە ئەو تۆمارە بە دۆخی پێشوو دەهێڵرێتەوە، نەک وەک ئەنجامی نوێ.

## بڕیاری ئاسایش
- چاکسازیی search_path لە baseline SQL ـدا جێبەجێ کرا و لەسەر فایلەکان پشکنرا.
- هیچ policy، grant، migration، secret، API setting یان production DB نەگۆڕدرا.
- پێش هەر گۆڕانکارییەکی production، پشکنینی metadata-only لە `pg_class`، `pg_policies`، `has_table_privilege`، `pg_default_acl` و `pg_proc` پێویستە؛ نابێت داتای قوتابی یان ناوەڕۆکی وانە بخوێندرێتەوە.
- بۆ `translate-text`، پێش چالاککردن یان بەردەوامهێشتنی deploy، یەکێک لە دوو بڕیارەکە پێویستە: تەنها هەژماری authenticated بە JWTی پشتڕاستکراو ڕێگەی پێ بدرێت، یان ئەگەر public ـە، rate limit و quota ـی provider لە ئاستی gateway/project جێبەجێ بکرێت.

## پشکنینی کۆتاییی فایل
- `schema.sql`: ٦/٦ فەنکشنی `SECURITY DEFINER` بە search_path ـی بەتاڵ.
- `admin-dashboard.sql`: ٤/٤ فەنکشنی `SECURITY DEFINER` بە search_path ـی بەتاڵ.
- سنووری پشکنین: static source review؛ نەک runtime test، live advisor، browser acceptance یان production security attestation.

## پاشکۆی دووەم — پشکنینی baseline و سازگاریی ژمارەی وانەکان (2026-12-27)
- لە supabase/schema.sql فەنکشنی student_has_enrollment بە delimiter ـی نادروستی as $ ... $; نووسرابوو. بە as $$ ... $$; چاک کرا؛ ئەمە هەڵەی syntax لە baseline ـدا بوو.
- seed ـی phonetics-phonology-kurdik لە baseline ـدا 25 وانەی تۆمار کردبوو، لە کاتێکدا dashboard و migration ـی ئێستا 32 وانەیان هەیە. seed بۆ 32 نوێ کرایەوە و complete_lesson ـی baseline بە وانەکانی 26–32 تەواو کرا.
- 6 فەنکشنی SECURITY DEFINER لە schema baseline هەموویان SET search_path = '' ـیان هەیە.
- script و workflow ـی CI زیاد کران بۆ پاراستنی ئەم invariant ـانە لە گۆڕانکاریی داهاتوودا: scripts/validate_supabase_schema.py و .github/workflows/validate-supabase-schema.yml.
- ئەم چاکسازییانە تەنها baseline و static validation دەگرنەوە؛ هیچ migration ـی مێژوویی دەست‌کاری نەکرا و هیچ SQL ـێک لە production جێبەجێ نەکرا.

## پاشکۆی 2026-12-28 — سنووردارکردنی body ـی Edge Function
- PR #353 یەکخرایەوە؛ helper ـی هاوبەشی `supabase/functions/_shared/http.ts` داواکاریی JSON بە شێوەی streaming دەخوێنێتەوە و پێش buffer/parseکردنی body، سنووری byte جێبەجێ دەکات.
- هەردوو `translate-page` و `translate-text` سنووری 32 KiB ـیان هەیە؛ `Content-Length` بۆ ڕەتکردنەوەی زوو بەکاردێت و ژمارەی byte ـی stream سنووری کۆتایییە. body ـی گەورە HTTP 413 و JSON ـی نادروست HTTP 400 وەردەگرێت.
- 4 Deno unit tests سەرکەوتوون؛ `deno check` بۆ هەردوو function ـەکەش سەرکەوتوو بوو. PR run: `52229808120`.
- تێبینیی کۆن ڕاستکرایەوە: serialization و retry ـی provider 429، rate limit ـی کەس/IP نیە. ئەم PR ـە authorization یان quota ـی durable زیاد ناکات.
- ئەمە گۆڕانکاریی source ـە؛ هیچ Supabase Edge Function ـێک deploy نەکرا، و هیچ production setting، DB، migration، secret یان داتای قوتابی دەست‌کاری نەکرا.


## پاشکۆی سێیەم — هاوتاکردنی ژماردنی ڕێنووسی کوردی لە Bootstrap (2026-12-28)
- orthography-kurdik لە course seed ـدا total_lessons = 26 ـە، بەڵام ٤٢ page key ـی ناو lesson_order هەیە؛ ئەم ٤٢ پەڕەیە لە داشبۆرددا بە ٢٦ وانەی لۆژیکی گرووپ کراون.
- migration ـی 20261123230000_enforce_lesson_completion_prefix.sql ژماردنی گرووپی ٢٦ وانەیی جێبەجێ دەکات؛ bootstrap schema پێشتر ٤٢ پەڕەی بە وانەی لۆژیکی دەژمارد و کۆرس بە ٢٦/٤٢ ناتەواو دەهێشتەوە.
- PR #356، merge commit 4d6be4bf13b05158abd15f91c10cef65064cfbe6، bootstrap complete_lesson لەگەڵ هەمان ژماردنی گرووپی migration هاوتا کرا؛ validator ـیش زیاد کرا.
- CI ـی دووبارەکراوەوە: validate (٢ job) و validate-laki-pathway هەموویان success.
- هیچ migration، production SQL، student data، secret یان setting نەگۆڕدرا؛ ئەمە تەنها چاکسازیی bootstrap/static validation ـە.


## پاشکۆی چوارەم — ڕوونکردنەوەی ACL ـی RPC ـەکانی بەڕێوەبەر (2026-12-28)
- چوار RPC ـی admin لە supabase/admin-dashboard.sql هەر یەک پشکنینی public.is_site_owner() و search_path ـی بەتاڵیان هەیە.
- بۆ ڕوونکردنەوەی سنووری role، REVOKE ALL FROM anon بە جیا زیاد کرا؛ REVOKE FROM PUBLIC و GRANT TO authenticated پارێزراون.
- PR #359 merged؛ commit a28dec32229711d5c1b460ca86d2b94bb8d735f3.
- ئەم کارە source-only ـە؛ نە SQL جێبەجێ کرا، نە production ACL metadata خوێندرایەوە. بۆیە دۆخی ACL ـی ڕاستەقینەی production هێشتا پشتڕاست نەکراوەتەوە.
