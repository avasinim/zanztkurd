# دۆخی چالاکسازیی دوو کۆرسی لەکی — پشکنینی ٣٠ی کانوونی یەکەمی ٢٠٢٦

## ١. دۆخی کارە ناوەڕۆکییەکان
- کۆرسی یەکەم: ٩ وانەی ژمارەدار هەیە و پشکنینی یەکگرتووی وانەکانی ١–٩ ئاماژە بەوە دەکات کە ئەمانە بە تەنیا کۆرسی تەواوی ڕێنووسی سەرەتایی نین؛ زۆربەیان دەنگناسیی هەرسینن. بابەتەکانی ڕێنووسی پراکتیکی، پەیوەندیی دەنگ/نووسین، خوێندنەوە و نووسین و ڕاهێنانی فێرخواز هێشتا پێویستیان بە ڕێکخستن و تەواوکردن هەیە.
- کۆرسی دووەم: ٤٠ وانەی ژمارەدار لە لیستی ناوەڕۆکدا هەن؛ پشکنینە سەرچاوەییەکانی وانەکان و پاشکۆکان لە لقەی archive کۆکراونەتەوە. ئەمە بەڵگەی پشکنینی سەرچاوەییە، نەک پەسەندی کۆتاییی هەموو وانەکان یان چالاکسازی.
- وانەی ٣٩: پاشکۆی پشکنینی -a/-ka و =a، کۆمیت 3edd3a53abc83ca661d7d1b0c7c45434cd38a0eb.
- وانەی ٤٠: پاشکۆی پشکنینی -e/-ī/-īk، کۆمیت 1abf6cb06ca5501f9a3ae69eea66326cf3e616ba.

## ٢. دۆخی پێشبینینی گشتی
- PR #713 «Sanitize Laki learner previews before HTML rendering» داخرا و merge کرا.
- Merge commit: 240c7c3891bfcbe0b396e543cf625ce674176436.
- Push workflows لەسەر merge commit هەموویان سەرکەوتوو بوون:
  - Validate Laki test-only runtime preview — 52719245666
  - Validate Avasin Laki pathway integration — 52719245199
  - Validate lesson navigation — 52719245637
  - Enforce protected lesson noindex — 52719245665
- PR #710 داخرا، بەڵام merge نەکرا؛ نابێت وەک سەرچاوەی بڵاوکردنەوە بەکاربهێنرێت.
- پێشبینینی سەلامەت، بە مانای deploymentی Pages یان تۆمارکردنی کۆرس لە runtime نییە.

## ٣. دۆخی مانیفێست و runtime
- laki/course-content-manifest.json هێشتا statusی content_inventory_only_not_runtime_activation ـە.
- laki/runtime-integration-candidate.json هێشتا proposal_only_not_active ـە.
- runtimeCourseId و runtimeLessonKey بۆ هەموو ٤٩ وانە null ـن.
- پشکنینی Supabaseی ٣٠ی کانوونی یەکەم: لە production و testدا هیچ تۆماری کۆرسی لەکی و هیچ ڕیزی lesson_contentی لەکی نییە.
- Production 65 migration و test 38 migration هەیە؛ ناوە هاوبەشەکانیش version IDی جیاوازن. هیچ migrationی Laki لە هەردوو مێژوودا نییە.
- مێژووی migration هێشتا چارەسەر نەکراوە: فایلە ڕەسەنەکانی migration نەدۆزراونەتەوە بە تەواوی، duplicate local version هەیە، و جیاوازیی ناوەڕۆکی هەمان version هەیە. فایلە .sql.txt ـەکان بەڵگەی reconstructed ـن، نەک migrationی ڕەسەنی جێبەجێکراو.

## ٤. هەنگاوە پێویستەکان بە ڕیز
1. فایلە ڕەسەنەکانی migration و metadata لە backup/source control یان لەلایەن نووسەرانی migration ـەوە بەدەستبهێنرێن.
2. خشتەی reconciliation دروست بکرێت: version، ناو، digestی SQL، دۆخی جێبەجێکردن، و provenance؛ duplicate و divergence چارەسەر بکرێن.
3. جیاوازیی schema/securityی production و test لەلایەن پێداچوونەوەی تەکنیکییەوە هەڵسەنگێندرێت.
4. تەنیا دوای ئەوە migrationی پەسەندکراوی کۆرس و ٤٩ lesson mapping دروست بکرێت.
5. HTMLی پاککراو لەگەڵ provenance بگوازرێتەوە؛ پاشان تاقیکردنەوەی syntheticی enrollment، access، prerequisites و completion بکرێت، بەبێ دەستکاریی learner rowsی ڕاستەقینە.
6. تاقیکردنەوە نمرەدارەکان ناچالاک بمێنن تا کلیلی وەڵام لە شوێنی server-only هەڵبگیرێت، پاراستنی مێژووی گشتیی Git بە پلانی پەسەندکراو چارەسەر بکرێت، و server-side scoring و authorization تاقی بکرێنەوە.
7. بڵاوکردنەوەی Pages و چالاککردنی کۆرس تەنیا دوای بەڵگەی runtime و live learner-flow tests.

## ٥. سنووری پاراستن
هیچ migration repair، db push، reset، SQLی production، import، Pages deployment، history rewrite، force-push، گۆڕینی visibility، enrollment یان learner progress write لەم پشکنینەدا نەکراوە. ئەم سنوورانە بەهۆی پاراستنی داتای بەکارهێنەران و مێژووی migration پێویستن.

**بڕیاری کۆتایی:** ناوەڕۆکی کۆرسی دووەم تا وانەی ٤٠ پشکنینی ئەرشیفیی وەرگرتووە؛ کۆرسی یەکەم هێشتا پێویستی بە تەواوکردنی syllabus هەیە؛ هەردوو کۆرس لە runtime چالاک نین. هەنگاوی داهاتوو کار لەسەر migration reconciliation ـە، نە زیادکردنی وانەی ژمارەدار.
