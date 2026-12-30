# پاشکۆی پشکنینی static ـی دوو کۆرسی کەڵهوڕ — 2026-12-30

## مەودای پشکنین
ئەم پاشکۆیە تەنها وەسفی پشکنینی سەرچاوەی کۆدی repository ـە لە لقەی `main` لە کاتی پشکنین. ئەمە پشکنینی زمانەوانیی تەواو، browser acceptance test، یان پشتڕاستکردنەوەی کردارەکانی هەژماری قوتابی نییە.

## کۆرسی ڕێزمان و مۆرفۆلۆژی — ٢٠ وانە
- ٢٠/٢٠ پەڕەی `courses/kelhuri-grammar/lesson-NN.html` فایلێکی `<main>` و ناونیشانی `<h1>`یان هەیە.
- ٢٠/٢٠ پەڕە `supabase-config.js` و `kelhuri-progress.js` بار دەکەن.
- لە هیچ‌کام لە ٢٠ پەڕەی وانەدا ئەم زاراوە ڕەتکراوانە نەدۆزرایەوە: «دەرهاوێژراو»، «ڕاناو»، «قید»، «چاوک»، «واژەبەست».
- ناسنامەی کۆرس لە client و داشبۆرد `kelhuri-grammar-20` ـە؛ کۆی وانەکان ٢٠ و کلیلی وانەکان `lesson-01.html` تا `lesson-20.html` ـن.
- ئەم پشکنینە تەنها بوونی integration لە کۆدە پشتڕاست دەکاتەوە؛ چوونەژوورەوە، خۆتۆمارکردن و پاشەکەوتکردنی پێشکەوتن بە هەژماری قوتابی لێرەدا تاقی نەکرانەوە.

## کۆرسی ڕێنووسی باوی کەڵهوڕ — ١٢ وانە
- پەڕەی کۆرس ١٢ بەستەری وانەی هەیە؛ ١٢/١٢ پەڕەی وانە `<main>` و `<h1>`یان هەیە.
- لە ١٢ پەڕەی وانەدا `kelhuri-progress.js` و `supabase-config.js` نییە؛ بەڵگەی تۆمارکردن و پێشکەوتنی هەژماری بۆ ئەم کۆرسە لەم پەڕانەدا نییە.
- لە داشبۆرددا ئەم کۆرسە بە ڕوونی وەک پێشبینین/خوێندنەوەی سەربەخۆ ناسێنراوە.
- بەشی سەرچاوەکان لە وانەی ١٢دا هەیە؛ لە وانەی ١١دا تەنها دەقی metadata ـی «بەڵگەی سەرچاوە» هەیە، نەک لیستی سەرچاوەکان.

## سنوور و پاراستن
- هیچ production Supabase/database، migration، هەژمار، تۆماری قوتابی، secret یان setting دەست‌کاری نەکرا.
- هیچ نموونە یان زانیاریی زمانەوانیی نوێ بە خەمڵاندن زیاد نەکرا.
- چالاککردنی enrollment/progress بۆ کۆرسی ١٢ وانەیی پێویستی بە پشکنینی جیاوازیی schema، RPC، RLS و migration ـە؛ نابێت بە تەنها گۆڕینی frontend چالاک بکرێت.
- بۆ کۆرسی ٢٠ وانەیی، قۆناغی داهاتوو تاقیکردنەوەی acceptance بە هەژمارێکی verified و test-controlled ـە؛ بەبێ دەستکاری داتای قوتابیی production.

## بەڵگەی CI بۆ تاقیکردنەوەی منطقەکانی پێشکەوتن (2026-12-30)
- Workflow ـی `.github/workflows/validate-kelhuri-migration-replay.yml` لە PostgreSQL ـی ephemeral و جیاوازدا scaffold ـی Supabase دروست دەکات، migration ـی کۆرس replay دەکات و assertions جێبەجێ دەکات.
- Run `52066650589` بۆ کۆمیتی `bc836099f5dab91b1a3c03dfbbe97dfe9c9785aa` بە success کۆتایی هاتووە.
- هەموو ٧ step ـی job ـی `replay` success بوون؛ بە تایبەتی `Replay reconstructed migration in disposable PostgreSQL` و `Verify access controls, lesson sequence, and 20-lesson completion`.
- Assertions هەڵەی `PREVIOUS_LESSON_REQUIRED` بۆ وانەی ٠٢ لەبەر ئەوەی ٠١ تەواو نەکراوە دەوێت؛ پاشان تەواوکردنی ٢٠ وانە، ٢٠ progress row، و گۆڕینی enrollment بۆ completed دەسەلمێنێت. هەروەها ڕێگری لە EXECUTE ـی anon و ڕێگەدان بە authenticated دەپشکنێت.
- ئەمە بەڵگەی تاقیکردنەوەی migration و RPC ـەکان لە PostgreSQL ـی تاقیکردنەوەییە؛ تاقیکردنەوەی browser ـی هەژماری قوتابی یان نوێکردنەوەی production DB نییە.
- PR #723 تەنها دوو گۆڕانکاریی بەڵگەنامەیی بوو؛ شەش workflow ـی pull_request ـی بەردەست هەموویان success بوون. Workflow ـی migration replay بەهۆی ئەوەی PR #723 فایلە trigger ـەکانی migration/test نەگۆڕی، لەو PR ـەدا نەبوو.
- هیچ production data، migration، هەژمار یان داتای قوتابی لەو run ـەدا بەکارنەهاتووە؛ ژینگەکە ephemeral و synthetic بوو.


## پشکنینی دوای بڵاوکردنەوە و ڕێڕەوی داشبۆرد (2026-12-30)
- لە دوای یەکخستنی PR #724، کۆمیتی `401762c19a9d807ed7bd6a33bdb4d3abaf3e37f2` لە `main` بە شێوەی سەرکەوتوو بڵاوکرایەوە؛ Pages build/deploy run `52742043117` هەموو job ـەکانی success بوون.
- Live dashboard smoke run `52742049473` success بوو. ئەم workflow ـە پەڕەی dashboard، student-dashboard، learning، کاتەلۆگ، هەردوو index ـی کەڵهوڕ و ١٢ پەڕەی ڕێنووس و ٢٠ پەڕەی ڕێزمان بە HTTP 200 دەپشکنێت؛ ٤٩ URL ـی assessment ـی کۆنیش دەبێت HTTP 404 بن.
- Browser smoke ـەکە ڕێڕەوی نەچوونەژوورەوە تاقی دەکاتەوە: dashboard ـی کۆن بۆ student-dashboard دەگوازێتەوە و query/hash دەپارێزێت؛ بەکارهێنەری نەچووەژوورەوە بۆ auth دەگوازرێتەوە و `next=student-dashboard.html` دەپارێزێت؛ fallback ـی no-JavaScriptیش پشکنین دەکرێت.
- لە هەمان کۆمیتدا هەموو ٧ workflow ـی push و Pages deployment success بوون.
- سنووری بەڵگە: ئەم smoke ـە پەڕە گشتییەکان و ڕێڕەوی نەچوونەژوورەوە دەپشکنێت؛ چوونەژوورەوە بە هەژماری verified، خۆتۆمارکردنی قوتابی، تەواوکردنی وانە و پاشەکەوتبوونی progress بە هەژمارێکی ڕاستەقینە تاقی نەکراوەتەوە.
- هیچ production Supabase/database، migration، داتای قوتابی، secret یان setting دەست‌کاری نەکرا.
