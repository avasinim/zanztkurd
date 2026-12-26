# Release diff inventory

Date: 2026-12-26

Direct GitHub comparison of `main` and `feat/kelhuri-student-progress-test` returned 60 commits ahead and 0 behind. Changed paths include 20 lesson HTML files, dashboard, progress JavaScript, release validator and workflow, two Supabase migrations, shared Supabase configuration and six audit/archive documents.

The shared configuration must be excluded from a production release branch. Both database migrations require explicit production approval and review before execution. The branch comparison is a source inventory only; it does not prove browser behavior or live deployment. No merge or production migration was performed.
