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

## ٨. پشکنینی زیادە — PR #666، وانەی ٢٧
- پێنج پرسیاری تاقیکردنەوە بە دەقی فێرخواز بەراورد کران؛ Q1–Q4 لە prompt، هەڵبژاردە و کلیلی وەڵامدا هاوتانن.
- Q3 لە دەقی نوێدا بە دروستی دەپرسی کام فۆرم ئاماژەی دوور دەگەیەنێت؛ پەیوەندیی فۆرمەکان لە خشتەی `ī` = نزیک و `a` = دوور پشتڕاست کرایەوە. ژمارەی هەڵبژاردەی دروست لەم تۆماری گشتییەدا نانووسرێت.
- Q5: prompt نوێکراوەکە لەگەڵ دەقی فێرخواز نزیکە؛ بەڵام هەڵبژاردەی پەیوەندیدار هێشتا جیاوازیی دەربڕینی هەیە: لە دەقی فێرخوازدا «ڕیزبەندی و ئەرکی ڕێزمانی لە کۆنتێکستدا» و لە assessmentدا «شوێن و ئەرکی ڕێزمانی لە کۆنتێکستدا» نووسراوە. پێشنیار کرا هەمان دەربڕینی دەقی فێرخواز بە وشەبەوشە بگوازرێتەوە؛ کلیل لەم تۆماری گشتییەدا نانووسرێت. لەگەڵ دەقی فێرخواز نزیکە؛ بەڵام هەڵبژاردەی B هێشتا جیاوازیی دەربڕینی هەیە: لە دەقی فێرخوازدا «ڕیزبەندی و ئەرکی ڕێزمانی لە کۆنتێکستدا» و لە assessmentدا «شوێن و ئەرکی ڕێزمانی لە کۆنتێکستدا» نووسراوە. پێشنیار کرا هەمان دەربڕینی دەقی فێرخواز بە وشەبەوشە بگوازرێتەوە؛ کلیل لەم تۆماری گشتییەدا نانووسرێت.
- کۆی ئەنجام: ٤/٥ بە تەواوی هاوتان؛ Q5 تەنها mismatchێکی بچوکی دەقی هەڵبژاردەی هەیە. پشکنینی CI لە headی `009fabc046a1c5d38f29e01f44ab686179507d23` پێنج workflowی سەرکەوتوو بوو. کۆمێنتی ورد لە PR #666 تۆمار کرا؛ PR هێشتا Draft/open و merge نەکراوە.
- ئەم پشکنینە هاوتاییی دەق و تاقیکردنەوەیە؛ هیچ scored runtime یان نمرەدانی قوتابی چالاک نەکرا.

## ٩. پشکنینی سەرچاوە و assessment — PR #596، وانەی ١٣
- دەقی فێرخواز و پاشکۆی پشکنین بە بەشی 3.13.1.3، لاپەڕە چاپکراوەکانی 150–151 و footnote 127ی Belelli (2021) بەراورد کران.
- جیاوازیی `-in-`ی بنەڕەتی ئێستا و `-ān-`ی بنەڕەتی ڕابردوو پارێزراوە؛ زۆربەی فۆرمەکان بە دروستی وەک transitivizing، نەک هەمیشە factitive، ڕوون کراونەتەوە.
- بنەڕەتە بازسازی‌کراوەکان بە `*` نیشان‌دارن؛ فۆرمی کۆرپەسی `möwršine` لە بازسازییەکان جیا کراوەتەوە؛ دەرکەوتنی تاکەی `-an-` گشتاندن ناکات.
- هەموو ٥ کلیلی assessment لەگەڵ وانە و شیکردنەوەی سەرچاوە گونجاون؛ هیچ گۆڕینی assessment پێویست نەبوو. سنووری Harsin و نەکردنی acoustic audit بە ڕوونی تۆمار کراون.
- ٤ workflowی CI لە headی `b7b4353e383502fa42d7543012471ed39923a1a1` سەرکەوتوون. کۆمێنتی پشکنینی سەرچاوە لە PR #596 تۆمار کرا.
- PR #596 هێشتا open و non-draft ـە، بەڵام GitHub `mergeable=false` نیشان دەدات؛ merge نەکراوە. پێویستە دوای چارەسەری Pages و نوێکردنەوەی base، diff و CI دووبارە بپشکنرێن.
- هیچ production DB، student data، Supabase، migration یان deployment setting دەست‌کاری نەکرا.

## ١٠. پشتڕاستکردنەوەی CI — 2026-12-30
- PR #705، head `901c5f23d7044887f0cc5bbe5cdc98db86e7d507`: چوار workflowی `Validate Avasin Laki pathway integration`، `Validate lesson navigation`، `Validate Laki test-only runtime preview` و `Stage curated GitHub Pages without Laki assessment keys` هەموویان `completed/success` بوون.
- PR #704، head `e601e7e66bc973292c508266f49e3f931ee2c07d`: هەمان چوار workflow `completed/success` بوون.
- هەردوو PR کراوە و Draftن؛ هیچ یەکێک merge نەکراوە. ئەم ئەنجامە تەنها بۆ کۆمیتە دیاریکراوەکانە، نەک بۆ کۆمیتی دوای ئەم پاشکۆیە.
- Pages Source بۆ GitHub Actions پشتڕاست نەکراوەتەوە؛ هیچ deploymentێکی نوێ یان routeی زیندوو پشتڕاست نەکراوە. هیچ production DB، student data، Supabase یان migration دەست‌کاری نەکرا.

## ١١. پشکنینی بەردەوامی — 2026-12-30
- PR #654: patchی ڕێڕەوی Course 2 خوێندرایەوە؛ ٤٠ ڕەشنووس لە چوار قۆناغدا لە ٢٤ بابەتی پێشنیارکراو جیا کراونەتەوە. پەسەندی فەرمیی سیلابس و paradigm audit هێشتا تەواو نین.
- PR #653: patchی ڕێڕەوی Course 1 پشکنرا؛ ٩ وانەی ژمارەدار لە ١١ سەرچاوەی پشتیوانی جیا کراونەتەوە. دەنگناسیی هەرسین نابێت بە تەنیا وەک ڕێنووسی تەواوی لەکی حساب بکرێت.
- PR #151: تەنها بەشی corpus access audit پشکنرا؛ بوونی حەوت دەقی WAV/PDF لە تۆمارەکەدا هەیە، بەڵام هیچ acoustic alignment یان timestamp پشتڕاست نەکرا. تەواوی PR پشکنراو نیە.
- PR #161: patchی پاشکۆی کەڵهوڕی و پەنێڵ پشکنرا؛ تۆماری PR #155–#160 و ٢٠ وانە هەیە، بەڵام browser/network و enrollment end-to-end هێشتا پشتڕاست نەکراون. دۆخی mergeی #161 لەم پشکنینەدا پشتڕاست نەکرا.
- هەموو ئەم تۆمارانە patch review ـن؛ هیچ live deployment، student data یان production DB دەستکاری نەکرا.

## ١٢. پشکنینی CI و سنووری workflowی Pages — 2026-12-30
- headی نوێی پاشکۆ `24abb6d431df2e83191e5391f7142269d6dec661`: چوار workflow هەڵخراون؛ pathway integration (`52683085522`) queued، runtime preview (`52683085599`)، curated staging (`52683085449`) و lesson navigation (`52683085366`) in_progress بوون لە کاتی پشکنین. هیچ successێک بۆ ئەم headە تا ئەو کاتە پشتڕاست نەکرا.
- patchی #704 دووبارە خوێندرایەوە: `deploy` بە بنەڕەت false ـە؛ prepare/deploy تەنها بۆ workflow_dispatch بە deploy=true و refی main چالاک دەبن. artifactی candidate پێش deployment پشکنراو و upload دەکرێت.
- ئەم پشکنینە static review ـە؛ Pages Source و live routes پشتڕاست نەکران و deployment داوا نەکرا.

## ١٣. دەرئەنجامی CI بۆ کۆمیتی 0192c1e5 — 2026-12-30
- Validate Avasin Laki pathway integration: success (52683143060).
- Stage curated GitHub Pages without Laki assessment keys: success (52683143113).
- Validate Laki test-only runtime preview: success (52683143114).
- Validate lesson navigation: success (52683143144).
- هەموو چوار workflow بۆ headی `0192c1e57ef81a5a469f9f096810446d74db3144` سەرکەوتن. ئەمە بەڵگەی بڵاوکردنەوەی زیندوو نییە؛ Pages Source و live routes هەر پشتڕاست نەکراون.

## ١٤. دووبارە پشکنینی gate ـی بڵاوکردنەوە (#704)
- head: e601e7e66bc973292c508266f49e3f931ee2c07d؛ PR کراوە و Draft، mergeable=true، merged=false.
- deploy=false بنەڕەتە. prepare/deploy تەنها بۆ workflow_dispatch + deploy=true + refs/heads/main ڕێگەپێدراون؛ deploy پێویستی بە pages:write و id-token:write هەیە.
- configure-pages@v5 و deploy-pages@v5 پشکنینی سەرکەوتنی ڕاستەوخۆی Pages Source لەم patch ـەدا ناکەن؛ merge gate ـی خاوەن repository هەر پێویستە. workflow خۆی Settings ناگۆڕێت.
- پاش گۆڕینی Source: پشتڕاستکردنەوەی Settings، پاشان merge و manual dispatch لە main، دواتر پشکنینی live URL و artifact. هیچ کام لەم هەنگاوانە لێرەدا ئەنجام نەدرا.

## ١٥. CIی سەرکەوتوو و پشکنینی سنووری ژمارەی پرسیار (#703)
- چوار workflowی headی `5ef5a52292bedf640ce98871d4fddb10deb91cfb` success بوون (4/4).
- patchی #703 پشکنرا: workflowی preview ژمارەی گشتی لە 244 بۆ مەرجی زیاتر لە سفر گۆڕیوە، بەڵام unit test ژمارەی 241 بە وردی دەخوازێت. ئەمە ناهەماهنگی نییە ئەگەر 241 snapshotی ئێستا بێت، بەڵام سنووری دوو test جیاوازە: workflow بۆ inventoryی نەتەوە و unit test بۆ snapshotی دیاریکراو.
- testی پرسیاری بەتاڵ و ژمارە جیاوازەکان (3،5،6،7) زیاد کراون. بۆ ڕێگرتن لە تێپەڕینی کەمبوونەوەی پرسیارەکان، پێویستە snapshot یان minimum count بە ئاشکرا بەڕێوە ببرێت؛ ئەمە تەنها تێبینی پشکنینە و گۆڕانکاریی کۆد نەکرا.

## ١٦. وردکردنەوەی هەڵسەنگاندنی #703 و پشکنینی سەری PR — 2026-12-30
- دۆخی ڕاستەقینەی #703 دووبارە وەرگیرا: open، draft=true، merged=false، mergeable=true؛ headی تەواو `16d4da1802ef42523c0e3beb3c5ff28db807724c`.
- بۆ ئەم headە پێنج workflow سەرکەوتوون: curated Pages staging، Laki content manifest، lesson navigation، Laki test-only runtime preview، و Laki pathway integration (5/5).
- پشکنینی patch ـەکان ژمارەی پرسیاری وانە پێنجەکەی پشتڕاست کردەوە: L01=6، L06=3، L07=3، L08=7، L09=3. ئەمە هاوتاییی ژمارەییە و بە تەنیا سەرچاوە-پشکنینی نوێی بانگەشە زمانەوانییەکان نییە.
- `assessmentQuestionCount > 0` لە workflowی preview بۆ دڵنیایی لە inventoryی بەتاڵ‌نەبوونە؛ unit test بە جیاوازی snapshotی ئێستای 241 دەپشکنێت. نابێت ئەم دوو مەرجە بە خۆیان وەک ناهەماهنگی یان هەڵەی پشتڕاستکراو ناوبنرێن.
- تاقیکردنەوەی empty assessment لە readiness test زیاد کراوە؛ ژمارەکانی 3،5،6،7 قبوڵ دەکرێن، بەڵام inventoryی بەتاڵ ڕەت دەکرێتەوە.
- ئەم وردکردنەوەیە پشکنینی دۆکیومێنتە؛ هیچ کۆدێک لە #703 نەگۆڕدرا، هیچ assessment چالاک نەکرا، و هیچ merge/deployment یان گۆڕانکاریی DB ئەنجام نەدرا.

## ١٧. CIی پاشکۆی نوێکراوە — 2026-12-30
- کۆمیتی پاشکۆ `24d76b6681a86c522836d1a037bfcb4c31c2da07` پشکنرا؛ چوار workflowی گەڕێنراوە هەموویان completed/success بوون: Avasin Laki pathway integration، lesson navigation، curated Pages staging، و Laki test-only runtime preview (4/4).
- ئەم پشکنینە بەڵگەی successی چوار workflow ـە، نەک deploymentی Pages یان گۆڕینی Pages Source. هیچ live route لەم پشکنینەدا تاقی نەکرایەوە.
- هیچ گۆڕانکارییەکی production، assessment activation، merge یان deployment ئەنجام نەدرا.


## ١٨. پشکنینی ڕێڕەوی کۆرسەکان و پشتڕاستکردنەوەی merge — 2026-12-30
- PR #653، Course 1: تەنها فایلێکی crosswalk گۆڕاوە؛ ٩ وانەی ژمارەدار لە مۆدیولی پشتیوانی و بابەتە پێشنیارکراوەکان جیا دەکاتەوە و سیلابسی مێژوویی بەبێ بەڵگە پەسەند ناکات. headی `9346cac1d96a9d2efcc0504f33ec46d9304ffa8a` چوار workflowی CIی completed/success هەیە.
- PR #654، Course 2: تەنها فایلێکی crosswalk گۆڕاوە؛ ٤٠ ڕەشنووس لە چوار قۆناغدا ڕێکخراون و پەیوەندییان بە ٢٤ بابەتی پێشنیارکراوەوە دیاری کراوە، بە ڕوونی وەک سیلابسی ناپەسەندکراو. headی `a173e92fabacd85a2f48e5abb1cce53b8c79eecb` چوار workflowی CIی completed/success هەیە.
- هەردوو PR #653 و #654 open، non-draft، mergeable=true و merged=false ـن؛ ئەم پشکنینە بە تەنیا پەسەندی سیلابس یان بڕیاری merge نییە.
- PR #161ی پاشکۆی کەڵهوڕ: GitHub دۆخی closed/merged و merge commitی `aa1cb62d61e284bc7f440f4c9db9ad4000da0804` لە 2026-12-26 14:23 UTC پشتڕاست کردەوە. پێنج workflowی merge commit completed/success بوون: Check Kelhuri student release، Avasin Laki pathway integration، lesson navigation، public lesson SEO، و Kelhuri research package validation (5/5).
- لە پشکنینی PR #151، دۆخ open/Draft و mergeable=false بوو. تەنها corpus access auditی پێشوو بەردەوامە؛ هەبوونی ٧ فایل بەڵگەی acoustic alignment یان timestamp نییە و تەواوی PR پشکنراو نەبوو.
- هیچ mergeی نوێ، deployment، production DB، migration، student data، secret یان Pages setting لەم پشکنینەدا دەستکاری نەکرا.


## ١٩. پشتڕاستکردنەوەی CI بۆ کۆمیتی پاشکۆی #773 — 2026-12-30
- کۆمیتی تەواو: `e7fd1b21f7400416268244e6fa720c0dacc399cc`؛ چوار workflowی `completed/success` پشتڕاست کرانەوە: `Stage curated GitHub Pages without Laki assessment keys` (run 99)، `Validate Avasin Laki pathway integration` (run 4559)، `Validate lesson navigation` (run 9067)، و `Validate Laki test-only runtime preview` (run 527).
- PR #705 لە کاتی پشکنین open، Draft، `mergeable=true` و `merged=false` بوو. ئەنجامی CI تەنها بۆ ئەم head ـەیە.
- ئەم CI success ـە deploymentی Pages، گۆڕینی Pages Source، یان live route پشتڕاست ناکاتەوە. هیچ merge، production DB، migration، student data، secret یان activationی scored assessment ئەنجام نەدرا.


## ٢٠. پشتڕاستکردنەوەی CI بۆ کۆمیتی بەردەوامی — 2026-12-30
- کۆمیتی `81088075e7b79ea72524eca04592dfeb9988f4d1` چوار workflowی `completed/success` هەبوو: curated Pages staging (run 100)، Laki test-only runtime preview (run 528)، lesson navigation (run 9068)، و Laki pathway integration (run 4560).
- ئەم ئەنجامە بۆ هەمان head پشتڕاستە؛ هیچ deploymentی Pages یان گۆڕینی Pages Source لێوە ناسەلمێنرێت.
- PR #705 هێشتا open/Draft و merged=false ـە. هیچ production DB، migration، student data، secret یان scored assessment activation نەکرا.


## ٢١. CIی سەرکەوتوو بۆ کۆمیتی نوێی بەردەوامی — 2026-12-30
- کۆمیتی `b946431e8e44d874f64e21b77186cbae8b39d624` چوار workflowی `completed/success` هەبوو: lesson navigation (run 9069)، Laki pathway integration (run 4561)، curated Pages staging (run 101)، و Laki test-only runtime preview (run 529).
- ئەم ئەنجامە تەنها بۆ headی دیاریکراوە؛ deploymentی Pages، گۆڕینی Pages Source یان live route لێوە پشتڕاست ناکرێنەوە.
- PR #705 لە پشکنینی پێشوو open/Draft و merged=false بوو؛ دۆخی نوێی PR لە دوای ئەم CI ـەدا دەبێت جیاواز پشتڕاست بکرێتەوە.
- هیچ production DB، migration، student data، secret یان scored assessment activation نەکرا.


## ٢٢. تەواوبوونی CI بۆ کۆمیتی نوێی بەردەوامی — 2026-12-30
- بۆ کۆمیتی `7183c16888415d5c3056bfaaf429f0fe963ba045` هەموو ٤ workflow تەواو بوون و `success` ـن: Laki test-only runtime preview (run 530)، curated GitHub Pages staging (run 102)، lesson navigation (run 9070)، و Avasin Laki pathway integration (run 4562).
- ئەمە بەڵگەی CIی سەرکەوتووە بۆ ئەم SHA ـە؛ بەڵگەی deploymentی Pages، گۆڕینی Pages Source یان live route نییە.
- PR #705 بە پێی دۆخی پێشوو Open/Draft و merged=false بوو؛ ئەم پشکنینە هیچ merge/deploy ـێکی ئەنجام نەدا.
- هیچ production DB، migration، student data، secret یان scored assessment activation نەکرا.


## ٢٣. تەواوبوونی CI بۆ کۆمیتی بەردەوامی — 2026-12-30
- بۆ کۆمیتی `a999dd09aec92a2c004b6240fce1d20cc7b4d5b2` هەموو ٤ workflow تەواو بوون و `success` ـن: Laki test-only runtime preview (run 531)، lesson navigation (run 9071)، Avasin Laki pathway integration (run 4563)، و curated GitHub Pages staging (run 103).
- لە پشکنینی PR #705 دوای نوێکردنەوەکان، دۆخ `open`، `draft=true`، `merged=false`، و `mergeable=true` بوو. ئەمە هیچ ڕەزامەندییەک بۆ merge نییە؛ PR بە Draft دەمێنێتەوە.
- CI success بەڵگەی deploymentی Pages، گۆڕینی Pages Source یان live route نییە. هیچ production DB، migration، student data، secret یان scored assessment activation نەکرا.


## ٢٤. تەواوبوونی CI بۆ کۆمیتی بەردەوامی — 2026-12-30
- بۆ کۆمیتی `088f09657d206fc375e43b53c04b7bf23bcd04ec` هەموو ٤ workflow تەواو بوون و `success` ـن: lesson navigation (run 9072)، curated GitHub Pages staging (run 104)، Avasin Laki pathway integration (run 4564)، و Laki test-only runtime preview (run 532).
- ئەنجامەکان CIی سەرکەوتوو بۆ ئەم SHA پشتڕاست دەکەنەوە؛ deploymentی Pages، گۆڕینی Pages Source یان live route پشتڕاست ناکەنەوە.
- PR #705 لە پشکنینی پێشوو Open/Draft و merged=false و mergeable=true بوو؛ هێشتا merge نەکراوە.
- هیچ production DB، migration، student data، secret یان scored assessment activation نەکرا.


## ٢٥. تەواوبوونی CI بۆ کۆمیتی بەردەوامی — 2026-12-30
- بۆ کۆمیتی `8e6e38932ef47acb4c5f4b5129e4cc3a19029229` هەموو ٤ workflow تەواو بوون و `success` ـن: Laki test-only runtime preview (run 534)، Avasin Laki pathway integration (run 4566)، curated GitHub Pages staging (run 106)، و lesson navigation (run 9074).
- لە پشکنینی وردی run 534، هەموو ١٩ stepی job سەرکەوتوو بوون؛ دۆخی کۆتایی workflow دواتر completed/success پشتڕاست کرا.
- ئەنجامەکان CIی سەرکەوتوو بۆ ئەم SHA پشتڕاست دەکەنەوە؛ deploymentی Pages، گۆڕینی Pages Source یان live route پشتڕاست ناکەنەوە.
- هیچ merge، production DB، migration، student data، secret یان scored assessment activation نەکرا.


## ٢٦. تەواوبوونی CI بۆ کۆمیتی بەردەوامی — 2026-12-30
- بۆ کۆمیتی `294092d982bb6887883f08ca770a9544d1e71b53` هەموو ٤ workflow تەواو بوون و `success` ـن: Avasin Laki pathway integration (run 4568)، Laki test-only runtime preview (run 536)، lesson navigation (run 9076)، و curated GitHub Pages staging without Laki assessment keys (run 108).
- ئەم ئەنجامانە CIی سەرکەوتوو بۆ ئەم SHA پشتڕاست دەکەنەوە؛ deploymentی Pages، گۆڕینی Pages Source یان live route پشتڕاست ناکەنەوە.
- PR #705 لە پشکنینی ئێستادا open/Draft و merged=false و mergeable=true بوو؛ بە Draft دەمێنێتەوە و merge نەکرا.
- هیچ production DB، migration، student data، secret یان scored assessment activation نەکرا.


## ٢٧. تەواوبوونی CI بۆ کۆمیتی بەردەوامی — 2026-12-30
- بۆ کۆمیتی `695c3696855034ad178c5bdf44646661bb03b5a0` هەموو ٤ workflow تەواو بوون و `success` ـن: Laki test-only runtime preview (run 538)، lesson navigation (run 9078)، Avasin Laki pathway integration (run 4570)، و curated GitHub Pages staging without Laki assessment keys (run 110).
- لە پشکنینی job ـەکاندا هەموو step ـەکانی navigation و staging سەرکەوتوون؛ preview ـیش دواتر completed/success بوو.
- ئەم CI ـە deploymentی Pages، گۆڕینی Pages Source یان live route پشتڕاست ناکاتەوە. PR #705 بە Draft دەمێنێتەوە؛ هیچ merge/deploy، production DB، migration، student data، secret یان scored assessment activation نەکرا.


