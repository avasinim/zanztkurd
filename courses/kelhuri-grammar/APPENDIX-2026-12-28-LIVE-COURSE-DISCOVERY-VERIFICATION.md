# پاشکۆی پشتڕاستکردنەوەی دەرکەوتنی کۆرسەکانی کەڵهوڕ لە وێبی زیندوو — 2026-12-28

## ١. گۆڕانکاریی کاتەلۆگ
- PR #373 لە `main` یەکخرایەوە؛ commit: `37b47a8542131b3adbc1e77e9fc597eed45d114d`.
- `lessons/catalog.html` لە `main` دوو هەڵبژاردەی جیاواز هەیە:
  - `kalhuri-orthography`: ڕێنووسی باوی کەڵهوڕی، ١٢ وانە، `../kelhuri-orthography.html`.
  - `kalhuri`: ڕێزمان و مۆرفۆلۆژی کەڵهوڕی، ٢٠ وانە، `../courses/kelhuri-grammar/index.html`.
- هەردوو هەڵبژاردە لە ژێر بازنەی باشور دانراون؛ لە UI ـدا سەرەتا REGION 03 دەکرێتەوە و پاشان هەڵبژاردەکانی کۆرس دەردەکەون.

## ٢. بڵاوکردنەوە و artifact
- Pages run: `52238322907`، status/conclusion: `completed/success`.
- Deploy log بە ڕوونی دەڵێت artifact ID `18026184659` بە Pages version ـی `7c1729188fee42fc95f1c9e36e63f3eb5c23029e` deploy کراوە و `Reported success!`.
- Artifact ـەکە دابەزێنرا و ناوەڕۆکی `artifact.tar` پشکنرا؛ `lessons/catalog.html` ـی artifact هەردوو ناوی کۆرس، هەردوو `data-language` و بەستەرە دروستەکانیان لەخۆ دەگرێت.
- Live dashboard smoke run `52238314208` بە سەرکەوتوویی تەواو بوو.

## ٣. پشتڕاستکردنەوەی پەڕە گشتییەکان
- `learning.html` لە URL ـی گشتی کۆرسی ڕێنووسی کەڵهوڕی و کۆرسی ڕێزمانی کەڵهوڕی بە دوو لینک و ژمارەی وانەی ١٢ و ٢٠ پیشان دەدات.
- لینکی ڕێنووسی کەڵهوڕی کرایەوە؛ پەڕەکە ناونیشانی دروست و لیستی ١٢ وانەی هەیە.
- لینکی ڕێزمان و مۆرفۆلۆژی کرایەوە؛ پەڕەکە ناونیشانی دروست و لیستی ٢٠ وانەی هەیە.
- Web crawler ـی کاتەلۆگی `lessons/catalog.html` هێشتا snapshot ـێکی کۆن پیشان دا (کەڵهوڕ و لەکی وەک dialect choice). ئەمە لەگەڵ artifact ـی نوێ ناگونجێت؛ بەهۆی نەبوونی browser ـی گرافیکی/force-refresh لەم پشکنینەدا، دۆخی cache لە وێبگەڕی بەکارهێنەر بە دڵنیایی دیاری نەکراوە. نابێت ئەم snapshot ـە بە بەڵگەی deploy نەبوونی کۆد لە artifact وەربگیرێت.

## ٤. سنووری تۆمارکردن و پێشکەوتنی قوتابی
- ٢٠/٢٠ پەڕەی وانەی ڕێزمان لە artifact ـی release ـی پێشوو `supabase-config.js` و `kelhuri-progress.js`یان بار دەکرد؛ workflow ـی `Check Kelhuri student release` و static validator ـەکەش کۆدی dashboard/enrollment/progress پشکنین دەکەن.
- ئەمە بەڵگەی بوونی integration لە کۆدە، نەک بەڵگەی کارکردنی production backend بە هەژماری قوتابییەکی ڕاستەقینە.
- Migration ـی `20261226124934_enable_kelhuri_grammar_progress` تەنها لە test workflow ـی PostgreSQL ـی کاتی پشکنراوە؛ لەم کارەدا هیچ query یان گۆڕانکارییەک لە production Supabase نەکرا.
- تۆمارکردنی ڕاستەقینە، RPC، RLS و پاشەکەوتکردنی پێشکەوتن بە هەژماری قوتابی لە production هێشتا بە تاقیکردنەوەی ڕاستەوخۆ پشتڕاست نەکراوەتەوە.

## ٥. بڕیاری ئێستا
- دەرکەوتنی هەردوو کۆرس لە پەڕەی فێربون و گەیشتنیان بە پەڕەی ١٢ و ٢٠ وانە پشتڕاست کراوەتەوە.
- کۆدی کاتەلۆگ لە main و artifact ـی Pages نوێیە؛ snapshot ـی crawler بۆ کاتەلۆگ کۆنە و پێویستی بە browser verification هەیە.
- کارکردنی تۆمارکردن و پێشکەوتنی قوتابی لە production هێشتا پشتڕاست نەکراوەتەوە. هیچ داتای قوتابی، production DB، migration، secret یان setting دەست‌کاری نەکرا.
