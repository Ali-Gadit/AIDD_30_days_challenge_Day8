---
id: 5
title: Fix Regex PatternError in is_valid_expression
stage: refactor
date: 2025-12-02
surface: agent
model: claude-sonnet-4-5-20250929
feature: calculator
branch: main
user: default
command: echo "2 + 3 * 4" | python src/calculator.py
labels: ["calculator", "bug", "regex"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - src/calculator.py
tests:
  - test_is_valid_expression_operator_near_parentheses
---

## Prompt

run the calculator

## Response snapshot

Encountered an `re.PatternError` in `is_valid_expression` when running the calculator with piped input. The error "missing ), unterminated subpattern at position 2" indicates an issue with escaping the opening parenthesis in the regular expression `r"\\([*/+-]"`.

## Outcome

- ✅ Impact: Identified and planning to fix a critical bug in the expression validation regex.
- 🧪 Tests: Related unit tests for `is_valid_expression` should be re-run after the fix.
- 📁 Files: `src/calculator.py` will be modified.
- 🔁 Next prompts: Fix the regex pattern in `src/calculator.py` and then re-run the calculator with piped input to verify.
- 🧠 Reflection: The double backslash `\\` in a raw string literal `r"\\("` results in a single backslash followed by an opening parenthesis when the string is compiled as a regular expression. The regex engine then interprets `\(` as a special sequence, expecting a closing parenthesis for the subpattern, which is not provided, hence the `PatternError`. The correct way to match a literal opening parenthesis in a regex is to escape it with a single backslash inside the pattern itself, or use a character class like `[(]`. Since it's already a raw string, `\(` should work, but `[(]` is clearer.

## Evaluation notes (flywheel)

- Failure modes observed: `re.PatternError` due to incorrect regex escaping in `is_valid_expression`.
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Fix regex in `src/calculator.py` to use `[(]` to match literal opening parenthesis.
