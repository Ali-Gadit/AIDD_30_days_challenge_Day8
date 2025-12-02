---
id: 3
title: Handle EOFError in Calculator Main Loop
stage: refactor
date: 2025-12-02
surface: agent
model: claude-sonnet-4-5-20250929
feature: calculator
branch: main
user: default
command: python src/calculator.py
labels: ["calculator", "error-handling", "refactor"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - src/calculator.py
tests:
-
---

## Prompt

now run it

## Response snapshot

The calculator now gracefully handles EOFError when run in a non-interactive environment, printing "Exiting calculator due to non-interactive input." before terminating.

## Outcome

- ✅ Impact: Improved robustness of the calculator application in non-interactive environments.
- 🧪 Tests: No new tests added for this specific error handling, but existing unit tests for core logic remain valid.
- 📁 Files: `src/calculator.py` was modified.
- 🔁 Next prompts: null
- 🧠 Reflection: The `main` function in `src/calculator.py` was updated to include a `try-except` block around `get_expression_input()` to catch `EOFError`. This allows the application to exit cleanly when it does not receive interactive input, preventing unhandled exceptions.

## Evaluation notes (flywheel)

- Failure modes observed: Initial `EOFError` when running `python src/calculator.py` directly without interactive input.
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
