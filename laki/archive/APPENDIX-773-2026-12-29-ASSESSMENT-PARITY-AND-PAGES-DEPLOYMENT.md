# پاشکۆی #773 — پشکنینی هاوتاییی تاقیکردنەوە و ڕێڕەوی GitHub Pages — 2026-12-29

## ١. مەبەست و سنوور
ئەم پاشکۆیە ئەنجامی پشکنینی PR ـەکانی هاوتاییی تاقیکردنەوەی کۆرسی Laki، بەراوردیان بە دەقی فێرخواز، و دۆخی بڵاوکردنەوەی GitHub Pages تۆمار دەکات. ئەم کارە تەنها audit و تۆمارکردنی بەڵگەیە؛ چالاککردنی نمرەدان، گۆڕینی داتابەیس یان بڵاوکردنەوەی نوێ نییە.

## ٢. پشکنینی وانەکانی ٢٩، ٣٥، ٣٦ و ٣٧
- **PR #668 — وانەی ٢٩:** پێنج پرسیار لەگەڵ دەقی فێرخواز بەراورد کران؛ پرسیار، هەڵبژاردە و کلیلی وەڵام هاوتانن. کلیلی وەڵامەکان: B، B، B، A، A. جیاوازیی =DRCT لە نموونەی (314) و =IND پارێزراوە؛ EU? لە نموونەی (341) بە نادیاریی سەرچاوە ماوەتەوە. دوو دەستکاریی پرسیار تەنها بۆ نزیککردنەوەی دەربڕین لە دەقی فێرخواز بوون. کۆمێنتی پشکنین لە PR تۆمار کرا؛ PR هێشتا Draft و open ـە.
- **PR #673 — وانەی ٣٥:** پێنج پرسیار هاوتان؛ کلیلی وەڵامەکان A، A، A، B، B. جیاوازیی arin=e، arin=ī و varin=ī و glossی =a بە IND پارێزراوە. PR داخراوە و merge نەکراوە.
- **PR #674 — وانەی ٣٦:** پێنج پرسیار هاوتان؛ کلیلی وەڵامەکان B، A، A، B، A. جیاوازیی yāی تاک لە yā … yāی دووبارەکراو، و سنووری نموونەکانی =ö، =a و na … na پارێزراوە. PR داخراوە و merge نەکراوە.
- **PR #675 — وانەی ٣٧:** پێنج پرسیار هاوتان؛ کلیلی وەڵامەکان A، B، A، A، B. ئەرکی نموونەیی =ör، =ī، =as، =er و =ā بە سنووری نموونەکانی سەرچاوە پارێزراوە؛ نموونەی Fattah وەک بەڵگەی لاوەکی جیا کراوەتەوە. PR داخراوە و merge نەکراوە.
- ئەم هاوتاییانە پشکنینی پارێزگاریی نێوان تاقیکردنەوە و دەقی فێرخواز دەسەلمێنن؛ بەڵگەی پشکنینی نوێی سەربەخۆی هەموو سەرچاوەی زمانەوانی نین.

## ٣. دۆخی PR ـەکانی تاقیکردنەوەی Laki
- **PR #703** — Course 1، وانەکانی 01 و 06–09: assessment JSON ـەکان بە دەقی فێرخواز بەراورد کران؛ 241 پرسیار لە 49 assessment ـی پەیوەستدا هەژمار کراون. پشکنینی schema، ID، prompt، options و correctOption بۆ پێنج فایل ئەنجام درا؛ fixture ـی readiness test بۆ assessment ـی 6 پرسیاریش زیاد کرا. پێنج workflow ـی CI لە headی 16d4da1802ef42523c0e3beb3c5ff28db807724c سەرکەوتوون. PR Draft و open ـە؛ merge نەکراوە.
- **PR #704** — workflow ـی opt-in بۆ بڵاوکردنەوەی artifact ـی پاککراو: workflow_dispatch و boolean ـی deployی default=false زیاد کرا؛ deployment تەنها بە هەڵبژاردنی ڕوونی deploy=true دەکرێت. artifact ـی staging 230 تۆماری هەبوو، هیچ assessment JSON ـی Laki تێدا نەبوو، تەنها laki/reader.html لە ڕێڕەوی Laki ماوەتەوە و 20 پەڕەی وانەی ڕێزمانی کەڵهوڕی تێدا بوو. پێنج workflowی CI لە headی پشکنراودا سەرکەوتوون. PR Draft و open ـە؛ merge و deployment نەکراون.

