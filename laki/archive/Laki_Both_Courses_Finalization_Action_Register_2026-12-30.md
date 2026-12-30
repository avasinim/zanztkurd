# تۆماری یەکگرتووی کارە ماوەکان بۆ تەواوکردنی دوو کۆرسی لەکی — ٣٠ی کانوونی یەکەمی ٢٠٢٦

**کۆگای کار:** `avasinim/zanztkurd`  
**برانچی ئەرشیف:** `audit/laki-public-ref-inventory-archive-2026-12-30`  
**ئامانج:** دابەشکردنی کارە ماوەکان بە پێی کاریگەری و مەترسی؛ نە بانگەشەی تەواوبوونی کۆرس یان چالاکبوونی پلاتفۆرم.

## ١. دۆخی پشتڕاستکراوی ئێستا
| بەش | دۆخی بەڵگەدار | مانای دۆخەکە |
|---|---|---|
| کۆرسی یەکەم | ٩/٩ وانەی ژمارەدار پشکنینی ناوەڕۆکیان بۆ کراوە | پشکنینی دەق؛ نە پەسەندی فەرمیی سیلابس یان QAی هەموو چاپ/دەنگ |
| کۆرسی دووەم | ٤٠/٤٠ ڕەشنووس پشکنینی ناوەڕۆکیان بۆ کراوە | پشکنینی دەق؛ نە تەواوبوونی ٢٤ بابەت یان پەسەندی ئەکادیمی |
| پلانی کۆرسی دووەم | ماتریسی بەڵگەیی ٢٤ بابەت دروست کراوە | ماتریسەکە پێشنیارییە؛ پەسەندی خاوەن پڕۆژەی دەوێت |
| learner platform | لە پشکنینی پێشوو هیچ Laki course/lesson_content row لە production/test نەبوو | پێویستی بە migration و registrationی ڕێکخراو هەیە؛ هێشتا چالاک نییە |
| assessment | scored assessment runtime disabled؛ کلیلەکان server-only نین | نابێت quizی نمرەدار بڵاو بکرێتەوە تا grading و authorizationی سێرڤەر جێبەجێ و تاقی بکرێنەوە |
| GitHub PR #713 | پاشکۆی پێشوو تۆماری کردووە: Ready for Review، open و unmerged | پێویستی بە reviewی مرۆیی؛ Ready for Review واتای merge نییە |

## ٢. کارە پێشەنگەکان بە ڕیزبەندی

### P0 — پاراستنی داتا و بڵاوکردنەوە
- [ ] هیچ assessment key یان JSONی کۆن مەگەڕێنەوە بۆ public runtime.
- [ ] assessment runtime لە disabled بمێنێتەوە تا server-only keys، server-side grading، enrollment authorization، rate limiting و E2E tests جێبەجێ و پشتڕاست نەکرێنەوە.
- [ ] PR #713 بە reviewی کۆد و CI و artifactی نوێ پێداچوونەوەی بۆ بکرێت؛ merge تەنیا بە بڕیاری ڕوونی خاوەن پڕۆژە.
- [ ] هیچ Git history rewrite، force-push، branch/tag deletion، repository visibility change یان Pages deploy بەبێ بڕیاری تایبەت مەکە.

### P1 — کۆتاییهێنان بە دەقی فێرخواز
- [ ] کۆرسی یەکەم: ماتریسی بۆشاییەکان بگۆڕە بۆ لیستی وانە/بابەتی دیاریکراو؛ درێژیی بزوێن و glide، consonant clusters، grapheme inventory، sound–writing mapping، reading/writing text.
- [ ] کۆرسی دووەم: ماتریسی ٢٤ بابەت لەگەڵ خاوەن پڕۆژە پەسەند بکرێت؛ ئەو بابەتانەی بەشێکین بە وانەی تەواو وەک خۆیان ناناسێنرێن.
- [ ] ژمارەدانی بەشەکان تەنیا دوای گەڕانەوە بۆ version history یەکسان بکرێتەوە؛ هیچ ژمارە یان سەردێڕێکی ونبوو دروست مەکە.
- [ ] خشتەکانی Perfect/Pluperfectی وانەی ٢٠ بەراوردی خانە بە خانەیان لەگەڵ چاپی سەرچاوە بکرێت.
- [ ] ڕێنووسی سۆرانی، RTL، چاپ، مۆبایل، خشتەکان و هەموو ڕاهێنانەکان QA بکرێن.

