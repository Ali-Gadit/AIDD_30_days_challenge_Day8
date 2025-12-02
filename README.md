# Calculator Expression Evaluator Project

This README summarizes the development journey of the Calculator Expression Evaluator, from initial constitution to implementation and testing, as guided by Claude Code.

## 1. Constitution

The foundational principles guiding this project are drawn from the `CLAUDE.md` file:

### Core Guarantees
- All outputs strictly follow the user intent.
- Prompt History Records (PHRs) are created automatically and accurately for every user prompt.
- Architectural Decision Record (ADR) suggestions are made intelligently for significant decisions.
- All changes are small, testable, and reference code precisely.

### Default Policies
- Clarify and plan first - keep business understanding separate from technical plan and carefully architect and implement.
- Do not invent APIs, data, or contracts; ask targeted clarifiers if missing.
- Never hardcode secrets or tokens; use `.env` and docs.
- Prefer the smallest viable diff; do not refactor unrelated code.
- Cite existing code with code references (start:end:path); propose new code in fenced blocks.
- Keep reasoning private; output only decisions, artifacts, and justifications.

## 2. Specify

The feature specification for the Calculator Expression Evaluator is to implement a command-line calculator that:
- Receives an arithmetic expression as input from the user.
- Validates the received expression for syntactical correctness and allowed characters.
- Safely evaluates the valid expression, handling potential runtime errors (e.g., division by zero).
- Returns the computed numerical result to the user.

## 3. Plan

### Summary
Implement a calculator that takes an expression, validates it, evaluates it, and returns a number.

### Technical Context
- **Language/Version**: Python 3.x
- **Primary Dependencies**: Minimal
- **Storage**: N/A
- **Testing**: Unit tests with `pytest`
- **Target Platform**: Cross-platform (Python CLI)
- **Project Type**: Single project (CLI application)
- **Performance Goals**: Evaluate expressions quickly for interactive use.
- **Constraints**: Minimal external dependencies, robust error handling for invalid expressions.
- **Scale/Scope**: Single user, basic arithmetic operations.

### Project Structure
```text
src/
├── calculator.py   # Main logic for parsing, validating, and evaluating expressions
└── __init__.py

tests/
├── test_calculator.py # Unit tests for calculator logic
└── __init__.py
```
**Structure Decision**: The project will follow a simple single-project structure suitable for a command-line application. The core logic will reside in `src/calculator.py`, with unit tests in `tests/test_calculator.py`.

## 4. Tasks

### Summary
This document outlines the tasks for implementing a calculator that takes an expression, validates it, evaluates it, and returns a numerical result. The implementation will follow the Python CLI project structure defined in the plan, prioritizing basic arithmetic operations and robust error handling.

### Task Dependencies
The user stories will be completed in the following order:
1.  Receive input (US1)
2.  Validate expression (US2)
3.  Evaluate safely (US3)
4.  Return result (US4)
Each user story phase is designed to be independently testable upon completion.

## 5. Implement

### Implementation Summary (from PHR 1-implement-calculator-feature.green.prompt.md)
The calculator feature has been successfully implemented. This includes functions for getting user input, validating expressions, evaluating expressions safely, and displaying results. Unit tests have been added for all core functionalities. The project structure was set up, and code style adherence was ensured using `black`.

**Impact**: The calculator feature has been fully implemented and tested.
**Files**: All necessary project files (.gitignore, pytest.ini, src/calculator.py, tests/test_calculator.py) have been created and modified.

### Testing Summary (from PHR 7-calculator-unit-tests-passed.green.prompt.md)
All unit tests for the calculator (10 tests) passed successfully after a minor fix to the `test_get_expression_input` mock. The calculator's core functionality is verified.

**Impact**: Confirmed the correct operation of the calculator's input, validation, evaluation, and output functions.
**Tests**: All 10 unit tests in `tests/test_calculator.py` passed.
**Files**: `tests/test_calculator.py` was modified to fix the test mock.

## Screenshots

![test1](test1.png)
![test2](test2.png)
![test3](test3.png)