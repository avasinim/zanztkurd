# Main versus test integration boundary

Date: 2026-12-26

Direct source inspection of main found no Kelhuri progress or Supabase script references in lessons 01, 10 and 20. The test branch contains all three required script references in all 20 lessons (see LESSON_SCRIPT_COVERAGE_2026-12-26.md). The main configuration does not contain the test project identifier. Therefore the test integration is not deployed to main. Production enrollment and progress tracking cannot be claimed active.

Release must retain production configuration and separately validate production database compatibility before merging integration changes. No production changes were made.
