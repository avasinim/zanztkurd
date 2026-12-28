# پاشکۆی پشتڕاستکردنەوەی بڵاوکردنەوەی کۆرسی ڕێزمان و مۆرفۆلۆژی کەڵهوڕ — 2026-12-28

## ١. کۆدی بڵاوکراو و پشکنینەکان
- PR #351: `test: strengthen Kelhuri 20-lesson progress release checks` — یەکخرایەوە.
- کۆمیتی main: `bf82716d9c974df14d4be5c35aeeef7aa13e16c5`.
- Pages deployment: run `52229088164` — `success`; Pages deployment version لە log ـدا هەمان کۆمیتە.
- Artifact ID: `18024195495`.
- CI: Check Kelhuri student release `52229089621`; Supabase bootstrap schema `52229089666`; lesson navigation `52229089640`; Laki pathway `52229089798`; protected lesson noindex `52229089658` — هەموویان `success`.

## ٢. پشکنینی artifact ـی Pages
- لە artifact ـی deployment ـی سەرەوە، پەڕەی کاتالۆگی کۆرس ٢٠ بەستەری جیاوازی هەیە؛ هەموویان وانەی ٠١ تا ٢٠ن.
- ٢٠/٢٠ پەڕەی وانە `supabase-config.js` و `kelhuri-progress.js`یان بار دەکەن.
- ٢٠/٢٠ پەڕە `main` ـی ناوەڕۆکیان هەیە و هیچ‌کام `noindex` نیە.
- Git blob SHA ـی `courses/kelhuri-grammar/lesson-01.html` لە artifact ـی deployment: `57b488596c4e775e918f0f08e5ca6ea9fc5ba52a`; ئەمە بە blob SHA ـی فایل لە `main` یەکسانە.
- لە artifact ـدا بەشەکانی «٥. بەڵگەی ڕاستەوخۆی سەرچاوە»، «٦. سنووری ئەم وانەیە» و سەردێڕی «سەرچاوەکان» لە وانەی ١دا نیین؛ فایلە نوێکراوەکەی main بە هەمان شێوە لە artifact ـدا هەیە.

## ٣. تێبینیی جیاوازیی نێوان crawler و deployment
- وەرگرتنی HTML ـی گشتی لە crawler ـی دەرەوە بۆ وانەی ١ ناوەڕۆکی کۆنی پیشان دا؛ بەڵام artifact ـی deployment ـی کۆمیتی نوێ و blob SHA ـی main یەکسانن.
- بۆیە ئەو snapshot ـە بەڵگەی ئەوە نیە کە artifact ـی نوێ نەگەیشتووەتە Pages؛ لەوانەیە snapshot/cache ـی crawler کۆن بێت. دۆخی ئەوەی وێبگەڕی هەر بەکارهێنەر چی دەبینێت بە تاقیکردنەوەی browser ـی نوێ/force refresh جیاوازە و لێرەدا بە شێوەی گرافیکی پشتڕاست نەکراوەتەوە.
- پەڕەی `learning.html` لە وەرگرتنی گشتی کۆرسی ٢٠ وانەیی پیشان دەدات؛ پەڕەی کاتەلۆگی کۆرس و ٢٠ لینکەکەشی لە crawler ـدا خوێندرایەوە.

## ٤. سنووری تاقیکردنەوە
- ئەم پشکنینە artifact، HTML، بەستەر و CI دەگرێتەوە؛ تاقیکردنەوەی گرافیکی RTL/مۆبایل و چوونەژوورەوەی قوتابی بە هەژماری ڕاستەقینە نیە.
- هیچ production DB، migration، داتای قوتابی، هەژمار، secret یان setting دەست‌کاری نەکرا.
- Migration ـی `20261226124934_enable_kelhuri_grammar_progress` تەنها لە test workflow ـی ephemeral PostgreSQL پشکنراوە؛ لە production دووبارە جێبەجێ نەکرا.
