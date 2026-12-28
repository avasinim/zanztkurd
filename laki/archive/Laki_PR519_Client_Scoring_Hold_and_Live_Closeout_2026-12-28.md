# تۆماری پاشکۆی PR #519 — ڕاگرتنی نمرەدانی لای کڕیار و پشکنینی بڵاوکردنەوە

**بەروار:** ٢٨ی کانوونی یەکەمی ٢٠٢٦  
**کۆمیتی main:** `db011572528e360cf3e18a87b13fbb6ecbc077d1`  
**PR:** https://github.com/avasinim/zanztkurd/pull/519

## گۆڕانکارییەکان
- لە `laki/reader.html` هێنانی assessment JSON لە browser و بەراوردکردنی `correctOption` لابرا.
- خوێنەر ئێستا ئاگادارییەکی ڕوون پیشان دەدات کە تاقیکردنەوەی نمرەدار تا ئامادەبوونی scoring ـی server-side ناچالاکە.
- `scripts/validate_laki_pathway.py` نوێکرایەوە بۆ پشکنینی ئەم دۆخی پارێزراوە و ڕەتکردنەوەی کۆدی client-side scoring.
- PR #519 بە squash merge کرا؛ کۆمیتی merge: `db011572528e360cf3e18a87b13fbb6ecbc077d1`.

## پشکنینی CI و بڵاوکردنەوە
- PR checks: Validate Avasin Laki pathway integration، Validate lesson navigation، Validate Laki test-only runtime preview — هەموویان success.
- Main runtime preview: https://github.com/avasinim/zanztkurd/actions/runs/52292436863 — success.
- GitHub Pages build/deployment: https://github.com/avasinim/zanztkurd/actions/runs/52292434817 — success.
- Laki reader live smoke: https://github.com/avasinim/zanztkurd/actions/runs/52292436830 — success.
- Live smoke پەڕەی reader، ٢٠ لینکی Course 1، ٤٥ لینکی Course 2 و چەند learner draft ـی دیاریکراوی پشکنین کرد.

## سنووری ئاسایش — زۆر گرنگ
ئەم گۆڕانکارییە تەنیا ڕێگای نمرەدانی لای browser لە خوێنەری ئێستادا لادەبات. ٤٩ assessment JSON و ٢٤٥ `correctOption` و ٢٤٥ `explanation` لە سەرچاوەی گشتی و لە مێژووی Git ـدا هێشتا هەن. ئەم PR ـە نە assessment file ـی گشتیی سڕیوەتەوە، نە مێژووی Git پاککردووەتەوە و نە deployment ـە کۆنەکان گۆڕیوە. بۆ پاککردنەوەی مێژووی گشتی، پێویستی بە بڕیاری ئاگادارانە و ڕێکخستنی هەموو clone/fork ـەکان هەیە؛ ئەم کارە لەم PR ـەدا نەکراوە.

## کاری ماوە بۆ scored assessment و activation
١. گواستنەوەی answer key و grading explanation بۆ شوێنی server-only، بە دڵنیایی لەوەی لە bundle و response ـی learnerدا دەرناکەون.
٢. چارەسەرکردنی migration-history drift و یەکسانکردنی security ـی test/staging لەگەڵ production؛ تا ئەو کاتە هیچ migration repair، db push، reset یان production write نابێت.
٣. زیادکردنی Laki course/lesson records و completion sequence لە ژینگەی test/staging، لەگەڵ authorization و enrollment.
٤. جێبەجێکردنی Edge Function ـی scoring کە user ID لە JWT پشتڕاستکراوەوە وەربگرێت و score/passed لە server هەژمار بکات؛ client نابێت نمرە یان user ID بنێرێت.
٥. ڕێگریکردن لە INSERT/UPDATE ـی client بۆ quiz results و تاقیکردنەوەی synthetic E2E پێش هەر deployment ـێکی scored.
٦. تا تەواوبوونی ئەمانە، تاقیکردنەوەی نمرەدار ناچالاک دەمێنێتەوە.

## سنووری کاری ئەنجامدراو
هیچ Supabase table، row، function، policy، migration، enrollment، progress یان quiz result نەگۆڕدرا. هیچ Git history rewrite نەکرا. سەرکەوتنی Pages deployment بە مانای activation ـی کۆرسەکان لە learner enrollment/progression runtime نییە.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
