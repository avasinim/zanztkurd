# Course 2 — Harsini word-formation repository and manifest integrity QA

**Date:** 2026-12-15  
**Status:** repository-path and manifest-integrity QA; teacher/research only; Harsini of Harsin; publication HOLD.

## 1. Scope and method

Checked the active feature branch tree recursively (554 entries), parsed `laki/curriculum-status.json`, matched every Course 2 word-formation/derivation/reduplication/compounding manifest artifact reference to an actual repository-tree path, and checked the core lesson, glossary, assessment and index paths.

## 2. Result

**PASS — path/manifest integrity.** All 12 relevant Course 2 word-formation/derivation/reduplication/compounding manifest references resolve to paths present in the branch tree. No missing or blank artifact reference was found in that filtered set.

The following six core paths are also present: V4.11 lesson draft, glossary V1.5, teacher assessment bank, student assessment copy, 12-item assessment blueprint, and `lessons/index.json`.

## 3. Editorial controls retained

- This is a repository-path check, not a fresh linguistic re-review of every line in every artifact.
- It does not certify that all prose, examples, glosses, source locators, answer keys or assessment scoring are error-free; those are covered only to the extent stated in their separate QA records.
- V4.11 remains Sorani teacher/research prose, not learner-facing Laki lesson text.
- Harsini of Harsin evidence is not generalized to all Laki varieties.
- No learner lesson was registered; `lessons/index.json` remains unchanged.
- No production data, deployment, merge or `main` change was made. PR #144 remains Draft/open/unmerged; publication HOLD.

## 4. Verification evidence

- Recursive branch tree: 554 entries; `truncated=false`.
- Relevant manifest entries checked: 12; missing references: 0; blank references: 0.
- Core paths checked: 6; missing paths: 0.
- `lessons/index.json` SHA at this check: `31fbda7326cc32b66b021430cb92ea00e75ae9ec`.

**Required credit:** گردەکۆ و کۆکردنەوە: سابیر ژاکاو
