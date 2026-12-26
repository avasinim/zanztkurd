# Kelhuri grammar course — activation and live verification
Date: 2026-12-26

## Confirmed in the repository

- Main commit: `bb2b54c2e915108da4a3f47c16d14078c2246e85`.
- Canonical course catalog: `courses/kelhuri-grammar/index.html`. The previous `draft-index.html` remains in place as a compatibility route; the Avasin landing page, Learning catalog, and student dashboard now point to the canonical index.
- All 20 lesson HTML files were checked from `main`: 20/20 include `supabase-config.js` and `kelhuri-progress.js`; all have a `main` landmark; none is marked `noindex`.
- The lesson progress client uses course ID `kelhuri-grammar-20`, lesson keys `lesson-01.html` through `lesson-20.html`, and the `lesson_progress` table with the `complete_lesson` RPC.
- The student dashboard includes the 20-lesson card, enrollment action, and progress display. The landing page's previous statement that enrollment and Supabase progress were inactive was replaced with an accurate explanation: tracking is available to authenticated, verified, enrolled learners.
- The release validator now checks the active student workflow and canonical `index.html` route.

## Confirmed in production Supabase

- Course row `kelhuri-grammar-20` exists with 20 lessons.
- `enrollments` and `lesson_progress` tables exist with RLS enabled.
- Read policies limit learners to their own enrollment/progress records; owner policies remain separate.
- `enroll_in_course` and `complete_lesson` support the Kelhuri course and its 20 lesson keys.
- At the time of this check, no enrollment or lesson-progress rows existed for this course. No learner data was inserted, updated, or deleted.

## CI evidence

For commit `bb2b54c2e915108da4a3f47c16d14078c2246e85`, these push workflows completed successfully:
- Check Kelhuri student release — run `51952144267`, including HTML parser regression tests and release gate.
- Validate lesson navigation — run `51952144249`.
- Validate Avasin Laki pathway integration — run `51952144281`.
- Enforce public lesson SEO — run `51952144279`.

## Live-site verification and remaining blockers

- The public dashboard was reachable and displayed the Kelhuri 20-lesson course card and enrollment button.
- Following its live course link still opened the old `draft-index.html` route. This is evidence that the latest canonical-link and landing-page changes were not yet visible in the fetched live page at verification time. The public Pages deployment state could not be read through the available GitHub connection; no Pages deployment workflow file exists in the repository's `.github/workflows` directory.
- A real authenticated learner end-to-end test has not been run. In particular, enrollment via `enroll_in_course` and lesson completion via `complete_lesson` still need a signed-in, verified learner session to verify the complete browser-to-database flow.
- Therefore: the repository and production database contain the activation implementation, and CI passes; full live deployment and end-to-end learner operation are **not yet independently confirmed**.

No production data for students was modified during this work.

## Pages deployment confirmation (2026-12-26)

A later lookup of the commit's `dynamic` event found the GitHub-managed `pages build and deployment` run:
- Run: `51952266325`
- Deployed commit / Pages build version: `68c0930e909f513205f893325ba5ea515ba72f0e`
- Build job: success; uploaded `github-pages` artifact `17914190046`.
- Deploy job: success; GitHub reported Pages deployment success and environment URL `https://avasinim.github.io/zanztkurd/`.
- The build log explicitly lists `courses/kelhuri-grammar/index.html`, `dashboard.html`, and this appendix in the uploaded site artifact.

The independent web crawler continued to return an older dashboard rendering with the old `draft-index.html` link after the deployment reported success. Therefore the GitHub Pages deployment itself is confirmed, but the crawler's fetched HTML has not yet reflected the new page. This is recorded as a remaining cache/served-content verification discrepancy, not as a failed deployment.


## Avasin lesson-design alignment (2026-12-26)

The user identified that the 20 active lesson pages did not yet match the Avasin Academy lesson design. The lesson presentation was then unified across all 20 pages.