## ٢٨. پشکنینی liveی کۆرسەکانی کەڵهوڕی و دیاریکردنی هۆکاری شکستی smoke check — 2026-12-30
- شاخەی `main` لە کاتی پشکنیندا لە کۆمیتی `25a4507de2a76855b5e7d618d8b3a1434a5800dd` بوو. workflowی `Live dashboard smoke check` (run 380، commitی main) completed/failure بوو؛ هۆکارەکە HTTP 404 نەبوو.
- log ـی run 380 ڕاستەوخۆ HTTP 200 بۆ dashboard، learning، catalog، کۆرسی ڕێنووسی کەڵهوڕی، هەموو ١٢ پەڕەی وانەی ڕێنووس، indexی ڕێزمان، هەموو ٢٠ پەڕەی وانەی ڕێزمان و فایلە پێویستەکانی CSS/JS تۆمار کرد. ئەمە بەڵگەی وەڵامی 200ی ئەو ڕێڕەوانە لە کاتی run ـە؛ نابێت بە تەنیا وەک پشکنینی ئەم ساتەی ئێستا وەربگیرێت.
- شکستی ناوخۆیی smoke check تەنها لە دوو assessmentی لەکی دەرکەوت: `Course1_Lesson03_Harsin_Consonant_System...` لە JSON ـدا ٣ پرسیاری هەبوو و `Course1_Lesson05_Harsin_Short_I_Deletion...` شەش پرسیاری هەبوو؛ بەڵام assertionی workflow بە هەڵە/بە شێوەیەکی توند `len(questions)==5` داوا دەکات. schemaVersion=1 و correctOption ـەکان لە هەردوو فایلەکەدا هەبوون؛ کێشەکە ژمارەی پرسیارەکانە.
- ئەم شکستیە بەڵگەی کێشەی کۆرسەکانی کەڵهوڕی نییە؛ هیچ assertion ـێکی کەڵهوڕی لە log ـەکەدا شکستی نەهێنا. assessment ـەکانی لەکی دەستکاری نەکران و ژمارەی پرسیار بە خەیاڵ زیاد/کەم نەکرا.
- PR #705 هێشتا open، Draft، merged=false و mergeable=true بوو؛ head `eb990efd5f03482d0a6e51144303a8f4336a56f8` و چوار CIی ئەو head ـە completed/success بوون. هیچ merge، deployment، Pages setting، production DB، migration، student data یان secret دەستکاری نەکرا.


## ٢٩. پشکنینی پاراستنی answer key لە candidateی Pages (#704) — 2026-12-30
- PR #704 لە headی `b4103c4be96065dda44a9e1226c3b3f0a6f32852` چوار workflowی CIی completed/success هەبوو: curated Pages staging (run 127)، Laki test-only runtime preview (run 555)، lesson navigation (run 9095)، و Laki pathway integration (run 4587). PR هێشتا open/Draft و merged=false ـە.
- run 127 candidateی stagingی 707,663 bytes دروست کرد؛ log دەڵێت ٤٩ assessmentی JSON لە candidate لابراون، تەنها reader.html لە بەشی Laki ماوەتەوە، و ٢٠ وانەی کەڵهوڕی لەگەڵ index ـەکە پارێزراون. deployment نەکرا؛ prepare/deploy skipped بوون.
- بەڵام بانگەشەی log کە `Original public Markdown files with answer-key markers: 0` لەگەڵ ناوەڕۆکی فایلە سەرچاوەکان ناگونجێت. پشکنینی سەربەخۆی فایلەکانی Course1 Lesson 01، Course1 Lesson 03 و Course2 Lesson 01 لە هەمان شاخەی PR #704دا بە ڕوونی `وەڵامی ڕاست`، `کلیلی وەڵام` و کلیلی وەڵامی ناوەڕۆکی وانەکان دۆزییەوە.
- بۆیە ئەنجامی صفر لە source-answer-key-exposure-count نابێت وەک بەڵگەی پاکبوونی سەرچاوە یان ئامادەبوونی deployment وەربگیرێت. هەروەها لە candidate ـی دروستکراودا دەبێت هەمان نموونەکان دووبارە پشکنین بکرێنەوە بۆ دڵنیایی لەوەی کلیلی وەڵام لە دەقی فێرخوازدا نەماوەتەوە؛ CI success بە تەنیا ئەو دڵنیاییە نادات.
- بڕیاری پاراستن: PR #704 Draft دەمێنێتەوە؛ هیچ merge، deployment یان چالاککردنی assessment ڕێگەپێدراو نییە تا detector ـەکە لەسەر نموونەیەکی ناسراوی answer-key و فایلەکانی candidate بە تاقیکردنەوەی دڵنیایی پشتڕاست بکرێتەوە. هیچ فایلێک لە assessment یان source drafts لەم پشکنینەدا دەستکاری نەکرا.


## ٣٠. پشتڕاستکردنەوەی هەڵەی detector و قەدەغەکردنی candidateی Pages — 2026-12-30
- PR #704 لە headی `eccb645c896698020b16584f3dece0172b2784f8` چوار workflowی CI هەبوو؛ سێیان completed/success بوون (Laki pathway run 4592، lesson navigation run 9100، runtime preview run 560)، بەڵام curated Pages staging run 132 بەهۆی پاراستنی answer key شکستی هێنا.
- logی run 132 بە ڕوونی دەڵێت ٦٦ فایل لە ٦٦ source Markdown ـەکەدا نیشانەی answer keyیان هەیە؛ هەموو ٦٦ وەشانی خوێندکار بە detectorی ئێستا پاک کرانەوە، بەڵام کلیلی وەڵام لە فایلە سەرچاوە گشتییەکاندا هێشتا هەیە. ئەمە جیاوازییەکی گرنگە: sanitizationی output سەرکەوتووە، بەڵام سەرچاوەی گشتی پاک/نهێنی نییە.
- run 132 candidateی 1,048,103 bytes هەڵگرت و artifactی inspectableی دروست کرد، بەڵام gateی release بە هۆی source exposure شکستی هێنا؛ prepare و deploy skipped بوون. candidate ـەکە assessment JSON ـە ٤٩ دانەیەکە لە output لادەبات و ٢٠ وانەی کەڵهوڕی هەڵدەگرێت، بەڵام ئەمە کلیلی وەڵام لە GitHub source/history لانا‌بات.
- run 130 لە PR #705 completed/success بوو و candidateی 707,663 bytesی stagingی non-deployed دروست کرد؛ ئەمە لەسەر headی PR #705 ـە و جێگرەوەی run 132 نییە، چونکە run 132ی PR #704 بەڵگەی نوێتری source exposure دەرخست.
- بڕیار: PR #704 و #705 هەردووکیان open/Draft و merged=false دەمێننەوە؛ هیچ merge، deployment یان چالاککردنی assessment ڕێگەپێدراو نییە تا ٦٦ source draft ـەکە لە گشتیبوون دەربهێنرێن/کلیلی وەڵامەکان لە source و history بە شێوەیەکی دروست چارەسەر بکرێن و detector بە test caseی ناسراو تاقی بکرێتەوە. هەموو ئەوەی ئەم پشکنینە پشتڕاست دەکاتەوە ئەوەیە output sanitization کار دەکات؛ پاراستنی source answer key کار ناکات.
- هیچ source draft، assessment، production DB، migration، student data، secret، Pages setting، merge یان deployment لەم پشکنینەدا دەستکاری نەکرا.


## ٣١. پشکنینی candidateی PR #705 و بەردەوامبوونی مەترسیی answer key — 2026-12-30
- لە headی PR #705، کۆمیتی `19e3b4cb1ba27e67f3410b34b120cc8626c8d720`، هەموو ٤ workflow completed/success بوون: Laki pathway integration (run 4593)، lesson navigation (run 9101)، curated Pages staging (run 133)، و Laki runtime preview (run 561). PR #705 هێشتا open/Draft و merged=false ـە.
- run 133 تەنها candidateی stagingی 707,663 bytes دروست کرد؛ deployment نەکرا. artifactی inspectable بە ناوی `curated-pages-candidate-without-laki-assessments-52689668581` هەڵگیرا. log ـەکە تەنها ٢٠ وانە و indexی کەڵهوڕ لە candidate پشتڕاست دەکاتەوە؛ هیچ پشکنینێکی نوێی source answer-key یان پاککردنەوەی ناوەڕۆکی reader تۆمار ناکات.
- پشکنینی کۆدی `laki/reader.html` لە هەمان headدا دەرخستی کە reader هێشتا فایلەکانی `laki/learner-drafts/` ڕاستەوخۆ لە `raw.githubusercontent.com/avasinim/zanztkurd/main/...` دەخوێنێتەوە. `DOMPurify.sanitize` تەنها HTML پاک دەکاتەوە؛ هیچ logic ـێک بۆ لابردنی دەقی answer key لە Markdown نییە. بەهۆی ئەوەی run 132 لە PR #704دا ٦٦ source Markdown ـی هەڵگری نیشانەی answer key دۆزیبووەوە، سەرکەوتنی stagingی PR #705 بەڵگەی چارەسەرکردنی ئەو مەترسییە نییە.
- candidate ـی run 133 non-deployed ـە و خۆی لە workflowدا هیچ deployment stepێکی نییە. سەرکەوتنی CI نابێت بە پاراستنی answer key یان بڵاوکردنەوەی live لێک بدرێتەوە.
- بڕیار: PR #704 و #705 بە Draft دەمێننەوە؛ تا source drafts و ڕێڕەوی reader بە شێوەیەکی دڵنیایانە لە answer key پاک نەکرێنەوە، merge/deploy و چالاککردنی assessment ڕێگەپێدراو نییە. هیچ فایل، source draft، assessment، Pages setting، production DB، migration، student data یان secret لەم پشکنینەدا دەستکاری نەکرا.


## ٣٢. پشکنینی ناوەڕۆکی artifactی واقعی PR #705 — 2026-12-30
- artifactی run 135 بە IDی `18214403784` و ناوی `curated-pages-candidate-without-laki-assessments-52689850027` داگیرا و ZIP ـەکە بە شێوەی سەربەخۆ پشکنرا. قەبارە 707,663 bytes، ژمارەی فایل 230، و SHA-256ی artifact لە metadataدا `78a2cdde7c62cb98d69be30e1ce5b4e8d2550914a09b92b01993876f5ee80fa1` بوو.
- لە candidate ـەکەدا 0 assessment JSON لە `laki/assessments/` هەبوو؛ فایلەکانی Laki تەنها reader ـەکە بوون؛ ٢٠ پەڕەی وانەی کەڵهوڕ و index ـەکە پارێزراون. لە خودی reader HTMLدا دەقی ئاشکرای `وەڵامی ڕاست` و `کلیلی وەڵام` نەدۆزرایەوە.
- بەڵام reader لە candidateدا هێشتا دوو ئاماژەی `learner-drafts` و URLی `raw.githubusercontent.com/avasinim/zanztkurd/main/laki/learner-drafts/` هەیە؛ واتە لە کاتی کارکردنی وێبگە، دەقی Markdownی سەرچاوە لە main ـی گشتی دەهێنێت. `DOMPurify.sanitize` HTML پاک دەکاتەوە و answer key لە Markdown لانا‌بات. کەواتە candidateی ZIP بە خۆی کلیلی وەڵام ناگرێت، بەڵام ڕێڕەوی reader هێشتا دەتوانێت دەقی سەرچاوەی هەڵگری کلیلی وەڵام پیشان بدات.
- ئەم پشکنینە مەترسییەکە وردتر دیاری دەکات: لابردنی assessment JSON و پاکیی فایلەکانی ZIP بە تەنیا بەس نییە؛ دەبێت reader بە وەشانی فێرخوازێکی پاک و پێداچوونەوەکراو ببەسترێتەوە، یان سەرچاوەی کلیلی وەڵام لە گشتیبوون دەربهێنرێت. هیچ source draft، assessment، reader، Pages setting، production DB، migration، student data یان secret لەم پشکنینەدا دەستکاری نەکرا.


## ٣٣. چاکسازیی ڕێڕەوی staging و deployment gate لە PR #704 — 2026-12-30
- لە شاخەی `feat/pages-curated-deploy-workflow-2026-12-29`، کۆمیتی `6a8512998721a95f106cfe81078aa7f9a27bced9` workflowی staging گۆڕدرا: candidateی پاککراوەی ٦٦ فایل دروست دەبێت و artifact ـەکە دەتوانرێت بۆ پشکنین upload بکرێت، تەنانەت کاتێک سەرچاوە گشتییەکان هێشتا نیشانەی answer keyیان تێدایە.
- ژمارەی فایلە سەرچاوە هەڵگری نیشانەکان و دۆخی gate لە `PAGES-CANDIDATE-SECURITY-AUDIT.txt` تۆمار دەکرێن. هەنگاوی blockکردن لە jobی staging لابرا و بۆ jobی `prepare` گوازرایەوە؛ پێش `configure-pages`، deployment تەنها کاتێک ڕێگەپێدراوە کە count=0 و gate=passed بێت. ئەمە stagingی پشکنین جیا دەکاتەوە لە مۆڵەتی deployment.
- readerی candidate لە PR #704 پێشتر بۆ فایلە ناوخۆییە sanitized ـەکان گۆڕاوە: `fetch("learner-drafts/"+encodeURIComponent(file),...)`; سەرچاوەی raw.githubusercontent.comی learner drafts لە reader لابراوە. خۆی ٦٦ سەرچاوەی گشتی و مێژووی Git هێشتا گشتییە؛ ئەم چاکسازییە بە مانای نهێنیبوونی answer key نییە.
- لە کاتی تۆمارکردن، headی PR #704 `6a8512998721a95f106cfe81078aa7f9a27bced9` بوو و CI بۆ ئەم head ـە هێشتا نەگەڕابووەوە. PR #704 Draft و merged=false ـە. تا CI سەرکەوتوو نەبێت و Pages Source پشتڕاست نەکرێتەوە، هیچ merge/deploy ناکرێت. هیچ source Markdown، assessment JSON، Pages setting، production DB، migration، student data یان secret دەستکاری نەکرا.


## ٣٤. stagingی پاککراوی PR #704 و پشکنینی artifact — 2026-12-30
- لە headی PR #704، کۆمیتی `721c15eaf96262ab9b70afa67a49f922f0fdac88` هەموو ٤ workflowی CI سەرکەوتوون: Laki pathway integration (run 4602)، lesson navigation (run 9110)، Laki test-only runtime preview (run 570)، و curated Pages staging (run 142). PR #704 هێشتا open/Draft و merged=false ـە.
- artifactی run 142 بە IDی `18214868345` داگیرا و پشکنرا: 294 entries، 1,046,773 bytes، SHA-256 `98c0c868104f7f3351410e5fd1e839c18d9376a3af98cc7ee4ecc67fab0e6ff4`. تێیدا 66 کۆپیی Markdownی sanitized، 0 assessment JSON، و 20 وانەی کەڵهوڕ هەیە.
- پشکنینی سەربەخۆی هەموو 66 فایل هیچ نیشانەی `وەڵامی ڕاست`، `کلیلی وەڵام`، `correctOption`، `correct answer` یان `answer key` نەدۆزییەوە. reader بە فایلە ناوخۆییە sanitized ـەکان دەخوێنێتەوە و هیچ URLی raw.githubusercontent.comی learner drafts لە کۆدی readerدا نەماوە.
- audit file بە ڕوونی تۆمار دەکات: `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked`. بۆیە artifact بۆ staging و پشکنین ئامادەیە، بەڵام deployment لە jobی prepareدا پێش configure-pages ڕادەگیرێت تا سەرچاوە گشتییەکان لە نیشانەی کلیلی وەڵام پاک بن. ئەمە هیچ شتێک لە Git history یان source draftsی گشتی نا‌شێوێنێت.
- deployment نەکرا؛ Pages settings، source Markdown، assessment JSON، production DB، migrations، student data یان secrets نەگۆڕدرا. هێشتا پێویستە سەرچاوەی گشتیی answer key چارەسەر بکرێت و Pages Source بە دەستی خاوەن repo پشتڕاست بکرێتەوە.


## ٣٥. جیاکردنەوەی پاکیی candidate لە پاککردنەوەی مێژووی Git — 2026-12-30
- پشکنینی دووبارەی ZIPی run 142 لە runtimeدا ئەنجام درا: SHA-256 `98c0c868104f7f3351410e5fd1e839c18d9376a3af98cc7ee4ecc67fab0e6ff4`، 294 entries، 66 learner Markdown، 0 marker لە فایلە sanitized ـەکان. auditی ناو ZIP دەڵێت `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked`؛ 49 assessment JSON لە سەرچاوەدا هەیە و 0 لە candidateدا.
- کۆدی reader لە PR #704 لە هێڵی 120 دەقی `learner-drafts/`ی ناوخۆیی دەهێنێت؛ هیچ raw.githubusercontent.comی learner drafts نییە. کۆدی workflow لە هێڵەکانی 137–142 ژمارەی نیشانەکان لە 66 سەرچاوەدا دەژمێرێت و jobی prepare پێش configure-pages لە هێڵەکانی 250–260 gate دەخوێنێتەوە.
- پاککردنەوەی فایلەکانی HEAD بە تەنیا مێژووی Git، commit SHA کۆن، fork، clone یان cache لانا‌بات. ڕێنمایی فەرمی GitHub دەڵێت history rewrite پێویستی بە git-filter-repo، force-push، هاوئاهەنگیی clone/fork و هەڵسەنگاندنی PR ـە زیانلێکەوتووەکان هەیە؛ کۆمیتە کۆنەکان هێشتا لە شوێنەکانی دیکەدا دەکرێت دەستپێگەیشتن پێیان بکرێت. بۆیە هیچ history rewrite، force-push یان پاککردنەوەی ٦٦ source لەم قۆناغەدا نەکرا؛ ئەمە پێویستی بە پلانی جیاواز و ڕەزامەندیی ڕوونی خاوەن repo هەیە.
- چارەسەری دڵنیاتر بۆ چالاککردنی assessment ئەوەیە وەڵامەکانی نوێ دووبارە دابنرێن و scoring لە server-side بێت؛ تا ئەو کاتە assessment ـە نمرەدارەکان ناچالاک دەمێننەوە. candidateی پاککراوە تەنها بۆ پشکنینی پەڕەکانی فێرخوازە، نەک بەڵگەی نهێنیبوونی مێژووی answer key.


## ٣٦. هەڵسەنگاندنی نوێی نهێنیی assessment ـە پێشتر بڵاوکراوەکان — 2026-12-30
- دیزاینی server-side scoring پێشتر لە `laki/security/Laki_Assessment_Server_Scoring_Design_2026-12-28.md` هەبوو؛ ئەم پشکنینە خاڵێکی گرنگی زیاد کرد: ٤٩ assessmentی گشتی ٢٤٥ `correctOption` و ٢٤٥ grading explanationیان بڵاو کردووەتەوە. گواستنەوەی هەمان کلیلی وەڵام بۆ private table نهێنیبوونی پرسیارە کۆنەکان ناگەڕێنێتەوە.
- دیزاینەکە نوێ کرایەوە: ٤٩ وەشانی ئێستا بۆ scored use خانەنشین دەکرێن؛ بۆ scored release دەبێت وەشانی نوێی پرسیار و هەڵبژاردەکان دروست بکرێت و کلیلی نوێ تەنها لە server-only store هەڵبگیرێت. پشکنینی versioning، ڕەتکردنەوەی وەشانی کۆن، و دڵنیایی لە نەبوونی key لە response/build artifact زیاد کرا.
- Git-history cleanup تەنها کەمکردنەوەی مەترسیی دەرکەوتنە، نە ڕێگای گەڕاندنەوەی نهێنیی کلیلی کۆن. ڕێنمایی GitHub ئاگاداری دەداتەوە لە گۆڕینی commit SHA، کاریگەری لە PR/clone/fork و cached commit views؛ بۆیە هیچ history rewrite، force-push یان دەستکاریی کۆدی assessment نەکرا. <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>
- ئەم زیادکراوە تەنها دیزاین و پاشکۆیە: هیچ SQL، migration، Edge Function، Supabase project، assessment file یان production setting نەگۆڕدرا. scored quizzes هێشتا ناچالاکن.


## ٣٧. جیاکردنەوەی Laki لە quiz runtime ـی کۆنی browser-side — 2026-12-30
- پشکنینی `main:lesson.html` دەرخستی `renderQuiz()` کلیلی `correct/answer` لە browser دەخوێنێتەوە و score لە لای client هەژمار دەکات؛ `markQuizPassed()`یش بە Supabase browser client ئەنجامی `user_id`, `passed`, `score`, `total_questions`, `passed_at` ڕاستەوخۆ upsert دەکات بۆ `lesson_quiz_results`.
- SQL ـی recovery ـی production مێژووی policy ـی INSERT/UPDATE/DELETE بۆ ئەندامانی authenticated پیشان دەدات؛ ئەم فایلانە recovery evidence ـن، نە migrationی ئامادەی جێبەجێکردن.
- ئەم ڕێگایە runtime ـی Laki نییە: `laki/reader.html` تەنها learner Markdown بار دەکات و ئاگاداریی ناچالاکی scored quiz پیشان دەدات؛ `laki/runtime-integration-candidate.json` ـیش `assessmentRuntime=not_integrated_client_side_reader_only` دیاری دەکات. نابێت assessment JSON یان کلیلی Laki بخرێتە `lesson.html` ـی گشتی یان نمرەی browser وەک ئەنجامی فەرمی وەربگیرێت.
- پێش هەر چالاککردنێک، یاخود generic browser-scoring/write path دەبێت بگۆڕدرێت بۆ داواکاریی serverی پشتڕاستکراو، یاخود Laki بە تەواوی لێی داببڕدرێت. Edge Function دەبێت JWT پشتڕاست بکات، user ID لە token وەربگرێت، enrollment بپشکنێت، بە کلیلی نوێی private نمرە بدات و ئەنجام تەنها لە ڕێگای server بنووسێت. وردەکاری لە دیزاینی server-side scoring زیاد کرا.
- Supabase docs جیاوازیی user JWT و publishable key و مەترسیی RLS-bypass لە server client ڕوون دەکاتەوە: https://supabase.com/docs/guides/functions/auth ؛ https://supabase.com/docs/guides/functions/auth-headers. شێوازی JWT ـی پرۆژە و policy ـی زیندوو پێویستیان بە پشتڕاستکردنەوەی test environment هەیە.
- تەنها کۆد و recovery evidence پشکنرا؛ هیچ runtime، SQL، migration، Edge Function، Supabase project یان داتای قوتابی نەگۆڕدرا.


## ٣٨. پشکنینی ئامادەیی Edge Function و گونجانی JWT — 2026-12-30
- لە source ـی repository تەنها `translate-page` و `translate-text` وەک Edge Function دۆزرانەوە؛ هەردووکیان Origin/method/body پشکنین، بەڵام user JWT، enrollment یان مۆڵەتی قوتابی پشتڕاست ناکەنەوە. CORS و Origin authorization نین.
- هیچ فەنکشنی scoring ـی Laki و هیچ `supabase/config.toml` ـێک لە repository نییە. candidate ـی Laki هێشتا proposal-only ـە و assessmentRuntime ـی client-side-reader-only دیاری کراوە.
- بە پێی ڕێنمایی نوێی Supabase، `withSupabase({auth:'user'})` بۆ JWT ـی asymmetric ـە؛ ئەگەر پرۆژە هێشتا legacy HS256 بەکاربهێنێت، ئەم wrapper ـە JWT ـەکان ڕەت دەکاتەوە. پێش هەڵبژاردنی implementation دەبێت signing mode لە test project پشتڕاست بکرێتەوە؛ هیچ 401 ـێک نابێت بە disableکردنی بێ‌جێی JWT check چارەسەر بکرێت.
- `ctx.supabase` بۆ query ـی RLS-scoped و `ctx.supabaseAdmin` تەنها بۆ کاری serverی پێویستە؛ admin client RLS bypass دەکات و پێویستی بە scopeکردنی user ID ـی verified هەیە.
- ڕێنماییەکان: https://supabase.com/docs/guides/functions/auth ؛ https://supabase.com/docs/guides/functions/auth-headers ؛ https://supabase.com/docs/guides/functions/auth-legacy-jwt ؛ https://supabase.com/docs/guides/database/postgres/row-level-security.
- پێوەرەکانی داهاتوو: verified identity، enrollment check، fresh private keys، no client-submitted score/user ID، server-only persistence، rate limiting، و test ـی unauthorized/unenrolled/cross-user/replay/retired-version/key-leak.
- تەنها پشکنینی source و نوێکردنەوەی بەڵگەنامەکان؛ هیچ Edge Function، config، migration، SQL، Supabase project یان داتای قوتابی نەگۆڕدرا.