## ٤. بەڵگەی دۆخی GitHub Pages
- PR #688 تەنها artifact ـی stagingی پاککراوی دروست کرد؛ بەڵام merge ـەکە workflow ـی بنەڕەتیی Pages ـی هەڵخست کە artifactی repository root بە path: . دروست کرد و deployی کرد. لە log ـی deploymentدا actions/deploy-pages@v5 و artifactی github-pages پشتڕاست کرانەوە.
- هەمان ڕەفتاری root artifact لە run ـەکانی دوای mergeی #689 و هەروەها runی 52531563993 دووبارە بینرا.
- بۆیە staging artifactی PR #688 ئەو artifactە نەبوو کە Pagesی گەیاند. لەو بەڵگانەدا Pages source هێشتا branch-based بوو، نەک GitHub Actions.
- PR #704 workflowی deploymentی پارێزراوی opt-in ئامادە دەکات، بەڵام بۆ بەکارهێنانی پێویستە خاوەنی ڕێکخستنەکە لە Settings → Pages → Build and deployment → Source هەڵبژاردەی GitHub Actions دابنێت. ئەم گۆڕانە لە connector ـەوە نەکراوە و نابێت بە ئەنجامدراو دابنرێت تا پشتڕاست بکرێتەوە.
- تا پێش پشتڕاستکردنەوەی Pages source، mergeکردنی PR ـی نوێ بۆ main دەتوانێت workflowی کۆنی root deployment هەڵبخات؛ بۆیە #703 و #704 Draft ماونەتەوە.
- وەرگرتنی HTTP ـی ڕاستەوخۆی هەموو route ـە گشتییەکان لەم audit ـەدا بە تەواوی پشتڕاست نەکراوەتەوە؛ deployment success بە مانای دڵنیایی لە ناوەڕۆکی هەر route ـێک نییە.

## ٥. پاراستنی assessment و سنووری نمرەدان
- repository گشتییە و assessment JSON ـەکان answer-key و explanationیان هەیە؛ لابردنیان لە artifactی Pages بە تەنها نهێنییان ناکات، چونکە raw Git و مێژووی commit هێشتا دەتوانن دەستیان پێ بگات.
- readerی Laki assessment JSON نالێنێت و scored assessment چالاک نییە.
- هەموو PR ـەکانی هاوتاییی تاقیکردنەوە لە پاشکۆی #773دا تەنها parity/structure ـیان پشکنراوە؛ هیچ نمرەدانێکی فێرخواز، runtimeی scored، authorization یان server-side scoring چالاک نەکراوە.
- پێش چالاککردنی scored assessment، وەڵامی ڕاست و explanation دەبێت لە repository گشتی و مێژووی گەیشتوودا لاببرێن، بخرێنە server-only store و لە لایەن server ـەوە بە authorization پشکنین بکرێن.

## ٦. سنووری دەست‌کاری و پاراستن
- هیچ production Supabase، migration، student data، credentials، secrets یان production setting دەست‌کاری نەکرا.
- هیچ Pages source setting لەلایەن ئەم کارەوە نەگۆڕدرا.
- هیچ PR ـی Draftی assessment parity merge نەکرا و هیچ scored runtime چالاک نەکرا.
- هیچ بانگەشەی live update بۆ routeێک ناکرێت تا deployment و وەرگرتنی دەقی route بە ڕاستەوخۆ پشتڕاست نەکرێنەوە.

## ٧. خاڵی بەردەوامی
1. بەردەوامبوون لە پشکنینی manualی assessment PR ـەکان و تۆمارکردنی mismatch ـەکان؛ PR ـەکان بەبێ پشکنینی نوێ merge نەکرێن.
2. Pages source دەبێت لەلایەن خاوەنی ڕێکخستنەوە بگۆڕدرێت بۆ GitHub Actions؛ پاشان #704 لەسەر mainی نوێ پشکنین و بە شێوەی opt-in deploy بکرێت.
3. دوای deployment، artifact و route ـە گشتییەکان بە ڕاستەوخۆیی پشکنین بکرێن.
4. چالاککردنی scored assessment تا تەواوبوونی architectureی server-only و security audit قەدەغەیە.