### P2 — بەڵگەی دەنگ و شێوەزار
- [ ] تەنیا locatorە دەنگییە دیاریکراوەکان گوێ لێ بگیرێت و alignmentیان بپشکنرێت؛ locator بە مانای گوێگرتن نییە.
- [ ] نموونەکانی Fattah، DoBeS، ڕاپرسی و کۆرپەسی Harsin بە جیاوازیی سەرچاوە و پلەی بەڵگەیان پارێزرێن.
- [ ] هیچ یاسای هارسین بۆ Kuhdasht، Delfan یان Holeylan گشت مەکرێت بەبێ داتای سەربەخۆ.
- [ ] نەبوونی دەنگ یان قسەکەری هارسین نابێت دەقی سۆرانی بوەستێنێت؛ تەنیا پەسەندی دەنگ/شێوەزار بە جیاوازی ماوەتەوە.

## ٣. بۆچی چالاککردنی learner platform هێشتا ناکرێت
پشکنینی داتابەیسی پێشوو تۆماری کۆرسی لەکی و lesson_contentی لەکی لە production و test نەدۆزییەوە. مێژووی migrationی دوو ژینگەکە جیاوازیی زۆری هەیە و ناوی هاوبەشی migrationەکانیش بە versionی جیاواز تۆمار کراون. هەندێک فایل تەنیا reconstruction ـن، نەک migrationی ڕەسەن. بۆیە:
- migrationی نوێ لەسەر بنەمای گومان دروست مەکە؛
- migration history بە `repair` یان `push` مەگۆڕە؛
- SQLی production بە دەستی جێبەجێ مەکە؛
- پێش هەر نووسینێک source migrationە ڕەسەنەکان و دۆخی دوو ژینگەکە reconcile بکرێن.

## ٤. پێوەری ڕەزامەندی بۆ هەر کۆرس
کۆرس تەنیا کاتێک بە «ئامادەی بڵاوکردنەوەی دەقی فێرخواز» نیشان بدرێت کە: (١) پلانی وانە پەسەندکراو بێت، (٢) هەموو بابەتە پێویستەکان بە بەڵگە پۆشراوبن، (٣) QAی سۆرانی/RTL/چاپ/مۆبایل بێ کێشەی قورس تێپەڕێت، (٤) سەرچاوە و سنووری شێوەزار بۆ هەر نموونەیەک دیار بێت، (٥) assessment key لە public bundle نەبێت. ئەمە جیاوازە لە «چالاکیی learner platform» کە پێویستی بە migration، course registration، lesson mapping و enrollment/progress validation هەیە.

## ٥. تۆماری گۆڕان
ئەم فایلە تەنیا پاشکۆی ئەرشیفییە. لەم هەنگاوەدا هیچ دەقی فێرخواز، `main`، PR، Supabase، enrollment، learner progress، Pages یان deployment نەگۆڕدراوە. هەر کارێکی نووسین/چالاککردن لە داتابەیس و بڵاوکردنەوەدا بە پشکنینی تایبەت و ڕەزامەندیی ڕوونی خاوەن پڕۆژە پێویستە.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
## ٦. نوێکردنەوەی پشتڕاستکراوی PR #713 — ٣٠ی کانوونی یەکەمی ٢٠٢٦

پشکنینی نوێی GitHub پشتڕاستی کردەوە کە PR #713 (`Sanitize Laki learner previews before HTML rendering`) لە `2026-12-30T09:15:30Z` merge کراوە؛ merge commit: `240c7c3891bfcbe0b396e543cf625ce674176436`. سەرچاوە: `https://github.com/avasinim/zanztkurd/pull/713`.

