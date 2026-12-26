# Coverage of student progress scripts

Date: 2026-12-26

All 20 learner HTML files were inspected on the test integration branch. Each contains references to the Supabase JavaScript client, the shared Supabase configuration and the Kelhuri progress script. The first and twentieth lessons explicitly use `../../supabase-config.js?v=20261226-kelhuri-progress` and `kelhuri-progress.js?v=20261226-1`.

The shared progress script identifies the course as `kelhuri-grammar-20`. The branch configuration contains the test project identifier. These checks confirm script inclusion, not successful browser execution, authentication or enrollment. Production was not changed.
