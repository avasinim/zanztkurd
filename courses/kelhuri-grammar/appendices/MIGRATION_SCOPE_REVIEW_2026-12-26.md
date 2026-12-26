# Migration scope review

Date: 2026-12-26

The first integration migration inserts the Kelhuri course and replaces shared `public.can_read_lesson_content(text,text)` and `public.complete_lesson(text,text)` functions. The second moves the completion implementation into `private`, creates a public wrapper, adjusts function permissions and changes the shared content-read function to SECURITY INVOKER.

These are shared interfaces, not Kelhuri-only database changes. Their effects on existing courses and clients require review before any production execution. Do not copy test project configuration into main. No production SQL was run as part of this review.
