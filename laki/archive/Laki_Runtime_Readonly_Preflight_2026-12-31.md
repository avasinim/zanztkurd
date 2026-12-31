# پشکنینی تەنیا-خوێندنەوەی Runtime ـی کۆرسەکانی لەکی

**بەروار:** ٢٠٢٦-١٢-٣١  
**برانچ:** `docs/laki-course1-2-pathways-current-main-2026-12-31`  
**سنوور:** پشکنینی repository و Supabase ـی Production/Test؛ هیچ نووسین یان migration جێبەجێ نەکرا.

## ١. ئەوەی لە repository پشتڕاست کراوەتەوە

- `script.js` لە `main` ـی ئێستا route ـی `laki-course-1` و `laki-course-2` دەناسێت، ٩ و ٤٠ کلیلی وانە دروست دەکات، و پەڕەکان بە protected lesson target هەژمار دەکات.
- `laki/runtime-integration-candidate.json` هێشتا `proposal_only_not_active` ـە؛ ID ـەکان candidate ـن و `laki/course-content-manifest.json` هێشتا `content_inventory_only_not_runtime_activation` ـە.
- پێڕستی سەرچاوەکان ٤٩ ڕەشنووسی Markdown ـە (٩ + ٤٠) و هیچ runtimeCourseId/runtimeLessonKey ـێک تۆمار نەکراوە.
- workflow ـی `Validate Laki test-only runtime preview` لە PR ـی ئەم برانچەدا سەرکەوتووە. ئەو workflow ـە preview ـی ٤٩ ناوەڕۆک و protected shell دروست دەکات؛ تۆماری runtime یان نووسینی DB ناکات.
- تاقیکردنەوەی ڕێڕەوی هەردوو کۆرس و workflow ـەکانی manifest، navigation، integration و staged Pages هەموویان لە commit ـی `f7000afa44961f8a21f4fd64bc3a0df85f3f6129` سەرکەوتوون.

## ٢. دۆخی ڕاستەوخۆی Supabase

پڕۆژەکان:
- Production: `hjpmorabqdhuchpnowiw`
- Test: `juwsjljbdwyncicybwoq`

### Migration inventory
| پڕۆژە | ژمارەی migration | دوا migration | هیچ migration ـی Laki؟ |
|---|---:|---|---|
| Production | 66 | `20261230140400 activate_kelhuri_orthography_12_progress` | نەخێر |
| Test | 39 | `20261230135316 add_kelhuri_orthography_12_progress` | نەخێر |

ئەم ژمارانە لە لیستی live ـی migration ـەکان وەرگیراون؛ جیاوازیی ژمارە بە تەنیا بەڵگەی شکستی sync نییە.

### Course registry و content/progress
لە هەردوو پڕۆژەدا `public.courses` تەنیا ئەم ٧ ID ـەی تێدایە:
`kelhuri-grammar-20`, `kelhuri-orthography-12`, `kurmanji-course-1`, `kurmanji-course-2`, `kurmanji-dengnasi-27`, `orthography-kurdik`, `phonetics-phonology-kurdik`.

- هیچ `laki-course-1` یان `laki-course-2` لە registry ـدا نییە.
- هیچ row ـێکی Laki لە `public.lesson_content`، `public.enrollments` یان `public.lesson_progress` نەدۆزرایەوە.
- هەموو خشتە پشکنراوەکانی `public` لە هەردوو پڕۆژەدا RLS ـیان چالاکە؛ ئەمە بە تەنیا بەڵگەی دروستی policy ـەکان نییە.

## ٣. RPC و پاراستنی دەستگەیشتن

### Production
- `public.can_read_lesson_content(text,text)`: `SECURITY DEFINER`، `search_path = ''`، `anon EXECUTE = false`، `authenticated EXECUTE = true`.
- `public.complete_lesson(text,text)`: `SECURITY DEFINER`، `search_path = ''`، `anon EXECUTE = false`، `authenticated EXECUTE = true`.
- هیچ‌کام `laki-course-1` یان `laki-course-2` ناناسن.