## ٣٩. پشکنینی CI و سنووری deployment — 2026-12-30
- PR #704 لە headی `721c15eaf96262ab9b70afa67a49f922f0fdac88` هێشتا Draft و open ـە؛ ٤ CI run سەرکەوتوون. run 142ی staging artifactی curated دروست کرد، بەڵام auditی ئەو run ـە `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked` تۆمار کرد؛ بۆیە ئەو سەرکەوتنە تەنها سەرکەوتنی staging ـە، نە deployment و نە پاکبوونەوەی سەرچاوە گشتییەکان.
- PR #705 لە headی `799d73a89831ef9b0e4fdfef807030ec85e50419` هێشتا Draft و open ـە؛ ٤ CI run سەرکەوتوون. stage run 155 لە log ـدا `status=staged_not_deployed`، `candidate_assessment_json_count=0`، و `kelhuri_lesson_count=20` پیشان دەدات؛ ئەم run ـە پێشنیاری deployment نییە و نابێت بە run 142ی PR #704 تێکەڵ بکرێت.
- PR #707 لە headی `cb0da77e083d788abb3b8a1374a64af1153a60af` هێشتا Draft و open ـە؛ ٣ CI run ـی Laki preview، navigation و pathway integration سەرکەوتوون. workflowی live smoke تەنها لە push بۆ `main` کار دەکات؛ بۆیە ئەم سەرکەوتنانە بەڵگەی HTTP statusی ماڵپەڕی زیندوو نین. هەروەها ناساندنی smoke testی تازەی پەڕەی learner draft تەنها دوای deployment دەتوانرێت لە live host پشتڕاست بکرێتەوە.
- هیچ PRێک merge نەکرا؛ هیچ Pages setting، deployment، main source، Supabase، migration، production DB یان داتای قوتابی نەگۆڕدرا. هەنگاوی داهاتووی deployment پێویستی بە هەڵبژاردنی `GitHub Actions` لە Settings → Pages → Build and deployment → Source لەلایەن admin/maintainerی repository هەیە؛ پاشان gateی source answer-key دەبێت بە شێوەیەکی هۆشیارانە چارەسەر بکرێت. ڕێنمایی فەرمی GitHub: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site.
- هەڵسەنگاندنی ئەم بەشە تەنها لەسەر metadata و logی GitHub Actions ـە؛ هیچ deploymentێک بە CI success تەنها پشتڕاست ناکرێتەوە.


## ٤٠. سنووری بەڵگەی 404 بۆ لینکی assessment — 2026-12-30
- PR #707 (`cb0da77e083d788abb3b8a1374a64af1153a60af`) گۆڕانکاری لە `.github/workflows/live-dashboard-smoke.yml` پێشنیار دەکات: route ـەکانی `laki/assessments/*.json` دەبێت HTTP 404 بدەن، reader دەبێت learner copyی curated لە هەمان origin بخوێنێتەوە، و فایلە learner Markdown ـەکان نابێت نیشانەی answer keyیان تێدا بێت.
- بەڵام workflow ـەکە تەنها لە `push` بۆ `main` trigger دەبێت. بۆیە سێ CIی PR #707 (pathway integration، navigation، و test-only preview) تاقیکردنەوەی live HTTP 404 نین؛ تەنها workflow ـەکانیان سەرکەوتوون. پشکنینی 404 تەنها دوای merge/push و deploymentی Pages دەکرێت.
- پێش deployment، هیچ بانگەشەیەک مەکرێت کە URLی assessment لە ماڵپەڕی زیندوودا 404 ـە. دوای deployment، live smoke log دەبێت بۆ هەموو route ـە دیاریکراوەکانی assessment HTTP 404 پیشان بدات، reader و learner-copy route ـەکان HTTP 200 بدەن، و deployment SHA/URLی Pages لە بەڵگەکان تۆمار بکرێت.
- PR #707 هێشتا Draft/open/unmerged ـە. ئەم تۆمارە تەنها سنووری بەڵگە ڕوون دەکاتەوە؛ هیچ workflow trigger، Pages setting، deployment، main branch، فایلە assessment ـەکان، Supabase یان داتای قوتابی ناگۆڕێت.
- پشتگیریی ڕێنمایی GitHub: deploymentی Pages بە custom Actions workflow بە pushی default branch یان manual workflow trigger دەبەسترێت، و deployment step لە PR triggerدا جێبەجێ ناکرێت: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site.


## ٤١. پشکنینی ناوەڕۆکی reader و artifactی staging — 2026-12-30
- Artifactی run 158ی PR #705 بە IDی `18217315350` داگرترا و ناوەڕۆکەکەی بە شێوەی ZIP پشکنرا: 230 entry، 216 فایلە ناوەڕۆکییەکان، 0 assessment JSON، و audit ـەکە `status=staged_not_deployed` و `deployment=not_performed` تۆمار دەکات. 20 وانەی کەڵهوڕی هەیە و index ـەکە هەموو 20 وانە پەیوەست دەکات.
- بەڵام artifact تەنها `laki/reader.html` لە ژێر `laki/` هەیە و هیچ learner-draftsی local تێدا نییە. Reader هێشتا Markdown لە `raw.githubusercontent.com/avasinim/zanztkurd/main/laki/learner-drafts/` دەخوێنێتەوە؛ DOMPurify تەنها HTML/XSS پاک دەکات، نە نهێنیی answer key. لە artifact ـەکەدا ئەم ناوەڕۆکەی Markdownی local نییە کە reader بتوانێت لە هەمان origin بخوێنێتەوە.
- Workflowی PR #704 لە headی `1883bd84124094365a3a8e1cc09de3b7d46be719` بە ئاشکرا پشکنینی reader دەکات بەوەی raw GitHub URLی learner-drafts هەبێت و curlی raw source سەرکەوتوو بێت؛ هیچ sanitization ـێکی learner-draft لە candidate build ـەکەدا ناکات. ئەمە بەڵگەیەکی ناکافییە بۆ public-safe Laki reader، و دەبێت پێش هەر deploymentێک چارەسەر بکرێت.
- `scripts/build_laki_runtime_preview.py` rendererێکی HTMLی سنوردار و پاککراو هەیە بۆ 49 وانەی manifest، بەڵام خۆی candidate preview ـە و outputی JSON ـەکە بە ڕوونی دەڵێت بۆ database import یان deployment نییە. دەتوانرێت rendererەکە بە شێوەیەکی جیاواز بۆ public learner-only export بەکاربهێنرێت، بە مەرجی ئەوەی تەنها HTMLی پاککراو publish بکرێت و metadata/assessment/provenanceی ناوخۆیی نەچێتە client.
- مەرجی قبوڵکردنی چارەسەر: public candidate دەبێت learner-only HTMLی پاککراو بە هەمان origin بخوێنێتەوە؛ هیچ Markdownی خام، JSONی assessment، answer key، grading explanation، source map یان raw GitHub fetch بۆ learner source نابێت؛ tests دەبێت marker scanی HTML/JS/JSON، route 200ی learner HTML، و 404ی assessment URL تاقی بکەنەوە. تا ئەو کاتە Laki لە candidateی deploymentدا نابێت چالاک بکرێت.
- هیچ source draft، assessment JSON، reader، workflow، Pages setting، deployment، main branch، Supabase یان داتای قوتابی لەم پشکنینەدا نەگۆڕدرا. ئەم بەشە تەنها بەڵگە و gateی زیاتر تۆمار دەکات.


## ٤٢. جیاکردنەوەی candidateی نوێی PR #704 لە artifactی کۆنی PR #705 — 2026-12-30
- Artifactی run 157ی PR #704 (run ID 52692401631, artifact ID 18217305266, SHA-256 ca9af647d020fa673d8f328250a5e0104cdcab5f57c0c71ccd39cc749905834f) بە شێوەی ZIP پشکنرا: 294 فایل، 66 learner-draftی Markdownی ناوخۆی artifact، 0 assessment JSON، و 20 وانەی کەڵهوڕ.
- لە هەموو 66 learner-draftی candidateدا scanی نیشانە ناسراوەکانی answer-key هیچ hitێکی نەدۆزییەوە. laki/reader.html لە artifact ـەکەدا learner draft لە same-origin بە fetchی learner-drafts دەخوێنێتەوە و هیچ raw.githubusercontent.com fetchێکی تێدا نییە. بەمەوە candidateی نوێی PR #704 ئەو کێشەی readerی خامی پێشوو چارەسەر کردووە لە خودی artifactدا.
- Audit ـی artifact هێشتا بە دروستی source_answer_key_exposure_count=66 و public_draft_answer_key_gate=blocked تۆمار دەکات؛ واتە 66 source Markdown لە repositoryی گشتی answer-key markerیان هەیە. پاکیی learner copyی candidate، sourceی گشتی یان Git history پاک ناکاتەوە و old keys دەبێت compromised دابنرێن.
- Artifactی run 159ی PR #705 (artifact ID 18216254753) جیاوازە: 230 فایل، 0 learner-draftی local، و reader ـەکە هێشتا raw.githubusercontent.com fetch دەکات. ئەم artifactە candidateی کۆنی base ـە و نابێت بە candidateی نوێی PR #704 تێکەڵ بکرێت.
- بۆیە دۆخی دروست ئەمەیە: PR #704 candidateی sanitized و same-origin ـی پێشکەش کردووە، بەڵام gateی source/history exposure بەردەوام deploymentی خۆکار ڕادەگرێت؛ PR #705 تەنها بەڵگەنامەکان نوێ دەکاتەوە. هیچ artifactێک deployment نەکرا.
- پاککردنەوەی Git history گۆڕانکارییەکی گەورە و پڕکاریگەرییە: GitHub ئاگاداری دەداتەوە لە گۆڕانی commit SHA، کاریگەری لەسەر PR ـە کراوەکان، fork، clone و cached views. بۆیە هیچ force-push، history rewrite، deleteی source یان گۆڕینی branch لەم پشکنینەدا نەکرا؛ پێویستی بە پلان و ڕەزامەندیی جیاواز هەیە. ڕێنمایی فەرمی: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository.
- هیچ source draft، assessment، workflow، Pages setting، deployment، main branch، Supabase یان داتای قوتابی نەگۆڕدرا؛ ئەم بەشە تەنها بەڵگەی artifact و جیاوازیی دوو PR تۆمار دەکات.


## ٤٣. پشکنینی دووبارەی candidateی sanitized و ڕوونیی دەقی learner — 2026-12-30
- لە PR #704، کۆمیتی 2aae8e41005bc88595aaef2a8d94f52e22143937، هەموو ٤ CI سەرکەوتوون؛ stage run 163 (ID 52693210130) artifactی 294 فایل دروست کرد، بە SHA-256ی 15a595e31a24446a77618ebcf108ee9d87589e43ae4070c97324913fea830242.
- ZIPی run 163 دووبارە پشکنرا: 66 learner Markdown، 0 فایل assessment JSON، 0 فایل learnerی بەتاڵ، 0 markerی answer-key لە 66 فایلەکەدا. Reader هەم fetch و هەم source link بە same-origin learner-drafts دەبەستێت؛ هیچ raw.githubusercontent.com لە readerدا نییە.
- لینکەکانی index لە candidateدا پشکنران: Course 1، 20 لینک (9 وانەی ژمارەدار + 11 پاشکۆ) و Course 2، 45 لینک (40 وانەی ژمارەدار + 5 پاشکۆ)؛ هیچ لینکێک learner fileی نەبوو.
- دەقی پەڕەکانی کۆرس چاک کرا بۆ ئەوەی بە هەڵە وانەکان بە تاقیکردنەوە و کلیلی وەڵامی نیشاندراو ناسێنێت؛ ئێستا ڕوون دەکاتەوە تاقیکردنەوەی نمرەدار و کلیلی وەڵام ناچالاک و نیشان نادرێن.
- Workflow زیادکراوە کە لە CIدا same-origin fetch/source-link، نەبوونی raw GitHub URL، ژمارەی 66 فایل، بەتاڵ نەبوونیان و marker scan بپشکنێت. Logی run 163 ئەم gateانە بە success تێپەڕاند.
- هێشتا source_answer_key_exposure_count=66 و public_draft_answer_key_gate=blocked ـە؛ 66 source Markdown لە repositoryی گشتی markerیان هەیە. deployment=not_performed_staging_only و Pages settings unchanged. هیچ merge، deployment، history rewrite، production DB، Supabase یان داتای قوتابی نەگۆڕدرا.


