# دۆخی پاشکەوت، پێشخستنی وانەکان و ئامادەیی چالاککردنی کۆرسەکانی لەکی
**بەروار:** 2026-12-30
**دۆخ:** ڕاپۆرتی تۆمارکردن و پشکنینی خوێندنەوە؛ هیچ گۆڕانکارییەکی داتابەیس یان پەڕەی بەرهەمهێنان ئەنجام نەدراوە.

## ١. کارە پاشکەوتکراوەکانی ئەم قۆناغە
- پشکنینی ناوەڕۆکی وانەی ٢٦: خۆگەڕ و یەکتری.
- پشکنینی ناوەڕۆکی وانەی ٢٧: پارتیکڵەکانی پەیوەندی و ئاماژە.
- پشکنینی ناوەڕۆکی وانەی ٢٨: کرداری bī-/bu- «بوون/بوونە».
- پشکنینی ناوەڕۆکی وانەی ٢٩: پێشگرە مۆدالییەکان و نیشانەکانی نەرێنی.

## ٢. بەڵگەی پاشکەوتی وانەی ٢٨
- فایل: laki/archive/Course2_Lesson28_Bin_Become_Internal_Audit_2026-12-30.md
- کۆمیت: f6c3b613ccbfcc140283fa596cf1cd83933e8773
- SHAی دوای خوێندنەوە: 039dd9b78b94275af9b6440d8cda5d63b43eca07
- URL: https://github.com/avasinim/zanztkurd/blob/archive/laki-chat-drafts-2026-12-30/laki/archive/Course2_Lesson28_Bin_Become_Internal_Audit_2026-12-30.md

## ٣. بەڵگەی پاشکەوتی وانەی ٢٩
- فایل: laki/archive/Course2_Lesson29_Modal_Negative_Prefixes_Internal_Audit_2026-12-30.md
- کۆمیت: ec93a4b078f1c793866f96ae58c6ed3d5d9201bc
- SHAی دوای خوێندنەوە: 75e32888039dc12a200f0c5d550fc1db202d38b9
- URL: https://github.com/avasinim/zanztkurd/blob/archive/laki-chat-drafts-2026-12-30/laki/archive/Course2_Lesson29_Modal_Negative_Prefixes_Internal_Audit_2026-12-30.md

## ٤. دۆخی ناسنامە و کۆنتێنتی کۆرس
لە manifestی main:
- کۆرسی یەکەم: ٩ وانەی ژمارەکراو؛ runtimeCourseId و runtimeLessonKey بۆ هەموویان null ـە.
- کۆرسی دووەم: ٤٠ وانەی ژمارەکراو؛ runtimeCourseId و runtimeLessonKey بۆ هەموویان null ـە.
- publicationState بۆ هەموو وانەکان public_sorani_draft ـە.
- runtime-integration-candidate.json دۆخی proposal_only_not_active هەیە.
- کۆرسی یەکەم بە ڕوونی بە تەواوی ڕێنووسی بنەڕەتی لەکی ناسێنراوە؛ چونکە ٩ وانەکەی ئێستا بە سەرەکی دەنگ و فۆنۆلۆجیی هەرسین دەگرنەوە.

## ٥. پشکنینی خوێندنەوەی داتابەیس
پرسیاری SELECT لە production و test جێبەجێ کرا. لە هیچ‌کامدا ڕیزی کۆرسی لەکی یان تۆماری lesson_contentی لەکی نەدۆزرایەوە. ئەمە واتە کۆرسەکانی لەکی لە پلاتفۆرمی فێرخوازاندا تۆمار و چالاک نەکراون.

## ٦. بڕیاری پاراستن
بەهۆی نەبوونی ڕیزی کۆرس و lesson_content، نەبوونی runtime IDs، و ناهاوتاییی مێژووی migration لە نێوان ژینگەکان، هیچ SQLی نوێ، migration repair، db push، reset، یان نووسینەوەی داتابەیسی بەرهەمهێنان ئەنجام نەدرا. ئەم ڕێگرییە بۆ پاراستنی داتای فێرخوازان و سیستەمی ئێستا گرنگە.

## ٧. پێویستییەکانی چالاککردنی داهاتوو
1. پەسەندکردنی mappingی runtime بۆ هەردوو کۆرس و هەر وانەیەک.
2. یەکخستنەوە و پشکنینی migration source/history لە production و test.
3. دروستکردنی migrationی پشکنراو بۆ course rows و lesson_content؛ بەبێ دروستکردنی enrollment/progress.
4. پشکنینی RLS، دەستگەیشتنی فێرخواز و پاراستنی هەڵسەنگاندن؛ هیچ answer keyێک نابێت بۆ browser بڵاو بکرێتەوە.
5. تاقیکردنەوەی render، navigation، و دەستگەیشتنی فێرخواز لە ژینگەی test.
6. پاشان PR و CI و deployی پەسەندکراو؛ تەنیا دوای read-back و smoke test دەتوانرێت چالاکی ڕاگەیەنرێت.

## ٨. سنووری ئەم ڕاپۆرتە
ئەم ڕاپۆرتە پاشکەوتی دۆخ و بەڵگەکانە. بەخۆی چالاککردنی کۆرس ناکات، main ناگۆڕێت، Pages deploy ناکات، و هیچ زانیاریی فێرخوازێک دروست یان دەستکاری ناکات.

**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**