برانچی `main` لە پشکنینی ئێستادا لە commitی `6c27fcc4f1d34f60f04ce121df67121174b9ceb9` بوو؛ ١٠ commit لە merge commitی PR #713 پێشتر بوو و behind نەبوو. Treeی recursive ناتەواو نەبوو (untruncated) و ئەمانەی پشتڕاست کردەوە:
- `scripts/build_laki_runtime_preview.py` لە main هەیە؛
- ٦٦ فایل Markdown لە `laki/learner-drafts/` هەیە؛
- هیچ فایلێکی `laki/assessments/*.json` لە treeی ئێستای mainدا نییە.

بۆ commitی ئێستای main، ئەم چوار workflow ـە بە `success` تەواو بوون: `Validate lesson navigation`، `Validate Laki test-only runtime preview`، `Validate Avasin Laki pathway integration`، `Enforce protected lesson noindex`. Run IDی preview validation: `52721150349`؛ artifact: `laki-test-only-preview-52721150349`، ID `18228626005`، 307,135 bytes، دروستکراو `2026-12-30T09:27:41Z` و کاتی بەسەرچوونی `2027-01-06T09:27:40Z`.

**سنووری پشتڕاستکردنەوە:** تەنیا سەرکەوتنی workflow و بوونی artifact پشتڕاست کراون؛ ناوەڕۆکی ZIPی artifactی نوێ لەم پشکنینەدا بە سەربەخۆیی نەخوێندراوەتەوە. هەروەها ژمارەی ٦٦ فایل، ژمارەی فایلە Markdownەکانە، نە ژمارەی وانە؛ پێشتر previewی ٤٩ وانەی فێرخواز (٩+٤٠) بە جیاواز پشتڕاست کرابوو.

**کاریگەری:** remediationی sanitizerی PR #713 ئێستا لە main ـە و CIی پەیوەندیدار سەرکەوتووە. بەڵام ئەمە مێژووی Gitی کۆن پاک ناکاتەوە، assessment runtimeی نمرەدار چالاک ناکات، Laki course/lesson rows لە Supabase دروست ناکات و بە مانای deploymentی Pages یان چالاکبوونی learner platform نییە.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو

## ٧. پشکنینی سەربەخۆی artifactی نوێی main — ٣٠ی کانوونی یەکەمی ٢٠٢٦

Artifactی workflowی `Validate Laki test-only runtime preview` بۆ commitی `main` (`6c27fcc4f1d34f60f04ce121df67121174b9ceb9`) داگیرا و ZIPەکە بە سەربەخۆیی پشکنرا:
- ناو: `laki-test-only-preview-52721150349`
- Artifact ID: `18228626005`
- Run ID: `52721150349`
- قەبارەی ZIP: 307,135 bytes
- SHA-256ی ZIP: `5d6df02c975bca82d05d0c2f51b0f198ca07293a0852b16e3e9d17914ca659a4`
- ٥٦ فایل لە ZIPدا؛ ٤٩ فایل HTMLی وانە.
- `preview-summary.json`: ٩ وانەی کۆرسی یەکەم + ٤٠ وانەی کۆرسی دووەم = ٤٩؛ `publicAssessmentSourceCount=0`.
- `preview-fidelity-audit.json`: `pass`، ٤٩/٤٩ وانە، ٠ شکست؛ تەنیا پێوانەی پێکهاتەی دەق بۆ HTML ـە، نە پشکنینی زمانەوانی.
- `learner-draft-readiness.json`: `pass`، ٤٩/٤٩؛ پێوانەی پێکهاتەی بەڵگەنامەیە، نە ئامادەیی زمانەوانی/ئەکادیمی.
- `assessment-security-audit.json`: ٠ public assessment source، ٠ ساختاری دزەکردنی کلیل لە HTML، ٠ دزەکردنی دەقی کلیل لە HTML، ٠ نیشانەی کلیل لە سەرچاوەی ئێستا.
- پشکنینی زیادەی HTMLی ٤٩ وانەش هیچ لە نیشانەکانی `ANSWER_KEY`، `correct_answer`، `answerKey`، `وەڵامی دروست`، `پاسخی ڕاست` یان `کلیل` نەدۆزییەوە.

