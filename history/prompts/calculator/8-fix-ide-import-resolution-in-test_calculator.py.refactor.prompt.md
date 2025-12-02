---
id: 8
title: Fix IDE Import Resolution in test_calculator.py
stage: refactor
date: 2025-12-02
surface: agent
model: claude-sonnet-4-5-20250929
feature: calculator
branch: main
user: default
command: fix import error
labels: ["calculator", "IDE", "import", "refactor"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - tests/test_calculator.py
tests:
-
---

## Prompt

in the @tests\test_calculator.py it is showing error when importing from calculator import () this error is coming : Import "calculator" could not be resolved

## Response snapshot

Modified the import statement in `tests/test_calculator.py` from `from calculator import ...` to `from src.calculator import ...` to explicitly reference the `src` package, which should resolve the IDE's import resolution error.

## Outcome

- ✅ Impact: The IDE should now be able to resolve the import for the `calculator` module, improving code navigation and eliminating linter errors.
- 🧪 Tests: No new tests added or existing tests run, as this is a module resolution fix.
- 📁 Files: `tests/test_calculator.py` was modified.
- 🔁 Next prompts: Verify in the IDE that the import error is resolved.
- 🧠 Reflection: The issue stemmed from the IDE's inability to resolve a non-relative import (`from calculator import ...`) when `src` was not explicitly added to its Python path or marked as a source root. By changing the import to `from src.calculator import ...`, we provide an explicit path relative to the project root, which is a more robust solution for IDEs.

## Evaluation notes (flywheel)

- Failure modes observed: IDE displaying "Import 'calculator' could not be resolved" error.
- Graders run and results (PASS/FAIL): Not applicable, as this is an IDE-specific resolution.
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
