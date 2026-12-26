# Test coverage boundary

Date: 2026-12-26

The student release workflow runs `python -m unittest discover -s scripts -p 'test_kelhuri_student_html.py'` and `python scripts/validate_kelhuri_student_release.py`. The release validator checks HTML landmarks, language metadata, navigation, dashboard controls and required integration tokens. The inspected workflow does not run a browser automation suite or an authenticated Supabase enrollment/completion scenario.

A successful workflow therefore validates static release structure, not end-to-end enrollment, ordered completion, persistence after reload or isolation between two learner accounts. These remain unverified. No workflow execution or production change was performed for this note.
