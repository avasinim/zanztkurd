# ئەنجامی CI بۆ تاقیکردنەوەی staticی کاتالۆگ و reader

**بەروار:** ٣١ی کانوونی یەکەمی ٢٠٢٦  
**لق:** `audit/laki-course1-topic20-24-review-2026-12-30`

## ئەنجامی GitHub Actions

- Workflow: `Laki reader branch regression`
- Run ID: `52937344822`
- Commitی هەڵسووڕاندن: `caf8e8eb758f40da7dedcd167af591a972376e74`
- Job: `static-reader-regression`
- دۆخی Job: `completed`
- دەرئەنجام: `success`
- هەموو step ـەکان تەواو و سەرکەوتوو بوون، لەوانە stepی `Check catalog counts, manifest parity, source files, and reader boundaries`.

[بینینی ئەنجامی GitHub Actions](https://github.com/avasinim/zanztkurd/actions/runs/52937344822)

## ئەو شتانەی تاقیکرانەوە

سکریپتی `laki/tests/test_catalog_reader_boundaries.py` بە Pythonی standard library:
1. ژمارەی لیستەکانی کۆرسی ١ بە ٩ وانە + ١١ پاشکۆ پشتڕاست کردەوە.
2. ژمارەی لیستەکانی کۆرسی ٢ بە ٤٠ وانە + ٥ پاشکۆ پشتڕاست کردەوە.
3. هاوتایی ژمارەی وانە فەرمییەکانی مانیفێست لەگەڵ بەشی یەکەمی کاتالۆگ پشکنین کرد.
4. بوونی هەموو فایلە لینککراوەکان لە `laki/learner-drafts/` پشکنین کرد.
5. دووبارەبوونی لینکەکان ڕەت کردەوە.
6. دڵنیایی لە سنووردارکردنی previous/next بە هەمان `ol/ul`، پاراستنی DOMPurify و ئاگاداریی assessmentی ناچالاک وەرگرت.

## فایلەکان

- `laki/reader.html`: SHA `34d9296157e8630c124dbdce1bcd29b4583c6a3b`
- `laki/tests/test_catalog_reader_boundaries.py`: لە دوای چاککردنی regex، SHA `f1720050bc68cae4ec7a2641da457cda8365b78f`
- `.github/workflows/laki-reader-branch-check.yml`: زیادکرا بۆ تاقیکردنەوەی branch/PR؛ deployment ناکات.

## سنووری دەرئەنجام

ئەم CIیە تاقیکردنەوەی static ـە؛ browser end-to-end، خوێندنەوەی liveی GitHub Pages، Supabase runtime، completion RPC، assessment scoring، speaker/audio approval یان deployment تاقی نەکردووەتەوە. سەرکەوتنی ئەم job ـە بە مانای چالاکبوونی کۆرس لە Production نییە.

هیچ گۆڕانکارییەک لە `main`، Pages، Supabase، enrollment، learner progress یان assessment key نەکراوە.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
