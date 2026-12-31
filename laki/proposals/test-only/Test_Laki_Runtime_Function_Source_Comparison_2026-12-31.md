# Test Laki Runtime Delta — Live Function Source Comparison — 2026-12-31

Status: **read-only source comparison; proposal not applied**.

Compared the current live Test definitions with the proposed SQL in `laki/proposals/test-only/laki_test_runtime_function_delta_2026-12-31.sql.proposed`.

## Functions compared

| Function | Live Test mode | Proposal mode | Result |
|---|---|---|---|
| `private.complete_lesson_impl(text,text)` | SECURITY DEFINER | SECURITY DEFINER | Existing function body matches after removing only the two proposed Laki branches and the two Laki completion-count IDs. |
| `public.can_read_lesson_content(text,text)` | SECURITY INVOKER | SECURITY INVOKER | Existing function body matches after removing only the two proposed Laki branches. |
| `public.complete_lesson(text,text)` | SECURITY INVOKER wrapper | Not replaced | Proposal only checks that the wrapper exists and remains INVOKER; it does not recreate or replace it. |

The comparison normalized whitespace and the final function terminator. After removing the proposed Laki-only branches, the remaining function bodies matched exactly:
- `private.complete_lesson_impl`: 5,682 normalized characters in both.
- `public.can_read_lesson_content`: 2,456 normalized characters in both.

## What this establishes

- The proposed Test delta does not silently rewrite the existing completion or reader logic beyond adding the two Laki course branches and adding the Laki IDs to the existing ordered-completion counting list.
- The Test helper remains SECURITY DEFINER; the public wrapper and reader remain SECURITY INVOKER.
- The preflight/postflight checks still require the audited security modes.
- The known Test reader-gate omission for `kelhuri-orthography-12` remains unchanged; the proposal does not bundle that unrelated discrepancy.

## Owner-bypass semantics

The live reader function returns true for site owners before it builds or validates the course lesson-key order. The acceptance matrix was corrected to reflect that behavior. The Laki proposal intentionally does not change this existing global owner bypass. Decide separately whether owner access should be tightened; do not bundle a broad authorization change into this Laki-only patch.

## Still not validated

- SQL has not been executed in a transaction or applied to Test.
- No synthetic learner acceptance test has run.
- No course or lesson-content rows have been imported.
- This comparison does not resolve migration provenance or the duplicate local migration timestamp.
- No Production definition was changed or proposed by this comparison.

## Next safe gate

Reconcile migration provenance and the duplicate local timestamp first. Then review and convert the proposal into a uniquely versioned Test migration, apply only to Test, and run the 20-case acceptance matrix with synthetic Test-only accounts.
