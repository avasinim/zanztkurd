# پێش‌پشکنینی چالاککردنی لەکی و جیاوازیی مایگرەیشن

**بەروار:** ٣١ی کانوونی یەکەمی ٢٠٢٦  
**لقی کار:** `audit/laki-course1-topic20-24-review-2026-12-30`  
**شێواز:** تەنیا خوێندنەوەی Supabase و GitHub؛ هیچ migration یان نووسینێک لە داتابەیسدا نەکرا.

## ١. دۆخی دوو ژینگەی Supabase

| پێوانە | Production | Test |
|---|---:|---:|
| Course rows | 7 | 7 |
| lesson_content rows | 139 | 65 |
| enrollments | 14 | 1 |
| lesson_progress | 64 | 5 |
| Laki course rows | 0 | 0 |
| Laki lesson_content rows | 0 | 0 |
| Laki enrollments | 0 | 0 |
| Laki progress rows | 0 | 0 |
| Migration records | 67 | 41 |
| Branch statusی ڕاپۆرتکراو | `MIGRATIONS_FAILED` | `FUNCTIONS_DEPLOYED` |

**تێبینی گرنگ:** ئەم status ـانە لە metadataی Supabase `list_branches` ـەوە وەرگیراون. Production بە `MIGRATIONS_FAILED` نیشان دراوە؛ پێویستە هۆکاری ئەو دۆخە پشکنین بکرێت پێش هەر deployment یان migrationی نوێ. لە Test ـدا `FUNCTIONS_DEPLOYED` تۆمار کراوە. ئەم status ـە بە تەنیا بڕیاری تەواوی ئامادەیی داتابەیس نییە.

## ٢. نوێترین مایگرەیشنە تۆمارکراوەکان

- Production: `20261230140400 activate_kelhuri_orthography_12_progress`
- Test: `20261230135316 add_kelhuri_orthography_12_progress`

دوو مایگرەیشنەکە ناو و versionی جیاوازیان هەیە، وەک لە لیستی ڕاستەوخۆی مایگرەیشنەکاندا دەرکەوت. Production یەک مایگرەیشن زیاتر لە ژمارەی پێشوو هەیە؛ لەگەڵ دۆخی `MIGRATIONS_FAILED` ئەمە دەبێتە گەیتێکی پێش‌دەستپێکردن.

## ٣. هەڵسەنگاندنی مایگرەیشنی Kelhuri

فایلی repository بۆ `20261230140400`:
- Course IDی `kelhuri-orthography-12` تۆمار دەکات.
- `complete_lesson` بە `CREATE OR REPLACE` دەگۆڕێت.
- lesson key ـەکانی `kelhuri-orthography-lesson-01.html` تا `-12.html` زیاد دەکات.
- grantی `authenticated, service_role` دەدات.

ئەمە بەڵگەیە کە هەر migrationێکی نوێ بۆ لەکی نابێت تەنیا caseێک زیاد بکات و بە شێوەیەکی سادە کۆپی بکرێتەوە؛ دەبێت exact function definitionی Production و هەموو branch ـەکانی کورسە پێشووەکان بپارێزێت. هەروەها پێویستە بزانرێت بۆچی Test migration version و ناوەکەی لە Production جیاوازە.

## ٤. بڕیاری گەیت

**NO-GO بۆ migration و deployment لە ئێستادا.**

هۆکارەکان:
1. دۆخی Production metadata `MIGRATIONS_FAILED` ـە.
2. ٦٧ migrationی Production بەرامبەر ٤١ migrationی Test هەیە.
3. هیچ course/content/enrollment/progressی لەکی لە هیچ‌کام نییە.
4. مانیفێستی لەکی هێشتا draft/inventory-only ـە و runtime ID ـەکان null ـن.
5. Course 1 پێویستی بە بڕیاری ڕوون لەسەر تەواوی syllabus هەیە؛ Course 2 پێویستی بە پەسەندکردنی source/provenance هەیە.
6. Migrationی کۆپی‌کراوە یان reconstructed نابێت وەک migrationی ڕەسەن جێبەجێ بکرێت.

## ٥. کارەکانی پێش هەر migration

- لە Supabase Dashboard / logs، هۆکاری `MIGRATIONS_FAILED` لە Production دیاری بکرێت؛ بێ ئەوە هیچ migrationێکی نوێ مەخە.
- schema-only exportی نوێی Production و Test وەربگیرێت و constraints/indexes/grants/RLS/triggers هاوتا بکرێن.
- migration history و version collision ـە کۆنەکان بە بەڵگەی ڕەسەن چارەسەر بکرێن؛ migration repair، reset، replay یان db push بۆ شاراوەکردنی drift بەکارمەهێنرێت.
- لە ژینگەیەکی جیاواز و isolated، بە synthetic users تاقیکردنەوەی ١٤ حاڵەتەکەی `Laki_Runtime_Migration_Design_and_Test_Contract_2026-12-31.md` جێبەجێ بکرێت.
- تەنیا دوای review و پەسەندی جیاواز، migrationی staging بنووسرێت و جێبەجێ بکرێت؛ Production هەڵسەنگاندن و پەسەندی جیاوازی دەوێت.

## ٦. پاراستنی داتا

- هیچ insert/update/delete نەکرا.
- هیچ migration، branch، reset، enrollment، progress، content seed یان function deployment نەکرا.
- هیچ Pages deployment یان گۆڕانکاری لە `main` نەکرا.

## بەڵگەی پەیوەندیدار

- `laki/archive/Laki_Live_Runtime_Authorization_Recheck_2026-12-31.md`
- `laki/archive/Laki_Migration_Recovery_and_Schema_Provenance_Handoff_2026-12-31.md`
- `laki/archive/Laki_Runtime_Migration_Design_and_Test_Contract_2026-12-31.md`

گردەکۆ و کۆکردنەوە: سابیر ژاکاو
