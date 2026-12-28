# Appendix — Kelhuri public route verification (2026-12-28)

## Scope

This appendix records read-only public-site checks of the two Kelhuri courses and the dashboard route. It does not certify authenticated enrollment, saved progress, production database behavior, or full linguistic correctness.

## Public entry points checked

- Learning pathway: https://avasinim.github.io/zanztkurd/learning.html
  - Displays the Kelhuri orthography course as 12 lessons.
  - Displays the Kelhuri grammar/morphology course as 20 lessons, with Sorani instructional text.
  - The page itself explicitly says that full live verification of enrollment and learner progress with a student account remains outstanding.
- Course catalog: https://avasinim.github.io/zanztkurd/lessons/catalog.html
  - Live browser/source verification confirms direct-link cards for both Kelhuri courses.
  - The catalog displays the orthography course as 12 lessons and grammar/morphology as 20 lessons.
  - The earlier crawler extraction discrepancy was resolved by the post-deployment live HTTP assertions; it was not evidence of a missing live card.
- Orthography course index: https://avasinim.github.io/zanztkurd/kelhuri-orthography.html
  - Opened from the learning pathway.
  - Shows the 12-lesson plan.
- Orthography lesson 01: https://avasinim.github.io/zanztkurd/kelhuri-orthography-lesson-01.html
  - Opened from the course index; lesson title and 1-of-12 indicator visible.
- Orthography lesson 12: https://avasinim.github.io/zanztkurd/kelhuri-orthography-lesson-12.html
  - Opened from the course index; lesson title and 12-of-12 indicator visible.
- Grammar course index: https://avasinim.github.io/zanztkurd/courses/kelhuri-grammar/index.html
  - Opened from the learning pathway; lists 20 lessons.
- Grammar lesson 01: https://avasinim.github.io/zanztkurd/courses/kelhuri-grammar/lesson-01.html
  - Opened from the index; title, lesson content, and next/previous navigation visible.
- Grammar lesson 20: https://avasinim.github.io/zanztkurd/courses/kelhuri-grammar/lesson-20.html
  - Opened from the index; title, consolidation content, source notes, and course navigation visible.

## Dashboard route verification

The dashboard response mismatch investigation was resolved by PR #402, squash-merged as `d31f5ad70f060613e00ad55655b4664e20f2f4d0`.

- Chromium browser smoke on the live Pages site passed: [run 52245688494](https://github.com/avasinim/zanztkurd/actions/runs/52245688494).
  - Legacy `dashboard.html` redirects to `student-dashboard.html`.
  - Query string and hash are preserved.
  - An unauthenticated visitor follows the expected sign-in redirect with `next=student-dashboard.html`.
  - The no-JavaScript fallback link is present.
  - The test reported `failures: []`.
- Post-merge live HTTP smoke passed: [run 52245688431](https://github.com/avasinim/zanztkurd/actions/runs/52245688431).
  - Waited for Pages deployment and then checked HTTP 200 plus content assertions.
  - Covered dashboard routes, learning page, catalog, grammar index, all 12 orthography lesson pages, all 20 grammar lesson pages, required CSS/JS assets, and sampled Laki reader/assessment resources.
  - The job concluded with `All live probes passed`.
- Tracking issue [#163](https://github.com/avasinim/zanztkurd/issues/163) was closed as completed after both post-merge checks passed.

## Verification boundary

- These were public, read-only HTTP/browser checks. No student login or enrollment action was performed.
- The checks do not prove authenticated learner enrollment or progress persistence.
- No production Supabase/database, migrations, student records, credentials, or production settings were changed.


## Post-#412 live verification — 2026-12-28

After PR #412 corrected the affirmative third-person plural Perfect form in Laki Course 2 Lesson 28, two additional live Pages smoke workflows passed on main commit `1ff854e550162bc3f508fcf377a082a66d8568f1`:

- [Laki reader live smoke — run 52246812290](https://github.com/avasinim/zanztkurd/actions/runs/52246812290) passed.
  - The deployed reader shell included the pinned Marked and DOMPurify versions, the sanitization call, and the proposed/supplementary file allow-list patterns.
  - The two live Laki course pages exposed all 20 Course 1 and 45 Course 2 reader links.
  - Four representative learner source documents were fetched from the public main-branch raw URLs and their expected headings were present.
- [Live dashboard smoke — run 52246812182](https://github.com/avasinim/zanztkurd/actions/runs/52246812182) passed.
  - The workflow checked HTTP 200 and content assertions across the dashboard routes, learning page, catalog, Kelhuri grammar index and 20 lessons, Kelhuri orthography index and 12 lessons, required CSS/JS assets, and the listed Laki reader/assessment resources.
  - The job concluded with `All live probes passed`.

These results establish that the checked public routes and resources were served successfully at the time of the runs. They still do not verify a signed-in student's enrollment or persistent progress. No production database, student records, credentials, or production settings were modified.


## Post-#425 live verification — 2026-12-28

After PR #425 clarified that optional page/audio review for Laki Course 2 Lesson 37 is future research QA, not a publication prerequisite or mandatory Harsini speaker approval, the post-merge public-site checks completed successfully on main commit `0217b01430f28fe70aea164f5d1714a16297dec6`:

- [Laki reader live smoke — run 52247993787](https://github.com/avasinim/zanztkurd/actions/runs/52247993787) passed.
  - The deployed reader shell contained the pinned Marked and DOMPurify versions, the sanitization call, and the proposed/supplementary file allow-list patterns.
  - The two live Laki course pages exposed all 20 Course 1 and 45 Course 2 reader links.
  - Four representative learner source documents were fetched from the public main-branch raw URLs and their expected headings were present.
- [Live dashboard/public resource probe — run 52247993805](https://github.com/avasinim/zanztkurd/actions/runs/52247993805) passed.
  - The probe checked the published dashboard and learning routes and a broad set of public course and assessment resources, including Laki Course 2 assessment JSON files.
  - Every checked resource returned HTTP 200; the job concluded with `All live probes passed`.

These are public, read-only deployment checks. They do not establish signed-in student enrollment or persistent progress. No production database, migrations, student records, credentials, or production settings were changed.
