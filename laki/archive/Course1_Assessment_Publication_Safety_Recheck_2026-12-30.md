# پاشکۆی دووبارەپشکنینی پاراستنی assessmentی کۆرسی یەکەم — 2026-12-30

## بەڵگەی فایل
- لق: `audit/laki-course1-topic20-24-review-2026-12-30`
- workflowی staging: `.github/workflows/stage-pages-without-laki-assessments.yml`
- SHAی workflow: `8c490be6bc9d7f7a741dab5b06e372ca502c6772`
- reader: `laki/reader.html`
- SHAی reader: `5158e9791d2fea346cf9a1d82085b97b1a114fa8`

## ئەنجامی پشکنین
- ٩ ناوی assessmentی Course1 لە پێشتر تۆمارکراو، بە هەمان path لەم لقەدا fetch کران؛ هەموویان 404 بوون.
- workflowی staging بە ڕوونی `laki/assessments` لە candidateی Pages لادەبات و پاشان پشتڕاستی دەکاتەوە کە ژمارەی `laki/assessments/*.json` لە output سفرە.
- هەمان workflow ٦٦ دەقی فێرخواز بە sanitizer پاک دەکات، `remainingKeyMarkerCount == 0` دەخاتە ژێر پشکنین، و تەنها کۆپیی پاککراو بۆ Pages candidate دادەنێت.
- readerی Laki دەقی فێرخواز لە کۆپیی پاککراو دەخوێنێتەوە؛ workflowەکە بە ڕوونی دەڵێت raw Git drafts نابێت fetch بکرێن.

## ڕێکخستنی تێگەیشتن
- نەدۆزینەوەی ئەو ٩ فایلە لە لقەی پشکنین، بەڵگەی سڕینەوەی مێژوویی لە هەموو branch/tag/fork/commit نییە.
- پاشکۆی #773 بە دروستی ئاگاداری دەداتەوە کە لابردنی فایل لە Pages artifact بە تەنها نهێنیی answer key لە raw Git مێژوو ناکات.
- بۆیە ئەم پشکنینە تەنها پاراستنی Pages candidateی ئێستا پشتڕاست دەکاتەوە؛ پاککردنەوەی تەواوی Git history یان گۆڕینی scored assessment architecture پشتڕاست ناکاتەوە.
- scored assessment هێشتا نابێت چالاک بکرێت تا answer key لە server-only store بێت و server-side authorization و grading بە شێوەیەکی سەربەخۆ پشکنرابێت.

## سنووری دەست‌کاری
- هیچ assessment JSON، workflow، reader، `main`، Pages setting، Supabase، داتای فێرخواز یان runtime نەگۆڕدرا.
- ئەم پاشکۆیە تەنها تۆماری بەڵگەی دووبارەپشکنینە.
