# پشکنینی نوێی دۆخی assessment و reader — پڕۆژەی لەکی

**بەروار:** ٣١ی کانوونی یەکەمی ٢٠٢٦  
**لق:** `audit/laki-course1-topic20-24-review-2026-12-30`  
**ئامانج:** دیاریکردنی ئەوەی assessment لە وەشانی ئێستای لقی پشکنین هەیە، reader چی پیشان دەدات، و چی بۆ scoringی پارێزراو ماوە.

## ١. مانیفێستی کۆرس

فایلی `laki/course-content-manifest.json` (SHA: `9e9945f49e5e050a13c2592e594904e29fab90ac`) دۆخی خۆی بە `content_inventory_only_not_runtime_activation` دیاری کردووە. پێکهاتەی کۆرسەکان:
- `laki-course-1`: ٩ دەقی فێرخواز؛ `runtimeCourseId=null` و بۆ هەموو وانەکان `runtimeLessonKey=null`.
- `laki-course-2`: ٤٠ دەقی فێرخواز؛ `runtimeCourseId=null` و بۆ هەموو وانەکان `runtimeLessonKey=null`.
- هەموو ٤٩ وانە لە مانیفێستدا `public_sorani_draft` ـن.

## ٢. دۆخی فایلەکانی assessment

- لە treeی تەواوی لقی پشکنین، بوونی هیچ فایلێک لە `laki/assessments/` پشتڕاست نەکرا؛ خودی directory ـەکەش لە APIی GitHub بە 404 وەڵامی دایەوە.
- Workflowی `.github/workflows/stage-pages-without-laki-assessments.yml` بە ڕوونی دڵنیایی دەکات کە ژمارەی فایلە JSON ـەکانی assessment صفر بێت؛ ئەگەر directory هەبێت نابێت هیچ فایلێکی تێدا بێت.
- هەمان workflow دەڵێت Pages candidate تەنیا دەبێت artifact بێت و deployment ئەنجام نەدرێت. لە workflow ـەکەدا deploymentی Pages ناکرێت.
- ئەمە بە مانای سڕینەوەی مێژووی Git نییە. پاشکۆی server-side scoringی ٢٨ی کانوونی یەکەم تۆمار دەکات کە grading keys لە مێژووی گشتیی repoدا پێشتر ئاشکرا بوون؛ پاککردنەوەی مێژوو و cache بەبێ پلانی تایبەت و مۆڵەت بانگەشەی سڕینەوەی تەواو ناکرێت.

## ٣. دۆخی reader

فایلی `laki/reader.html` (SHA: `5158e9791d2fea346cf9a1d82085b97b1a114fa8`):
- دەقی فێرخواز لە `laki/learner-drafts/` بار دەکات و بە DOMPurify پاکی دەکاتەوە.
- assessmentی نمرەدار بە ئاگادارکردنەوەی ڕوون ناچالاک دەکات؛ دەڵێت تا دامەزراندنی scoringی سێرڤەری و پشکنینی پاراستن، تاقیکردنەوەکان ناگەڕێنەوە.
- هیچ JSONی assessment یان answer key لە reader ـەوە بار ناکرێت.

## ٤. پێویستییەکانی scoringی پارێزراو

پاشکۆی `laki/security/Laki_Assessment_Server_Scoring_Design_2026-12-28.md` بنەمای پێویستەکان دیاری دەکات:
1. وەرگرتنی ناسنامەی فێرخواز لە JWTی پشتڕاستکراوی Supabase Auth؛ نەک user_idی نێردراوی browser.
2. پشتڕاستکردنەوەی enrollmentی چالاک و پەیوەندیی وانە بە کۆرس.
3. answer key لە شوێنی server-only و بێ مۆڵەتی SELECT بۆ anon/authenticated.
4. Edge Function نمرە و دۆخی سەرکەوتن خۆی هەژمار بکات.
5. browser ڕێگەی INSERT/UPDATE/DELETEی ڕاستەوخۆی ئەنجامی quizی نەبێت.
6. rate limit، idempotency، rejectionی دووبارە/کەم/زیاد وەڵام، و audit log.
7. تاقیکردنەوەی end-to-end لە stagingێکی هاوشێوەی پاراستنی Production.

## ٥. کۆتایی و سنووری کار

| بابەت | دۆخی پشتڕاستکراو |
|---|---|
| Assessment JSONی گشتی لە لقی ئێستا | نییە |
| Reader noticeی assessment ناچالاک | هەیە |
| Scoringی سێرڤەری | دیزاینە، جێبەجێ نەکراوە |
| Answer keyی تایبەت | پشتڕاست نەکراوە |
| Runtime IDs لە مانیفێست | null بۆ هەموو ٤٩ وانە |
| Deploymentی Pages لەم workflow ـە | ناکرێت؛ artifact تەنیا |
| Git history cleanup | نەکراوە/پشتڕاست نەکراوە |
| DB، Edge Function، enrollment و progress writes | هیچ نووسینێک نەکراوە |

**هەنگاوی داهاتوو:** پێش هەر هەوڵێکی چالاککردنی assessment، پێویستە server-only key storage و Edge Function، دەسەڵاتی خشتەی result، enrollment checks و staging test جێبەجێ و پشکنین بکرێن. نابێت assessmentی browser-side بگەڕێندرێتەوە.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