- Shared stylesheet: `courses/kelhuri-grammar/kelhuri-lesson.css`.
- Shared visual tokens now follow the current homepage's academic palette: charcoal `#202824`, forest green `#29473d`, copper `#b38a58` / `#d3ab75`, and warm off-white `#f4f2ec`.
- Each lesson now uses the academy's current header identity: circular A mark, “ئەکادێمیای ئاڤاشین”, and the “ACADEMIC · LANGUAGE PLATFORM” subtitle.
- Desktop navigation and a working mobile menu use the same site destinations and responsive menu behavior.
- All 20 pages retain one shared previous / lesson-list / next navigation. The first lesson disables previous navigation; the twentieth identifies the end of the course.
- Repository source audit after the updates: 20/20 pages load the shared stylesheet, contain the academy brand header, contain the responsive menu button and toggle handler, have exactly one lesson navigation block, and retain the lesson title frame. Neighbor links and edge conditions were checked.
- The latest relevant lesson-header commit is `57e83a1f687aadfb4fb3597c63268d89965eb760`; shared design stylesheet commit is `182443fa2d2438114c60c68c805314c3b5f16cc2`.
- For the latest header commit, all these push checks completed successfully: public lesson SEO (run `51953715828`), Kelhuri research package (run `51953715917`), lesson navigation (run `51953715956`), Avasin Laki pathway (run `51953715882`), and student release check (run `51953715907`).
- GitHub Pages run `51953714778` completed with build, status report, and deploy jobs all successful. The public website URL is `https://avasinim.github.io/zanztkurd/`.
- An independent fetch of the live lesson HTML and CSS through the available web reader was attempted but the host returned “URL not accessible via this tool”. Thus Pages deployment is confirmed; direct visual rendering in a browser is still not independently confirmed by this tool. No student records were modified.


## Course catalog alignment and final navigation audit (2026-12-26)

- The canonical course catalog `courses/kelhuri-grammar/index.html` was also brought into the same shared Avasin header, identity, responsive menu, and `kelhuri-lesson.css` stylesheet. It contains exactly 20 unique lesson links, from `lesson-01.html` through `lesson-20.html`.
- Final source audit of the 20 lesson pages confirms: 20/20 shared stylesheet references; 20/20 Avasin identity headers; 20/20 responsive menu controls and handlers; exactly one lesson-navigation block per page; no legacy duplicate navigation; correct previous, catalog, and next hrefs for all lessons, including first/last lesson boundaries.
- Catalog update commit: `2ca27f61290bf882e2365c89ee66fa6305e5f350`.
- GitHub Pages deployment run for that catalog update: `51953905142`; build, report-build-status, and deploy jobs all completed successfully.
- The source and deployment checks do not substitute for visual inspection in a real browser. The available web reader still cannot retrieve the public lesson HTML, so the final visual appearance remains subject to a browser-side check.


## Course catalog stylesheet cleanup (2026-12-26)

- A follow-up source inspection found that the catalog page still contained a legacy inline style block alongside the shared Avasin lesson stylesheet, plus literal escaped newline text in the stylesheet markup.
- Removed the obsolete inline style block and normalized the stylesheet links to separate HTML lines. The catalog now relies on the shared `kelhuri-lesson.css` design rules, matching the 20 lesson pages.
- Post-change source checks: shared stylesheet reference present; no legacy inline `<style>` block; no literal `\\n` text; Avasin header and mobile menu retained; exactly 20 lesson links retained.
- Cleanup commit: `9c3e1e44a67735725f16e6929da641c44db249fb`.
- GitHub Pages workflow run `51954088438`: build, report-build-status, and deploy jobs all completed successfully. The deployment job explicitly succeeded.
- This confirms the Pages deployment workflow, but does not replace visual inspection in a real browser. No learner/student records were changed.


## Learning-page activation status wording (2026-12-26)

- The Learning page contained an outdated statement that enrollment and progress tracking were not active. Source inspection of `dashboard.html` confirms a dedicated Kelhuri card, course ID `kelhuri-grammar-20`, a 20-lesson progress display, an enrollment control, and calls to `enroll_in_course` / `lesson_progress`.
- The wording was corrected to state that the enrollment/progress interface is implemented in the student dashboard, while a complete live authenticated learner test remains outstanding. This avoids claiming end-to-end activation without evidence.
- Learning page wording commit: `88b707e4eaca3c3af7d83cb1c54a61fc7fd2a730`.
- No account was used, no student data was changed, and no production database mutation was performed.


## Post-deployment public crawler check (2026-12-26)

- Pages run `51954204910` for the archived Learning-page wording update completed successfully: build, report-build-status, and deploy all succeeded.
- A subsequent public crawler fetch of `https://avasinim.github.io/zanztkurd/learning.html` still returned the previous wording that enrollment/progress tracking was not active, despite the repository source containing the corrected wording and the Pages deployment reporting success.
- This is a served-content/cache discrepancy. The current evidence confirms the source update and successful deployment workflow, but the crawler response has not yet converged. The Kelhuri catalog URL also remains inaccessible to this web reader, so independent browser rendering is not confirmed.


## Authenticated learner-progress release accuracy and integration audit (2026-12-26)

