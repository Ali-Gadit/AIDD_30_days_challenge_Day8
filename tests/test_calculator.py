import builtins
import pytest
from unittest.mock import patch
from src.calculator import (
    get_expression_input,
    is_valid_expression,
    evaluate_expression,
    display_result,
)


def test_get_expression_input():
    with patch.object(builtins, "input", lambda prompt: "2+2"):
        assert get_expression_input() == "2+2"


def test_is_valid_expression_valid_cases():
    assert is_valid_expression("2+2") is True
    assert is_valid_expression("2 * (3 + 4) - 1") is True
    assert is_valid_expression("10 / 2") is True
    assert is_valid_expression("   (1 + 2) * 3   ") is True


def test_is_valid_expression_invalid_characters():
    assert is_valid_expression("2^2") is False
    assert is_valid_expression("2 + a") is False


def test_is_valid_expression_unbalanced_parentheses():
    assert is_valid_expression("(2+2") is False
    assert is_valid_expression("2+2)") is False
    assert is_valid_expression("((2+2)") is False


def test_is_valid_expression_consecutive_operators():
    assert is_valid_expression("2++2") is False
    assert is_valid_expression("2**2") is False
    assert is_valid_expression("2*-2") is False


def test_is_valid_expression_operator_near_parentheses():
    assert is_valid_expression("(+2)") is False
    assert is_valid_expression("2+(*3)") is False
    assert is_valid_expression("2*(3+)") is False


def test_evaluate_expression_basic_operations():
    assert evaluate_expression("2+2") == 4
    assert evaluate_expression("10-5") == 5
    assert evaluate_expression("3*4") == 12
    assert evaluate_expression("10/2") == 5.0
    assert evaluate_expression("2 * (3 + 4) - 1") == 13


def test_evaluate_expression_division_by_zero():
    with pytest.raises(ValueError, match="Division by zero"):
        evaluate_expression("10/0")


def test_evaluate_expression_invalid_syntax_error():
    with pytest.raises(ValueError, match="Error evaluating expression"):
        evaluate_expression("2 + *")


def test_display_result(capsys):
    display_result(15)
    captured = capsys.readouterr()
    assert captured.out == "Result: 15\n"
