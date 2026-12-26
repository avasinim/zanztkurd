# Kelhuri progress sequence — implementation clarification
Date: 2026-12-26
Branch: `feat/kelhuri-student-progress-test`
Test project: `zanztkurd-kurmanji-test`

## Direct implementation finding
The private function `private.complete_lesson_impl(text,text)` explicitly maps the Kelhuri course to the ordered keys `lesson-01.html` through `lesson-20.html`. For a non-owner learner, completion of lesson N (where N > 1) is rejected with `PREVIOUS_LESSON_REQUIRED` unless the preceding lesson prefix is already complete. The function also requires an authenticated user, verified email or phone (unless site owner), and an active/completed enrollment. It writes only the authenticated user's own progress row and marks the enrollment completed after the course's 20 lesson keys are recorded.

## Important distinction
The current lesson HTML pages are static public pages. The progress script adds an authenticated progress panel and the completion RPC enforces sequence when a learner records completion, but the HTML lesson content itself is not access-gated by enrollment. Therefore do not describe lesson 2 as inaccessible to an unenrolled learner or as technically locked in the browser. The verified control is ordered completion recording, not content access restriction.

## Still unverified
No dedicated test learner has been used to exercise enrollment, lesson-01 completion, attempted lesson-02 completion before lesson-01, and successful lesson-02 completion afterwards. The SQL function definition supports the expected rule, but that is not an end-to-end browser test. No production change is authorized or made.