- A wording audit found that the public Kelhuri landing page described enrollment/progress tracking as fully active, while the actual authenticated end-to-end learner flow had not yet been tested. Corrected the statement: the controls and code path are implemented, but live learner verification remains outstanding.
- Audited all 20 lesson pages: 20/20 load both `supabase-config.js` and `kelhuri-progress.js`, and 20/20 contain a `main` landmark.
- Confirmed the lesson progress client uses course ID `kelhuri-grammar-20`, queries `lesson_progress`, and records completion through `complete_lesson`. The dashboard maps the same course ID to 20 lessons and invokes the enrollment/progress paths.
- Strengthened `scripts/validate_kelhuri_student_release.py` so CI now checks the authenticated progress client scripts on every lesson page, the dashboard's enrollment/progress integration, the course ID and completion RPC in the progress client, and honest disclosure that live learner verification is pending.
- Relevant commits: landing wording `5aed79f4fd3cdb2c3faa0dafa1ff2a8d2d5db1c5`; stronger release validator `0cdbda7cdb0588aad033e14229060345e5cb47ef`.
- Release workflow run `51954459456`: 4 HTML parser regression tests passed; the strengthened active-mode release validator passed; workflow conclusion success.
- Pages build for validator commit: run `51954457675`; build succeeded, deployment was still in progress at the time of this note.
- This remains a source/CI verification only. No signed-in learner session was used; no enrollment, lesson-progress, Supabase production, or student records were modified.

## Pages artifact and served-content discrepancy — follow-up (2026-12-26)

- Rechecked the latest Pages run available for the current work: run `51954517264`.
- Its build, report-build-status, and deploy jobs all completed with `success`.
- The build job log confirms that it checked out branch `main` at commit `34ed406b2caa6163e1365617514f3e156c6ebeeb` and uploaded the repository root as the Pages artifact.
- The Pages artifact is `github-pages`, artifact ID `17914886169`, size 9,519,252 bytes; it was created at 2026-12-26 13:29:32 UTC.
- A fresh public crawler read of `learning.html` still returned the old inactive-status sentence, while the repository's `learning.html` source and the Pages build checkout contain the newer status wording and canonical Kelhuri course link.
- The public crawler also cannot retrieve the Kelhuri catalog URL. Thus the build artifact and deployment job are verified, but the externally served HTML response still disagrees with the source. This remains an unresolved delivery/cache/CDN or serving-path discrepancy; no cause is asserted without response headers or browser/network evidence.
- No changes were made to production Supabase, learner accounts, or learner records during this follow-up.

## Latest Pages run and public-page recheck (2026-12-26)

- The documentation commit `acf5b826e6e59cc6d1888e9b876823ba9ddf9a29` triggered Pages run `51954737398`; a fresh Actions API read reports the run completed successfully.
- The same commit's Kelhuri student-release check `51954739552` and Kelhuri research-package validation `51954739576` both completed successfully.
- Current `main` source for `learning.html` contains the corrected, cautious wording: enrollment/progress controls for the 20 lessons are in the student dashboard, while full live authenticated verification remains pending. It links to the canonical `courses/kelhuri-grammar/index.html`.
- A fresh public crawler read of `learning.html` still displays the older sentence claiming enrollment/progress tracking is inactive. The dashboard crawler read, however, shows the Kelhuri grammar course card, its 20-lesson progress display, and an enrollment button. The crawler cannot retrieve the course catalog URL.
- This strengthens the diagnosis that the public crawler's Learning-page representation is stale or inconsistent with the current source; it does not establish whether an ordinary user's browser receives the same response. Browser-side network/response inspection remains necessary to determine the actual served bytes and cache headers.
- No live learner login or database mutation was performed; full end-to-end enrollment and lesson-completion behavior remains unverified.


## تۆماری پاشکۆی یەکگرتووی دیزاین و پەنێڵ — ٢٦-١٢-٢٠٢٦

وردەکاریی هاوڕەنگکردنی ٢٠ وانە، گۆڕانکارییەکانی PR #155 تا #160، ڕێڕەوی نوێی پەنێڵ، ڕیدایرێکتی `dashboard.html`، پشکنینەکانی CI و سنووری پشتڕاستکردنەوەی دیپلۆی لە پاشکۆی جیاوازدا تۆمار کراون: [APPENDIX-2026-12-26-REPOSITORY-WORK-CLOSEOUT.md](./APPENDIX-2026-12-26-REPOSITORY-WORK-CLOSEOUT.md).

کۆمیتی کۆتایی `main`: `248fb7eee666b970ed1ac4b8990dea62965397dd`. Pages run `51960164146` سەرکەوتووە (build، report-build-status و deploy). تاقیکردنەوەی هەژماری قوتابی و پشتڕاستکردنەوەی responseی ناونیشانی کۆن لە browser/networkدا هێشتا کراوە دەمێننەوە؛ هیچ داتای قوتابی یان Supabaseی بەرهەمهێنان دەستکاری نەکراوە.
