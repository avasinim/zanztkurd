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
