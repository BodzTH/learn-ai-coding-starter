import re
import sys

import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.runner import run_source


def test_number_beyond_python_digit_limit_raises_value_error():
    """Guard the lexer's uncaught int() limit error for huge numeric literals."""
    limit = sys.get_int_max_str_digits()
    if limit == 0:
        pytest.skip("Python integer string conversion limit is disabled")

    source = "9" * (limit + 1)
    message = f"Exceeds the limit ({limit} digits) for integer string conversion"
    with pytest.raises(ValueError, match=re.escape(message)):
        tokenize(source)


@pytest.mark.parametrize("name", ["score2", "a1", "x9y", "_2"])
def test_identifier_accepts_digits_after_first_character(name: str):
    """Regression for #1: identifiers may contain digits after the first character."""
    tokens = tokenize(name)
    assert [(token.type, token.lexeme) for token in tokens] == [
        (TokenType.IDENTIFIER, name),
        (TokenType.EOF, ""),
    ]


def test_identifier_cannot_start_with_digit():
    tokens = tokenize("2x")
    assert [(token.type, token.lexeme) for token in tokens] == [
        (TokenType.NUMBER, "2"),
        (TokenType.IDENTIFIER, "x"),
        (TokenType.EOF, ""),
    ]


def test_function_and_parameter_names_accept_digits():
    tokens = tokenize("clanker add2(a1, b2)")
    assert [(token.type, token.lexeme) for token in tokens] == [
        (TokenType.CLANKER, "clanker"),
        (TokenType.IDENTIFIER, "add2"),
        (TokenType.LEFT_PAREN, "("),
        (TokenType.IDENTIFIER, "a1"),
        (TokenType.COMMA, ","),
        (TokenType.IDENTIFIER, "b2"),
        (TokenType.RIGHT_PAREN, ")"),
        (TokenType.EOF, ""),
    ]


def test_issue_1_variable_name_with_digit_runs():
    result = run_source(
        """slop score2 = 40✨
score2 = score2 + 2✨
hallucinate(score2)✨
"""
    )

    assert result.stdout == "42\n"
    assert result.stderr == ""
    assert result.exit_code == 0