## ٤٤. دۆخی نوێی CI و gateی بڵاوکردنەوە — 2026-12-30، 09:49
- PR #704 لە headی `2aae8e41005bc88595aaef2a8d94f52e22143937` هەموو ٤ workflowی پەیوەندیدار بە سەرکەوتوویی تەواو کرد: stage run 163، Laki test-only preview run 593، pathway integration run 4625 و lesson navigation run 9133.
- Logی stage run 163 پشتڕاست دەکاتەوە: 66 learner copyی ناوخۆیی دروست کرا؛ 66 فایل بەتاڵ نەبوون و scanی marker لەو copyیانەدا پاک بوو؛ 0 assessment JSON لە candidateدا بوو؛ 20 وانەی کەڵهوڕ لە candidateدا پارێزراون. بەڵام هەمان log بە ڕوونی دەڵێت `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked`. deployment تەنها staging بوو؛ prepare و deploy job ـەکان skipped بوون.
- PR #705 لە headی `1880fd485bcad1be520131cd5e09d550490f913e` هەموو ٤ workflowی خۆی سەرکەوتوو بوو؛ stage run 164 artifactی کۆنتر و جیاواز دروست کرد، بە `candidate_assessment_json_count=0`، `kelhuri_lesson_count=20` و `deployment=not_performed`. ئەم runە candidateی sanitizedی PR #704 نییە؛ artifactەکان نابێت تێکەڵ بکرێن.
- PR #707 لە headی `cb0da77e083d788abb3b8a1374a64af1153a60af` هەموو ٣ CIی pull-requestی پەیوەندیدار سەرکەوتوون. بەڵام workflowی live-dashboard-smoke تەنها لە push بۆ main کار دەکات؛ ئەم successانە بەڵگەی HTTPی live نیین و بڵاوکردنەوەش نەکراوە.
- هەرسێ PR (#704، #705، #707) هێشتا open، Draft و unmerged ـن. هیچ Pages setting، main، deployment، Git history، source draft، assessment، Supabase، migration، production DB یان داتای قوتابی نەگۆڕدرا.
- بڕیاری پاراستن: candidateی فێرخواز لە PR #704 لە ڕووی sanitized output و runtime fetch باشە، بەڵام هۆکاری ڕەتکردنەوەی deployment هێشتا 66 source fileی گشتی و exposureی Git history ـە. هەنگاوی داهاتوو پێویستی بە پلانێکی جیاواز بۆ چارەسەری source/history و پشکنینی سەربەخۆی ئەوەیە؛ تەنها attestation یان successی CI بەڵگەی چارەسەرکردنی مێژووی گشتی نییە. هیچ force-push/history rewrite ناکرێت بەبێ ڕەزامەندیی ڕوون و پلانی کاریگەری.


## ٤٥. پشکنینی ناوخۆیی ZIPی candidate و پشتڕاستکردنەوەی دووبارە — 2026-12-30
- Artifactی stage run 163ی PR #704 (ID `18216059193`) بە شێوەی ZIP وەربگیرا و لە runtimeدا پشکنرا. قەبارەی ZIP: 1,046,866 byte؛ SHA-256: `15a595e31a24446a77618ebcf108ee9d87589e43ae4070c97324913fea830242`؛ ژمارەی entry: 294.
- پشکنینی ناوخۆیی پشتڕاستی کردەوە: 66 learner Markdown، هیچ فایلێکی بەتاڵ نییە، 0 assessment JSON، 0 hit بۆ markerە دیاریکراوەکانی answer-key لە 66 learner copy، reader same-origin fetch بەکاردەهێنێت و `raw.githubusercontent.com` تێیدا نییە. Auditی artifact بە ڕوونی `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked` نیشان دەدات؛ deployment تەنها staging بوو.
- ئەم پشکنینە دڵنیایی دەدات لە پاکیی candidateی فێرخواز، نە لە نهێنی‌بوونی سەرچاوە گشتییەکان یان Git history. 66 source fileی گشتی و commitە کۆنەکان هێشتا مەترسیی دەستگەیشتنیان هەیە؛ پاککردنەوەی outputی Pages ئەوانە ناسڕێتەوە.
- ڕێنمایی فەرمی GitHub دەڵێت history rewrite بە تەنها بەس نییە: fork، clone، commit SHA، cached view و PR refs دەتوانن ناوەڕۆکەکە هێشتا بپارێزن؛ هەروەها گۆڕینی SHA و کاریگەری لەسەر PRە کراوەکان، review comments، branch protection و هاوکاران پێویستی بە هاوئاهەنگی هەیە. بۆیە ئەم پڕۆژەیە پێویستی بە inventoryی refs/forks/clones، پلانی گەڕاندنەوە، پشکنینی PRە کراوەکان و هەنگاوی Support ـە پێویستەکان هەیە، پێش هەر force-pushێک. سەرچاوە: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository.
- هیچ source، history، branch، PR، Pages setting، deployment، main، Supabase یان داتای قوتابی نەگۆڕدرا؛ ئەم بەشە تەنها پشکنینی artifact و تۆماری مەرجەکانی پاراستنە.


## ٤٦. inventoryی branch و PR بۆ پلانی پاراستنی Laki — 2026-12-30
- GitHub branch search بە queryی `laki` بە تەواوی پەیج کرا: 338 branch ناویان وشەی Laki تێدایە (100 + 100 + 100 + 38؛ داواکاریی دوایین 0 result و cursor=null گەڕاندەوە). ئەمە inventoryی branch-name ـە، نە proofی ئەوەی هەموو branchەکان هەمان فایل/answer keyیان هەیە؛ پێویستە لە هەر refێکدا content/ancestor scan بکرێت.
- GitHub APIی open PR: 40 PRی کراوە؛ 33 Draft و 7 non-Draft. لەوانە 32 PR بە title یان head branch پەیوەندییان بە Laki هەیە؛ 28 Draft و 4 non-Draft. لیستی PRە پەیوەندیدارەکان لە queryی API وەربگیرا و بۆ پلانی cleanup بەڵگەی قەبارەی کارە، نە لیستی refsی بەڕاستی tainted.
- ئەم ژمارانە واتە پاککردنەوەی یەک branch یان تەنها `main` بەس نییە. بەڵام نابێت 338 branch بە tainted ناوبنرێن: هەر branchێک دەبێت بە ancestry/contentی خۆی پشکنین بکرێت، بە تایبەتی branchە backup/archive/audit و branchە assessment/reader.
- بۆ پێشبردنی پلانی پاراستن، پێویستە: (1) refsی branch/tag و pull-requestی پەیوەندیدار بە commitە sourceی exposure دیاری بکرێن، (2) PRە کراوەکان و کارە ناتەواوەکان لەگەڵ خاوەنەکانیان ڕێکبخرێن، (3) branch/clone/forkەکانی هاوبەشکاران inventory بکرێن، (4) پێش history rewrite، dry-runی `git-filter-repo --sensitive-data-removal` و ژمارەی changed refs/affected PRەکان تۆمار بکرێن، (5) پلانی re-clone/rebase و پشکنینی دووبارە ئامادە بکرێت، (6) پاش پاککردنەوەی refs و forkەکان، پێویستییەکانی GitHub Support بپشکنرێن بۆ cache/PR reference cleanup.
- GitHub دەڵێت history rewrite هەموو commit hashەکانی دواتر دەگۆڕێت، PR diff و commentەکان کاریگەریان لەسەر دەبێت، و clone/fork/cached commit/PR دەتوانێت ناوەڕۆکی کۆن هێشتا هەڵبگرێت؛ GitHub Supportیش تەنها بۆ dataی هەستیار کە بە revoke/rotate چارەسەر نابێت یارمەتیی expunge دەدات. سەرچاوە: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository.
- هیچ branch، tag، PR، source، Git history، force-push، Pages setting، deployment، main، Supabase یان داتای قوتابی نەگۆڕدرا. ئەم بەشە تەنها inventory و ڕێڕەوی پێشنیارکراوی cleanup تۆمار دەکات.


## ٤٧. پشکنینی artifactی Stage run 167 — 2026-12-30
- PR #705 head: `10d35ea3d81737c75c17a7b8b9db96eebd9181d6`. چوار CI check سەرکەوتن: Stage run 167 (ID `52694124362`), Preview run 597, Pathway run 4629، Navigation run 9137.
- Artifact ID `18218025143`، ناو `curated-pages-candidate-without-laki-assessments-52694124362`، قەبارە 707,663 bytes؛ ZIP لە runtimeدا پشکنرا: 230 entries؛ SHA-256 `4753d44de209e3ac51a4f91aa0210f1d50d2c278bab8de02114755b60061c60c`.
- Auditی ناو artifact: `status=staged_not_deployed`; `source_assessment_json_count=49`; `candidate_assessment_json_count=0`; `public_laki_files=reader.html`; `kelhuri_public_html_count=21`; `kelhuri_lesson_count=20`; `internal_docs=excluded`; `draft_course_index=excluded`; `deployment=not_performed`; `pages_settings=unchanged`.
- Artifact تەنها `laki/reader.html`ی هەیە؛ هیچ assessment JSONێک لە candidateدا نییە. بەڵام reader هێشتا URLی `raw.githubusercontent.com/avasinim/zanztkurd/main/laki/learner-drafts/...` بەکاردهێنێت. هیچ فایلێکی `laki/learner-drafts/` لە ZIPدا نییە. هەروەها reader لینک بۆ GitHub source هەڵدەگرێت. بۆیە ئەو artifactە بۆ بڵاوکردنەوەی Laki ئامادە نییە؛ تەنها stageی ناناردنە live ـە.
- هەڵەی گرنگی دەرکەوتوو: هەبوونی `learner-drafts/` لە fetch pathی reader بەڵگەی هەبوونی learner draft لە artifact نییە. بۆ چاککردنەوە، یان دەبێت reader لە artifactدا بە فایلە پاککراوەکانی ناوخۆی artifact ببەسترێت، یان reader/routeی Laki لە candidateدا بە تەواوی لاببرێت؛ هەر دوو ڕێگاکە پێویستیان بە پشکنینی دووبارەی answer-key و source-link exposure هەیە.
- هیچ source file، branch، PR، Git history، Pages setting، deployment، main، Supabase یان داتای قوتابی نەگۆڕدرا. artifact تەنها خوێندرایەوە.


## ٤٨. بەراوردی artifactی PR #704 و PR #705 — 2026-12-30
- PR #704 head `2aae8e41005bc88595aaef2a8d94f52e22143937`، Stage run 163 ID `52693210130`، artifact ID `18216059193`، قەبارە 1,046,866 bytes. پشکنینی پێشووی artifact: 294 entries، 66 learner Markdown، 0 assessment JSON، 0 empty learner file، 0 configured answer-key marker hit لە learner copies؛ reader same-origin fetch بەکاردهێنێت و raw.githubusercontent.comی تێدا نییە. بەڵام auditی خۆی `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked` تۆمار دەکات؛ چونکە source/history هێشتا هەڵگری answer-key marker ـە. deployment نەکراوە.
- PR #705 headی نوێ `7a5013bbf9e9f5cede5ca49840cd4d697cad6423`، Stage run 167 ID `52694124362`، artifact ID `18218025143`، قەبارە 707,663 bytes. 230 entries، 0 assessment JSON، بەڵام تەنها `laki/reader.html` لە Lakiدا هەیە؛ هیچ learner-draftsی local نییە و reader raw.githubusercontent.com دەخوێنێتەوە.
- کۆتایی: PR #704 لە ڕووی reader/candidate packaging ـەوە پێشکەوتووترە، چونکە learner copiesی پاککراوەی ناوخۆی artifactی تێدایە؛ بەڵام answer-key exposure لە source/historyدا هێشتا gate ـی بڵاوکردنەوە دەگرێت. PR #705 assessment JSON لادەبات، بەڵام readerی بێ learner payloadی بەجێدەهێڵێت. هیچ کام لە دووانەکە ئێستا بۆ Laki deploymentی پارێزراو بەڵگە نادات.
- ڕێگای پێشنیارکراو: وەک بنەمای کار، candidateی PR #704 وەربگیرێت بۆ readerی local learner-only، بەڵام بەر لە deploy، source/history exposure و PR/fork refs چارەسەر و گەیتەکانی answer-key/security دووبارە تێپەڕێنرێن. هیچ یەک لە PRەکان merge/deploy نەکران؛ هیچ force-push یان گۆڕینی Git history نەکرا.


## ٤٩. پشکنینی PR diff ـە کراوەکان بۆ answer key و assessment JSON — 2026-12-30
- لە 32 PRی Laki-relatedی کراوە، ناوی فایلە گۆڕدراوەکانی هەموویان بە پەیج پشکنران. 21 PRی Draft فایلەکانی `laki/assessments/*.json` دەگۆڕن؛ ئەمانە PRەکانی #703، #702، #701، #700، #699، #698، #697، #696، #695، #694، #693، #687، #668، #667، #666، #665، #664، #663، #661، #660، #659 ـن. ئەمە ژمارەی PRە، نە ژمارەی assessmentی جیاواز؛ هەندێک فایل لە زیاتر لە PRێکدا دووبارە دەگۆڕدرێت.
- نموونەی JSONی #702 پشکنرا: schemaVersion=1، 5 پرسیار، هەر پرسیارێک `correctOption` و `explanation`ی هەیە. بۆیە ئەم JSONانە تەنها learner prompt نین؛ زانیاریی وەڵامی دروست و ڕوونکردنەوەشیان تێدایە و نابێت وەک assessmentی پارێزراو لە client/static artifactدا بڵاو بکرێنەوە.
- PR #144 (Draft، open) 297 فایل دەگۆڕێت؛ پشکنینی filenameی دیاریکراو 2 فایل بە ناوی `TeacherKey`، 2 فایل بە ناوی `StudentDraft` و بەڵگەنامەی scoring/rubric/QAی assessment دۆزییەوە. نموونەی TeacherKey دەڵێت `confidential internal draft` و 16 markی هەیە. ئەم ناوەڕۆکە لە PR branch/diffدا هەیە؛ بەڵام ئەمە بە تەنها نیشانەی ئەوە نییە کە لە Pagesی liveدا بڵاوکراوەتەوە.
- PR #596 (نە-Draft، open) learner-draft Markdown و source crosscheck دەگۆڕێت؛ PR #151 (Draft، open) 98 فایلە research-drafts دەگۆڕێت بەبێ فایلێکی بە ناوی teacher-key/answer-key لە filename inventory. ناوەڕۆکی تەواوی ئەم 98 فایلە لەو پشکنینەدا نەخوێندرایەوە، بۆیە بڕیار لەسەر ئەوە نادرێت کە هیچ scoring/key contentیان نییە.
- ئەم پشکنینە scopeی cleanup فراوانتر دەکات: لە پاککردنەوەی main و assessment JSONی 49 دانە تەنها قسە ناکەین؛ PR refs/diffsی کراوە و فایلە TeacherKey ـەکانیش دەبێت لە پلانی ref/PR inventoryدا هەژمار بکرێن. لەبەر ئەوەی PRەکان کاری لەسەر یەک فایل دووبارە دەکەن، ژمارەی 21 نابێت بە 21 assessmentی جیاواز لێک بدرێتەوە.
- هیچ PRێک نەداخرا، نەmerge کرا، هیچ branch/PR/history/فایلێک نەسڕایەوە، هیچ force-push یان deployment نەکرا. ئەم بەشە تەنها پشکنینی metadataی PR، filename و نموونەی دوو فایل تۆمار دەکات.


## ٥٠. پشکنینی ناوەڕۆکی PR #144/#151 و artifactی نوێی Stage run 170 — 2026-12-30
### PR diff ـەکان
- PR #151: 98 فایل و 98 patch بە تەواوی وەک diff پشکنران. لەو فایلانەدا هەندێک تەنها پلانی داهاتووی دروستکردنی answer keyیان هەیە؛ بەڵام فایلەکانی `Course1_Lesson03`, `Lesson05`, `Lesson06`, `Lesson07`, `Lesson08`, `Lesson09` لە PR #144ی پێشوو answer keyی مامۆستایان تێدایە. لە PR #151دا پێداچوونەوەی ئەم ناوەڕۆکانە لە diffی ئەم PRەدا نیشان نادات کە کلیلی نوێ زیاد کراوە؛ پێویستە بەڵام لە repository history/ref inventoryدا هەژمار بکرێن.
- PR #144: 297 فایل/patch پشکنران. پشکنینی وشەیی 75 فایل لە وشەکانی teacher key/answer key/rubric هێنایەوە، بەڵام ئەم ژمارەیە ژمارەی فایلەکانی keyی ڕاستەوخۆ نییە؛ چونکە فایلەکانی پلاندانان و QAیش لەخۆدەگرێت. لە ناوەڕۆکی ڕاستەوخۆدا فایلی TeacherKeyی 16 نمرەیی و فایلی TeacherKeyی source-interpretation هەردووکیان بە confidential/internal draft ناسێنراون. هەروەها pilotەکانی وانەکانی 1، 3، 5، 6، 7، 8 و 9 کلیلی وەڵامی مامۆستایان لەخۆدەگرن.
- لەبەر ئەوەی ئەم فایلانە لە research-drafts/branch/PR diff ـدان، ئەمە بەڵگەی بڵاوکردنەوەیان لە Pagesی live نییە؛ بەڵام هەڵگری answer-key contentن و نابێت بە artifactی گشتی/learner payload تێکەڵ بکرێن.
### Stage run 170 — پشکنینی artifactی سەربەخۆ
- PR #705 لە کۆمیتی `8149f8231a9fd96ec79fbca8ed33e0ade682d14c` چوار CI checkی سەرکەوتوو هەیە؛ Stage run #170، run ID `52694696520`، artifact ID `18216822772`.
- Artifact بە سەربەخۆیی داگیرا و پشکنرا: 230 entry، 707,663 bytes، SHA-256 `94c6045e750f896a37add20c65e181aee641c56bd758303e8cc44b82bf408b16`.
- `PAGES-CANDIDATE-SECURITY-AUDIT.txt` تۆمار دەکات: source assessment JSON=49، candidate assessment JSON=0، public Laki files تەنها `reader.html`، deployment=not_performed، Pages settings=unchanged.
- پشکنینی ناوەڕۆکی `laki/reader.html` دەرخستی: reader وانەی Markdown لە `raw.githubusercontent.com/avasinim/zanztkurd/main/laki/learner-drafts/` دەخوێنێتەوە و هەمان لینکی GitHub بۆ source file پیشان دەدات. هیچ فایلێکی learner-drafts لە artifactی 230-entryدا نییە. `DOMPurify` لە readerدا HTML/XSS پاک دەکات؛ ئەمە answer-key secrecy یان sanitizationی دەقی source پشتڕاست ناکاتەوە.
- بۆیە artifactی run170 لە ڕووی assessment JSONی بڵاوکراوەدا پاکە، بەڵام هێشتا کاندیدی تەواوی Laki نییە: payloadی learnerی پاککراو لە artifactدا نییە و reader بە raw public Markdownی سەرچاوە دەبەسترێتەوە. تا ئەم gapە چارەسەر نەکرێت deployment HOLD دەمێنێتەوە.
### سنووری گۆڕانکاری
- هیچ PR داخراو/merge نەکرا، هیچ branch/history rewrite، force-push، Pages setting، deployment، Supabase، migration یان production DB نەگۆڕدرا.


## ٥١. پشتڕاستکردنەوەی artifactی Stage run 171 لەسەر کۆمیتی نوێ — 2026-12-30
- دوای تۆمارکردنی بەشی 50، کۆمیتی نوێی PR #705 `185b446aebcc5b4f65b12c2aa5d19228fc458276` دروست بوو. Stage run #171 (run ID `52694935954`) سەرکەوتوو بوو؛ artifact ID `18217860756` داگیرا و بە سەربەخۆیی پشکنرا.
- Artifactی نوێ 230 entry و 707,663 bytes هەیە؛ SHA-256 `e957b18a22b346f1ada5cc278343a4b8e1b9490c9b1d3a4a51ed8834e6e293cf`. Audit report هەمان دەرئەنجامەکانی run170ی هەیە: source JSON=49، candidate JSON=0، public Laki file تەنها `reader.html`، deployment نەکراوە، Pages settings نەگۆڕدراوە.
- دووبارە پشکنینی reader پشتڕاستی کردەوە کە raw.githubusercontent.com/…/laki/learner-drafts/ دەخوێنێتەوە و هیچ `laki/learner-drafts/` ـێک لە artifactدا نییە. کەواتە گۆڕینی docs لە بەشی 50 gapی learner payload چارەسەر نەکردووە؛ deployment هێشتا HOLD ـە.
- لە کۆمیتی نوێدا Stage run171، Laki preview run601 و pathway run4633 سەرکەوتوون؛ navigation run9141 لە کاتی پشکنین `in_progress` بوو. ئەمە دۆخی runەکانە، نە بەڵگەی deployment.
- هیچ merge، deployment، Pages settings، history rewrite، force-push یان production DB/Supabase change نەکرا.


## ٥٢. تەواوبوونی navigation CI لە کۆمیتی 185b446 — 2026-12-30
- پشکنینی دووبارەی workflow runs بۆ کۆمیتی `185b446aebcc5b4f65b12c2aa5d19228fc458276` پشتڕاستی کردەوە کە هەموو چوار check تەواو بوون و successیان هەیە: Stage run171، Laki preview run601، pathway integration run4633 و lesson navigation run9141.
- ئەم چوار success ـە تەنها CI evidence ـن. Artifactی run171 بەشی 51 هێشتا تەنها reader.html و raw source fetchی تێدایە؛ deployment readiness و live Pages verification لێیەوە دەرناچێت.
- لە کۆمیتی نوێتری docs `ff5795600b249129d2b4d80c63f48e93e6b4e928`دا هیچ workflow runێک لە کاتی پشکنین نەگەڕایەوە؛ ئەمە نە success ـە و نە failure، تەنها no run returned بۆ ئەو کۆمیتە.


## ٥٣. پشکنینی تەواوی ناوەڕۆکی فایلە هەڵگری کلیلی مامۆستا لە PR #144 — 2026-12-30
### فایلە پشتڕاستکراوەکان
پشکنینی فایلە تەواوەکان لە branchی PR #144 `feat/avasin-laki-pathway-activation-2026-12-12` ئەم فایلانەی دیاریکرد:
1. `laki/research-drafts/Course1_Lesson03_Harsini_ConsonantSystem_Pilot_2026-12-13.md` — teacher keyی پرسیارەکانی pilot لە ناو دەقەکەدا.
2. `laki/research-drafts/Course1_Lesson05_Harsini_Short_i_Deletion_Pilot_2026-12-13.md` — بەشی formative tasks و teacher key.
3. `laki/research-drafts/Course1_Lesson06_Harsini_Vowel_Coalescence_Pilot_2026-12-13.md` — بەشی formative tasks و teacher key.
4. `laki/research-drafts/Course1_Lesson07_Harsini_N_Epenthesis_Retention_Pilot_2026-12-13.md` — بەشی formative tasks و teacher key.
5. `laki/research-drafts/Course1_Lesson08_Harsini_Lexical_and_Morphological_Stress_Pilot_2026-12-13.md` — بەشی formative tasks و teacher key.
6. `laki/research-drafts/Course1_Lesson09_Harsini_T_Epenthesis_Pilot_2026-12-13.md` — بەشی formative task و teacher key.
7. `laki/research-drafts/Harsini_Word_Formation_Assessment_Bank_v1_0_2026-12-09.md` — bankی هەڵسەنگاندن، بەشی وەڵامی مامۆستا و rubric.
8. `laki/research-drafts/Course2_Laki_PronominalClitics_Assessment_TeacherKey_Full16Marks_v1_0_2026-12-16.md` — کلیلی مامۆستای 16 نمرەیی؛ بە confidential/internal draft ناسێنراوە و بۆ دابەشکردن پەسەند نەکراوە.
9. `laki/research-drafts/Course2_Laki_PronominalClitics_Assessment_TeacherKey_SourceInterpretation_v1_0_2026-12-16.md` — بەشی teacher keyی source interpretation؛ بە confidential teacher/research draft ناسێنراوە و بۆ بڵاوکردنەوە پەسەند نەکراوە.
### جیاکردنەوەی ئەنجامەکان
- ئەم 9 فایلە ناوەڕۆکی teacher-key/answer-keyی ڕاستەوخۆیان هەیە؛ ژمارەی 75 فایل لە پشکنینی وشەیی پێشوو ژمارەی هەموو فایلە keyدارەکان نییە، چونکە blueprint، QA و پلانیش لەخۆدەگرێت.
- PR #144 لە patchی پشکنراودا هیچ `laki/assessments/*.json`ێکی نەگۆڕیوە. ئەمە جیاوازە لە 21 PRی Draftی تر کە لە inventoryی بەشی 49دا گۆڕینی assessment JSONیان هەبوو.
- PR #151 لە 98 patchی پشکنراودا هیچ lineی زیادکراوی ڕاستەوخۆی `Teacher key:`، `correctOption` یان `correct answer:` نەبوو؛ هەندێک فایل تەنها پلانی داهاتووی دروستکردنی keyیان باس کردووە. ئەمە تەنها دەربارەی diffی PR #151 ـە، نەک هەموو مێژوو و ref ـەکانی repository.
- ئەم فایلە research-draft ـانە بەڵگەی بوونی key لە branch/PR ـدان، نە بەڵگەی ئەوەی لە Pagesی live بڵاوکراونەتەوە. بەڵام نابێت بە learner artifact یان static public payload بخرێن.
- هیچ فایلێک لە branchی سەرچاوە نەسڕایەوە و هیچ PR، branch، tag، Git history، force-push، Pages setting، deployment، Supabase یان production DB نەگۆڕدرا.


## ٥٤. پشکنینی سەرتاسەری ٢١ PR ـی assessment JSON و جیاکردنەوەی کلیلی وەڵام — 2026-12-30
### کورتەی ژمارەیی
- 21 PR ـی Draft/open پشکنران؛ هەموویان لە کاتی پشکنین merge نەکرابوون.
- 33 گۆڕانکاریی فایل-لە-PR لە ژێر `laki/assessments/*.json` هەژمار کران؛ بەهۆی دووبارەبوونەوەی هەندێک فایل لە PR ـە جیاوازەکاندا، کۆی ناوی فایلە جیاوازەکان 29 دانەیە.
- فیلدەکانی `correctOption` و `explanation` لە patch ـەکاندا بەردەوام دەرکەوتن. ئەو فایلانەی لە patchدا ئەم نیشانانەیان دەرنەخست، لە ناوەڕۆکی تەواوی فایلەکاندا پشکنران؛ نموونە: PR #701 (Lesson30–31)، #668 (Lesson29)، #666 (Lesson27)، #665 (Lesson26)، #664 (Lesson25). هەموویان فیلدی `correctOption` و `explanation`یان هەبوو.
### ژمارەی فایل بە پێی PR
- PR #703: 5 فایل؛ #702: 1؛ #701: 2؛ #700: 2؛ #699: 1؛ #698: 2؛ #697: 2.
- PR #696: 2؛ #695: 1؛ #694: 2؛ #693: 1؛ #687: 3؛ #668: 1؛ #667: 1.
- PR #666: 1؛ #665: 1؛ #664: 1؛ #663: 1؛ #661: 1؛ #660: 1؛ #659: 1.
### دووبارەبوونەوەی پشتڕاستکراوە
- فایلەکانی Course1 Lesson07، Lesson08 و Lesson09 لە PR #703 و #687 هەردووکیاندا هەن.
- فایلەکانی Course2 Lesson20 لە PR #700 و #663 هەردووکیاندا هەن.
### لیستی ناوی ٢٩ فایلە جیاوازەکان
- `laki/assessments/Course1_Lesson01_Sound_Letter_Phoneme_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course1_Lesson06_Harsin_Vowel_Coalescence_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course1_Lesson07_Harsin_N_Insertion_Retention_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course1_Lesson08_Harsin_Stress_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course1_Lesson09_Harsin_T_in_Imperative_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson01_Word_Formation_Intro_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson03_Harsini_Adpositions_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson07_Harsini_Interrogatives_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson14_Harsini_Complex_Verbs_Light_Verbs_and_Particles_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson15_Harsini_Present_Clitic_Copula_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson16_Harsini_Discourse_Particles_and_Additive_Clitic_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson17_Harsini_Personal_Endings_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson18_Harsini_Infinitive_and_Past_Participle_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson19_Harsini_Preterite_and_Imperfect_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson20_Harsini_Perfect_and_Pluperfect_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson25_Harsini_Passive_Constructions_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson26_Harsini_Reflexive_and_Reciprocal_Forms_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson27_Harsini_Relative_and_Demonstrative_Particles_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson28_Harsini_Verb_Bin_Become_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson29_Harsini_Modal_and_Negative_Prefixes_Learner_Draft_2026-12-21.json`
- `laki/assessments/Course2_Lesson30_Harsini_Adjectives_Used_Adverbially_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson31_Harsini_Negative_Indefinites_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson33_Harsini_Prepositions_Bound_Pronouns_Morphophonology_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson34_Harsini_Circumpositions_Postposed_Clitics_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson35_Harsini_Secondary_Prepositions_Arin_Varin_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson36_Harsini_Disjunctive_and_Negative_Paired_Conjunctions_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson37_Harsini_Postverbal_Particles_Functions_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson39_Harsini_Definite_Suffix_vs_Clitic_A_Learner_Draft_2026-12-22.json`
- `laki/assessments/Course2_Lesson40_Harsini_Indefinite_Suffixes_E_I_IK_Learner_Draft_2026-12-22.json`

### بڕیاری پاراستن
- هەموو ئەم assessment JSON ـانە بە دۆخی ئێستای client artifact نابێت بڵاو بکرێنەوە، چونکە کلیلی وەڵام و ڕوونکردنەوە لە هەمان JSON ـی خوێندکاردا دەردەکەون.
- learner payload تەنها prompt و optionsی پێویست بۆ خوێندکار هەڵبگرێت؛ key و grading explanation تەنها لە serverی پشتڕاستکراو و پاش authorization بمێننەوە.
- ئەم پشکنینە بەڵگەی بوونی key لە PR branch/diff ـە؛ بەڵگەی بڵاوکردنەوەی هەموو ئەم فایلانە لە Pagesی live نییە. Artifactی Stageی #705 لە بەشی ٥١دا assessment JSONی گشتیی تێدا نەبوو، بەڵام کێشەی raw-source reader هێشتا چارەسەر نەکراوە.
- لە کاتی ئەم پشکنینەدا هیچ PR ـێک merge/close نەکرا، هیچ assessment file نەسڕایەوە، هیچ branch/ref/history rewrite، force-push، Pages setting، deployment، Supabase یان production DB نەگۆڕدرا.
### ڕێنمایی بۆ پاککردنەوەی داهاتوو
- پاککردنەوەی Git history بە force-pushی سادە تەواو نابێت؛ GitHub ئاگاداری دەداتەوە کە refsی PR، fork/clone و cached commit SHA دەتوانن هێشتا دەستگەیشتن بە ناوەڕۆکی پێشوو بپارێزن. پێویستە پێش هەر history rewriteێک، refsی گۆڕدراو، PR ـە کاریگەرەکان و هاوبەشەکان بە وردی لیست و ڕێکبخرێن.


## ٥٥. پشکنینی مێژووی Git بۆ ٢٩ فایلەکەی assessment (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- بۆ هەر ٢٩ ناوی فایلەکە، GitHub REST `List commits` بە `path` و بە بنەمای `main` پشکنرا. هەر ٢٩ فایلەکە مێژووی commitیان لە `main` هەیە؛ ئەمە تەنها گومان لەسەر PR ـە کراوەکان نییە، بەڵگەی بوونیان لە مێژووی برانچی گشتیی `main` ـە.
- زۆربەی فایلەکان لە commit ـەکانی زیادکردنی assessment ـەکان لە ٢٧ی کانوونی یەکەمی ٢٠٢٦ دروست کراون، پاشان لە ٢٨ و ٢٩ی کانوونی یەکەمدا چەند جار ناونیشان، وشەسازی و وردەکاریی پرسیارەکان ڕاستکراونەتەوە. بۆ نموونە Lesson 01، 06، 07، 08، 09 وەک commit ـی زیادکردنی assessment و commit ـی ڕوونکردنەوەی ناونیشان هەیە؛ Lesson 09 هەروەها ڕاستکردنەوەی نموونەی imperativeی هەیە. لە Course 2یش Lesson 01، 15، 16، 17، 27، 29 و 37 commit ـی چاکسازیی ناوەڕۆکیان هەیە.
- پشکنینی ناوەڕۆکی سێ نموونە لە `main` ـی ئێستا: Course 1 Lesson 01، Course 2 Lesson 20 و Course 2 Lesson 40. هەرسێکیان ٥ پرسیاریان هەیە و فیلدەکانی `correctOption` و `explanation` لە ناو JSON ـەکەیاندا هەیە. ئەمە پشتڕاست دەکاتەوە کە ناونیشانی `Learner_Draft` مانای learner-safe نییە.
- لەبەر ئەوەی repo ـەکە public ـە، بوونی ئەم فایلانە لە `main` و مێژووی commitەکان واتای ئەوەیە کلیلەکان بە مێژووی Gitیش گەیشتوونە دەستڕاگەیشتنی گشتی. گۆڕینی فایلەکانی ئێستا یان لابردنیان لە artifactی Pages بە تەنها کۆمیتە کۆنەکان ناسڕێتەوە.
- بڕیاری پاراستن: هەموو ئەم ٢٩ فایلە لە هەر build ـێکی learner-facing دوور بخرێنەوە؛ پرسیار و هەڵبژاردەکان بە جیا لە کلیلی وەڵام دابنرێن؛ کلیلی نوێ بۆ assessment ـی نوێ تەنها لە server-side و دوای authorization بەکاربهێنرێت. بۆ دەرکردنی مێژووی کۆن، پێویستە پلانی تایبەتی پاککردنەوەی history، ref/PR/fork coordination و پشکنینی دوای پاککردنەوە هەبێت. هیچ history rewrite، force-push، سڕینەوەی فایل، merge یان deployment لەم پشکنینەدا نەکرا.
- سنووری بەڵگە: مێژووی ٢٩ path ـەکە لە `main` پشکنرا؛ ئەمە بە تەنها هەموو fork، clone، cache، artifact یان URLی پێشوو ناپشکنێت. هەروەها هیچ گۆڕانکارییەک لە Supabase، production DB یان داتای قوتابیان نەکرا.


## ٥٦. پشکنینی ancestryی هەموو ٤٠ PR ـی کراوە بۆ پلانی پاککردنەوەی مێژوو (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- commit ـی سەرەتایی زیادکردنی assessmentی Course 1 Lesson 01 وەک خاڵی بنەڕەتی هەڵبژێردرا: `b9de00ad1dd8a1cecbaddc6b8d82389842c7a72d`.
- لیستی هەموو ٤٠ PR ـی کراوەی repo وەرگیرا و بۆ هەر یەک ancestryی head بەرامبەر ئەو commit ـە بە GitHub compare پشکنرا. دەرئەنجام: **٣٠ لە ٤٠ headی PR ـەکان ئەو commit ـە لە ancestryیاندا هەیە**؛ ١٠ی دیکە لەو commit ـە جیاوازن/پێشتر لەوەوە دابڕاون.
- ئەو ٣٠ PR ـەی head ـیان commit ـی ئاشکراکردنی کلیلیان لە ancestryدا هەیە: #707, #706, #705, #704, #703, #702, #701, #700, #699, #698, #697, #696, #695, #694, #693, #687, #668, #667, #666, #665, #664, #663, #661, #660, #659, #654, #653, #596, #469, #651.
- ئەو ١٠ PR ـەی head ـیان لەو commit ـەوە نەهاتووە: #151, #144, #148, #137, #111, #98, #89, #79, #3, #2. ئەمە تەنها مانای نەبوونی ئەو commit ـە لە ancestry ـی ئەم head ـانەیە؛ مانای پاکبوونەوەی هەموو ناوەڕۆکی Laki نییە. بە تایبەتی PR #144 دوو TeacherKeyی نهێنی/ناپەخشراوی هەیە کە پێشتر بە ناوەڕۆک پشکنراون.
- ژمارەی ٣٠ واتای ئەوە نییە هەموو ئەو PR ـانە خۆیان فایلێکی کلیلی وەڵام زیاد کردوون؛ بەڵکو head ـەکانیان لە مێژوویەکەدا بەستراون کە ئەو commit ـەی تێدایە. بۆ پاککردنەوەی سەلامەت، هەموو ئەم ٣٠ PR ـە پێویستیان بە پلانی rebase/recreate و پشکنینی دووبارەی diff هەیە؛ پێش history rewrite دەبێت بڕیار بدرێت کە کام PR دابخرێت، کام کار لەسەر branchی پاک دووبارە دروست بکرێتەوە.
- پلانی پێشنیارکراو، نەک جێبەجێکراو: (١) freezeی push و PRی نوێ لەسەر branchە tainted ـەکان؛ (٢) پشکنینی تەواوی refs و tags و forks و artifacts و commit SHAs؛ (٣) export و پاراستنی patch/diff و گفتوگۆی PRە پێویستەکان؛ (٤) ئامادەکردنی cloneی پاک و `git-filter-repo` بە `--sensitive-data-removal`؛ (٥) پشکنینی `changed-refs` و ژمارەی PRە کاریگەرەکان پێش هەر push؛ (٦) بڕیاری هاوبەش لەسەر داخستن/دووبارەکردنەوەی PRەکان؛ (٧) تەنها دوای ئەوە، جێبەجێکردنی rewrite و force-pushی mirror؛ (٨) داوای یارمەتی GitHub Support بۆ cached views و PR refs، ئەگەر بابەتەکە لە مەرجەکانیاندا بگونجێت؛ (٩) داواکردنی re-clone یان clean rebase لە هەموو clone/fork ـە بەردەستەکان.
- GitHub بە ڕوونی ئاگاداری دەداتەوە کە rewrite دەگۆڕێت SHA، کاریگەری لە PR diff و comment و signature دەکات، و force-push بە تەنها fork و clone و cached view و PR refs پاک ناکاتەوە. <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>
- هیچ PR داخراو/merge نەکرا، هیچ branch/ref/tag نەگۆڕدرا، هیچ force-push/history rewrite، سڕینەوەی فایل، deployment، Pages setting، Supabase، production DB یان داتای قوتابیان نەکرا. ئەم بەشە تەنها تۆماری پشکنینی ancestry و پلانی پێشنیارکراوە.


## ٥٧. پشکنینی refsی repository: branch، tag، release و fork (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- GitHub RESTی branch listing بە page ـی ١ تا ١٠ و per_page=100 خوێندرایەوە؛ هەر ١٠ page ـەکە ١٠٠ branchیان گەڕاندەوە. بۆیە ئەم پشکنینە لانیکەم ١,٠٠٠ branchی سەرەتایی دەگرێتەوە، بەڵام لیستی تەواوی branch ـەکان نییە و ژمارەی کۆتایی دیاری نەکراوە.
- Git refs listing بە page ـی ١ تا ٦ و per_page=100 خوێندرایەوە؛ ٦٠٠ refی یەکەم هەموویان refs/heads/ بوون. هیچ tag ref لەو ٦٠٠ refەدا نەبینرا. چونکە pagination بەردەوامە و هەموو page ـەکان نەخوێندراونەتەوە، ئەمە بەڵگەی نەبوونی tag نییە.
- GitHub repository Releases endpoint بە per_page=100 لیستی بەتاڵی گەڕاندەوە؛ ئەمە تەنها نەبوونی releaseی لەو endpoint ـەدا دەردەخات، نەک نەبوونی tag.
- GitHub connector ڕێگەی خوێندنەوەی endpoint ـەکانی repos/{owner}/{repo}/tags و /forksی نەدا (400 allowlist error). بۆیە ژمارە و ناوی fork ـەکان و لیستی تەواوی tag ـەکان لەم پشکنینەدا پشتڕاست نەکرانەوە. هەوڵی git/ref/tags بەبێ ناوی tag 404ی گەڕاندەوە؛ ئەمە بە تەنها tag inventory نییە.
- بڕیاری پاراستن: تا کاتی وەرگرتنی لیستی تەواوی refs و tags و forks و artifacts، هیچ history rewrite، force-push، سڕینەوەی branch/tag، داخستنی PR یان گۆڕینی ref ئەنجام نەدرێت. بوونی answer key لە main و commit history هێشتا مەترسیی گشتییە؛ پاککردنەوەی candidateی Pages بە تەنها چارەسەر نییە.
- سنووری بەڵگە: ١,٠٠٠ branchی یەکەم و ٦٠٠ Git refی یەکەم خوێندرایەوە؛ releases list بەتاڵ بوو؛ tags و forks بەهۆی سنووری endpoint ـی connector تەواو پشکنین نەکران. هیچ ref، branch، tag، fork، PR، فایل، مێژووی Git، Pages setting، deployment، Supabase، production DB یان داتای قوتابیان نەگۆڕدرا.


## ٥٨. تەواوکردنی paginationی branch و Git refs (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- Branch listing لە pageی ١ تا ٢٦ بە `per_page=100` تەواو خوێندرایەوە: pageی ١ تا ٢٥ هەر یەکەیان ١٠٠ branch و pageی ٢٦، ٢٩ branchی هەبوو؛ کۆی گشتی ٢,٥٢٩ branchی سەرکەوتوو لەم snapshotەدا.
- Git refs listing لە pageی ١ تا ٣٣ تەواو خوێندرایەوە: pageی ١ تا ٣٢ هەر یەکەیان ١٠٠ ref و pageی ٣٣، ٧٢ refی هەبوو؛ کۆی گشتی ٣,٢٧٢ ref. هەموو refەکان لە دوو جۆری `refs/heads/` و `refs/pull/` بوون؛ هیچ `refs/tags/` لە هیچ page ـێکدا نەبینرا.
- بەمەوە پشکنینی refی سەرڤەری repository بۆ branch و PR ref تەواو بوو لە کاتی snapshotەکەدا. ئەم ژمارانە دەتوانن بەهۆی گۆڕانی دواتری GitHub بگۆڕێن.
- Fork inventory هێشتا تەواو نییە: endpointی `/forks` لە connector ـەکەدا بە 400 ڕەتکرایەوە. بەڵگەی نەبوونی fork نییە و ژمارەی fork دیاری نەکراوە. Tag listingی جیاوازیش لە connector بەردەست نەبوو، بەڵام Git refs inventoryی تەواو هیچ tag refی تێدا نەبوو.
- هەنگاوی پارێزراو: پێش هەر history rewrite، inventoryی fork و artifact و PRی کاریگەر بە ڕێگای GitHub token/APIی پێویست تەواو بکرێت؛ پاشان پلانی پاککردنەوە بە dry-run و changed-ref report پشکنرێت. هیچ write ـێک بۆ ref یان مێژووی Git نەکرا.
- هیچ branch/ref/tag/fork/PR/file/history rewrite/force-push/merge/deployment/Pages setting/Supabase/production DB/student data نەگۆڕدرا.


## ٥٩. پشکنینی artifactی نوێی Stage run 182 و چوار CIی PR #705 (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- PR #705 لە headی `d19c0063033e934318318a34448ed0350474e24c` هەموو ٤ workflowی pull_requestی completed/successی هەبوو: Stage run 182 (ID `52696890400`)، Laki test-only preview run 612، Laki pathway integration run 4644، lesson navigation run 9152.
- Artifactی Stage run 182 داگیرا و ZIPەکە لە containerدا بە شێوەی سەربەخۆ پشکنرا: artifact ID `18219040535`، 707,663 bytes، 230 entries، SHA-256 `c4b12c280d4af7aae328c555efcc9ac77123cc26d8f7ad7741b5d499a07ab765`.
- Auditی ZIP: `status=staged_not_deployed`، `source_assessment_json_count=49`، `candidate_assessment_json_count=0`، `public_laki_files=reader.html`، `kelhuri_lesson_count=20`، `deployment=not_performed`، `pages_settings=unchanged`.
- لە ZIPدا تەنها `laki/reader.html` هەیە؛ `laki/learner-drafts/` نییە و assessment JSON صفرە. بەڵام readerی Laki هێشتا `raw.githubusercontent.com` بانگ دەکات؛ بۆیە artifact بۆ Laki learner-content publication ئامادە نییە. پاکبوونی candidate لە assessment JSON بە مانای پاراستنی answer key لە source/history نییە.
- هەمان ZIPدا `kurmanji-dengnasi-reader.html`یش raw.githubusercontent.comی تێدایە؛ ئەم دۆزینەوەیە تەنها تۆمار کرا و لەم قۆناغەدا scopeی چاکسازییەکی جیاواز دیاری نەکرا.
- بڕیار: PR #705 بەهۆی readerی raw-source و نەبوونی learner payload هێشتا deployment HOLD ـە. چوار CI success بە تەنها Pages Source، deployment یان live route پشتڕاست ناکاتەوە.
- هیچ source assessment، branch/ref، PR، Git history، Pages setting، deployment، Supabase، production DB یان student data نەگۆڕدرا؛ هیچ merge، force-push یان history rewrite نەکرا.

## ٦٠. دروستکردنی learner-copyی ناوخۆی artifact و گۆڕینی Laki reader بۆ same-origin (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە PR #705، scriptی نوێی scripts/sanitize_laki_learner_drafts.py زیاد کرا. ئەم script ـە ٦٦ دەقی سەرچاوە دەخوێنێتەوە، بە شێوەی fail-closed بەش/هێڵە دیاریکراوەکانی کلیلی وەڵام و grading explanation لادەبات، و ئەگەر نیشانەی دیاریکراو هێشتا بمێنێتەوە build دەشکێنێت.
- laki/reader.html گۆڕدرا بۆ ئەوەی دەقی فێرخواز لە laki/learner-drafts/ی same-origin بخوێنێتەوە و لینکی دەقەکەش هەمان کۆپیی پاککراوە بکاتەوە؛ هیچ raw.githubusercontent.com یان لینکێکی ڕاستەوخۆ بۆ source Markdown لە readerدا نەما.
- scripts/validate_laki_pathway.py نوێ کرایەوە تا بەکارهێنانی same-origin sanitized copies پشکنین بکات. یەکەم runی validator لە کۆمیتی پێشوو شکستی هێنا چونکە بە هەڵە raw GitHub URLی پێشوو داوا دەکرد؛ ئەو پشکنینە نوێ کرایەوە و لە headی 7096a8faa76a9c863102f6962a4842818c288aca سەرکەوت.
- لە headی 7096a8faa76a9c863102f6962a4842818c288aca هەموو ٤ checkی سەرەکی completed/success بوون: validate run 52697308301، preview-adapter 52697308267، Laki pathway 52697308280، Stage 52697308292.
- Artifactی Stage run 52697308292، ID 18218662356، داگیرا و سەربەخۆ پشکنرا: 296 entries، 1,060,747 bytes، SHA-256 9924a4a4ee73c5702870de63b7e5a719e1bce8e82173092d6d8624156749919b؛ 66 learner Markdown، 0 assessment JSON، 0 فایل بەتاڵ، 0 hit بۆ markerە دیاریکراوەکانی کلیلی وەڵام لە 66 کۆپیی پاککراوەدا. Reader raw GitHub URLی تێدا نییە و local fetch بەکاردێنێت.
- Auditی artifact: source_assessment_json_count=49، candidate_assessment_json_count=0، source_answer_key_exposure_count=66، public_draft_answer_key_gate=blocked، sanitized_learner_markdown_count=66، kelhuri_lesson_count=20، deployment=not_performed، pages_settings=unchanged.
- سنووری گرنگ: ئەم پاککردنەوەیە تەنها کۆپییەکانی learner لە candidate ـدا پاک دەکاتەوە؛ ٦٦ source Markdown و ٤٩ assessment JSON و مێژووی گشتیی Git هێشتا مەترسیی ئاشکراکردنی وەڵامەکانن. Marker audit بە تەنیا سەلمێنەری پاراستنی نهێنیی تەواو نییە. بۆیە deployment و چالاککردنی scored assessments هێشتا HOLD ـە.
- هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٦١. دووبارە پشتڕاستکردنەوەی artifactی پاککراو لە کۆمیتی continuityی نوێ (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `180706ada30fe373062d1a8845d88dbc168c9856` هەموو ٤ workflowی پەیوەندیدار completed/success بوون: Stage run 189 (`52697432453`)، validate (`52697432419`)، Laki pathway (`52697432426`)، preview-adapter (`52697432480`). Supabase Preview بە ئەنقەست skipped بوو.
- Artifactی Stage run 189، ID `18218102438`، داگیرا و سەربەخۆ پشکنرا: 296 entries، 1,060,747 bytes، SHA-256 `b6b45728a8d906e0f181b45f047cf9c7f35cbf7294a802ab9001a80d105f7723`؛ 66 learner Markdown، 0 assessment JSON، 0 فایل بەتاڵ، 0 hit بۆ markerە دیاریکراوەکانی کلیلی وەڵام.
- Reader لە artifactدا هیچ raw.githubusercontent.comی تێدا نییە و local same-origin learner copy دەخوێنێتەوە. Audit: `source_answer_key_exposure_count=66`، `public_draft_answer_key_gate=blocked`، `deployment=not_performed`، `pages_settings=unchanged`.
- ئەم runە دووبارە پشتڕاستی کردەوە کە candidateی staging بە فۆرماتی نوێی پاککراو دروست دەبێت؛ بەڵام مەترسیی source/Git-history لەناو repositoryی گشتی هێشتا چارەسەر نەکراوە. بۆیە ئەم candidate ـە deployment HOLD ـە و scored assessment ناچالاک دەمێنێتەوە.
- هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٦٢. پشکنینی artifactی Stage run 190 لە headی نوێی بەردەوامی (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `ab469cff906e28e7e90d2cf07fa88ae632cea41c` هەموو ٤ workflowی پەیوەندیدار completed/success بوون: validate run `52697549193`، preview-adapter `52697549178`، Stage run 190 (`52697549134`)، Laki pathway `52697549148`.
- Artifactی Stage run 190، ID `18218463923`، داگیرا و سەربەخۆ پشکنرا: 296 entries، 1,060,747 bytes، SHA-256 `404f14834da699c4ebccbd527ae4bbfe47b2bc1cc36512282aaa197e9312c5df`؛ 66 learner Markdown، 0 assessment JSON، 0 فایل بەتاڵ، 0 hit بۆ markerە دیاریکراوەکانی کلیلی وەڵام.
- Reader لە artifactدا raw.githubusercontent.comی تێدا نییە و local same-origin learner copy دەخوێنێتەوە. Audit هێشتا `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked` نیشان دەدات؛ deployment `not_performed` و Pages settings `unchanged` ـە.
- ئەمە دووبارە پشکنینی candidate ـە، نە deployment. هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٦٣. پشتڕاستکردنەوەی artifactی دوایین Pages deployment و inventoryی Actions artifacts (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- کۆمیتی ئێستای main هێشتا `25a4507de2a76855b5e7d618d8b3a1434a5800dd` ـە. دوایین Pages deploymentی پشتڕاستکراو run `6344`، ID `52531563993`، لە 2026-12-29T13:32:53Z completed/success بوو؛ artifactی `github-pages`ی پەیوەست بەو runە ID `18147793487` ـە.
- ZIPی artifact داگیرا و tar ـی ناوەوە سەربەخۆ پشکنرا: 672 فایل لە site outputدا؛ 49 فایل لە `laki/assessments/*.json`؛ هەموو 49 فایلەکە `correctOption` و `explanation`یان هەیە؛ `laki/reader.html`یش هێشتا raw.githubusercontent.com دەخوێنێتەوە. SHA-256ی ZIP: `9286bbeca840b04125aa81f693153541c382e0e82f7298ec40f58d2658856e40`.
- 9 artifactی ناوی `github-pages` لە inventoryدا دۆزرایەوە؛ هەموو 9 workflow runە پەیوەستەکەیان `pages build and deployment` و completed/success بوون. لەوانە run 6344 دوایینە بە پێی run number و بە main SHAی ئێستا یەکسانە. ئەم پشکنینەی ناوەڕۆک بە تایبەتی بۆ artifactی run 6344 ئەنجام درا؛ ناوەڕۆکی هەموو 9 artifactەکە بە تەواوی پشکنین نەکراوە.
- Inventoryی API بە تەواوی 791 Actions artifactی نەسڕاوە/نەexpired نیشان دا لە 8 پەڕەدا؛ قەبارەی کۆیی 864,841,382 bytes. ناوی artifactەکان: 574 `laki-test-only-preview`، 124 `curated-pages-candidate-without-laki-assessments`، 53 candidateی کۆن، 9 `github-pages` و 31 artifactی تر. ژمارەکان snapshotی ئەم پشکنینەن؛ ناوی artifact بە تەنیا ناوەڕۆکی فایلەکە پشتڕاست ناکاتەوە.
- Fork inventory هێشتا ناتەواوە: GitHub connector بۆ `/forks` وەڵامی 400/endpoint-not-allowed دەدات؛ ئەمە بەڵگەی نەبوونی fork نییە. هیچ artifactێک نەسڕایەوە؛ هیچ fork/branch/ref/history/PR، main، Pages setting، deployment، Supabase، production DB یان student data دەستکاری نەکرا.
- دەرئەنجام: Pages deploymentی دوایین پشتڕاستکراو هێشتا 49 answer-key JSON و readerی raw-source لە artifactی خۆیدا هەیە. PR #705ی candidateی sanitized هێشتا Draft/open و merge نەکراوە؛ تا چاکسازیی source/history و Pages source/owner gate، deploymentی نوێ ناکرێت.
## ٦٤. artifactی دوایین PR #705 دووبارە پشکنرا و CIی کۆتایی (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- PR #705 لە headی `9bb011f8c07e740b724e2fbbc400a938ea9f03bc` هێشتا open/Draft و merged=false ـە. هەموو ٤ workflowی پەیوەندیدار completed/success بوون: Stage `52697925640`، validate `52697925576`، preview-adapter `52697925686`، Laki pathway `52697925616`.
- Artifactی Stage run، ID `18217868491`، داگیرا و سەربەخۆ پشکنرا: 296 entries، 1,060,747 bytes، SHA-256 `e680f8ceec078d2d9fe3dbcee7c3836035ac867c33cf3ba340db63127fb9aa57`؛ 66 learner Markdown، 0 assessment JSON، 0 فایل بەتاڵ، 0 hit بۆ markerە دیاریکراوەکانی کلیلی وەڵام؛ reader raw GitHub URLی تێدا نییە و local same-origin fetch بەکاردێنێت.
- Audit: `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked`؛ `deployment=not_performed` و `pages_settings=unchanged`.
- ئەم candidateیە هێشتا تەنها لە PR ـە و لە main/deployed Pagesدا نییە. main هێشتا `25a4507de2a76855b5e7d618d8b3a1434a5800dd` ـە؛ دوایین Pages deploymentی پشتڕاستکراو run 6344 ـە و artifactەکەی 49 assessment JSONی هەڵگری answer key لەخۆگرتووە (بەشی ٦٣).
- هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٦٥. زیادکردنی regression test بۆ sanitizer و پشتڕاستکردنەوەی artifact (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- فایل `scripts/test_sanitize_laki_learner_drafts.py` زیاد کرا و ٥ regression testی syntheticی تێدایە: لابردنی answer-key heading section، bold answer-key block، labelە کوردییەکان، فیلدەکانی `correctOption` و grading explanation، و CRLF normalization.
- Workflowی `.github/workflows/stage-pages-without-laki-assessments.yml` نوێ کرایەوە تا ئەم ٥ تاقیکردنەوەیە پێش دروستکردنی artifact جێبەجێ بکات.
- لە PR #705 headی `3d49a4f14c8e146d633308328829a603b971f8f7` هەموو ٤ check completed/success بوون: validate `52698416837`، Laki pathway `52698416583`، Stage `52698416525`، preview-adapter `52698416499`.
- Stage artifact ID `18218903581` داگیرا و سەربەخۆ پشکنرا: 296 entries، 66 learner Markdown، 0 assessment JSON، 0 hit بۆ markerە دیاریکراوەکانی کلیلی وەڵام لە 66 کۆپییەکەدا. SHA-256ی ZIP: `e6cc4afbccc89f3fbdfa79d9bf130ce6b72c530b659eaa4dcbaa95d55767c470`. `laki/reader.html` لە artifactدا raw.githubusercontent.comی تێدا نییە؛ raw GitHub linkێکی دۆزراو لە فایلێکی تری ناو site (Kurmanji PDF source) بوو، نە Laki reader.
- Audit: `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked`؛ `deployment=not_performed` و `pages_settings=unchanged`. ئەم testە تەنها correctnessی patternە دیاریکراوەکان دەپشکنێت؛ بەڵگەی دڵنیایی تەواوی مانایی/semantic لە هەموو 66 دەقەکەدا نییە.
- هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٦٦. پشکنینی semanticی ٦٦ دەقی فێرخواز و پاراستنی خشتەی ڕاهێنان (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە پشکنینی sourceی 66 فایلەکانی `laki/learner-drafts/`، دەرکەوت هەندێک ناوەڕۆکی وەڵام بە شێوەی `وەڵام: ...` هاتووە، نەک تەنها لە headingی `کلیلی وەڵام`. فلتەری ئێستا ئەم labelانە، فۆرمە boldەکان، labelە فارسی/عەرەبییە دیاریکراوەکان، و fieldەکانی `correctOption`/grading explanation لادەبات.
- دوو خشتەی `وەڵام` لە وانەکانی Course 1 پشکنران؛ خانەکانی وەڵام بەتاڵ بوون و تەنها قالبی ڕاهێنانی فێرخواز بوون. بۆیە فلتەر نوێکراوە تا تەنها خشتەی answer-column کە خانەی وەڵامی پڕکراوی تێدایە لاببات؛ خشتەی بەتاڵی ڕاهێنان دەمێنێتەوە.
- `scripts/sanitize_laki_learner_drafts.py` بۆ دیاریکردنی columnی وەڵام و پشکنینی خانە پڕکراوەکان نوێ کراوەتەوە. `tests/test_laki_learner_draft_sanitizer.py` ئێستا تاقیکردنەوەی خشتەی پڕکراو، پاراستنی خشتەی بەتاڵ، هێڵی وەڵامی سادە/تۆمارکراو و labelی کوردی لەخۆدەگرێت.
- Workflowی Stage بۆ گۆڕانکاریی sanitizer و test فایلەکان trigger دەبێت. تا ئەم head ـە نوێیە workflow ـی نوێ هێشتا لە پشکنینی ئەم پاشکۆیەدا completed/successی وەرنەگرتووە؛ پێویستە CIی دواتر پشتڕاستی بکات.
- سنووری بەڵگە: ئەم فلتەرە pattern-based ـە و دەتوانێت ناوەڕۆکی نیشانەنەکراوی وەڵام نەناسێتەوە. پشکنینی 66 فایلەکە و تاقیکردنەوە syntheticەکان بە تەنیا سەلمێنەری پاراستنی ماناییی تەواو نین. تا پشکنینی artifactی نوێ و remediationی source/Git history، deployment HOLD ـە.
- هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٦٧. پشکنینی artifactی نوێ دوای پاراستنی خشتەی ڕاهێنان (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `e46272527968462f3f4a1ec55160c1e0e77541e9` هەموو ٤ workflow completed/success بوون: Stage `52699136281`، Laki pathway `52699136307`، preview-adapter `52699136303`، validate `52699136300`؛ Supabase Preview بە ئەنقەست skipped بوو.
- Stage artifact ID `18218678717` داگیرا و سەربەخۆ پشکنرا: 296 entries، 1,068,101 bytes، SHA-256 `4f4d907f2eae6c34ae89bd7210c0056c958d6d61e12abe13e8d888759e98ec09`؛ 66 learner Markdown، 0 assessment JSON، 0 configured answer-key markers لە کۆپییە پاککراوەکاندا.
- دوو خشتەی ڕاهێنانی blank لە Course 1 لە artifactدا پارێزراون؛ ئەمە پشتڕاست دەکاتەوە کە فلتەر تەنها answer-columnی پڕکراو لادەبات. `laki/reader.html` raw.githubusercontent.comی تێدا نییە و same-origin fetch بەکاردێنێت.
- Audit: `source_assessment_json_count=49`، `candidate_assessment_json_count=0`، `source_answer_key_exposure_count=66`، `public_draft_answer_key_gate=blocked`، `deployment=not_performed`، `pages_settings=unchanged`.
- ئەم artifact ـە candidateی staging ـە و deployment نییە. 66 source Markdown و 49 assessment JSON هێشتا لە repositoryی گشتی و Git historyدا دەرکەوتوون؛ بۆیە scored assessments و deploymentی نوێ هێشتا HOLD ـن.
- هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٦٨. دووبارە پشتڕاستکردنەوەی headی PR #705 و artifactی Stage (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `3f79c5156c33925d7ca3931a14758d72ef63cc95` هەموو ٤ check completed/success بوون: Stage `52699289167`، Laki pathway `52699289213`، preview-adapter `52699289215`، validate `52699289161`؛ Supabase Preview skipped بوو.
- Artifactی Stage ID `18218984594` سەربەخۆ داگیرا و پشکنرا: 296 entries، 1,068,101 bytes، SHA-256 `eccc6bd748a669f45f3ccba0da7edf65236b49dea82734dd17032f0d44de1264`؛ 66 learner Markdown، 0 assessment JSON، 0 configured answer-key markers، دوو blank answer-tableی ڕاهێنان پارێزراون، و Laki reader raw GitHub fetchی تێدا نییە.
- Audit هێشتا `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked` نیشان دەدات؛ deployment `not_performed` و Pages settings `unchanged` ـە.
- PR #705 هێشتا open/Draft و merge نەکراوە. ئەم artifact ـە candidateی staging ـە، نە Pages deployment. هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٦٩. artifactی کۆتایی بۆ headی continuityی نوێ (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `c93f99dee8edd83e55fb69c2bf1f4f31f29a35e7` هەموو ٤ workflow completed/success بوون: Stage `52699472777`، pathway `52699471362`، preview-adapter `52699471398`، navigation `52699471366`؛ Supabase Preview skipped بوو.
- Artifactی Stage ID `18218354079` سەربەخۆ داگیرا و پشکنرا: 296 entries، 1,068,101 bytes، SHA-256 `0a176ae927670ab8c1ae3cf053fef93f20970b47b5ee8b5e881182042adeff05`؛ 66 learner Markdown، 0 assessment JSON، 0 configured answer-key markers، blank answer-table templateەکان پارێزراون، Laki reader raw GitHub fetchی تێدا نییە.
- Audit هێشتا `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked` نیشان دەدات؛ deployment `not_performed` و Pages settings `unchanged` ـە.
- PR #705 هێشتا open/Draft و merge نەکراوە. ئەم artifact ـە تەنها candidateی staging ـە. هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٧٠. artifactی دوایین پاش کۆمیتی پاشکۆی ٦٩ (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `f2b84efe02eae03bb199eef759880916a61f1078` هەموو ٤ workflow completed/success بوون: Stage `52699611752`، Laki pathway `52699611786`، preview-adapter `52699611718`، validate `52699611785`؛ Supabase Preview skipped بوو.
- Artifactی Stage ID `18220090617` داگیرا و سەربەخۆ پشکنرا: 296 entries، 1,068,101 bytes، SHA-256 `fa6603338ef81d98df8b488f199c3b675238889dd2184a0d4f1c15f11d63623e`؛ 66 learner Markdown، 0 assessment JSON، 0 configured answer-key markers، blank answer-table templateەکان پارێزراون و Laki reader raw GitHub fetchی تێدا نییە.
- Audit: `source_answer_key_exposure_count=66`، `public_draft_answer_key_gate=blocked`، `deployment=not_performed`، `pages_settings=unchanged`.
- PR #705 هێشتا open/Draft و merge نەکراوە؛ candidateی staging بە deployment ناژمێردرێت. هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٧١. CIی کۆتایی بۆ headی پاشکۆی ٧٠ (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `1b0c0a699ef814ed516a1586533991ffcc6b320f` هەموو ٤ workflow completed/success بوون: validate `52699724581`، Laki pathway `52699724524`، Stage `52699724503`، preview-adapter `52699724385`؛ Supabase Preview skipped بوو.
- Stage artifact ID `18217999674` دروست کرا، ناوی `curated-pages-candidate-without-laki-assessments-52699724503` و قەبارەی 1,068,101 bytes ـە. ئەم runە بە سەرکەوتوویی candidateی no-deploy دروست کرد؛ ناوەڕۆکی artifact لەم بەشەدا دووبارە داگیران و پشکنین نەکرا، بۆ ناوەڕۆکی سەربەخۆ پشکنراو بگەڕێوە بۆ بەشی ٧٠ و artifactی `18220090617`.
- PR #705 هێشتا open/Draft و merge نەکراوە. هیچ deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٧٢. لادانی plain answer-heading و پشکنینی artifactی نوێ (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە GitHub code searchی `main`، ٢١ فایل لە `laki/learner-drafts/` بە `وەڵام:`ی ڕاستەوخۆ دەرکەوتن؛ نموونەکان پرسیار و وەڵامی فێرکاریی تەواویان لە هەمان source Markdownدا هەیە. ئەمە نیشان دەدات مەترسیی source تەنها ٤٩ JSONی assessment نییە.
- بۆ ئەوەی headingی کلیلی وەڵام بەبێ `#` یان boldیش لەگەڵ هەموو بەشی دواتریدا لاببرێت، `PLAIN_KEY_HEADING` زیاد کرا و بەشەکە تا headingی داهاتووی Markdown لادەبات. تاقیکردنەوەی نوێ بۆ `کلیلی وەڵام:`ی سادە و پاراستنی بەشی سەرچاوە زیاد کرا.
- لە headی `334e5a65a4cf13c5843b937879b652c521a01c97` هەموو ٤ workflow completed/success بوون: Stage `52700247551`، pathway `52700247579`، preview-adapter `52700247469`، validate/navigation `52700247515`؛ Supabase Preview skipped بوو.
- Artifactی Stage ID `18219144716` سەربەخۆ داگیرا و پشکنرا: 296 entries، 1,068,101 bytes، SHA-256 `5960487f157862c46375b6c9ec221576f011e1b4be29ca95d12ac8e84a502167`؛ 66 learner Markdown، 0 assessment JSON، 0 configured answer-key marker، 0 match بۆ `وەڵام:`، `کلیلی وەڵام:`، `وەڵامی ڕاست` یان `نموونەی وەڵام` لە learner copies؛ Laki reader raw GitHub fetchی تێدا نییە.
- Audit هێشتا `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked` نیشان دەدات. پاککردنەوەی candidate بە مانای پاککردنەوەی source یان Git history نییە؛ deployment `not_performed` و Pages settings `unchanged` ـە.
- PR #705 هێشتا open/Draft و merge نەکراوە. هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٧٣. پلانی کۆنترۆڵکراو بۆ چارەسەری source و مێژووی Laki (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- Runbookی تایبەت زیاد کرا: `laki/security/Laki_Public_Source_Remediation_Runbook_2026-12-30.md`. ئەمە پلانە، نە جێبەجێکردنی پاککردنەوەی source یان rewriteی مێژوو.
- بەڵگەی نوێی code search: ٢١ فایل لە 66 learner drafts بە `وەڵام:`ی ڕاستەوخۆ دەرکەوتن. بۆیە پێویستە source-content remediation بە پشکنینی diffی هەر فایلێک بکرێت؛ marker count بە تەنیا بەس نییە.
- پلانەکە جیاوازیی نێوان current-tree sanitization و Git-history rewrite ڕوون دەکاتەوە؛ inventoryی هەموو refs/PRs/forks، mirror backup، پشکنینی disposable clone، کۆنتڕۆڵی force-push و ڕێنمایی re-clone/rebase پێش هەر rewriteێک داواکراون.
- Fork inventory هێشتا نادیارە؛ هەوڵی پێشووی connector بۆ endpointی forks سەرکەوتوو نەبوو. هیچ بانگەشەیەک لەسەر نەبوونی fork ناکرێت.
- هیچ source fileی learner، assessment JSON، ref، branch، PR، Git history، Pages setting، deployment، Supabase یان production DB لەم هەنگاوەدا نەگۆڕدرا؛ تەنها runbook و پاشکۆ زیاد کران.
- بەڵێنی پاکبوونەوەی تەواوی cache/PR/fork ناکرێت؛ ڕێنمایی فەرمی GitHub خۆی دەڵێت rewrite بە تەنیا بەس نییە بۆ پاککردنەوەی clone/fork/cached commit/PR و دەتوانێت SHA و PR diff بگۆڕێت. <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>
- کۆمیتی runbook: `2ae7031834c66448ee69d0e2a608db3b4668db24`.
## ٧٤. CI و artifactی دوای runbookی remediation (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `137279e52800968c032adad157a91812060897ad` هەموو ٤ workflow completed/success بوون: pathway `52700519181`، Stage `52700519307`، validate/navigation `52700519200`، preview-adapter `52700519196`؛ Supabase Preview skipped بوو.
- Artifactی نوێ ID `18219772721` سەربەخۆ داگیرا و پشکنرا: 296 entries، 1,068,101 bytes، SHA-256 `2fe24a54864ba99f1b2533dcd9d14a91f2c7c5a97cd84017ad283806677f0ebb`؛ 66 learner Markdown، 0 assessment JSON، 0 configured answer-key marker؛ Laki reader raw GitHub fetchی تێدا نییە.
- Auditی artifact بە ڕوونی `status=staged_not_deployed`، `source_answer_key_exposure_count=66` و `public_draft_answer_key_gate=blocked` نیشان دەدات. واتە candidate پاکە، بەڵام sourceی گشتی و Git history هێشتا چارەسەر نەکراون.
- PR #705 هێشتا open/Draft و merge نەکراوە. هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.
## ٧٥. پشکنینی CI بۆ کۆمیتی پاشکۆی ٧٤ (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `7a75e510da0785997938e99f1e55c91a76b74a51` هەموو ٣ workflowی triggerکراو completed/success بوون: validate `52700657318`، Stage `52700657355`، preview-adapter `52700657110`؛ Laki pathway لەم کۆمیتە docs-only ـەدا trigger نەبوو و Supabase Preview skipped بوو.
- PR #705 هێشتا open/Draft و merge نەکراوە. ئەم CIیە تەنها دروستی فایلەکانی پاشکۆ و workflowی Stage پشتڕاست دەکاتەوە؛ هیچ deployment یان پاککردنەوەی source/Git history پشتڕاست ناکاتەوە.
- هیچ merge، deployment، Pages setting، main، Git history، force-push، Supabase، production DB یان student data نەگۆڕدرا.

## ٧٦. دۆزینەوەی وەڵامی ڕێنمایی لە ٩ دەقی فێرخواز و چاکسازیی فلتەر (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە پشکنینی گشتیی ٦٦ فایلەی learner Markdown لە Stage artifactی پێشوو، نیشانەی «وەڵامی ڕێنمایی» لە ٩ فایلدا دۆزرایەوە؛ ئەم نیشانەیە لە KEY_TERMSی فلتەری پێشوودا نەبوو، بۆیە marker scanی پێشوو ئەم جۆرە وەڵامەی نەدۆزیبووەوە.
- نموونەکان لە وانەکانی ٦–١٠ و ١٢، ٣٩ و ٤٠ی کۆرسی دووەم و فایلێکی پێشنیاری بنەماکانی مۆرفۆلۆژیدا بوون. لە چەند فایلێکدا وەڵامەکان بە شێوەی bullet لە ژێر ئەو سەردێڕەدا بەردەوام بوون؛ لە دوو فایلدا وەڵامی ڕێنمایی لە هەمان هێڵی سەردێڕدا نووسرابوو.
- scripts/sanitize_laki_learner_drafts.py نوێکرایەوە: «ڕێنمایی» زیاد کرا بۆ وەشانەکانی KEY_TERMS و ناسینەوەی سەردێڕی bold کرا بە شێوەی prefix، بۆ ئەوەی هەموو بلوکی وەڵامی ڕێنمایی تا سەردێڕی Markdownی داهاتوو بسڕدرێتەوە، نەک تەنیا هێڵی سەردێڕ.
- تاقیکردنەوەی regression زیاد کرا بۆ دڵنیابوون لە سڕینەوەی وەڵامەکان و پاراستنی وانە/سەردێڕی داهاتوو. کۆمیتەکانی script و test: be44f35c2472b234986ecaeab74ab37e7236e6ed و 212464f8db38535bb3b4bc6bf19d72c6836045db.
- دۆخی پشتڕاستکردنەوە: لەم خاڵەدا تاقیکردنەوەی CI بۆ headی نوێ هێشتا نەگەیشتووە؛ بۆیە ئەم چاکسازییە بە «جێبەجێکراو، چاوەڕوانی CI» تۆمار دەکرێت. ئەرتیفاکتی پێشوو بەهۆی ئەم دۆزینەوەیەوە نابێت بە پاکیی تەواو وەربگیرێت و پێویستە دوای CIی سەرکەوتوو Stageی نوێ دروست و پشکنین بکرێت.
- PR #705 هێشتا open/Draft و merge نەکراوە. هیچ source cleanup، history rewrite، force-push، merge، deployment، Pages setting، Supabase، production DB یان student data نەگۆڕدرا.


## ٧٧. چاککردنەوەی تاقیکردنەوە، CIی سەرکەوتوو و پشکنینی Stageی نوێ (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- Stageی یەکەم لە headی 6de1afb63bf8ee9ce2ec125b5e1e2214041b5c59 بەهۆی تاقیکردنەوەی نوێوە شکستی هێنا؛ هۆکارەکە ئەوە بوو کە regex تەنیا سەردێڕی boldی تەواوی دەگرتەوە و ناونیشانی درێژتری «وەڵامی ڕێنمایی ڕاهێنانی زیادە» بە تەواوی ناسینەوە نەدەکرد. ئەمە بە شکستێکی ڕوون تۆمار کرا، نەک بە سەرکەوتوو.
- regex چاککرایەوە بۆ ئەوەی هەموو ناونیشانی boldی وەڵام لە سەرەتای هێڵەوە تا کۆتایی ناونیشان بگرێتەوە و بلوکی وەڵام تا سەردێڕی Markdownی داهاتوو بسڕێتەوە. کۆمیتی چاکسازی: 30e449b380cad9029fad0e36db238ab12e29a459.
- لە headی 30e449b380cad9029fad0e36db238ab12e29a459 هەموو ٤ workflow completed/success بوون: Stage run 52701621971 (#225)، Laki runtime preview 52701621959 (#655)، lesson navigation 52701621998 (#9195)، Laki pathway 52701622255 (#4687). Stage log ـەکە ٩ unit testی سەرکەوتوو نیشان دەدات؛ sanitizer ٦٦ source draft و ٦٦ sanitized draft هەژمار کرد و remainingKeyMarkerCount=0 بوو.
- Artifactی Stage: ID 18220451538، 1,054,615 bytes، 296 entries، SHA-256 07cd63f3c85690c57adc934a93a5864a7face1b233bd085ff4775025b5a33bf2. پشکنینی سەربەخۆی ٦٦ learner Markdown: ٠ guided-answer، ٠ answer-label، ٠ correct-answer field، ٠ teacher-key marker. Candidate assessment JSON=0 و source assessment JSON=49؛ audit status=staged_not_deployed و public_draft_answer_key_gate=blocked.
- لە ٩ فایلەکەدا کە پێشتر وەڵامی ڕێنمایییان هەبوو، بلوکی وەڵام لابرا و بەشی دواتری وانە/سەرچاوە پارێزرا؛ پشکنینی candidate لەوانەدا هیچ markerێکی وەڵام نەدۆزییەوە. ئەمە پاککردنەوەی کۆپیی Stage ـە، نەک سڕینەوەی sourceی گشتی یان Git history.
- PR #705 هێشتا open/Draft و merge نەکراوە. ئەرتیفاکت تەنیا Stage ـە و deploy نەکراوە؛ Pages settings unchanged. هیچ source cleanup، history rewrite، force-push، merge، deployment، Supabase، production DB یان student data نەگۆڕدرا.


## ٧٨. پشکنینی فراوانتریی کلیلی هەڵسەنگاندن و ئەرتیفاکتی Stageی نوێ (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە پشکنینی وردتری candidateدا سێ جۆری دیکەی زانیاریی کلیلی/هەڵسەنگاندن دۆزرایەوە: «کلیلی کۆکراوەی تاقیکردنەوە»، «کلیلی پێوەری کار/هەڵسەنگاندن»، و ئاماژەی ڕاستەوخۆ بە «وەڵامی C». ئەمانە لە ٤ فایلدا بوون؛ هەموویان بە فلتەری نوێ چارەسەر کران.
- KEY_TERMS فراوان کرا بۆ سەردێڕەکانی کلیلی کۆکراوەی تاقیکردنەوە، کلیلی هەڵسەنگاندن، کلیلی پێوەری کار و وەڵامی پیت/ژمارەی هەڵبژاردە. regression testی جیاواز زیاد کرا بۆ هەر جۆرێک. دوو کۆمیتی کۆتاییی sanitizer/test: ab1bf5f59d9c1b1ebc1be87a03cce4ab28fcc6a6 و 290349015bb2f5a8b186695ebd2edf9b036d4e82.
- لە headی 290349015bb2f5a8b186695ebd2edf9b036d4e82 هەموو ٤ workflow completed/success بوون: Stage run 52702244216 (#232)، Laki runtime preview 52702244210 (#662)، lesson navigation 52702244212 (#9202)، Laki pathway 52702244223 (#4694). Stage log: ١٠ unit testی سەرکەوتوو؛ ٦٦ source draft، ٦٦ sanitized draft، remainingKeyMarkerCount=0.
- Artifact ID 18220971480، 1,050,596 bytes، 295 entries، SHA-256 2dfa9b073e4669ac5446cfac6f504eedd58302f7314d38a72e5395cb238be1ba. پشکنینی candidate: ٦٥ learner Markdownی پەیوەستکراو، ٠ guided-answer heading، ٠ explicit answer-key label، ٠ correctOption/grading explanation، ٠ teacher-key marker، ٠ «وەڵامی C» و ٠ سەردێڕی «کلیلی». وشەی ئاسایی «وەڵام» لە ڕستەی ڕاهێنان و پرسیاردا هێشتا هەیە و کلیلی وەڵام نییە.
- ٦٦مین source draft، Course1_Letter_Grapheme_Sound_and_Phoneme، لە reader بە regexی ڕێگەپێدراوی ناوەڕۆکەوە بە مەبەستی ئەرشیف/یەکخستن لە وانەی ٠١ exclude کراوە؛ بۆیە artifact ٦٥ پەڕگەی learnerی پەیوەستکراوی هەیە. ئەمە missing lesson نییە، بەڵام source ٦٦ پەڕگەی هەیە و ٦٥یان لە readerدا linkedن.
- Audit: source assessment JSON=49، candidate assessment JSON=0، source answer-key exposure=66، gate=blocked، status=staged_not_deployed، deployment=not_performed، Pages settings=unchanged. PR #705 هێشتا open/Draft و merge نەکراوە؛ هیچ source cleanup، history rewrite، force-push، merge، deployment، Supabase، production DB یان student data نەگۆڕدرا.


## ٧٩. پشکنینی بەراوردیی ناوەڕۆک، چاککردنی ژمارەی لەیەک‌داچوو و Stageی پشتڕاستکراو (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- پشکنینی سەربەخۆی artifactی Stage #240 دەرخستی کە فلتەری سەردێڕ هێشتا سەردێڕی ژمارەیی ئاڵۆزی `## ٧.١. کلیلی کۆکراوەی تاقیکردنەوە`ی لە فایلێکی فێرخوازدا نەگرتووەتەوە؛ ئەم سەردێڕە و تێبینیی پەیوەندیدارەکەی لە candidateدا ماوبوون. لە هەمان کاتدا سەردێڕی تێکەڵی «پرسیارە شیکارییەکان و کلیلی وەڵام» بە دروستی وەک بەشی پرسیار پارێزرابوو.
- `HEADING_KEY` فراوان کرا بۆ ژمارەدانی چەندئاستی (`٧.١.` و هاوشێوەکانی)؛ تاقیکردنەوەی regression زیاد کرا بۆ سڕینەوەی بەشی کلیلی ژمارەدار و پاراستنی پوختەی دواتر. لە هەمان کاتدا regexەکان تەنیا سەردێڕی کلیلی لە سەرەتای heading و هێڵی وەڵامی دەستپێک دەگرن؛ وشەی «کلیلی وەڵام» لە ناو ڕستەی تێبینی/ڕوونکردنەوەدا بە تەنیا هۆکاری سڕینەوە نییە.
- لە headی کۆتایی `30c0b4410e56e742e23b5bc07a879656d70494a2` هەموو ٤ workflow completed/success بوون: Stage run 52703581415 (#243)، Laki runtime preview 52703581407 (#673)، lesson navigation 52703581405 (#9213)، Laki pathway 52703581624 (#4705). Stage log: ١٣ unit test، ٦٦ source draft، ٦٦ sanitized draft، remainingKeyMarkerCount=0.
- Artifact #243: ID 18221003098، 1,056,800 bytes، 295 entries، SHA-256 `ecea4d277863b2bc3c66f67a354a010430590919ebe3f8c7cb1b2a95abc0571a`. پشکنینی سەربەخۆ: ٦٥ learner Markdown، ٠ answer-labelی ئاشکرا، ٠ سەردێڕی کلیلی، ٠ `correctOption`/grading explanation؛ سەردێڕی کلیلی ژمارەدار لابراوە و `## 8. پوختە` و ناوەڕۆکی دواتر پارێزراوە.
- لە Course 1 Lesson 01دا پرسیارەکانی ٢–٦ و هەڵبژاردەکان بە تەواوی ماونەتەوە، بەڵام هێڵەکانی `وەڵامی ڕاست` سڕاونەتەوە. سەردێڕی تێکەڵی پرسیار و کلیلی وەڵام هێشتا ماوە چونکە ناوەڕۆکی پرسیارەکان دەگرێتەوە؛ بەڵام بلوکی کلیلی جیاواز لابراوە. لە Course1 Morphological Boundariesدا بەشی کلیلی `٧.١.` لابراوە و پوختە پارێزراوە. لە Proposed Topic25دا سەردێڕی ڕاهێنان و ناوەڕۆکی ڕاهێنان/ڕێنمایی نمرەدان پارێزراون چونکە وەڵامی ڕاستەوخۆی کلیلیان نییە.
- Audit: source assessment JSON=49، candidate assessment JSON=0، source answer-key exposure=66، gate=blocked، status=staged_not_deployed، deployment=not_performed، Pages settings=unchanged. PR #705 هێشتا open/Draft و merge نەکراوە؛ هیچ source cleanup، history rewrite، force-push، merge، deployment، Supabase، production DB یان student data نەگۆڕدرا.


## ٨٠. تۆماری بەراوردیی هەر فایل و پاراستنی Rubric/ئەرکی فێرخواز (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- `sanitize_with_audit()` زیاد کرا؛ buildی Stage ئێستا بۆ هەر یەک لە ٦٦ فایلەی سەرچاوە ژمارەی هێڵی سەرچاوە/پاککراوە، ژمارەی هێڵی سڕاوە، هۆکاری سڕینەوە و مەودای ژمارەی هێڵەکان تۆمار دەکات. ناوەڕۆکی سڕاوە لە report/logدا چاپ ناکرێت؛ تەنیا provenanceی سڕینەوە تۆمار دەکرێت.
- لە پشکنینی هەر فایلدا دەرکەوت کە دوای سەردێڕی boldی کلیلی وەڵام، Rubric، پێوەری هەڵسەنگاندن، ئەرکی دواتر و تێبینیی مامۆستا دەتوانن بە هەڵە لەگەڵ کلیلی وەڵام بسڕدرێنەوە. `BOLD_SECTION_BOUNDARY` زیاد کرا: هەر سەردێڕی boldی سەربەخۆ کە خۆی سەردێڕی کلیلی نییە، کۆتایی بە بلوکی کلیلی وەڵام دەهێنێت و خۆی و ناوەڕۆکی دواتری دەپارێزێت.
- تاقیکردنەوەی regression زیاد کرا بۆ پاراستنی ئەرکی C، Rubric، خشتەی نمرەدان و تێبینیی مامۆستا لە دوای بەشی کلیلی وەڵام. لە headی `3c99a4febba19935a31350bbbfea8e2d9ee0528d` هەموو ٤ workflow completed/success بوون: Stage run 52704495617 (#249)، Laki runtime preview 52704495589 (#679)، lesson navigation 52704495611 (#9219)، Laki pathway 52704495606 (#4711). Stage log: ١٥ unit testی سەرکەوتوو.
- Per-file audit: ٦٦ source draft و ٦٦ sanitized draft؛ کۆی ١١٧١ هێڵ سڕایەوە، بە دابەشبوونی `answer_heading=69`، `inside_heading_block=477`، `answer_line=156`، `explicit_key_heading=64`، `inside_bold_answer_block=398`، `answer_table=7`. `remainingKeyMarkerCount=0`.
- Artifact #249: ID 18221601540، 1,058,533 bytes، 295 entries، SHA-256 `6168a10558e5c6399418e3ba14b6c74d953acb6a5bdc7bb6b392578df68c9129`. پشکنینی سەربەخۆ: ٦٥ learner Markdown، ٠ answer-labelی ئاشکرا، ٠ سەردێڕی کلیلی، ٠ `correctOption`/grading explanation. Rubricی Course1 Text Composition، ئەرکی C و Rubricی Course1 Lesson06، و Rubricی Course1 Lesson05 پارێزراون.
- Audit: source assessment JSON=49، candidate assessment JSON=0، source answer-key exposure=66، gate=blocked، status=staged_not_deployed، deployment=not_performed، Pages settings=unchanged. PR #705 هێشتا open/Draft و merge نەکراوە؛ هیچ source cleanup، history rewrite، force-push، merge، deployment، Supabase، production DB یان student data نەگۆڕدرا.


## ٨١. جیاکردنەوەی ئەرشیڤی بە مەبەست لە فایلە ونبووەکان (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- پشکنینی Stage #251 دۆزییەوە کە `Course1_Letter_Grapheme_Sound_and_Phoneme_Learner_Draft_2026-12-22.md` بە هۆی نەبوونی لە output، وەک `unlinked_source_draft_count=1` تۆمار دەکرا؛ بەڵام فایلەکە بە سەرەتای `[ئەرشیڤ]` نیشان کراوە و خۆی دەڵێت ناوەڕۆکەکەی لە وانەی یەکگرتووی Course 1 Lesson 01 تێکەڵ کراوە. reader allowlist و course page بە مەبەست ئەم فایلە جیاوازە ڕەت دەکەنەوە.
- Workflow stage چاک کرا: پێش لابردنی ئەم فایلە، ئێستا دڵنیایی دەکاتەوە کە فایلەکە بە `[ئەرشیڤ]` دەست پێ بکات و ناوی وانەی جێگرەوەی Course 1 Lesson 01ی تێدا هەبێت. ڕاپۆرتی security ئێستا `archived_source_draft_excluded_count=1` و `unlinked_active_source_draft_count=0` دەنووسێت؛ هەروەها لە logدا دەڵێت ٦٥ لینک بە تەواوی دەگەنەوە و تەنیا ئەو فایلە ئەرشیڤییە لابراوە.
- لە headی `09099d11eed804f24243844cad1b35c475bda365` هەموو ٤ workflow completed/success بوون: Stage run 52705188303 (#252)، Laki runtime preview 52705188289 (#682)، lesson navigation 52705188282 (#9222)، Laki pathway 52705188275 (#4714). Stage #252: ١٥ unit test، ٦٦ source draft، ٦٥ learner draft، ٠ assessment JSON لە candidate، ٠ remaining key markers.
- Artifact #252: ID 18221033753، 1,058,549 bytes، 295 entries، SHA-256 `709f3ba4116f1495a6b28fd97af3a3433f83ad99035341c0af8ab0b5fcd21b2f`. پشکنینی سەربەخۆ: ٦٥ learner Markdown، فایلە ئەرشیڤییەکە لە outputدا نییە؛ audit بە ڕوونی `archived_source_draft_excluded_count=1` و `unlinked_active_source_draft_count=0` پیشان دەدات.
- هێشتا source assessment JSON=49 و source answer-key exposure=66؛ gate=blocked، status=staged_not_deployed، deployment=not_performed، Pages settings=unchanged. PR #705 open/Draft/unmerged؛ هیچ source cleanup، history rewrite، force-push، merge، deployment، Supabase، production DB یان student data نەگۆڕدرا.


## ٨٢. دووبارە پشکنینی Stage #254 و سنووری پاککردنەوەی ٤٩ assessment (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی `3d682d1eded219a070ccc99245c5e00d912ac7e6` هەموو ٤ workflowی triggerکراو completed/success بوون: Stage #254 (run `52705370321`)، Laki runtime preview #684، lesson navigation #9224 و Laki pathway #4716. Supabase Preview لەم کارەدا جێبەجێ نەکرا.
- Logی Stage #254 دووبارە پشتڕاستی کردەوە: ٦٦ source draft، ٦٦ sanitized copy، ٦٦ فایل بە نیشانەی کلیلی وەڵام لە source، ٠ marker لە sanitized copy، ١١٧١ هێڵی سڕاوە بە هەمان دابەشبوونی §٨٠؛ ٦٥ learner Markdownی پەیوەستکراو، ١ فایل ئەرشیڤیی بە مەبەست لابراو، ٠ فایلی چالاکی ونبوو.
- Candidate هێشتا ٠ assessment JSON هەیە، بەڵام source ٤٩ assessment JSON و source answer-key exposure=66 هەیە؛ `public_draft_answer_key_gate=blocked`، `deployment=not_performed` و Pages settings unchanged. ئەم Stageە تەنیا کۆپییەکی پاککراوەی بۆ artifact دروست دەکات و sourceی گشتی پاک ناکاتەوە.
- پشکنینی dependency بە GitHub code search دەرخستی کە لابردنی ٤٩ JSON بە تەنیا کارێکی سادەی file deletion نییە: `laki/course-content-manifest.json`، `scripts/validate_laki_content_manifest.py`، `scripts/validate_laki_pathway.py`، `scripts/build_laki_runtime_preview.py` و `.github/workflows/live-dashboard-smoke.yml` هێشتا پەیوەندی و ژمارەی ٤٩ assessmentیان چاوەڕوانە. هەروەها فایلەکانی archive بە شێوەی بەڵگەی مێژوویی ناوی assessmentەکان دەهێنن؛ ئەوانە نابێت بە هەڵە وەک پەیوەندیی runtime بگۆڕدرێن.
- بۆیە قۆناغی داهاتوو پێش سڕینەوەی JSONەکان بریتییە لە جیاکردنەوەی manifestی وانەکان لە manifestی assessment، نوێکردنەوەی validator و smoke test بۆ دۆخی «assessment ناچالاک»، و پاشان سڕینەوەی فایلە گشتییەکان لە برانچێکی remediationی جیاواز. هیچ یەکێک لەم گۆڕانکارییانە لەم هەنگاوەدا جێبەجێ نەکرا.
- هیچ source learner draft، assessment JSON، Git history، branchی سەرەکی، force-push، merge، deployment، Pages setting، Supabase، production DB یان student data نەگۆڕدرا. PR #705 هێشتا open/Draft/unmerged ـە.


## ٨٤. پشکنینی PR #708 — پاککردنەوەی سەرچاوەی دەقی فێرخواز (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- PR #708 `security/laki-sanitize-public-learner-drafts-2026-12-30` لەسەر `main` کراوە و Draft ـە؛ headی پشکنراو `fe77e16be2ecfbb020484446c91f114e12300918`، ٦٩ فایل گۆڕدراون: ٦٦ فایل لە `laki/learner-drafts/`، سکریپتی sanitizer، ١٦ regression test، و workflowی Stage. هیچ assessment JSONێک لەم PRەدا نەسڕاوەتەوە.
- پێنج workflowی headی PR #708 completed/success بوون: Stage #270 (run `52710675890`)، Validate Laki content manifest #162، Laki test-only runtime preview #700، lesson navigation #9240، و Laki pathway #4732.
- Logی Stage #270: ١٦ تاقیکردنەوە سەرکەوتوون؛ ٦٦/٦٦ کۆپیی پاککراوی فێرخواز دروست کراون و ٠ answer-key marker لە کۆپییە پاککراوەکان ماوەتەوە. پشکنینی پێش پاککردنەوە ١ فایل بە markerی ڕێکخراوی sanitizer نیشان دا؛ ئەمە بە تەنیا بەڵگەی answer-keyی ماوە نییە و دەبێت لەگەڵ auditی هێڵ بە هێڵ هەڵسەنگێندرێت.
- Artifactی Stage #270: ID `18224221294`، قەبارە 706,514 bytes؛ `source_assessment_json_count=49`، `candidate_assessment_json_count=0`، `deployment=not_performed`، `pages_settings=unchanged`. ئەمە stagingە، نە deployment.
- سنووری گرنگ: ئەم PRە دەقی learner draftەکان لە sourceی branchی خۆیدا پاک دەکاتەوە، بەڵام ٤٩ assessment JSONی گشتی لە کۆگادا هێشتا هەن. بۆیە PR #708 بە تەنیا مەترسیی answer key لە assessment JSONەکان چارەسەر ناکات و scored assessment نابێت چالاک بکرێت.
- پێش merge، پێویستە diffی ٦٦ دەق لە ڕووی پاراستنی پرسیار، هەڵبژاردە، rubric، تێبینیی مامۆستا و سەرچاوەکان بە شێوەی نموونەیی و بە auditی هەموو فایلەکان پشکنرێت؛ هەروەها markerی تاکە فایلەکە لە سەرچاوەدا دەبێت بە پێی هۆکارەکەی class بندی بکرێت. PR #708 هێشتا open/Draft/unmerged ـە.
- هیچ merge، deployment، Pages setting، Supabase، production DB، student data، Git history rewrite یان force-push نەکرا.


## ٨٥. چاککردنی boundaryی rubricی bullet-prefixed لە PR #708 (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- پشکنینی patchی هەموو ٦٦ learner draft دەرخستی کە سەردێڕی boldی دەستپێکراو بە bulletی `-**...` لە یاسای boundaryی sanitizerدا نەناسراوە؛ بۆیە هەندێک rubric و تێبینیی مامۆستا لە ناو بلوکی کلیلی وەڵامدا بە هەڵە لادەچوون. ئەمە regressionێکی ڕاستەقینە بوو و لە تاقیکردنەوەی پێشوودا نەگیرابوو.
- لە PR #708دا `BOLD_SECTION_BOUNDARY` و `BOLD_KEY_HEADING` نوێ کرانەوە بۆ ناسینەوەی سەردێڕی bold کە بە bulletی Markdown دەست پێ دەکات؛ تاقیکردنەوەی نوێش زیاد کرا بۆ پاراستنی rubric و تێبینیی مامۆستا بە شێوازی `-**...` لەگەڵ لابردنی هێڵی وەڵامی نهێنی.
- کۆمیتەکان: sanitizer `7e68011bebe01a6ce79d1740a0184dced3187139`؛ regression test `939892648299d80135ad26eb23cc89013e0e0da4`. Headی PR #708: `939892648299d80135ad26eb23cc89013e0e0da4`.
- لە کاتی تۆمارکردنی ئەم بەشەدا پێنج workflowی نوێ trigger کراون و هێشتا هەموویان کۆتاییان نەهاتووە؛ بۆیە هیچ بانگەشەیەک لەسەر سەرکەوتنیان ناکرێت تا logی کۆتایی بپشکنرێت.
- PR #708 هێشتا open/Draft/unmerged ـە. ٤٩ assessment JSONی گشتی هێشتا لە sourceدا ماونەتەوە؛ gate بەردەوام blocked ـە. هیچ deployment، Pages setting، Supabase، production DB، student data، Git history rewrite یان force-push نەکرا.


## ٨٦. CIی دووبارەی sanitizer دوای چاکسازیی rubric (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە headی PR #708 `939892648299d80135ad26eb23cc89013e0e0da4` هەموو پێنج workflow completed/success بوون: Stage #277 (`52711449429`)، content manifest #164، runtime preview #707، lesson navigation #9247 و Laki pathway #4739.
- Stage #277 تاقیکردنەوەی ١٧/١٧ سەرکەوتوو کرد؛ تاقیکردنەوەی نوێ bullet-prefixed rubric و teacher note بە شێوازی `-**...` پشتڕاست دەکاتەوە. پشکنینی Stage دەڵێت `Source drafts containing configured markers before filtering: 0` و هەموو ٦٦ کۆپیی پاککراو لە markerی ڕێکخراوی answer-key پاکن.
- Candidate هێشتا ٠ assessment JSON هەیە، source هێشتا ٤٩ assessment JSONی گشتی هەیە؛ `status=staged_not_deployed`، `deployment=not_performed`، `pages_settings=unchanged`. Artifact ID `18223808279`، قەبارە 706,514 bytes.
- PR #708 هێشتا open/Draft/unmerged ـە. ئەم سەرکەوتنە CI و stagingە، نەک بڵاوکردنەوە یان داخستنی هەموو مەترسییەکان؛ ٤٩ assessment JSON و raw-reader source path هێشتا پێویستیان بە remediationی جیاواز هەیە. هیچ production DB، Supabase، student data، deployment، Pages settings، history rewrite یان force-push نەگۆڕدرا.


## ٨٧. لابردنی assessment JSONی گشتی و پەیوەندییەکانی (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- PR #711: `security/laki-retire-public-assessments-2026-12-30`، headی پشکنراو `ff482dc2f8793718660361a6a514e07daf69f924`؛ open/Draft/unmerged. ئەم PR ـە گۆڕانکارییەکانی پاککردنەوەی ٦٦ learner draft ـی PR #708یش لەخۆ دەگرێت.
- ٤٩ فایلە `laki/assessments/*.json` لە treeی branch سڕانەوە؛ manifestی کۆرسەکان لە `assessmentFile` پاککرایەوە. validatorی manifest و pathway، runtime preview builder، runtime contract validator، learner-draft readiness audit و security audit نوێکرانەوە تا بە assessment JSONی گشتی پەیوەست نەبن.
- Reader هێشتا ئاگاداریی ناچالاکبوونی تاقیکردنەوەی نمرەدار پیشان دەدات؛ هیچ scoringی browser یان assessmentی نوێ دروست نەکرا. runtime contract بە ئاشکرا دەڵێت public keys retired ـن و server scoring هێشتا پیادە نەکراوە.
- پێنج workflow لە headی پشکنراودا سەرکەوتوون: pathway #4757 (`52714440010`)، manifest #175 (`52714439960`)، navigation #9263 (`52714440064`)، runtime preview #725 (`52714440032`) و Pages staging #293 (`52714439923`).
- Stage #293: ٦٦ کۆپیی learner draft پاککراو لە markerی ڕێکخراوی کلیلی وەڵام پاکن؛ ژمارەی marker لە source پێش filtering = ٠. Source assessment JSON = ٠؛ candidate assessment JSON = ٠. Previewی runtime ٤٩ وانەی source-only دروست دەکات. Artifact ID `18226035355`، قەبارە 706,511 bytes.
- ئەم artifact ـە staging ـە، deployment نییە: `deployment=not_performed` و `pages_settings=unchanged`. Live smoke workflow لەسەر push بۆ main کار دەکات؛ لەم PR ـەدا نەچالاک کراوە، بۆیە HTTP 404ی URLە کۆنەکان هێشتا بە live پشتڕاست نەکراوەتەوە.
- گرنگ: ئەم سڕینەوەیە تەنها treeی ئێستای branch/PR دەگرێتەوە. Git historyی پێشوو، forks، caches و clones پاک نەکراونەتەوە و پاکبوونیان پشتڕاست نەکراوە؛ کلیلی کۆنەکان بە compromised دەمێننەوە و نابێت بۆ scored quiz دووبارە بەکاربهێنرێن.
- هیچ Supabase، production database، student data، Pages setting، deployment، history rewrite یان force-push نەگۆڕدرا.


## ٨٨. پشکنینی گشتیی دەقی فێرخواز و گەیتەکانی کلیلی وەڵام (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە PR #711، هەموو ٦٦ فایلە Markdown ـی `laki/learner-drafts/` بە پشکنینی وشە و نیشانە گشتییەکانی answer key پشکنران؛ هیچ دۆزینەوەیەک لەو پشکنینەدا نەبوو.
- گەیتی security audit فراوان کرایەوە: ئێستا نەک تەنها ٤٩ سەرچاوەی manifest، بەڵکو هەموو فایلە Markdown ـەکانی دایرێکتۆری گشتیی `laki/learner-drafts/` پشکنین دەکات. دوو تاقیکردنەوەی regression زیاد کرا: marker لە دەقی وانەی manifest و marker لە دەقی زیادەی public کە لە manifest نییە، هەردووکیان دەبێت audit بشکێنن.
- یەکەم جێبەجێکردنی تاقیکردنەوە هەڵەی escape لە regex ـەکەی دۆزییەوە؛ چاک کرا. لە headی `5c85296bd4eee7a52061be5e88fa785375d5ac79`، پێنج workflow سەرکەوتوون: pathway #4766، stage #302، navigation #9272، runtime preview #734، manifest #180.
- Stage #302 artifact ID `18225873421`، قەبارە 706,511 bytes؛ ٠ assessment JSON لە source و candidate، ٠ marker لە ٦٦ کۆپیی پاککراو، deployment نەکرا و Pages settings نەگۆڕدرا.
- تێبینیی گرنگ: `main` لە کاتی ئەم پشکنینەدا هێشتا ٤٩ assessment JSONی هەیە، چونکە PR #711 هێشتا Draft و unmerged ـە. ئەم ئەنجامانە تەنها branch/PR ـەکە دەگرنەوە، نەک main یان live site.
- پشکنینی repository API پشتڕاستی کردەوە کە repository گشتییە. لە `main`، دایرێکتۆری `laki/research-drafts/` تەنها یەک فایل هەبوو؛ پشکنینی ئەو فایلە هیچ markerی answer-keyی تێدا نەدۆزییەوە. ئەمە هیچ شتێک لەسەر فایلە کۆنەکانی PR/branch ـەکان یان Git history پاک ناکاتەوە.


## ٨٩. دۆخی ٢١ PR ـی کۆنی assessment و سنووری داخستنیان (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- دۆخی ٢١ PR ـی پێشتر ناسراو لە GitHub دووبارە پشکنرا: #703، #702، #701، #700، #699، #698، #697، #696، #695، #694، #693، #687، #668، #667، #666، #665، #664، #663، #661، #660، #659. هەموویان open و Draft و unmerged ـن.
- ١٩ PR تەنها فایل/فایلەکانی `laki/assessments/*.json` دەگۆڕن؛ دوو PR (#703 و #687) جگە لە assessment JSON، workflow و validator/test filesیش دەگۆڕن. هەموو ئەو path ـانە لە PR #711 ـی ئێستادا هەن و لە چارچێوەی source-only remediation ـەکەدا جێگرەوەیان هەیە.
- داخستنی ئەم PR ـانە کلیلی وەڵام لە branch، commit history، fork یان clone ناسڕێتەوە. بۆیە هیچ PR ـێک لەم قۆناغەدا بە مەبەستی پاککردنەوەی داتا داخراو نییە؛ پاش mergeی PR #711 دەتوانرێت تەنها وەک PRی کۆن و superseded بە پێداچوونەوەی دۆخیان داخراو بکرێن، بەڵام ئەوەش پاککردنەوەی history نییە.
- تا کاتی ئەم پشکنینە، PR #711 هێشتا Draft ـە و `main` هێشتا ٤٩ assessment JSONی هەیە. هیچ یەک لە ٢١ PR ـە کۆنەکە merge نەکراوە یان داخراوە.


## ٩٠. یەکگرتن و پشتڕاستکردنەوەی live بۆ retirementی assessment ـەکان (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- PR #711 لە `main` یەکگرتەوە؛ merge commit: `333984f73cf9fad31883d1b699dedff2fbec5931`. هەموو ٤٩ فایلە public assessment JSON لە treeی ئێستای `main` لابراون و manifest ئیتر `assessmentFile` نادات.
- دوای merge، `Live dashboard smoke check` #381 سەرکەوتوو بوو. لۆگەکە پشتڕاستی کردەوە کە ٤٩ URLی assessment هەریەکەیان HTTP 404 دەگەڕێننەوە؛ پەڕەی Laki reader و dashboard/catalog و ١٢ پەڕەی ڕێنووسی کەڵهوڕی و ٢٠ پەڕەی ڕێزمان HTTP 200 بوون. هەموو live probes passed.
- `Laki reader live smoke` #76 سەرکەوتوو بوو: reader shell و sanitizer باربوون، پەڕەکانی کۆرس هەموو ٢٠ لینکەکانی کۆرسی یەکەم و ٤٥ لینکی کۆرسی دووەم پیشان دا، و چوار raw learner documentی تاقیکراو بە سەرکەوتوویی خوێندرایەوە.
- هەموو هەفت workflowی push بۆ merge commit سەرکەوتوون: navigation #9275، reader smoke #76، manifest #181، runtime preview #737، pathway #4769، protected noindex #2678 و live dashboard smoke #381.
- ٢١ PR ـی کۆنی assessment (#703، #702، #701، #700، #699، #698، #697، #696، #695، #694، #693، #687، #668، #667، #666، #665، #664، #663، #661، #660، #659) هەموویان بە commentی ئاگادارکردنەوە داخراون و بە PR #711 جێگرەوە کران. داخستنیان branch/history پاک ناکاتەوە؛ branch و Git objects هێشتا پێویستیان بە remediationی جیاواز هەیە.
- گەیتی security auditی نوێکراوە هەموو ٦٦ فایلە Markdown ـی `laki/learner-drafts/` دەگرێتەوە و لە CI سەرکەوتوو بوو. هیچ assessmentی نمرەدار چالاک نەکرا؛ scoringی سێرڤەری هێشتا پیادە نەکراوە.
- هیچ Supabase، production database، student data، Pages settings، history rewrite، force-push یان پاککردنەوەی branch نەگۆڕدرا. Live 404 پشتڕاست کراوەتەوە، بەڵام Git history، forks، caches و clones هێشتا پاک نەکراون و پشتڕاستی پاکبوونیان نییە.


## ٩١. ڕوونکردنەوەی پرسیاری بێ‌نمرە و خوێنەری same-origin (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- PR #714 یەکگرتەوە بە commit `bac0b9414d39dc01b134bf3c468a10b05279b879`: دوو پەڕەی کۆرسی Laki ئیتر بانگەشەی «تاقیکردنەوە و کلیلی وەڵام» ناکەن؛ بە ڕوونی دەڵێن ڕاهێنان/پرسیارەکان بێ‌نمرەن و نمرەدان چالاک نییە. pathway validator ئەم disclosure ـە دەپشکنێت و هەروەها بانگەشەی کۆنی کلیلی وەڵام ڕەت دەکاتەوە.
- PR #715 یەکگرتەوە بە commit `387fc9e294ab43cb2269f7c7594d07540d8738e8`: Laki reader و source link ئیتر raw.githubusercontent.com بەکارناهێنن؛ ٦٦ دەقی Markdownی پاککراو لە هەمان originی Pages لە `laki/learner-drafts/` بار دەکرێن.
- Stage #306 artifact ID `18227016233`، قەبارە 1,064,399 bytes: ٦٦ دەقی پاککراو + reader؛ source assessment JSON = ٠، candidate assessment JSON = ٠، configured key markers لە ٦٦ کۆپی = ٠. Stage deployment نەکرد و Pages settings نەگۆڕی.
- دوای merge، هەموو ٦ workflowی push بۆ commitی #715 سەرکەوتوون: navigation #9281، pathway #4775، Laki reader live smoke #78، runtime preview #743، live dashboard smoke #382، noindex #2680.
- Laki reader live smoke #78 پشتڕاستی کردەوە کە reader و sanitizer باربوون، ٢٠ + ٤٥ لینکی کۆرس هەبوون و چوار فایلە نموونەییەکەی learner draft لە same-origin بە سەرکەوتوویی خوێندرانەوە.
- Live dashboard smoke #382 هەموو ٤٩ URLی assessment بە HTTP 404 پشتڕاست کردەوە؛ reader و dashboard/catalog، ١٢ پەڕەی ڕێنووسی کەڵهوڕی و ٢٠ پەڕەی ڕێزمان بە HTTP 200 بوون؛ «All live probes passed».
- PR #710 و #712 بە comment داخراون: same-origin/stageی #710 لە #715 جێگرەوە کرا؛ ٤٩ JSONی #712 هەرچەندە ٢٤٤ پرسیاری بێ‌نمرە و بێ answer-key fieldیان هەبوو، بەڵام بڵاوکردنەوەیان دەگەڕاندەوە بۆ ٤٩ public JSON endpoint و لەگەڵ zero-public-JSON policy ناکۆک بوو. ئەو بانکە JSON ـانە merge نەکران؛ branch/historyیان نەسڕدراوەتەوە.
- دۆخی پڕۆژە: PR #711، #714 و #715 merge کراون؛ #708، #710، #712 و ٢١ PR ـی کۆنی assessment داخراون. PR #704 و #705 هێشتا کراوەن و لەم هەنگاوەدا نەmerge کراون.
- هێشتا هیچ scored assessment ـێک چالاک نییە و server-side scoring پیادە نەکراوە. Git history، forks، caches و clones پاک نەکراون؛ هیچ Supabase، production database، student data، Pages settings، history rewrite یان force-push نەگۆڕدرا.


## ٩٢. پاککردنەوەی ناوەڕۆکی learner preview و پاشکۆی ڕێڕەوی Course 2 (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- PR #713 یەکگرتەوە بە commit `240c7c3891bfcbe0b396e543cf625ce674176436`: sanitizer پێش renderکردنی HTMLی preview جێبەجێ دەکرێت؛ source-to-preview fidelity audit ئێستا سەرچاوەی پاککراو بەراورد دەکات؛ publication-security audit دەق و ساختاری HTMLی فێرخواز دەپشکنێت و هەر دۆزینەوەی answer-key text/structure ڕەت دەکاتەوە.
- CI بۆ merge commitی #713 هەموو ٤ workflowی push سەرکەوتوون: noindex #2683، navigation #9285، runtime preview #747 و pathway #4779. Preview artifact #747 ID `18227608098`، قەبارە 307,257 bytes؛ ٤٩ preview، ٠ public assessment JSON، ٠ structural answer-key leak و `scoredQuizSafeToDeploy=false`. Git history exposure هێشتا `not_purged_or_verified` ـە.
- PR #717 یەکگرتەوە بە commit `e042b00dc57fbe34fe497154d7a263cc7d436359`: ژمارەی `learnerHtmlAnswerKeyTextLeakCount` لە پوختەی چاپکراوی security audit بۆ CI log زیاد کرا، بۆ ئەوەی دۆخی پشکنینی دەقی HTMLیش لەگەڵ structural leak بە ڕوونی ڕاپۆرت بکرێت. هەموو سێ CIی PR پێش merge سەرکەوتوون: runtime preview، pathway و navigation.
- PR #654 یەکگرتەوە بە commit `389f69a2e48a7ef9ecc7569165c040b09131df73`: پاشکۆی ڕێڕەوی ٤٠ ڕەشنووسی Course 2 و crosswalkی ٢٤ بابەتی پێشنیارکراو پارێزرا؛ بە ڕوونی جیاوازیی ڕەشنووس، بابەتی پێشنیارکراو و سیلابسی پەسەندکراو ڕوون دەکاتەوە. پێنج workflowی push سەرکەوتوون، لەوانە Live dashboard smoke #385.
- Live dashboard smoke run #385 لە دوای mergeی #654 سەرکەوتوو بوو؛ لەگەڵ CIی navigation، pathway، noindex و runtime preview.
- PR #144 داخرا بەهۆی ٩ فایلەی teacher/research key لە diff ـەکەی؛ هیچ‌کامیان لە treeی `main` نەبوون. داخستنی PR دیفی گشتی و branch/historyی ئەو PR ناسڕێتەوە.
- PR #148 داخرا چونکە وەشانی کۆنی دوو پەڕەی کۆرس بوو و دەیتوانی چاکسازییە نوێکانی main، بە تایبەتی disclosureی بێ‌نمرە، لەناوببات. PR #704، #705، #707 و #709یش بەهۆی جێگرەوەبوون بە #711/#715/#716 داخراون.
- PR #151 هێشتا Draft ـە و بە کۆمێنتی پشکنین ڕاگیراوە: ٩٨ فایل لە `laki/research-drafts/` هەیە و پێویستی بە پۆلێنکردنی تەواوی ناوەڕۆک، جیاکردنەوەی teacher-preparation لە learner-safe و پشکنینی مافی سەرچاوە هەیە؛ هیچ‌کامیان merge نەکراون.
- هیچ scored assessment ـێک چالاک نەکراوە؛ server-side scoring هێشتا پیادە نەکراوە. هیچ production DB/Supabase/student data، Pages settings، branch deletion، history rewrite یان force-push نەگۆڕدرا.


## ٩٣. پشکنینی ٩٨ فایلەی PR #151 و دۆزینەوەی کلیلی وەڵامی تاقیکردنەوەی وشەسازی (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- هەموو ٩٨ فایلەی گۆڕدراوی PR #151 لە branch ـی `docs/laki-harsin-corpus-audit-clean-2026-12-19` یەک بە یەک خوێندرایەوە؛ پشکنینەکە تەنها بە ناوی فایل یان sample سنوردار نەبوو.
- دوو ڕەشنووسی وانەی وشەسازی کلیلی وەڵامی ئاشکرایان هەبوو: `Harsini_Word_Formation_Learner_Draft_v0_1.md` و `Harsini_Word_Formation_Lesson_Draft_v4_11.md`. هەر یەکەیان پێنج پرسیاری تاقیکردنەوەی هەبوو؛ بۆ چوار پرسیار وەڵامی A/B نووسراوە و بۆ پرسیاری پێنجەم وەڵامی ڕێنمایی هەیە. فایلەی QA ـیش بوونی quizی پێنج‌پرسیاری و answer key پشتڕاست دەکاتەوە.
- چەند فایلێکی teacher-preparation تەنها ئاماژەیان بە ئامادەکردنی answer key لە داهاتوودا کردووە؛ ئەمە بە مانای بوونی کلیلی ئامادەی وەڵام نییە و لە ڕاپۆرتدا لە کلیلی ڕاستەقینە جیا کراوەتەوە.
- تۆماری source cross-check دەڵێت مۆنۆگرافەکە CC BY 4.0 ـە، بەڵام quotation و figure لە مۆڵەتەکە دەرکراون. بۆیە پێش بڵاوکردنەوەی هەر ڕەشنووسێک، پشکنینی جیاوازیی quotation/figure و مافی بڵاوکردنەوەی ناوەڕۆکی وەرگیراو پێویستە.
- PR #151 داخرا بۆ ڕێگریکردن لە mergeی هەڵە؛ هیچ‌کامی لە ٩٨ فایلەکە بۆ `main` نەچوون. داخستنەکە دیف، branch، commit، cache، fork یان clone ناسڕێتەوە.
- هیچ branch deletion، history rewrite، force-push، Pages setting، Supabase یان production DB گۆڕدراوە نییە.


## ٩٤. لابردنی کلیلی کورتکراوی تاقیکردنەوە لە سەرچاوە و پاشکۆی گشتی (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- پشکنینی وردی source draft ـەکانی کۆرسی دووەمی Laki دەرخستی ١٠ فایل، وانەکانی ٢١–٣٠، هێڵی کورتکراوی وەڵامی تاقیکردنەوەیان هەبوو؛ وەک زنجیرەی ژمارە و هەڵبژاردەی تاقیکردنەوە. ئەو هێڵانە لە سەرچاوە گشتییەکان لابران، بەڵام پرسیار و هەڵبژاردە فێرکارییەکان پارێزران.
- ١٠ پاشکۆی source-crosscheck بۆ وانەکانی ٨، ١٧، ١٨، ١٩، ٢٣، ٢٤، ٢٥، ٢٧، ٢٨ و ٢٩ پشکنران و ژمارەی هەڵبژاردە/کلیلەوەڵامی ڕاستەوخۆیان لێ لابرا؛ تەنیا ئەنجامی گشتیی پشکنین پارێزرا. هەروەها لە پاشکۆی وانەی ٨، هێڵێکی ڕاستەوخۆی «وەڵامی هەڵە» لابرا.
- sanitizer نوێ کراوەتەوە بۆ ناسینەوەی زنجیرەی وەڵامی کورتکراو بە ژمارەی کوردی/لاتینی و شێوەی `Qn=letter`; publication audit ئێستا سەرچاوەی learner و هەموو Markdown ـەکانی `laki/archive/` پشکنین دەکات.
- تاقیکردنەوەی regression زیاد کرا بۆ compact key، شێوازی ژمارە-پرسیار/هەڵبژاردە و دۆزینەوەی کلیلی وەڵام لە پاشکۆی گشتی. PR #718 یەکگرتەوە بە commit `04a442d80284ead98c0793ffcbce43eb85120451`؛ هەموو پێنج CIی PR و هەموو هەشت workflowی push سەرکەوتوون. Live dashboard smoke #52724720133 هەموو ٤٩ assessment URL ـی کۆن بە HTTP 404 پشتڕاست کردەوە؛ Laki reader smoke #52724720169 خوێندنەوەی reader و learner source ـی same-origin پشتڕاست کردەوە. Pages build/deployment #52724718239 سەرکەوتوو بوو. ئەمانە بەڵگەی deploymentی site ـن، نەک چالاکبوونی scoring.
- هیچ scored assessment چالاک نەکرا؛ هیچ production DB/Supabase، Pages settings، student data، credential، branch deletion، history rewrite یان force-push نەگۆڕدرا.


## ٩٥. پشکنینی PR ـە کراوەکانی Laki و داخستنی دیفی هەڵگری کلیلی وەڵام (#596) — ٣٠ی کانوونی یەکەمی ٢٠٢٦

- دوای mergeی #718، inventoryی PR ـە کراوەکانی Laki پشکنرا. PR #596 دوو فایل دەگۆڕی؛ پاشکۆی source-crosscheck ـەکەی پێنج کلیلەوەڵامی assessment بە ژمارەی هەڵبژاردە و نیشانەی ڕاست/هەڵەی ئاشکرا تۆمار کردبوو. ئەو زانیارییانە بۆ ئەرشیفی گشتی گونجاو نین.
- PR #596 بە کۆمێنتی security داخرا، merged نەکرا؛ دیفی گشتی و branch/commit ـەکانی هێشتا هەن و داخستنەکە ئەوان ناسڕێتەوە. دەقی وانەی learner لە main جیاوازە و هیچ‌کام لە answer key ـەکانی دیفەکە بۆ main نەچوون.
- پشکنینی PR #98 و #111 لە فایلەکانی research appendix ـدا هیچ نیشانەی کلیلی وەڵام/assessment key نەدۆزییەوە؛ هەردووکیان Draft و unmerged دەمێننەوە. PR #706 (activation audit)یش Draft ـە و پشکنینی دیفەکە هیچ answer-key value ـی تێدا نەبوو؛ PR #653 (Course 1 pathway archive)یش کلیلی وەڵامی تێدا نییە و unmerged دەمێنێتەوە.
- PR #719 لە inventoryی کراوەکاندا وەک پێشنیاری هاوشێوەی #718 دەرکەوت؛ دوای mergeی #718 داخرا و merge نەکرا. PR #718 خۆی جێگرەوەی پاککراو و یەکگرتووە.
- هیچ branch deletion، history rewrite، force-push، Pages setting، Supabase یان production DB گۆڕدراوە نییە؛ مەترسیی historical refs/forks/caches/clones هێشتا چارەسەر نەکراوە.


## ٩٦. زیادکردنی regression test بۆ وەڵامی ڕاست/هەڵە لە پاشکۆی گشتی — PR #720 (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- لە دوای mergeی #718، تاقیکردنەوەیەکی زیادە زیاد کرا کە شێوازی ژمارەدار وەک 1. Claim — ڕاست و 2. Claim — هەڵە لە Markdown ـی پاشکۆی گشتی وەک نیشانەی کلیلی وەڵام بناسێتەوە و publication audit ڕەتیکاتەوە.
- PR #719 بەهۆی ئەوەی branch ـە کۆنەکە مێژووی pre-squashی PR #718ی لەگەڵ خۆی هێنا و ٣١ فایل وەک diffی دووبارە پیشان دەدا، بەبێ merge داخرا. branch نەسڕایەوە و هیچ history rewrite نەکرا.
- بۆ ئەوەی دیفەکە تەنیا تاقیکردنەوە بێت، branchێکی نوێ لە main دروست کرا؛ PR #720 تەنیا یەک فایل و یەک test زیاد کرد. سێ checkی CIی PR (validate، preview-adapter، validate-laki-pathway) سەرکەوتوون؛ Supabase Preview لە PR ـەکەدا skipped بوو.
- PR #720 بە squash merge کرا: 7d90b74b4cbaa3860470fbba1457e129ee32e989. دوای merge، build، pathway، navigation، noindex و preview-adapter سەرکەوتوون؛ deployment job cancelled بوو و هیچ deploymentێکی نوێ لەم PR ـەوە ئەنجام نەدرا. Supabase Preview لە پشکنینی دوای mergeدا هێشتا pending بوو لە کاتی تۆمارکردنی ئەم پاشکۆیە.
- ئەم گۆڕانکارییە تەنیا regression coverage ـە؛ هیچ وانە، learner source، scoring/runtime، Pages settings، Supabase/production DB، student data، credential یان Git history نەگۆڕدرا. Scored assessment هەروا ناچالاکە.

## ٩٤. چاککردنی کەلێنی پشکنینی compact answer key و بەڵگەی live — PR #718 (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- پشکنینی ورد دەرخستی کە هەندێک کلیلی وەڵام بە شێوەی compact لە دەقی گشتی ماونەتەوە: ١٠ ڕەشنووسی فێرخواز لە Course 2، وانەکانی ٢١–٣٠، کۆتایی هەر وانەیەکدا پوختەی پێنج وەڵامی تاقیکردنەوەیان هەبوو. ئەم شێوازە لە پشکنینی پێشووی marker-based نەدۆزرابووەوە.
- ١٢ پاشکۆی source-crosscheck (وانەکانی ٨–١٠، ١٧–١٩، ٢٣–٢٥ و ٢٧–٢٩) و ٤ تۆماری پەیوەندیداری inventory/closeout/consolidated/appendixیش هەندێک ژمارەی هەڵبژاردە یان دۆخی ڕاست/هەڵەیان تۆمار کردبوو. PR #718 ئەم بەهایانەی لابرد، بەڵام پرسیار، هەڵبژاردە و ناوەڕۆکی فێرکاریی پەیوەندیداری پاراست.
- Sanitizer ئێستا پوختەی ژمارەدار بە ژمارەی کوردی/لاتینی، qN=letter و دۆخی ڕاست/هەڵە دەناسێتەوە و لە learner copy دەیسڕێتەوە. Publication audit هەموو ٦٦ learner draft، سەرچاوە بە manifest ـەوە بەستراوەکان، هەموو ٤٩ فایلە Markdown ـی laki/archive/ و HTMLی preview پشکنین دەکات.
- PR #718 یەکگرتەوە بە commit 04a442d80284ead98c0793ffcbce43eb85120451. هەموو ٧ workflowی دوای merge سەرکەوتوون: pathway #4807، runtime preview #775، navigation #9313، manifest #198، noindex #2694، Laki reader smoke #79 و live dashboard smoke #391.
- Runtime preview artifact 18230710140، قەبارە 306,994 bytes: ٤٩ preview، ٠ public assessment JSON، ٠ structural/text answer-key leak و scoredQuizSafeToDeploy=false. Artifact ـەکە تەنیا بۆ پشکنینی CI ـە؛ چالاککردن یان deploymentی scored assessment نییە.
- Live dashboard smoke #391: dashboard، student-dashboard، learning، lesson catalog، Laki reader، هەموو ١٢ پەڕەی ڕێنووسی کەڵهوڕی و هەموو ٢٠ پەڕەی ڕێزمانی کەڵهوڕی HTTP 200 بوون؛ هەموو ٤٩ URLی assessmentی کۆن HTTP 404 بوون. Reader smoke #79، ٢٠ بەستەری Course 1 و ٤٥ بەستەری Course 2 و چوار نموونەی learner document لە same-origin پشتڕاست کردەوە.
- PR #719 داخرا چونکە هەمان کار لە #718 پێشتر یەکگرتبوو و branch ـەکەی لە بنەمایەکی کۆن و جیاوازەوە هاتبوو؛ branch و مێژووی هیچ‌کام نەسڕدرایەوە.
- مێژووی Git، fork، cache و clone هێشتا پاک نەکراونەتەوە و پشتڕاست نەکراون؛ هیچ force-push/history rewrite، scored assessment activation، Supabase، production DB یان داتای قوتابی نەگۆڕدرا.


## ٩٧. تۆماری exposureی مێژوویی لە PR #144 و پاراستنی branch ـی کۆن (٣٠ی کانوونی یەکمی ٢٠٢٦)

- PR #144 «Activate the Avasin Laki academic pathway» داخراو و merge نەکراوە؛ پشکنینی diffی ئەم PR ـە دەرخستی کە branch ـەکە هێشتا هەندێک بەڵگەی teacher/research assessment و کلیلی وەڵامی تێدایە.
- نموونەی پشتڕاستکراو لە headی PR: Harsini_Word_Formation_Assessment_Bank_v1_0_2026-12-09.md، کە هێڵەکانی «وەڵامی ڕاست» و کلیلی Q13–Q18ی تێدایە؛ هەروەها دوو فایلی Course2_Laki_PronominalClitics_Assessment_TeacherKey بە ناونیشانی TeacherKey لە هەمان branch هەن.
- سێ path ـی دیاریکراوی سەرەوە بە جیا لە main هەڵپشکنران و هەموویان 404 بوون؛ بۆیە ئەو فایلانە لەو path ـانەدا لە main نیین. ئەمە بەڵگەی پاکبوونەوەی تەواوی مێژووی Git، branch، fork، cache یان clone نییە.
- تێبینیی پاراستن لە گفتوگۆی PR #144 زیاد کرا؛ PR هەروا closed/unmerged دەمێنێتەوە. هیچ فایلێک لە branch ـە کۆنەکە نەسڕدرایەوە و هیچ history rewrite، force-push یان branch deletion نەکرا.
- PR #596یش بەهۆی archiveی هەڵگری کلیلی وەڵامی assessment داخرا؛ تێبینیی ئاسایش لە گفتوگۆی ئەو PR ـە تۆمار کرا. ئەم داخستنەکانە تەنیا ڕێگری لە mergeی هەڵە دەکەن، نەک لە دەستگەیشتنی مێژوویی.


## ٩٨. چاککردنی detector بۆ کلیلی ڕاست/هەڵە لە دەقی چەند‌هێڵی — PR #721 (٣٠ی کانوونی یەکەمی ٢٠٢٦)

- پشکنینی کۆد دەرخستی کە regexی هێڵی ژمارەدار/ڕاست-هەڵە لە پشکنینی دەقی تەواوی پاشکۆدا بە multiline mode نەبوو؛ بۆیە هێڵی کلیلی وەڵام کە لە دوای heading دەهات، لە auditی سەرچاوەدا دەیتوانی لە پشکنین دەربچێت.
- detectorی sanitizer و public marker audit بە multiline matching نوێ کرانەوە؛ تاقیکردنەوەی sanitizer زیاد کرا بۆ لابردنی هێڵەکانی ڕاست/هەڵە لە ناو دەقی چەند‌هێڵی، و تاقیکردنەوەی publication audit گۆڕدرا بۆ ئەوەی heading پێش هێڵەکانی کلیلی وەڵام دابنرێت.
- PR #721 تەنیا سێ فایل گۆڕی: sanitizer و دوو فایلەکەی regression tests. چوار checkی پەیوەندیداری PR (validate، preview-adapter، validate-laki-pathway، stage) سەرکەوتوون؛ Supabase Preview لە PR ـەکەدا skipped بوو.
- PR #721 بە squash merge کرا: 0d0f663273a60cb73d17f15539b5aaa173775251. دوای merge، build، validate، pathway، preview-adapter و noindex سەرکەوتوون؛ GitHub Pages deploy jobیش success بوو. Live dashboard smoke #52726872851 سەرکەوتوو بوو: dashboard، learning، catalog، هەموو ١٢ پەڕەی ڕێنووسی کەڵهوڕی و هەموو ٢٠ پەڕەی ڕێزمانی کەڵهوڕی HTTP 200 بوون؛ هەموو ٤٩ assessment URL ـی کۆن HTTP 404 بوون. Supabase Preview check دواتر failed بوو؛ لەم پشکنینەدا هیچ migration، SQL، production DB یان داتای خوێندکار دەستکاری نەکرا و هۆکاری ئەو check ـە لەم تۆمارەدا پشتڕاست نەکراوەتەوە.
- ئەم چاکسازییە تەنیا detector و تاقیکردنەوەکانی ئاسایش بەهێز دەکات؛ هیچ learner content، scoring/runtime، Pages settings، Supabase/production DB، student data، credential یان Git history نەگۆڕدرا. deploymentی GitHub Pages لە runی پەیوەندیداردا success بوو و live smoke ڕێڕەوە گشتییەکان پشتڕاست کردەوە؛ ئەمە بەڵگەی چالاکبوونی scoring یان Laki runtime نییە.