**هۆشیاریی پابەند:** `historicalGitExposure=not_purged_or_verified` و `scoredQuizSafeToDeploy=false`؛ assessment runtime هێشتا `disabled_public_keys_retired_server_scoring_not_implemented` ـە. ئەم artifactە تەنیا previewی تاقیکردنەوەیە، نە importی داتابەیس، نە بڵاوکردنەوەی Pages، نە چالاککردنی learner platform. پشکنینی ٤٩/٤٩ی structure هیچ پەسەندی زمانەوانی یان ئەکادیمی بۆ وانەکان نادات.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو


## ٨. پشکنینی contract و manifestی runtime — ٣٠ی کانوونی یەکەمی ٢٠٢٦

دوو فایلی `main` بە جیاوازی خوێندرایەوە:
- `laki/runtime-integration-candidate.json` — دۆخی `proposal_only_not_active`؛ IDی پێشنیارکراوی کۆرسەکان `laki-course-1` و `laki-course-2` ـە، بەڵام خۆی دەڵێت هیچ course registration، `lesson_content` publication، enrollment یان گۆڕینی Supabase ناکات.
- `laki/course-content-manifest.json` — دۆخی `content_inventory_only_not_runtime_activation`؛ ٩ وانەی کۆرسی یەکەم و ٤٠ وانەی کۆرسی دووەم لە inventory ـدا هەن، بەڵام `runtimeCourseId` و `runtimeLessonKey` بۆ هەموو وانەکان `null` ـن.

**واتای کارگێڕی:** ٤٩ دەقی فێرخواز و پێشبینینی HTML هەیە، بەڵام mappingی runtime بۆ هیچ یەکێک لە ٤٩ وانەکان دانەنراوە. نابێت تەنیا بە دانانی IDی پێشنیارکراو، وەک چالاککردن پیشان بدرێت.

### Gate ـەکانی بڵاوکردنەوە کە لە candidate ـدا نووسراون
- کۆرسی یەکەم: `course1_syllabus_incomplete_disclosure_required`؛ کۆرسی ٩ وانەی ژمارەدارەکە بە تەواوی سیلابسی ڕێنووسی سەرەتایی ناژمێردرێت.
- کۆرسی دووەم: `sorani_draft_and_source_provenance_review`؛ دەقی سۆرانی و سەرچاوە/بەڵگەی هەر وانەیەک دەبێت پێداچوونەوەی بۆ بکرێت.
- هەردوو کۆرس: هیچ enrollment، profile، quiz-result یان learner progress row نابێت لە candidate mapping ـەوە دروست یان بگۆڕدرێت.
- Assessment: `disabled_public_keys_retired_server_scoring_not_implemented`؛ هیچ نمرەدانێکی client-side ڕێگەپێدراو نییە.

### بڕیاری داهاتوو
١. پێشنیاری course ID و lesson key ـەکان وەک **candidate** بهێڵرێنەوە تا خاوەن پڕۆژە و خاوەنی schema پشتڕاستیان بکەنەوە.
٢. پێش migration، schema، constraints، policies، completion RPC و migration sourceی ڕەسەن reconcile بکرێن.
٣. پاش پەسەندی سیلابس و mapping، migrationی reviewکراو و testی لە ژینگەی تاقیکردنەوە جێبەجێ بکرێت؛ پاشان production بە بڕیاری جیاواز.
٤. هیچ progress/enrollmentی فێرخواز دروست یان reset نەکرێت لە پرۆسەی importی ناوەڕۆکدا.

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
