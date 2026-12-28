# پاشکۆی ڕاستەوخۆکردنی بەستەرەکانی کۆرسی کەڵهوڕ لە کاتەلۆگ — 2026-12-28

## کێشەی دۆزراوە
- لە `lessons/catalog.html` هەردوو کۆرسی کەڵهوڕ لە ناو `#southChoices` بوون؛ ئەم بەشە لە دۆخی سەرەتادا `hidden` بوو و تەنها دوای هەڵبژاردنی REGION 03 دەردەکەوت.
- پەڕەی `learning.html` هەردوو کۆرسی بە ناوی خۆیان و ژمارەی وانەی ١٢ و ٢٠ پیشان دەدا، بەڵام کاتەلۆگی گشتی بەستەری ڕاستەوخۆی ئاشکرای نەبوو.
- crawler ـی وێبی گشتی هێشتا وەشانی کۆنی ناونیشانی «DIALECT 01 کەڵهوڕ» پیشان دەدا؛ بەڵگەی artifact و HTML ـی main لەگەڵ ئەو snapshot ـە یەکسان نەبوون.

## چارەسەر
- PR #375 یەکخرایەوە؛ merge commit: `e48fcaca3ce23c8b6393a21f6a5f382785a88f5a`.
- دوو کارتی ڕاستەوخۆ و هەمیشە دیار زیاد کران لە سەرەوەی هەڵبژاردنی بازنەکان:
  - COURSE 01 — ڕێنووسی باوی کەڵهوڕی، ١٢ وانە، `../kelhuri-orthography.html`.
  - COURSE 02 — ڕێزمان و مۆرفۆلۆژی کەڵهوڕی، ٢٠ وانە، `../courses/kelhuri-grammar/index.html`.
- هەڵبژاردنی ناوخۆی REGION 03 و بەستەرەکانی هەر کۆرس وەک خۆیان پارێزران.
- `scripts/validate_lesson_catalog.py` بەهێز کرا؛ ئێستا بوونی یەک بەستەری ڕاستەوخۆ، ناونیشانی دروست و ژمارەی وانە بۆ هەردوو کۆرس پشکنێت.

## CI و بڵاوکردنەوە
- PR checks: `Validate academic lesson catalog`, `Validate lesson navigation`, `Validate Avasin Laki pathway integration`, `Validate Kurmanji course package` — هەموویان success.
- Pages run: `52239346135` — build و deploy هەردوو success.
- Pages artifact: `18026897545`; لە artifact ـی دابەزێنراودا هەردوو کارتی ڕاستەوخۆ، ناونیشان، ژمارەی وانە و href ـەکان بە شێوەی دروست پشکنران.
- Live dashboard smoke check `52239347029` لە کاتی نووسینی ئەم پاشکۆیەدا هێشتا in_progress بوو؛ دۆخی کۆتایییەکەی لە تۆماری Actions دەپشکنرێت.

## سنوور
- snapshot ـی crawler بۆ کاتەلۆگی گشتی دوای deploy ـی نوێ هێشتا ناونیشانی کۆنی پیشان دەدا؛ بەهۆی سنووری پشکنینی browser ـی گرافیکی، ئەمە بە تاقیکردنەوەی browser ـی پاک و cache-bypass پشتڕاست نەکراوەتەوە.
- artifact و deploy success بەڵگەی بڵاوکردنەوەی وەشانی نوێن، بەڵام بە تەنها بەڵگەی ئەوە نین کە هەموو browser ـەکان cache ـی کۆنیان لابردووە.
- هیچ گۆڕانکارییەک لە ناوەڕۆکی وانە، ژمارەی کۆرسە پێنجە سەرەکییەکان، production Supabase، migration، داتای قوتابی، secret یان production setting نەکرا.