### Test
- `public.can_read_lesson_content` و `public.complete_lesson` هەردووکیان `SECURITY INVOKER` ـن.
- `complete_lesson` بانگی `private.complete_lesson_impl` دەکات؛ ئەو helper ـە `SECURITY DEFINER` ـە، `authenticated EXECUTE = true` و `anon EXECUTE = false`.
- schema ـی `private` بۆ `authenticated` usage هەیە، بۆ `anon` نییە. لیستی schema ـە exposed ـەکانی Data API لە Dashboard ـەوە لەم پشکنینەدا پشتڕاست نەکراوەتەوە.
- RPC ـەکانیش هیچ Laki ID ـێک ناناسن.

### Advisor
- Production: ١١ ئاگاداریی function ـی `SECURITY DEFINER` کە `authenticated` دەتوانێت بانگیان بکات؛ ١ ئاگاداریی Leaked Password Protection.
- Test: ٧ ئاگاداریی هاوشێوە؛ ١ ئاگاداریی Leaked Password Protection.
- ئەم ئاگادارییانە بە تەنیا بەڵگەی exploit نیین؛ بەڵام پێویستە پێش فراوانکردنی RPC ـەکان هەر function ـێک بە جیاوازی لە ڕووی authorization و exposed schema بپشکنرێت.

## ٤. دەرئەنجامی فنی

- Route ـی frontend بۆ Laki ئێستا لە `script.js` هەیە، بەڵام ئەمە بە مانای توانای backend نییە.
- Loader ـی ناوەڕۆک `public.lesson_content` دەخوێنێتەوە و gate ـی دەستگەیشتن `can_read_lesson_content` بانگ دەکات؛ completion ـیش `complete_lesson` بانگ دەکات.
- چونکە هیچ course/content row ـی Laki نییە و هەردوو RPC ـەکە Laki ناناسن، پەڕەی protected لە runtime ـی live بە دروستی کار ناکات، تەنانەت ئەگەر route ـی frontend بناسرێت.
- لە Production، دوو RPC ـی سەرەکی `SECURITY DEFINER` ـن؛ لە Test wrapper ـەکان `SECURITY INVOKER` ـن و helper ـێکی ناوخۆیی `SECURITY DEFINER` هەیە. نابێت بە بێ پشکنینی جیاوازییەکان migration ـێکی یەکسان بۆ هەردوو پڕۆژە جێبەجێ بکرێت.

## ٥. پێشنیاری کارەکانی پێش migration

١. schema-only snapshot و provenance ـی migration ـەکانی Production و Test وەربگیرێت و جیاوازییەکان بە دڵنیایی reconcile بکرێنەوە.  
٢. contract ـی course IDs و lesson keys لەگەڵ ٤٩ فایلە سەرچاوەکان قەفل بکرێت.  
٣. migration ـی تاقیکردنەوە بە policy ـی enrollment، sequential progression، owner bypass و verification ـی user identity تەنیا لە Test ئامادە و پشکنین بکرێت.  
٤. RPC ـی خوێندنەوە و تەواوکردن لە هەردوو پڕۆژەدا بە authorization matrix تاقی بکرێنەوە؛ لەوانەش non-enrolled، unauthenticated، unverified، enrolled، sequential و owner.  
٥. Data API exposed-schema settings لە Dashboard پشتڕاست بکرێنەوە.  
٦. تەنیا دوای CI و staging end-to-end، داوای پەسەندی جیاواز بۆ Production migration و Pages deployment بکرێت.

## ٦. نەکردنەکان

هیچ migration، SQL write، course registration، lesson content import، enrollment، progress، profile، assessment، merge، یان production deployment لەم پشکنینەدا ئەنجام نەدرا. ئەم پاشکۆیە readiness audit ـە، نە activation approval.


## ٧. جیاوازییەکی پێشووی gate بۆ کەڵهوڕی
لە هەردوو پڕۆژەدا `complete_lesson` ناسنامەی `kelhuri-orthography-12` لە زنجیرەی وانەکاندا دەناسێت، بەڵام `can_read_lesson_content` ئەم ID ـە لە زنجیرەی خوێندنەوەدا نییە. ئەمە کێشەی Laki نییە و لەم پشکنینەدا چاک نەکرا؛ بەڵام پێش ئەوەی کۆرسێکی نوێ زیاد بکرێت، دەبێت ئەم جیاوازییە و دۆخی ناوەڕۆکی ئەو کۆرسە بە جیاوازی هەڵسەنگێندرێت.
